"""One-shot packaging only after a passed cache. Never submits or executes models."""
from pathlib import Path
import json,hashlib,shutil,datetime,uuid,os
R=Path('/home/euhid/qiwm_nibi/research_revision');S=Path('/scratch/euhid/qiwm_nibi')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb')as f:
        for b in iter(lambda:f.read(1024**2),b''):h.update(b)
    return h.hexdigest()
feature=R/'runs/aux_features_20261019T164918Z_47d4347f';output=S/'runs'/feature.name
report_path=output/'report.json';report=json.loads(report_path.read_text())
assert report['status']=='passed' and report['windows']==48
assert len(report['image_member_sha256'])==16
assert report['weights_before']==report['weights_after']
cache=output/'features.pt';assert not cache.is_symlink() and cache.resolve().is_relative_to(S) and cache.stat().st_uid==os.getuid()
assert sha(cache)==report['created_files'][0]['sha256']
prospective=json.loads((R/'pilot_v1/prospective_training_20261019T170931Z.json').read_text())
for p,h in prospective['sha256'].items():assert sha(Path(p))==h,('changed prospective file',p)
# This protocol has one planned training submission. Recover an existing
# package/attempt explicitly; never mint another ID on a blind resumed call.
existing=[p.name for p in (R/'runs').iterdir() if p.name.startswith('aux_train_')]
if existing:raise RuntimeError('Recover existing StageC1 training package(s), do not duplicate: '+repr(existing))
name='aux_train_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=R/'runs'/name;run.mkdir();dest=S/'runs'/name;dest.mkdir()
for dirname in ('tmp','mpl','cache','cuda','triton'):(run/dirname).mkdir()
for p in (run,dest):assert p.resolve()==p and p.stat().st_uid==os.getuid()
(run/'snapshot/qiwm_nibi').mkdir(parents=True)
for name in ('__init__.py','auxiliary.py'):shutil.copyfile(R.parent/'src/qiwm_nibi'/name,run/'snapshot/qiwm_nibi'/name)
for name in ('train_auxiliary.py','analyze_report.py','verify_outputs.py','PROTOCOL.md','MATH_MAPPING.md','config.json','data_manifest.json'):
    shutil.copyfile(R/'pilot_v1'/name,run/name)
for name in ('submit_pilot_gpu.py','scheduler_preflight.py','approved_routing.py'):
    shutil.copyfile(R/'scripts'/name,run/name)
shutil.copyfile(R/'runs/wall_env_setup_20261019T104336Z_84901bdb/requirements.lock.txt',run/'requirements.lock.txt')
job=f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {R}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run}/snapshot PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg CUDA_CACHE_PATH={run}/cuda TRITON_CACHE_DIR={run}/triton
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8
python -u {run}/train_auxiliary.py {dest}
'''
(run/'job.sh').write_text(job)
gates=[report_path,feature/'feature_verification.json',feature/'postrun_source_verification.json',
       R/'runs/aux_correctness_20261019T164149Z_fe7ca158/correctness.json']
m={'request':{'account':'rrg-lajoiepy_gpu','partition':'gpubase_bygpu_b1','cpus':2,'gpus':1,'wall_seconds':300,'memory_gib':16},
   'runtime_rationale':'Two fixed seeds times2arms times200tinyupdates=800updates on cached features; no encoder/host forwards. CPU correctness suite15.9s included complex finite differences;5min is bounded firstGPUtraining allowance. No automatic retry or shortened protocol.',
   'gate_reports':[{'path':str(p),'sha256':sha(p)}for p in gates],
   'feature_cache':{'path':str(cache),'sha256':sha(cache),'bytes':cache.stat().st_size},'output':str(dest),
   'sha256':{str(p.relative_to(run)):sha(p)for p in run.rglob('*')if p.is_file()},
   'created_files':['scratch:psc_17_final.pt','scratch:tt_17_final.pt','scratch:psc_29_final.pt','scratch:tt_29_final.pt','scratch:report.json','slurm.out','submission.json','scheduler_preflight.json','accounting_*.json','tmp/','mpl/','cache/','cuda/','triton/'],
   'review_required':'Exact independent ACCEPT before preflight/reservation/submission; execute this run snapshot submit_pilot_gpu.py with its pinned local routing/preflight modules. This packaging script never submits.'}
(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
