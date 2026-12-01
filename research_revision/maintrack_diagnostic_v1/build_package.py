"""Create unique snapshots without executing experimental code."""
from pathlib import Path
import datetime, hashlib, json, os, shutil, sys, uuid
R=Path('/home/euhid/qiwm_nibi/research_revision');S=R/'maintrack_diagnostic_v1'
kind=sys.argv[1];assert kind in ('cpu','gpu')
gpu=kind=='gpu'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
name='maintrack_'+kind+'_'+stamp+'_'+uuid.uuid4().hex[:8]
run=R/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,out):
    assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid()
    p.mkdir()
for n in ('tmp','mpl','cache','cuda','triton'):(run/n).mkdir()
for p in S.iterdir():
    assert not p.is_symlink()
    if p.is_file():shutil.copyfile(p,run/p.name)
for n in ('scheduler_preflight.py','approved_routing.py','budget_scopes.py','reconcile_pilot.py'):
    shutil.copyfile(R/'scripts'/n,run/n)
cpus=2 if gpu else 1
request={'account':'rrg-lajoiepy_'+kind,'partition':'gpubase_bygpu_b1' if gpu else 'cpubase_bycore_b1',
         'cpus':cpus,'gpus':int(gpu),'wall_seconds':360 if gpu else 120,'memory_gib':16 if gpu else 8}
entry='diagnose.py' if gpu else 'interface_checks.py'
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {R}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS={cpus} OPENBLAS_NUM_THREADS={cpus} MKL_NUM_THREADS={cpus} TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg CUDA_CACHE_PATH={run}/cuda TRITON_CACHE_DIR={run}/triton
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u {run}/{entry} {out}
{f'python -u {run}/evaluate_gates.py {out}' if gpu else ''}
''')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
m={'milestone':'maintrack_diagnostic_v1','kind':kind,'request':request,'output_directory':str(out),
   'runtime_rationale':'13000 fixed updates; prior3000 dense-core program78s, patchGRU cost unmeasured.260s execution plus100s setup/audit/saving uncertainty; fixed6min no score retry.' if gpu else 'Small float64 realification/gradient and nonzero-head CPU interface checks;2min includes modules/imports, no fitting.',
   'feature_cache':{'path':'/scratch/euhid/qiwm_nibi/runs/aux_features_20261019T164918Z_47d4347f/features.pt','sha256':'5152a7fb9aa61e283824d62afc9fdeaca6df8030d694f0fb6ebd8a0d00d6e0b4'},
   'raw_archive':{'path':'/scratch/euhid/qiwm_nibi/data/jepa_wm_wall/6116f042ae7ae4c8e3f1fd2f194f432615664182/wall/wall_single.zip','sha256':'2b4ae4ed0ad03b337efac637f17752e7e7e27f864fec39dc25b51fef490c980d','audit':'only bounded states/actions member hashes freshly checked; archive hash from approved receipt'},
   'old_checkpoints':[],'gate_reports':[]}
# Small durable recovery checkpoints contain model/optimizer/RNG, no large predictions.
refroot=R/'runs/core_blind_20261020T042354Z_b498632c/recovery'
recovery=json.loads((R/'runs/core_blind_20261020T042354Z_b498632c/reference_recovery_manifest.json').read_text())
# Explicit filename discovery bounded to this authorized recovery directory.
for arm in ('purified','orthogonal'):
    for seed in (17,29,43):
        candidates=[p for p in refroot.iterdir() if p.is_file() and p.name==f'reference_{arm}_{seed}_final_recovery.pt']
        assert len(candidates)==1,[p.name for p in candidates]
        p=candidates[0]
        oldmetrics=R/f'runs/core_train_20261020T040604Z_0ec03226/{arm}_{seed}_metrics.json'
        m['old_checkpoints'].append({'path':str(p),'sha256':sha(p),'arm':arm,'seed':seed,
                                    'metrics_path':str(oldmetrics),'metrics_sha256':sha(oldmetrics)})
if gpu:
    gate=Path(sys.argv[2])/'report.json'
    assert gate.resolve().is_relative_to(R/'runs') and json.loads(gate.read_text())['status']=='passed'
    m['gate_reports']=[{'path':str(gate),'sha256':sha(gate)}]
m['sha256']={p.name:sha(p) for p in run.iterdir() if p.is_file()}
m['created_files']=['scratch:report.json','scratch:dependencies.json','scratch:data.pt','scratch:6oldcore_audit.pt','scratch:14model.pt','scratch:14model.json',
                    'allocation_check.json','slurm.out','scheduler_preflight.json','submission.json','accounting_*.json']
(run/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
print(run)
