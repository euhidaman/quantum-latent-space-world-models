"""Freeze one CPU fit or dependent audit package; never submits jobs."""
import datetime
import hashlib
import json
import os
import shutil
import sys
import uuid
from pathlib import Path

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
SOURCE = ROOT / 'adaptive_round2_v1'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
task = sys.argv[1]
assert task in ('fit', 'audit')
ledger = json.loads((ROOT / 'pilot_budget.json').read_text())
stage = ledger['adaptive_programme']['rounds'][1]
assert stage['milestone'] == 'adaptive_round2_v1' and stage['state'] == 'frozen'
name = 'adaptive_r2_' + task + '_' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '_' + uuid.uuid4().hex[:8]
run = ROOT / 'runs' / name
output = Path('/scratch/euhid/qiwm_nibi/runs') / name
for p in (run, output):
    assert p.parent.resolve() == p.parent and p.parent.stat().st_uid == os.getuid()
    p.mkdir()
for directory in ('tmp', 'cache', 'mpl'):
    (run / directory).mkdir()
for file in ('PROTOCOL.md', 'config.json', 'kernel.py', 'common.py', 'run.py', 'audit.py', 'build.py'):
    shutil.copyfile(SOURCE / file, run / file)
base = ROOT / 'runs/maintrack_gpu_20261020T060751Z_3ce7131d'
for file in ('verify_allocation.py', 'installed_client_evidence.json'):
    shutil.copyfile(base / file, run / file)
for file in ('scheduler_preflight.py', 'approved_routing.py', 'budget_scopes.py', 'adaptive_coordinator.py', 'adaptive_round_contract.py'):
    shutil.copyfile(ROOT / 'scripts' / file, run / file)
source_runs = {'residual': ROOT / 'runs/adaptive_r1_recorded_retry1_20261020T072145Z_7b6117d1',
               'residual_blind': ROOT / 'runs/adaptive_r1_blind_retry1_20261020T072146Z_8bcdfc9d'}
old = json.loads((base / 'report.json').read_text())
data = next(a for a in old['created_files'] if Path(a['path']).name == 'data.pt')
assets = [data]
producer_reports = {}
for arm, source_run in source_runs.items():
    report = json.loads((source_run / 'report.json').read_text())
    assert report['status'] == 'passed' and len(report['created_files']) == 6
    assets.extend(report['created_files'])
    producer_reports[arm] = {'path': str(source_run / 'report.json'), 'sha256': sha(source_run / 'report.json')}
gates = list(stage['prerequisite_reports'])
extra = {}
if task == 'audit':
    target = Path(sys.argv[2])
    assert target.resolve() == target and target.is_relative_to(ROOT / 'runs')
    report = json.loads((target / 'report.json').read_text())
    assert report['status'] == 'passed'
    job = next(j for j in ledger['jobs'] if j['job_id'] == report['job_id'])
    assert job['status'] == 'accounted' and job['scheduler_state'] == 'COMPLETED' and job['exit_code'] == '0:0'
    gates.append({'path': str(target / 'report.json'), 'sha256': sha(target / 'report.json')})
    extra['target'] = {'run': str(target), 'manifest_sha256': sha(target / 'manifest.json'),
                       'report_sha256': sha(target / 'report.json'), 'allocation_sha256': sha(target / 'allocation_check.json')}
cpus = 2 if task == 'fit' else 1
runner = 'run.py' if task == 'fit' else 'audit.py'
(run / 'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {ROOT}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS={cpus} OPENBLAS_NUM_THREADS={cpus} MKL_NUM_THREADS={cpus} TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {output}/dependencies.json
python -u {run}/{runner} {output}
''')
manifest = {'milestone': 'adaptive_round2_v1', 'round_number': 2, 'task': task, 'kind': 'cpu',
            'protocol_sha256': sha(SOURCE / 'PROTOCOL.md'), 'output_directory': str(output),
            'request': {'account': 'rrg-lajoiepy_cpu', 'partition': 'cpubase_bycore_b1', 'cpus': cpus,
                        'gpus': 0, 'wall_seconds': 180, 'memory_gib': 16},
            'runtime_rationale': 'CPU only: <=108x108 solve with98304outputcolumns and bounded12savedforecast queries; prior audits51–66allocatedseconds plus new CPUBLAS/IO;180s fits bounded3GiBoutput envelope without priority inflation.',
            'data': data, 'assets': assets, 'producer_reports': producer_reports,
            'gate_reports': gates, **extra,
            'sha256': {p.name: sha(p) for p in run.iterdir() if p.is_file()},
            'created_files': ['scratch:report.json', 'scratch:dependencies.json',
                              'fit only:2renderer.pt,2oracle.pt,12causal-and-FP32-plus-variant.pt; <=3GiB total',
                              'allocation_check.json', 'scheduler_preflight.json', 'slurm.out', 'submission.json', 'accounting receipts']}
assert manifest['protocol_sha256'] == stage['protocol_sha256']
(run / 'manifest.json').write_text(json.dumps(manifest, indent=2))
print(run)
