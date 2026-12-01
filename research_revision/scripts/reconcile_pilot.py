"""Reconcile recorded task jobs only; missing accounting retains reservations."""
import fcntl
import json
import os
from pathlib import Path
import subprocess
from datetime import datetime, timezone
from budget_scopes import refresh_totals
from approved_routing import validate_actual_route, validate_gpu_type, AUTHORIZATION

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
ledger_path = ROOT / 'pilot_budget.json'
for path in (ROOT, ledger_path, ROOT / 'pilot_budget.lock'):
    if path.is_symlink() or not path.resolve().is_relative_to(ROOT) or path.stat().st_uid != os.getuid():
        raise RuntimeError('ledger path is not owned and inside project')
terminal = {'COMPLETED', 'FAILED', 'CANCELLED', 'TIMEOUT', 'OUT_OF_MEMORY',
            'NODE_FAIL', 'PREEMPTED', 'BOOT_FAIL', 'DEADLINE', 'REVOKED'}
with (ROOT / 'pilot_budget.lock').open('a') as lock:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    ledger = json.loads(ledger_path.read_text())
    for job in ledger['jobs']:
        if job['status'] == 'accounted':
            continue
        job_id = job['job_id']
        if not job_id or not str(job_id).isdigit():
            raise RuntimeError('ambiguous submission: reconcile ID manually; reservation retained')
        result = subprocess.run(['sacct', '-j', job_id, '-nP', '-X',
                                 '--format=JobIDRaw,User,Account,Partition,State,ElapsedRaw,AllocCPUS,AllocTRES,ExitCode'],
                                capture_output=True, text=True, timeout=30, check=True)
        rows = [line.split('|') for line in result.stdout.splitlines() if line.split('|')[0] == job_id]
        if len(rows) != 1:
            print('Accounting unavailable or ambiguous; reservation retained for ' + job_id)
            continue
        row = rows[0]
        if row[1:3] != ['euhid', job['request']['account']]:
            raise RuntimeError('accounting ownership/resource mismatch')
        validate_actual_route(row[2], job['request']['partition'], row[3])
        state = row[4].split()[0]
        if state not in terminal:
            print(job_id + ' ' + state + '; reservation retained')
            continue
        if not row[5].isdigit() or not row[6].isdigit() or not row[7]:
            raise RuntimeError('terminal job lacks allocation accounting; reservation retained')
        tres = dict(item.split('=', 1) for item in row[7].split(','))
        gpu_keys = [key for key in tres if key.startswith('gres/gpu')]
        if gpu_keys and 'gres/gpu' not in tres:
            raise RuntimeError('GPU aggregate accounting missing; reconcile manually')
        gpus = int(tres.get('gres/gpu', '0'))
        validate_gpu_type(job['request']['gpus'], tres)
        elapsed = int(row[5])
        cpus = int(row[6])
        if gpus != job['request']['gpus'] or cpus != job['request']['cpus']:
            raise RuntimeError('allocated resources differ from request; reconcile manually')
        run = Path(job['run_directory'])
        if run.is_symlink() or not run.resolve().is_relative_to(ROOT / 'runs') or run.stat().st_uid != os.getuid():
            raise RuntimeError('run path outside owned project')
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        receipt = run / ('accounting_' + stamp + '.json')
        with receipt.open('x') as f:
            json.dump({'queried_utc': stamp, 'sacct_stdout': result.stdout,
                       'routing_authorization': AUTHORIZATION,
                       'units': 'elapsed allocation seconds times AllocCPUS/GPU count; not busy CPU time'}, f, indent=2)
        job.update(status='accounted', scheduler_state=state, exit_code=row[8],
                   actual_partition=row[3], routing_authorization=AUTHORIZATION,
                   actual_cpu_core_hours=cpus*elapsed/3600,
                   actual_gpu_hours=gpus*elapsed/3600,
                   elapsed_allocation_seconds=elapsed, accounting_receipt=str(receipt),
                   reserved_cpu_core_hours=0, reserved_gpu_hours=0)
    refresh_totals(ledger)
    totals = ledger['totals']
    temporary = ROOT / 'pilot_budget.pending.json'
    with temporary.open('x') as f:
        json.dump(ledger, f, indent=2)
        f.flush()
        os.fsync(f.fileno())
    temporary.replace(ledger_path)
    print(json.dumps(totals))
