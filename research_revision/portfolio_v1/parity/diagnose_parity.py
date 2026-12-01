import hashlib,json,os,resource,time
from pathlib import Path
import numpy as np
import torch
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def parity(a,y,visible,audit=False):
 if not audit:
  b=np.full((len(a),2),.5);emission=np.array([[.475*(o%2==s)+.0125 for s in range(2)] for o in range(4)]);out=[]
  for t in range(a.shape[1]):
   b=np.where((a[:,t]==1)[:,None],b[:,::-1],b);p=b@emission.T;out.append(p);updated=b*emission[y[:,t]];updated/=updated.sum(1,keepdims=True);b=np.where(visible[:,t,None],updated,b)
 else:
  b=np.full((len(a),4),.25);emission=.95*np.eye(4)+.0125;transition=np.zeros((3,4,4))
  for action in range(3):
   for old in range(4):
    for new in range(4):transition[action,new,old]=.5*((new%2)==((old%2)^(action==1)))
  out=[]
  for t in range(a.shape[1]):
   b=np.sum(transition[a[:,t]]*b[:,None,:],axis=2);p=np.sum(emission[None]*b[:,None,:],axis=2);out.append(p);posterior=emission[y[:,t]]*b;posterior/=posterior.sum(1,keepdims=True);b=np.where(visible[:,t,None],posterior,b)
 return np.stack(out,1)
def components(p,q,audit=False):
 assert np.isfinite(q).all() and q.min()>0 and np.max(abs(q.sum(-1)-1))<1e-9
 pp=np.stack((p[...,0]+p[...,2],p[...,1]+p[...,3]),-1);qq=np.stack((q[...,0]+q[...,2],q[...,1]+q[...,3]),-1)
 if not audit:
  total=np.sum(p*np.log(p/q),-1);part=np.sum(pp*np.log(pp/qq),-1);within=np.zeros_like(total)
  for z in range(2):within+=np.sum(p[...,z::2]*np.log((p[...,z::2]/pp[...,z,None])/(q[...,z::2]/qq[...,z,None])),-1)
 else:
  total=np.sum(p*np.log(p),-1)-np.sum(p*np.log(q),-1);part=np.sum(pp*np.log(pp),-1)-np.sum(pp*np.log(qq),-1);within=np.zeros_like(total)
  for symbol in range(4):within+=p[...,symbol]*(np.log(p[...,symbol])-np.log(pp[...,symbol%2])-np.log(q[...,symbol])+np.log(qq[...,symbol%2]))
 residual=float(np.max(abs(total-part-within)));assert residual<1e-12
 return {'total':total,'parity':part,'within':within},residual
def analyze(data,entries,audit=False):
 d=data['development'];a,y,v=[d[k].numpy() for k in ('actions','outcomes','visible')];truth=d['oracle'].numpy();base=parity(a,y,v,audit);z=y.copy();z[:,8:16]=(z[:,8:16]+1)%4;np.testing.assert_array_equal(parity(a,z,v,audit),base);z=y.copy();z[:,18:]=(z[:,18:]+1)%4;np.testing.assert_array_equal(parity(a,z,v,audit)[:,:19],base[:,:19]);np.testing.assert_allclose(base[:,0],.25,atol=1e-15)
 # Observe symbol0, then neutral action toggles to odd; noise-aware posterior calculation.
 fixture=parity(np.ones((1,2),dtype=int),np.zeros((1,2),dtype=int),np.array([[True,False]]),audit);np.testing.assert_allclose(fixture[0,1],[.024375,.475625,.024375,.475625],atol=1e-14)
 bc,res=components(truth,base,audit);rows=[];allcomponents={};rng=np.random.default_rng(41002);indices=rng.integers(0,128,size=(500,128));bins={'primary':np.arange(4,24),'initial':np.arange(4),'missing':np.arange(8,16),'return':np.array([16]),'late':np.arange(17,24),'visible':np.r_[0:8,16:24]}
 for e in entries:
  path=e['checkpoint']['path'];assert sha(path)==e['checkpoint']['sha256'];q=torch.load(path,map_location='cpu',weights_only=True)['predictions'].numpy();c,rr=components(truth,q,audit);res=max(res,rr);tv=abs(q-base).sum(-1)/2;delta=(c['total']-bc['total'])[:,4:].mean(1);primarytv=float(tv[:,4:].mean());allcomponents[(e['kind'],e['seed'])]=c
  rows.append({'kind':e['kind'],'seed':e['seed'],'components':{k:x.tolist() for k,x in c.items()},'bins':{name:{k:float(x[:,ii].mean()) for k,x in c.items()} for name,ii in bins.items()},'parity_baseline_delta_kl':float(delta.mean()),'mean_tv':primarytv,'tv_per_horizon':tv.mean(0).tolist(),'conditional_bootstrap95':np.quantile(delta[indices].mean(1),[.025,.975]).tolist(),'parity_screen':bool(abs(delta.mean())<=.02 and primarytv<=.10)})
 paired=[]
 for rival in ('classical9','classical4','gru8'):
  differences={key:np.stack([(allcomponents[('hqmm3',s)][key]-allcomponents[(rival,s)][key])[:,4:].mean(1) for s in (17,29,43)]) for key in ('total','parity','within')};means={k:float(x.mean()) for k,x in differences.items()}
  paired.append({'contrast':'hqmm3-minus-'+rival,'means':means,'seed_means':{k:x.mean(1).tolist() for k,x in differences.items()},'parity_fraction':None if abs(means['total'])<1e-8 else means['parity']/means['total']})
 return {'rows':rows,'paired':paired,'parity_baseline':{k:x.tolist() for k,x in bc.items()},'maximum_chain_residual':res,'checks':{'masked_invariance':True,'prefix_causality':True,'first_step_uniform':True,'known_parity_fixture':True}},base

