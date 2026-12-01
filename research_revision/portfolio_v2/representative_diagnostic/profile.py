"""Complete measured four-origin cases and immutable hard admission formula."""
import json,math,time
import producer,auditor
from runtime import M,OUT,main,storage,sha,deadline,write_json
from source_io import bindings,reference,write_case,load_case

def work():
 H=bindings();start=time.perf_counter();ref=reference();L=time.perf_counter()-start;checks=auditor.fixtures();rows=[];measures=[];hashes=[]
 for n,ci in [(2,0),(3,0),(4,0),(4,3)]:
  deadline();name=f'profile_n{n}_c{ci}';start=time.perf_counter();arrays,meta=producer.make_case(n,63001,ci,ref);size=write_case(OUT,name,arrays,meta,storage);P=time.perf_counter()-start
  del arrays;start=time.perf_counter();z,m=load_case(OUT,name);auditor.audit_case(z,m,ref);A=time.perf_counter()-start;del z
  rows.append(meta);measures.append(dict(n=n,condition=ci,producer=P,auditor=A,bytes=size))
  for suffix in ['.npz','.json']:
   p=OUT/(name+suffix);start=time.perf_counter();sha(p);seconds=time.perf_counter()-start;hashes.append(dict(bytes=p.stat().st_size,seconds=seconds))
 # Non-scientific replication only to time full-size reductions/serialization.
 replicated=[next(c for c in rows if c['n']==n) for n in [2,3,4] for _ in range(64)]
 start=time.perf_counter();probe=dict(timing_only=True,summary=producer.aggregate(replicated,True),cases=replicated);size=len(json.dumps(probe,allow_nan=False).encode());assert size<4*1024**2-1024;probe['padding']='0'*(4*1024**2-size-128);write_json('metadata_probe.json',probe);Ge=time.perf_counter()-start
 start=time.perf_counter();parsed=json.loads((OUT/'metadata_probe.json').read_text());assert parsed['timing_only'] is True;write_json('audit_metadata_probe.json',dict(timing_only=True,summary=auditor.aggregate(replicated,True)));Ga=time.perf_counter()-start;del probe,parsed
 for name in ['metadata_probe.json','audit_metadata_probe.json']:
  p=OUT/name;start=time.perf_counter();sha(p);hashes.append(dict(bytes=p.stat().st_size,seconds=time.perf_counter()-start))
 Psum=sum(max(x['producer'] for x in measures if x['n']==n) for n in [2,3,4]);Asum=sum(max(x['auditor'] for x in measures if x['n']==n) for n in [2,3,4]);B=64*sum(max(x['bytes'] for x in measures if x['n']==n) for n in [2,3,4])+4*1024**2
 rate=max(x['seconds']/x['bytes'] for x in hashes);fixed=max(x['seconds'] for x in hashes)
 hash_cost=rate*B+390*fixed
 profile_integrity=rate*(sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())+2*1024**2)+fixed*(len(list(OUT.iterdir()))+len(M['sha256'])+8)
 # Prospective5s planning allowance for bounded progress/dependency/receipt writes,
 # separate from measured padded metadata write/read and the 30s margin.
 prediction=[2*(2*H+L+64*Psum+hash_cost+Ge+profile_integrity+5)+30,2*(2*H+L+64*Asum+2*hash_cost+Ga+profile_integrity+5)+30];requests=[max(60,60*math.ceil(v/60)) for v in prediction]
 bindings();deadline()
 return dict(checks=checks,profile_cases=4,profile_states=16,maximum_error=auditor.v.MAX,measurements=measures,hash_measurements=hashes,integrity_seconds=H,reference_setup_seconds=L,aggregate_metadata_write_read_seconds=[Ge,Ga],projected_output_bytes=B,projected_output_hash_seconds=hash_cost,profile_target_integrity_allowance_seconds=profile_integrity,bounded_miscellaneous_planning_seconds=5,metadata_allowance_bytes=4*1024**2,resource_admission=dict(accepted=bool(max(requests)<=120 and B<=128*1024**2 and 60+sum(requests)<=360),predicted_seconds=prediction,requests_seconds=requests),scope='Correctness/cost only; repeated metadata was used solely for aggregate timing, not scientific evidence')
main(work)
