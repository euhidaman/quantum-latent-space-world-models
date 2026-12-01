"""Freeze J6 package only; no numeric work or submission."""
import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
ROOT=Path('/home/euhid/qiwm_nibi/research_revision');SOURCE=ROOT/'portfolio_v2/kraus_reduction'
BASE=ROOT/'runs/portfolio_fourier_oracle_audit_20261021T041818Z_96cff7c9'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ('evaluate','audit')
l=json.loads((ROOT/'pilot_budget.json').read_text());e=next(x for x in l['portfolio_programme']['experiments'] if x['milestone']=='portfolio_kraus_reduction_v2')
name='portfolio_kraus_reduction_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=ROOT/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in [run,out]:assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for n in ['tmp','cache','mpl']:(run/n).mkdir()
for p in [*SOURCE.glob('*.py'),*SOURCE.glob('*.md')]:assert p.resolve()==p;shutil.copyfile(p,run/p.name)
for n in ['verify_allocation.py','installed_client_evidence.json']:shutil.copyfile(BASE/n,run/n)
for n in ['scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py']:shutil.copyfile(ROOT/'scripts'/n,run/n)
gates=list(e['prerequisite_reports']);extra={}
ref=ROOT/'runs/portfolio_joint_instrument_evaluate_20261021T051843Z_7b64af65'
rj=next(j for j in l['jobs'] if j['run_directory']==str(ref));assert rj['status']=='accounted'
extra['reference_target']={k:dict(path=str(p),sha256=sha(p)) for k,p in [('manifest',ref/'manifest.json'),('report',ref/'report.json'),('allocation',ref/'allocation_check.json'),('accounting',Path(rj['accounting_receipt']))]}
assert sha(run/'inference.py')==json.loads((ref/'manifest.json').read_text())['sha256']['core.py']
if task=='audit':
 prev=Path(sys.argv[2]);assert prev.resolve()==prev and prev.is_relative_to(ROOT/'runs')
 report=json.loads((prev/'report.json').read_text());assert report['status']=='passed' and report['task']=='evaluate'
 job=next(j for j in l['jobs'] if j['job_id']==report['job_id']);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 pm=json.loads((prev/'manifest.json').read_text())
 for n in ['inference.py','reduction.py','independent.py','reference.py','evaluate.py','audit.py','runtime.py','PROTOCOL.md']:assert sha(run/n)==pm['sha256'][n]
 extra['target']={k:dict(path=str(p),sha256=sha(p)) for k,p in [('manifest',prev/'manifest.json'),('report',prev/'report.json'),('allocation',prev/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]}
 gates.append(extra['target']['report'])
request=dict(account='rrg-lajoiepy_cpu',partition='cpubase_bycore_b1',cpus=1,gpus=0,wall_seconds=120,memory_gib=4)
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
m=dict(milestone='portfolio_kraus_reduction_v2',task=task,kind='cpu',request=request,protocol_sha256=sha(run/'PROTOCOL.md'),authorization_sha256=l['portfolio_programme']['authorization_sha256'],output_directory=str(out),references={},gate_reports=gates,**extra,runtime_rationale='72 exact auxiliary-reduced states plus fixed supplemental fixtures; matched 5-repeat readout timings.120s1CPU80s guard, J5 evaluator3.34s+audit1.77s basis; exact SVD/readout overhead conservatively bounded. No fitting/lossy truncation; .10CPUh inclusive cap.',sha256={p.name:sha(p) for p in run.iterdir() if p.is_file()},created_files=['scratch:states.npz,states.json,extras.json,timings.json,report,dependencies; under100MiB','home:immutable code,logs,allocation,preflight,accounting,compact reports'])
assert m['protocol_sha256']==e['protocol_sha256'];(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
