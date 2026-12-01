"""NumPy propagation and diagnostic reductions, independent of Torch forward."""
import itertools
import numpy as np


def operators(raw, density):
    if density:
        gram = raw.conj().transpose(0, 2, 1)@raw
        lower = np.linalg.cholesky(gram)
        q = np.linalg.solve(lower, raw.conj().transpose(0, 2, 1)).conj().transpose(0, 2, 1)
        d = raw.shape[-1]
        return q.reshape(3, 4, 2, d, d)
    d = raw.shape[-1]
    a = raw.reshape(3, 4*d, d)
    a = np.exp(a-a.max(1, keepdims=True))
    return (a/a.sum(1, keepdims=True)).reshape(3, 4, d, d)


def initial(parameter, density):
    if density:
        rho = parameter@parameter.conj().T
        return rho/np.trace(rho).real
    a = np.exp(parameter-parameter.max())
    return a/a.sum()


def forward(raw, init, density, actions, outcomes, visible, words=False):
    op, state0 = operators(raw, density), initial(init, density)
    result = []
    for a, y, v in zip(actions, outcomes, visible):
        state = state0.copy()
        values = []
        for action, label, seen in zip(a, y, v):
            if density:
                post = np.stack([sum((k@state@k.conj().T for k in op[action, o]),
                                    np.zeros_like(state)) for o in range(4)])
                p = np.trace(post, axis1=-2, axis2=-1).real
            else:
                post = op[action]@state
                p = post.sum(-1)
            if words:
                state = post[label]
            else:
                assert np.isfinite(p).all() and (p > 0).all()
                assert abs(p.sum()-1) < 1e-9
                values.append(p)
                state = post[label]/p[label] if seen else post.sum(0)
        result.append((np.trace(state).real if density else state.sum()) if words else values)
    return np.array(result)


def hankel(raw, init, density):
    y = np.array(list(itertools.product(range(4), repeat=4)))
    return forward(raw, init, density, np.ones_like(y), y, np.ones_like(y, dtype=bool),
                   words=True).reshape(16, 16)


def coarse(outcomes, visible):
    e = np.array([[.4, .1], [.3, .2], [.2, .3], [.1, .4]])
    b = np.array([[.75, .25], [.25, .75]])
    result = []
    for y, v in zip(outcomes, visible):
        q = np.array([.5, .5])
        row = []
        for label, seen in zip(y, v):
            q = b@q
            p = e@q
            row.append(p)
            if seen:
                q = q*e[label]/p[label]
        result.append(row)
    return np.array(result)


def realified(raw, init, actions, outcomes, visible):
    def block(z):
        return np.concatenate((np.concatenate((z.real, -z.imag), -1),
                               np.concatenate((z.imag, z.real), -1)), -2)
    k = block(operators(raw, True))
    rho = block(initial(init, True))/2
    result = []
    for a, y, v in zip(actions, outcomes, visible):
        state, values = rho.copy(), []
        for action, label, seen in zip(a, y, v):
            post = np.stack([sum((z@state@z.T for z in k[action, o]),
                                np.zeros_like(state)) for o in range(4)])
            p = np.trace(post, axis1=-2, axis2=-1)
            values.append(p)
            state = post[label]/p[label] if seen else post.sum(0)
        result.append(values)
    return np.array(result)


def derivative_receipt(h, plusminus):
    u, s, vh = np.linalg.svd(h)
    assert np.isfinite(s).all() and s[0] > 0 and s[1]/s[0] > 1e-6
    assert s[2]/s[0] <= 1e-10
    projected, derivatives = [], []
    for eps, plus, minus in plusminus:
        derivative = (plus-minus)/(2*eps)
        assert np.isfinite(derivative).all()
        derivatives.append(derivative)
        projected.append(u[:, 2:].T@derivative@vh[2:].T)
    norms = [float(np.linalg.norm(p)) for p in projected]
    error = float(np.linalg.norm(projected[0]-projected[1]))
    return dict(initial_singular_values=s.tolist(), projected_norms=norms,
                derivative_agreement_error=error,
                first_order_escape=bool(min(norms) > 1e-8 and error <= 1e-8+1e-3*norms[1]))
