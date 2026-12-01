"""Safety tests: real competing processes, tiny disposable project-only ledger."""
import copy,fcntl,json,multiprocessing as mp,os,tempfile,time
from pathlib import Path
from adaptive_coordinator import admission,save
ROOT=Path('/home/euhid/qiwm_nibi/research_revision')
def base():
 l=json.loads((ROOT/'pilot_budget.json').read_text());l['jobs']=[]
 l['milestones']={'adaptive_test':{'ceilings':{'gpu_hours':1,'cpu_core_hours':1},'existing_job_ids_excluded':[]}}
 return l
def req(gpu=1):return {'account':'rrg-lajoiepy_gpu' if gpu else 'rrg-lajoiepy_cpu','partition':'gpubase_bygpu_b1' if gpu else 'cpubase_bycore_b1','cpus':2 if gpu else 1,'gpus':gpu,'wall_seconds':60,'memory_gib':16 if gpu else 8}
def add(l,r,i):
 a=admission(l,r,'adaptive_test',str(i));l['jobs'].append({'status':'submitted','job_id':str(i),'run_directory':str(i),'request':r,'milestone':'adaptive_test',**{'reserved_'+k:v for k,v in a.items()}})
def worker(path,i,q):
 with (path/'pilot_budget.lock').open('a') as f:
  fcntl.flock(f,fcntl.LOCK_EX)
  l=json.loads((path/'pilot_budget.json').read_text())
  try:add(l,req(),i);save(l,path);q.put('accepted')
  except (RuntimeError,ValueError):q.put('blocked')
def main():
 def blocked(l,r,i):
  try:add(l,r,i)
  except (RuntimeError,ValueError):return
  raise AssertionError('unsafe admission')
 l=base();add(l,req(),1);add(l,req(),2);add(l,req(0),3)
 try:add(l,req(),4);raise AssertionError('fourth accepted')
 except RuntimeError:pass
 l=base();add(l,req(0),1);blocked(l,req(0),2)
 l=base();add(l,req(),1);blocked(l,req(),1)
 l=base();r=req();r['cpus']=5;add(l,r,1);blocked(l,r,2)
 l=base();r=req();r['memory_gib']=40;add(l,r,1);blocked(l,r,2)
 l=base();l['ceilings']['gpu_hours']=.01;blocked(l,req(),1)
 l=base();l['ceilings']['cpu_core_hours']=.11;blocked(l,req(),1)
 l=base();l['milestones']['adaptive_test']['completion']={'status':'closed'};blocked(l,req(),1)
 for field,value in [('cpus',9),('memory_gib',65),('gpus',2),('wall_seconds',10860)]:
  l=base();r=req();r[field]=value
  try:add(l,r,1);raise AssertionError(field)
  except (RuntimeError,ValueError):pass
 l=base();add(l,req(),1);l['jobs'][0]['status']='submission_uncertain'
 try:add(l,req(0),2);raise AssertionError('ambiguity accepted')
 except RuntimeError:pass
 # Eight genuine simultaneous attempts; budget fits only one (0.05CPUh).
 p=Path(tempfile.mkdtemp(prefix='coordinator_test_',dir=ROOT/'adaptive_feasibility_v1'))
 try:
  l=base();l['milestones']['adaptive_test']['ceilings']['cpu_core_hours']=.05;save(l,p)
  q=mp.Queue();ps=[mp.Process(target=worker,args=(p,i,q)) for i in range(1,9)]
  for x in ps:x.start()
  deadline=time.monotonic()+50
  for x in ps:x.join(max(0,deadline-time.monotonic()))
  if any(x.exitcode!=0 for x in ps):
   for x in ps:
    if x.is_alive():x.terminate()
   for x in ps:x.join(2)
   raise AssertionError('bounded race timed out; preserve test ledger for diagnosis')
  result=[q.get(timeout=1) for x in ps];assert result.count('accepted')==1,result
  final=json.loads((p/'pilot_budget.json').read_text());assert len(final['jobs'])==1
 finally:
  pass  # Preserve test ledgers, including failed harness attempts.
 print(json.dumps({'status':'passed','parallel_attempts':8,'accepted':1,'overspend_prevented':True,'ambiguity_blocks':True,'concurrency_and_resources_checked':True}))
if __name__=='__main__':main()
