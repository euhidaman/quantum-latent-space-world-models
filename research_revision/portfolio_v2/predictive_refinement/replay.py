"""Independent local Adam replay: different contraction and explicit moments."""
import time
import numpy as np
import torch


def contract(cores):
    val = torch.ones((cores[0].shape[0], 1, 1), dtype=torch.float64)
    for c in cores:
        val = torch.einsum("bnr,brxs->bnxs", val, c)
        val = val.reshape(val.shape[0], -1, c.shape[-1])
    return val[..., 0]


def objectives(cores, p, operators):
    raw = contract(cores)
    norm = torch.sqrt(torch.sum(raw*raw, dim=1, keepdim=True))
    assert torch.isfinite(norm).all() and torch.all(norm > 1e-12)
    unit = raw/norm
    q = unit*unit
    hellinger = .5*torch.sum((torch.sqrt(p)-unit.abs())**2, dim=1)
    b, d, queries, outcomes = operators.shape
    kernel = operators.reshape(b, d, queries*outcomes)
    pp = torch.bmm(p[:, None, :], kernel).reshape(b, queries, outcomes)
    qq = torch.bmm(q[:, None, :], kernel).reshape(b, queries, outcomes)
    pp = pp*(1-1e-10)+1e-10/4
    qq = qq*(1-1e-10)+1e-10/4
    risk = torch.mean(torch.sum(pp*torch.log(pp/qq), dim=2), dim=1)
    assert torch.isfinite(hellinger).all() and torch.isfinite(risk).all()
    return hellinger, risk, q


def run(initial, target, operators, mode, steps=32):
    assert mode in ("generic", "predictive")
    start = time.monotonic()
    params = [torch.tensor(x, dtype=torch.float64, requires_grad=True)
              for x in initial]
    p, ops = torch.tensor(target, dtype=torch.float64), torch.tensor(operators, dtype=torch.float64)
    first = [torch.zeros_like(x) for x in params]
    second = [torch.zeros_like(x) for x in params]
    best = [x.detach().clone() for x in params]
    value = np.full(len(target), np.inf)
    best_step = np.zeros(len(target), dtype=np.int64)
    curves = []
    norm_curves=[]
    active=torch.ones(len(target),dtype=torch.bool)
    frozen_at=np.full(len(target),-1,dtype=np.int64)
    for k in range(steps+1):
        h, query, q = objectives(params, p, ops)
        loss = h+query*0 if mode == "generic" else query+.05*h
        vals = loss.detach().numpy().copy()
        curves.append(np.stack((vals, h.detach().numpy(), query.detach().numpy()), -1))
        take = vals < value-1e-14
        value[take] = vals[take]
        best_step[take] = k
        for i in range(len(params)):
            best[i][take] = params[i].detach()[take]
        if k == steps:
            break
        grads = torch.autograd.grad(torch.sum(loss), params)
        norm2 = torch.zeros(len(target), dtype=torch.float64)
        for g in grads:
            norm2 += (g.reshape(len(target), -1)**2).sum(1)
        assert torch.isfinite(norm2).all() and all(torch.isfinite(g).all() for g in grads)
        norms=torch.sqrt(norm2);norm_curves.append(norms.detach().numpy().copy())
        newly=active & (norms<=1e-12);frozen_at[newly.numpy()]=k
        active=active & (norms>1e-12)
        factor = torch.where(active,torch.minimum(torch.ones_like(norm2),10/norms.clamp_min(1e-300)),torch.zeros_like(norm2))
        assert torch.isfinite(factor).all()
        before=[x.detach().clone() for x in params]
        with torch.no_grad():
            for i, g in enumerate(grads):
                g = g*factor.reshape((len(target),)+(1,)*(g.ndim-1))
                first[i] = .9*first[i]+.1*g
                second[i] = .999*second[i]+.001*g*g
                first[i][~active]=0;second[i][~active]=0
                m = first[i]/(1-.9**(k+1))
                v = second[i]/(1-.999**(k+1))
                params[i].sub_(.03*m/(torch.sqrt(v)+1e-8))
                assert torch.equal(params[i][~active],before[i][~active])
                assert torch.count_nonzero(first[i][~active])==0 and torch.count_nonzero(second[i][~active])==0
    with torch.no_grad():
        h, query, q = objectives(best, p, ops)
    return dict(cores=[x.numpy().copy() for x in best], q=q.numpy().copy(),
                curves=np.stack(curves, 1), best_step=best_step,
                gradient_norms=np.stack(norm_curves,axis=1),frozen_at=frozen_at,frozen_parameters_exact=True,frozen_moments_zero=True,
                elapsed_seconds=time.monotonic()-start)


def operators_from_forward(n, plans):
    """Independent operator construction via distribution-basis propagation."""
    states = 2**n
    bits = np.array([[(x//2**(n-1-j)) % 2 for j in range(n)]
                     for x in range(states)])
    # Build the forward transition of every initial state at once by columns.
    columns = []
    for plan in plans:
        mapping = np.eye(states)
        for t, action in enumerate(plan, start=1):
            control, target = map(int, action)
            old = np.arange(states)
            destination = old ^ (((old//2**(n-1-control)) % 2)*2**(n-1-target))
            moved = .2*mapping.copy()
            np.add.at(moved, destination, .8*mapping)
            tensor = moved.reshape([2]*n+[states])
            for axis in range(n):
                tensor = .97*tensor+.03*np.flip(tensor, axis=axis)
            mapping = tensor.reshape(states, states)
            if t in (1, 4):
                for i in range(n-1):
                    labels = 2*bits[:, i]+bits[:, i+1]
                    columns.append(np.stack([mapping[labels == y].sum(0)
                                             for y in range(4)], axis=-1))
    return np.stack(columns, axis=1)
