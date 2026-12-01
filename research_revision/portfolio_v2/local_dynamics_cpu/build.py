"""Freeze reviewed D1 source; no numerics, scheduler calls or hidden downloads."""
import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
R=Path('/home/euhid/qiwm_nibi/research_revision');S=R/'portfolio_v2/local_dynamics_cpu';BASE=R/'runs/portfolio_dynamic_reference_evaluate_20261021T080757Z_717c99c6'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ['profile_cpu','fit_cpu','audit_cpu'];canonical=task.removesuffix('_cpu');ledger=json.loads((R/'pilot_budget.json').read_text());stage=next(e for e in ledger['portfolio_programme']['experiments'] if e['milestone']=='portfolio_local_dynamics_v2');extra={};wall=180;gpu=False
if True:
 previous=Path(sys.argv[2]);assert previous.resolve()==previous and previous.is_relative_to(R/'runs')
 pm=json.loads((previous/'manifest.json').read_text());pr=json.loads((previous/'report.json').read_text());assert pm['task']=={'profile_cpu':'checks','fit_cpu':'profile_cpu','audit_cpu':'fit_cpu'}[task] and pr['status']=='passed'
 job=next(j for j in ledger['jobs'] if j['job_id']==pr['job_id']);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 for name in (['model.py','data.py','learning.py','independent.py','evidence.py','metrics.py','auditor.py','PROTOCOL.md'] if task=='profile_cpu' else [p.name for p in [*S.glob('*.py'),S/'PROTOCOL.md',S/'HARDWARE_ADDENDUM.md']]):assert sha(S/name)==pm['sha256'][name],('sourcechanged',name)
 extra['target']={k:dict(path=str(p),sha256=sha(p)) for k,p in [('manifest',previous/'manifest.json'),('report',previous/'report.json'),('allocation',previous/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]}
 if task=='profile_cpu':assert pr['admission']
 if task=='fit_cpu':
  admission=pr['resource_admission'];assert admission['accepted'];wall=admission['requests_seconds'][0];extra['audit_wall_seconds']=admission['requests_seconds'][1]
 if task=='audit_cpu':wall=pm['audit_wall_seconds']
assert 60<=wall<=({'fit_cpu':3600,'audit_cpu':600}.get(task,180)) and wall%60==0
if task=='fit_cpu':
 for index,totals in enumerate([ledger['totals'],ledger['milestones']['portfolio_local_dynamics_v2']['totals']]):
  assert totals['gpu_hours']['remaining_unreserved']>=0+(ledger['closure_allowance']['gpu_hours'] if index==0 else 0)
  assert totals['cpu_core_hours']['remaining_unreserved']>=(wall+extra['audit_wall_seconds'])/3600+(ledger['closure_allowance']['cpu_core_hours'] if index==0 else 0)
name='portfolio_local_dynamics_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8];run=R/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,out):assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for n in ['tmp','cache','mpl']:(run/n).mkdir()
for p in [*S.glob('*.py'),S/'PROTOCOL.md',S/'AUTHORIZATION_ADDENDUM.md',S/'HARDWARE_ADDENDUM.md']:assert p.resolve()==p;shutil.copyfile(p,run/p.name)
for n in ['verify_allocation.py','installed_client_evidence.json']:shutil.copyfile(BASE/n,run/n)
for n in ['scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py']:shutil.copyfile(R/'scripts'/n,run/n)
request=dict(account='rrg-lajoiepy_gpu' if gpu else 'rrg-lajoiepy_cpu',partition='gpubase_bygpu_b1' if gpu else 'cpubase_bycore_b1',cpus=2 if gpu else 1,gpus=int(gpu),wall_seconds=wall,memory_gib=8 if task in ('fit_cpu','audit_cpu') else 4)
entry='profile_dynamics' if task=='profile_cpu' else canonical
mask='' if gpu else 'export CUDA_VISIBLE_DEVICES=""\n'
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
m=dict(milestone='portfolio_local_dynamics_v2',task=task,kind='gpu' if gpu else 'cpu',request=request,protocol_sha256=sha(run/'PROTOCOL.md'),authorization_sha256=ledger['portfolio_programme']['authorization_sha256'],output_directory=str(out),references={},gate_reports=stage['prerequisite_reports'],**extra,runtime_rationale='CPUalternativeprofile180s; noGPU;  fixed57344update fit and full20checkpoint replay audit admitted only by complete measured2xmargin plus import overhead,<=3600sfit/600saudit; sameinclusivecap1.25GPUh/2.75CPUh includes previous27CPU seconds; hardwareamendmentbound',sha256={p.name:sha(p) for p in run.iterdir() if p.is_file()},created_files=['scratch:<=500MiB unique local generated data/checkpoints/curves/predictions/reports/dependencies','home:immutable source/config/manifest,review,scheduler/accounting/allocation/logs'])
assert m['protocol_sha256']==stage['protocol_sha256'];(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
