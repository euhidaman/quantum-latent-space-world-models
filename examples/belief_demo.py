"""Inspect an analytic two-slot fixture on CPU without training or downloads."""
import json

import torch

from qiwm_nibi.metrics import fixture_scores
from qiwm_nibi.models import anti_oracle, anti_target


def main():
    torch.set_num_threads(1)
    target = anti_target()
    rows = []
    for arm in ("PSCr-2-1", "TT-2"):
        model = anti_oracle(arm)
        probability = model.joint().detach()
        rows.append({
            "arm": arm,
            "parameters": model.n_real_params(),
            "probability_sum": float(probability.sum()),
            "p_0_1": float(probability[0, 1]),
            "p_1_0": float(probability[1, 0]),
            **fixture_scores(probability, target),
        })
    print(json.dumps({
        "purpose": "Analytic correctness fixture; not a learned-performance result",
        "models": rows,
    }, indent=2))


if __name__ == "__main__":
    main()
