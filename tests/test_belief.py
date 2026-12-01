"""Independent analytic/dense oracles for research_revision M2--M4.

All fixtures are tiny CPU correctness checks, not world-model experiments.
"""
from itertools import product
import math

import pytest
import torch

from qiwm_nibi.belief import LPSBelief, kraus_from_generator

DTYPE = torch.complex128


def random_belief(seed=9):
    generator = torch.Generator().manual_seed(seed)
    return LPSBelief(tuple(torch.randn(shape, dtype=DTYPE, generator=generator)
                           for shape in ((1, 2, 2, 2), (2, 2, 2, 2), (2, 2, 2, 1))))


def qubit(vector):
    return LPSBelief((torch.tensor(vector, dtype=DTYPE).reshape(1, 2, 1, 1),))


def test_chain_queries_match_explicit_index_enumeration():
    belief = random_belief()
    amplitudes = torch.zeros((8, 8), dtype=DTYPE)
    # Fully separate loops, not a second transfer contraction implementation.
    for row, z in enumerate(product(range(2), repeat=3)):
        for col, k in enumerate(product(range(2), repeat=3)):
            for a, b in product(range(2), repeat=2):
                amplitudes[row, col] += (belief.sites[0][0, z[0], k[0], a]
                                         * belief.sites[1][a, z[1], k[1], b]
                                         * belief.sites[2][b, z[2], k[2], 0])
    rho = amplitudes @ amplitudes.mH / amplitudes.abs().square().sum()
    torch.testing.assert_close(belief.dense_reference(), rho)
    p = torch.stack([belief.probability(z) for z in product(range(2), repeat=3)])
    torch.testing.assert_close(p, rho.diag().real)
    for site in range(3):
        summed = rho.diag().real.reshape(2, 2, 2).sum(tuple(i for i in range(3) if i != site))
        torch.testing.assert_close(belief.marginal(site), summed)


def test_local_amplitude_damping_matches_full_dense_channel():
    belief = random_belief()
    gamma = 0.3
    kraus = torch.tensor([[[1, 0], [0, (1-gamma)**0.5]],
                           [[0, gamma**0.5], [0, 0]]], dtype=DTYPE)
    identity = torch.eye(2, dtype=DTYPE)
    global_k = [torch.kron(torch.kron(identity, k.contiguous()), identity) for k in kraus]
    rho = belief.dense_reference()
    expected = sum(k @ rho @ k.mH for k in global_k)
    updated = belief.predict_local(1, kraus)
    torch.testing.assert_close(updated.dense_reference(), expected)
    torch.testing.assert_close(updated.log_normalizer(), belief.log_normalizer())


def test_observation_instrument_equals_bayes_and_outcomes_sum_to_one():
    belief = random_belief()
    table = torch.tensor([[0.8, 0.2], [0.2, 0.8]], dtype=torch.float64)
    rho = belief.dense_reference()
    total = torch.zeros((), dtype=torch.float64)
    for outcomes in product(range(2), repeat=3):
        updated, evidence_p = belief.condition((table, table, table), outcomes)
        likelihood = torch.tensor([prod_likelihood(table, outcomes, z)
                                   for z in product(range(2), repeat=3)], dtype=torch.float64)
        operator = likelihood.sqrt().diag().to(DTYPE)
        unnormalized = operator @ rho @ operator.mH
        expected_p = unnormalized.trace().real
        torch.testing.assert_close(evidence_p, expected_p)
        torch.testing.assert_close(updated.dense_reference(), unnormalized / expected_p)
        total = total + evidence_p
    torch.testing.assert_close(total, torch.ones_like(total))


def prod_likelihood(table, outcomes, z):
    value = 1.0
    for observation, mode in zip(outcomes, z):
        value *= table[observation, mode].item()
    return value


def test_phase_is_observable_only_after_basis_mixing():
    plus = qubit([2**-0.5, 2**-0.5])
    dephasing = torch.tensor([[[1, 0], [0, 0]], [[0, 0], [0, 1]]], dtype=DTYPE)
    mixed = plus.predict_local(0, dephasing)
    torch.testing.assert_close(plus.marginal(0), mixed.marginal(0))
    hadamard = torch.tensor([[1, 1], [1, -1]], dtype=DTYPE) / 2**0.5
    assert plus.predict_local(0, hadamard[None]).probability((0,)).item() == pytest.approx(1)
    assert mixed.predict_local(0, hadamard[None]).probability((0,)).item() == pytest.approx(0.5)


