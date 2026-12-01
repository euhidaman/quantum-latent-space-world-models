"""Classical competence diagnostic; no host, targets, observation update or downloads."""
import torch
from torch import nn


class PatchGRU(nn.Module):
    def __init__(self, arm):
        super().__init__()
        assert arm in ('absolute', 'residual', 'residual_blind')
        self.arm = arm
        self.encode = nn.Linear(390, 32)
        self.recur = nn.GRUCell(16, 32)
        self.visual = nn.Linear(32, 384)
        self.proprio = nn.Linear(32, 2)
        for layer in (self.visual, self.proprio):
            nn.init.zeros_(layer.weight)
            nn.init.zeros_(layer.bias)
        y, x = torch.meshgrid(torch.linspace(-1, 1, 16), torch.linspace(-1, 1, 16), indexing='ij')
        self.register_buffer('positions', torch.stack((x, y, x*x, y*y), -1).reshape(256, 4))
        self.register_buffer('zero_action', (-torch.tensor([-.005564616061747074, .013197818771004677])
                                           / torch.tensor([.752332866191864, .7466897964477539])).repeat(5))

    def rollout(self, initial_features, initial_proprio, actions):
        b = initial_features.shape[0]
        assert initial_features.shape == (b, 256, 384)
        assert initial_proprio.shape == (b, 2) and actions.shape[0] == b and actions.shape[2] == 10
        assert actions.shape[1] > 0
        pos = self.positions[None].expand(b, -1, -1)
        prop = initial_proprio[:, None].expand(-1, 256, -1)
        h = torch.tanh(self.encode(torch.cat((initial_features, prop, pos), -1)))
        if self.arm == 'residual_blind':
            actions = self.zero_action.expand_as(actions)
        fs, ps = [], []
        for action in actions.unbind(1):
            inp = torch.cat((action[:, None].expand(-1, 256, -1), prop, pos), -1)
            h = self.recur(inp.reshape(-1, 16), h.reshape(-1, 32)).reshape(b, 256, 32)
            f, p = self.visual(h), self.proprio(h.mean(1))
            if self.arm != 'absolute':
                f, p = f + initial_features, p + initial_proprio
            fs.append(f)
            ps.append(p)
        return {'features': torch.stack(fs, 1), 'proprio': torch.stack(ps, 1)}
