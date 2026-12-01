"""Execute fixed complete J7 development comparison, no fitting or data selection."""
import json,time
from runtime import M,OUT,ROOT,main,target,deadline,progress,storage
from data import load
from records import compact
from experiment import run_case,summarize

def work():
 pm,profile=target(M['profile_target'])
 if not profile['resource_admission']['accepted']:
  plan=json.loads((ROOT/'resource_plan.json').read_text())
  assert plan['profile_report_sha256']==M['profile_target']['report']['sha256'] and plan['profile_manifest_sha256']==M['profile_target']['manifest']['sha256']
  assert plan['original_resource_admission'] is False and pm['protocol_sha256']==plan['original_profile_protocol_sha256'] and M['protocol_sha256']==plan['current_protocol_sha256']
  assert profile['resource_admission']['requested_seconds']==[plan['requests_seconds'][k] for k in ['evaluate','audit']]
  assert M['request']['wall_seconds']==plan['requests_seconds']['evaluate'] and M['request']['cpus']==1 and M['request']['gpus']==0 and M['request']['memory_gib']==4
  assert plan['inclusive_cpu_cap']==1.30 and plan['audit_allowance_protected'] and plan['no_further_automatic_retry']

 dataset=load();cases=[];outputs=[]
 for n in [2,3,4]:
  for seed in range(63001,63017):
   for ci in range(4):
    deadline();trace,result=run_case(n,seed,ci,dataset[n],deadline,progress)
    name=f'n{n}_s{seed}_c{ci}';before=time.perf_counter();seconds=trace.write(OUT,name,result,storage)
    # Retain only compact metadata for aggregation; per-case arrays have unique immutable files.
    outputs.append(dict(name=name,n=n,seed=seed,condition=ci,numeric_payload_bytes=trace.total,write_seconds=seconds,file_bytes=sum((OUT/(name+s)).stat().st_size for s in ['.npz','.json'])))
    cases.append(compact(result));del trace,result
    progress('case_complete',name=name)
 result=summarize(cases);document=json.dumps(outputs,indent=2,allow_nan=False);storage(len(document));(OUT/'case_files.json').write_text(document)
 target(M['profile_target']);target(M['reference_target'])
 return dict(**result,files=outputs,timing_scope='Instrumented update timings include checks, trace copying and exact-reduction Gram diagnostics; readout timings exclude those. Allocation includes all work. No optimized whole-filter speed claim.',profile_resource_admission=profile['resource_admission'])
main(work)
