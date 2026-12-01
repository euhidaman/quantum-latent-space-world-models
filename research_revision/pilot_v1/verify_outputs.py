"""Bounded saved-tensor validation, no model inference/training/downloads."""
from pathlib import Path
import json,sys,os,hashlib,time
import torch
torch.set_num_threads(1)
R=Path('/home/euhid/qiwm_nibi/research_revision');S=Path('/scratch/euhid/qiwm_nibi')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb')as f:
        for b in iter(lambda:f.read(1024**2),b''):h.update(b)
    return h.hexdigest()
started=time.monotonic();run=Path(sys.argv[1]);assert run.resolve().is_relative_to(R/'runs') and not run.is_symlink()
m=json.loads((run/'manifest.json').read_text());out=Path(m['output']);assert out.resolve().is_relative_to(S) and not out.is_symlink()
r=json.loads((out/'report.json').read_text());assert r['status']=='passed'
assert len(r['arms'])==4 and {(a['arm'],a['seed'])for a in r['arms']}=={('psc',17),('tt',17),('psc',29),('tt',29)}
for name,h in m['sha256'].items():assert sha(run/name)==h
cache=Path(m['feature_cache']['path']);assert cache.resolve().is_relative_to(S) and cache.stat().st_uid==os.getuid()
assert sha(cache)==m['feature_cache']['sha256']==r['cache_sha256_before']==r['cache_sha256_after']
saved=torch.load(cache,map_location='cpu',weights_only=True);rows=saved['rows']
labels=torch.bucketize(torch.stack([x['target_states']for x in rows]).contiguous(),torch.tensor([16.,32.,48.]),right=True)
target=torch.stack([x['target_features']for x in rows]);host=torch.stack([x['host_predictions']for x in rows])
torch.testing.assert_close((host-target).square().mean((1,2,3)),torch.tensor(r['untouched_host_feature_mse']),atol=1e-6,rtol=1e-5)
checks=[]
for artifact in r['created_files']:
    path=Path(artifact['path']);assert path.resolve().is_relative_to(out) and not path.is_symlink() and path.stat().st_uid==os.getuid()
    assert sha(path)==artifact['sha256'] and path.stat().st_size==artifact['bytes']
    state=torch.load(path,map_location='cpu',weights_only=True);arm,seed=path.name.split('_')[:2]
    a=next(a for a in r['arms']if a['arm']==arm and a['seed']==int(seed))
    assert state['step']==200
    for v in state['model'].values():assert torch.isfinite(v).all()
    for phase,pkey,rkey in [('initial','initial_probabilities','initial_residuals'),('final','probabilities','residuals')]:
        p,res=state[pkey],state[rkey];assert p.shape==(48,3,4,4) and res.shape==(48,3,1,384)
        assert torch.isfinite(p).all() and torch.isfinite(res).all() and (p>=0).all()
        torch.testing.assert_close(p.sum((-1,-2)),torch.ones(48,3),atol=1e-5,rtol=0)
        prob=p.flatten(-2).gather(-1,(labels[...,0]*4+labels[...,1]).unsqueeze(-1)).squeeze(-1)
        nll=-prob.clamp_min(1e-8).log().mean(1)
        mse=(host+res-target).square().mean((1,2,3))
        torch.testing.assert_close(nll,torch.tensor(a[phase+'_metrics']['nll']),atol=1e-6,rtol=1e-5)
        torch.testing.assert_close(mse,torch.tensor(a[phase+'_metrics']['feature_mse']),atol=1e-6,rtol=1e-5)
        assert torch.equal((prob==0).sum(1),torch.tensor(a[phase+'_metrics']['raw_zero_count']))
    candidate=torch.tensor(a['candidate_terminal_probabilities']);assert candidate.shape==(4,4,4) and torch.isfinite(candidate).all()
    torch.testing.assert_close(candidate.sum((1,2)),torch.ones(4),atol=1e-5,rtol=0)
    assert a['repeat_and_prefix_passed'] and a['checkpoint_state_equal']
    checks.append({'arm':arm,'seed':int(seed),'saved_initial_final_nll_feature_mse_recomputed':True,'checkpoint_hash_verified':True})
assert len(checks)==4 and r['matched_initial_weights_and_batch_streams'] and r['host_inputs_unchanged']
result={'status':'passed','report_sha256':sha(out/'report.json'),'checks':checks,'seconds':time.monotonic()-started,
        'limits':'No model execution: filtering likelihood, repeated/prefix forward invariants and gradient diagnostics are hash-bound runtime assertions, not separately rerun here. Scalar recomputation tolerances atol1e-6/rtol1e-5 fixed before training.'}
with(run/'postrun_verification.json').open('x')as f:json.dump(result,f,indent=2)
print(json.dumps(result))
