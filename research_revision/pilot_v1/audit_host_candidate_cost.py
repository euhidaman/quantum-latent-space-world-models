"""Post-run descriptive host-only costs; no inference or experimental rerun."""
from pathlib import Path
import hashlib,json,sys
import torch
torch.set_num_threads(1)
run=Path(sys.argv[1])
assert run.resolve().is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
m=json.loads((run/'manifest.json').read_text());cache=Path(m['feature_cache']['path'])
assert cache.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi'))
assert hashlib.sha256(cache.read_bytes()).hexdigest()==m['feature_cache']['sha256']
c=torch.load(cache,map_location='cpu',weights_only=True)['candidate']
cost=(c['host_predictions'][:,-1]-c['goal_features']).square().mean((1,2))
r=json.loads((run/'artifacts/report.json').read_text())
result={'kind':'post-run descriptive host-only candidate audit; not a new endpoint or success criterion',
        'cache_sha256':m['feature_cache']['sha256'],
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'names':c['names'],'host_only_terminal_feature_mse':cost.tolist(),
        'host_only_rank':cost.argsort().tolist(),
        'auxiliary_ranks':[{'arm':a['arm'],'seed':a['seed'],'rank':a['candidate_rank']}for a in r['arms']],
        'limits':'One fixed goal and four candidates; ranking agreement does not attribute the mechanism or establish closed-loop utility.'}
with (run/'descriptive_host_candidate_audit.json').open('x')as f:json.dump(result,f,indent=2)
print(json.dumps(result))
