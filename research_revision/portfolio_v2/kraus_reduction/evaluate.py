"""J6 fixed exact reduction, causal recurrence and exploratory matched timings."""
import json,time
from pathlib import Path
import numpy as np
import inference as inf,reference as ref
from reduction import reduce
from runtime import M,OUT,target,deadline,main,progress,storage
P=np.array([.95,.95,.05,.05,.75,.25]);MAX=0.;CONTEXT={}
def close(a,b):
 global MAX
 a=np.asarray(a);b=np.asarray(b);valid=a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all()
 e=float(np.max(abs(a-b))) if valid else None
 if not valid or e>1e-10:
  progress('numerical_discrepancy',context=CONTEXT,error=e);raise AssertionError((CONTEXT,e))
 MAX=max(MAX,e);return e

def work():
 m,_=target(M['reference_target']);src=Path(m['output_directory']);z=dict(np.load(src/'states.npz',allow_pickle=False));old=json.loads((src/'states.json').read_text())
 arrays={};records=[];active={};timings=[];extras=[]
 def save(pre,meta,expected=None):
  deadline();key=meta['key'];CONTEXT.clear();CONTEXT.update(meta)
  post,details=reduce(pre)
  for item in details:close(item['gram_error'],0.)
  inf.validate(pre,True);inf.validate(post,True);close(inf.norm(post,True),1.)
  reads=np.stack([inf.readout(post,c,True) for c in [0,2]]);assert reads.min()>=-1e-10;close(reads.sum(1),[1.,1.])
  arrays[key+'_readout']=reads
  for label,cs in [('pre',pre),('post',post)]:
   for i,c in enumerate(cs):arrays[f'{key}_{label}{i}']=c.copy()
  if len(post)<=3:arrays[key+'_diagonal']=inf.diagonal(post,True)
  if expected is not None:
   close(reads,np.stack([ref.readout(expected,len(post),c) for c in [0,2]]))
   if len(post)<=3:close(arrays[key+'_diagonal'],expected)
  row=dict(**meta,reductions=details,pre_bytes=sum(c.nbytes for c in pre),post_bytes=sum(c.nbytes for c in post))
  return post,row
 for row in old:
  n=row['n'];group=(n,row['seed'],row['history']);key=row['key'];op=row['operation'];begin=time.perf_counter()
  if op=='initial':pre=[z[f'{key}_purified_core{i}'].copy() for i in range(n)]
  elif op in ['action','future_action']:pre=inf.predict(active[group],row['u'],True)
  else:
   pre,mass,widths=inf.condition(active[group],row['y'],P,True);close(mass,row['z'][0]);assert widths==row['count_widths']
  update_time=time.perf_counter()-begin
  post,rec=save(pre,dict(key=key,n=n,seed=row['seed'],history=row['history'],operation=op),z[key+'_reference'])
  rec['update_seconds']=update_time;rec['normalizer']=mass if op=='sensor' else None
  rec['unreduced_bytes']=row['profiles']['purified']['core_bytes'];rec['classical_bytes']=row['profiles']['classical']['core_bytes'];active[group]=post;records.append(rec)
  close(arrays[key+'_readout'],z[key+'_classical_readout'])
  arms=[(post,True),([z[f'{key}_purified_core{i}'] for i in range(n)],True),([z[f'{key}_classical_core{i}'] for i in range(n)],False)]
  for cs,flag in arms:
   for cell in [0,2]:inf.readout(cs,cell,flag)
  # Fixed cyclic order [r%3,(r+1)%3,(r+2)%3], five repetitions per aligned state.
  for rep in range(5):
   for offset in range(3):
    arm=(rep+offset)%3;cs,flag=arms[arm];begin=time.perf_counter();reads=np.stack([inf.readout(cs,c,flag) for c in [0,2]]);elapsed=time.perf_counter()-begin
    close(reads,arrays[key+'_readout']);timings.append(dict(key=key,repetition=rep,order=offset,arm=arm,seconds=elapsed))
  progress('state',key=key,post_bytes=rec['post_bytes'])
 # Fixed zero/rank-deficient gauge case, not a stochastic performance replicate.
 rng=np.random.default_rng(72011);base=[rng.normal(size=(1,6,7,2)),rng.normal(size=(2,6,7,1))];base[0][:,0]=0.;base[0][:,:,:,1]=base[0][:,:,:,0];base[0]/=np.sqrt(inf.norm(base,True))
 q=inf.diagonal(base,True)
 for label in ['rank_deficient','gauged']:
  cs=[c.copy() for c in base]
  if label=='gauged':cs[0]*=np.array([-1.,2.]);cs[1]/=np.array([-1.,2.])[:,None,None,None]
  _,rec=save(cs,dict(key=label,operation=label),q);extras.append(rec)
 a=np.zeros((1,6,2,1));a[0,0,0,0]=np.sqrt(.4);a[0,1,1,0]=np.sqrt(.6)
 post,rec=save([a],dict(key='density',operation='density'),np.array([.4,.6,0,0,0,0]));rho0=a[0,:,:,0]@a[0,:,:,0].T;rho1=post[0][0,:,:,0]@post[0][0,:,:,0].T
 gap=float(np.linalg.norm(rho0-rho1));assert gap>1e-8;arrays['rho_pre']=rho0;arrays['rho_post']=rho1;rec['density_frobenius_gap']=gap;extras.append(rec)
 cs=[z[f's0_purified_core{i}'].copy() for i in range(2)];q=z['s0_reference'].copy()
 for j,(op,arg) in enumerate([('initial',None),('action',[1,-1]),('sensor',[0,1,0,0,0,0]),('action',[1,0])]):
  mass=None
  if op=='action':cs=inf.predict(cs,arg,True);q=ref.step(q,arg)
  elif op=='sensor':cs,mass,_=inf.condition(cs,arg,P,True);q,zq=ref.condition(q,arg,P,2);close(mass,zq)
  cs,rec=save(cs,dict(key=f'fresh{j}',operation=op,arg=arg),q);rec['normalizer']=mass;extras.append(rec)
 storage(sum(a.nbytes for a in arrays.values())+2000000);np.savez(OUT/'states.npz',**arrays)
 for name,value in [('states',records),('extras',extras),('timings',timings)]:(OUT/(name+'.json')).write_text(json.dumps(value,indent=2,allow_nan=False))
 target(M['reference_target'])
 return dict(records=len(records),supplementary=len(extras),maximum_error=MAX,matched_timing_samples=len(timings),timing_order='(repetition+offset)%3; offset0,1,2; repetition0..4',max_post_bytes=max(r['post_bytes'] for r in records),max_pre_bytes=max(r['pre_bytes'] for r in records),reduction_seconds=sum(d['reduction_seconds'] for r in records for d in r['reductions']),update_seconds=sum(r['update_seconds'] for r in records),reduction_timing_scope='copy or SVD refactorization only; excludes subsequent Gram diagnostics; runner includes all work and RSS includes opaque library workspace',largest_reduction_explicit_array_bytes=max(v for r in records+extras for d in r['reductions'] for k,v in d['explicit_bytes'].items() if k!='working_bound_bytes'),explicit_working_bound_bytes=max(d['explicit_bytes']['working_bound_bytes'] for r in records+extras for d in r['reductions']),scope='Exact diagonal-observable equivalence only; n4 partial queries; readout-only matched timing, no total-speed/learning advantage')
main(work)
