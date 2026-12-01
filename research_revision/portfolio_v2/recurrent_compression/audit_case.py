"""Independent complete causal graph and saved forecast audit for J7."""
import itertools,time
import numpy as np
import verify as v
from records import Seen
from collections import Counter
import diagnostics
ARMS=('exact','purified2','purified4','mixture2','mixture4')
def command(n,t):return np.array([[-1,0,1,0][(i+t)%4] for i in range(n)])
def geometry(n):
 grid=np.array(list(itertools.product(range(6),repeat=n)));counts=np.stack([(grid==i).sum(1) for i in range(6)],1);outcomes,index=np.unique(counts,axis=0,return_inverse=True);return outcomes,index

def audit_case(trace,meta,data,deadline):
 assert set(meta)=={'n','seed','condition','arms','observations','gap','p','worktimes'}
 n=meta['n'];seed=meta['seed'];ci=meta['condition'];assert n in [2,3,4] and seed in range(63001,63017) and ci in range(4)
 diagnostics.context(case=[n,seed,ci],component='audit_case',site=None)
 row=(seed-63001)*4+ci;assert data['case'][row].tolist()==[seed,ci]
 outside,inside,gap=[(.95,.05,0),(.95,.05,4),(.75,.25,0),(.75,.25,4)][ci];p=np.full(6,outside);p[2:4]=inside
 assert meta['gap']==gap and meta['p']==p.tolist() and meta['observations']==data['observations'][row].tolist()
 assert set(meta['arms'])==set(ARMS);outcomes,index=geometry(n);assert np.array_equal(data['outcomes'],outcomes)
 gt=np.zeros(6**n);gt[np.ravel_multi_index(np.arange(n)*6//n,(6,)*n)]=1.;truth=[]
 for t in range(1,17):
  gt=v.transition(gt,command(n,t-1))
  if not(gap and 5<=t<=8):gt*=v.like(n,meta['observations'][t-1],p);assert gt.sum()>0;gt/=gt.sum()
  truth.append(gt.copy())
 v.close(np.stack(truth)[np.array([4,8,12,16])-1],data['q'][row]);timings=[];operations=0
 assert set(trace.arrays)=={f'a{i}' for i in range(len(trace.arrays))} and set(trace.states)=={f's{i}' for i in range(len(trace.states))}
 if not isinstance(trace.arrays,Seen):trace.arrays=Seen(trace.arrays)
 if not isinstance(trace.states,Seen):trace.states=Seen(trace.states)
 for key,a in trace.arrays.items():assert a.dtype==np.float64 and np.isfinite(a).all() and a.nbytes<=64*1024**2,key
 state_array_keys=[]
 for key,state in trace.states.items():
  assert set(state)=={'kind','arrays','bytes'} and state['kind'] in ['exact','tensor','mixture'];assert len(set(state['arrays']))==len(state['arrays']);state_array_keys+=state['arrays']
  vals=[dict.__getitem__(trace.arrays,k) for k in state['arrays']];assert state['bytes']==sum(a.nbytes for a in vals)
  if state['kind']=='exact':assert len(vals)==1 and vals[0].shape==(6**n,) and vals[0].min()>=-1e-10;v.close(vals[0].sum(),1.)
  elif state['kind']=='tensor':
   assert len(vals)==n and all(c.ndim==4 and c.shape[1]==6 and min(c.shape)>0 for c in vals)
   assert vals[0].shape[0]==vals[-1].shape[-1]==1 and all(vals[i].shape[-1]==vals[i+1].shape[0] for i in range(n-1))
  else:
   assert len(vals)==2;w,f=vals;assert w.ndim==1 and 0<len(w)<=130 and f.shape==(len(w),n,6) and w.min()>=0 and f.min()>=0;v.close(w.sum(),1.);v.close(f.sum(-1),np.ones((len(w),n)))
 assert len(state_array_keys)==len(set(state_array_keys))
 expected_work=[]
 def decoded(key,arm):
  x=trace.values(key);return x[0] if arm=='exact' else v.dense(x) if arm.startswith('purified') else v.mixture_dense(x)
 def operation(op,arm,expected_input,expected_operation,arg,context):
  nonlocal operations
  diagnostics.context(case=[n,seed,ci],arm=arm,operation=expected_operation,phase=context,component='audit_operation',site=None)
  deadline();start=time.perf_counter();assert op['input']==expected_input and op['operation']==expected_operation and op['arg']==list(map(int,arg)) and op['context']==context
  common={'kind','operation','arg','evidence','input','context'}
  assert op['kind']==('exact' if arm=='exact' else 'tensor' if arm.startswith('purified') else 'mixture')
  if 'failure' in op:
   assert set(op)==common|{'failure'}
   assert expected_operation=='sensor';q=decoded(expected_input,arm);mass=float((q*v.like(n,arg,p)).sum());assert mass==0. and op['evidence']==0. and isinstance(op['failure'],str)
   return None,None
  extra={'post','seconds'}
  if arm.startswith('purified'):extra|={'pre','reduced','rounded','auxiliary_before','auxiliary_after','rounding'}
  if arm.startswith('mixture'):extra|={'omitted_mass','positive_branches','coalesced_components','retained_components'}
  assert set(op)==common|extra
  first=trace.states[op['pre'] if arm.startswith('purified') else op['post']]['arrays'][0];last=trace.states[op['post']]['arrays'][-1]
  newkeys=[f'a{i}' for i in range(int(first[1:]),int(last[1:])+1)]
  expected_work.append(dict(arm=arm,operation=expected_operation,trace_bytes=sum(dict.__getitem__(trace.arrays,k).nbytes for k in newkeys),trace_arrays=len(newkeys),seconds=op['seconds']))
  assert np.isfinite(op['seconds']) and op['seconds']>=0
  if arm=='exact':
   q=decoded(expected_input,arm)
   if expected_operation=='action':q=v.transition(q,arg);assert op['evidence'] is None
   else:raw=q*v.like(n,arg,p);mass=raw.sum();v.close(op['evidence'],mass);q=raw/mass
   v.close(decoded(op['post'],arm),q)
  else:
   q=v.audit_operation(trace,op,p,int(arm[-1]));post=trace.values(op['post']);rank=int(arm[-1])
   if arm.startswith('purified'):assert all(c.shape[0]<=rank and c.shape[-1]<=rank and c.shape[2]<=c.shape[0]*c.shape[-1] for c in post)
   else:assert len(post[0])<=(12*rank**2+6*(n-2)*rank**4)//(1+6*n)
  timings.append(dict(n=n,arm=arm,operation=expected_operation,seconds=time.perf_counter()-start));operations+=1
  return op['post'],q
 for arm in ARMS:
  rec=meta['arms'][arm];assert set(rec)=={'initial','history','forecasts','failures'};first=rec['initial'];point=np.zeros(6**n);point[np.ravel_multi_index(np.arange(n)*6//n,(6,)*n)]=1.;v.close(decoded(first,arm),point)
  st=trace.states[first];assert st['kind']==('exact' if arm=='exact' else 'tensor' if arm.startswith('purified') else 'mixture')
  inputs=trace.values(first)
  if arm.startswith('purified'):assert all(c.shape==(1,6,1,1) for c in inputs)
  elif arm.startswith('mixture'):assert inputs[0].shape==(1,) and inputs[1].shape==(1,n,6)
  sid=first;observed_fail=[];origins={};failed=False
  for ti,hist in enumerate(rec['history'],1):
   assert hist['t']==ti and 1<=ti<=16 and not failed
   ops=[('action',command(n,ti-1))]+([('sensor',np.array(meta['observations'][ti-1]))] if not(gap and 5<=ti<=8) else [])
   assert len(hist['operations'])<=len(ops)
   for j,op in enumerate(hist['operations']):
    sid,q=operation(op,arm,sid,*ops[j],dict(phase='history',t=ti))
    if sid is None:observed_fail.append(op);failed=True;assert j==len(hist['operations'])-1;break
   if failed:assert set(hist)=={'t','operations'};continue
   assert len(hist['operations'])==len(ops) and hist['post']==sid and set(hist)=={'t','operations','post','state_tv','decoded'}
   q=decoded(sid,arm);v.close(trace.arrays[hist['decoded']],q);v.close(hist['state_tv'],.5*abs(q-truth[ti-1]).sum());assert q.min()>=-1e-10;v.close(q.sum(),1.)
   expected_work.append(dict(arm=arm,operation='diagnostic_decode'))
   if ti in [4,8,12,16]:origins[ti]=sid
  if not failed:assert len(rec['history'])==16
  expected_branches=[(o,plan) for o in sorted(origins) for plan in [0,1]];assert len(rec['forecasts'])==len(expected_branches)
  for f,(origin,plan) in zip(rec['forecasts'],expected_branches):
   assert f['origin']==origin and f['plan']==plan and f['initial']==origins[origin] and set(f)=={'origin','plan','initial','operations','queries'};fid=f['initial'];fq=truth[origin-1].copy();queries=[];failed_forecast=False
   for hi,op in enumerate(f['operations'],1):
    assert hi<=4 and not failed_forecast;arg=np.zeros(n,dtype=int) if plan==0 else command(n,hi-1)
    fid,q=operation(op,arm,fid,'action',arg,dict(phase='forecast',origin=origin,plan=plan,h=hi));fq=v.transition(fq,arg)
    if fid is None:observed_fail.append(op);failed_forecast=True;break
    if hi in [1,2,4]:queries.append((hi,fid,q.copy(),fq.copy()))
   if not failed_forecast:assert len(f['operations'])==4
   assert len(f['queries'])==len(queries)
   for entry,(h,qid,q,exact) in zip(f['queries'],queries):
    start=time.perf_counter();assert set(entry)=={'h','state','prediction','tv','seconds'} and entry['h']==h and entry['state']==qid
    pred=np.bincount(index,weights=q,minlength=len(outcomes));target=np.bincount(index,weights=exact,minlength=len(outcomes));v.close(trace.arrays[entry['prediction']],pred);v.close(target,data['forecasts'][row,[4,8,12,16].index(origin),0,plan,[1,2,4].index(h)]);v.close(entry['tv'],.5*abs(pred-target).sum());assert np.isfinite(entry['seconds']) and entry['seconds']>=0
    expected_work.append(dict(arm=arm,operation='readout',seconds=entry['seconds']))
    timings.append(dict(n=n,arm=arm,operation='readout',seconds=time.perf_counter()-start))
  assert rec['failures']==observed_fail
 assert trace.arrays.used==set(trace.arrays) and trace.states.used==set(trace.states),('unused trace keys',set(trace.arrays)-trace.arrays.used,set(trace.states)-trace.states.used)
 assert len(expected_work)==len(meta['worktimes'])
 for arm in ARMS:
  for op in ['action','sensor','readout','diagnostic_decode']:
   actual=[t for t in meta['worktimes'] if t['arm']==arm and t['operation']==op];expected=[t for t in expected_work if t['arm']==arm and t['operation']==op];assert len(actual)==len(expected)
   # History-first audit visits forecasts later: compare trace counts as a multiset.
   if op in ['action','sensor']:assert Counter((t['trace_bytes'],t['trace_arrays']) for t in actual)==Counter((t['trace_bytes'],t['trace_arrays']) for t in expected)
   if op=='readout':assert sorted(t['seconds'] for t in actual)==sorted(t['seconds'] for t in expected)
   for t in actual:
    assert set(t)==({'n','arm','operation','seconds','trace_bytes','trace_arrays'} if op in ['action','sensor'] else {'n','arm','operation','seconds'})
    assert t['n']==n and np.isfinite(t['seconds']) and t['seconds']>=0

 return dict(operations=operations,worktimes=timings,maximum_normalized_error=v.MAX)
