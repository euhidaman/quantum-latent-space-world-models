"""Immutable J2d package preparation; all numerical work runs through Slurm."""
import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
ROOT=Path('/home/euhid/qiwm_nibi/research_revision');SOURCE=ROOT/'portfolio_v2/predictive_refinement'
BASE=ROOT/'runs/portfolio_common_em_produce_20261020T143803Z_22c5537e'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ('checks','checks_repaired','diagnose','produce','audit','audit_diagnose','audit_isolate')
l=json.loads((ROOT/'pilot_budget.json').read_text());e=next(x for x in l['portfolio_programme']['experiments'] if x['milestone']=='portfolio_predictive_refinement_v2')
name='portfolio_predictive_refinement_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=ROOT/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,out):
 assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for d in ('tmp','cache','mpl'):(run/d).mkdir()
for p in [*SOURCE.glob('*.md'),*SOURCE.glob('*.py')]:shutil.copyfile(p,run/p.name)
for f in ('verify_allocation.py','installed_client_evidence.json'):shutil.copyfile(BASE/f,run/f)
for f in ('scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py'):shutil.copyfile(ROOT/'scripts'/f,run/f)
extra={};gates=list(e['prerequisite_reports'])
if task in ('diagnose','checks_repaired'):
 failed=ROOT/'runs/portfolio_predictive_refinement_checks_20261020T170145Z_daa759ec'
 failure=json.loads((failed/'report.json').read_text());assert failure['status']=='failed' and failure['job_id']=='24679727'
 job=next(j for j in l['jobs'] if j['job_id']=='24679727');assert job['status']=='accounted' and job['scheduler_state']=='FAILED'
 extra['failure_evidence']={label:dict(path=str(p),sha256=sha(p)) for label,p in [('manifest',failed/'manifest.json'),('report',failed/'report.json'),('allocation',failed/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]}

if task in ('audit_diagnose','audit_isolate'):
 failed=ROOT/'runs/portfolio_predictive_refinement_audit_20261020T173720Z_82c802b9'
 failure=json.loads((failed/'report.json').read_text());assert failure['status']=='failed' and failure['job_id']=='24681819'
 job=next(j for j in l['jobs'] if j['job_id']=='24681819');assert job['status']=='accounted' and job['scheduler_state']=='FAILED'
 extra['failure_evidence']={label:dict(path=str(p),sha256=sha(p)) for label,p in [('manifest',failed/'manifest.json'),('report',failed/'report.json'),('accounting',Path(job['accounting_receipt']))]}
if task=='audit_isolate':
 diagnostic=ROOT/'runs/portfolio_predictive_refinement_audit_diagnose_20261020T174355Z_b1b53b82/report.json'
 assert json.loads(diagnostic.read_text())['correctness_gate_passed'] is False
 extra['diagnostic_report']=dict(path=str(diagnostic),sha256=sha(diagnostic));gates.append(extra['diagnostic_report'])
if task=='checks_repaired':
 diagnostic=ROOT/'runs/portfolio_predictive_refinement_diagnose_20261020T171343Z_62622a17/report.json'
 extra['diagnostic_report']=dict(path=str(diagnostic),sha256=sha(diagnostic));gates.append(extra['diagnostic_report'])
if task in ('produce','audit','audit_diagnose','audit_isolate'):
 target=Path(sys.argv[2]);assert target.resolve()==target and target.is_relative_to(ROOT/'runs')
 rep=json.loads((target/'report.json').read_text());assert rep['status']=='passed'
 job=next(j for j in l['jobs'] if j['job_id']==rep['job_id']);assert job['run_directory']==str(target);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 assert rep['task']==('checks_repaired' if task=='produce' else 'produce')
 if task=='produce':
  assert rep['profile']['admission']
  checked=json.loads((target/'manifest.json').read_text())
  for component in ('refine.py','replay.py','process.py','audit_process.py'):
   assert sha(run/component)==checked['sha256'][component], 'profiled implementation changed'
 extra['target']={'job_id':job['job_id']}
 for label,p in [('manifest',target/'manifest.json'),('report',target/'report.json'),('allocation',target/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]:extra['target'][label]={'path':str(p),'sha256':sha(p)}
 gates.append(extra['target']['report'])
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
python -u {run}/{task}.py
''')
m=dict(milestone='portfolio_predictive_refinement_v2',task=task,kind='cpu',protocol_sha256=sha(run/'PROTOCOL.md'),authorization_sha256=l['portfolio_programme']['authorization_sha256'],output_directory=str(out),references={},gate_reports=gates,**extra,request=dict(account='rrg-lajoiepy_cpu',partition='cpubase_bycore_b1',cpus=1,gpus=0,wall_seconds=60 if task in ('diagnose','checks_repaired','audit_diagnose','audit_isolate') else 120 if task=='checks' else 120,memory_gib=4),runtime_rationale='J2d measured profile projects34.83s producer/47.57s audit including2x margin+15s;120s1CPU4GiB requests allow full artifact/metric/audit overhead,100s guards. Checks_repaired60s/45sguard. Offline.',sha256={p.name:sha(p) for p in run.iterdir() if p.is_file()},created_files=['scratch:all24case data,initial/bestcores,curves,posteriors,forecasts,metrics,report,dependencies; expected<200MiB','home:scheduler,allocation,accounting,compactreport,logs'])
assert m['protocol_sha256']==e['protocol_sha256'];(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
