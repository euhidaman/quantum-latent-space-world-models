"""Prospective local-purification belief primitives, research spec M2--M4.

Exact site contractions, local channels and bounded adjacent unitary gates;
no encoder, learned world model or planner is implemented here. Tensor storage is
linear in site count at fixed bonds; repeated noisy channels grow purification
rank and hit an explicit limit. Dense expansion is a guarded test oracle only.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import prod

import torch


def _tolerance(tensor: torch.Tensor) -> float:
    return 100 * torch.finfo(tensor.real.dtype).eps


def kraus_from_generator(generator: torch.Tensor, dimension: int) -> torch.Tensor:
    """Proposed smooth local CPTP parameterization, not a cited architecture.

    A square J*d generator produces exp(G-G†); its first d orthonormal columns
    reshape into J Kraus matrices. Context/action can determine G, but G must
    not depend on the density if the whole map is called a linear channel.
    This matrix exponential is on a *local* d-dimensional site's dilation.
    """
    if generator.ndim != 2 or generator.shape[0] != generator.shape[1]:
        raise ValueError('generator must be square')
    if dimension < 1 or generator.shape[0] < dimension or generator.shape[0] % dimension:
        raise ValueError('generator size must be a positive multiple of local dimension')
    if generator.shape[0] > 64:
        raise ValueError('local dilation exceeds the prototype limit of 64')
    if not (generator.is_floating_point() or generator.is_complex()):
        raise ValueError('generator must have floating or complex dtype')
    if not torch.isfinite(generator).all():
        raise ValueError('nonfinite generator')
    unitary = torch.matrix_exp(generator - generator.mH)
    return unitary[:, :dimension].reshape(-1, dimension, dimension)


@dataclass(frozen=True)
class LPSBelief:
    """Each site has [left bond, physical mode, purification, right bond].

    Calls construct fresh tensors without mutating supplied sites. Input tensors
    may carry autograd history. One- and multi-step observations are a product
    likelihood over sites, a restricted instance of the proposed M4 instrument.
    """

    sites: tuple[torch.Tensor, ...]

    def __post_init__(self) -> None:
        if not self.sites:
            raise ValueError('at least one site is required')
        first = self.sites[0]
        if not (first.is_floating_point() or first.is_complex()):
            raise ValueError('sites must use floating or complex dtype')
        left = 1
        for site in self.sites:
            if site.ndim != 4 or min(site.shape) < 1 or site.shape[0] != left:
                raise ValueError('invalid site shape or unmatched bond')
            if site.dtype != first.dtype or site.device != first.device:
                raise ValueError('all sites must have matching dtype/device')
            if not torch.isfinite(site).all():
                raise ValueError('nonfinite site')
            left = site.shape[-1]
        if left != 1:
            raise ValueError('open-chain boundary bonds must equal one')

    @property
    def dimensions(self) -> tuple[int, ...]:
        return tuple(site.shape[1] for site in self.sites)

    def _log_weight(self, weights: tuple[torch.Tensor, ...]) -> torch.Tensor:
        if len(weights) != len(self.sites):
            raise ValueError('one local weight vector is required per site')
        env = self.sites[0].new_ones((1, 1))
        log_scale = self.sites[0].real.new_zeros(())
        for site, weight in zip(self.sites, weights):
            if weight.shape != (site.shape[1],) or weight.is_complex():
                raise ValueError('local weight has wrong shape or complex dtype')
            if weight.device != site.device or not torch.isfinite(weight).all() or (weight < 0).any():
                raise ValueError('invalid local weight')
            env = torch.einsum('ab,azkc,bzkd,z->cd', env, site, site.conj(),
                               weight.to(dtype=site.dtype))
            scale = torch.linalg.vector_norm(env)
            if not torch.isfinite(scale):
                raise ValueError('nonfinite contraction; no silent normalization repair')
            if scale == 0:
                return log_scale + log_scale.new_tensor(float('-inf'))
            env = env / scale
            log_scale = log_scale + scale.log()
        value = env[0, 0]
        if value.is_complex() and value.imag.abs() > _tolerance(value):
            raise ValueError('nonreal contraction')
        if value.real <= 0:
            raise ValueError('nonpositive contraction')
        return log_scale + value.real.log()

    def log_normalizer(self) -> torch.Tensor:
        weights = tuple(site.real.new_ones(site.shape[1]) for site in self.sites)
        result = self._log_weight(weights)
        if not torch.isfinite(result):
            raise ValueError('zero or nonfinite normalization')
        return result

    def log_probability(self, modes: tuple[int, ...]) -> torch.Tensor:
        """Stable observed-tuple log likelihood; an exact zero remains -inf."""
        if len(modes) != len(self.sites):
            raise ValueError('one mode is required per site')
        denominator = self.log_normalizer()
        weights = []
        for mode, site in zip(modes, self.sites):
            if not isinstance(mode, int) or not 0 <= mode < site.shape[1]:
                raise ValueError('mode outside the local alphabet')
            weight = site.real.new_zeros(site.shape[1])
            weight[mode] = 1
            weights.append(weight)
        return self._log_weight(tuple(weights)) - denominator

    def probability(self, modes: tuple[int, ...]) -> torch.Tensor:
        return self.log_probability(modes).exp()

    def marginal(self, index: int) -> torch.Tensor:
        if not 0 <= index < len(self.sites):
            raise ValueError('site index out of range')
        denominator = self.log_normalizer()
        values = []
        # Simple exact queries; prefix/suffix reuse is a future optimization.
        for mode in range(self.dimensions[index]):
            weights = [site.real.new_ones(site.shape[1]) for site in self.sites]
            weights[index].zero_()
            weights[index][mode] = 1
            values.append((self._log_weight(tuple(weights)) - denominator).exp())
        return torch.stack(values)

    def predict_local(self, index: int, kraus: torch.Tensor,
                      max_purification: int = 64) -> 'LPSBelief':
        if not 0 <= index < len(self.sites):
            raise ValueError('site index out of range')
        site = self.sites[index]
        dimension = site.shape[1]
        if kraus.ndim != 3 or kraus.shape[0] < 1 or kraus.shape[1:] != (dimension, dimension):
            raise ValueError('Kraus shape must be [J,d,d]')
        if kraus.dtype != site.dtype or kraus.device != site.device or not torch.isfinite(kraus).all():
            raise ValueError('invalid Kraus dtype/device/values')
        gram = torch.einsum('jzx,jzy->xy', kraus.conj(), kraus)
        identity = torch.eye(dimension, dtype=site.dtype, device=site.device)
        if not torch.allclose(gram, identity, atol=_tolerance(site), rtol=_tolerance(site)):
            raise ValueError('Kraus operators are not trace preserving')
        if site.shape[2] * kraus.shape[0] > max_purification:
            raise ValueError('purification growth exceeds explicit limit; truncation is unimplemented')
        self.log_normalizer()  # reject a zero input state
        updated = torch.einsum('jzx,axkc->azkjc', kraus, site)
        updated = updated.reshape(site.shape[0], dimension, -1, site.shape[-1])
        sites = list(self.sites)
        sites[index] = updated
        return LPSBelief(tuple(sites))

    def condition(self, likelihoods: tuple[torch.Tensor, ...],
                  outcomes: tuple[int, ...]) -> tuple['LPSBelief', torch.Tensor]:
        """M4 with local normalized likelihood tables [outcome, mode]."""
        if len(likelihoods) != len(self.sites) or len(outcomes) != len(self.sites):
            raise ValueError('one likelihood and outcome required per site')
        denominator = self.log_normalizer()
        weights = []
        for site, table, outcome in zip(self.sites, likelihoods, outcomes):
            if table.ndim != 2 or table.shape[0] < 1 or table.shape[1] != site.shape[1]:
                raise ValueError('likelihood table must have shape [R,d]')
            if table.is_complex() or table.device != site.device or not torch.isfinite(table).all() or (table < 0).any():
                raise ValueError('invalid likelihood table')
            if not torch.allclose(table.sum(0), torch.ones_like(table.sum(0)),
                                  atol=_tolerance(site), rtol=_tolerance(site)):
                raise ValueError('likelihoods must sum to one over observation outcomes')
            if not isinstance(outcome, int) or not 0 <= outcome < table.shape[0]:
                raise ValueError('outcome outside the observation alphabet')
            weights.append(table[outcome])
        log_probability = self._log_weight(tuple(weights)) - denominator
        if not torch.isfinite(log_probability):
            raise ValueError('zero-probability evidence; no silent smoothing')
        sites = tuple(site * weight.sqrt()[None, :, None, None]
                      for site, weight in zip(self.sites, weights))
        return LPSBelief(sites), log_probability.exp()

    def predict_adjacent(self, index: int, unitary: torch.Tensor, *,
                         max_bond: int, allow_truncation: bool = False,
                         max_local_entries: int = 65536) -> tuple['LPSBelief', dict]:
        """Apply a two-site unitary and split via SVD; truncation is explicit.

        Reported discarded weight is the local unfolded tensor's relative
        squared Frobenius residual. It is gauge dependent and is NOT an event
        probability error bound. Normalization is measured after the update.
        No canonicalization or purification-rank compression is performed.
        """
        if not 0 <= index < len(self.sites) - 1 or not isinstance(max_bond, int) or max_bond < 1:
            raise ValueError('invalid adjacent site index or bond cap')
        left, right = self.sites[index:index+2]
        a, x, k, _ = left.shape
        _, y, l, c = right.shape
        dimension = x * y
        if dimension > 64 or a*x*k*y*l*c > max_local_entries:
            raise ValueError('adjacent update exceeds its local allocation limit')
        if (unitary.shape != (dimension, dimension) or unitary.dtype != left.dtype
                or unitary.device != left.device or not torch.isfinite(unitary).all()):
            raise ValueError('invalid adjacent unitary shape/dtype/device/values')
        identity = torch.eye(dimension, dtype=left.dtype, device=left.device)
        if not torch.allclose(unitary.mH @ unitary, identity,
                              atol=_tolerance(left), rtol=_tolerance(left)):
            raise ValueError('adjacent gate must be unitary')
        rows, columns = a*x*k, y*l*c
        full_bond = min(rows, columns)
        retained_bond = min(max_bond, full_bond)
        if retained_bond < full_bond and not allow_truncation:
            raise ValueError('bond cap requires explicit truncation permission')
        previous_norm = self.log_normalizer()
        theta = torch.einsum('axkb,bylc,uvxy->aukvlc', left, right,
                             unitary.reshape(x, y, x, y))
        matrix = theta.reshape(rows, columns)
        u, singular, vh = torch.linalg.svd(matrix, full_matrices=False)
        discarded = singular[retained_bond:].square().sum() / singular.square().sum()
        # Keep the singular values on the left; factors are not globally canonical.
        new_left = (u[:, :retained_bond] * singular[:retained_bond]).reshape(a, x, k, retained_bond)
        new_right = vh[:retained_bond].reshape(retained_bond, y, l, c)
        sites = list(self.sites)
        sites[index:index+2] = [new_left, new_right]
        updated = LPSBelief(tuple(sites))
        updated_norm = updated.log_normalizer()
        report = {'full_svd_bond': full_bond, 'retained_bond': retained_bond,
                  'truncation_requested': allow_truncation,
                  'discarded_local_frobenius_fraction': float(discarded.detach()),
                  'log_normalizer_before': float(previous_norm.detach()),
                  'log_normalizer_after': float(updated_norm.detach()),
                  'local_tensor_entries': matrix.numel(),
                  'event_error_bound': None}
        return updated, report

    def dense_reference(self, max_entries: int = 4096,
                        max_dimension: int = 64) -> torch.Tensor:
        """Tiny oracle; guards precede any exponentially sized allocation."""
        dimension = prod(self.dimensions)
        purification = prod(site.shape[2] for site in self.sites)
        if dimension > max_dimension or dimension * purification > max_entries:
            raise ValueError('dense reference exceeds its explicit tiny-state limit')
        x = self.sites[0].squeeze(0)
        for site in self.sites[1:]:
            x = torch.tensordot(x, site, dims=([-1], [0]))
        x = x.squeeze(-1)
        n = len(self.sites)
        x = x.permute(*range(0, 2*n, 2), *range(1, 2*n, 2)).reshape(dimension, purification)
        norm = x.abs().square().sum()
        if not torch.isfinite(norm) or norm <= 0:
            raise ValueError('zero or nonfinite dense normalization')
        return (x @ x.mH) / norm
