"""Saved-output round audit; no training, no new selection."""
import hashlib,json,os,sys,time,traceback
from pathlib import Path
import torch
from models import PatchGRU
from common import predict,subset
from train import sha,digest

def main():
 assert os.environ.get('SLURM_JOB_ID');torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
 run=Path(__file__).resolve().parent;m=json.loads((run/'manifest.json').read_text());out=Path(sys.argv[1]);begin=time.monotonic()
 assert m['task']=='audit_gpu' and m['request']['gpus']==1
 assert os.environ.get('CUBLAS_WORKSPACE_CONFIG')==':4096:8'
 assert 'H100' in torch.cuda.get_device_name()
 torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 comparisons_log=[]
 runtime={'torch':str(torch.__version__),'device':torch.cuda.get_device_name(),'deterministic':torch.are_deterministic_algorithms_enabled(),'matmul_tf32':torch.backends.cuda.matmul.allow_tf32,'cudnn_tf32':torch.backends.cudnn.allow_tf32,'cublas':os.environ['CUBLAS_WORKSPACE_CONFIG'],'batch_size':3}
 with (out/'replay_diagnostics.jsonl').open('x') as f:
  f.write(json.dumps({'runtime':runtime})+'\n');f.flush();os.fsync(f.fileno())
 def verify(model,inputs,expected,targets,label):
  model.cpu();actual=predict(model,inputs);entry={'label':label,'cpu_original_tolerance':{'atol':1e-5,'rtol':1e-5},'tensors':{}}
  for k in expected:
   a,b=actual[k],expected[k];assert torch.isfinite(a).all() and torch.isfinite(b).all()
   delta=(a-b).abs();limit=1e-5+1e-5*b.abs()
   entry['tensors'][k]={'mismatches':int((delta>limit).sum()),'elements':b.numel(),'max_abs':float(delta.max()),'mse_difference':float(((a.double()-targets[k].double()).square().mean()-(b.double()-targets[k].double()).square().mean()).abs())}
  model.cuda();gpu=predict(model,{k:v.cuda() for k,v in inputs.items()});model.cpu()
  entry['gpu_bit_exact']={k:torch.equal(gpu[k],expected[k]) for k in expected};entry['gpu_max_abs']={k:float((gpu[k]-expected[k]).abs().max()) for k in expected};comparisons_log.append(entry)
  with (out/'replay_diagnostics.jsonl').open('a') as f:
   f.write(json.dumps(entry)+'\n');f.flush();os.fsync(f.fileno())
  assert all(entry['gpu_bit_exact'].values()),entry
  return {k:entry['tensors'][k]['max_abs'] for k in expected}
 assert out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
 assert len(m['targets'])==2
 ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
 allowed={m['data']['path']};sources=[]
 for t in m['targets']:
  p=Path(t['run']);assert p.resolve()==p and p.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
  assert sha(p/'manifest.json')==t['manifest_sha256'];manifest=json.loads((p/'manifest.json').read_text());output=Path(manifest['output_directory']);assert output.resolve()==output
  for name,h in manifest['sha256'].items():assert (p/name).resolve()==p/name and sha(p/name)==h
  assert sha(output/'report.json')==t['report_sha256'];report=json.loads((output/'report.json').read_text());assert report['status']=='passed'
  assert report['manifest_sha256']==t['manifest_sha256']
  assert report['arm']==manifest['arm']
  job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id']);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0' and job['run_directory']==str(p)
  assert sha(p/'allocation_check.json')==t['allocation_sha256']
  allocation=json.loads((p/'allocation_check.json').read_text());assert allocation['status']=='passed' and allocation['manifest_sha256']==t['manifest_sha256'] and allocation['job_id']==report['job_id']
  assert len(report['runs'])==6 and len(report['created_files'])==6
  assert {(v['phase'],v['seed']) for v in report['runs']}=={(phase,seed) for phase in ('tiny','development') for seed in (17,29,43)}
  expected_names={f"{phase}_{report['arm']}_{seed}.pt" for phase in ('tiny','development') for seed in (17,29,43)}
  assert {Path(a['path']).name for a in report['created_files']}==expected_names
  assert len({a['path'] for a in report['created_files']})==6
  allowed.update(a['path'] for a in manifest['assets']);allowed.update(a['path'] for a in report['created_files']);sources.append((p,manifest,report))
 def guard(event,args):
  if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
  if event=='open' and isinstance(args[0],(str,bytes)):
   p=Path(os.fsdecode(args[0])).resolve()
   if p.suffix in ('.pt','.pth','.ckpt','.safetensors','.zip'):assert str(p) in allowed,str(p)
 sys.addaudithook(guard)
 assert sha(m['data']['path'])==m['data']['sha256'];data=torch.load(m['data']['path'],map_location='cpu',weights_only=True);rows=data['rows'];x=data['inputs'];y=data['targets'];dev=list(range(36,48));tiny=[0,1,2]
 results=[];paired={};streams={}
 for path,manifest,report in sources:
  arm=report['arm'];assert arm in ('residual','residual_blind') and arm not in streams;streams[arm]=report['streams']
  assert set(report['streams'])=={'17','29','43'}
  old=json.loads(Path(manifest['source_report']['path']).read_text())
  assert sha(manifest['source_report']['path'])==manifest['source_report']['sha256']
  for seed in (17,29,43):
   g=torch.Generator().manual_seed(20000+seed);batches=[]
   while len(batches)<3000:
    perm=torch.randperm(36,generator=g).tolist();batches.extend([perm[j:j+3] for j in range(0,36,3)])
   assert report['streams'][str(seed)]==batches[:3000]
   if seed in (17,29):assert batches[:500]==old['streams'][str(seed)]
  for a in manifest['assets']:assert sha(a['path'])==a['sha256']
  for rec in report['runs']:
   phase,seed=rec['phase'],rec['seed'];name=f'{phase}_{arm}_{seed}.pt';asset=next(a for a in report['created_files'] if Path(a['path']).name==name);p=Path(asset['path']);assert p.parent==Path(manifest['output_directory']) and p.resolve()==p and sha(p)==asset['sha256']
   ck=torch.load(p,map_location='cpu',weights_only=True);ix=tiny if phase=='tiny' else list(range(48));assert ck['rows']==[rows[i] for i in ix]
   assert set(ck['variants'])==({'physical_zero','time_reversed'} if phase=='development' else set())
   assert all(torch.isfinite(v).all() for v in ck['model'].values())
   assert all(torch.isfinite(v).all() for state in ck['optimizer']['state'].values() for v in state.values() if isinstance(v,torch.Tensor))
   assert ck['steps']==(4000 if phase=='tiny' else 3000) and ck['start_step']==(0 if seed==43 else (1000 if phase=='tiny' else 500))
   assert len(rec['losses'])==ck['steps']-ck['start_step'] and [v['update'] for v in rec['losses']]==list(range(ck['start_step']+1,ck['steps']+1))
   assert all(float(v['step'])==ck['steps'] for v in ck['optimizer']['state'].values())
   if seed in (17,29):
    ref=rec['source'];assert sha(ref['path'])==ref['sha256'];old=torch.load(ref['path'],weights_only=True,map_location='cpu');assert all(torch.equal(v,old['model'][k]) for k,v in ck['source_model'].items());del old
   else:assert all(torch.equal(v,ck['cold_initial'][k]) for k,v in ck['source_model'].items())
   model=PatchGRU(arm);model.load_state_dict(ck['model'],strict=True);assert digest(model)==rec['final_model_sha256']
   maxerr=verify(model,subset(x,ix),ck['predictions'],subset(y,ix),name+':final')
   model.load_state_dict(ck['source_model'],strict=True);assert digest(model)==rec['source_model_sha256']
   verify(model,subset(x,ix),ck['initial_predictions'],subset(y,ix),name+':source')
   comparisons=[('initial',ck['initial_predictions']),('final',ck['predictions'])]
   if seed==43:
    early=ck['historical_checkpoint'];assert early['steps']==(1000 if phase=='tiny' else 500)
    model.load_state_dict(early['model'],strict=True);assert digest(model)==early['model_digest']
    verify(model,subset(x,ix),early['predictions'],subset(y,ix),name+':early')
    assert all(float(v['step'])==early['steps'] for v in early['optimizer']['state'].values())
    comparisons.append(('historical_duration_replication',early['predictions']))
   for label,pred in comparisons:
    assert [{k:v[k] for k in ('episode','start','split')} for v in rec[label]['per_window']]==ck['rows']
    expected_tr=list(dict.fromkeys(rows[j]['episode'] for j in ix))
    assert [v['episode'] for v in rec[label]['per_trajectory']]==expected_tr
    assert all(v['split']==next(rows[j]['split'] for j in ix if rows[j]['episode']==v['episode']) for v in rec[label]['per_trajectory'])
    for key,prefix,axes in [('features','feature',(-1,-2)),('proprio','proprio',(-1,))]:
     error=(pred[key].double()-y[key][ix].double()).square().mean(axes)
     torch.testing.assert_close(error,torch.tensor([v[prefix+'_mse'] for v in rec[label]['per_window']],dtype=torch.float64),atol=1e-10,rtol=1e-10)
     torch.testing.assert_close(error.mean(0),torch.tensor(rec[label][prefix+'_mse'],dtype=torch.float64),atol=1e-10,rtol=1e-10)
     for tr in rec[label]['per_trajectory']:
      ids=[i for i,j in enumerate(ix) if rows[j]['episode']==tr['episode']];torch.testing.assert_close(error[ids].mean(0),torch.tensor(tr[prefix+'_mse'],dtype=torch.float64),atol=1e-10,rtol=1e-10)
   if phase=='development':
    model.load_state_dict(ck['model'],strict=True)
    for mode,pred in ck['variants'].items():
     assert [{k:v[k] for k in ('episode','start','split')} for v in rec[mode]['per_window']]==[rows[j] for j in dev]
     assert [v['episode'] for v in rec[mode]['per_trajectory']]==list(dict.fromkeys(rows[j]['episode'] for j in dev))
     assert all(v['split']=='validation' for v in rec[mode]['per_trajectory'])
     inp=subset(x,dev)
     actions=model.zero_action.expand_as(inp['actions']) if mode=='physical_zero' else inp['actions'].reshape(12,15,2).flip(1).reshape(12,3,10)
     verify(model,{**inp,'actions':actions},pred,subset(y,dev),name+':'+mode)
     for key,prefix,axes in [('features','feature',(-1,-2)),('proprio','proprio',(-1,))]:
      error=(pred[key].double()-y[key][dev].double()).square().mean(axes)
      torch.testing.assert_close(error.mean(0),torch.tensor(rec[mode][prefix+'_mse'],dtype=torch.float64),atol=1e-10,rtol=1e-10)
      torch.testing.assert_close(error,torch.tensor([v[prefix+'_mse'] for v in rec[mode]['per_window']],dtype=torch.float64),atol=1e-10,rtol=1e-10)
      for tr in rec[mode]['per_trajectory']:
       ids=[i for i,j in enumerate(dev) if rows[j]['episode']==tr['episode']]
       torch.testing.assert_close(error[ids].mean(0),torch.tensor(tr[prefix+'_mse'],dtype=torch.float64),atol=1e-10,rtol=1e-10)
     if arm=='residual_blind':assert all(torch.equal(pred[k],ck['predictions'][k][dev]) for k in pred)
   paired[(arm,phase,seed)]={'initial':ck['cold_initial'],'final_metrics':rec['final'],'source_metrics':rec['initial']};results.append({'arm':arm,'phase':phase,'seed':seed,'replay_max_errors':maxerr,'saved_metrics_verified':True})
 assert streams['residual']==streams['residual_blind']
 for phase in ('tiny','development'):
  for seed in (17,29,43):
   a=paired[('residual',phase,seed)]['initial'];b=paired[('residual_blind',phase,seed)]['initial'];assert all(torch.equal(a[k],b[k]) for k in a)
 gates={'tiny':True,'development':True,'action_information':True};summary=[]
 for seed in (17,29,43):
  for phase,ix in [('tiny',tiny),('development',dev)]:
   a=paired[('residual',phase,seed)]['final_metrics'];b=paired[('residual_blind',phase,seed)]['final_metrics']
   # Select development rows explicitly; never mix train and development means.
   selected=[j for j,v in enumerate(a['per_window']) if v['split']=='validation'] if phase=='development' else list(range(3))
   means={}
   for key,prefix,axes in [('features','feature',(-1,-2)),('proprio','proprio',(-1,))]:
    av=torch.tensor([a['per_window'][j][prefix+'_mse'] for j in selected],dtype=torch.float64).mean(0);bv=torch.tensor([b['per_window'][j][prefix+'_mse'] for j in selected],dtype=torch.float64).mean(0)
    persistence=(x['initial_'+('features' if key=='features' else 'proprio')][ix,None].double()-y[key][ix].double()).square().mean(axes).mean(0)
    assert torch.isfinite(persistence).all() and (persistence>0).all()
    ratio=av/persistence;means[prefix]={'recorded':av.tolist(),'blind':bv.tolist(),'persistence':persistence.tolist(),'recorded_ratio':ratio.tolist()}
    limit=.1 if phase=='tiny' else (.9 if key=='features' else 1.)
    gates[phase]&=bool((ratio[[0,2]]<=limit).all())
    if phase=='development':gates['action_information']&=bool((av[[0,2]]<bv[[0,2]]).all())
   summary.append({'seed':seed,'phase':phase,**means})
 for path,manifest,report in sources:
  for a in manifest['assets']:assert sha(a['path'])==a['sha256']
 result={'status':'passed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(run/'manifest.json'),'runtime':runtime,'original_cpu_parity_pass':all(v['mismatches']==0 for e in comparisons_log for v in e['tensors'].values()),'original_cpu_parity_criterion_unchanged':True,'gpu_same_backend_replay':True,'saved_metric_integrity':True,'replay_comparisons':comparisons_log,'audited_fits':results,'streams_and_initializations_matched':True,'scientific_gates':gates,'summary':summary,'elapsed_seconds':time.monotonic()-begin}
 with (out/'report.json').open('x') as f:json.dump(result,f,indent=2)
 print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main()
 except Exception as e:
  out=Path(sys.argv[1])
  if out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and not (out/'report.json').exists():
   diagnostics=[json.loads(line) for line in (out/'replay_diagnostics.jsonl').read_text().splitlines()] if (out/'replay_diagnostics.jsonl').exists() else []
   with (out/'report.json').open('x') as f:json.dump({'replay_diagnostics':diagnostics,'status':'failed','job_id':os.environ.get('SLURM_JOB_ID'),'error':repr(e),'traceback':traceback.format_exc()},f,indent=2)
  raise
