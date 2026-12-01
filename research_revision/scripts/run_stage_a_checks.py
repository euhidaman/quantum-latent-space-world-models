"""Run one bounded CPU test suite from a pinned run snapshot, offline."""
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path('/home/euhid/qiwm_nibi')
run = Path(sys.argv[1]).resolve(strict=True)
if not run.is_relative_to(ROOT / 'research_revision/runs') or run.stat().st_uid != os.getuid():
    raise RuntimeError('run outside owned project')
if not os.environ.get('SLURM_JOB_ID') or int(os.environ.get('SLURM_CPUS_PER_TASK', '0')) != 1:
    raise RuntimeError('requires the recorded one-CPU Slurm allocation')
manifest = json.loads((run / 'manifest.json').read_text())
for name, expected in manifest['sha256'].items():
    path = run / name
    if not path.resolve().is_relative_to(run) or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise RuntimeError('snapshot integrity mismatch: ' + name)
os.environ.update(PYTHONPATH=str(run / 'snapshot/src'), PYTHONDONTWRITEBYTECODE='1',
                  HF_HUB_OFFLINE='1', HF_DATASETS_OFFLINE='1', WANDB_MODE='disabled',
                  HF_HUB_DISABLE_TELEMETRY='1', OMP_NUM_THREADS='1',
                  OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', TMPDIR=str(run / 'tmp'))
command = [sys.executable, '-m', 'pytest', '-q', 'snapshot/tests',
           '-p', 'no:cacheprovider', '--junitxml=' + str(run / 'tests.xml')]
started = time.monotonic()
record = {'job_id': os.environ['SLURM_JOB_ID'], 'command': command,
          'python': sys.version, 'dependencies': {p: importlib.metadata.version(p)
          for p in ('torch', 'numpy', 'pytest')}, 'manifest': 'manifest.json',
          'interpretation': 'CPU algebra correctness only; no host baseline or training',
          'created_files': ['output.txt', 'tests.xml', 'record.json', 'slurm.out', 'tmp/']}
with (run / 'output.txt').open('x') as output:
    try:
        result = subprocess.run(command, cwd=run, stdout=output, stderr=subprocess.STDOUT, timeout=480)
        record.update(exit_code=result.returncode, status='passed' if result.returncode == 0 else 'failed')
    except subprocess.TimeoutExpired:
        record.update(exit_code=124, status='timeout')
record['elapsed_seconds'] = round(time.monotonic() - started, 6)
with (run / 'record.json').open('x') as f:
    json.dump(record, f, indent=2)
print(json.dumps(record))
raise SystemExit(record['exit_code'])
