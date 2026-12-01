"""Draft runner; only frozen reviewed snapshots may execute under Slurm."""
import hashlib,json,os,time,resource,traceback
from pathlib import Path
import torch,numpy as np
from models import create,nll
from diagnose_parity import components
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def metrics(p,d):
 truth=d['oracle'];y=d['outcomes'];kl=(truth*(truth.log()-p.log())).sum(-1);log=-p.gather(-1,y[...,None]).squeeze(-1).log();brier=((p-torch.nn.functional.one_hot(y,4))**2).sum(-1)
 return {'kl':kl.tolist(),'nll':log.tolist(),'brier':brier.tolist(),'primary_kl':float(kl[:,4:].mean()),'primary_per_trajectory':kl[:,4:].mean(-1).tolist(),'nll_all':float(log.mean()),'brier_all':float(brier.mean()),'kl_missing':float(kl[:,8:16].mean()),'kl_return':float(kl[:,16].mean())}
def memory_probe(model):
 device=next(model.parameters()).device;a=torch.ones((2,24),dtype=torch.long,device=device);y=torch.zeros_like(a);y[1,0]=1;v=torch.zeros_like(a,dtype=torch.bool);v[:,0]=True
 with torch.no_grad():p=model(a,y,v);nll(p,y);tv=.5*(p[0]-p[1]).abs().sum(-1)
 return {'per_horizon_tv':tv.cpu().tolist(),'sum_tv':float(tv.sum())}

def causality(model,dev):
 with torch.no_grad():
  a,y,v=[dev[k][:4] for k in ('actions','outcomes','visible')];base=model(a,y,v);nll(base,y);z=y.clone();z[:,8:16]=(z[:,8:16]+1)%4;assert torch.equal(model(a,z,v),base);z=y.clone();z[:,18:]=(z[:,18:]+1)%4;assert torch.equal(model(a,z,v)[:,:19],base[:,:19])
 return True

