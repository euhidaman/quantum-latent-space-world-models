"""Exact adjacent dynamics and explicit truncation on tiny CPU oracles."""
import pytest
import torch

from qiwm_nibi.belief import LPSBelief
from qiwm_nibi.classical_belief import TTBelief


@pytest.mark.parametrize('index', [0, 1])
def test_adjacent_unitary_matches_global_density(index):
    rng = torch.Generator().manual_seed(61)
    belief = LPSBelief(tuple(torch.randn(shape, generator=rng, dtype=torch.complex128)
                            for shape in ((1, 2, 2, 2), (2, 2, 2, 2), (2, 2, 2, 1))))
    raw = torch.randn(4, 4, generator=rng, dtype=torch.complex128)
    unitary = torch.matrix_exp(raw - raw.mH)
    identity = torch.eye(2, dtype=torch.complex128)
    global_u = torch.kron(unitary.contiguous(), identity) if index == 0 else torch.kron(identity, unitary.contiguous())
    expected = global_u @ belief.dense_reference() @ global_u.mH
    updated, report = belief.predict_adjacent(index, unitary, max_bond=8)
    torch.testing.assert_close(updated.dense_reference(), expected)
    torch.testing.assert_close(updated.log_normalizer(), belief.log_normalizer())
    assert report['discarded_local_frobenius_fraction'] == 0
    assert report['event_error_bound'] is None


def test_known_schmidt_truncation_and_actual_event_error():
    dtype = torch.float64
    belief = LPSBelief((torch.eye(2, dtype=dtype).reshape(1, 2, 1, 2),
                       torch.tensor([.8, .2], dtype=dtype).sqrt().diag().reshape(2, 2, 1, 1)))
    updated, report = belief.predict_adjacent(0, torch.eye(4, dtype=dtype),
                                              max_bond=1, allow_truncation=True)
    assert report['discarded_local_frobenius_fraction'] == pytest.approx(.2)
    actual_event_error = abs(updated.probability((0, 0)) - belief.probability((0, 0)))
    assert actual_event_error.item() == pytest.approx(.2)
    assert updated.dense_reference().trace().item() == pytest.approx(1)
    assert torch.linalg.eigvalsh(updated.dense_reference()).min().item() >= -1e-12
    assert report['log_normalizer_after'] == pytest.approx(torch.tensor(.8).log().item(), abs=1e-7)


def test_permutation_gate_creates_matching_joint_correlations():
    dtype = torch.float64
    unitary = torch.tensor([[1, 0, 0, 0], [0, 1, 0, 0],
                            [0, 0, 0, 1], [0, 0, 1, 0]], dtype=dtype)
    lps = LPSBelief((torch.tensor([2**-.5, 2**-.5], dtype=dtype).reshape(1, 2, 1, 1),
                     torch.tensor([1., 0.], dtype=dtype).reshape(1, 2, 1, 1)))
    tt = TTBelief((torch.tensor([.5, .5], dtype=dtype).reshape(1, 2, 1),
                   torch.tensor([1., 0.], dtype=dtype).reshape(1, 2, 1)))
    lps, _ = lps.predict_adjacent(0, unitary, max_bond=2)
    tt = tt.predict_adjacent(0, unitary, max_bond=2)
    expected = torch.tensor([[.5, 0], [0, .5]], dtype=dtype)
    torch.testing.assert_close(tt.dense_reference(), expected)
    torch.testing.assert_close(lps.dense_reference().diagonal().reshape(2, 2), expected)
    # Same diagonal does not imply identical density matrices or phase behavior.
    assert lps.dense_reference()[0, 3].item() == pytest.approx(.5)


@pytest.mark.parametrize('index', [0, 1])
def test_classical_adjacent_stochastic_map_matches_global_joint(index):
    rng = torch.Generator().manual_seed(63)
    dtype = torch.float64
    belief = TTBelief(tuple(torch.rand(shape, generator=rng, dtype=dtype)
                           for shape in ((1, 2, 3), (3, 2, 2), (2, 2, 1))))
    transition = torch.rand(4, 4, generator=rng, dtype=dtype).softmax(0)
    identity = torch.eye(2, dtype=dtype)
    global_t = torch.kron(transition.contiguous(), identity) if index == 0 else torch.kron(identity, transition.contiguous())
    expected = global_t @ belief.dense_reference().flatten()
    updated = belief.predict_adjacent(index, transition, max_bond=6)
    torch.testing.assert_close(updated.dense_reference().flatten(), expected)
    torch.testing.assert_close(updated.log_normalizer(), belief.log_normalizer())
    assert all((s >= 0).all() for s in updated.sites)


def test_exact_svd_update_gradient_matches_dense_channel():
    rng = torch.Generator().manual_seed(71)
    dtype = torch.float64
    belief = LPSBelief(tuple(torch.randn(shape, generator=rng, dtype=dtype)
                            for shape in ((1, 2, 2, 2), (2, 2, 2, 1))))
    raw = torch.randn(4, 4, generator=rng, dtype=dtype)
    angle = torch.tensor(.23, dtype=dtype, requires_grad=True)
    unitary = torch.matrix_exp(angle * (raw - raw.T))
    actual = belief.predict_adjacent(0, unitary, max_bond=4)[0].probability((0, 1))
    reference = (unitary @ belief.dense_reference() @ unitary.T)[1, 1]
    gradient = torch.autograd.grad(actual, angle, retain_graph=True)[0]
    expected = torch.autograd.grad(reference, angle)[0]
    torch.testing.assert_close(gradient, expected, atol=1e-9, rtol=1e-8)


def test_adjacent_bounds_and_invalid_gates_fail_before_updates():
    dtype = torch.float64
    lps = LPSBelief((torch.ones(1, 2, 1, 1, dtype=dtype),) * 2)
    tt = TTBelief((torch.ones(1, 2, 1, dtype=dtype),) * 2)
    identity = torch.eye(4, dtype=dtype)
    with pytest.raises(ValueError, match='truncation permission'):
        lps.predict_adjacent(0, identity, max_bond=1)
    with pytest.raises(ValueError, match='unitary'):
        lps.predict_adjacent(0, 2*identity, max_bond=2)
    with pytest.raises(ValueError, match='allocation limit'):
        lps.predict_adjacent(0, identity, max_bond=2, max_local_entries=1)
    with pytest.raises(ValueError, match='bond cap'):
        tt.predict_adjacent(0, identity, max_bond=1)
    with pytest.raises(ValueError, match='sum to one'):
        tt.predict_adjacent(0, 2*identity, max_bond=2)
    with pytest.raises(ValueError, match='allocation limit'):
        tt.predict_adjacent(0, identity, max_bond=2, max_local_entries=1)
