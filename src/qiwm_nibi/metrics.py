"""Written probability scores; no inferred empirical forbidden support.

Sources: design 22:183-190 and protocol 08:46. Fixture-only scores require
an explicit analytic target; generic user samples never define that target.
"""
import torch

EPSILONS = (1e-6, 1e-4, 1e-8)


def nll(joint: torch.Tensor, pairs: torch.Tensor, epsilon: float) -> torch.Tensor:
    if epsilon not in EPSILONS:
        raise ValueError("use one of the three documented evaluation floors")
    p = joint[pairs[:, 0], pairs[:, 1]]
    return -((1 - epsilon) * p + epsilon / joint.numel()).log().mean()


def fixture_scores(joint: torch.Tensor, target: torch.Tensor) -> dict:
    support = target > 0
    tv = 0.5 * (joint - target).abs().sum()
    forbidden = 1 - joint[support].sum()
    return {"tv": tv.item(), "forbidden_mass": forbidden.item(),
            "coverage_0.1": (joint[support] >= 0.1 * target[support]).double().mean().item()}


def doorway_decision(joint: torch.Tensor) -> dict:
    # Only the fixed binary 0B fixture uses these toy costs, never a real dataset.
    labels = torch.arange(joint.shape[0], device=joint.device)
    event = (labels[:, None] == 1) | (labels[None, :] == 1)
    risk = joint[event].sum().item()
    shortcut_loss = 4.0 * risk
    return {"collision_probability": risk, "shortcut_loss": shortcut_loss,
            "detour_loss": 3.5, "decision": "DETOUR" if shortcut_loss > 3.5 else "SHORTCUT"}
