"""Freeze the independently reviewed J7 package and exact bounded request only."""
import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
ROOT=Path('/home/euhid/qiwm_nibi/research_revision');SOURCE=ROOT/'portfolio_v2/recurrent_compression';BASE=ROOT/'runs/portfolio_kraus_reduction_audit_20261021T054548Z_fd191d56'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ['evaluate','audit'];phase=task;plan=json.loads((SOURCE/'resource_plan.json').read_text());ledger=json.loads((ROOT/'pilot_budget.json').read_text());stage=next(x for x in ledger['portfolio_programme']['experiments'] if x['milestone']=='portfolio_recurrent_compression_v2')
def binding(run):
 assert run.resolve()==run and run.is_relative_to(ROOT/'runs');report=json.loads((run/'report.json').read_text());job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id']);assert report['status']=='passed' and job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 return {k:dict(path=str(p),sha256=sha(p)) for k,p in [('manifest',run/'manifest.json'),('report',run/'report.json'),('allocation',run/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]}
reference=ROOT/'runs/portfolio_joint_reference_evaluate_20261021T043238Z_b5c0888b';extra=dict(reference_target=binding(reference));wall=120
if task=='evaluate':
 prev=Path(sys.argv[2]);extra['profile_target']=binding(prev);report=json.loads((prev/'report.json').read_text());assert report['task'] in ['profile','profile_retry1'];wall=plan['requests_seconds']['evaluate']
elif task=='audit':
 prev=Path(sys.argv[2]);extra['target']=binding(prev);pm=json.loads((prev/'manifest.json').read_text());assert pm['task']=='evaluate';extra['profile_target']=pm['profile_target'];report=json.loads(Path(extra['profile_target']['report']['path']).read_text());wall=plan['requests_seconds']['audit']
assert type(wall) is int and wall==plan['requests_seconds'][task] and wall%60==0 and wall<=10800
assert extra['profile_target']['report']['sha256']==plan['profile_report_sha256'] and extra['profile_target']['manifest']['sha256']==plan['profile_manifest_sha256']
assert report['resource_admission']['accepted'] is False and report['resource_admission']['requested_seconds']==[plan['requests_seconds'][k] for k in ['evaluate','audit']]
assert plan['current_protocol_sha256']==sha(SOURCE/'PROTOCOL.md') and sha(Path(plan['review_path']))==plan['review_sha256']
assert ledger['milestones']['portfolio_recurrent_compression_v2']['ceilings']['cpu_core_hours']==plan['inclusive_cpu_cap']==1.30
assert plan['no_further_automatic_retry'] and plan['audit_allowance_protected']
needed=(wall+(plan['requests_seconds']['audit'] if task=='evaluate' else 0))/3600
assert ledger['totals']['cpu_core_hours']['remaining_unreserved']>=needed+ledger['closure_allowance']['cpu_core_hours']
assert ledger['milestones']['portfolio_recurrent_compression_v2']['totals']['cpu_core_hours']['remaining_unreserved']>=needed


name='portfolio_recurrent_compression_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8];run=ROOT/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in [run,out]:assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for n in ['tmp','cache','mpl']:(run/n).mkdir()
for p in [*SOURCE.glob('*.py'),*SOURCE.glob('*.md'),SOURCE/'resource_plan.json']:assert p.resolve()==p;shutil.copyfile(p,run/p.name)
for n in ['verify_allocation.py','installed_client_evidence.json']:shutil.copyfile(BASE/n,run/n)
for n in ['scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py']:shutil.copyfile(ROOT/'scripts'/n,run/n)
if phase!='profile':
 profile_manifest=json.loads(Path(extra['profile_target']['manifest']['path']).read_text())
 assert plan['allowed_execution_only_changed_files']==['build.py','evaluate.py']
 for p in SOURCE.glob('*.py'):
  if task=='audit' and p.name in plan.get('reporting_only_changed_files',{}):assert sha(run/p.name)==plan['reporting_only_changed_files'][p.name]
  elif p.name not in plan['allowed_execution_only_changed_files']:assert sha(run/p.name)==profile_manifest['sha256'][p.name],('numeric source changed after profile',p.name)
 assert profile_manifest['protocol_sha256']==plan['original_profile_protocol_sha256']

request=dict(account='rrg-lajoiepy_cpu',partition='cpubase_bycore_b1',cpus=1,gpus=0,wall_seconds=wall,memory_gib=4)
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {ROOT}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES=""
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u {run}/{phase}.py
''')
m=dict(milestone='portfolio_recurrent_compression_v2',task=task,kind='cpu',request=request,protocol_sha256=sha(run/'PROTOCOL.md'),authorization_sha256=ledger['portfolio_programme']['authorization_sha256'],output_directory=str(out),references={'resource_design_review':dict(path=plan['review_path'],sha256=plan['review_sha256'])},gate_reports=list(stage['prerequisite_reports']),**extra,runtime_rationale=('120s fixed complete profile with80s guard; four fullcases plus largest structural producer/audit fixtures; failure blocks comparison' if phase=='profile' else 'Explicit reviewed resource addendum: measured conservative complete-workload maxima and byte+member I/O,2x+30s; fixed1860/2640s upper reservations, original admission remainsfalse'),sha256={p.name:sha(p) for p in run.iterdir() if p.is_file()},created_files=['scratch:bounded percase NPZ/JSON traces, costs, results, dependencies/progress; no downloads','home:immutable package, logs, allocation/preflight/accounting,compact report'])
m['resource_plan_sha256']=sha(run/'resource_plan.json');m['profile_original_resource_admission']=False
assert m['protocol_sha256']==stage['protocol_sha256'];(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
