"""Frozen visual-interface producer; no host predictions or future observations."""
import json
import os
import time
import numpy as np
import torch
import core
from runtime import main, ROOT, OUT, target, deadline, sha


def run():
    assert os.environ.get("CUBLAS_WORKSPACE_CONFIG") == ":4096:8"
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.cuda.reset_peak_memory_stats()
    cm, check = target()
    assert check["task"] in ("checks", "checks_profiled") and check["admission"]
    data = core.data(ROOT/"official_wall_source.py")
    ids = np.array([({"train": 0, "calibration": 1, "development": 2}[s], seed, e)
                    for s, seed, e in data["ids"]])
    train = ids[:, 0] == 0
    model, loading = core.load_encoder("cuda")
    before = core.digest(model)
    assert before == check["weight_sha256"]
    torch.cuda.synchronize()
    start = time.monotonic()
    features = core.encode(model, data["images"].reshape(-1, 3, 65, 65),
                           on_batch=deadline)
    torch.cuda.synchronize()
    encoder_seconds = time.monotonic()-start
    reference_file = next(x for x in check["created_files"]
                          if x["path"].endswith("/cpu_reference.npz"))
    with np.load(reference_file["path"], allow_pickle=False) as f:
        reference, indices = f["features"], f["indices"]
    np.testing.assert_allclose(features[indices], reference, atol=5e-4, rtol=5e-4)
    assert before == core.digest(model)
    archive = dict(ids=ids, states=data["states"], actions=data["actions"],
                   images=data["images"], features=features)
    labels = data["states"][train].reshape(-1, 2)
    train_rows = np.repeat(train, 9)
    observations = {"centroid": core.centroid(data["images"])}
    fits = {}
    for name, values in (("spatial", features.reshape(len(features), -1)),
                         ("pooled", features.mean(axis=1))):
        deadline()
        start = time.monotonic()
        fitted = core.fit_probe(values[train_rows], labels, "cuda")
        observations[name] = core.predict_probe(values, fitted).reshape(84, 9, 2)
        torch.cuda.synchronize()
        fits[name] = {k: fitted[k] for k in ("rank", "condition", "relative_residual")}
        fits[name]["seconds"] = time.monotonic()-start
        fits[name]["parameter_bytes"] = sum(
            fitted[k].nbytes for k in ("mu", "scale", "bias", "weight"))
        for k in ("mu", "scale", "bias", "alpha", "weight", "ridge"):
            archive[name+"_"+k] = fitted[k]
    delta = np.diff(data["states"][train], axis=1)
    actions = data["actions"][train]
    gain = float(np.sum(actions*delta)/np.sum(actions**2))
    archive["gain"] = np.array(gain)
    split_scores, summary = {}, {}
    for name, observed in observations.items():
        predicted = core.rollout(observed[:, 0], data["actions"], gain)
        archive[name+"_observed"] = observed
        archive[name+"_rollout"] = predicted
        # Independent auditor derives its own metrics; producer is explicit here.
        dev = ids[:, 0] == 2
        se = np.sum((observed[dev, 0]-data["states"][dev, 0])**2, -1)
        hse, pse = [], []
        for h in (1, 4, 8):
            hse.append(np.sum((predicted[dev, h-1]-data["states"][dev, h])**2, -1))
            pse.append(np.sum((observed[dev, 0]-data["states"][dev, h])**2, -1))
        hse, pse = np.stack(hse, -1), np.stack(pse, -1)
        rng = np.random.default_rng(77401)
        draws = rng.integers(0, 24, (10000, 24))
        seeds = {}
        for seed in (33041, 33043, 33047):
            selection = ids[dev, 1] == seed
            seeds[str(seed)] = dict(
                initial_rmse=float(np.sqrt(se[selection].mean())),
                h8_mse=float(hse[selection, -1].mean()),
                h8_persistence_mse=float(pse[selection, -1].mean()))
        summary[name] = dict(
            initial_rmse=float(np.sqrt(se.mean())),
            initial_bootstrap95=np.quantile(
                np.sqrt(se[draws].mean(1)), [.025, .975]).tolist(),
            all_frame_rmse=float(np.sqrt(np.sum(
                (observed[dev]-data["states"][dev])**2, -1).mean())),
            horizon_rmse=np.sqrt(hse.mean(0)).tolist(),
            persistence_horizon_rmse=np.sqrt(pse.mean(0)).tolist(),
            initial_squared_error=se.tolist(), horizon_squared_error=hse.tolist(),
            persistence_squared_error=pse.tolist(), seed_blocks=seeds)
        split_scores[name] = {
            split: dict(
                rmse=float(np.sqrt(np.sum(
                    (observed[ids[:, 0] == code]-data["states"][ids[:, 0] == code])**2,
                    axis=-1).mean())),
                residual_mean=(observed[ids[:, 0] == code]-
                               data["states"][ids[:, 0] == code]).mean(axis=(0, 1)).tolist())
            for split, code in (("train", 0), ("calibration", 1), ("development", 2))}
        residual = (observed[ids[:, 0] == 1]-data["states"][ids[:, 0] == 1]).reshape(-1, 2)
        split_scores[name]["calibration"]["residual_covariance"] = np.cov(residual.T).tolist()
    archive["oracle_initialized_rollout"] = core.rollout(
        data["states"][:, 0], data["actions"], gain)
    displacement_error = float(np.max(abs(
        archive["oracle_initialized_rollout"]-data["states"][:, 1:])))
    assert abs(gain-2) <= 1e-9 and displacement_error < 1e-9
    gate = (summary["centroid"]["initial_rmse"] <= .15 and
            all(x["initial_rmse"] <= 1.5 and x["h8_mse"] <= .75*x["h8_persistence_mse"]
                for x in summary["spatial"]["seed_blocks"].values()))
    start = time.monotonic()
    raw_array_bytes = sum(v.nbytes for v in archive.values())
    assert raw_array_bytes+1024**2 < 400*1024**2, "pre-write artifact bound"
    np.savez(OUT/"visual_interface.npz", **archive)
    assert (OUT/"visual_interface.npz").stat().st_size < 400*1024**2
    serialization = time.monotonic()-start
    return dict(loading=loading, weight_sha256=before,
                encoder_seconds=encoder_seconds,
                cpu_gpu_maxabs=float(np.max(abs(features[indices]-reference))),
                methods=data["methods"], fits=fits, gain=gain, metrics=summary,
                split_scores=split_scores, displacement_maxabs=displacement_error,
                usable_interface_gate=gate, independent_dev_trajectories=24,
                peak_cuda_bytes=torch.cuda.max_memory_allocated(),
                serialization_seconds=serialization,
                raw_array_bytes=raw_array_bytes,
                artifact=dict(path=str(OUT/"visual_interface.npz"),
                              bytes=(OUT/"visual_interface.npz").stat().st_size,
                              sha256=sha(OUT/"visual_interface.npz")),
                scope="Classical supervised perception/free-motion diagnostic; "
                      "no uncertainty, quantum mechanism or planning test")


if __name__ == "__main__":
    main(run)
