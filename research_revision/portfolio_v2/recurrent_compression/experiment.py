"""Fixed own-state histories and forecast branches; references only score outputs."""
import math,time
import numpy as np
import tensor,mixture,j3_reference as ref
from records import Trace
import diagnostics
ARMS=('exact','purified2','purified4','mixture2','mixture4')

def initial(n,arm):
 if arm=='exact':
  q=np.zeros(6**n);q[np.ravel_multi_index(np.arange(n)*6//n,(6,)*n)]=1.;return [q]
 return tensor.initial(n) if arm.startswith('purified') else list(mixture.initial(n))
def kind(arm):return 'exact' if arm=='exact' else 'tensor' if arm.startswith('purified') else 'mixture'
def decode(state,arm):return state[0].copy() if arm=='exact' else tensor.dense(state) if arm.startswith('purified') else mixture.dense(state)
def query(state,arm,g):return ref.readout(np.array(state),g)[0] if arm=='exact' else tensor.query(state,g) if arm.startswith('purified') else mixture.query(state,g)

def run_case(n,seed,ci,data,deadline,progress,only_arms=ARMS):
 g=ref.geometry(n);outside,inside,gap=ref.CONDITIONS[ci];p=np.full(6,outside);p[[2,3]]=inside
 row=(seed-63001)*4+ci;assert data['case'][row].tolist()==[seed,ci];observations=data['observations'][row]
 trace=Trace();result=dict(n=n,seed=seed,condition=ci,arms={},observations=observations.tolist(),gap=gap,p=p.tolist());worktimes=[]
 truth=[];q=initial(n,'exact')[0]
 for t in range(16):
  q=ref.step(q,ref.commands(n,t),g)
  if not(gap and 5<=t+1<=8):q*=ref.likelihood(observations[t],p,g);q/=q.sum()
  truth.append(q.copy())
 assert np.max(abs(np.array(truth)[np.array(ref.ORIGINS)-1]-data['q'][row]))<=1e-10
 def step(state,state_id,arm,operation,arg,context):
  diagnostics.context(case=[n,seed,ci],arm=arm,operation=operation,phase=context,component="update",site=None)
  deadline();begin=time.perf_counter();bytes_before=trace.total;arrays_before=len(trace.arrays)
  try:
   if arm=='exact':
    q=state[0];evidence=None
    if operation=='action':post=ref.step(q,np.array(arg),g)
    else:
     raw=q*ref.likelihood(np.array(arg),p,g);evidence=float(raw.sum());assert evidence>0 and np.isfinite(evidence);post=raw/evidence
    out=[post];post_id=trace.state('exact',out);record=dict(kind='exact',operation=operation,arg=list(map(int,arg)),evidence=evidence,post=post_id,seconds=time.perf_counter()-begin)
   else:
    f=tensor.advance if arm.startswith('purified') else mixture.advance
    out,post_id,record=f(state,operation,arg,p,int(arm[-1]),trace)
   record['input']=state_id;record['context']=context
   worktimes.append(dict(n=n,arm=arm,operation=operation,seconds=time.perf_counter()-begin,trace_bytes=trace.total-bytes_before,trace_arrays=len(trace.arrays)-arrays_before))
   return out,post_id,record
  except tensor.SupportFailure as error:
   # Only actual lost evidence is a scientific support failure; an inexplicable numerical zero halts.
   old=decode(state,arm);mass=float((old*ref.likelihood(np.array(arg),p,g)).sum()) if operation=='sensor' else None
   assert mass==0.,('unexpected numerical failure',str(error),mass,context)
   return None,None,dict(failure=str(error),kind=kind(arm),input=state_id,operation=operation,arg=list(map(int,arg)),context=context,evidence=mass)
 for arm in only_arms:
  state=initial(n,arm);sid=trace.state(kind(arm),state);record=dict(initial=sid,history=[],forecasts=[],failures=[]);result['arms'][arm]=record;alive=True
  for t in range(1,17):
   deadline()
   if not alive:break
   hist=dict(t=t,operations=[]);record['history'].append(hist)
   for operation,arg in [('action',ref.commands(n,t-1)),*([('sensor',observations[t-1])] if not(gap and 5<=t<=8) else [])]:
    state,sid,entry=step(state,sid,arm,operation,arg,dict(phase='history',t=t));hist['operations'].append(entry)
    if state is None:record['failures'].append(entry);alive=False;break
   if not alive:break
   hist['post']=sid;start=time.perf_counter();q=decode(state,arm);hist['state_tv']=float(.5*abs(q-truth[t-1]).sum());hist['decoded']=trace.array(q);worktimes.append(dict(n=n,arm=arm,operation='diagnostic_decode',seconds=time.perf_counter()-start))
   assert np.isfinite(q).all() and q.min()>=-1e-10 and abs(q.sum()-1)<=1e-10
   if t not in ref.ORIGINS:continue
   oi=ref.ORIGINS.index(t)
   for plan in range(2):
    future=[a.copy() for a in state];fid=sid;forecast=dict(origin=t,plan=plan,initial=sid,operations=[],queries=[]);record['forecasts'].append(forecast)
    for h in range(1,5):
     u=np.zeros(n,dtype=int) if plan==0 else ref.commands(n,h-1)
     future,fid,entry=step(future,fid,arm,'action',u,dict(phase='forecast',origin=t,plan=plan,h=h));forecast['operations'].append(entry)
     if future is None:record['failures'].append(entry);break
     if h not in [1,2,4]:continue
     begin=time.perf_counter();pred=query(future,arm,g);elapsed=time.perf_counter()-begin;worktimes.append(dict(n=n,arm=arm,operation='readout',seconds=elapsed))
     assert np.isfinite(pred).all() and pred.min()>=-1e-10 and abs(pred.sum()-1)<=1e-10
     target=data['forecasts'][row,oi,0,plan,[1,2,4].index(h)];tv=float(.5*abs(pred-target).sum());forecast['queries'].append(dict(h=h,state=fid,prediction=trace.array(pred),tv=tv,seconds=elapsed))
  progress('case_arm',n=n,seed=seed,condition=ci,arm=arm,failures=len(record['failures']))
 result['worktimes']=worktimes;return trace,result

def summarize(cases):
 assert [(c['n'],c['seed'],c['condition']) for c in cases]==[(n,s,c) for n in [2,3,4] for s in range(63001,63017) for c in range(4)]
 byn={};all_complete=True
 for n in [2,3,4]:
  rows=sorted([r for r in cases if r['n']==n],key=lambda r:(r['seed'],r['condition']));assert len(rows)==64
  values=np.full((16,4,5),np.nan);failures={a:[] for a in ARMS};per_horizon={a:[] for a in ARMS}
  for row in rows:
   si=row['seed']-63001;ci=row['condition']
   for ai,arm in enumerate(ARMS):
    r=row['arms'][arm];v=[q['tv'] for f in r['forecasts'] for q in f['queries']]
    if r['failures'] or len(v)!=24:failures[arm].append(dict(seed=row['seed'],condition=ci,failures=r['failures']));all_complete=False
    else:values[si,ci,ai]=np.mean(v)
    per_horizon[arm].append(dict(seed=row['seed'],condition=ci,queries=[dict(origin=f['origin'],plan=f['plan'],h=q['h'],tv=q['tv']) for f in r['forecasts'] for q in f['queries']]))
  means={a:(float(values[:,:,i].mean()) if np.isfinite(values[:,:,i]).all() else None) for i,a in enumerate(ARMS)}
  seedmeans={a:([float(v) for v in values[:,:,i].mean(1)] if np.isfinite(values[:,:,i]).all() else None) for i,a in enumerate(ARMS)}
  conditions={a:([float(v) for v in values[:,:,i].mean(0)] if np.isfinite(values[:,:,i]).all() else None) for i,a in enumerate(ARMS)}
  byn[str(n)]=dict(mean_tv=means,per_seed_tv=seedmeans,per_condition_tv=conditions,failures=failures,queries=per_horizon)
 primary=byn['4'];a=primary['per_seed_tv']['purified2'];b=primary['per_seed_tv']['mixture2'];decision=False;interval=None;delta=None
 if a is not None and b is not None:
  diff=np.array(a)-np.array(b);delta=float(diff.mean());rng=np.random.default_rng(73021);sample=rng.integers(0,16,(10000,16));interval=np.quantile(diff[sample].mean(1),[.025,.975]).tolist();decision=bool(-delta>=max(.002,.1*float(np.mean(b))) and interval[1]<0)
 return dict(by_n=byn,all_arms_all_cases_complete=all_complete,primary_passed=decision,primary_delta=delta,primary_bootstrap95=interval,independent_seed_blocks=16,case_count=192,scope='Reused development known-dynamics positive-recurrence comparison; no quantum-specific or visual/planning superiority')
