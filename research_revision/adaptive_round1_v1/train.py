"""Bounded fixed-duration continuation. Run only in reserved H100 allocation."""
import copy,hashlib,json,os,sys,time,traceback
from pathlib import Path
import torch
from models import PatchGRU
from common import cpu,subset,metrics,predict

def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def digest(model):
 h=hashlib.sha256()
 for k,v in model.state_dict().items():h.update(k.encode());h.update(v.detach().cpu().contiguous().numpy().tobytes())
 return h.hexdigest()

def main():
 assert os.environ.get('CUBLAS_WORKSPACE_CONFIG')==':4096:8', 'deterministic cuBLAS environment missing'
 assert os.environ.get('SLURM_JOB_ID');torch.set_num_threads(2);torch.use_deterministic_algorithms(True)
 torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 run=Path(__file__).resolve().parent;m=json.loads((run/'manifest.json').read_text());cfg=json.loads((run/'config.json').read_text());out=Path(sys.argv[1]);arm=m['arm'];assert arm in cfg['arms']
 assert out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
 allowed={a['path'] for a in m['assets']}
 def guard(event,args):
  if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
  if event=='open' and isinstance(args[0],(str,bytes)):
   p=Path(os.fsdecode(args[0])).resolve()
   if p.suffix in ('.pt','.pth','.ckpt','.safetensors','.zip'):assert str(p) in allowed or p.is_relative_to(out),str(p)
 sys.addaudithook(guard)
 report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(run/'manifest.json'),'arm':arm,'runs':[],'created_files':[],'streams':{}}
 begin=time.monotonic()
 def save(name,value):
  p=out/name
  with p.open('xb') as f:torch.save(cpu(value),f)
  report['created_files'].append({'path':str(p),'sha256':sha(p),'bytes':p.stat().st_size})
 try:
  for a in m['assets']:assert sha(a['path'])==a['sha256']
  data=torch.load(m['assets'][0]['path'],map_location='cpu',weights_only=True);rows=data['rows'];x=data['inputs'];y=data['targets']
  train=[i for i,r in enumerate(rows) if r['split']=='train'];dev=[i for i,r in enumerate(rows) if r['split']=='validation'];tiny=[0,1,2]
  assert len(rows)==48 and len(train)==36 and len(dev)==12 and all(rows[i]['episode']==0 for i in tiny)
  assert set(x)=={'initial_features','initial_proprio','actions'} and all(torch.isfinite(v).all() for v in (*x.values(),*y.values()))
  assert 'H100' in torch.cuda.get_device_name();report['device']=torch.cuda.get_device_name();report['torch_version']=str(torch.__version__)
  gx={k:v.cuda() for k,v in x.items()};gy={k:v.cuda() for k,v in y.items()}
  persistence={'features':x['initial_features'][:,None].expand_as(y['features']),'proprio':x['initial_proprio'][:,None].expand_as(y['proprio'])}
  report['persistence']={name:metrics(subset(persistence,ix),subset(y,ix),[rows[i] for i in ix]) for name,ix in [('tiny',tiny),('development',dev)]}
  old_report=json.loads(Path(m['source_report']['path']).read_text());assert sha(m['source_report']['path'])==m['source_report']['sha256']
  for seed in cfg['seeds']:
   g=torch.Generator().manual_seed(cfg['stream_seed_offset']+seed);batches=[]
   while len(batches)<cfg['development_total_steps']:
    perm=torch.randperm(36,generator=g).tolist();batches.extend([[train[i] for i in perm[j:j+3]] for j in range(0,36,3)])
   batches=batches[:cfg['development_total_steps']];report['streams'][str(seed)]=batches
   if seed in (17,29):assert batches[:500]==old_report['streams'][str(seed)]
   for phase in ('tiny','development'):
    torch.manual_seed(seed);torch.cuda.manual_seed_all(seed);model=PatchGRU(arm).cuda();opt=torch.optim.Adam(model.parameters(),lr=cfg['learning_rate'])
    cold_initial={k:v.detach().cpu().clone() for k,v in model.state_dict().items()}
    source=None;start=0;eval_ix=tiny if phase=='tiny' else list(range(48));evalx=subset(gx,eval_ix);evaly=subset(y,eval_ix);evalrows=[rows[i] for i in eval_ix]
    if seed in (17,29):
     source=next(a for a in m['assets'] if Path(a['path']).name==f'{phase}_{arm}_{seed}.pt')
     ck=torch.load(source['path'],map_location='cpu',weights_only=True);assert ck['rows']==evalrows
     assert all(torch.equal(v,ck['initial_model'][k]) for k,v in cold_initial.items())
     model.load_state_dict(ck['model'],strict=True);opt.load_state_dict(ck['optimizer']);start=ck['steps'];assert start==(1000 if phase=='tiny' else 500)
     initial=predict(model,evalx)
     for k in initial:torch.testing.assert_close(initial[k],ck['predictions'][k],atol=cfg['source_parity_atol'],rtol=cfg['source_parity_rtol'])
     assert all(float(v['step'])==start for v in opt.state.values());torch.set_rng_state(ck['rng_cpu']);torch.cuda.set_rng_state(ck['rng_cuda']);del ck
    else:initial=predict(model,evalx)
    source_model={k:v.detach().cpu().clone() for k,v in model.state_dict().items()};source_digest=digest(model)
    historical_checkpoint=None
    steps=cfg[phase+'_total_steps'];rec={'phase':phase,'seed':seed,'arm':arm,'start_step':start,'end_step':steps,'new_updates':steps-start,'source':source,'source_model_sha256':source_digest,'initial':metrics(initial,evaly,evalrows),'losses':[],'parameters':sum(p.numel() for p in model.parameters()),'state_scalars':8192,'retained_input_scalars':98306}
    report['runs'].append(rec);torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();started=time.monotonic()
    for step in range(start,steps):
     ix=tiny if phase=='tiny' else batches[step];inp=subset(gx,ix);target=subset(gy,ix);pred=model.rollout(**inp)
     f=(pred['features']-target['features']).square().mean();p=(pred['proprio']-target['proprio']).square().mean();loss=f+.1*p;assert torch.isfinite(loss)
     opt.zero_grad(set_to_none=True);loss.backward();assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
     gn=torch.nn.utils.clip_grad_norm_(model.parameters(),cfg['gradient_clip_norm'],error_if_nonfinite=True);opt.step()
     rec['losses'].append({'update':step+1,'feature':float(f.detach()),'proprio':float(p.detach()),'loss':float(loss.detach()),'gradient_norm':float(gn)})
     if step+1==(1000 if phase=='tiny' else 500) and seed==43:
      early=predict(model,evalx)
      rec['historical_duration_replication']=metrics(early,evaly,evalrows)
      historical_checkpoint=copy.deepcopy(cpu({'model':model.state_dict(),'optimizer':opt.state_dict(),'predictions':early,'steps':step+1,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'model_digest':digest(model)}))
     if (step+1)%500==0:print(json.dumps({'arm':arm,'phase':phase,'seed':seed,**rec['losses'][-1]}),flush=True)
    torch.cuda.synchronize();rec.update(training_seconds=time.monotonic()-started,peak_allocated_bytes=torch.cuda.max_memory_allocated(),peak_reserved_bytes=torch.cuda.max_memory_reserved(),final_model_sha256=digest(model))
    assert all(float(v['step'])==steps for v in opt.state.values())
    final=predict(model,evalx);rec['final']=metrics(final,evaly,evalrows);variants={}
    if phase=='development':
     for mode in ('physical_zero','time_reversed'):
      inp=subset(gx,dev);actions=model.zero_action.expand_as(inp['actions']) if mode=='physical_zero' else inp['actions'].reshape(12,15,2).flip(1).reshape(12,3,10)
      variants[mode]=predict(model,{**inp,'actions':actions});rec[mode]=metrics(variants[mode],subset(y,dev),[rows[i] for i in dev])
      if arm=='residual_blind':assert all(torch.equal(final[k][dev],variants[mode][k]) for k in final)
    with torch.no_grad():
     inp=subset(gx,tiny[:2]);a=model.rollout(**inp);b=model.rollout(**inp);other={**inp,'actions':inp['actions'].clone()};other['actions'][:,-1]+=.3;c=model.rollout(**other)
     assert all(torch.equal(a[k],b[k]) and torch.equal(a[k][:,:-1],c[k][:,:-1]) for k in a)
     rec['last_action_max_delta']={k:float((a[k][:,-1]-c[k][:,-1]).abs().max()) for k in a}
    name=f'{phase}_{arm}_{seed}.pt'
    save(name,{'model':model.state_dict(),'optimizer':opt.state_dict(),'source_model':source_model,'cold_initial':cold_initial,'initial_predictions':initial,'predictions':final,'variants':variants,'historical_checkpoint':historical_checkpoint,'rows':evalrows,'steps':steps,'start_step':start,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'config':cfg})
    restored=PatchGRU(arm).cuda();restored.load_state_dict(torch.load(out/name,weights_only=True,map_location='cuda')['model'],strict=True);again=predict(restored,evalx);assert all(torch.equal(final[k],again[k]) for k in final);rec['reload_bit_exact']=True
    del model,opt,restored,again,final,initial,variants,pred,loss,f,p,inp,target
  assert len(report['runs'])==6 and sum(r['new_updates'] for r in report['runs'])==18000
  for a in m['assets']:assert sha(a['path'])==a['sha256']
  report['status']='passed'
 except Exception as e:report.update(status='failed',error=repr(e),traceback=traceback.format_exc());raise
 finally:
  report['elapsed_seconds']=time.monotonic()-begin
  with (out/'report.json').open('x') as f:json.dump(report,f,indent=2)
  print(json.dumps({'status':report['status'],'elapsed_seconds':report['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