def compare(a,b):
 if isinstance(a,dict):assert a.keys()==b.keys();return max([compare(a[k],b[k]) for k in a] or [0])
 if isinstance(a,list):assert len(a)==len(b);return max([compare(x,y) for x,y in zip(a,b)] or [0])
 if isinstance(a,float):assert np.isclose(a,b,atol=1e-9,rtol=1e-9),(a,b);return abs(a-b)
 assert a==b;return 0

def main():
 start=time.monotonic();torch.set_num_threads(1);root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(m['output_directory']);assert out.resolve()==out
 for f,h in m['sha256'].items():assert sha(root/f)==h
 assert sha(m['data']['path'])==m['data']['sha256'] and sha(m['learning_report']['path'])==m['learning_report']['sha256'];data=torch.load(m['data']['path'],map_location='cpu',weights_only=True);learning=json.loads(Path(m['learning_report']['path']).read_text());entries=learning['arms'];assert len(entries)==12 and {(e['kind'],e['seed']) for e in entries}=={(k,s) for k in ('hqmm3','classical9','classical4','gru8') for s in (17,29,43)}
 result,prediction=analyze(data,entries,m['task']=='audit');checks={}
 if m['task']=='audit':
  target=m['target']
  for k in ('manifest','allocation','accounting','report'):assert sha(target[k]['path'])==target[k]['sha256']
  p=json.loads(Path(target['report']['path']).read_text());assert p['status']=='passed' and p['job_id']==target['job_id'] and p['manifest_sha256']==target['manifest']['sha256'];assert json.loads(Path(target['allocation']['path']).read_text())['status']=='passed'
  fields=json.loads(Path(target['accounting']['path']).read_text())['sacct_stdout'].strip().split('|');assert fields[0]==target['job_id'] and fields[1]=='euhid' and fields[2]=='rrg-lajoiepy_cpu' and fields[3] in ('cpubase_bycore_b1','cpubackfill') and fields[4]=='COMPLETED' and fields[6]=='1' and fields[8]=='0:0'
  checks['maximum_recomputed_difference']=compare(p['analysis'],result);asset=p['predictions'];assert sha(asset['path'])==asset['sha256'];np.testing.assert_allclose(torch.load(asset['path'],weights_only=True).numpy(),prediction,atol=1e-9,rtol=1e-9)
 else:torch.save(torch.from_numpy(prediction),out/'parity_predictions.pt')
 report={'status':'passed','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(root/'manifest.json'),'analysis':result,'checks':checks,'elapsed_seconds':time.monotonic()-start,'max_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
 if m['task']=='produce':report['predictions']={'path':str(out/'parity_predictions.pt'),'sha256':sha(out/'parity_predictions.pt')}
 (out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False));print(json.dumps({'status':'passed','paired':result['paired']}))
if __name__=='__main__':main()
