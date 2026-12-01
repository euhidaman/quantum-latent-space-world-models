"""One-shot submission of a costed one-GPU Stage C1 engineering job; no retry loop.

Writes a durable reservation before sbatch. Any ambiguous response remains
reserved and blocks subsequent submissions until reconciled manually.
"""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone
from scheduler_preflight import choose_partition

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
ledger_path = ROOT / 'pilot_budget.json'


def owned(path):
    if path.is_symlink() or not path.resolve().is_relative_to(ROOT) or path.stat().st_uid != os.getuid():
        raise RuntimeError('path not an owned project file: ' + str(path))


def save(ledger):
    ledger['totals'] = {}
    for resource in ('cpu_core_hours', 'gpu_hours'):
        spent = sum(j['actual_' + resource] for j in ledger['jobs'] if j['status'] == 'accounted')
        reserved = sum(j['reserved_' + resource] for j in ledger['jobs'] if j['status'] != 'accounted')
        ledger['totals'][resource] = {'spent': spent, 'reserved': reserved,
                                     'remaining_unreserved': ledger['ceilings'][resource] - spent - reserved}
    temporary = ROOT / 'pilot_budget.pending.json'
    with temporary.open('x') as f:
        json.dump(ledger, f, indent=2)
        f.flush()
        os.fsync(f.fileno())
    temporary.replace(ledger_path)


run = Path(sys.argv[1])
owned(run)
owned(ledger_path)
manifest = json.loads((run / 'manifest.json').read_text())
expected_request = {'account': 'rrg-lajoiepy_gpu', 'partition': 'gpubase_bygpu_b1',
                    'cpus': 2, 'gpus': 1, 'wall_seconds': manifest['request']['wall_seconds'], 'memory_gib': 16}
if manifest['request'] != expected_request:
    raise RuntimeError('only the exact prepared one-H100 request is supported')
seconds = expected_request['wall_seconds']
if not isinstance(seconds, int) or not 60 <= seconds <= 10800 or seconds % 60:
    raise RuntimeError('request whole minutes, between 1 minute and approved 3-hour limit')
if not manifest.get('runtime_rationale'):
    raise RuntimeError('record realistic runtime rationale before scheduler estimation')
reservation = seconds / 3600
for prerequisite in manifest['gate_reports']:
    path=Path(prerequisite['path'])
    if not (path.resolve().is_relative_to(ROOT) or path.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi'))):
        raise RuntimeError('gate outside authorized roots')
    if path.is_symlink() or path.stat().st_uid != os.getuid(): raise RuntimeError('invalid gate owner/path')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=prerequisite['sha256']: raise RuntimeError('changed prerequisite')
    if json.loads(path.read_text())['status']!='passed': raise RuntimeError('prerequisite not passed')
for name, expected in manifest['sha256'].items():
    path = run / name
    owned(path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise RuntimeError('changed snapshot: ' + name)
lock_path = ROOT / 'pilot_budget.lock'
if lock_path.exists():
    owned(lock_path)
with lock_path.open('a') as lock:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    ledger = json.loads(ledger_path.read_text())
    if any(j['status'] != 'accounted' for j in ledger['jobs']):
        raise RuntimeError('prior reservation or accounting unresolved')
    if any(j['run_directory'] == str(run) for j in ledger['jobs']):
        raise RuntimeError('duplicate run submission forbidden')
    used_cpu = sum(j['actual_cpu_core_hours'] for j in ledger['jobs'])
    used_gpu = sum(j['actual_gpu_hours'] for j in ledger['jobs'])
    if used_cpu + 2 * reservation > ledger['ceilings']['cpu_core_hours'] or used_gpu + reservation > ledger['ceilings']['gpu_hours']:
        raise RuntimeError('insufficient cumulative budget')
    queue = subprocess.run(['squeue', '-u', 'euhid', '-h', '-o', '%i|%j|%T'],
                           capture_output=True, text=True, timeout=30, check=True)
    if queue.stdout.strip():
        raise RuntimeError('own-user scheduler not empty; concurrency gate blocked')
    clean_env = {k: v for k, v in os.environ.items() if not k.startswith('SBATCH_')}
    wall_time = f'{seconds//3600:02d}:{seconds%3600//60:02d}:00'
    def command_for_partition(partition):
        return ['sbatch', '--parsable', '--account=rrg-lajoiepy_gpu',
                '--partition=' + partition, '--nodes=1', '--ntasks=1',
                '--cpus-per-task=2', '--gres=gpu:h100:1', '--mem=16G', '--time=' + wall_time, '--no-requeue',
                '--job-name=qiwm-aux-pilot', '--chdir=' + str(run),
                '--output=' + str(run / 'slurm.out'), str(run / 'job.sh')]
    # Only this GPU partition is currently explicitly approved. Visibility of
    # other partitions/associations does not expand the user's approved set.
    if ledger['accounts']['gpu'] != expected_request['account'] or ledger['partitions']['gpu'] != expected_request['partition']:
        raise RuntimeError('ledger authority differs from fixed GPU submission scope')
    command = choose_partition(run, {**expected_request, 'runtime_rationale': manifest['runtime_rationale']},
                               [ledger['partitions']['gpu']], command_for_partition, clean_env)
    # Recheck concurrency after estimates, before the durable reservation.
    queue = subprocess.run(['squeue', '-u', 'euhid', '-h', '-o', '%i|%j|%T'],
                           capture_output=True, text=True, timeout=30, check=True)
    if queue.stdout.strip():
        raise RuntimeError('own-user scheduler became nonempty during preflight')
    item = {'run_directory': str(run), 'status': 'submission_uncertain', 'job_id': None,
            'submitted_utc': datetime.now(timezone.utc).isoformat(), 'request': expected_request,
            'reserved_cpu_core_hours': 2 * reservation, 'reserved_gpu_hours': reservation,
            'pre_submit_own_queue': queue.stdout}
    ledger['jobs'].append(item)
    save(ledger)
    # No automatic resubmission, even if the client response is ambiguous.
    result = subprocess.run(command, capture_output=True, text=True, timeout=45, env=clean_env)
    receipt = {'command': command, 'returncode': result.returncode,
               'stdout': result.stdout, 'stderr': result.stderr}
    with (run / 'submission.json').open('x') as f:
        json.dump(receipt, f, indent=2)
    job_id = result.stdout.strip().split(';')[0]
    if result.returncode == 0 and job_id.isdigit():
        item.update(status='submitted', job_id=job_id)
        save(ledger)
        print(json.dumps(item))
    else:
        raise RuntimeError('submission not confirmed; retain reservation and inspect receipt/scheduler')
