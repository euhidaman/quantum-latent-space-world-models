import pytest
import torch
from qiwm_nibi.models import ARMS, make_model
from qiwm_nibi.train import initialize, batches, fit


@pytest.mark.parametrize("arm", ARMS)
@pytest.mark.parametrize("seed", [0, 1])
def test_calibration_and_short_cpu_training_path(arm, seed):
    # Public, deterministic synthetic fixture, not a user/Fir dataset.
    samples = torch.tensor([[0, 1], [1, 0]] * 32)
    config = {"steps": 3, "batch_size": 16, "learning_rate": 0.01, "eval_every": 1}
    row, state = fit(arm, samples, samples, seed, config, "cpu")
    assert row["status"] == "OK"
    assert row["steps"] == 3 and len(row["curve"]) == 3
    assert 0.008 <= row["tv_init_product"] <= 0.012
    assert all(torch.isfinite(v).all() for v in state.values())
    assert all(torch.isfinite(torch.tensor(v)) for v in row["development_nll"].values())
    assert abs(row["probability_sum"] - 1) <= 1e-12


def test_paired_batches_and_epoch_coverage():
    samples = torch.tensor([[i, i] for i in range(16)])
    a = list(batches(samples, 0, 4, 4))
    b = list(batches(samples, 0, 4, 4))
    assert all(torch.equal(x, y) for x, y in zip(a, b))
    assert sorted(torch.cat(a)[:, 0].tolist()) == list(range(16))


def test_input_rows_are_not_changed_by_training():
    samples = torch.tensor([[0, 1], [1, 0]] * 32)
    before = samples.clone()
    initialize(make_model("TT-2"), samples, 1)
    assert torch.equal(samples, before)
