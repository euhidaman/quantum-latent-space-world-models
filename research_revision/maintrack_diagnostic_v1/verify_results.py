"""Read-only saved-tensor audit in a short CPU allocation; no model fitting."""
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import time
import traceback

import torch


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(1024 ** 2), b""):
            h.update(b)
    return h.hexdigest()


def same(a, b):
    if isinstance(a, dict):
        assert set(a) == set(b)
        for k in a:
            same(a[k], b[k])
    elif isinstance(a, list):
        assert len(a) == len(b)
        for x, y in zip(a, b):
            same(x, y)
    elif isinstance(a, float):
        assert math.isfinite(a) and math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-10), (a, b)
    else:
        assert a == b, (a, b)


def independently_reduce(pred, target, rows):
    assert set(pred) == set(target) == {"features", "proprio"}
    result = {"per_window": [], "per_trajectory": []}
    values = {}
    for key, label in (("features", "feature_mse"), ("proprio", "proprio_mse")):
        assert pred[key].shape == target[key].shape
        diff = pred[key].to(torch.float64) - target[key].to(torch.float64)
        # First dimensions are window and optional horizon.
        dims = (-1, -2) if key == "features" else (-1,)
        value = diff.square().mean(dims)
        if value.ndim == 1:
            value = value.unsqueeze(1)
        assert torch.isfinite(value).all()
        values[label] = value
        result[label] = value.mean(0).tolist()
    for i, row in enumerate(rows):
        result["per_window"].append({**row, **{k: v[i].tolist() for k, v in values.items()}})
    for ep in dict.fromkeys(r["episode"] for r in rows):
        indices = [i for i, row in enumerate(rows) if row["episode"] == ep]
        result["per_trajectory"].append({
            "episode": ep, "split": rows[indices[0]]["split"],
            **{k: v[indices].mean(0).tolist() for k, v in values.items()},
        })
    return result


