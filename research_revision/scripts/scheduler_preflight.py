"""Eligibility and one test-only estimate per approved partition, no submission."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
from approved_routing import approved_routes, AUTHORIZATION


def estimate_start(output):
    match = re.search(r'to start at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', output)
    return datetime.fromisoformat(match.group(1)).replace(tzinfo=timezone.utc) if match else None


def choose_partition(run, request, candidates, command_for_partition, clean_env):
    """Candidates must come from explicit user approvals, never all visible queues.

    The exact same command is used for test and actual submission, except for
    --test-only. Failed checks or missing estimates never trigger submissions.
    No account/resource changes, priority flags or repeated estimate loop.
    """
    env = dict(clean_env, TZ='UTC', LC_ALL='C')
    routes = approved_routes(request['account'], request['partition'])
    if list(candidates) != [request['partition']]:
        raise ValueError('only approved base submission; backfill is automatic routing')
    association = subprocess.run(
        ['sacctmgr', '-nP', 'show', 'assoc', 'where', 'user=euhid',
         'account=' + request['account'], 'format=Cluster,Account,User,Partition,QOS'],
        capture_output=True, text=True, timeout=30, check=True, env=env)
    associations = [line.split('|') for line in association.stdout.splitlines()]
    associations = [row for row in associations if len(row) >= 5 and
                    row[0:3] == ['nibi', request['account'], 'euhid']]
    receipt = {'checked_utc': datetime.now(timezone.utc).isoformat(),
               'request': request, 'runtime_rationale': request.get('runtime_rationale'),
               'association_stdout': association.stdout, 'options': [],
               'estimates_are_uncertain': True,
               'approved_automatic_routes': list(routes),
               'routing_authorization': AUTHORIZATION,
               'policy': 'only explicitly approved account/partition pairs; fixed actual requirements'}
    valid = []
    for partition in candidates:
        option = {'partition': partition, 'eligible': False}
        receipt['options'].append(option)
        if not any(row[3] in ('', partition) for row in associations):
            option['reason'] = 'no applicable association'
            continue
        info = subprocess.run(['scontrol', 'show', 'partition', partition],
                              capture_output=True, text=True, timeout=30, env=env)
        option['partition_stdout'] = info.stdout
        if info.returncode != 0 or not re.search(r'\bState=UP\b', info.stdout):
            option['reason'] = 'partition query failed or not UP'
            continue
        # Slurm itself validates account/QoS, time, CPU, memory and GPU eligibility.
        command = command_for_partition(partition)
        estimate = subprocess.run([command[0], '--test-only', *command[1:]],
                                  capture_output=True, text=True, timeout=45, env=env)
        option.update(test_command=[command[0], '--test-only', *command[1:]],
                      test_returncode=estimate.returncode, stdout=estimate.stdout, stderr=estimate.stderr)
        start = estimate_start(estimate.stdout + '\n' + estimate.stderr)
        if estimate.returncode == 0:
            option['eligible'] = True
            option['estimated_start_utc'] = start.isoformat() if start else None
            if start:
                valid.append((start, partition, command))
        else:
            option['reason'] = 'test-only rejected actual requirements'
    if valid:
        start, partition, command = min(valid, key=lambda x: (x[0], x[1]))
        receipt.update(selected_partition=partition, selected_start_estimate_utc=start.isoformat(),
                       selection_reason='earliest returned estimate among approved eligible options',
                       final_command=command)
    else:
        receipt.update(selected_partition=None, selection_reason='no usable test-only estimate; no submission')
    root = Path('/home/euhid/qiwm_nibi/research_revision/runs')
    if Path(run).is_symlink() or not Path(run).resolve().is_relative_to(root) or Path(run).stat().st_uid != os.getuid():
        raise RuntimeError('invalid preflight receipt destination')
    with (Path(run) / 'scheduler_preflight.json').open('x') as f:
        json.dump(receipt, f, indent=2)
    if not valid:
        raise RuntimeError('no usable scheduler estimate; inspect preflight receipt, no job submitted')
    return command
