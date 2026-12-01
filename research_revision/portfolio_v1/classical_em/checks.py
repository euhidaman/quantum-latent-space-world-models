"""Exhaustive independent tiny-state correctness, called only in Slurm."""
import itertools
import numpy as np
from em import estep, mstep, predict, metrics


def run_checks():
    rng = np.random.default_rng(81007)
    ops = rng.uniform(.1, 1, size=(2, 2, 2, 2))
    ops /= ops.sum((1, 2), keepdims=True)
    initial = np.array([.3, .7])
    actions = np.array([[0, 1, 0], [1, 0, 1]])
    outcomes = np.array([[1, 0, 1], [0, 1, 0]])
    stats = estep(ops, initial, actions, outcomes, retain=True)
    gammas = np.zeros((2, 4, 2))
    pairs = np.zeros((2, 3, 2, 2))
    likelihood = np.zeros(2)
    for b in range(2):
        for states in itertools.product(range(2), repeat=4):
            weight = initial[states[0]]
            for t in range(3):
                weight *= ops[actions[b, t], outcomes[b, t], states[t + 1], states[t]]
            likelihood[b] += weight
            for t, state in enumerate(states):
                gammas[b, t, state] += weight
            for t in range(3):
                pairs[b, t, states[t + 1], states[t]] += weight
    gammas /= likelihood[:, None, None]
    pairs /= likelihood[:, None, None, None]
    np.testing.assert_allclose(stats["gamma"], gammas, atol=1e-10, rtol=0)
    np.testing.assert_allclose(stats["pairs"], pairs, atol=1e-10, rtol=0)
    np.testing.assert_allclose(stats["log_likelihood"], np.log(likelihood), atol=1e-10, rtol=0)
    counts = np.zeros_like(ops)
    for b in range(2):
        for t in range(3):
            counts[actions[b, t], outcomes[b, t]] += pairs[b, t]
    np.testing.assert_allclose(stats["counts"], counts, atol=1e-10, rtol=0)
    updated, mu, zero = mstep(ops, stats)
    assert zero == 0 and estep(updated, mu, actions, outcomes)["nll"] <= stats["nll"] + 1e-9
    empty = dict(counts=counts.copy(), initial=initial)
    empty["counts"][0, :, :, 1] = 0
    u, _, z = mstep(ops, empty)
    assert z == 1 and np.array_equal(u[0, :, :, 1], ops[0, :, :, 1])
    # Exact zero event and impossible visible prefix: legitimate support failure.
    boundary = np.zeros((3, 4, 2, 2))
    boundary[:, 0] = np.eye(2)
    a = np.zeros((1, 24), dtype=int)
    y = np.zeros_like(a)
    y[:, 5] = 1
    visible = np.ones_like(a, dtype=bool)
    p = predict(boundary, initial, a, y, visible)
    assert np.isfinite(p[:, :6]).all() and np.isnan(p[:, 6:]).all()
    score = metrics(p, np.full_like(p, .25), y)
    assert score["primary_kl"] is None and score["zero_realized_indices"] == [[0, 5]]
    assert score["undefined_indices"][0] == [0, 6]
    visible[:, 5] = False
    masked = predict(boundary, initial, a, y, visible)
    assert np.isfinite(masked).all() and metrics(masked, np.full_like(masked, .25), y)["primary_kl"] is None
    return dict(exhaustive_posterior_counts=True, monotonic_step=True,
                zero_column_retention=True, zero_support_semantics=True)