def main():
    assert os.environ.get("SLURM_JOB_ID")
    torch.set_num_threads(1)
    run = Path(__file__).resolve().parent
    manifest = json.loads((run / "manifest.json").read_text())
    target = Path(manifest["audit_target"]["run"])
    output = Path(sys.argv[1])
    root = Path("/home/euhid/qiwm_nibi/research_revision")
    assert target.resolve() == target and target.is_relative_to(root / "runs")
    assert output.resolve() == output and output.is_relative_to(Path("/scratch/euhid/qiwm_nibi/runs"))
    bound = manifest["audit_target"]
    original = json.loads((target / "manifest.json").read_text())
    source = Path(original["output_directory"])
    assert source.resolve() == source and source.is_relative_to(Path("/scratch/euhid/qiwm_nibi/runs"))
    def guard(event, args):
        if event in ("socket.connect", "socket.getaddrinfo"):
            raise RuntimeError("network forbidden")
        if event == "open" and isinstance(args[0], (str, bytes)):
            path = Path(os.fsdecode(args[0])).resolve()
            if path.suffix in (".pt", ".pth", ".zip", ".safetensors", ".ckpt"):
                assert path.parent == source, str(path)
    sys.addaudithook(guard)
    result = {"status": "started", "job_id": os.environ["SLURM_JOB_ID"],
              "manifest_sha256": sha(run / "manifest.json"),
              "target_run": str(target), "checked_runs": []}
    start = time.monotonic()
    try:
        for name, expected in manifest["sha256"].items():
            assert sha(run / name) == expected
        for name, expected in original["sha256"].items():
            assert sha(target / name) == expected
        assert sha(target / "manifest.json") == bound["manifest_sha256"]
        assert sha(source / "report.json") == bound["report_sha256"]
        assert sha(source / "gates.json") == bound["gates_sha256"]
        report = json.loads((source / "report.json").read_text())
        assert report["status"] == "passed"
        ledger = json.loads((root / "pilot_budget.json").read_text())
        job = next(j for j in ledger["jobs"] if j["job_id"] == report["job_id"])
        assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED" and job["exit_code"] == "0:0"
        assert job["run_directory"] == str(target) and job["request"] == original["request"]
        allocation = json.loads((target / "allocation_check.json").read_text())
        assert allocation["status"] == "passed" and allocation["job_id"] == report["job_id"]
        assert allocation["manifest_sha256"] == bound["manifest_sha256"]
        cfg = json.loads((target / "config.json").read_text())
        expected = {(phase, arm, seed) for phase in ("h0", "tiny", "development")
                    for arm in (["orthogonal_h0"] if phase == "h0" else cfg["arms"])
                    for seed in cfg["seeds"]}
        assert len(report["runs"]) == 14 and {(x["phase"], x["arm"], x["seed"]) for x in report["runs"]} == expected
        names = {"data.pt"} | {f"{p}_{a}_{s}.pt" for p, a, s in expected}
        names |= {f"old_{a}_{s}_audit.pt" for a in ("purified", "orthogonal") for s in (17, 29, 43)}
        assert len(report["created_files"]) == len(names)
        assert {Path(x["path"]).name for x in report["created_files"]} == names
        for item in report["created_files"]:
            path = Path(item["path"])
            assert path.parent == source and path.resolve() == path and path.stat().st_uid == os.getuid()
            assert path.stat().st_size == item["bytes"] and sha(path) == item["sha256"]
        load = lambda name: torch.load(source / name, weights_only=True, map_location="cpu")
        data = load("data.pt")
        rows, inputs, targets = data["rows"], data["inputs"], data["targets"]
        dm = json.loads((target / "data_manifest.json").read_text())
        assert rows == [{"episode": ep, "start": t, "split": split}
                        for split in ("train", "validation") for ep in dm[split] for t in dm["window_starts"]]
        assert set(inputs) == {"initial_features", "initial_proprio", "actions"}
        train = [i for i, r in enumerate(rows) if r["split"] == "train"]
        dev = [i for i, r in enumerate(rows) if r["split"] == "validation"]
        tiny = [i for i, r in enumerate(rows) if r["episode"] == 0]
        assert len(train) == 36 and len(dev) == 12 and tiny == [0, 1, 2]
        initial = {"features": inputs["initial_features"], "proprio": inputs["initial_proprio"]}
        for split, ids in (("train", train), ("development", dev), ("tiny", tiny)):
            pred = {k: v[ids, None].expand_as(targets[k][ids]) for k, v in initial.items()}
            same(independently_reduce(pred, {k: v[ids] for k, v in targets.items()}, [rows[i] for i in ids]),
                 report["persistence"][split])
        for seed in cfg["seeds"]:
            generator = torch.Generator().manual_seed(cfg["stream_seed_offset"] + seed)
            batches = []
            while len(batches) < cfg["development_steps"]:
                permutation = torch.randperm(36, generator=generator).tolist()
                batches += [[train[i] for i in permutation[j:j + 3]] for j in range(0, 36, 3)]
            assert report["streams"][str(seed)] == batches[:cfg["development_steps"]]
        initial_pairs = {}
        for rec in report["runs"]:
            phase, arm, seed = rec["phase"], rec["arm"], rec["seed"]
            name = f"{phase}_{arm}_{seed}"
            ck = load(name + ".pt")
            ids = list(range(48)) if phase == "development" else tiny
            target_tensor = initial if phase == "h0" else targets
            labels = {k: v[ids] for k, v in target_tensor.items()}
            selected = [rows[i] for i in ids]
            assert ck["rows"] == selected and ck["config"] == cfg
            count = cfg[phase + "_steps"]
            assert ck["steps"] == len(rec["steps"]) == count
            assert [s["update"] for s in rec["steps"]] == list(range(1, count + 1))
            assert all(math.isfinite(v) for s in rec["steps"] for v in s.values())
            assert all(float(v["step"]) == count for v in ck["optimizer"]["state"].values())
            assert rec["strict_reload_bit_exact"] is True
            from latent_core import LatentCore
            from models import PatchGRU
            model = LatentCore("orthogonal") if phase == "h0" else PatchGRU(arm)
            for which, expected_digest in (("initial_model", rec["initial_sha256"]), ("model", rec["final_sha256"])):
                model.load_state_dict(ck[which], strict=True)
                h = hashlib.sha256()
                for key, parameter in model.named_parameters():
                    assert torch.isfinite(parameter).all()
                    h.update(key.encode())
                    h.update(parameter.detach().numpy().tobytes())
                assert h.hexdigest() == expected_digest
            del model
            same(independently_reduce(ck["initial_predictions"], labels, selected), rec["initial"])
            same(independently_reduce(ck["predictions"], labels, selected), rec["final"])
            if phase == "development":
                assert set(ck["variants"]) == {"physical_zero", "time_reversed"}
                for mode, predictions in ck["variants"].items():
                    same(independently_reduce(predictions, {k: v[dev] for k, v in targets.items()},
                                              [rows[i] for i in dev]), rec[mode])
                    if arm == "residual_blind":
                        assert all(torch.equal(predictions[k], ck["predictions"][k][dev]) for k in predictions)
            else:
                assert ck["variants"] == {}
            if phase != "h0":
                assert set(rec["last_action_max_delta"]) == {"features", "proprio"}
                pair_key = (phase, seed)
                if pair_key not in initial_pairs:
                    initial_pairs[pair_key] = ck["initial_model"]
                else:
                    assert set(initial_pairs[pair_key]) == set(ck["initial_model"])
                    assert all(torch.equal(v, ck["initial_model"][k]) for k, v in initial_pairs[pair_key].items())
                if arm == "residual_blind":
                    assert all(v == 0 for v in rec["last_action_max_delta"].values())
            same(json.loads((source / (name + ".json")).read_text()), rec)
            result["checked_runs"].append({"phase": phase, "arm": arm, "seed": seed, "steps": count})
            del ck
        assert sum(v["steps"] for v in result["checked_runs"]) == 13000
        assert len(report["old_core_audit"]) == 6
        assert {(v["arm"], v["seed"]) for v in report["old_core_audit"]} == {
            (a, s) for a in ("purified", "orthogonal") for s in (17, 29, 43)}
        for rec in report["old_core_audit"]:
            reference = next(x for x in original["old_checkpoints"]
                             if (x["arm"], x["seed"]) == (rec["arm"], rec["seed"]))
            for key, value in reference.items():
                assert rec[key] == value
            assert sha(reference["metrics_path"]) == reference["metrics_sha256"]
            prior = json.loads(Path(reference["metrics_path"]).read_text())["metrics"]["final_recorded"]["per_trajectory"]
            tensor = load(f"old_{rec['arm']}_{rec['seed']}_audit.pt")
            assert tensor["rows"] == rows and rec["weights_unchanged"] and rec["previous_metric_parity"]["passed"]
            largest_previous_difference = 0.0
            for split, ids in (("train", train), ("development", dev)):
                for key, label in (("h0", initial), ("future", targets)):
                    same(independently_reduce({k: v[ids] for k, v in tensor[key].items() if k in label},
                                              {k: v[ids] for k, v in label.items()}, [rows[i] for i in ids]),
                         rec[key][split])
                for key in ("features", "proprio"):
                    # Match the frozen producer's FP32 subtraction followed by FP64 reduction.
                    e0 = (tensor["h0"][key][ids] - initial[key][ids]).double()[:, None]
                    displacement = (tensor["future"][key][ids] - tensor["h0"][key][ids, None]).double()
                    true_displacement = (targets[key][ids] - initial[key][ids, None]).double()
                    ed = displacement - true_displacement
                    dimensions = tuple(i for i in range(e0.ndim) if i != 1)
                    a = e0.square().mean(dimensions)
                    b = ed.square().mean(dimensions)
                    c = (2 * e0 * ed).mean(dimensions)
                    total = (tensor["future"][key][ids].double() - targets[key][ids].double()).square().mean(dimensions)
                    torch.testing.assert_close(a + b + c, total, atol=3e-6, rtol=1e-5)
                    same({"initial_reconstruction": a.tolist(), "displacement": b.tolist(),
                          "cross_term": c.tolist(), "total": total.tolist()},
                         rec["decomposition"][split][key])
                for current in rec["future"][split]["per_trajectory"]:
                    previous = next(x for x in prior if x["episode"] == current["episode"])
                    for key in ("feature", "proprio"):
                        x = torch.tensor(current[key + "_mse"], dtype=torch.float64)
                        y = torch.tensor(previous[key + "_mse_by_horizon"], dtype=torch.float64)
                        torch.testing.assert_close(x, y, atol=3e-6, rtol=1e-5)
                        largest_previous_difference = max(largest_previous_difference, float((x - y).abs().max()))
            same(largest_previous_difference, rec["previous_metric_parity"]["max_absolute_difference"])
        # This reevaluates the prospective rule; independent arithmetic above verifies its inputs.
        from evaluate_gates import evaluate
        gates = json.loads((source / "gates.json").read_text())
        for k, v in evaluate(report, cfg).items():
            same(v, gates[k])
        result.update(status="passed", target_job=report["job_id"],
                      target_report_sha256=sha(source / "report.json"),
                      tensor_files_verified=len(names), gates=gates["gates"],
                      independent_metric_tolerance={"atol": 1e-10, "rtol": 1e-9},
                      decomposition_subtractions="FP32 before FP64 reduction, matching frozen producer",
                      decomposition_identity_tolerance={"atol": 3e-6, "rtol": 1e-5},
                      previous_metric_parity_tolerance={"atol": 3e-6, "rtol": 1e-5},
                      interpretation="Saved-tensor arithmetic/accounting verification, not independent model rerunning.")
    except Exception as error:
        result.update(status="failed", error=repr(error), traceback=traceback.format_exc())
        raise
    finally:
        result["elapsed_seconds"] = time.monotonic() - start
        with (output / "report.json").open("x") as f:
            json.dump(result, f, indent=2)
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
