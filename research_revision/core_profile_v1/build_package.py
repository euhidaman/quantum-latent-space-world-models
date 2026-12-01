"""Prepare a unique immutable package; never submits or executes model code."""
from pathlib import Path
import datetime,hashlib,json,os,shutil,sys,uuid,subprocess
ROOT=Path('/home/euhid/qiwm_nibi/research_revision');SRC=ROOT/'core_profile_v1'
kind=sys.argv[1];assert kind in ('cpu','gpu')
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
name=f'core_{kind}_{stamp}_{uuid.uuid4().hex[:8]}'
run=ROOT/'runs'/name;output=Path('/scratch/euhid/qiwm_nibi/runs')/name
for path in (run,output):
    assert path.parent.resolve()==path.parent and path.parent.stat().st_uid==os.getuid()
    path.mkdir()
for name in ('tmp','mpl','cache','cuda','triton'):(run/name).mkdir()
files=['latent_core.py','check_core.py','config.json','PROTOCOL.md','design_manifest.json','verify_allocation.py','test_budget_scopes.py','build_package.py']
if kind=='gpu':files.append('profile_core.py')
for name in files:shutil.copyfile(SRC/name,run/name)
for name in ('submit_core_profile.py','scheduler_preflight.py','approved_routing.py','budget_scopes.py','reconcile_pilot.py'):shutil.copyfile(ROOT/'scripts'/name,run/name)
shutil.copyfile(ROOT/'runs/aux_features_20261019T164918Z_47d4347f/report.json',run/'encoder_cache_report.json')
gpu=kind=='gpu';cpus=2 if gpu else 1
if gpu:shutil.copyfile(ROOT/'runs/core_gpu_diagnostic_20261020T032747Z_494742ea/installed_client_evidence.json',run/'installed_client_evidence.json')
request=dict(account='rrg-lajoiepy_gpu' if gpu else 'rrg-lajoiepy_cpu',partition='gpubase_bygpu_b1' if gpu else 'cpubase_bycore_b1',cpus=cpus,gpus=int(gpu),wall_seconds=300 if gpu else 180,memory_gib=16 if gpu else 8)
entry='profile_core.py' if gpu else 'check_core.py'
job=f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {ROOT}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS={cpus} OPENBLAS_NUM_THREADS={cpus} MKL_NUM_THREADS={cpus} TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg CUDA_CACHE_PATH={run}/cuda TRITON_CACHE_DIR={run}/triton
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8
python {run}/verify_allocation.py
python -u {run}/{entry} {output}
'''
(run/'job.sh').write_text(job)
m={'milestone':'core_profile_v1','kind':kind,'request':request,'output_directory':str(output),'runtime_rationale':'Bounded 26 optimizer updates and 10 inference forwards, dense 16/32 generators; 5 minutes includes imports and validation.' if gpu else 'New small dense algebra/gradient/interface checks and 4-row sanitized bundle; 3 minutes includes imports and fixture serialization.',
   'feature_cache':{'path':'/scratch/euhid/qiwm_nibi/runs/aux_features_20261019T164918Z_47d4347f/features.pt','sha256':'5152a7fb9aa61e283824d62afc9fdeaca6df8030d694f0fb6ebd8a0d00d6e0b4'},'gate_reports':[]}
if gpu:
    cpu=Path(sys.argv[2]);report=json.loads((cpu/'report.json').read_text());assert report['status']=='passed'
    m['gate_reports']=[{'path':str(cpu/'report.json'),'sha256':hashlib.sha256((cpu/'report.json').read_bytes()).hexdigest()}]
    m['cpu_artifacts']={Path(x['path']).name:x for x in report['created_files']}
m['sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in run.iterdir() if p.is_file()}
(run/'manifest.json').write_text(json.dumps(m,indent=2))
# Lightweight stdlib-only tests, no model execution on the login node.
p=subprocess.run([sys.executable,'-m','unittest','test_budget_scopes','-v'],cwd=run,capture_output=True,text=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(run)})
(run/'budget_guard_checks.json').write_text(json.dumps({'status':'passed' if p.returncode==0 else 'failed','stdout':p.stdout,'stderr':p.stderr,'returncode':p.returncode},indent=2))
assert p.returncode==0
print(run)
