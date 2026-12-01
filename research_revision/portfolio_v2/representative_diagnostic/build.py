"""Freeze one reviewed J8 package; no computation or scheduler mutation."""
import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
R=Path('/home/euhid/qiwm_nibi/research_revision');S=R/'portfolio_v2/representative_diagnostic';BASE=R/'runs/portfolio_recurrent_compression_audit_20261021T065814Z_f00013b6'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ['profile','evaluate','audit'];l=json.loads((R/'pilot_budget.json').read_text());stage=next(e for e in l['portfolio_programme']['experiments'] if e['milestone']=='portfolio_representative_diagnostic_v2')
def binding(run):
 assert run.resolve()==run and run.is_relative_to(R/'runs');report=json.loads((run/'report.json').read_text());job=next(j for j in l['jobs'] if j.get('job_id')==report['job_id'])
 assert report['status']=='passed' and job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 return {k:dict(path=str(p),sha256=sha(p)) for k,p in [('manifest',run/'manifest.json'),('report',run/'report.json'),('allocation',run/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]}
extra=dict(source_target=binding(R/'runs/portfolio_recurrent_compression_evaluate_20261021T064541Z_b9be63c0'),accepted_audit_target=binding(BASE),reference_target=binding(R/'runs/portfolio_joint_reference_evaluate_20261021T043238Z_b5c0888b'));wall=60;profile=None
if task=='evaluate':profile=Path(sys.argv[2]);extra['profile_target']=binding(profile)
if task=='audit':
 previous=Path(sys.argv[2]);extra['target']=binding(previous);m=json.loads((previous/'manifest.json').read_text());assert m['task']=='evaluate';extra['profile_target']=m['profile_target'];profile=Path(extra['profile_target']['manifest']['path']).parent
if profile:
 assert sum(p.stat().st_size for p in profile.iterdir() if p.name in json.loads((profile/'manifest.json').read_text())['sha256'])<=512*1024
 assert all(Path(v['path']).stat().st_size<=256*1024 for v in extra['profile_target'].values())
 pm=json.loads((profile/'manifest.json').read_text());pr=json.loads((profile/'report.json').read_text());assert pm['task']=='profile' and pr['resource_admission']['accepted'];wall=pr['resource_admission']['requests_seconds'][0 if task=='evaluate' else 1]
 for p in [*S.glob('*.py'),S/'PROTOCOL.md']:assert sha(p)==pm['sha256'][p.name],('changed after profile',p.name)
 assert extra['source_target']==pm['source_target'] and extra['accepted_audit_target']==pm['accepted_audit_target'] and extra['reference_target']==pm['reference_target']
assert type(wall) is int and wall in [60,120]
needed=wall+(pr['resource_admission']['requests_seconds'][1] if task=='evaluate' else 0)
assert l['totals']['cpu_core_hours']['remaining_unreserved']>=needed/3600+l['closure_allowance']['cpu_core_hours']
assert l['milestones']['portfolio_representative_diagnostic_v2']['totals']['cpu_core_hours']['remaining_unreserved']>=needed/3600
name='portfolio_representative_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8];run=R/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in [run,out]:assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for n in ['tmp','cache','mpl']:(run/n).mkdir()
for p in [*S.glob('*.py'),*S.glob('*.md')]:assert p.resolve()==p;shutil.copyfile(p,run/p.name)
for n in ['verify_allocation.py','installed_client_evidence.json']:shutil.copyfile(BASE/n,run/n)
for n in ['scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py']:shutil.copyfile(R/'scripts'/n,run/n)
request=dict(account='rrg-lajoiepy_cpu',partition='cpubase_bycore_b1',cpus=1,gpus=0,wall_seconds=wall,memory_gib=4)
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {R}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES=""
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u {run}/{task}.py
''')
m=dict(milestone='portfolio_representative_diagnostic_v2',task=task,kind='cpu',request=request,protocol_sha256=sha(run/'PROTOCOL.md'),authorization_sha256=l['portfolio_programme']['authorization_sha256'],output_directory=str(out),references={},gate_reports=stage['prerequisite_reports'],**extra,runtime_rationale='60s complete bounded profile; full jobs use frozen whole-case measured extrapolation with all integrity hashes,2x+30s,<=120s each; inclusive.10CPUh and no automatic retry',sha256={p.name:sha(p) for p in run.iterdir() if p.is_file()},created_files=['scratch:<=128MiB unique NPZ/JSON evidence and dependencies; no downloads','home:immutable sources,logs,allocation,preflight,accounting,compactreports'])
assert sum(p.stat().st_size for p in run.iterdir() if p.is_file())<=512*1024
assert m['protocol_sha256']==stage['protocol_sha256'];(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
