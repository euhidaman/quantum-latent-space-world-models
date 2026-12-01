"""Initial-frame calibration screen. No model fitting or new data."""
import hashlib,json,os,resource,sys,time,traceback
from pathlib import Path
import numpy as np
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def solve(x,y,audit=False):
 x=np.c_[x,np.ones(len(x))];rank=int(np.linalg.matrix_rank(x));cond=float(np.linalg.cond(x))
 if rank!=3 or cond>1e8:return None,rank,cond if np.isfinite(cond) else None
 # Independent normal-equation reconstruction for audit; producer SVD least squares.
 b=np.linalg.solve(x.T@x,x.T@y) if audit else np.linalg.lstsq(x,y,rcond=None)[0]
 return b,rank,cond
def analyze(obs,audit=False):
 train=[e for e in obs if e['split']=='train'];dev=[e for e in obs if e['split']!='train']
 assert len(train)==12 and len(dev)==4 and len({e['episode'] for e in obs})==16
 x=np.array([e['centroids'][0] for e in train]);y=np.array([e['states'][0] for e in train]);b,rank,cond=solve(x,y,audit)
 out={'rank':rank,'condition':cond,'coefficients':None if b is None else b.tolist(),'episodes':[],'loo':[]}
 if b is None:return {**out,'gain_screen':'inconclusive_calibration'}
 for i in range(12):
  keep=np.arange(12)!=i;bb,rr,cc=solve(x[keep],y[keep],audit)
  out['loo'].append({'episode':train[i]['episode'],'rank':rr,'condition':cc,'error':None if bb is None else ((np.r_[x[i],1]@bb-y[i])**2).tolist()})
 for e in obs:
  s=np.asarray(e['states']);c=np.asarray(e['centroids']);a=np.asarray(e['actions'])[:49]
  assert s.shape==(50,2) and c.shape==(51,2) and a.shape==(49,2)
  visual=np.c_[c,np.ones(51)]@b
  ds=s[1:]-s[:-1];dv=visual[1:50]-visual[:49]
  def err(delta):
   return {str(g):[float(np.dot(v-g*u,v-g*u)/2) for v,u in zip(delta,a)] if audit else np.mean((delta-g*a)**2,1).tolist() for g in (1,2)}
  se,ve=err(ds),err(dv)
  def winner(z):
   p,q=z['1'][0],z['2'][0]
   return 1 if p<q and p<=q/10 else 2 if q<p and q<=p/10 else None
  out['episodes'].append({'episode':e['episode'],'split':e['split'],'initial_mapping_rmse':float(np.sqrt(np.mean((visual[0]-s[0])**2))), 'state_displacements':ds.tolist(),'visual_displacements':dv.tolist(),'actions':a.tolist(),'state_errors':se,'visual_errors':ve,'mean_state_errors':{k:float(np.mean(v)) for k,v in se.items()},'mean_visual_errors':{k:float(np.mean(v)) for k,v in ve.items()},'first_state_gain':winner(se),'first_visual_gain':winner(ve)})
 d=[e for e in out['episodes'] if e['split']!='train']
 out['initial_mapping_pass']=all(e['initial_mapping_rmse']<=.1 for e in d)
 out['different_first_gain_pass']=all(e['first_state_gain'] and e['first_visual_gain'] and e['first_state_gain']!=e['first_visual_gain'] for e in d)
 out['gain_screen']='necessary_conditions_met' if out['initial_mapping_pass'] and out['different_first_gain_pass'] else 'inconclusive'
 return out
def compare(a,b):
 if isinstance(a,dict):assert a.keys()==b.keys();return max([compare(a[k],b[k]) for k in a] or [0])
 if isinstance(a,list):assert len(a)==len(b);return max([compare(x,y) for x,y in zip(a,b)] or [0])
 if isinstance(a,float):assert np.isclose(a,b,atol=1e-8,rtol=1e-9),(a,b);return abs(a-b)
 assert a==b,(a,b);return 0

def fixtures():
 obs=[]
 for i in range(16):
  initial=np.array([i%4,i//4],float);a=np.tile([.2,-.1],(50,1));states=initial+np.arange(50)[:,None]*a;centroids=initial+2*np.arange(51)[:,None]*a[0]
  obs.append({'episode':i,'split':'train' if i<12 else 'validation','states':states.tolist(),'actions':a.tolist(),'centroids':centroids.tolist()})
 x=analyze(obs);assert x['gain_screen']=='necessary_conditions_met'
 for e in obs:e['states']=[e['states'][0]]*50;e['centroids']=[e['centroids'][0]]*51;e['actions']=[[0.,0.]]*50
 assert analyze(obs)['gain_screen']=='inconclusive'
 for e in obs:e['centroids']=[[0.,0.]]*51
 z=analyze(obs);assert z['gain_screen']=='inconclusive_calibration';json.dumps(z,allow_nan=False)
 return {'known_different_gains':True,'zero_ties_inconclusive':True,'rank_deficient_serializes':True}

def main():
 t=time.monotonic();root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(m['output_directory']);assert out.resolve()==out
 for k,v in m['sha256'].items():assert sha(root/k)==v
 asset=m['observations'];assert sha(asset['path'])==asset['sha256'];obs=json.loads(Path(asset['path']).read_text())['observations']
 result=analyze(obs,m['task']=='audit')
 checks={'fixtures':fixtures(),'input_integrity':True,'all_16_episodes':len(obs)==16}
 if m['task']=='audit':
  p=Path(m['producer_report']['path']);assert sha(p)==m['producer_report']['sha256'];producer=json.loads(p.read_text());target=m['target']
  for label in ('manifest','allocation','accounting'):assert sha(target[label]['path'])==target[label]['sha256']
  assert producer['job_id']==target['job_id'] and producer['manifest_sha256']==target['manifest']['sha256']
  allocation=json.loads(Path(target['allocation']['path']).read_text());assert allocation['status']=='passed' and allocation['job_id']==target['job_id']
  original=json.loads(Path(target['manifest']['path']).read_text());assert original['request']==target['request']
  receipt=json.loads(Path(target['accounting']['path']).read_text());fields=receipt['sacct_stdout'].strip().split('|');assert fields[0]==target['job_id'] and fields[1]=='euhid' and fields[2]==target['request']['account'] and fields[3] in ('cpubase_bycore_b1','cpubackfill') and fields[4]=='COMPLETED' and fields[6]=='1' and fields[8]=='0:0'
  checks['producer_provenance_bound']=True;checks['maximum_recomputed_difference']=compare(producer['analysis'],result)
 report={'status':'passed','job_id':os.environ['SLURM_JOB_ID'],'task':m['task'],'analysis':result,'checks':checks,'elapsed_seconds':time.monotonic()-t,'max_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'observations_sha256':asset['sha256'],'manifest_sha256':sha(root/'manifest.json')}
 with (out/'report.json').open('x') as f:json.dump(report,f,indent=2,allow_nan=False)
 print(json.dumps({'status':'passed','gain_screen':result['gain_screen'],'job_id':report['job_id']}))
if __name__=='__main__':main()
