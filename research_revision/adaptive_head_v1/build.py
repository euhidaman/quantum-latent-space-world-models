from pathlib import Path
import datetime,hashlib,json,os,shutil,sys,uuid
root=Path('/home/euhid/qiwm_nibi/research_revision');source=root/'adaptive_head_v1';kind=sys.argv[1];assert kind in ('fit','audit')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
name='adaptive_head_'+kind+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=root/'runs'/name;output=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,output):assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for d in ('tmp','cache','cuda','triton','mpl'):(run/d).mkdir()
for n in ('run.py','audit.py','build.py','PROTOCOL.md'):shutil.copyfile(source/n,run/n)
previous=root/'runs/maintrack_gpu_20261020T060751Z_3ce7131d'
for n in ('models.py','verify_allocation.py','installed_client_evidence.json'):shutil.copyfile(previous/n,run/n)
for n in ('scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py'):shutil.copyfile(root/'scripts'/n,run/n)
assets=[];gates=[];extra={}
if kind=='fit':
 report=json.loads((previous/'report.json').read_text())
 for n in ('data.pt','tiny_residual_17.pt','tiny_residual_29.pt'):
  ref=next(x for x in report['created_files'] if Path(x['path']).name==n);assets.append(ref)
 gate=root/'runs/maintrack_audit_20261020T061855Z_1230f24c/report.json';gates=[{'path':str(gate),'sha256':sha(gate)}]
else:
 target=Path(sys.argv[2]);assert target.resolve()==target and target.is_relative_to(root/'runs')
 prior=json.loads((target/'manifest.json').read_text());gate=target/'report.json';report=json.loads(gate.read_text());assert report['status']=='passed'
 ledger=json.loads((root/'pilot_budget.json').read_text());job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id']);assert job['status']=='accounted' and job['exit_code']=='0:0'
 gates=[{'path':str(gate),'sha256':sha(gate)}];extra={'audit_target':str(target),'audit_manifest_sha256':sha(target/'manifest.json'),'audit_allocation_sha256':sha(target/'allocation_check.json')}
runner='run.py' if kind=='fit' else 'audit.py'
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {root}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg CUDA_CACHE_PATH={run}/cuda TRITON_CACHE_DIR={run}/triton
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {output}/dependencies.json
python -u {run}/{runner} {output}
''')
m={'milestone':'adaptive_head_v1','kind':'cpu','stage':kind,'output_directory':str(output),'request':{'account':'rrg-lajoiepy_cpu','partition':'cpubase_bycore_b1','cpus':1,'gpus':0,'wall_seconds':60 if kind=='fit' else 120,'memory_gib':8},'runtime_rationale':'Single corrected fit retry: prior runner1.924s/allocation17s;60s sufficient for two tinyCPU forwards/33columnsolves with imports/IO. Audit120s includes sourcehashes/replays/independent reductions.17sfailed+60sretry+120saudit=197s<240sstagecap.','assets':assets,'gate_reports':gates,**extra,'sha256':{p.name:sha(p) for p in run.iterdir() if p.is_file()},'created_files':['head_17.pt','head_29.pt','report.json','dependencies.json','allocation_check.json','slurm.out','scheduler_preflight.json','submission.json','accounting_*.json']}
(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
