"""Saved-weight NumPy recurrence audit; does not retrain or select checkpoints."""
import json
import os
import hashlib
from pathlib import Path
import numpy as np
import torch
import process as p
from fit import unpack, decisions, bootstrap, ARMS, SEEDS
from models import numpy_model, Compressor
from runtime import OUT, M, target, deadline, main, sha


def progress(event, **values):
    with (OUT/'completion_progress.jsonl').open('a') as f:
        f.write(json.dumps(dict(event=event, **values), allow_nan=False)+'\n')
        f.flush(); os.fsync(f.fileno())


def independent_filter(data, t, e, compressor=None):
    q = np.full((len(data["obs"]), 256), 1/256)
    history = np.empty((len(q), 25, 256))
    for j in range(25):
        if j:
            new = np.empty_like(q)
            for action in (-1, 0, 1):
                mask = data["actions"][:, j-1] == action
                new[mask] = q[mask]@t[action+1].T
            q = new
        for i in np.flatnonzero(data["mask"][:, j]):
            q[i] *= e[data["condition"][i], data["obs"][i, j]]
        q = np.maximum(q, 1e-12)
        q /= q.sum(-1, keepdims=True)
        if compressor:
            q = compressor(q)
        assert np.isfinite(q).all() and q.min() >= 0
        assert abs(q.sum(-1)-1).max() < 1e-10
        history[:, j] = q
    return history


def independent_scores(reference, owned, ci, queries):
    for condition in ci:
        # Explicit readout below uses each row's own supplied condition.
        assert 0 <= condition < 4
    pred = np.empty((len(ci), 21, 6, 17))
    truth = np.empty_like(pred)
    for i, condition in enumerate(ci):
        for k in range(6):
            pred[i, :, k] = owned[i, 4:]@queries[condition, k].T
            truth[i, :, k] = reference[i, 4:]@queries[condition, k].T
    pred = np.maximum(pred, 1e-12); pred /= pred.sum(-1, keepdims=True)
    truth = np.maximum(truth, 1e-12); truth /= truth.sum(-1, keepdims=True)
    kl = np.sum(truth*np.log(truth/pred), axis=-1)
    return pred, kl


def independent_evaluation(reference, owned, immediate, ci, queries):
    forecast, kl = independent_scores(reference, owned, ci, queries)
    result = dict(owned=owned, forecasts=forecast, kl=kl,
                  tv=np.linalg.norm(reference-owned, ord=1, axis=-1)/2,
                  hellinger2=np.linalg.norm(np.sqrt(reference)-np.sqrt(owned), axis=-1)**2/2)
    if immediate is not None:
        _, ikl = independent_scores(reference, immediate, ci, queries)
        result.update(immediate=immediate, immediate_kl=ikl,
                      immediate_tv=np.linalg.norm(reference-immediate, ord=1, axis=-1)/2,
                      immediate_hellinger2=np.linalg.norm(
                          np.sqrt(reference)-np.sqrt(immediate), axis=-1)**2/2)
    return result


def independent_decision(values, ci):
    flags = {}
    details = {}
    for baseline in ("A_H", "amplitude6", "E_P"):
        other = values[baseline]
        if other.ndim == 1:
            other = np.tile(other, (3, 1))
        pairs = []
        guard = True
        for condition in range(4):
            a = values["A_P"][:, ci == condition].mean(axis=1)
            b = other[:, ci == condition].mean(axis=1)
            pairs.append((a, b))
            guard &= a.mean() <= (1.25*b.mean() if b.mean() >= 1e-12 else 1.25e-12)
        a = np.stack([x[0] for x in pairs]).mean(0)
        b = np.stack([x[1] for x in pairs]).mean(0)
        flags[baseline] = bool(guard and np.all(a-b < 0)
                               and b.mean()-a.mean() >= max(.001, .1*b.mean()))
        details[baseline] = dict(candidate=float(a.mean()), comparator=float(b.mean()),
                                 improvement=float(b.mean()-a.mean()),
                                 seed_differences=(a-b).tolist(),
                                 condition_candidate=[float(x[0].mean()) for x in pairs],
                                 condition_comparator=[float(x[1].mean()) for x in pairs],
                                 safeguard=bool(guard), passed=flags[baseline])
    return dict(C1=flags["A_H"] and flags["amplitude6"], C2=all(flags.values()),
                comparisons=details)


def compare_nested(expected, observed, tolerance=1e-5):
    if isinstance(expected, dict):
        assert set(expected) == set(observed)
        for key in expected:
            compare_nested(expected[key], observed[key], tolerance)
    elif isinstance(expected, list):
        assert len(expected) == len(observed)
        for a, b in zip(expected, observed):
            compare_nested(a, b, tolerance)
    elif isinstance(expected, bool):
        assert expected == observed
    else:
        assert abs(expected-observed) <= tolerance


