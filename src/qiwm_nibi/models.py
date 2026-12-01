"""Two-site models only. Mathematical sources are indexed in SPECIFICATION.md.

PSC: specs/05_mathematical_formulation.md:41-42.
TT, IND, TABLE: specs/22_stage0_experiment_design.md:263-269.
No long-chain contraction, truncation, dynamics or image encoder is implemented.
"""
from __future__ import annotations

import torch
from torch import nn


def normalize(weights: torch.Tensor) -> torch.Tensor:
    if not torch.isfinite(weights).all() or (weights < 0).any():
        raise ValueError("nonfinite or negative probability weights")
    total = weights.sum()
    if not torch.isfinite(total) or total <= 0:
        raise ValueError("zero or nonfinite normalization; no silent reset")
    return weights / total


class TwoSlotModel(nn.Module):
    def log_prob(self, pairs: torch.Tensor) -> torch.Tensor:
        if pairs.ndim != 2 or pairs.shape[1] != 2 or pairs.dtype != torch.long:
            raise ValueError("pairs must have shape [n,2] and dtype torch.long")
        if (pairs < 0).any() or (pairs >= self.d).any():
            raise ValueError("label outside the declared local alphabet")
        # Exact zero stays -inf, as required by the written model contract.
        return self.joint()[pairs[:, 0], pairs[:, 1]].log()

    def n_real_params(self) -> int:
        return sum(p.numel() * (2 if p.is_complex() else 1) for p in self.parameters())


class PSC(TwoSlotModel):
    def __init__(self, d: int = 17, chi: int = 2, kappa: int = 1,
                 dtype: torch.dtype = torch.float64):
        super().__init__()
        self.d, self.chi, self.kappa = d, chi, kappa
        self.left = nn.Parameter(torch.zeros(d, kappa, chi, dtype=dtype))
        self.right = nn.Parameter(torch.zeros(chi, d, kappa, dtype=dtype))

    def purification(self) -> torch.Tensor:
        return torch.einsum("iar,rjb->ijab", self.left, self.right)

    def joint(self) -> torch.Tensor:
        return normalize(self.purification().abs().square().sum(dim=(2, 3)))

    def density(self) -> torch.Tensor:
        x = self.purification().reshape(self.d ** 2, self.kappa ** 2)
        norm = x.abs().square().sum()
        if not torch.isfinite(norm) or norm <= 0:
            raise ValueError("zero or nonfinite purification")
        return (x @ x.conj().T) / norm

    @torch.no_grad()
    def set_product(self, marginals: torch.Tensor) -> None:
        self.left.zero_(); self.right.zero_()
        self.left[:, 0, 0].copy_(marginals[0].sqrt())
        self.right[0, :, 0].copy_(marginals[1].sqrt())


class TT(TwoSlotModel):
    def __init__(self, d: int = 17, chi: int = 2):
        super().__init__()
        self.d, self.chi = d, chi
        self.left = nn.Parameter(torch.zeros(d, chi, dtype=torch.float64))
        self.right = nn.Parameter(torch.zeros(chi, d, dtype=torch.float64))

    def joint(self) -> torch.Tensor:
        return normalize(self.left.square() @ self.right.square())

    @torch.no_grad()
    def set_product(self, marginals: torch.Tensor) -> None:
        self.left.zero_(); self.right.zero_()
        self.left[:, 0].copy_(marginals[0].sqrt())
        self.right[0, :].copy_(marginals[1].sqrt())


class Independent(TwoSlotModel):
    def __init__(self, d: int = 17):
        super().__init__()
        self.d = d
        self.logits = nn.Parameter(torch.zeros(2, d - 1, dtype=torch.float64))

    def joint(self) -> torch.Tensor:
        zero = self.logits.new_zeros((2, 1))
        m = torch.cat((self.logits, zero), dim=1).softmax(dim=1)
        return m[0, :, None] * m[1, None, :]

    @torch.no_grad()
    def set_product(self, marginals: torch.Tensor) -> None:
        self.logits.copy_(marginals[:, :-1].log() - marginals[:, -1:].log())


class Table(TwoSlotModel):
    def __init__(self, d: int = 17):
        super().__init__()
        self.d = d
        self.logits = nn.Parameter(torch.zeros(d * d - 1, dtype=torch.float64))

    def joint(self) -> torch.Tensor:
        return torch.cat((self.logits, self.logits.new_zeros(1))).softmax(0).reshape(self.d, self.d)

    @torch.no_grad()
    def set_product(self, marginals: torch.Tensor) -> None:
        joint = torch.outer(marginals[0], marginals[1]).flatten()
        self.logits.copy_(joint[:-1].log() - joint[-1].log())


ARMS = ("PSCr-2-1", "TT-2", "IND", "TABLE")


def make_model(arm: str, d: int = 17) -> TwoSlotModel:
    constructors = {"PSCr-2-1": PSC, "TT-2": TT, "IND": Independent, "TABLE": Table}
    if arm not in constructors:
        raise ValueError(f"unsupported arm: {arm}")
    return constructors[arm](d=d)


def anti_target(d: int = 17) -> torch.Tensor:
    p = torch.zeros(d, d, dtype=torch.float64)
    p[0, 1] = p[1, 0] = 0.5
    return p


@torch.no_grad()
def anti_oracle(arm: str, d: int = 17) -> TwoSlotModel:
    """Analytic 0B construction, not a fitted or initialized learned model."""
    if arm not in ("PSCr-2-1", "TT-2"):
        raise ValueError("oracle construction is defined here only for the two chain models")
    model = make_model(arm, d)
    if isinstance(model, PSC):
        model.left[0, 0, 0] = model.left[1, 0, 1] = 0.5 ** 0.5
        model.right[0, 1, 0] = model.right[1, 0, 0] = 1
    else:
        model.left[0, 0] = model.left[1, 1] = 0.5 ** 0.5
        model.right[0, 1] = model.right[1, 0] = 1
    return model
