"""Small CPU algebra oracles, not an empirical comparison of learned models."""
from itertools import product
import math

import pytest
import torch

from qiwm_nibi.belief import LPSBelief
from qiwm_nibi.classical_belief import TTBelief

DTYPE = torch.float64


def fixture(seed=19):
    rng = torch.Generator().manual_seed(seed)
    return TTBelief(tuple(torch.rand(shape, generator=rng, dtype=DTYPE)
                          for shape in ((1, 2, 2), (2, 3, 2), (2, 2, 1))))


def test_explicit_enumeration_joint_marginals_and_rescaling():
    belief = fixture()
    joint = torch.zeros(2, 3, 2, dtype=DTYPE)
    for x, y, z in product(range(2), range(3), range(2)):
        for a, b in product(range(2), repeat=2):
            joint[x, y, z] += belief.sites[0][0, x, a] * belief.sites[1][a, y, b] * belief.sites[2][b, z, 0]
    joint /= joint.sum()
    torch.testing.assert_close(belief.dense_reference(), joint)
    for modes in product(range(2), range(3), range(2)):
        torch.testing.assert_close(belief.probability(modes), joint[modes])
    for i in range(3):
        torch.testing.assert_close(belief.marginal(i), joint.sum(tuple(j for j in range(3) if j != i)))
    scaled = TTBelief((belief.sites[0] * 7, belief.sites[1] / 3, belief.sites[2]))
    torch.testing.assert_close(scaled.dense_reference(), joint)


def test_multistep_transition_and_bayes_match_dense():
    belief = fixture()
    joint = belief.dense_reference()
    transition = torch.tensor([[0.9, 0.3], [0.1, 0.7]], dtype=DTYPE)
    likelihoods = tuple(torch.stack((torch.linspace(.2, .7, d, dtype=DTYPE),
                                    1 - torch.linspace(.2, .7, d, dtype=DTYPE)))
                        for d in belief.dimensions)
    for outcomes in ((0, 1, 0), (1, 0, 1), (0, 0, 1)):
        belief = belief.predict_local(0, transition)
        joint = (transition @ joint.reshape(2, -1)).reshape(2, 3, 2)
        total = sum(belief.condition(likelihoods, obs)[1] for obs in product(range(2), repeat=3))
        torch.testing.assert_close(total, total.new_ones(()))
        weights = (likelihoods[0][outcomes[0]][:, None, None]
                   * likelihoods[1][outcomes[1]][None, :, None]
                   * likelihoods[2][outcomes[2]][None, None, :])
        evidence = (joint * weights).sum()
        joint = joint * weights / evidence
        belief, actual_evidence = belief.condition(likelihoods, outcomes)
        torch.testing.assert_close(actual_evidence, evidence)
        torch.testing.assert_close(belief.dense_reference(), joint)


def test_classical_cptp_channel_matches_tt_on_correlated_belief():
    joint = torch.tensor([[.4, .1], [.2, .3]], dtype=DTYPE)
    tt = TTBelief((torch.eye(2, dtype=DTYPE)[None], joint[:, :, None]))
    # Pure state with this joint diagonal; classical Kraus operators remove local coherence.
    lps = LPSBelief((torch.eye(2, dtype=DTYPE).reshape(1, 2, 1, 2),
                     joint.sqrt().reshape(2, 2, 1, 1)))
    transition = torch.tensor([[.8, .3], [.2, .7]], dtype=DTYPE)
    kraus = torch.zeros(4, 2, 2, dtype=DTYPE)
    for y, x in product(range(2), repeat=2):
        kraus[2*y+x, y, x] = transition[y, x].sqrt()
    table = torch.tensor([[.7, .1], [.3, .9]], dtype=DTYPE)
    for site in (0, 1):
        tt = tt.predict_local(site, transition)
        lps = lps.predict_local(site, kraus)
        tt, qt = tt.condition((table, table), (1, 0))
        lps, qp = lps.condition((table, table), (1, 0))
        torch.testing.assert_close(qt, qp)
        torch.testing.assert_close(tt.dense_reference().flatten(), lps.dense_reference().diagonal())


def test_transition_gradient_matches_central_difference():
    raw = torch.tensor([[.3, -.2], [-.4, .7]], dtype=DTYPE, requires_grad=True)
    def score(value):
        return -fixture().predict_local(0, value.softmax(0)).log_probability((1, 2, 0))
    gradient = torch.autograd.grad(score(raw), raw)[0]
    for i, j in product(range(2), repeat=2):
        delta = torch.zeros_like(raw)
        delta[i, j] = 1e-6
        expected = (score(raw.detach() + delta) - score(raw.detach() - delta)) / 2e-6
        torch.testing.assert_close(gradient[i, j], expected, atol=1e-8, rtol=1e-6)


def test_core_gradients_match_dense_oracle():
    sites = tuple(s.clone().requires_grad_() for s in fixture().sites)
    belief = TTBelief(sites)
    actual = torch.autograd.grad(-belief.log_probability((0, 2, 1)), sites)
    expected = torch.autograd.grad(-belief.dense_reference()[0, 2, 1].log(), sites)
    for a, b in zip(actual, expected):
        torch.testing.assert_close(a, b)


def test_long_chain_and_zero_probability():
    belief = TTBelief((torch.tensor([.01, .99], dtype=DTYPE).reshape(1, 2, 1),) * 256)
    assert belief.log_probability((0,) * 256).item() == pytest.approx(256 * math.log(.01), abs=1e-9)
    with pytest.raises(ValueError, match='tiny-state'):
        belief.dense_reference()
    point = TTBelief((torch.tensor([1., 0.], dtype=DTYPE).reshape(1, 2, 1),))
    assert point.probability((1,)).item() == 0
    with pytest.raises(ValueError, match='zero-probability'):
        point.condition((torch.eye(2, dtype=DTYPE),), (1,))


def test_invalid_states_transitions_and_evidence_fail_closed():
    with pytest.raises(ValueError, match='nonnegative'):
        TTBelief((-torch.ones(1, 2, 1, dtype=DTYPE),))
    with pytest.raises(ValueError, match='normalization'):
        TTBelief((torch.zeros(1, 2, 1, dtype=DTYPE),)).log_normalizer()
    with pytest.raises(ValueError, match='sum to one'):
        fixture().predict_local(0, torch.ones(2, 2, dtype=DTYPE))
    with pytest.raises(ValueError, match='sum to one'):
        fixture().condition(tuple(torch.ones(2, d, dtype=DTYPE) for d in (2, 3, 2)), (0, 0, 0))
    with pytest.raises(ValueError, match='mode outside'):
        fixture().probability((0, 3, 0))