def test_action_conditioned_generator_and_gradient():
    action = torch.tensor(0.27, dtype=torch.float64, requires_grad=True)
    base = torch.tensor([[0, -0.5], [0.5, 0]], dtype=DTYPE)
    def prediction(a):
        return qubit([1, 0]).predict_local(0, kraus_from_generator(a * base, 2)).probability((1,))
    p = prediction(action)
    torch.testing.assert_close(p, action.sin().square())
    actual = torch.autograd.grad(p, action)[0]
    expected = (prediction(action.detach() + 1e-6) - prediction(action.detach() - 1e-6)) / 2e-6
    torch.testing.assert_close(actual, expected, atol=1e-8, rtol=1e-6)
    assert prediction(action).item() != pytest.approx(prediction(torch.tensor(0.0)).item())


def test_dilated_generator_gives_complete_kraus_set():
    generator = torch.Generator().manual_seed(31)
    raw = torch.randn((4, 4), dtype=DTYPE, generator=generator)
    kraus = kraus_from_generator(raw, 2)
    torch.testing.assert_close(sum(k.mH @ k for k in kraus), torch.eye(2, dtype=DTYPE))
    updated = qubit([1, 0]).predict_local(0, kraus)
    assert torch.linalg.eigvalsh(updated.dense_reference()).min() >= -1e-12
    assert updated.marginal(0).sum().item() == pytest.approx(1)


def test_purification_gauge_and_site_rescaling_invariance():
    belief = random_belief()
    rotation = torch.tensor([[1, 1j], [1j, 1]], dtype=DTYPE) / 2**0.5
    gauged = tuple(torch.einsum('azkc,kl->azlc', b, rotation) for b in belief.sites)
    changed = LPSBelief((gauged[0] * 7j, gauged[1] / 3, gauged[2]))
    torch.testing.assert_close(changed.dense_reference(), belief.dense_reference())
    torch.testing.assert_close(changed.marginal(2), belief.marginal(2))


def test_chain_gradient_matches_dense_reference():
    sites = tuple(b.clone().requires_grad_() for b in random_belief().sites)
    belief = LPSBelief(sites)
    score = -belief.probability((0, 1, 0)).log()
    ref_score = -belief.dense_reference()[2, 2].real.log()
    gradients = torch.autograd.grad(score, sites)
    expected = torch.autograd.grad(ref_score, sites)
    for actual, reference in zip(gradients, expected):
        torch.testing.assert_close(actual, reference, atol=1e-10, rtol=1e-9)


def test_no_silent_repairs_for_invalid_inputs_or_growth():
    with pytest.raises(ValueError, match='normalization'):
        qubit([0, 0]).log_normalizer()
    with pytest.raises(ValueError, match='trace preserving'):
        qubit([1, 0]).predict_local(0, (2 * torch.eye(2, dtype=DTYPE))[None])
    with pytest.raises(ValueError, match='sum to one'):
        qubit([1, 0]).condition((torch.ones(2, 2, dtype=torch.float64),), (0,))
    with pytest.raises(ValueError, match='zero-probability'):
        qubit([1, 0]).condition((torch.eye(2, dtype=torch.float64),), (1,))
    assert qubit([1, 0]).probability((1,)).item() == 0
    dephasing = torch.tensor([[[1, 0], [0, 0]], [[0, 0], [0, 1]]], dtype=DTYPE)
    with pytest.raises(ValueError, match='growth'):
        qubit([1, 0]).predict_local(0, dephasing, max_purification=1)
    with pytest.raises(ValueError, match='tiny-state limit'):
        LPSBelief(tuple(torch.ones(1, 2, 1, 1, dtype=DTYPE) for _ in range(16))).dense_reference()


def test_long_product_chain_log_likelihood_stays_finite_without_dense_expansion():
    site = torch.tensor([0.1, 0.99**0.5], dtype=DTYPE).reshape(1, 2, 1, 1)
    belief = LPSBelief(tuple(site for _ in range(256)))
    logp = belief.log_probability((0,) * 256)
    assert logp.item() == pytest.approx(256 * math.log(0.01), abs=1e-9)
    assert torch.isfinite(logp)
    # Probability underflows in float64, while training can retain the log score.
    assert logp.exp().item() == 0
    with pytest.raises(ValueError, match='tiny-state limit'):
        belief.dense_reference()
