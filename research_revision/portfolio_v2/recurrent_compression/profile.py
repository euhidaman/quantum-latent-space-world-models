"""Fixed complete-workload correctness/profile gate, not a selectable training run."""
import json,math,time
import numpy as np
import tensor,mixture,tensor_inference as inf,j3_reference as ref,verify as verify
from records import Trace,read_trace,compact
from experiment import run_case,ARMS,query,decode,summarize
from audit_case import audit_case
from runtime import M,OUT,main,deadline,progress,storage,sha,target
from data import load
import diagnostics

def work():
 dataset=load();producer=[];auditor=[];overhead={n:[0.,0.] for n in [2,3,4]};serialization={n:0. for n in [2,3,4]};sizes={n:0 for n in [2,3,4]};cases=[];fixtures=[];io=[];compact_cases=[]
 def save_reload(trace,name,meta):
  start=time.perf_counter();trace.write(OUT,name,meta,storage);write=time.perf_counter()-start
  start=time.perf_counter()
  for suffix in ['.json','.npz']:sha(OUT/(name+suffix))
  hashing=time.perf_counter()-start;size=sum((OUT/(name+x)).stat().st_size for x in ['.json','.npz'])
  start=time.perf_counter();loaded,document=read_trace(OUT,name);read=time.perf_counter()-start
  io.append(dict(name=name,bytes=size,arrays=len(trace.arrays),write_seconds=write,read_seconds=read,hash_seconds=hashing))
  return loaded,document,write+read+hashing,size
 for n,ci in [(2,0),(3,0),(4,0),(4,3)]:
  deadline();start=time.perf_counter();trace,meta=run_case(n,63001,ci,dataset[n],deadline,progress);elapsed=time.perf_counter()-start
  overhead[n][0]=max(overhead[n][0],max(0.,elapsed-sum(t['seconds'] for t in meta['worktimes'])));producer.extend(meta['worktimes'])
  loaded,document,serial,size=save_reload(trace,f'profile_n{n}_c{ci}',meta);serialization[n]=max(serialization[n],serial);sizes[n]=max(sizes[n],size)
  start=time.perf_counter();a=audit_case(loaded,document,dataset[n],deadline);elapsed_a=time.perf_counter()-start;auditor.extend(a['worktimes']);overhead[n][1]=max(overhead[n][1],max(0.,elapsed_a-sum(t['seconds'] for t in a['worktimes'])))
  cases.append(dict(n=n,condition=ci,producer_seconds=elapsed,audit_seconds=elapsed_a,file_bytes=size,serialization_hash_seconds=serial));compact_cases.append(compact(meta));del trace,loaded,meta,document
 # Structural maxima: full-capacity factors and positive M-component mixtures at every n/r.
 trace=Trace();ops=[];reads=[];p=np.array([.95,.95,.05,.05,.95,.95]);rng=np.random.default_rng(73031);rngm=np.random.default_rng(73033)
 def timed_step(state,sid,n,r,kind,operation,arg):
  diagnostics.context(case=[n,'structural'],arm=kind+str(r),operation=operation,phase='structural_profile',component='update',site=None)
  deadline();begin=time.perf_counter();bytes_before=trace.total;arrays_before=len(trace.arrays);f=tensor.advance if kind=='tensor' else mixture.advance;out,oid,op=f(state,operation,arg,p,r,trace);op['input']=sid;op['context']=dict(phase='structural_profile');ops.append(dict(n=n,rank=r,**op));arm=('purified' if kind=='tensor' else 'mixture')+str(r);producer.append(dict(n=n,arm=arm,operation=operation,seconds=time.perf_counter()-begin,trace_bytes=trace.total-bytes_before,trace_arrays=len(trace.arrays)-arrays_before))
  start=time.perf_counter();verify.audit_operation(trace,op,p,r);auditor.append(dict(n=n,arm=arm,operation=operation,seconds=time.perf_counter()-start));return out,oid
 for n in [2,3,4]:
  g=ref.geometry(n)
  for r in [2,4]:
   a=[]
   for i in range(n):
    l=1 if i==0 else r;rr=1 if i==n-1 else r;c=rng.normal(size=(l,6,l*rr,rr));a.append(c)
   a[0]/=math.sqrt(inf.norm(a,True));m=mixture.capacity(n,r);w=rngm.uniform(.1,1,m);w/=w.sum();f=rngm.uniform(.1,1,(m,n,6));f/=f.sum(-1,keepdims=True)
   for kind,state in [('tensor',a),('mixture',[w,f])]:
    sid=trace.state(kind,state);arm=('purified' if kind=='tensor' else 'mixture')+str(r)
    for u in [np.zeros(n,dtype=int),*[ref.commands(n,t) for t in range(4)]]:timed_step(state,sid,n,r,kind,'action',u)
    max_y=np.array([int(x<n) for x in range(6)]);post,pid=timed_step(state,sid,n,r,kind,'sensor',max_y)
    zero,zid=timed_step(state,sid,n,r,kind,'sensor',np.zeros(6,dtype=int))
    gap=float(np.max(abs((verify.dense(state) if kind=='tensor' else verify.mixture_dense(state))-(verify.dense(zero) if kind=='tensor' else verify.mixture_dense(zero)))));assert gap>1e-8
    fixtures.append(dict(name='missing_zero_distinction',n=n,rank=r,kind=kind,state=sid,zero=zid,maximum_gap=gap))
    # Missing observation copies/identity, with no fictitious zero-detection likelihood.
    missing=[v.copy() for v in state]
    for x,y in zip(state,missing):assert np.array_equal(x,y)
    for plan in [0,1]:
     cur=[v.copy() for v in post];cid=pid
     for h in range(1,5):
      cur,cid=timed_step(cur,cid,n,r,kind,'action',np.zeros(n,dtype=int) if plan==0 else ref.commands(n,h-1))
      if h in [1,2,4]:
       start=time.perf_counter();value=tensor.query(cur,g) if kind=='tensor' else mixture.query(cur,g);seconds=time.perf_counter()-start;producer.append(dict(n=n,arm=arm,operation='readout',seconds=seconds))
       start=time.perf_counter();q=verify.dense(cur) if kind=='tensor' else verify.mixture_dense(cur);expected=np.bincount(g['mapping'],weights=q,minlength=len(g['outcomes']));verify.close(value,expected);auditor.append(dict(n=n,arm=arm,operation='readout',seconds=time.perf_counter()-start));reads.append(dict(n=n,rank=r,kind=kind,plan=plan,h=h,state=cid,value=trace.array(value)))
    if kind=='tensor':
     # Full-rank preservation and gauge/rank-deficient geometry, independent selected-subspace audit.
     for label in ['original','gauged','rank_deficient']:
      diagnostics.context(case=[n,'structural'],arm='tensor'+str(r),phase=label,component='full_rank',site=None)
      test=[v.copy() for v in state]
      if label=='gauged':
       gauge=np.arange(1,r+1,dtype=float);gauge[0]*=-1;test[0]*=gauge;test[1]/=gauge[:,None,None,None]
      if label=='rank_deficient':test[0][:,0]=0;test[0][:,:,:,-1]=test[0][:,:,:,0];test[0]/=math.sqrt(inf.norm(test,True))
      before=trace.state('tensor',test);rounded,record=tensor.rounding(test,99,trace);after=trace.state('tensor',rounded);verify.verify_round(test,rounded,record,trace.arrays,99);verify.close(verify.dense(test),verify.dense(rounded));fixtures.append(dict(name=label,n=n,rank=r,before=before,after=after,rounding=record))
 # Exact tie at retained/discarded boundary, no required eigenvector identity.
 a=np.zeros((1,6,1,3));b=np.zeros((3,6,1,1))
 for j in range(3):a[0,j,0,j]=1/math.sqrt(3);b[j,j,0,0]=1
 before=trace.state('tensor',[a,b]);out,record=tensor.rounding([a,b],2,trace);after=trace.state('tensor',out);verify.verify_round([a,b],out,record,trace.arrays,2);assert any(x['tie'] for x in record['svd']);fixtures.append(dict(name='cut_tie',before=before,after=after,rounding=record))
 duplicate,duplicate_record=tensor.rounding([a,b],2,trace);verify.close(verify.dense(out),verify.dense(duplicate));fixtures.append(dict(name='same_environment_repeat',reference=after,repeated=trace.state('tensor',duplicate),rounding=duplicate_record))
 # Impossible truth and approximation-induced support loss are separate interface checks.
 for kind,initial in [('tensor',tensor.initial(2)),('mixture',list(mixture.initial(2)))]:
  for label,y in [('impossible',[3,0,0,0,0,0]),('support_loss',[0,1,0,0,0,0])]:
   sid=trace.state(kind,initial);f=tensor.advance if kind=='tensor' else mixture.advance
   try:f(initial,'sensor',y,p,2,trace)
   except tensor.SupportFailure:pass
   else:raise AssertionError(('missing support failure',kind,label))
   gt=np.ones(36)/36;mass=float((gt*verify.like(2,y,p)).sum());assert (mass==0) if label=='impossible' else (mass>0)
   fixtures.append(dict(name=label,kind=kind,state=sid,y=y,full_support_reference_mass=mass))
 loaded,document,serial,size=save_reload(trace,'structural',dict(operations=ops,readouts=reads,fixtures=fixtures,p=p.tolist()));deadline()
 # Reaudit serialized structural records; no producer reducer import in verify operations.
 for op in document['operations']:
  diagnostics.context(case=[op['n'],'structural_saved'],arm='tensor'+str(op['rank']),operation=op['operation'],phase='reaudit',component='update',site=None);deadline();verify.audit_operation(loaded,op,p,op['rank'])
 del trace,loaded,document
 # Profile admission includes all named kernels, diagnostic decodes, file work and conservative overhead.
 def maximum(records,n,arm,operation):
  values=[x['seconds'] for x in records if (x['n'],x['arm'],x['operation'])==(n,arm,operation)];assert values or operation=='diagnostic_decode';return max(values,default=0.)
 # Conservative structural trace projection, including JSON/container records.
 expected_bytes=0;expected_arrays=0;percase_sizes={}
 for n in [2,3,4]:
  percase=1024*1024;arrays=100
  for arm in ARMS:
   for op,count in [('action',48),('sensor',16)]:
    entries=[t for t in producer if (t['n'],t['arm'],t['operation'])==(n,arm,op)]
    percase+=count*max(t['trace_bytes']+1024*t['trace_arrays']+8192 for t in entries)
    arrays+=count*max(t['trace_arrays'] for t in entries)
   percase+=16*(6**n*8+1024)+24*(math.comb(n+5,5)*8+1024);arrays+=40
  percase_sizes[n]=max(percase,2*sizes[n]);expected_bytes+=64*percase_sizes[n];expected_arrays+=64*arrays
 # Measure full-size aggregation/bootstrap and JSON output, with synthetic identities only
 # for timing. These are not scientific results, and are never used in selection/metrics.
 dummy=[]
 for n in [2,3,4]:
  base=next(c for c in compact_cases if c['n']==n)
  for seed in range(63001,63017):
   for ci in range(4):dummy.append(dict(base,n=n,seed=seed,condition=ci))
 start=time.perf_counter();summary=summarize(dummy);document=json.dumps(summary,allow_nan=False);storage(len(document)+4096);path=OUT/'aggregation_timing_only.json';path.write_text(document);sha(path);postprocess=time.perf_counter()-start
 del dummy,summary,document
 start=time.perf_counter();target(M['reference_target']);reference_verify=time.perf_counter()-start
 # Complete byte+member-scaled write/read/hash rates include the large structural fixture.
 # Add both terms conservatively, not choose the more favorable scaling estimate.
 projected_io={}
 for key in ['write_seconds','read_seconds','hash_seconds']:
  rate_bytes=max(row[key]/max(1,row['bytes']) for row in io);rate_members=max(row[key]/max(1,row['arrays']) for row in io)
  projected_io[key]=rate_bytes*expected_bytes+rate_members*expected_arrays
 predicted=[];tables=[]
 for side,records in enumerate([producer,auditor]):
  seconds=0.
  for n in [2,3,4]:
   casecost=overhead[n][side]
   for arm in ARMS:
    maxima={op:maximum(records,n,arm,op) for op in ['action','sensor','readout','diagnostic_decode']};tables.append(dict(side=side,n=n,arm=arm,seconds=maxima))
    casecost+=48*maxima['action']+16*maxima['sensor']+24*maxima['readout']+16*maxima['diagnostic_decode']
   seconds+=64*casecost
  # Producer writes then final hashes; auditor reloads plus initial/final target rehashes.
  seconds+=projected_io['write_seconds' if side==0 else 'read_seconds']+(1 if side==0 else 2)*projected_io['hash_seconds']
  seconds+=2*reference_verify+2*postprocess
  predicted.append(2*seconds+30)
 requests=[max(120,60*math.ceil(s/60)) for s in predicted]

 accepted=all(s<=900 for s in requests) and sum(requests)+120+120<=.60*3600 and expected_bytes<=16*1024**3
 admission=dict(accepted=accepted,predicted_seconds=predicted,requested_seconds=requests,profile_seconds_reserved=120,failure_allowance_seconds=120,projected_output_bytes_with_margin=expected_bytes,reason='complete measured maxima and fixed workload counts; admission failure blocks fullcomparison',kernels=tables,case_overheads=overhead,case_serialization_hash=serialization,case_file_max_bytes=sizes,io_measurements=io,projected_io_seconds=projected_io,projected_arrays=expected_arrays,aggregation_json_hash_seconds=postprocess,reference_verify_seconds=reference_verify)
 storage(2000000);(OUT/'profile_costs.json').write_text(json.dumps(dict(producer=producer,auditor=auditor,admission=admission),indent=2,allow_nan=False));target(M['reference_target'])
 return dict(scope='Correctness and full-workload resource admission only; no modelselection',cases=cases,structural_operations=len(ops),structural_file_bytes=size,structural_serialization_hash_seconds=serial,fixtures=len(fixtures),maximum_normalized_error=verify.MAX,resource_admission=admission)
main(work)
