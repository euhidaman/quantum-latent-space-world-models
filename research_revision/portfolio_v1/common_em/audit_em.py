"""Independent row-wise replay and score reduction; CPU Slurm only."""
import hashlib
import json
import os
import resource
import time
from pathlib import Path
import numpy as np
import torch
from models import create
from audit import independent_oracle
from diagnose_parity import components

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def independent_predict(ops, initial, actions, outcomes, visible):
    b, t = actions.shape
    result = np.full((b, t, 4), np.nan)
    for row in range(b):
        state = initial.copy()
        for step in range(t):
            posterior = np.stack([ops[actions[row, step], y] @ state for y in range(4)])
            probabilities = np.array([v.sum() for v in posterior])
            result[row, step] = probabilities
            if visible[row, step]:
                y = outcomes[row, step]
                if probabilities[y] == 0:
                    break
                state = posterior[y] / probabilities[y]
            else:
                state = sum(posterior)
    return result


def assert_same(actual, expected):
    actual, expected = np.asarray(actual), np.asarray(expected)
    assert actual.shape == expected.shape and np.array_equal(np.isnan(actual), np.isnan(expected))
    assert not np.isinf(actual).any() and not np.isinf(expected).any()
    finite = np.isfinite(actual)
    error = float(np.max(abs(actual[finite]-expected[finite]), initial=0.))
    assert error < 1e-9
    return error


def independent_scores(p, truth, y):
    kl, nll, brier = [np.full(y.shape, np.nan) for _ in range(3)]
    defined = np.isfinite(p).all(-1)
    zero_oracle, zero_realized = np.zeros_like(defined), np.zeros_like(defined)
    for i, j in np.argwhere(defined):
        q, target = p[i, j], truth[i, j]
        assert (q >= 0).all() and abs(q.sum()-1) < 1e-9
        zero_oracle[i, j] = bool(((q == 0) & (target > 0)).any())
        zero_realized[i, j] = bool(q[y[i, j]] == 0)
        kl[i, j] = np.inf if zero_oracle[i, j] else sum(target*np.log(target/q))
        nll[i, j] = np.inf if zero_realized[i, j] else -np.log(q[y[i, j]])
        brier[i, j] = sum((q-np.eye(4)[y[i, j]])**2)
    return dict(kl=kl, nll=nll, brier=brier, defined=defined,
                zero_oracle_support=zero_oracle, zero_realized_support=zero_realized,
                primary=kl[:, 4:].mean(1))


