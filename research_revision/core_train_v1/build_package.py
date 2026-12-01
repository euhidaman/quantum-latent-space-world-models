from pathlib import Path
import datetime,hashlib,json,os,shutil,uuid
R=Path('/home/euhid/qiwm_nibi/research_revision');S=R/'core_train_v1';stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');name='core_train_'+stamp+'_'+uuid.uuid4().hex[:8];run=R/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,out):
    assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for d in ('tmp','mpl','cache','cuda','triton'):(run/d).mkdir()
for p in S.iterdir():
    assert not p.is_symlink()
    if p.is_file():shutil.copyfile(p,run/p.name)
for n in ('scheduler_preflight.py','approved_routing.py','budget_scopes.py','reconcile_pilot.py'):shutil.copyfile(R/'scripts'/n,run/n)
request={'account':'rrg-lajoiepy_gpu','partition':'gpubase_bygpu_b1','cpus':2,'gpus':1,'wall_seconds':240,'memory_gib':16}
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {R}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg CUDA_CACHE_PATH={run}/cuda TRITON_CACHE_DIR={run}/triton
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u {run}/interface_checks.py
python -u {run}/train_core.py {out}
''')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
gates=[R/'runs/core_cpu_20261020T030138Z_eb33e980/report.json',R/'runs/core_gpu_20261020T033643Z_a1976332/report.json']
m={'milestone':'core_train_v1','kind':'gpu','request':request,'output_directory':str(out),'runtime_rationale':'3000 fixed updates B4 H3; measured B2 projection37.22s, unmeasured doubling74.45s plus70s setup/eval/saving;4min includes uncertainty and fullcache sanitation. No encoder/host forwards.', 'feature_cache':{'path':'/scratch/euhid/qiwm_nibi/runs/aux_features_20261019T164918Z_47d4347f/features.pt','sha256':'5152a7fb9aa61e283824d62afc9fdeaca6df8030d694f0fb6ebd8a0d00d6e0b4'},'gate_reports':[{'path':str(p),'sha256':sha(p)} for p in gates],'sha256':{p.name:sha(p) for p in run.iterdir() if p.is_file()},'created_files':['scratch:sanitized_data.pt','scratch:data_audit.json','scratch:batch_streams.json','scratch:dependencies.json','scratch:6initial+6final.pt','scratch:6metrics.json','scratch:report.json','allocation_check.json','slurm.out','scheduler_preflight.json','submission.json','accounting_*.json']}
(run/'manifest.json').write_text(json.dumps(m,indent=2)+'\n');print(run)
