"""Nonnegative tensor-train control for the proposed dynamic belief.

Local/adjacent stochastic transitions and product observation likelihoods.
No bridge, training or truncation. Bond sizes are not capacity matching:
parameter counts and runtime still need matching in any eventual experiment.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import prod

import torch


@dataclass(frozen=True)
class TTBelief:
    """Unnormalized joint weight is the product of cores [left, mode, right]."""

    sites: tuple[torch.Tensor, ...]

    def __post_init__(self):
        if not self.sites:
            raise ValueError('at least one site is required')
        first = self.sites[0]
        left = 1
        for site in self.sites:
            if site.ndim != 3 or min(site.shape) < 1 or site.shape[0] != left:
                raise ValueError('invalid site shape or unmatched bond')
            if not site.is_floating_point() or site.dtype != first.dtype or site.device != first.device:
                raise ValueError('sites need matching real floating dtype/device')
            if not torch.isfinite(site).all() or (site < 0).any():
                raise ValueError('sites must be finite and nonnegative')
            left = site.shape[-1]
        if left != 1:
            raise ValueError('open-chain boundary bonds must equal one')

    @property
    def dimensions(self):
        return tuple(site.shape[1] for site in self.sites)

    def _log_weight(self, weights):
        if len(weights) != len(self.sites):
            raise ValueError('one local weight per site required')
        env = self.sites[0].new_ones(1)
        log_scale = self.sites[0].new_zeros(())
        for site, weight in zip(self.sites, weights):
            if (weight.shape != (site.shape[1],) or weight.is_complex()
                    or weight.device != site.device or not torch.isfinite(weight).all()
                    or (weight < 0).any()):
                raise ValueError('invalid local weight')
            env = torch.einsum('a,azb,z->b', env, site, weight.to(site.dtype))
            scale = env.sum()
            if not torch.isfinite(scale):
                raise ValueError('nonfinite contraction')
            if scale == 0:
                return log_scale + log_scale.new_tensor(float('-inf'))
            env = env / scale
            log_scale = log_scale + scale.log()
        return log_scale

    def log_normalizer(self):
        result = self._log_weight(tuple(s.new_ones(s.shape[1]) for s in self.sites))
        if not torch.isfinite(result):
            raise ValueError('zero or nonfinite normalization')
        return result

    def log_probability(self, modes):
        if len(modes) != len(self.sites):
            raise ValueError('one mode per site required')
        denominator = self.log_normalizer()
        weights = []
        for mode, site in zip(modes, self.sites):
            if not isinstance(mode, int) or not 0 <= mode < site.shape[1]:
                raise ValueError('mode outside the local alphabet')
            weight = site.new_zeros(site.shape[1])
            weight[mode] = 1
            weights.append(weight)
        return self._log_weight(tuple(weights)) - denominator

    def probability(self, modes):
        return self.log_probability(modes).exp()

    def marginal(self, index):
        if not 0 <= index < len(self.sites):
            raise ValueError('site index out of range')
        denominator = self.log_normalizer()
        values = []
        for mode in range(self.dimensions[index]):
            weights = [s.new_ones(s.shape[1]) for s in self.sites]
            weights[index].zero_()
            weights[index][mode] = 1
            values.append((self._log_weight(tuple(weights)) - denominator).exp())
        return torch.stack(values)

    def _check_stochastic(self, table, dimension):
        first = self.sites[0]
        if table.ndim != 2 or table.shape[0] < 1 or table.shape[1] != dimension:
            raise ValueError('table must have shape [outcomes, modes]')
        if (table.dtype != first.dtype or table.device != first.device
                or not torch.isfinite(table).all() or (table < 0).any()):
            raise ValueError('invalid table dtype/device/values')
        tolerance = 100 * torch.finfo(first.dtype).eps
        sums = table.sum(0)
        if not torch.allclose(sums, torch.ones_like(sums), atol=tolerance, rtol=tolerance):
            raise ValueError('table columns must sum to one')

    def predict_local(self, index, transition):
        """transition[y,x] = P(next mode y | current mode x)."""
        if not 0 <= index < len(self.sites):
            raise ValueError('site index out of range')
        site = self.sites[index]
        self._check_stochastic(transition, site.shape[1])
        if transition.shape[0] != site.shape[1]:
            raise ValueError('transition must preserve the local alphabet')
        self.log_normalizer()
        updated = list(self.sites)
        updated[index] = torch.einsum('yx,axb->ayb', transition, site)
        return TTBelief(tuple(updated))

    def condition(self, likelihoods, outcomes):
        if len(likelihoods) != len(self.sites) or len(outcomes) != len(self.sites):
            raise ValueError('one likelihood and outcome per site required')
        denominator = self.log_normalizer()
        weights = []
        for site, table, outcome in zip(self.sites, likelihoods, outcomes):
            self._check_stochastic(table, site.shape[1])
            if not isinstance(outcome, int) or not 0 <= outcome < table.shape[0]:
                raise ValueError('outcome outside the observation alphabet')
            weights.append(table[outcome])
        logp = self._log_weight(tuple(weights)) - denominator
        if not torch.isfinite(logp):
            raise ValueError('zero-probability evidence; no silent smoothing')
        sites = tuple(s * w[None, :, None] for s, w in zip(self.sites, weights))
        return TTBelief(sites), logp.exp()

    def predict_adjacent(self, index, transition, *, max_bond,
                         max_local_entries=65536):
        """Exact nonnegative factorization of a local two-site stochastic map.

        An identity core exposes one outer bond and physical index. This gives
        a conservative, exact rank bound; no SVD (which could make cores
        negative), learned factorization, or claimed optimal nonnegative rank.
        """
        if not 0 <= index < len(self.sites)-1 or not isinstance(max_bond, int) or max_bond < 1:
            raise ValueError('invalid adjacent site index or bond cap')
        left, right = self.sites[index:index+2]
        a, x, _ = left.shape
        _, y, c = right.shape
        dimension = x*y
        if dimension > 64 or a*x*y*c > max_local_entries:
            raise ValueError('adjacent update exceeds its local allocation limit')
        self._check_stochastic(transition, dimension)
        if transition.shape[0] != dimension:
            raise ValueError('transition must preserve the adjacent alphabet')
        new_bond = min(a*x, y*c)
        if new_bond > max_bond:
            raise ValueError('exact nonnegative factorization exceeds bond cap; truncation unimplemented')
        # Include identity-core size in the pre-allocation guard.
        if new_bond**2 > max_local_entries:
            raise ValueError('identity factor exceeds local allocation limit')
        self.log_normalizer()
        theta = torch.einsum('axb,byc,uvxy->auvc', left, right,
                             transition.reshape(x, y, x, y))
        identity = torch.eye(new_bond, dtype=left.dtype, device=left.device)
        if a*x <= y*c:
            new_left = identity.reshape(a, x, new_bond)
            new_right = theta.reshape(new_bond, y, c)
        else:
            new_left = theta.reshape(a, x, new_bond)
            new_right = identity.reshape(new_bond, y, c)
        sites = list(self.sites)
        sites[index:index+2] = [new_left, new_right]
        return TTBelief(tuple(sites))

    def dense_reference(self, max_entries=64):
        """Guarded tiny joint probability table; never used by scalable queries."""
        if prod(self.dimensions) > max_entries:
            raise ValueError('dense reference exceeds its tiny-state limit')
        value = self.sites[0].squeeze(0)
        for site in self.sites[1:]:
            value = torch.tensordot(value, site, dims=([-1], [0]))
        value = value.squeeze(-1)
        norm = value.sum()
        if not torch.isfinite(norm) or norm <= 0:
            raise ValueError('zero or nonfinite normalization')
        return value / norm
