"""Fixed J5 compact inference correctness/profile; all numeric work through Slurm."""
import json,time
import numpy as np
import core,reference as ref
from runtime import OUT,deadline,main,progress,storage
TOL=1e-10
P=np.array([.95,.95,.05,.05,.75,.25])

CONTEXT={'stage':'startup'}
def close(a,b):
 a=np.asarray(a);b=np.asarray(b)
 valid=a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all()
 error=float(np.max(abs(a-b))) if valid else None
 if not valid or error>TOL:
  progress('numerical_discrepancy',context=CONTEXT,shape_a=list(a.shape),shape_b=list(b.shape),maximum_error=error)
  raise AssertionError(('J5 numeric discrepancy',CONTEXT,error))
 return error

def work():
 arrays={};records=[];maximum=0.;timings={'purified':0.,'classical':0.,'dense_reference':0.};counter=0
 def state(a,g,q,meta):
  nonlocal counter,maximum
  deadline();idx=f's{counter}';counter+=1;CONTEXT.clear();CONTEXT.update(record=idx,**meta)
  values={}
  for kind,cs,flag in [('purified',a,True),('classical',g,False)]:
   close(core.norm(cs,flag),1.)
   if not flag:assert min(float(c.min()) for c in cs)>=0
   begin=time.monotonic();reads=np.stack([core.readout(cs,c,flag) for c in [0,2]])
   timings[kind]+=time.monotonic()-begin
   assert reads.min()>=-TOL;close(reads.sum(1),np.ones(2))
   expected=np.stack([ref.readout(q,len(cs),c) for c in [0,2]])
   maximum=max(maximum,close(reads,expected))
   arrays[idx+'_'+kind+'_readout']=reads
   for i,c in enumerate(cs):arrays[f'{idx}_{kind}_core{i}']=c.copy()
   if len(cs)<=3:
    d=core.diagonal(cs,flag);maximum=max(maximum,close(d,q));arrays[idx+'_'+kind+'_diagonal']=d
   values[kind]=core.stats(cs)
  arrays[idx+'_reference']=q.copy();records.append(dict(key=idx,**meta,profiles=values))
 def update(cs,arg,flag,kind,operation):
  begin=time.monotonic();v=core.predict(cs,arg,flag) if operation=='action' else core.condition(cs,arg,P,flag)
  timings[kind]+=time.monotonic()-begin;return v
 for n in [2,3,4]:
  for seed in [71011,71013]:
   p,a0,g0=core.initial(n,seed);arrays[f'initial_{n}_{seed}']=p
   for history in ['H1','H2']:
    progress('case',n=n,seed=seed,history=history)
    a=[c.copy() for c in a0];g=[c.copy() for c in g0];q=ref.initial(p)
    meta=dict(n=n,seed=seed,history=history,operation='initial');state(a,g,q,meta)
    observations=[np.array([1,0,0,0,0,0]),np.zeros(6,dtype=int)] if history=='H1' else [np.array([int(c<n) for c in range(6)])]
    for t,y in enumerate(observations):
     u=core.action(n,t);a=update(a,u,True,'purified','action');g=update(g,u,False,'classical','action')
     b=time.monotonic();q=ref.step(q,u);timings['dense_reference']+=time.monotonic()-b
     state(a,g,q,dict(n=n,seed=seed,history=history,operation='action',u=u.tolist(),t=t))
     a,za,widtha=update(a,y,True,'purified','sensor');g,zg,widthg=update(g,y,False,'classical','sensor')
     b=time.monotonic();q,zq=ref.condition(q,y,P,n);timings['dense_reference']+=time.monotonic()-b
     maximum=max(maximum,close([za,zg],[zq,zq]));assert a is not None and g is not None
     state(a,g,q,dict(n=n,seed=seed,history=history,operation='sensor',y=y.tolist(),t=t,z=[za,zg,zq],count_widths=widtha));assert widtha==widthg
    for h in [1,2]:
     u=np.zeros(n,dtype=int);a=update(a,u,True,'purified','action');g=update(g,u,False,'classical','action');q=ref.step(q,u)
     state(a,g,q,dict(n=n,seed=seed,history=history,operation='future_action',u=u.tolist(),h=h))
 # Full-law checks are distinct from practical performance observations.
 completeness={}
 for n in [2,3,4]:
  CONTEXT.clear();CONTEXT.update(stage='sensor_completeness',n=n)
  deadline();ys=ref.outcomes(n);total=sum(ref.likelihood(n,np.array(y),P) for y in ys)
  completeness[str(n)]=dict(outcome_count=len(ys),dense_max_error=close(total,np.ones(6**n)))
 p,a,g=core.initial(2,71011);mass=[0.,0.];law=[]
 for yi,y in enumerate(ref.outcomes(2)):
  deadline();CONTEXT.clear();CONTEXT.update(stage='compact_sensor_law',outcome=yi,y=list(y));entry=dict(y=list(y),z=[])
  for j,(cs,flag) in enumerate([(a,True),(g,False)]):
   out,z,_=core.condition(cs,np.array(y),P,flag);mass[j]+=z;entry["z"].append(z)
   assert out is not None
   for i,c in enumerate(out):arrays[f"law{yi}_{j}_core{i}"]=c.copy()
  law.append(entry)
 close(mass,[1,1]);completeness['2']['compact_mass']=mass
 inv={};CONTEXT.clear();CONTEXT.update(stage='invariants')
 for kind,cs,flag in [('purified',a,True),('classical',g,False)]:
  missing,zm,_=core.condition(cs,None,P,flag);zero,zz,_=core.condition(cs,np.zeros(6,dtype=int),P,flag)
  for x,y in zip(cs,missing):assert np.array_equal(x,y)
  gap=float(np.max(abs(core.readout(missing,0,flag)-core.readout(zero,0,flag))));assert gap>1e-8
  impossible,zi,_=core.condition(cs,np.array([3,0,0,0,0,0]),P,flag);assert impossible is None and zi==0
  moved=core.predict(cs,core.action(2,0),flag);idle=core.predict(cs,np.zeros(2,dtype=int),flag)
  actiongap=float(np.max(abs(core.readout(moved,0,flag)-core.readout(idle,0,flag))));assert actiongap>1e-8
  inv[kind]=dict(missing_zero_gap=gap,action_gap=actiongap,missing_normalizer=zm,zero_normalizer=zz,impossible_mass=zi)
 signed=[c.copy() for c in a];signed[0]*=-1;close(core.readout(signed,0,True),core.readout(a,0,True))
 gauged=[c.copy() for c in a];v=np.array([-1.,2.]);gauged[0]*=v;gauged[1]/=v[:,None,None,None]
 close(core.norm(gauged,True),core.norm(a,True));close(core.readout(gauged,0,True),core.readout(a,0,True))
 storage(sum(v.nbytes for v in arrays.values())+2000000);np.savez(OUT/'states.npz',**arrays)
 (OUT/'states.json').write_text(json.dumps(records,indent=2));(OUT/'sensor_checks.json').write_text(json.dumps(law,indent=2));progress('complete',states=len(records))
 return dict(scope='Exact compact interface; no compression or learned advantage; n4 partial readouts only',records=len(records),fixtures=12,maximum_error=maximum,completeness=completeness,invariants=inv,global_sign=True,internal_gauge=True,component_seconds=timings,timing_scope='purified/classical: action,conditioning and declared count readouts only; dense_reference: history action/conditioning only. Excludes diagnostic diagonals, reference queries/future predictions, setup, serialization and shared checks. Runner/allocation time includes everything.',max_core_entries=max(max(x['max_core_entries'] for x in v['profiles'].values()) for v in records),max_state_bytes=max(max(x['core_bytes'] for x in v['profiles'].values()) for v in records),largest_explicit_array_bytes=core.PEAK)
main(work)
