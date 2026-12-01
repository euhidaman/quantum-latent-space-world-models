"""Pure bounded programme checks, to be reviewed before enabling round jobs."""
def validate_round(ledger, milestone, manifest=None):
    programme = ledger['adaptive_programme']
    assert programme['maximum_rounds'] == 3
    rounds = programme['rounds']
    assert len(rounds) <= 3
    assert [r['number'] for r in rounds] == list(range(1, len(rounds) + 1))
    assert len({r['milestone'] for r in rounds}) == len(rounds)
    assert programme['head_status'] == 'audited_accepted'
    assert programme['head_acceptance']['verdict'] == 'ACCEPT'
    assert programme['head_acceptance']['review_path'] and programme['head_acceptance']['review_sha256']
    assert programme['head_acceptance']['reports']
    matches = [r for r in rounds if r['milestone'] == milestone]
    assert len(matches) == 1
    current = matches[0]
    assert current['state'] == 'frozen'
    assert all(r['state'] == 'audited_accepted' for r in rounds if r['number'] < current['number'])
    assert all(r['result_acceptance']['verdict'] == 'ACCEPT' and r['result_acceptance']['review_sha256']
               for r in rounds if r['number'] < current['number'])
    assert all(r['number'] <= current['number'] for r in rounds)
    assert current['hypothesis'] and current['protocol_sha256'] and current['prerequisite_reports']
    tasks = current['permitted_tasks']
    assert tasks and len(tasks) == len(set(tasks)) and all(isinstance(t, str) and t for t in tasks)
    assert current['milestone'] == f"adaptive_round{current['number']}_v1"
    if manifest is not None:
        assert manifest['round_number'] == current['number']
        assert manifest['protocol_sha256'] == current['protocol_sha256']
        refs = {(r['path'], r['sha256']) for r in manifest['gate_reports']}
        assert all((r['path'], r['sha256']) in refs for r in current['prerequisite_reports'])
        assert manifest['task'] in tasks
        previous = [j for j in ledger['jobs'] if j.get('milestone') == milestone]
        assert not any(j.get('task') == manifest['task'] for j in previous)
    return current
