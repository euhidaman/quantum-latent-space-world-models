"""Prospective experiment DAG; historical adaptive rounds remain immutable."""
def validate_portfolio(ledger, milestone, manifest=None):
    p = ledger['portfolio_programme']
    if p['state'] != 'active' or not p['authorization_path'] or not p['authorization_sha256']:
        raise RuntimeError('inactive portfolio authorization')
    experiments = p['experiments']
    ids = [e['milestone'] for e in experiments]
    if len(ids) != len(set(ids)) or milestone not in ids:
        raise RuntimeError('unknown/duplicate portfolio experiment')
    e = experiments[ids.index(milestone)]
    if (not milestone.startswith('portfolio_') or e['state'] != 'frozen'
            or not e['hypothesis'] or not e['protocol_sha256']
            or not e['permitted_tasks'] or len(set(e['permitted_tasks'])) != len(e['permitted_tasks'])):
        raise RuntimeError('unfrozen portfolio experiment')
    if manifest is not None:
        if (manifest['protocol_sha256'] != e['protocol_sha256']
                or manifest['sha256']['PROTOCOL.md'] != e['protocol_sha256']
                or manifest['authorization_sha256'] != p['authorization_sha256']
                or manifest['task'] not in e['permitted_tasks']):
            raise RuntimeError('portfolio package binding mismatch')
        if any(j.get('milestone') == milestone and j.get('task') == manifest['task']
               for j in ledger['jobs']):
            raise RuntimeError('duplicate task including failures/uncertain submissions')
        refs = {(g['path'], g['sha256']) for g in manifest['gate_reports']}
        if not all((g['path'], g['sha256']) in refs for g in e['prerequisite_reports']):
            raise RuntimeError('missing prerequisite report')
    return e
