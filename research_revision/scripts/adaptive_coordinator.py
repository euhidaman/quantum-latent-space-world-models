"""Single adaptive submission coordinator; conservative concurrent reservations.

All reserved jobs count against running limits, so any possible simultaneous
start is safe. Ambiguous submissions block new admission until reconciled.
Uses the same flock as accounting. No retries and no scheduler mutations except
one approved sbatch invocation per immutable package.
"""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone
from budget_scopes import refresh_totals, check_reservation
from scheduler_preflight import choose_partition
from adaptive_round_contract import validate_round
from portfolio_contract import validate_portfolio

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')


def owned(path):
    path = Path(path)
    if path.resolve() != path or not path.is_relative_to(ROOT) or path.stat().st_uid != os.getuid():
        raise RuntimeError('unsafe path: ' + str(path))
    return path


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(ledger, root=ROOT):
    refresh_totals(ledger)
    path = root / 'pilot_budget.pending.json'
    with path.open('x') as f:
        json.dump(ledger, f, indent=2)
        f.flush()
        os.fsync(f.fileno())
    path.replace(root / 'pilot_budget.json')
    fd = os.open(root, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def admission(ledger, request, milestone, run):
    active = [j for j in ledger['jobs'] if j['status'] != 'accounted']
    if any(j['status'] == 'submission_uncertain' or not j.get('job_id') for j in active):
        raise RuntimeError('ambiguous submission blocks admission; retain reservation')
    if any(j['run_directory'] == str(run) for j in ledger['jobs']):
        raise RuntimeError('duplicate run')
    c = ledger['ceilings']
    if milestone not in ledger['milestones']:
        raise RuntimeError('not authorized adaptive milestone')
    if milestone.startswith('portfolio_'):
        validate_portfolio(ledger, milestone)
    elif milestone not in ('adaptive_head_v1', 'adaptive_test'):
        validate_round(ledger, milestone)
    if ledger['milestones'][milestone].get('completion'):
        raise RuntimeError('closed milestone')
    gpu = request['gpus']
    kind = 'gpu' if gpu else 'cpu'
    if (gpu not in (0, 1) or request['account'] != ledger['accounts'][kind]
            or request['partition'] != ledger['partitions'][kind]):
        raise RuntimeError('unapproved resource route')
    for key in ('cpus', 'wall_seconds', 'memory_gib', 'gpus'):
        if type(request[key]) is not int or request[key] < (0 if key == 'gpus' else 1):
            raise RuntimeError('invalid request')
    if request['wall_seconds'] > c['seconds_per_job'] or request['wall_seconds'] % 60:
        raise RuntimeError('invalid wall time')
    requests = [j['request'] for j in active] + [request]
    checks = {
        'concurrent_jobs': len(requests),
        'nonterminal_jobs': len(requests),
        'concurrent_gpu_jobs': sum(r['gpus'] == 1 for r in requests),
        'concurrent_cpu_jobs': sum(r['gpus'] == 0 for r in requests),
        'concurrent_cpus': sum(r['cpus'] for r in requests),
        'concurrent_memory_gib': sum(r['memory_gib'] for r in requests),
    }
    if any(v > c[k] for k, v in checks.items()):
        raise RuntimeError('concurrent reservation limit: ' + str(checks))
    amount = dict(cpu_core_hours=request['cpus'] * request['wall_seconds'] / 3600,
                  gpu_hours=gpu * request['wall_seconds'] / 3600)
    check_reservation(ledger, amount, milestone)
    for resource, value in amount.items():
        if ledger['totals'][resource]['remaining_unreserved'] - value < ledger['closure_allowance'][resource] - 1e-12:
            raise RuntimeError('protected closure allowance')
    return amount


def queue_check(ledger):
    p = subprocess.run(['squeue', '-u', 'euhid', '-h', '-o', '%i|%T'],
                       capture_output=True, text=True, timeout=30, check=True)
    known = {j['job_id'] for j in ledger['jobs'] if j['status'] != 'accounted'}
    if any(line.split('|')[0] not in known for line in p.stdout.splitlines()):
        raise RuntimeError('untracked own-user scheduler work; reconcile before admission')
    return p.stdout


def submit(run, review_path):
    run = owned(Path(run))
    owned(ROOT / 'pilot_budget.json')
    owned(ROOT / 'pilot_budget.lock')
    m = json.loads(owned(run / 'manifest.json').read_text())
    portfolio = m['milestone'].startswith('portfolio_')
    if not portfolio and m['milestone'] != 'adaptive_head_v1' and m['milestone'] not in ('adaptive_round1_v1','adaptive_round2_v1','adaptive_round3_v1'):
        raise RuntimeError('outside bounded adaptive programme')
    review_path = owned(Path(review_path))
    # Exact package endorsement is a structured reviewer-authored sidecar.
    review = json.loads(review_path.read_text())
    if (not review_path.is_relative_to(ROOT / 'reviews') or review['verdict'] != 'ACCEPT'
            or review['manifest_sha256'] != sha(run / 'manifest.json')
            or review['run_directory'] != str(run)):
        raise RuntimeError('missing exact independent acceptance')
    for name, expected in m['sha256'].items():
        if sha(owned(run / name)) != expected:
            raise RuntimeError('changed package ' + name)
    for name in ('adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py','budget_scopes.py',
                 'scheduler_preflight.py','approved_routing.py'):
        if sha(owned(Path(__file__).resolve().parent / name)) != m['sha256'][name]:
            raise RuntimeError('executing coordinator differs from reviewed snapshot')
    for gate in m.get('gate_reports', []):
        p = owned(Path(gate['path']))
        if sha(p) != gate['sha256'] or json.loads(p.read_text())['status'] != 'passed':
            raise RuntimeError('prerequisite missing or changed')
    r = m['request']
    with (ROOT / 'pilot_budget.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        ledger = json.loads((ROOT / 'pilot_budget.json').read_text())
        prerequisites = []
        if portfolio:
            current = validate_portfolio(ledger, m['milestone'], m)
            programme = ledger['portfolio_programme']
            if sha(owned(Path(programme['authorization_path']))) != programme['authorization_sha256']:
                raise RuntimeError('changed portfolio authorization')
            prerequisites = current['result_acceptances']
        elif m['milestone'] != 'adaptive_head_v1':
            current = validate_round(ledger, m['milestone'], m)
            prerequisites = [ledger['adaptive_programme']['head_acceptance']]
            prerequisites += [r['result_acceptance'] for r in ledger['adaptive_programme']['rounds']
                              if r['number'] < current['number']]
        if prerequisites:
            for accepted in prerequisites:
                p = owned(Path(accepted['review_path']))
                if not p.is_relative_to(ROOT / 'reviews') or sha(p) != accepted['review_sha256']:
                    raise RuntimeError('changed independent result acceptance')
                evidence = json.loads(p.read_text())
                if evidence['verdict'] != 'ACCEPT' or evidence['reports'] != accepted['reports']:
                    raise RuntimeError('result acceptance binding mismatch')
                for ref in evidence['reports']:
                    q = owned(Path(ref['path']))
                    if sha(q) != ref['sha256'] or json.loads(q.read_text())['status'] != 'passed':
                        raise RuntimeError('accepted result changed or missing')
        amounts = admission(ledger, r, m['milestone'], run)
        queue_check(ledger)
        env = {k: v for k, v in os.environ.items() if not k.startswith('SBATCH_')}
        s = r['wall_seconds']
        def command(partition):
            cmd = ['sbatch', '--parsable', '--account=' + r['account'],
                   '--partition=' + partition, '--nodes=1', '--ntasks=1',
                   '--cpus-per-task=' + str(r['cpus']), '--mem=' + str(r['memory_gib']) + 'G',
                   f'--time={s//3600:02d}:{s%3600//60:02d}:00', '--no-requeue',
                   '--job-name=qiwm-adaptive', '--chdir=' + str(run),
                   '--output=' + str(run / 'slurm.out')]
            if r['gpus']:
                cmd.append('--gres=gpu:h100:1')
            return cmd + [str(run / 'job.sh')]
        cmd = choose_partition(run, {**r, 'runtime_rationale': m['runtime_rationale']},
                               [r['partition']], command, env)
        queue = queue_check(ledger)
        item = dict(run_directory=str(run), status='submission_uncertain', job_id=None,
                    submitted_utc=datetime.now(timezone.utc).isoformat(), request=r,
                    milestone=m['milestone'], pre_submit_own_queue=queue,
                    independent_review=str(review_path), independent_review_sha256=sha(review_path),
                    manifest_sha256=sha(run / 'manifest.json'),
                    task=m.get('task', m.get('stage')), round_number=m.get('round_number'),
                    reserved_cpu_core_hours=amounts['cpu_core_hours'],
                    reserved_gpu_hours=amounts['gpu_hours'])
        ledger['jobs'].append(item)
        save(ledger)
        # Timeout/exception leaves durable reservation. Never automatically retry.
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=45, env=env)
        with (run / 'submission.json').open('x') as f:
            json.dump(dict(command=cmd, returncode=p.returncode, stdout=p.stdout, stderr=p.stderr), f, indent=2)
        job_id = p.stdout.strip().split(';')[0]
        if p.returncode != 0 or not job_id.isdigit():
            raise RuntimeError('ambiguous submission; inspect scheduler and retain reservation')
        item.update(job_id=job_id, status='submitted')
        save(ledger)
        print(json.dumps(item))


if __name__ == '__main__':
    submit(*sys.argv[1:])
