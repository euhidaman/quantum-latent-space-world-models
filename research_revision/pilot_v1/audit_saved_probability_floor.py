"""Descriptive audit after the fixed run; never changes ranking or acceptance."""
from pathlib import Path
import hashlib, json, sys, time
import torch

torch.set_num_threads(1)
started = time.monotonic()
run = Path(sys.argv[1])
assert run.resolve().is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
report = json.loads((run/'artifacts/report.json').read_text())
manifest = json.loads((run/'manifest.json').read_text())
cache = Path(manifest['feature_cache']['path'])
assert cache.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi'))
saved = torch.load(cache, map_location='cpu', weights_only=True)
labels = torch.bucketize(torch.stack([r['target_states'] for r in saved['rows']]).contiguous(), torch.tensor([16.,32.,48.]), right=True)
index = (labels[...,0]*4+labels[...,1]).unsqueeze(-1)
records = []
for artifact in report['created_files']:
    path = run/'artifacts'/Path(artifact['path']).name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == artifact['sha256']
    checkpoint = torch.load(path, map_location='cpu', weights_only=True)
    for phase,key in [('initial','initial_probabilities'),('final','probabilities')]:
        probabilities = checkpoint[key].flatten(-2).gather(-1,index).squeeze(-1)
        records.append({'checkpoint':path.name,'phase':phase,'observed_outcomes':probabilities.numel(),
                        'at_or_below_1e_minus_8':int((probabilities<=1e-8).sum()),
                        'minimum_observed_probability':float(probabilities.min()),
                        'maximum_observed_probability':float(probabilities.max())})
result = {'kind':'descriptive floor activation audit, added after fixed run; not an acceptance gate or new ranking',
          'report_sha256':hashlib.sha256((run/'artifacts/report.json').read_bytes()).hexdigest(),
          'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'records':records,'seconds':time.monotonic()-started,
          'limits':'Only saved initial/final observed-label probabilities, not every optimization step or hypothetical outcome; no population calibration conclusion.'}
with (run/'descriptive_floor_audit.json').open('x') as f:
    json.dump(result,f,indent=2)
print(json.dumps(result))
