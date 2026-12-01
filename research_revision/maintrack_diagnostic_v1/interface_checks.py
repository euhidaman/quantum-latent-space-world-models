"""Allocated CPU correctness. Exact realification is separate from the SO(32) control."""
import json, os, sys, time
from pathlib import Path
import torch
from models import PatchGRU
from latent_core import LatentCore, sanitize


def checks():
    torch.set_num_threads(1)
    torch.manual_seed(17)
    base = LatentCore('purified').double()
    coeff = (torch.randn(2, 256, dtype=torch.float64)*.03).requires_grad_()
    raw = torch.randn(2, 32, 4, dtype=torch.float64, requires_grad=True)
    g = torch.complex(torch.einsum('bk,kij->bij', coeff, base.basis_real),
                      torch.einsum('bk,kij->bij', coeff, base.basis_imag))
    u = torch.matrix_exp(g)
    a = torch.complex(raw[:, :16], raw[:, 16:])
    complex_result = u @ a
    real_g = torch.cat((torch.cat((g.real, -g.imag), -1),
                        torch.cat((g.imag, g.real), -1)), -2)
    real_result = torch.matrix_exp(real_g) @ raw
    expected = torch.cat((complex_result.real, complex_result.imag), -2)
    torch.testing.assert_close(real_result, expected, atol=1e-10, rtol=1e-10)
    pc = complex_result.abs().square().sum(-1)
    pr = (real_result[:, :16].square()+real_result[:, 16:].square()).sum(-1)
    weight = torch.linspace(.1, 1, 16, dtype=torch.float64)
    gc = torch.autograd.grad((pc*weight).sum(), (raw, coeff), retain_graph=True)
    gr = torch.autograd.grad((pr*weight).sum(), (raw, coeff))
    for x, y in zip(gc, gr):
        torch.testing.assert_close(x, y, atol=1e-9, rtol=1e-9)
    inputs = dict(initial_features=torch.randn(2, 256, 384),
                  initial_proprio=torch.randn(2, 2), actions=torch.randn(2, 3, 10))
    initial_states = []
    for arm in ('absolute', 'residual', 'residual_blind'):
        torch.manual_seed(17)
        m = PatchGRU(arm)
        initial_states.append({k:v.clone() for k,v in m.state_dict().items()})
        initial = m.rollout(**inputs)
        for k, source in (('features','initial_features'),('proprio','initial_proprio')):
            target = torch.zeros_like(initial[k]) if arm=='absolute' else inputs[source][:,None].expand_as(initial[k])
            assert torch.equal(initial[k], target)
        # Nonzero heads make causal and blind-interface checks nontrivial.
        with torch.no_grad():
            m.visual.weight.normal_(0,.03); m.proprio.weight.normal_(0,.03)
        original = m.rollout(**inputs)
        changed = {**inputs, 'actions':inputs['actions'].clone()}
        changed['actions'][:, -1] += 1
        altered = m.rollout(**changed)
        for k in original:
            assert torch.equal(original[k][:,:-1], altered[k][:,:-1])
            if arm=='residual_blind': assert torch.equal(original[k], altered[k])
            else: assert not torch.equal(original[k][:,-1], altered[k][:,-1])
        loss = sum(v.square().mean() for v in original.values())
        loss.backward()
        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in m.parameters())
    for state in initial_states[1:]:
        assert all(torch.equal(v, state[k]) for k,v in initial_states[0].items())
    # The original pooled bridge is invariant to patch permutation; finite precision tolerance.
    m = LatentCore('orthogonal')
    perm = torch.randperm(256)
    torch.testing.assert_close(m.initial_state(inputs['initial_features'],inputs['initial_proprio']),
                               m.initial_state(inputs['initial_features'][:,perm],inputs['initial_proprio']),
                               atol=1e-6,rtol=1e-6)
    rows=[{k:v[i] for k,v in inputs.items()} for i in range(2)]
    poisoned=[{**r,'target_features':float('nan'),'host_predictions':float('nan')} for r in rows]
    assert all(torch.equal(sanitize(rows)[k],sanitize(poisoned)[k]) for k in inputs)
    return {'realification_forward_max':float((real_result-expected).abs().max()),
            'realification_gradient_max':max(float((x-y).abs().max()) for x,y in zip(gc,gr)),
            'paired_initialization':True,'nonzero_head_causal_and_blind_checks':True,
            'original_pool_permutation_invariance':True,'target_poison_invariance':True}


if __name__=='__main__':
    assert os.environ.get('SLURM_JOB_ID')
    out=Path(sys.argv[1]); assert out.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi'))
    start=time.monotonic(); report={'status':'started','job_id':os.environ['SLURM_JOB_ID']}
    try: report.update(checks(),status='passed')
    except Exception as e: report.update(status='failed',error=repr(e)); raise
    finally:
        report['seconds']=time.monotonic()-start
        with (out/'report.json').open('x') as f:json.dump(report,f,indent=2)
        print(json.dumps(report),flush=True)
