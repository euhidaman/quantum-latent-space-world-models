"""Fixed complete J8 evaluation; no model selection or fitting."""
import json,time
import producer
from runtime import M,OUT,main,target,storage,deadline,progress,write_json
from source_io import bindings,reference,IDENTITIES,write_case

def work():
 _,profile=target(M['profile_target']);assert profile['resource_admission']['accepted'] and M['request']['wall_seconds']==profile['resource_admission']['requests_seconds'][0]
 bindings();ref=reference();rows=[];files=[]
 for n,seed,ci in IDENTITIES:
  deadline();name=f'n{n}_s{seed}_c{ci}';start=time.perf_counter();arrays,meta=producer.make_case(n,seed,ci,ref);size=write_case(OUT,name,arrays,meta,storage);rows.append(meta);files.append(dict(name=name,n=n,seed=seed,condition=ci,bytes=size,seconds=time.perf_counter()-start));del arrays;progress('case_complete',name=name)
 result=producer.aggregate(rows);write_json('summary.json',dict(summary=result,cases=rows));write_json('case_files.json',files);bindings()
 return dict(**result,case_count=192,state_count=768,independent_seed_blocks=16,scope='Matched-own-input local representative diagnostic; not recurrent training, efficiency or quantum-specific superiority',timing_scope='Instrumented local construction/query timings; source load/hash and serialization separate; allocation authoritative')
main(work)
