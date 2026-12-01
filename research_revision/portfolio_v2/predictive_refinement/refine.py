"""Fixed local refinement recipe. Pure functions; no assets or output on import."""
import time
import numpy as np
import torch

STEPS = 32
LR = .03
EPS = 1e-10


def probe_plans(n, seed, episode, t):
    rng = np.random.default_rng(90000000 + 100000*seed + 1000*episode + t)
    edges = np.array([(i, j) for i in range(n) for j in range(i+1, n)])
    return edges[np.floor(rng.random((2, 4))*len(edges)).astype(int)]


def query_operators(n, plans):
    idx = np.arange(2**n)
    bits = (idx[:, None] >> np.arange(n-1, -1, -1)) & 1
    rows = []
    for plan in plans:
        for horizon in (1, 4):
            for i in range(n-1):
                labels = 2*bits[:, i] + bits[:, i+1]
                op = np.eye(4)[labels]
                for control, target in reversed(plan[:horizon]):
                    # Adjoint reverses the forward permutation-then-flips order.
                    for bit in range(n):
                        op = .97*op + .03*op[idx ^ (1 << bit)]
                    perm = idx ^ (((idx >> (n-1-int(control))) & 1)
                                  << (n-1-int(target)))
                    op = .2*op + .8*op[perm]
                rows.append(op)
    ans = np.stack(rows, axis=1)
    assert ans.shape == (2**n, 4*(n-1), 4)
    assert np.isfinite(ans).all() and ans.min() >= 0
    assert np.max(abs(ans.sum(-1)-1)) < 1e-12
    return ans


def amplitude(cores):
    batch = cores[0].shape[0]
    out = cores[0].reshape(batch, 2, -1)
    for core in cores[1:]:
        out = torch.bmm(out, core.reshape(batch, core.shape[1], -1))
        out = out.reshape(batch, -1, core.shape[-1])
    return out[:, :, 0]


def terms(cores, target, operators):
    a = amplitude(cores)
    norm = torch.linalg.vector_norm(a, dim=1, keepdim=True)
    if not torch.isfinite(norm).all() or not (norm > 1e-12).all():
        raise FloatingPointError("nonfinite or zero amplitude norm")
    unit = a/norm
    q = unit.square()
    h = .5*(torch.sqrt(target)-torch.abs(unit)).square().sum(1)
    target_query = torch.einsum("bd,bdqo->bqo", target, operators)
    pred_query = torch.einsum("bd,bdqo->bqo", q, operators)
    pp = (1-EPS)*target_query + EPS/4
    qq = (1-EPS)*pred_query + EPS/4
    query = (pp*(pp.log()-qq.log())).sum(-1).mean(-1)
    assert torch.isfinite(h).all() and torch.isfinite(query).all()
    return h, query, q


def run(initial, target, operators, mode, steps=STEPS):
    assert mode in ("generic", "predictive")
    start = time.monotonic()
    cores = [torch.tensor(x, dtype=torch.float64, requires_grad=True)
             for x in initial]
    p = torch.tensor(target, dtype=torch.float64)
    ops = torch.tensor(operators, dtype=torch.float64)
    optimizer = torch.optim.Adam(cores, lr=LR, betas=(.9, .999), eps=1e-8)
    best = [x.detach().clone() for x in cores]
    best_value = torch.full((len(target),), float("inf"), dtype=torch.float64)
    best_step = np.zeros(len(target), dtype=np.int64)
    curves = []
    norm_curves=[]
    active=torch.ones(len(target),dtype=torch.bool)
    frozen_at=np.full(len(target),-1,dtype=np.int64)
    for step in range(steps+1):
        h, query, q = terms(cores, p, ops)
        loss = h+0*query if mode == "generic" else query+.05*h
        curves.append(torch.stack((loss, h, query), -1).detach().numpy().copy())
        improved = loss.detach() < best_value-1e-14
        with torch.no_grad():
            best_value = torch.where(improved, loss, best_value)
            for k, x in enumerate(cores):
                shape = (len(target),)+(1,)*(x.ndim-1)
                best[k] = torch.where(improved.reshape(shape), x, best[k])
            best_step[improved.numpy()] = step
        if step == steps:
            break
        optimizer.zero_grad(set_to_none=True)
        loss.sum().backward()
        norms = torch.sqrt(sum(x.grad.reshape(len(target), -1).square().sum(1)
                               for x in cores))
        assert torch.isfinite(norms).all()
        norm_curves.append(norms.detach().numpy().copy())
        newly_frozen=active & (norms<=1e-12)
        frozen_at[newly_frozen.numpy()]=step
        active=active & (norms>1e-12)
        scale = torch.where(active,(10/norms.clamp_min(1e-300)).clamp(max=1),torch.zeros_like(norms))
        for x in cores:
            x.grad.mul_(scale.reshape((len(target),)+(1,)*(x.ndim-1)))
        before=[x.detach().clone() for x in cores]
        for x in cores:
            if optimizer.state[x]:
                optimizer.state[x]['exp_avg'][~active]=0
                optimizer.state[x]['exp_avg_sq'][~active]=0
        optimizer.step()
        for x,old in zip(cores,before):
            assert torch.equal(x.detach()[~active],old[~active])
            assert torch.count_nonzero(optimizer.state[x]['exp_avg'][~active])==0
            assert torch.count_nonzero(optimizer.state[x]['exp_avg_sq'][~active])==0
    with torch.no_grad():
        h, query, q = terms(best, p, ops)
    return dict(cores=[x.numpy().copy() for x in best], q=q.numpy().copy(),
                curves=np.stack(curves, axis=1), best_step=best_step,
                gradient_norms=np.stack(norm_curves,axis=1),frozen_at=frozen_at,frozen_parameters_exact=True,frozen_moments_zero=True,
                best_h=h.numpy(), best_query=query.numpy(),
                elapsed_seconds=time.monotonic()-start)