def array_check(key, value):
    assert np.isfinite(value).all(), key
    if key.startswith("batch_indices"):
        assert value.dtype == np.int64 and value.shape == (1000, 128)
    else:
        model_density = key.startswith(ARMS) and key.endswith(("_owned", "_immediate"))
        assert value.dtype == (np.float32 if model_density else np.float64), (key, value.dtype)
        if key.endswith(("_owned", "_immediate", "_forecasts")):
            assert value.min() >= 0 and np.max(abs(value.sum(-1)-1)) <= 1e-6, key


def work():
    torch.set_num_threads(1)
    dm, dr = target(M["diagnostic"])
    assert dr["job_id"] == "24718806" and dr["complete_model_count"] == 18 and dr["complete_route_count"] == 6
    tm, tr = target()
    producer = Path(tm["output_directory"])
    bound = tm["target"]["manifest"]
    cp = Path(bound["path"])
    assert cp.resolve() == cp and cp.is_relative_to(Path("/home/euhid/qiwm_nibi/research_revision/runs"))
    assert sha(cp) == bound["sha256"]
    checks_manifest = json.loads(cp.read_text())
    data_path = Path(checks_manifest["output_directory"])/"data.npz"
    assert data_path.resolve() == data_path and data_path.is_relative_to(Path("/scratch/euhid/qiwm_nibi/runs"))
    assert sha(data_path) == tr["data_sha256"]
    z = np.load(data_path, allow_pickle=False)
    saved = np.load(producer/"predictions.npz", allow_pickle=False)
    for key in saved.files:
        array_check(key, saved[key])
    expected_data = {"transition", "emission", "train_queries", "eval_queries"}
    expected_predictions = {f"batch_indices_{s}" for s in SEEDS}
    t, e = p.operators()
    for key, shape in (("transition", (3, 256, 256)), ("emission", (4, 17, 256)),
                       ("train_queries", (4, 4, 17, 256)),
                       ("eval_queries", (4, 6, 17, 256))):
        assert z[key].shape == shape and z[key].dtype == np.float64
        assert np.isfinite(z[key]).all() and z[key].min() >= 0
    assert np.array_equal(t, z["transition"]) and np.array_equal(e, z["emission"])
    for training, name in ((True, "train_queries"), (False, "eval_queries")):
        # Independent construction: propagate identity forward in time, then read out.
        ops = []
        for plan in p.plans(training):
            transition = np.eye(256)
            for action in plan:
                transition = t[action+1]@transition
            ops.append(e@transition)
        assert np.max(abs(np.stack(ops, 1)-z[name])) < 1e-12
    reference_max = 0
    for split in p.SPLITS:
        regenerated = p.generate(split)
        expected_data.update(split+"_"+k for k in regenerated)
        expected_data.add(split+"_reference")
        for k, v in regenerated.items():
            assert v.dtype == z[split+"_"+k].dtype and np.array_equal(v, z[split+"_"+k])
        reference = independent_filter(regenerated, t, e)
        assert z[split+"_reference"].dtype == np.float64
        assert z[split+"_reference"].shape == reference.shape
        assert np.isfinite(z[split+"_reference"]).all()
        reference_max = max(reference_max, float(abs(reference-z[split+"_reference"]).max()))
        assert reference_max < 1e-10
    assert set(z.files) == expected_data
    data = unpack(z, "development")
    reference = z["development_reference"]
    errors = {}
    numerical_failures = []
    values = {}
    for name, kind, degree in (("amplitude6", "amplitude", 3),
                               ("amplitude12", "amplitude", 6),
                               ("log6", "exponential", 3)):
        owned = independent_filter(data, t, e, lambda q:
            p.decode(p.project(q, kind, degree), kind, p.basis(256, degree)))
        result = independent_evaluation(reference, owned, None, data["condition"], z["eval_queries"])
        for k, value in result.items():
            key = name+"_"+k
            expected_predictions.add(key)
            assert value.shape == saved[key].shape
            error = float(abs(value-saved[key]).max())
            assert error < 1e-10, (key, error)
            errors[key] = error
        values[name] = result["kl"].mean((1, 2))
    uniform = independent_evaluation(reference, np.full_like(reference, 1/256), None,
                                     data["condition"], z["eval_queries"])
    for k, value in uniform.items():
        if k == "owned":
            continue
        key = "uniform_"+k
        expected_predictions.add(key)
        assert value.shape == saved[key].shape and value.dtype == saved[key].dtype
        assert np.max(abs(value-saved[key])) < 1e-10
    values["uniform"] = uniform["kl"].mean((1, 2))
    assert len(tr["models"]) == 9
    assert {(x["arm"], x["seed"]) for x in tr["models"]} == {(a, s) for a in ARMS for s in SEEDS}
    for seed in SEEDS:
        indices = np.random.default_rng(seed+90000).integers(0, 6400, (1000, 128))
        assert np.array_equal(indices, saved[f"batch_indices_{seed}"])
    for arm in ARMS:
        per_seed = []
        for seed in SEEDS:
            prefix = f"{arm}_{seed}"
            record = next(x for x in tr["models"] if (x["arm"], x["seed"]) == (arm, seed))
            assert record["batch_stream_sha256"] == hashlib.sha256(
                saved[f"batch_indices_{seed}"].tobytes()).hexdigest()
            assert [x["step"] for x in record["curve"]] == list(range(100, 1001, 100))
            assert all(np.isfinite([x["batch_loss"], x["calibration_loss"],
                                   x["gradient_norm"], x["elapsed_seconds"]]).all()
                       and x["gradient_norm"] >= 0 for x in record["curve"])
            assert all(x["elapsed_seconds"] < y["elapsed_seconds"]
                       for x, y in zip(record["curve"], record["curve"][1:]))
            assert record["final_checkpoint"] == prefix+"_step1000.pt"
            for stage, file in (("initial", prefix+"_initial.pt"),
                                ("final", prefix+"_step1000.pt")):
                state = torch.load(producer/file, map_location="cpu", weights_only=True)
                fresh = Compressor("exponential" if arm == "E_P" else "amplitude", seed).state_dict()
                assert set(state) == set(fresh)
                assert all(state[k].shape == fresh[k].shape and state[k].dtype == torch.float32
                           and torch.isfinite(state[k]).all() for k in state)
                count = sum(v.numel() for k, v in fresh.items() if k != "basis")
                assert record["parameters"] == count and record["parameter_bytes"] == 4*count
                assert record["logical_coefficient_bytes"] == 24
                assert record["actual_cached_recurrent_density_bytes"] == 1024
                if stage == "initial":
                    assert all(torch.equal(state[k], fresh[k]) for k in state)
                assert torch.equal(state["basis"], fresh["basis"])
                forward = numpy_model(state, "exponential" if arm == "E_P" else "amplitude")
                owned = independent_filter(data, t, e, forward)
                immediate = forward(reference.reshape(-1, 256)).reshape(reference.shape)
                result = independent_evaluation(reference, owned, immediate,
                                                data["condition"], z["eval_queries"])
                for k, value in result.items():
                    key = prefix+"_"+stage+"_"+k
                    expected_predictions.add(key)
                    assert value.shape == saved[key].shape
                    assert np.isfinite(value).all(), key
                    error = float(abs(value-saved[key]).max())
                    tolerance = 1e-5 if "kl" in k else 1e-4
                    if error > tolerance:
                        numerical_failures.append(dict(key=key, maximum=error, tolerance=tolerance,
                            exceeding_elements=int(np.sum(abs(value-saved[key])>tolerance))))
                    errors[key] = error
                    progress("numerical_array", key=key, maximum=error, tolerance=tolerance, passed=error<=tolerance)
                progress("model_replay_completed", model=prefix, stage=stage)
                if stage == "final":
                    per_seed.append(result["kl"].mean((1, 2)))
                deadline()
            # Every declared checkpoint is finite and has the same parameter schema.
            for step in range(100, 1001, 100):
                check = torch.load(producer/(prefix+f"_step{step}.pt"), map_location="cpu", weights_only=True)
                assert set(check) == set(state)
                assert all(v.shape == state[k].shape and v.dtype == torch.float32
                           and torch.isfinite(v).all() for k, v in check.items())
                assert torch.equal(check["basis"], fresh["basis"])
                progress("checkpoint_validated", file=prefix+f"_step{step}.pt")
        values[arm] = np.array(per_seed)
    verdict = independent_decision(values, data["condition"])
    compare_nested(verdict, tr["decisions"])
    for k, v in values.items():
        assert abs(v.mean()-tr["means"][k]) <= 1e-5
        expected_predictions.add("scores_"+k)
        # Verify stored summary arrays against the independently checked detailed KL arrays.
        reduced = (np.array([saved[f"{k}_{s}_final_kl"].mean((1, 2)) for s in SEEDS])
                   if k in ARMS else saved[k+"_kl"].mean((1, 2)))
        assert np.array_equal(saved["scores_"+k], reduced)
    assert set(saved.files) == expected_predictions
    expected_pt = {f"{a}_{s}_initial.pt" for a in ARMS for s in SEEDS}
    expected_pt.update(f"{a}_{s}_step{step}.pt" for a in ARMS for s in SEEDS
                       for step in range(100, 1001, 100))
    assert {x.name for x in producer.glob("*.pt")} == expected_pt
    # Recompute uncertainty from SAVED scores after separately verifying their arithmetic.
    sv = {k: saved["scores_"+k] for k in values}
    intervals = bootstrap(sv, data["condition"])
    assert intervals == tr["paired_trajectory_bootstrap95"]
    progress("all_checks_completed", numerical_failure_count=len(numerical_failures))
    target(); target(M["diagnostic"])
    return dict(scientific_validation_passed=not numerical_failures,
                all_original_checks_completed=True, numerical_failures=numerical_failures,
                checkpoint_count=len(expected_pt),
                reference_maxabs=reference_max, replay_errors=errors, decisions=verdict,
                means={k: float(v.mean()) for k, v in values.items()},
                paired_trajectory_bootstrap95=intervals,
                scope="Complete original audit with numerical failures retained; original exact-basis FP64 NumPy route, no fitting or criterion change",
                producer_manifest_sha256=sha(Path(M["target"]["manifest"]["path"])),
                data_sha256=sha(data_path))


if __name__ == "__main__":
    main(work)