def main():
 start=time.monotonic();root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(m['output_directory']);c=json.loads((root/'config.json').read_text());report={'status':'failed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json'),'arms':[]}
 try:
  torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
  for f,h in m['sha256'].items():assert sha(root/f)==h
  assert sha(m['data']['path'])==m['data']['sha256'];data=torch.load(m['data']['path'],map_location='cpu',weights_only=True)
  assert sha(m['learning_report']['path'])==m['learning_report']['sha256'];old=json.loads(Path(m['learning_report']['path']).read_text());oldarms={(e['kind'],e['seed']):e for e in old['arms']}
  train={k:v.cuda() for k,v in data['train'].items() if torch.is_tensor(v)};dev={k:v.cuda() for k,v in data['development'].items() if torch.is_tensor(v)}
  for seed in c['seeds']:
   indices=torch.randint(256,(c['updates'],32),generator=torch.Generator().manual_seed(seed+100000));ref=next(f for f in old['created_files'] if Path(f['path']).name==f'batches_{seed}.pt');assert sha(ref['path'])==ref['sha256'];assert torch.equal(indices[:500],torch.load(ref['path'],weights_only=True));torch.save(indices,out/f'batches_{seed}.pt')
   for kind in c['arms']:
    torch.manual_seed(seed);model=create(kind).cuda();opt=torch.optim.Adam(model.parameters(),lr=.003);torch.cuda.reset_peak_memory_stats();losses=[];gns=[];times=[]
    previous=oldarms[(kind,seed)];assert sha(previous['checkpoint']['path'])==previous['checkpoint']['sha256'];reference=torch.load(previous['checkpoint']['path'],map_location='cpu',weights_only=True);replay={}
    initial_causality=causality(model,dev);initial_memory=memory_probe(model)
    initial={k:v.detach().cpu().clone() for k,v in model.state_dict().items()};initref=next(f for f in old['created_files'] if Path(f['path']).name==f'{kind}_{seed}_initial.pt');assert sha(initref['path'])==initref['sha256'];expected=torch.load(initref['path'],map_location='cpu',weights_only=True);assert all(torch.equal(v,expected[k]) for k,v in initial.items());torch.save(initial,out/f'{kind}_{seed}_initial.pt')
    for step,ix in enumerate(indices):
     if time.monotonic()-start>c['runner_seconds']:raise RuntimeError('fixed runner deadline')
     ix=ix.cuda();batch=[train[k][ix] for k in ('actions','outcomes','visible')];torch.cuda.synchronize();t=time.perf_counter();opt.zero_grad();p=model(*batch);loss=nll(p,batch[1]);loss.backward();gn=torch.nn.utils.clip_grad_norm_(model.parameters(),1);assert torch.isfinite(gn);opt.step();torch.cuda.synchronize();times.append(time.perf_counter()-t);losses.append(float(loss.detach()));gns.append(float(gn))
     if step==499:
      with torch.no_grad():replayed=model(*[dev[k] for k in ('actions','outcomes','visible')]).cpu()
      replay={'weights':max(float((v.detach().cpu()-reference['model'][k]).abs().max()) for k,v in model.state_dict().items()),'predictions':float((replayed-reference['predictions']).abs().max()),'losses':float(np.max(abs(np.array(losses)-np.array(previous['losses']))))};assert max(replay.values())<1e-10
      torch.save({'model':{k:v.detach().cpu() for k,v in model.state_dict().items()},'predictions':replayed,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state(),'cuda_rng':torch.cuda.get_rng_state()},out/f'{kind}_{seed}_replay500.pt')
    with torch.no_grad():
     predictions=model(*[dev[k] for k in ('actions','outcomes','visible')]);nll(predictions,dev['outcomes']);p=predictions.cpu()
    path=out/f'{kind}_{seed}_final.pt';torch.save({'model':model.state_dict(),'predictions':p,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state(),'cuda_rng':torch.cuda.get_rng_state()},path)
    cc,cr=components(data['development']['oracle'].numpy(),p.numpy());parity_terms={k:v.tolist() for k,v in cc.items()}
    with torch.no_grad():
     args=[dev[k] for k in ('actions','outcomes','visible')];yy=args[1].clone();yy[:,8:16]=(yy[:,8:16]+1)%4;assert torch.equal(model(args[0],yy,args[2]).cpu(),p);yy=args[1].clone();yy[:,18:]=(yy[:,18:]+1)%4;assert torch.equal(model(args[0],yy,args[2]).cpu()[:,:19],p[:,:19]);neutral=model(torch.ones_like(args[0]),args[1],args[2]).cpu()
    action_tv=float((neutral-p).abs().sum(-1).mean()/2)
    item={'kind':kind,'seed':seed,'initial_causality':initial_causality,'replay500':replay,'parity_components':parity_terms,'maximum_chain_residual':cr,'action_neutral_tv':action_tv,'initial_memory':initial_memory,'final_memory':memory_probe(model),'metrics':metrics(p,data['development']),'losses':losses,'gradient_norms':gns,'step_seconds':times,'mean_step_seconds':float(np.mean(times)),'peak_allocated_bytes':torch.cuda.max_memory_allocated(),'peak_reserved_bytes':torch.cuda.max_memory_reserved(),'checkpoint':{'path':str(path),'sha256':sha(path)}};report['arms'].append(item);print(json.dumps({k:item[k] for k in ('kind','seed','mean_step_seconds')}|{'primary_kl':item['metrics']['primary_kl']}),flush=True)
  uniform=torch.full_like(data['development']['oracle'],.25);report['uniform']=metrics(uniform,data['development']);report['oracle']=metrics(data['development']['oracle'],data['development']);report['status']='passed'
 except Exception as e:report['error']=repr(e);report['traceback']=traceback.format_exc();raise
 finally:
  report.update(elapsed_seconds=time.monotonic()-start,max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,created_files=[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)} for p in out.iterdir() if p.is_file()]);(out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':main()
