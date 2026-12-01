"""CPU checkpoint replay and independently reduced predictive scores."""
import hashlib,json,os,time,resource
from pathlib import Path
import numpy as np
import torch
from models import create,nll
from audit import independent_oracle
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def score(p,d):
 p=np.asarray(p,dtype=np.float64);truth=d['oracle'].numpy();y=d['outcomes'].numpy();assert np.isfinite(p).all() and (p>0).all();assert np.max(abs(p.sum(-1)-1))<1e-9
 kl=np.sum(truth*np.log(truth/p),axis=2);log=-np.log(np.take_along_axis(p,y[...,None],axis=-1)[...,0]);brier=np.sum((p-np.eye(4)[y])**2,axis=2)
 return {'kl':kl,'nll':log,'brier':brier,'primary':np.mean(kl[:,4:],axis=1)}
def main():
 start=time.monotonic();root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(m['output_directory']);target=m['target'];torch.set_num_threads(1)
 for f,h in m['sha256'].items():assert sha(root/f)==h
 for k in ('manifest','allocation','accounting','report'):assert sha(target[k]['path'])==target[k]['sha256']
 report=json.loads(Path(target['report']['path']).read_text());pm=json.loads(Path(target['manifest']['path']).read_text());assert report['status']=='passed' and report['job_id']==target['job_id'] and report['manifest_sha256']==target['manifest']['sha256']
 fields=json.loads(Path(target['accounting']['path']).read_text())['sacct_stdout'].strip().split('|');assert fields[0]==target['job_id'] and fields[1]=='euhid' and fields[2]=='rrg-lajoiepy_gpu' and fields[3] in ('gpubase_bygpu_b1','gpubackfill') and fields[4]=='COMPLETED' and fields[6]=='2' and fields[8]=='0:0'
 assert json.loads(Path(target['allocation']['path']).read_text())['status']=='passed'
 source=Path(pm['output_directory']);assert source.resolve()==source and source.is_relative_to('/scratch/euhid/qiwm_nibi')
 expected_names={'dependencies.json'}|{f'batches_{s}.pt' for s in (17,29,43)}|{f'{k}_{s}_{stage}.pt' for k in ('hqmm3','classical9','classical4','gru8') for s in (17,29,43) for stage in ('initial','final')}
 assert len(report['created_files'])==28 and {Path(f['path']).name for f in report['created_files']}==expected_names
 for f in report['created_files']:assert Path(f['path']).parent==source and sha(f['path'])==f['sha256']
 assert sha(pm['data']['path'])==pm['data']['sha256'];data=torch.load(pm['data']['path'],map_location='cpu',weights_only=True);dev=data['development'];expected=independent_oracle(*[dev[k].numpy() for k in ('actions','outcomes','visible')]);assert np.max(np.abs(expected-dev['oracle'].numpy()))<1e-9
 c=json.loads((root/'config.json').read_text());assert len(report['arms'])==12;keys={(e['kind'],e['seed']) for e in report['arms']};assert keys=={(k,s) for k in c['arms'] for s in c['seeds']}
 for seed in c['seeds']:
  indices=torch.load(source/f'batches_{seed}.pt',weights_only=True);expected=torch.randint(256,(c['updates'],32),generator=torch.Generator().manual_seed(seed+100000));assert torch.equal(indices,expected)
 results=[];scores={};maxpred=maxmetric=0.
 for e in report['arms']:
  assert len(e['losses'])==len(e['gradient_norms'])==len(e['step_seconds'])==500
  assert np.isfinite(e['losses']).all() and np.isfinite(e['gradient_norms']).all() and np.isfinite(e['step_seconds']).all() and min(e['step_seconds'])>0
  path=Path(e['checkpoint']['path']);assert path.name==f"{e['kind']}_{e['seed']}_final.pt";assert path.parent==source and sha(path)==e['checkpoint']['sha256'];saved=torch.load(path,map_location='cpu',weights_only=True);model=create(e['kind']);model.load_state_dict(saved['model'])
  with torch.no_grad():p=model(*[dev[k] for k in ('actions','outcomes','visible')]);nll(p,dev['outcomes'])
  torch.testing.assert_close(p,saved['predictions'],atol=1e-9,rtol=1e-9);maxpred=max(maxpred,float((p-saved['predictions']).abs().max()));z=score(saved['predictions'].numpy(),dev)
  for metric in ('kl','nll','brier'):
   delta=float(np.max(np.abs(z[metric]-np.asarray(e['metrics'][metric]))));assert delta<1e-9;maxmetric=max(maxmetric,delta)
  # Independently replay initial/final common two-history response.
  aa=torch.ones((2,24),dtype=torch.long);yy=torch.zeros_like(aa);yy[1,0]=1;vv=torch.zeros_like(aa,dtype=torch.bool);vv[:,0]=True
  for label,state in [('initial',torch.load(source/f"{e['kind']}_{e['seed']}_initial.pt",map_location='cpu',weights_only=True)),('final',saved['model'])]:
   model.load_state_dict(state)
   with torch.no_grad():pp=model(aa,yy,vv).numpy()
   tv=np.abs(pp[0]-pp[1]).sum(-1)/2;assert np.max(np.abs(tv-np.asarray(e[label+'_memory']['per_horizon_tv'])))<1e-9
  assert abs(float(z['primary'].mean())-e['metrics']['primary_kl'])<1e-9 and np.max(np.abs(z['primary']-np.asarray(e['metrics']['primary_per_trajectory'])))<1e-9
  assert abs(float(np.mean(e['step_seconds']))-e['mean_step_seconds'])<1e-9
  torch.manual_seed(e['seed']);fresh=create(e['kind']).state_dict();initial=torch.load(source/f"{e['kind']}_{e['seed']}_initial.pt",map_location='cpu',weights_only=True);assert fresh.keys()==initial.keys() and all(torch.equal(fresh[k],initial[k]) for k in fresh)
  for label in ('initial','final'):assert abs(sum(e[label+'_memory']['per_horizon_tv'])-e[label+'_memory']['sum_tv'])<1e-9
  scores[(e['kind'],e['seed'])]=z['primary'];results.append({'kind':e['kind'],'seed':e['seed'],'primary_kl':float(z['primary'].mean()),'kl_visible':float(z['kl'][dev['visible'].numpy()].mean()),'kl_initial':float(z['kl'][:,:4].mean()),'kl_late':float(z['kl'][:,17:].mean()),'kl_missing':float(z['kl'][:,8:16].mean()),'kl_return':float(z['kl'][:,16].mean()),'nll_all':float(z['nll'].mean()),'mean_step_seconds':e['mean_step_seconds'],'per_trajectory':z['primary'].tolist()})
 uniform_scores=score(np.full((128,24,4),.25),dev);oracle_scores=score(dev['oracle'].numpy(),dev)
 for name,z in [('uniform',uniform_scores),('oracle',oracle_scores)]:
  for metric in ('kl','nll','brier'):assert np.max(np.abs(z[metric]-np.asarray(report[name][metric])))<1e-9
  assert abs(z['primary'].mean()-report[name]['primary_kl'])<1e-9
 uniform=uniform_scores['primary'];rng=np.random.default_rng(41001);resamples=rng.integers(0,128,size=(500,128));paired=[]
 for competitor in ('classical9','classical4','gru8'):
  differences=np.stack([scores[('hqmm3',s)]-scores[(competitor,s)] for s in c['seeds']]);trajectory=differences.mean(0);boots=trajectory[resamples].mean(1)
  paired.append({'contrast':'hqmm3-minus-'+competitor,'mean':float(differences.mean()),'seed_means':differences.mean(1).tolist(),'seed_sd':float(differences.mean(1).std(ddof=1)),'conditional_trajectory_bootstrap95':np.quantile(boots,[.025,.975]).tolist(),'per_trajectory_seed_mean':trajectory.tolist()})
 competence={}
 for kind in ('classical9','gru8'):
  values=np.array([scores[(kind,s)].mean() for s in c['seeds']]);competence[kind]=bool(np.median(values)<=.1 and np.median(values)<=.75*uniform.mean() and np.all(values<uniform.mean()))
 result={'status':'passed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json'),'max_prediction_replay_abs':maxpred,'max_independent_metric_abs':maxmetric,'arms':results,'paired':paired,'classical_competence':competence,'uniform_primary_kl':float(uniform.mean()),'elapsed_seconds':time.monotonic()-start,'max_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
 (out/'report.json').write_text(json.dumps(result,indent=2,allow_nan=False));print(json.dumps({k:result[k] for k in ('status','classical_competence','paired')}))
if __name__=='__main__':main()
