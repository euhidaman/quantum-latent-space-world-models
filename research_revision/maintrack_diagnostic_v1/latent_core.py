"""Standalone dense recurrent cores; no host predictor or asset-loading dependency."""
import math
import torch
from torch import nn


def unit(x):
    norm = x.abs().square().sum((-1, -2), keepdim=True).sqrt()
    if not torch.isfinite(x).all() or not torch.isfinite(norm).all() or (norm <= torch.finfo(x.real.dtype).tiny).any():
        raise ValueError('nonfinite or zero state')
    return x / norm


def bases(arm):
    # Store real and imaginary components separately so .double() is lossless.
    if arm == 'purified':
        real, imag = torch.zeros(256, 16, 16), torch.zeros(256, 16, 16)
        for i in range(16): imag[i, i, i] = 1
        pairs = [(i, j) for i in range(16) for j in range(i + 1, 16)]
        for k, (i, j) in enumerate(pairs):
            real[16+k, i, j] = 1 / math.sqrt(2)
            real[16+k, j, i] = -1 / math.sqrt(2)
            imag[136+k, i, j] = imag[136+k, j, i] = 1 / math.sqrt(2)
        return real, imag
    if arm != 'orthogonal': raise ValueError(arm)
    edges = sorted({tuple(sorted((i, (i+d) % 32))) for i in range(32) for d in range(1, 9)})
    assert len(edges) == 256
    real = torch.zeros(256, 32, 32)
    for k, (i, j) in enumerate(edges): real[k, i, j], real[k, j, i] = 1, -1
    return real, torch.zeros_like(real)


class LatentCore(nn.Module):
    def __init__(self, arm):
        super().__init__()
        self.arm = arm
        self.bridge = nn.Sequential(nn.Linear(386, 64), nn.Tanh(), nn.Linear(64, 128))
        self.transition = nn.Sequential(nn.Linear(10, 32), nn.Tanh(), nn.Linear(32, 256))
        nn.init.zeros_(self.transition[2].weight)
        nn.init.zeros_(self.transition[2].bias)
        self.readout = nn.Sequential(nn.Linear(16, 64), nn.Tanh())
        self.visual = nn.Sequential(nn.Linear(68, 64), nn.Tanh(), nn.Linear(64, 384))
        self.proprio = nn.Linear(64, 2)
        real, imag = bases(arm)
        self.register_buffer('basis_real', real)
        self.register_buffer('basis_imag', imag)
        y, x = torch.meshgrid(torch.linspace(-1, 1, 16), torch.linspace(-1, 1, 16), indexing='ij')
        self.register_buffer('positions', torch.stack((x, y, x*x, y*y), -1).reshape(256, 4))

    def initial_state(self, initial_features, initial_proprio):
        h = unit(self.bridge(torch.cat((initial_features.mean(1), initial_proprio), -1)).reshape(-1, 32, 4))
        return torch.complex(h[:, :16], h[:, 16:]) if self.arm == 'purified' else h

    def operator(self, action):
        coefficients = .05 * self.transition(action)
        real = torch.einsum('bk,kij->bij', coefficients, self.basis_real)
        if self.arm == 'purified':
            imag = torch.einsum('bk,kij->bij', coefficients, self.basis_imag)
            real = torch.complex(real, imag)
        return torch.matrix_exp(real)

    def advance(self, state, action):
        return unit(self.operator(action) @ state)

    def decode(self, state):
        p = state.abs().square().sum(-1) if self.arm == 'purified' else (state[:, :16].square() + state[:, 16:].square()).sum(-1)
        p = p / p.sum(-1, keepdim=True)
        z = self.readout(p)
        visual = self.visual(torch.cat((z[:, None].expand(-1, 256, -1), self.positions[None].expand(z.shape[0], -1, -1)), -1))
        return {'features': visual, 'proprio': self.proprio(z), 'probabilities': p.reshape(-1, 4, 4)}

    def rollout(self, initial_features, initial_proprio, actions):
        if initial_features.ndim != 3 or initial_features.shape[1:] != (256, 384): raise ValueError('visual shape')
        b = initial_features.shape[0]
        if initial_proprio.shape != (b, 2) or actions.ndim != 3 or actions.shape[0] != b or actions.shape[2] != 10 or actions.shape[1] < 1: raise ValueError('input shape')
        for x in (initial_features, initial_proprio, actions):
            if not torch.isfinite(x).all(): raise ValueError('nonfinite input')
        state = self.initial_state(initial_features, initial_proprio)
        decoded = []
        for action in actions.unbind(1):
            state = self.advance(state, action)
            decoded.append(self.decode(state))
        return {k: torch.stack([x[k] for x in decoded], 1) for k in decoded[0]}


def sanitize(rows):
    """Copy an exact inference whitelist; future/host fields cannot enter it."""
    return {k: torch.stack([r[k].clone() for r in rows]) for k in ('initial_features', 'initial_proprio', 'actions')}


def loss(model, inputs, targets):
    out = model.rollout(**inputs)
    feature = (out['features'] - targets['features']).square().mean()
    proprio = (out['proprio'] - targets['proprio']).square().mean()
    return feature + .1 * proprio
