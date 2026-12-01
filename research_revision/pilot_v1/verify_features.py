"""CPU saved-cache audit: no model forwards, images, fitting or downloads."""
from pathlib import Path
import ast, hashlib, io, json, os, sys, time, zipfile
import torch

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
SCRATCH = Path('/scratch/euhid/qiwm_nibi')


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024**2), b''):
            h.update(block)
    return h.hexdigest()


def main():
    started = time.monotonic()
    torch.set_num_threads(1)
    run = Path(sys.argv[1])
    assert not run.is_symlink() and run.resolve().is_relative_to(ROOT/'runs')
    assert run.stat().st_uid == os.getuid()
    manifest = json.loads((run/'manifest.json').read_text())
    for name, digest in manifest['sha256'].items():
        assert sha(run/name) == digest, name
    output = Path(manifest['output'])
    assert not output.is_symlink() and output.resolve().is_relative_to(SCRATCH)
    report = json.loads((output/'report.json').read_text())
    assert report['status'] == 'passed' and report['job_id'] == '24587768'
    data = json.loads((run/'data_manifest.json').read_text())
    cache = output/'features.pt'
    assert not cache.is_symlink() and cache.stat().st_size < 250*1024**2
    assert sha(cache) == report['created_files'][0]['sha256']
    saved = torch.load(cache, map_location='cpu', weights_only=True)
    assert saved['data_manifest_sha256'] == sha(run/'data_manifest.json') == report['data_manifest_sha256']
    assert report['weights_before'] == report['weights_after']
    assert len(report['image_member_sha256']) == 16
    # Extract literal official normalizers without importing/executing its package.
    stats_path = ROOT/'sources/jepa-wms-13cf1d9c7e476f53c17714d2e0f1dc239a883ce0/app/plan_common/datasets/__init__.py'
    stats = None
    for node in ast.parse(stats_path.read_text()).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'DATA_STATS' for t in node.targets):
            stats = ast.literal_eval(node.value)['wall']
    assert stats is not None
    normal = {k: torch.tensor(stats[k]) for k in ('action_mean','action_std','proprio_mean','proprio_std')}
    receipt = json.loads((ROOT/'runs/assets_20261019T100016Z_865c8837/D1.json').read_text())
    archive = Path(receipt['destination']).resolve(strict=True)
    assert archive.is_relative_to(SCRATCH)
    metadata = {}
    with zipfile.ZipFile(archive) as z:
        for key in ('states', 'actions'):
            member = 'wall_single/'+key+'.pth'
            assert z.getinfo(member).file_size < 32*1024**2
            b = z.read(member)
            assert hashlib.sha256(b).hexdigest() == data['member_sha256'][member]
            metadata[key] = torch.load(io.BytesIO(b), map_location='cpu', weights_only=True)
    states, actions = metadata['states'], metadata['actions']
    rows = saved['rows']
    expected = [(entry['episode'], start) for entry in data['episodes'] for start in data['window_starts']]
    assert [(x['episode'],x['start']) for x in rows] == expected and len(rows) == 48
    shapes = {'initial_features':(256,384),'initial_proprio':(2,), 'actions':(3,10),
              'target_states':(3,2),'target_features':(3,256,384),'host_predictions':(3,256,384)}
    for row in rows:
        i,t = row['episode'],row['start']
        assert row['split'] == ('train' if i in data['train'] else 'validation')
        for key, shape in shapes.items():
            assert tuple(row[key].shape) == shape and torch.isfinite(row[key]).all()
        assert torch.equal(row['target_states'], states[i,torch.tensor([t+5,t+10,t+15])])
        assert torch.equal(row['initial_proprio'], (states[i,t]-normal['proprio_mean'])/normal['proprio_std'])
        assert torch.equal(row['actions'], ((actions[i,t:t+15]-normal['action_mean'])/normal['action_std']).reshape(3,10))
    # Shared boundary frame is independently cached identically in adjacent windows.
    for idx in range(0,48,3):
        for left,right in ((rows[idx],rows[idx+1]),(rows[idx+1],rows[idx+2])):
            assert torch.equal(left['target_features'][-1],right['initial_features'])
    candidate = saved['candidate']
    selected = next(x for x in rows if x['episode']==data['validation'][0] and x['start']==0)
    assert candidate['episode']==selected['episode'] and candidate['start']==0
    assert candidate['names']==['recorded','zero','negative','time_reversed']
    raw = actions[selected['episode'],:15]
    variants = torch.stack((raw,torch.zeros_like(raw),-raw,raw.flip(0)))
    assert torch.equal(candidate['actions'],((variants-normal['action_mean'])/normal['action_std']).reshape(4,3,10))
    for key, target in [('initial_features','initial_features'),('initial_proprio','initial_proprio')]:
        assert torch.equal(candidate[key],selected[target])
    assert torch.equal(candidate['goal_features'],selected['target_features'][-1])
    assert torch.equal(candidate['goal_state'],selected['target_states'][-1])
    assert candidate['host_predictions'].shape==(4,3,256,384) and torch.isfinite(candidate['host_predictions']).all()
    torch.testing.assert_close(candidate['host_predictions'][0],selected['host_predictions'],atol=5e-4,rtol=5e-4)
    distances = report['cross_split_distances']
    assert {(d['train'],d['validation']) for d in distances} == {(i,j) for i in data['train'] for j in data['validation']}
    assert len(distances)==48 and not any(d['state_rms']<1 and d['action_rms']<.1 for d in distances)
    result = {'status':'passed','job_id':'24587768','rows':48,'training_rows':36,'validation_rows':12,
              'cache_sha256':sha(cache),'report_sha256':sha(output/'report.json'),
              'normalizer_source_sha256':sha(stats_path),'verifier_sha256':sha(Path(__file__)),
              'checks':'Exact saved state/action/proprio alignment, split/window IDs, shared frame identity, finite shapes, candidate normalization and recorded-candidate match; immutable snapshot/cache hashes.',
              'runtime_assertions_only':'Host freezing/loading, encoder/image preprocessing and no future target inputs into rollout rely on inspected immutable runtime/source and baseline checks; no host forward repeated here.',
              'elapsed_seconds':time.monotonic()-started}
    with (run/'feature_verification.json').open('x') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result))


if __name__=='__main__':
    main()
