"""Immutable D2 packages; no execution, downloads or scheduler mutation."""
import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
R=Path('/home/euhid/qiwm_nibi/research_revision');S=R/'portfolio_v2/multiscale_memory';BASE=R/'runs/portfolio_dynamic_reference_evaluate_20261021T080757Z_717c99c6'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ['checks','profile','profile_retry1','fit','audit'];phase='profile' if task=='profile_retry1' else task;ledger=json.loads((R/'pilot_budget.json').read_text());name='portfolio_multiscale_memory_v2'
stage=next((e for e in ledger['portfolio_programme']['experiments'] if e['milestone']==name),dict(prerequisite_reports=[],protocol_sha256=sha(S/'PROTOCOL.md')))
extra={};wall=300;gpu=phase in ['profile','fit']
if task=='profile_retry1':
 review=Path(sys.argv[3]);assert review.resolve()==review and review.is_relative_to(R/'reviews') and review.stat().st_uid==os.getuid()
 accepted=json.loads(review.read_text());assert accepted['verdict']=='ACCEPT' and accepted['failed_job_id']=='24851617' and accepted['retry_task']==task and accepted['maximum_retry_count']==1
 assert sha(accepted['review_file'])==accepted['review_sha256']
 assert stage['implementation_retry']['plan_review']==dict(path=str(review),sha256=sha(review)) and task in stage['permitted_tasks']
 failed=next(j for j in ledger['jobs'] if j['job_id']==accepted['failed_job_id']);assert failed['milestone']==name and failed['task']=='profile' and failed['status']=='accounted' and failed['scheduler_state']=='FAILED' and failed['exit_code']=='1:0'
 assert not any(j.get('milestone')==name and j.get('task')==task for j in ledger['jobs'])
 assert Path(accepted['failed_report']['path']).parent==Path(failed['run_directory']) and sha(accepted['failed_report']['path'])==accepted['failed_report']['sha256']
 assert json.loads(Path(accepted['failed_report']['path']).read_text())['status']=='failed'
 evidence={str(i):dict(path=p,sha256=h) for i,(p,h) in enumerate(accepted['bound_files_sha256'].items())}
 evidence.update(correction_review=dict(path=str(review),sha256=sha(review)),correction_review_text=dict(path=accepted['review_file'],sha256=accepted['review_sha256']))
 for ref in evidence.values():assert sha(ref['path'])==ref['sha256']
 for p in [Path(failed['run_directory'])/n for n in ['manifest.json','report.json','allocation_check.json']]+[Path(failed['accounting_receipt'])]:assert str(p) in accepted['bound_files_sha256']
 extra.update(retry_of_job_id=failed['job_id'],retry_evidence=evidence)
if task!='checks':
 previous=Path(sys.argv[2]);assert previous.resolve()==previous and previous.is_relative_to(R/'runs')
 pm=json.loads((previous/'manifest.json').read_text());pr=json.loads((previous/'report.json').read_text());previous_phase='profile' if pm['task']=='profile_retry1' else pm['task'];assert previous_phase=={'profile':'checks','fit':'profile','audit':'fit'}[phase] and pr['status']=='passed'
 job=next(j for j in ledger['jobs'] if j['job_id']==pr['job_id']);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 previous_sources=set(json.loads((previous/'SOURCE_MANIFEST.json').read_text())['sha256'])
 pinned=['model.py','data.py','independent.py','PROTOCOL.md'] if phase=='profile' else sorted(previous_sources|{'SOURCE_MANIFEST.json'})
 for n in pinned:assert sha(S/n)==pm['sha256'][n],('changed measured dependency',n)
 if task in ['fit','audit']:assert {p.name for p in S.glob('*.py')}=={n for n in previous_sources if n.endswith('.py')}
 extra['target']={k:dict(path=str(p),sha256=sha(p)) for k,p in [('manifest',previous/'manifest.json'),('report',previous/'report.json'),('allocation',previous/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]}
 if phase=='profile':assert pr['admission']
 if task=='fit':
  admission=pr['resource_admission'];assert admission['accepted'];wall=admission['fit_wall_seconds'];extra['audit_wall_seconds']=admission['audit_wall_seconds']
 if task=='audit':wall=pm['audit_wall_seconds']
assert wall%60==0 and 60<=wall<=({'fit':7200,'audit':1200}.get(task,300))
if task=='fit':
 for index,totals in enumerate([ledger['totals'],ledger['milestones'][name]['totals']]):
  assert totals['gpu_hours']['remaining_unreserved']>=wall/3600+(ledger['closure_allowance']['gpu_hours'] if index==0 else 0)
  assert totals['cpu_core_hours']['remaining_unreserved']>=(2*wall+extra['audit_wall_seconds'])/3600+(ledger['closure_allowance']['cpu_core_hours'] if index==0 else 0)
runname=name+'_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8];run=R/'runs'/runname;out=Path('/scratch/euhid/qiwm_nibi/runs')/runname
for p in (run,out):assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for n in ['tmp','cache','mpl']:(run/n).mkdir()
for p in [*S.glob('*.py'),S/'PROTOCOL.md',S/'AUTHORIZATION_ADDENDUM.md',S/'SOURCE_MANIFEST.json']:assert p.resolve()==p;shutil.copyfile(p,run/p.name)
for n in ['verify_allocation.py','installed_client_evidence.json']:shutil.copyfile(BASE/n,run/n)
for n in ['scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py']:shutil.copyfile(R/'scripts'/n,run/n)
request=dict(account='rrg-lajoiepy_gpu' if gpu else 'rrg-lajoiepy_cpu',partition='gpubase_bygpu_b1' if gpu else 'cpubase_bycore_b1',cpus=2 if gpu else 1,gpus=int(gpu),wall_seconds=wall,memory_gib=16 if gpu else 8)
if task=='profile_retry1':assert request==accepted['retry_request']
mask='' if gpu else 'export CUDA_VISIBLE_DEVICES=""\n';entry='profile_study' if phase=='profile' else task
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {R}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8
{mask}python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u {run}/{entry}.py
''')
m=dict(milestone=name,task=task,kind='gpu' if gpu else 'cpu',request=request,protocol_sha256=sha(run/'PROTOCOL.md'),authorization_sha256=ledger['portfolio_programme']['authorization_sha256'],output_directory=str(out),references={},gate_reports=stage['prerequisite_reports'],**extra,runtime_rationale='CPUchecks300s for construction/data/exact memory-regime gate and complete independent replay profile; GPUprofile300s; fixed104000update fit and full44replay audit only after measured complete-workload2xmargin, <=7200sGPUfit/1200sCPUaudit; inclusiveD2cap2.5GPUh/6CPUh and global4/12 with all historical spending',sha256={p.name:sha(p) for p in run.iterdir() if p.is_file()},created_files=['scratch:<=1GiB generated splits/checkpoints/curves/predictions/reports/dependencies','home:immutable source/config/manifest,review,scheduler/accounting/allocation/logs'])
assert m['protocol_sha256']==stage['protocol_sha256'];(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
