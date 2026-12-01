"""Saved-output visual-interface audit with independent NumPy physics/probes."""
import time
import numpy as np
import torch
import audit_math
from runtime import main, OUT, target, deadline, sha


def close(x, y):
    if isinstance(x, dict):
        assert x.keys() == y.keys()
        for key in x:
            close(x[key], y[key])
    else:
        np.testing.assert_allclose(x, y, rtol=1e-8, atol=1e-8)


def run():
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    manifest, report = target()
    assert report["task"] == "produce"
    artifact = report["artifact"]
    from pathlib import Path
    assert Path(artifact["path"]).stat().st_size == artifact["bytes"] < 400*1024**2
    assert sha(artifact["path"]) == artifact["sha256"]
    with np.load(artifact["path"], allow_pickle=False) as f:
        data = {k: f[k] for k in f.files}
    expected = {"ids", "states", "actions", "images", "features", "gain",
                "oracle_initialized_rollout"}
    expected |= {a+"_"+s for a in ("spatial", "pooled")
                 for s in ("mu", "scale", "bias", "alpha", "weight", "ridge")}
    expected |= {a+"_"+s for a in ("spatial", "pooled", "centroid")
                 for s in ("observed", "rollout")}
    assert set(data) == expected
    assert data["images"].shape == (84, 9, 3, 65, 65)
    assert data["images"].dtype == np.uint8
    assert data["features"].shape == (756, 256, 384)
    assert data["features"].dtype == np.float32
    assert data["states"].shape == (84, 9, 2)
    assert data["actions"].shape == (84, 8, 2)
    assert data["states"].dtype == data["actions"].dtype == np.float64
    assert data["ids"].shape == (84, 3) and data["ids"].dtype == np.int64
    schema = {"gain": (), "oracle_initialized_rollout": (84, 8, 2)}
    for arm, dimension in (("spatial", 98304), ("pooled", 384)):
        for key, shape in dict(mu=(dimension,), scale=(), bias=(2,),
                               alpha=(432, 2), weight=(dimension, 2), ridge=()).items():
            schema[arm+"_"+key] = shape
    for arm in ("spatial", "pooled", "centroid"):
        schema[arm+"_observed"] = (84, 9, 2)
        schema[arm+"_rollout"] = (84, 8, 2)
    for key, shape in schema.items():
        assert data[key].shape == shape and data[key].dtype == np.float64
    for arm in ("spatial", "pooled"):
        assert data[arm+"_scale"] > 1e-12 and data[arm+"_ridge"] > 0
    assert all(np.isfinite(x).all() for x in data.values())
    assert sum(x.nbytes for x in data.values()) == report["raw_array_bytes"]
    ids, states, actions = audit_math.generate()
    assert np.array_equal(ids, data["ids"]) and np.array_equal(actions, data["actions"])
    assert np.max(abs(states-data["states"])) < 1e-12
    worst_render = 0
    for row in range(84):
        deadline()
        for frame in range(9):
            rebuilt = audit_math.render(states[row, frame])
            worst_render = max(worst_render, int(np.max(abs(
                rebuilt.astype(int)-data["images"][row, frame].astype(int)))))
    assert worst_render <= 1
    train = ids[:, 0] == 0
    difference = states[train, 1:]-states[train, :-1]
    gain = float(np.einsum("nti,nti->", actions[train], difference)/
                 np.einsum("nti,nti->", actions[train], actions[train]))
    assert abs(gain-2) <= 1e-9
    close(gain, data["gain"])
    close(gain, report["gain"])
    raw = data["images"].astype(np.float64)
    weights = np.clip(raw[:, :, 0]-.5*(raw[:, :, 1]+raw[:, :, 2]), 0, None)
    mass = weights.sum(axis=(2, 3))
    yy, xx = np.indices((65, 65))
    observations = {"centroid": np.stack((
        np.einsum("ntij,ij->nt", weights, xx)/mass,
        np.einsum("ntij,ij->nt", weights, yy)/mass), -1)}
    probe_errors = {}
    for arm, feature in (
        ("spatial", data["features"].reshape(756, -1)),
        ("pooled", np.mean(data["features"], axis=1)),
    ):
        deadline()
        predicted, diagnostics, fitted = audit_math.probe(
            feature[np.repeat(train, 9)], states[train].reshape(-1, 2), feature)
        assert diagnostics["relative_residual"] < 1e-8
        close(diagnostics, {k: report["fits"][arm][k] for k in diagnostics})
        for name, value in fitted.items():
            close(value, data[arm+"_"+name])
        observations[arm] = predicted.reshape(84, 9, 2)
        probe_errors[arm] = float(np.max(abs(
            observations[arm]-data[arm+"_observed"])))
    metrics = {}
    for arm, observed in observations.items():
        close(observed, data[arm+"_observed"])
        # Explicit time summation, independent of producer rollout helper.
        predicted = np.stack([
            observed[:, 0]+gain*np.sum(actions[:, :h], axis=1)
            for h in range(1, 9)], axis=1)
        close(predicted, data[arm+"_rollout"])
        metrics[arm] = audit_math.metrics(ids, states, observed, predicted)
        close(metrics[arm], report["metrics"][arm])
        for split, code in (("train", 0), ("calibration", 1), ("development", 2)):
            residual = observed[ids[:, 0] == code]-states[ids[:, 0] == code]
            expected_split = dict(
                rmse=float(np.sqrt(np.mean(np.sum(residual**2, -1)))),
                residual_mean=residual.mean(axis=(0, 1)).tolist())
            if code == 1:
                flattened = residual.reshape(-1, 2)
                centered = flattened-flattened.mean(0)
                expected_split["residual_covariance"] = (
                    centered.T@centered/(len(flattened)-1)).tolist()
            close(expected_split, report["split_scores"][arm][split])
    oracle = np.stack([states[:, 0]+gain*actions[:, :h].sum(1)
                       for h in range(1, 9)], axis=1)
    close(oracle, data["oracle_initialized_rollout"])
    assert np.max(abs(oracle-states[:, 1:])) < 1e-9
    gate = (metrics["centroid"]["initial_rmse"] <= .15 and
            all(s["initial_rmse"] <= 1.5 and s["h8_mse"] <= .75*s["h8_persistence_mse"]
                for s in metrics["spatial"]["seed_blocks"].values()))
    assert bool(gate) == report["usable_interface_gate"]
    # Same pinned encoder, four CPU spot checks; not an independent full encoder.
    import core
    model, loading = core.load_encoder("cpu")
    assert core.digest(model) == report["weight_sha256"]
    indices = np.array([0, 48*9, 60*9, 83*9])
    reference = core.encode(
        model, data["images"].reshape(-1, 3, 65, 65)[indices], batch=1,
        on_batch=deadline)
    np.testing.assert_allclose(reference, data["features"][indices],
                               atol=5e-4, rtol=5e-4)
    assert core.digest(model) == report["weight_sha256"]
    return dict(independent_render_max_uint8=worst_render,
                probe_replay_maxabs=probe_errors,
                encoder_spotcheck_indices=indices.tolist(),
                encoder_spotcheck_maxabs=float(np.max(
                    abs(reference-data["features"][indices]))),
                gain=gain, metrics=metrics, usable_interface_gate=bool(gate),
                independent_dev_trajectories=24,
                scope="Independent saved-data/physics/probe/metric replay; four "
                      "same-pinned-encoder CPU spot checks; no quantum test")


if __name__ == "__main__":
    main(run)
