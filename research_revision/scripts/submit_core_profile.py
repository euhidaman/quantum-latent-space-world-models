"""One-shot submission of a costed CPU validation/audit; no retry loop.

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
from budget_scopes import refresh_totals, check_reservation

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
ledger_path = ROOT / 'pilot_budget.json'


def owned(path):
    if path.is_symlink() or not path.resolve().is_relative_to(ROOT) or path.stat().st_uid != os.getuid():
        raise RuntimeError('path not an owned project file: ' + str(path))


def save(ledger):
    refresh_totals(ledger)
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
if manifest['milestone'] != 'core_profile_v1': raise RuntimeError('wrong milestone')
kind = manifest['kind']
if kind not in ('cpu', 'gpu', 'gpu_diagnostic'): raise RuntimeError('invalid stage')
diagnostic = kind == 'gpu_diagnostic'
gpu = kind != 'cpu'
resource_kind = 'gpu' if gpu else 'cpu'
expected_request = {'account': 'rrg-lajoiepy_gpu' if gpu else 'rrg-lajoiepy_cpu',
                    'partition': 'gpubase_bygpu_b1' if gpu else 'cpubase_bycore_b1',
                    'cpus': 2 if gpu else 1, 'gpus': 1 if gpu else 0,
                    'wall_seconds': 60 if diagnostic else (300 if gpu else 180), 'memory_gib': 16 if gpu else 8}
for gate in manifest.get('gate_reports', []):
    path=Path(gate['path'])
    owned(path)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=gate['sha256'] or json.loads(path.read_text())['status']!='passed':
        raise RuntimeError('CPU prerequisite changed or not passed')
if gpu and not manifest.get('gate_reports'): raise RuntimeError('missing CPU prerequisite')
if manifest['request'] != expected_request:
    raise RuntimeError('only the exact prepared core request is supported')
seconds = expected_request['wall_seconds']
if not isinstance(seconds, int) or not 60 <= seconds <= 10800 or seconds % 60:
    raise RuntimeError('request whole minutes, between 1 minute and approved 3-hour limit')
if not manifest.get('runtime_rationale'):
    raise RuntimeError('record realistic runtime rationale before scheduler estimation')
reservation = seconds / 3600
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
    check_reservation(ledger, {'cpu_core_hours': expected_request['cpus'] * reservation,
                               'gpu_hours': expected_request['gpus'] * reservation}, 'core_profile_v1')
    queue = subprocess.run(['squeue', '-u', 'euhid', '-h', '-o', '%i|%j|%T'],
                           capture_output=True, text=True, timeout=30, check=True)
    if queue.stdout.strip():
        raise RuntimeError('own-user scheduler not empty; concurrency gate blocked')
    clean_env = {k: v for k, v in os.environ.items() if not k.startswith('SBATCH_')}
    wall_time = f'{seconds//3600:02d}:{seconds%3600//60:02d}:00'
    def command_for_partition(partition):
        command = ['sbatch', '--parsable', '--account=' + expected_request['account'],
                '--partition=' + partition, '--nodes=1', '--ntasks=1',
                '--cpus-per-task=' + str(expected_request['cpus']), '--mem=' + str(expected_request['memory_gib'])+'G',
                '--time=' + wall_time, '--no-requeue', '--job-name=qiwm-core-' + kind,
                '--chdir=' + str(run), '--output=' + str(run/'slurm.out')]
        if gpu: command.append('--gres=gpu:h100:1')
        return command + [str(run/'job.sh')]
    if ledger['accounts'][resource_kind] != expected_request['account'] or ledger['partitions'][resource_kind] != expected_request['partition']:
        raise RuntimeError('ledger authority differs from fixed submission scope')
    command = choose_partition(run, {**expected_request, 'runtime_rationale': manifest['runtime_rationale']},
                               [ledger['partitions'][resource_kind]], command_for_partition, clean_env)
    # Recheck concurrency after estimates, before the durable reservation.
    queue = subprocess.run(['squeue', '-u', 'euhid', '-h', '-o', '%i|%j|%T'],
                           capture_output=True, text=True, timeout=30, check=True)
    if queue.stdout.strip():
        raise RuntimeError('own-user scheduler became nonempty during preflight')
    item = {'run_directory': str(run), 'status': 'submission_uncertain', 'job_id': None,
            'submitted_utc': datetime.now(timezone.utc).isoformat(), 'request': expected_request,
            'reserved_cpu_core_hours': expected_request['cpus'] * reservation,
            'reserved_gpu_hours': expected_request['gpus'] * reservation, 'milestone': 'core_profile_v1',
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
