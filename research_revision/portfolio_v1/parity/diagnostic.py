import hashlib,json,os,time,resource,traceback
from pathlib import Path
import numpy as np
import torch
from physics import PhysicsFilter,parity_predict,physics_numpy
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def stats(p,data):
 truth=data['oracle'].numpy();y=data['outcomes'].numpy();assert np.isfinite(p).all() and p.min()>0 and np.max(abs(p.sum(-1)-1))<1e-9
 kl=(truth*np.log(truth/p)).sum(-1);return {'primary_kl':float(kl[:,4:].mean()),'per_trajectory':kl[:,4:].mean(-1).tolist(),'per_horizon':kl.mean(0).tolist(),'nll':float(-np.log(np.take_along_axis(p,y[...,None],-1)).mean())}
def loss(p,y):
 assert torch.isfinite(p).all() and p.min()>0 and (p.sum(-1)-1).abs().max()<1e-9
 return -p.gather(-1,y[...,None]).squeeze(-1).log().mean()
def main():
 start=time.monotonic();root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(m['output_directory']);report={'status':'failed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json')}
 try:
  for f,h in m['sha256'].items():assert sha(root/f)==h
  assert sha(m['data']['path'])==m['data']['sha256'];data=torch.load(m['data']['path'],map_location='cpu',weights_only=True);train=data['train'];dev=data['development'];torch.set_num_threads(1);torch.manual_seed(17);torch.use_deterministic_algorithms(True)
  x=[train[k] for k in ('actions','outcomes','visible')];dx=[dev[k] for k in ('actions','outcomes','visible')];model=PhysicsFilter()
  # Correct known parameters and masking must match the independent oracle before fitting.
  with torch.no_grad():
   model.logits.copy_(torch.logit(torch.tensor([.1,.05],dtype=torch.float64)));p=model(*x);torch.testing.assert_close(p,train['oracle'],atol=1e-9,rtol=1e-9);altered=x[1].clone();altered[:,8:16]=(altered[:,8:16]+1)%4;assert torch.equal(p,model(x[0],altered,x[2]))
  model=PhysicsFilter();torch.save(model.state_dict(),out/'initial.pt');opt=torch.optim.Adam(model.parameters(),lr=.05);losses=[];gradients=[]
  for step in range(200):
   if time.monotonic()-start>140:raise RuntimeError('fixed140s runnerstop')
   opt.zero_grad();p=model(*x);value=loss(p,x[1]);value.backward();assert torch.isfinite(model.logits.grad).all();gradients.append(model.logits.grad.detach().tolist());opt.step();losses.append(float(value.detach()))
  with torch.no_grad():pred=model(*dx).numpy();f,q=model.logits.sigmoid().tolist()
  independent=physics_numpy(*dx,f,q);assert np.max(abs(pred-independent))<1e-9
  parity=parity_predict(*dx);torch.save({'model':model.state_dict(),'predictions':torch.from_numpy(pred),'parity_predictions':torch.from_numpy(parity)},out/'final.pt')
  comparisons=[];parity_stats=stats(parity,dev);rng=np.random.default_rng(41002);resamples=rng.integers(0,128,size=(500,128));source=json.loads(Path(m['learning_report']['path']).read_text());assert sha(m['learning_report']['path'])==m['learning_report']['sha256']
  for entry in source['arms']:
   path=entry['checkpoint']['path'];assert sha(path)==entry['checkpoint']['sha256'];p=torch.load(path,map_location='cpu',weights_only=True)['predictions'].numpy();z=stats(p,dev);delta=np.array(z['per_trajectory'])-np.array(parity_stats['per_trajectory']);tv=.5*abs(p-parity).sum(-1)
   comparisons.append({'kind':entry['kind'],'seed':entry['seed'],'delta_primary_kl':float(delta.mean()),'conditional_bootstrap95':np.quantile(delta[resamples].mean(1),[.025,.975]).tolist(),'mean_tv':float(tv[:,4:].mean()),'per_horizon_tv':tv.mean(0).tolist(),'parity_screen':bool(abs(delta.mean())<=.02 and tv[:,4:].mean()<=.10),'per_trajectory_delta':delta.tolist()})
  report.update(status='passed',checks={'true_parameter_oracle_replay':True,'masked_target_invariance':True,'independent_parameter_replay_max_abs':float(np.max(abs(pred-independent)))},parameters={'flip':f,'corruption':q},losses=losses,gradients=gradients,physics=stats(pred,dev),parity=parity_stats,comparisons=comparisons,physics_sanity_pass=stats(pred,dev)['primary_kl']<=.02)
 except Exception as e:report['error']=repr(e);report['traceback']=traceback.format_exc();raise
 finally:
  report.update(elapsed_seconds=time.monotonic()-start,max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,created_files=[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)} for p in out.iterdir() if p.is_file()]);(out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False))
if __name__=='__main__':main()
