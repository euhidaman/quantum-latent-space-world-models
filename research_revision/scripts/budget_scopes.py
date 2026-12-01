"""Fail-closed allocation accounting for global and nested milestone ceilings."""
import math

RESOURCES = ('cpu_core_hours', 'gpu_hours')


def number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError('invalid or missing allocation usage')
    return value


def totals(jobs, ceilings):
    result = {}
    for resource in RESOURCES:
        spent = reserved = 0
        for job in jobs:
            if job['status'] == 'accounted': spent += number(job['actual_' + resource])
            else: reserved += number(job['reserved_' + resource])
        result[resource] = dict(spent=spent, reserved=reserved,
                                remaining_unreserved=number(ceilings[resource])-spent-reserved)
    return result


def refresh_totals(ledger):
    milestones = ledger.get('milestones', {})
    for job in ledger['jobs']:
        if job.get('milestone') is not None and job['milestone'] not in milestones:
            raise ValueError('unknown job milestone')
    ledger['totals'] = totals(ledger['jobs'], ledger['ceilings'])
    for name, scope in milestones.items():
        excluded = scope['existing_job_ids_excluded']
        # Every subsequent job must be explicitly attributed; absence is not zero.
        for job in ledger['jobs']:
            if job['job_id'] not in excluded and not job.get('milestone'):
                raise ValueError('post-authorization job missing milestone tag')
            if job['job_id'] in excluded and job.get('milestone') == name:
                raise ValueError('historical job incorrectly tagged')
        scope['totals'] = totals([j for j in ledger['jobs'] if j.get('milestone') == name], scope['ceilings'])
    return ledger


def check_reservation(ledger, request, milestone):
    refresh_totals(ledger)
    if milestone not in ledger.get('milestones', {}): raise ValueError('unknown milestone')
    for scope in (ledger, ledger['milestones'][milestone]):
        for resource in RESOURCES:
            amount = number(request[resource])
            if amount > scope['totals'][resource]['remaining_unreserved'] + 1e-12:
                raise ValueError('insufficient global or milestone ' + resource)