def main():
    start = time.monotonic()
    root = Path(__file__).resolve().parent
    m = json.loads((root / "manifest.json").read_text())
    out = Path(m["output_directory"])
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    for f, h in m["sha256"].items():
        assert sha(root/f) == h
    for ref in m["references"].values():
        assert sha(ref["path"]) == ref["sha256"]
    target = m["target"]
    for name in ("manifest", "report", "allocation", "accounting"):
        assert sha(target[name]["path"]) == target[name]["sha256"]
    report = json.loads(Path(target["report"]["path"]).read_text())
    pm = json.loads(Path(target["manifest"]["path"]).read_text())
    assert report["status"] == "passed" and report["job_id"] == target["job_id"]
    assert report["manifest_sha256"] == target["manifest"]["sha256"]
    assert report["cuda_initialized"] is False and all(report["correctness"].values())
    allocation = json.loads(Path(target["allocation"]["path"]).read_text())
    assert allocation["status"] == "passed" and allocation["job_id"] == target["job_id"]
    assert allocation["manifest_sha256"] == target["manifest"]["sha256"]
    fields = json.loads(Path(target["accounting"]["path"]).read_text())["sacct_stdout"].strip().split("|")
    assert fields[0] == target["job_id"] and fields[1:3] == ["euhid", "rrg-lajoiepy_cpu"]
    assert fields[3] in ("cpubase_bycore_b1", "cpubackfill") and fields[4] == "COMPLETED"
    assert fields[6] == "1" and fields[8] == "0:0" and "gres/gpu" not in fields[7]
    source = Path(pm["output_directory"])
    assert source.resolve() == source and source.is_relative_to("/scratch/euhid/qiwm_nibi/runs")
    expected = {"dependencies.json"} | {f"seed{s}_{v}.npz" for s in (17, 29, 43)
                                      for v in ("initial", "step10", "step100", "final")}
    assert len(report["created_files"]) == 13
    assert {Path(v["path"]).name for v in report["created_files"]} == expected
    for f in report["created_files"]:
        p = Path(f["path"])
        assert p.resolve() == p and p.parent == source
        assert p.stat().st_size == f["bytes"] and sha(p) == f["sha256"]
    data = torch.load(m["references"]["data"]["path"], weights_only=True, map_location="cpu")
    dev, train = data["development"], data["train"]
    a, y, v = [dev[k].numpy() for k in ("actions", "outcomes", "visible")]
    truth = independent_oracle(a, y, v)
    np.testing.assert_allclose(truth, dev["oracle"].numpy(), atol=1e-9, rtol=0)
    assert len(report["arms"]) == 3 and {e["seed"] for e in report["arms"]} == {17, 29, 43}
    old = json.loads(Path(m["references"]["f8_report"]["path"]).read_text())
    oldarms = {e["seed"]: e for e in old["arms"]}
    results, paired, primary_values = [], [], []
    max_replay = max_metric = 0.
    for e in report["arms"]:
        seed = e["seed"]
        assert e["updates"] == 500 and len(e["losses"]) == 501
        assert len(e["step_seconds"]) == len(e["zero_total_columns"]) == 500
        assert all(type(x) is int and 0 <= x <= 24 for x in e["zero_total_columns"])
        assert np.isfinite(e["losses"]).all() and np.max(np.diff(e["losses"])) <= 1e-9
        assert np.isfinite(e["step_seconds"]).all() and min(e["step_seconds"]) > 0
        assert e["max_posterior_error"] < 1e-9
        assert len(e["posterior_errors"]) == 501 and np.isfinite(e["posterior_errors"]).all()
        assert min(e["posterior_errors"]) >= 0 and max(e["posterior_errors"]) < 1e-9
        assert max(e["posterior_errors"]) == e["max_posterior_error"]
        for label, step in (("initial", 0), ("step10", 10), ("step100", 100), ("final", 500)):
            with np.load(source/f"seed{seed}_{label}.npz", allow_pickle=False) as z:
                ops, mu = z["operators"], z["initial"]
                assert ops.shape == (3, 4, 8, 8) and mu.shape == (8,)
                assert ops.dtype == mu.dtype == np.float64
                assert np.isfinite(ops).all() and np.isfinite(mu).all()
                assert (ops >= 0).all() and (mu >= 0).all()
                assert np.max(abs(ops.sum((1, 2))-1)) < 1e-9 and abs(mu.sum()-1) < 1e-9
                ta, ty = [train[k].numpy() for k in ("actions", "outcomes")]
                tp = independent_predict(ops, mu, ta, ty, np.ones_like(ta, dtype=bool))
                observed = np.take_along_axis(tp, ty[..., None], -1)[..., 0]
                assert (observed > 0).all() and np.isfinite(observed).all()
                loss = float(-np.log(observed).mean())
                assert abs(loss-e["losses"][step]) < 1e-9
                if label == "initial":
                    original = torch.load(m["references"][f"initial_{seed}"]["path"],
                                          weights_only=True, map_location="cpu")["model"]
                    model = create("classical8")
                    model.load_state_dict(original)
                    with torch.no_grad():
                        assert np.array_equal(model.operators().numpy(), ops)
                        assert np.array_equal(model.initial_state(1)[0].numpy(), mu)
                if label == "final":
                    p = z["predictions"].copy()
                    np.testing.assert_allclose(z["train_log_likelihood"], np.log(observed).sum(1),
                                               atol=1e-9, rtol=0)
            if label in ("initial", "final"):
                ma = np.ones((2, 24), dtype=int)
                my = np.zeros_like(ma)
                my[1, 0] = 1
                mv = np.zeros_like(ma, dtype=bool)
                mv[:, 0] = True
                mp = independent_predict(ops, mu, ma, my, mv)
                tv = abs(mp[0]-mp[1]).sum(-1)/2
                expected_tv = np.array([np.nan if x is None else x
                                       for x in e[label+"_memory"]["per_horizon_tv"]])
                assert_same(tv, expected_tv)
                total = float(tv.sum()) if np.isfinite(tv).all() else None
                assert total is None and e[label+"_memory"]["sum_tv"] is None or (
                    total is not None and abs(total-e[label+"_memory"]["sum_tv"]) < 1e-9)
        checkpoint = Path(e["checkpoint"]["path"])
        assert checkpoint == source/f"seed{seed}_final.npz" and sha(checkpoint) == e["checkpoint"]["sha256"]
        replay = independent_predict(ops, mu, a, y, v)
        max_replay = max(max_replay, assert_same(replay, p))
        model = create("classical8")
        with torch.no_grad(), np.errstate(divide="ignore"):
            model.raw.copy_(torch.from_numpy(np.log(ops)))
            model.initial.copy_(torch.from_numpy(np.log(mu)))
            original_replay = model(*[dev[k] for k in ("actions", "outcomes", "visible")]).numpy()
        max_replay = max(max_replay, assert_same(original_replay, p))
        changed = y.copy()
        changed[:, 8:16] = (changed[:, 8:16]+1) % 4
        assert_same(independent_predict(ops, mu, a, changed, v), p)
        changed = y.copy()
        changed[:, 18:] = (changed[:, 18:]+1) % 4
        assert_same(independent_predict(ops, mu, a, changed, v)[:, :19], p[:, :19])
        neutral = independent_predict(ops, mu, np.ones_like(a), y, v)
        action_tv = float(abs(neutral-p).sum(-1).mean()/2) if np.isfinite(neutral).all() and np.isfinite(p).all() else None
        assert action_tv is None and e["action_neutral_tv"] is None or (
            action_tv is not None and abs(action_tv-e["action_neutral_tv"]) < 1e-9)
        z = independent_scores(p, truth, y)
        for key in ("defined", "zero_oracle_support", "zero_realized_support"):
            assert np.array_equal(z[key], e["metrics"][key])
        for flag, key in ((~z["defined"], "undefined_indices"),
                          (z["zero_oracle_support"], "zero_oracle_indices"),
                          (z["zero_realized_support"], "zero_realized_indices")):
            assert np.argwhere(flag).tolist() == e["metrics"][key]
        for key in ("kl", "nll", "brier"):
            arr = np.array(e["metrics"][key], dtype=float)
            expected = np.where(np.isfinite(z[key]), z[key], np.nan)
            max_metric = max(max_metric, assert_same(arr, expected))
        finite = np.isfinite(z["primary"]).all()
        value = float(z["primary"].mean()) if finite else None
        assert value is None and e["metrics"]["primary_kl"] is None or (
            value is not None and abs(value-e["metrics"]["primary_kl"]) < 1e-9)
        primary_values.append(value)
        assert_same(np.array(e["metrics"]["primary_per_trajectory"], dtype=float),
                    np.where(np.isfinite(z["primary"]), z["primary"], np.nan))
        assert e["metrics"]["support_reason"] == (None if finite else
            "infinite_KL_or_undefined_prefix; no_floor_or_row_removal")
        for key, array in (("kl_missing", z["kl"][:, 8:16]),
                           ("kl_return", z["kl"][:, 16]),
                           ("nll_all", z["nll"]), ("brier_all", z["brier"])):
            reduced = float(array.mean()) if np.isfinite(array).all() else None
            actual = e["metrics"][key]
            assert reduced is None and actual is None or (
                reduced is not None and actual is not None and abs(reduced-actual) < 1e-9)
        if np.isfinite(p).all() and (p > 0).all():
            parts, residual = components(truth, p, audit=True)
            assert residual < 1e-12 and e["maximum_chain_residual"] < 1e-12
            for key in parts:
                assert_same(parts[key], e["parity_components"][key])
        else:
            assert e["parity_components"] is None and e["maximum_chain_residual"] is None
        diff = z["primary"]-np.array(oldarms[seed]["metrics"]["primary_per_trajectory"])
        paired.append(diff)
        results.append(dict(seed=seed, primary_kl=value,
                            primary_per_trajectory=e["metrics"]["primary_per_trajectory"],
                            support_reason=e["metrics"]["support_reason"],
                            final_train_nll=e["losses"][-1],
                            mean_step_seconds=float(np.mean(e["step_seconds"]))))
    uniform = float((truth*np.log(truth/.25)).sum(-1)[:, 4:].mean())
    finite = all(x is not None for x in primary_values)
    competent = bool(finite and np.median(primary_values) <= .1 and
                     np.median(primary_values) <= .75*uniform and max(primary_values) < uniform)
    differences = np.stack(paired)
    contrast = None
    if np.isfinite(differences).all():
        trajectory = differences.mean(0)
        boot = np.random.default_rng(81009).integers(0, 128, (500, 128))
        contrast = dict(mean=float(differences.mean()), seed_means=differences.mean(1).tolist(),
                        seed_sd=float(differences.mean(1).std(ddof=1)),
                        conditional_trajectory_bootstrap95=np.quantile(
                            trajectory[boot].mean(1), [.025, .975]).tolist(),
                        per_trajectory_seed_mean=trajectory.tolist())
    result = dict(status="passed", job_id=os.environ["SLURM_JOB_ID"],
                  manifest_sha256=sha(root/"manifest.json"), arms=results,
                  max_replay_abs=max_replay, max_independent_metric_abs=max_metric,
                  classical_competence=competent,
                  uniform_primary_kl=uniform, paired=contrast,
                  elapsed_seconds=time.monotonic()-start,
                  max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    (out/"report.json").write_text(json.dumps(result, indent=2, allow_nan=False))
    print(json.dumps({k: result[k] for k in ("status", "classical_competence",
                                             "arms")}))


if __name__ == "__main__":
    main()
