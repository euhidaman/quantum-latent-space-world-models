"""Controlled joint-instrument expected counts; no external data or side effects."""
import numpy as np


def validate(ops, initial):
    assert np.isfinite(ops).all() and np.isfinite(initial).all()
    assert (ops >= 0).all() and (initial >= 0).all()
    assert np.max(abs(ops.sum(axis=(1, 2)) - 1)) < 1e-9
    assert abs(initial.sum() - 1) < 1e-9


def estep(ops, initial, actions, outcomes, retain=False):
    """Output likelihood and smoothed counts for supplied, exogenous actions."""
    validate(ops, initial)
    batch, horizon = actions.shape
    n = len(initial)
    selected = ops[actions, outcomes]
    alpha = np.empty((batch, horizon + 1, n))
    alpha[:, 0] = initial
    scales = np.empty((batch, horizon))
    for t in range(horizon):
        z = np.einsum("bji,bi->bj", selected[:, t], alpha[:, t])
        scales[:, t] = z.sum(1)
        assert np.isfinite(z).all() and (scales[:, t] > 0).all()
        alpha[:, t + 1] = z / scales[:, t, None]
    beta = np.ones((batch, n))
    counts = np.zeros_like(ops)
    gamma = np.empty_like(alpha) if retain else None
    pairs = np.empty((batch, horizon, n, n)) if retain else None
    if retain:
        gamma[:, -1] = alpha[:, -1]
    max_error = 0.
    offsets = np.arange(n * n).reshape(1, n, n)
    for t in range(horizon - 1, -1, -1):
        weighted = selected[:, t] * beta[:, :, None]
        previous_beta = weighted.sum(1) / scales[:, t, None]
        xi = weighted * alpha[:, t, None, :] / scales[:, t, None, None]
        g = alpha[:, t] * previous_beta
        errors = (abs(xi.sum((1, 2)) - 1).max(),
                  abs(xi.sum(1) - g).max(),
                  abs(xi.sum(2) - alpha[:, t + 1] * beta).max())
        max_error = max(max_error, *map(float, errors))
        assert max_error < 1e-9 and np.isfinite(xi).all() and (xi >= 0).all()
        index = (actions[:, t] * ops.shape[1] + outcomes[:, t])[:, None, None]
        index = index * n * n + offsets
        counts += np.bincount(index.ravel(), weights=xi.ravel(),
                              minlength=ops.size).reshape(ops.shape)
        if retain:
            pairs[:, t], gamma[:, t] = xi, g
        beta = previous_beta
    posterior0 = alpha[:, 0] * beta
    assert abs(counts.sum() - batch * horizon) < 1e-7
    return dict(nll=float(-np.log(scales).mean()), counts=counts,
                initial=posterior0.mean(0), max_posterior_error=max_error,
                log_likelihood=np.log(scales).sum(1), gamma=gamma, pairs=pairs)


def mstep(ops, stats):
    counts = stats["counts"]
    denominator = counts.sum(axis=(1, 2), keepdims=True)
    updated = np.divide(counts, denominator, out=ops.copy(), where=denominator > 0)
    initial = stats["initial"] / stats["initial"].sum()
    validate(updated, initial)
    return updated, initial, int((denominator == 0).sum())


def predict(ops, initial, actions, outcomes, visible):
    """Causal masked marginals, NaN suffix only after impossible visible history."""
    validate(ops, initial)
    batch, horizon = actions.shape
    state = np.broadcast_to(initial, (batch, len(initial))).copy()
    result = np.empty((batch, horizon, ops.shape[1]))
    for t in range(horizon):
        post = np.einsum("byji,bi->byj", ops[actions[:, t]], state)
        p = post.sum(-1)
        result[:, t] = p
        next_state = post.sum(1)
        ix = np.flatnonzero(visible[:, t])
        q = p[ix, outcomes[ix, t]]
        with np.errstate(invalid="ignore", divide="ignore"):
            next_state[ix] = post[ix, outcomes[ix, t]] / q[:, None]
        state = next_state
    return result


def metrics(p, truth, outcomes):
    """Explicit finite/infinite/undefined support semantics; JSON-safe arrays."""
    defined = np.isfinite(p).all(-1)
    assert (p[defined] >= 0).all()
    assert np.max(abs(p[defined].sum(-1) - 1), initial=0.) < 1e-9
    zero = defined & ((p == 0) & (truth > 0)).any(-1)
    actual = np.take_along_axis(p, outcomes[..., None], -1)[..., 0]
    nll_zero = defined & (actual == 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        kl = (truth * (np.log(truth) - np.log(p))).sum(-1)
        nll = -np.log(actual)
    brier = ((p - np.eye(p.shape[-1])[outcomes]) ** 2).sum(-1)
    primary = kl[:, 4:].mean(1)
    safe = lambda x: np.where(np.isfinite(x), x, None).tolist()
    return dict(primary_kl=float(primary.mean()) if np.isfinite(primary).all() else None,
                primary_per_trajectory=safe(primary), kl=safe(kl), nll=safe(nll),
                brier=safe(brier), defined=defined.tolist(),
                zero_oracle_support=zero.tolist(), zero_realized_support=nll_zero.tolist(),
                undefined_indices=np.argwhere(~defined).tolist(),
                zero_oracle_indices=np.argwhere(zero).tolist(),
                zero_realized_indices=np.argwhere(nll_zero).tolist(),
                support_reason=None if np.isfinite(primary).all() else
                "infinite_KL_or_undefined_prefix; no_floor_or_row_removal",
                kl_missing=float(kl[:, 8:16].mean()) if np.isfinite(kl[:, 8:16]).all() else None,
                kl_return=float(kl[:, 16].mean()) if np.isfinite(kl[:, 16]).all() else None,
                nll_all=float(nll.mean()) if np.isfinite(nll).all() else None,
                brier_all=float(brier.mean()) if np.isfinite(brier).all() else None)
