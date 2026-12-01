"""Independent complete J7 saved-output verification and descriptive aggregation."""
import json,time,statistics
from pathlib import Path
import numpy as np
from runtime import M,OUT,main,target,deadline,progress,storage
from data import load
from records import Trace,read_trace,compact
from audit_case import audit_case,ARMS
import verify as v

def aggregates(cases):
 assert [(c['n'],c['seed'],c['condition']) for c in cases]==[(n,s,c) for n in [2,3,4] for s in range(63001,63017) for c in range(4)]
 answer={}
 for n in [2,3,4]:
  rows=sorted([r for r in cases if r['n']==n],key=lambda r:(r['seed'],r['condition']));assert len(rows)==64
  per={};seeds={};conditions={};fails={}
  for arm in ARMS:
   a=[];f=[]
   for row in rows:
    z=row['arms'][arm];vals=[q['tv'] for b in z['forecasts'] for q in b['queries']]
    if z['failures'] or len(vals)!=24:a.append(None);f.append(dict(seed=row['seed'],condition=row['condition'],failures=z['failures']))
    else:a.append(sum(vals)/24)
   fails[arm]=f
   if any(x is None for x in a):per[arm]=seeds[arm]=conditions[arm]=None
   else:
    per[arm]=sum(a)/64;seeds[arm]=[sum(a[i:i+4])/4 for i in range(0,64,4)];conditions[arm]=[sum(a[i::4])/16 for i in range(4)]
  answer[str(n)]=dict(mean_tv=per,per_seed_tv=seeds,per_condition_tv=conditions,failures=fails)
 a=answer['4']['per_seed_tv']['purified2'];b=answer['4']['per_seed_tv']['mixture2'];interval=delta=None;passed=False
 if a is not None and b is not None:
  diff=np.array([x-y for x,y in zip(a,b)]);delta=float(diff.mean());idx=np.random.default_rng(73021).integers(0,16,(10000,16));bootstrap=np.sum(diff[idx],1)/16;interval=np.percentile(bootstrap,[2.5,97.5]).tolist();passed=bool(-delta>=max(.002,.1*sum(b)/16) and interval[1]<0)
 return answer,delta,interval,passed

def descriptive(trace,meta):
 # Called only after audit_case validates this trace. No new inference or file pass.
 answer=dict(n=meta['n'],seed=meta['seed'],condition=meta['condition'],arms={})
 for arm,z in meta['arms'].items():
  history=[dict(t=h['t'],state_tv=h.get('state_tv'),state_bytes=trace.states[h['post']]['bytes'] if 'post' in h else None) for h in z['history']]
  operations=[dict(context=op['context'],input=op['input'],post=op.get('post'),operation=op['operation'],evidence=op.get('evidence'),omitted_mass=op.get('omitted_mass'),local_bound=op.get('rounding',{}).get('bound'),seconds=op.get('seconds'),state_bytes=trace.states[op['post']]['bytes'] if 'post' in op else None) for container in [*z['history'],*z['forecasts']] for op in container['operations']]
  answer['arms'][arm]=dict(history=history,operations=operations,readouts=[dict(origin=f['origin'],plan=f['plan'],h=q['h'],seconds=q['seconds']) for f in z['forecasts'] for q in f['queries']],failures=z['failures'])
 return answer

