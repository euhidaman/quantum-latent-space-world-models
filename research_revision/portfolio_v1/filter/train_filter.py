"""Draft runner; only frozen reviewed snapshots may execute under Slurm."""
import hashlib,json,os,time,resource,traceback
from pathlib import Path
import torch,numpy as np
from models import create,nll
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def metrics(p,d):
 truth=d['oracle'];y=d['outcomes'];kl=(truth*(truth.log()-p.log())).sum(-1);log=-p.gather(-1,y[...,None]).squeeze(-1).log();brier=((p-torch.nn.functional.one_hot(y,4))**2).sum(-1)
 return {'kl':kl.tolist(),'nll':log.tolist(),'brier':brier.tolist(),'primary_kl':float(kl[:,4:].mean()),'primary_per_trajectory':kl[:,4:].mean(-1).tolist(),'nll_all':float(log.mean()),'brier_all':float(brier.mean()),'kl_missing':float(kl[:,8:16].mean()),'kl_return':float(kl[:,16].mean())}
def memory_probe(model):
 device=next(model.parameters()).device;a=torch.ones((2,24),dtype=torch.long,device=device);y=torch.zeros_like(a);y[1,0]=1;v=torch.zeros_like(a,dtype=torch.bool);v[:,0]=True
 with torch.no_grad():p=model(a,y,v);nll(p,y);tv=.5*(p[0]-p[1]).abs().sum(-1)
 return {'per_horizon_tv':tv.cpu().tolist(),'sum_tv':float(tv.sum())}

def main():
 start=time.monotonic();root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(m['output_directory']);c=json.loads((root/'config.json').read_text());report={'status':'failed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json'),'arms':[]}
 try:
  torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
  for f,h in m['sha256'].items():assert sha(root/f)==h
  assert sha(m['data']['path'])==m['data']['sha256'];data=torch.load(m['data']['path'],map_location='cpu',weights_only=True)
  train={k:v.cuda() for k,v in data['train'].items() if torch.is_tensor(v)};dev={k:v.cuda() for k,v in data['development'].items() if torch.is_tensor(v)}
  for seed in c['seeds']:
   indices=torch.randint(256,(c['updates'],32),generator=torch.Generator().manual_seed(seed+100000));torch.save(indices,out/f'batches_{seed}.pt')
   for kind in c['arms']:
    torch.manual_seed(seed);model=create(kind).cuda();opt=torch.optim.Adam(model.parameters(),lr=.003);torch.cuda.reset_peak_memory_stats();losses=[];gns=[];times=[]
    initial_memory=memory_probe(model)
    initial={k:v.detach().cpu().clone() for k,v in model.state_dict().items()};torch.save(initial,out/f'{kind}_{seed}_initial.pt')
    for step,ix in enumerate(indices):
     if time.monotonic()-start>c['runner_seconds']:raise RuntimeError('fixed runner deadline')
     ix=ix.cuda();batch=[train[k][ix] for k in ('actions','outcomes','visible')];torch.cuda.synchronize();t=time.perf_counter();opt.zero_grad();p=model(*batch);loss=nll(p,batch[1]);loss.backward();gn=torch.nn.utils.clip_grad_norm_(model.parameters(),1);assert torch.isfinite(gn);opt.step();torch.cuda.synchronize();times.append(time.perf_counter()-t);losses.append(float(loss.detach()));gns.append(float(gn))
    with torch.no_grad():
     predictions=model(*[dev[k] for k in ('actions','outcomes','visible')]);nll(predictions,dev['outcomes']);p=predictions.cpu()
    path=out/f'{kind}_{seed}_final.pt';torch.save({'model':model.state_dict(),'predictions':p},path)
    item={'kind':kind,'seed':seed,'initial_memory':initial_memory,'final_memory':memory_probe(model),'metrics':metrics(p,data['development']),'losses':losses,'gradient_norms':gns,'step_seconds':times,'mean_step_seconds':float(np.mean(times)),'peak_allocated_bytes':torch.cuda.max_memory_allocated(),'peak_reserved_bytes':torch.cuda.max_memory_reserved(),'checkpoint':{'path':str(path),'sha256':sha(path)}};report['arms'].append(item);print(json.dumps({k:item[k] for k in ('kind','seed','mean_step_seconds')}|{'primary_kl':item['metrics']['primary_kl']}),flush=True)
  uniform=torch.full_like(data['development']['oracle'],.25);report['uniform']=metrics(uniform,data['development']);report['oracle']=metrics(data['development']['oracle'],data['development']);report['status']='passed'
 except Exception as e:report['error']=repr(e);report['traceback']=traceback.format_exc();raise
 finally:
  report.update(elapsed_seconds=time.monotonic()-start,max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,created_files=[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)} for p in out.iterdir() if p.is_file()]);(out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':main()
