"""One-pass compressors. Owned recurrence has no target or future observation input."""
import numpy as np
import torch
from process import basis


class Compressor(torch.nn.Module):
    def __init__(self, kind, seed=101):
        super().__init__()
        torch.manual_seed(seed)
        self.kind = kind
        self.register_buffer("basis", torch.tensor(basis(), dtype=torch.float32))
        self.hidden = torch.nn.Linear(256, 32)
        self.head = torch.nn.Linear(32, 6)
        torch.nn.init.zeros_(self.head.weight)
        torch.nn.init.zeros_(self.head.bias)

    def coefficients(self, q):
        if self.kind == "amplitude":
            root = q.sqrt()
            base = (root @ self.basis/256)/root.mean(-1, keepdim=True)
        else:
            base = q.clamp_min(1e-12).log() @ self.basis/256
        return base+self.head(torch.tanh(self.hidden((256*q).sqrt()-1)))

    def forward(self, q):
        c = self.coefficients(q)
        u = c @ self.basis.T
        if self.kind == "amplitude":
            p = (1+u).square()
            p = p/p.sum(-1, keepdim=True)
        else:
            p = u.softmax(-1)
        return (1-1e-8)*p+1e-8/256


def normalize(p):
    p = p.clamp_min(1e-12)
    return p/p.sum(-1, keepdim=True)


def query(p, operators):
    return normalize(torch.einsum("bn,bkon->bko", p, operators))


def objective(model, p, operators, arm):
    q = model(p)
    h = .5*(p.sqrt()-q.sqrt()).square().sum(-1)
    if arm == "A_H":
        return h.mean()
    target, prediction = query(p, operators), query(q, operators)
    return ((target*(target.log()-prediction.log())).sum(-1).mean(-1)+.01*h).mean()


@torch.no_grad()
def recurrence(model, data, t, e, device="cpu"):
    dtype = next(model.parameters()).dtype
    t = torch.as_tensor(t, dtype=dtype, device=device)
    e = torch.as_tensor(e, dtype=dtype, device=device)
    ci = torch.as_tensor(data["condition"], device=device)
    actions = torch.as_tensor(data["actions"], device=device)
    obs = torch.as_tensor(data["obs"], device=device)
    mask = torch.as_tensor(data["mask"], device=device)
    q = torch.full((len(ci), 256), 1/256, dtype=dtype, device=device)
    saved = []
    for j in range(25):
        if j:
            q = torch.bmm(t[actions[:, j-1]+1], q[..., None])[..., 0]
        q = normalize(q*torch.where(mask[:, j, None], e[ci, obs[:, j]], 1))
        q = model(q)
        saved.append(q.cpu().numpy())
    return np.stack(saved, axis=1)


def numpy_model(state, kind):
    """Independent NumPy forward from saved weights (audit uses FP64 arithmetic)."""
    from process import decode, project
    w = {k: v.detach().cpu().numpy().astype(np.float64) for k, v in state.items()}

    def forward(q):
        hidden = np.tanh((np.sqrt(256*q)-1)@w["hidden.weight"].T+w["hidden.bias"])
        c = project(q, kind)+hidden@w["head.weight"].T+w["head.bias"]
        return decode(c, kind)
    return forward
