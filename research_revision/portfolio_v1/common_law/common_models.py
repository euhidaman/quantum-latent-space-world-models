"""Common observable law, nonsymmetric hidden states. No I/O or asset loading."""
import itertools
import torch
from torch import nn
from models import complete, nll, realblock

DT, CD = torch.float64, torch.complex128
KINDS = ("complex4", "real6", "classical8")
SEEDS = (17, 29, 43)


class Common(nn.Module):
    def __init__(self, kind, seed):
        super().__init__()
        assert kind in KINDS
        self.kind = kind
        self.d = {"complex4": 4, "real6": 6, "classical8": 8}[kind]
        self.density = kind != "classical8"
        d, m = self.d, self.d//2
        torch.manual_seed(seed)
        dtype = CD if kind == "complex4" else DT
        e = torch.tensor([[.4, .1], [.3, .2], [.2, .3], [.1, .4]], dtype=DT)
        group = torch.arange(d)//m
        if self.density:
            swap = torch.zeros(d, d, dtype=dtype)
            swap[:m, m:] = torch.eye(m, dtype=dtype)
            swap[m:, :m] = torch.eye(m, dtype=dtype)
            k = torch.zeros(3, 4, 2, d, d, dtype=dtype)
            for a in range(3):
                for b in range(2):
                    u = torch.zeros(d, d, dtype=dtype)
                    for g in range(2):
                        q, r = torch.linalg.qr(torch.randn(m, m, dtype=dtype))
                        diagonal = r.diagonal()
                        q = q * (diagonal/diagonal.abs())[None, :]
                        u[g*m:(g+1)*m, g*m:(g+1)*m] = q
                    if b:
                        u = u@swap
                    for y in range(4):
                        k[a, y, b] = (.75 if b == 0 else .25)**.5 * e[y, group].sqrt()[:, None]*u
            if dtype == CD:
                v = torch.exp(2j*torch.pi*torch.rand(d, dtype=DT))/d**.5
            else:
                v = (2*torch.randint(0, 2, (d,)).to(DT)-1)/d**.5
            rho = .2*torch.eye(d, dtype=dtype)/d + .8*v[:, None]*v.conj()[None, :]
            self.raw = nn.Parameter(k.reshape(3, 8*d, d))
            self.initial = nn.Parameter(torch.linalg.cholesky(rho))
        else:
            # Strong lumpability with nonsymmetric positive internal transitions.
            transition = torch.exp(.3*torch.randn(3, d, d, dtype=DT))
            for g in range(2):
                chunk = transition[:, g*m:(g+1)*m, :]
                chunk /= chunk.sum(1, keepdim=True)
                chunk *= torch.where(group == g, .75, .25)[None, None, :]
            op = transition[:, None]*e[:, group][None, :, :, None]
            pi = torch.exp(.3*torch.randn(d, dtype=DT))
            for g in range(2):
                pi[g*m:(g+1)*m] *= .5/pi[g*m:(g+1)*m].sum()
            self.raw = nn.Parameter(op.log())
            self.initial = nn.Parameter(pi.log())

    def operators(self):
        if self.density:
            return complete(self.raw).reshape(3, 4, 2, self.d, self.d)
        return self.raw.reshape(3, 4*self.d, self.d).softmax(1).reshape(3, 4, self.d, self.d)

    def initial_state(self, batch):
        if self.density:
            rho = self.initial@self.initial.mH
            rho = rho/rho.trace().real
            return rho.expand(batch, -1, -1)
        return self.initial.softmax(0).expand(batch, -1)

    def step(self, state, action, ops):
        k = ops[action]
        if self.density:
            post = (k@state[:, None, None]@k.mH).sum(2)
            p = post.diagonal(dim1=-2, dim2=-1).sum(-1).real
        else:
            post = torch.einsum("byji,bi->byj", k, state)
            p = post.sum(-1)
        return p, post

    def forward(self, actions, outcomes, visible, return_states=False):
        state, ops = self.initial_state(len(actions)), self.operators()
        probabilities, states = [], []
        ix = torch.arange(len(actions))
        for t in range(actions.shape[1]):
            p, post = self.step(state, actions[:, t], ops)
            probabilities.append(p)
            selected = post[ix, outcomes[:, t]]/p[ix, outcomes[:, t]].reshape(
                -1, *([1]*(state.ndim-1)))
            state = torch.where(visible[:, t].reshape(-1, *([1]*(state.ndim-1))),
                                selected, post.sum(1))
            states.append(state)
        p = torch.stack(probabilities, 1)
        return (p, torch.stack(states, 1)) if return_states else p

    def hankel(self):
        words = torch.tensor(list(itertools.product(range(4), repeat=4)), dtype=torch.long)
        state, ops = self.initial_state(256), self.operators()
        ix = torch.arange(256)
        action = torch.ones(256, dtype=torch.long)
        for t in range(4):
            _, post = self.step(state, action, ops)
            state = post[ix, words[:, t]]
        probability = (state.diagonal(dim1=-2, dim2=-1).sum(-1).real
                       if self.density else state.sum(-1))
        return probability.reshape(16, 16)


def direction(model, seed):
    torch.manual_seed(seed+900000)
    d = torch.randn_like(model.raw)
    return d/torch.linalg.vector_norm(d)
