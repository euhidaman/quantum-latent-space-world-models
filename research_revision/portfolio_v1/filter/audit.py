import hashlib,json,os,time,resource
from pathlib import Path
import numpy as np
import torch
from models import create,nll
from profile_filter import checks
from process import generate
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def independent_oracle(a,y,visible):
 # Explicit8-state quotient, columns index previous state; independent NumPy reduction.
 transition=np.zeros((3,4,8,8),dtype=np.float64)
 for action in range(3):
  for previous in range(8):
   x,bit=divmod(previous,2)
   for flip in (0,1):
    vel=bit^flip;xx=(x+2*vel-1+action-1)%4
    for outcome in range(4):transition[action,outcome,2*xx+vel,previous]+=(.1 if flip else .9)*(.0125+.95*(outcome==xx))
 belief=np.full((len(a),8),.125);ps=[]
 for t in range(a.shape[1]):
  post=(transition[a[:,t]]*belief[:,None,None,:]).sum(-1);p=post.sum(-1);ps.append(p);chosen=post[np.arange(len(a)),y[:,t]]/p[np.arange(len(a)),y[:,t],None]
  belief=np.where(visible[:,t,None],chosen,post.sum(1))
 return np.stack(ps,1)
def main():
 start=time.monotonic();root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(m['output_directory']);target=m['target'];torch.set_num_threads(1)
 for f,h in m['sha256'].items():assert sha(root/f)==h
 for k in ('manifest','allocation','accounting','report'):assert sha(target[k]['path'])==target[k]['sha256']
 report=json.loads(Path(target['report']['path']).read_text());pm=json.loads(Path(target['manifest']['path']).read_text());assert report['status']=='passed' and report['job_id']==target['job_id'] and report['manifest_sha256']==target['manifest']['sha256']
 alloc=json.loads(Path(target['allocation']['path']).read_text());assert alloc['status']=='passed' and alloc['job_id']==target['job_id']
 fields=json.loads(Path(target['accounting']['path']).read_text())['sacct_stdout'].strip().split('|');assert fields[0]==target['job_id'] and fields[1]=='euhid' and fields[2]=='rrg-lajoiepy_gpu' and fields[3] in ('gpubase_bygpu_b1','gpubackfill') and fields[4]=='COMPLETED' and fields[6]=='2' and fields[8]=='0:0'
 source=Path(pm['output_directory']);assert source.resolve()==source and source.is_relative_to('/scratch/euhid/qiwm_nibi')
 expected_arms={'hqmm3','classical9','classical4','gru8'};assert len(report['arms'])==4 and {e['kind'] for e in report['arms']}==expected_arms
 expected_files={'data.pt','dependencies.json'}|{k+suffix for k in expected_arms for suffix in ('_initial.pt','_profile.pt')}
 assert len(report['created_files'])==10 and {Path(f['path']).name for f in report['created_files']}==expected_files
 for f in report['created_files']:assert Path(f['path']).parent==source and sha(f['path'])==f['sha256']
 data=torch.load(source/'data.pt',map_location='cpu',weights_only=True);errors={}
 for name in ('train','development'):
  d=data[name];seed=31001 if name=='train' else 31002;n=256 if name=='train' else 128;assert d['generator_seed']==seed
  regenerated=generate(n,seed);assert d.keys()==regenerated.keys()
  for k,v in regenerated.items():
   if k=='oracle':torch.testing.assert_close(d[k],v,atol=1e-9,rtol=1e-9)
   elif torch.is_tensor(v):assert torch.equal(d[k],v),k
   else:assert d[k]==v
  assert d['actions'].shape==(n,24) and d['outcomes'].shape==(n,24) and d['visible'].shape==(n,24)
  assert (d['actions']>=0).all() and (d['actions']<3).all() and (d['outcomes']>=0).all() and (d['outcomes']<4).all()
  expected=independent_oracle(*[d[k].numpy() for k in ('actions','outcomes','visible')]);delta=float(np.max(np.abs(expected-d['oracle'].numpy())));assert delta<1e-9;errors[name]=delta
 arms=[];batch=[data['train'][k][:32] for k in ('actions','outcomes','visible')]
 for entry in report['arms']:
  assert len(entry['losses'])==len(entry['gradient_norms_before_clip'])==25 and len(entry['step_seconds'])==20
  assert np.isfinite(entry['losses']).all() and np.isfinite(entry['gradient_norms_before_clip']).all() and np.min(entry['gradient_norms_before_clip'])>0 and np.isfinite(entry['step_seconds']).all() and np.min(entry['step_seconds'])>0
  kind=entry['kind'];initial=torch.load(source/(kind+'_initial.pt'),map_location='cpu',weights_only=True);final=torch.load(source/(kind+'_profile.pt'),map_location='cpu',weights_only=True);model=create(kind);model.load_state_dict(initial)
  with torch.no_grad():initial_loss=float(nll(model(*batch),batch[1]))
  assert abs(initial_loss-entry['losses'][0])<1e-9 and torch.equal(final['outcomes'],batch[1])
  model.load_state_dict(final['model'])
  with torch.no_grad():p=model(*batch);score=float(nll(p,batch[1]))
  torch.testing.assert_close(p,final['predictions'],atol=1e-9,rtol=1e-9);assert any(not torch.equal(initial[k],final['model'][k]) for k in initial)
  arms.append({'kind':kind,'prediction_max_abs':float((p-final['predictions']).abs().max()),'initial_nll':initial_loss,'final_nll':score,'weights_changed':True})
 result={'status':'passed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json'),'checks':checks(),'oracle_errors':errors,'arms':arms,'elapsed_seconds':time.monotonic()-start,'max_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
 (out/'report.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
if __name__=='__main__':main()