def descriptive_summary(rows):
 def stats(values):
  total=len(values);values=[x for x in values if x is not None]
  return dict(total_count=total,missing_count=total-len(values),count=len(values),mean=statistics.fmean(values),median=statistics.median(values),maximum=max(values)) if values else dict(total_count=total,missing_count=total,count=0)
 summary={}
 for n in [2,3,4]:
  summary[str(n)]={}
  for arm in ARMS:
   a=[r['arms'][arm] for r in rows if r['n']==n];ops=[o for z in a for o in z['operations']];history=[h for z in a for h in z['history']]
   summary[str(n)][arm]=dict(history_tv=stats([h['state_tv'] for h in history]),history_state_bytes=stats([h['state_bytes'] for h in history]),history_operation_post_bytes=stats([o['state_bytes'] for o in ops if o['context']['phase']=='history']),forecast_operation_post_bytes=stats([o['state_bytes'] for o in ops if o['context']['phase']=='forecast']),case_count=len(a),failure_count=sum(len(z['failures']) for z in a),instrumented_update_seconds={phase:{operation:stats([o['seconds'] for o in ops if o['context']['phase']==phase and o['operation']==operation]) for operation in ['action','sensor']} for phase in ['history','forecast']},readout_seconds=stats([q['seconds'] for z in a for q in z['readouts']]),local_bound=stats([o['local_bound'] for o in ops]),omitted_mass=stats([o['omitted_mass'] for o in ops]))
 return summary

def work():
 m,report=target();assert m['reference_target']==M['reference_target'];src=Path(m['output_directory']);dataset=load();files=json.loads((src/'case_files.json').read_text());expected=[(n,s,c) for n in [2,3,4] for s in range(63001,63017) for c in range(4)];assert len(files)==192;cases=[];diagnostic_rows=[];ops=0
 for item,identity in zip(files,expected):
  deadline();n,seed,ci=identity;name=f'n{n}_s{seed}_c{ci}';assert item['name']==name and (item['n'],item['seed'],item['condition'])==identity
  trace,meta=read_trace(src,name);assert (meta['n'],meta['seed'],meta['condition'])==identity
  assert set(item)=={'name','n','seed','condition','numeric_payload_bytes','write_seconds','file_bytes'}
  assert trace.total==item['numeric_payload_bytes'] and item['file_bytes']==sum((src/(name+s)).stat().st_size for s in ['.npz','.json']) and np.isfinite(item['write_seconds']) and item['write_seconds']>=0
  result=audit_case(trace,meta,dataset[n],deadline);ops+=result['operations'];cases.append(compact(meta));diagnostic_rows.append(descriptive(trace,meta));del trace,meta;progress('case_audited',name=name)
 summary,delta,interval,passed=aggregates(cases)
 for n,s in summary.items():
  for key in ['mean_tv','per_seed_tv','per_condition_tv']:
   for arm,val in s[key].items():
    if val is None:assert report['by_n'][n][key][arm] is None
    else:v.close(val,report['by_n'][n][key][arm])
  assert s['failures']==report['by_n'][n]['failures']
  rows=sorted([r for r in cases if str(r['n'])==n],key=lambda r:(r['seed'],r['condition']))
  for arm in ARMS:
   expected=[dict(seed=r['seed'],condition=r['condition'],queries=[dict(origin=f['origin'],plan=f['plan'],h=q['h'],tv=q['tv']) for f in r['arms'][arm]['forecasts'] for q in f['queries']]) for r in rows]
   assert report['by_n'][n]['queries'][arm]==expected
 assert report['primary_passed']==passed
 if delta is None:assert report['primary_delta'] is None and report['primary_bootstrap95'] is None
 else:v.close(report['primary_delta'],delta);v.close(report['primary_bootstrap95'],interval)
 assert report['case_count']==192 and report['independent_seed_blocks']==16
 allcomplete=all(not s['failures'][a] for s in summary.values() for a in ARMS);assert report['all_arms_all_cases_complete']==allcomplete
 document=json.dumps(dict(scope='Descriptive existing diagnostics; operational bytes exclude shared arrays, metadata and trace; update timings include instrumentation; not additional independent units',by_n=descriptive_summary(diagnostic_rows),cases=diagnostic_rows),allow_nan=False);storage(len(document.encode()));(OUT/'descriptive_costs.json').write_text(document)
 target();target(M['reference_target']);target(M['profile_target'])
 return dict(cases=192,operations=ops,maximum_normalized_replay_error=v.MAX,primary_passed=passed,scope='Independent causal probability/subspace/mixture/forecast checks; reused development evidence only')
main(work)
