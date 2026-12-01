"""Seven fixed affine-readout oracle bounds; CPU Slurm only, no fitting."""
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
        for block in iter(lambda: f.read(1024 ** 2), b""):
            h.update(block)
    return h.hexdigest()


def main():
    assert os.environ.get("SLURM_JOB_ID") and not torch.cuda.is_available()
    torch.set_num_threads(1)
    run = Path(__file__).resolve().parent
    manifest = json.loads((run / "manifest.json").read_text())
    out = Path(sys.argv[1])
    assert out.resolve() == out and out.is_relative_to(Path("/scratch/euhid/qiwm_nibi/runs"))
    target = Path(manifest["target"]["run"])
    assert target.resolve() == target and target.is_relative_to(Path("/home/euhid/qiwm_nibi/research_revision/runs"))
    original = json.loads((target / "manifest.json").read_text())
    source = Path(original["output_directory"])
    assert source.resolve() == source and source.is_relative_to(Path("/scratch/euhid/qiwm_nibi/runs"))
    data_path = source / "data.pt"
    def guard(event, args):
        if event in ("socket.connect", "socket.getaddrinfo"):
            raise RuntimeError("network forbidden")
        if event == "open" and isinstance(args[0], (str, bytes)):
            path = Path(os.fsdecode(args[0])).resolve()
            if path.suffix in (".pt", ".pth", ".safetensors", ".zip", ".ckpt"):
                assert path == data_path
    sys.addaudithook(guard)
    report = {"status": "started", "job_id": os.environ["SLURM_JOB_ID"],
              "manifest_sha256": sha(run / "manifest.json"), "cases": [],
              "training_updates": 0, "development_or_test_targets_analyzed": False,
              "numerical_scope": "FP64 oracle bounds for exact-arithmetic affine heads; no IEEE-exact impossibility certificate"}
    start = time.monotonic()
    try:
        for name, expected in manifest["sha256"].items():
            assert sha(run / name) == expected
        for name, expected in original["sha256"].items():
            assert sha(target / name) == expected
        for name, expected in manifest["target"]["sha256"].items():
            assert sha(source / name) == expected
        assert sha(target / "manifest.json") == manifest["target"]["manifest_sha256"]
        audit_path = Path(manifest["gate_reports"][0]["path"])
        assert audit_path.resolve() == audit_path and audit_path.is_relative_to(Path("/home/euhid/qiwm_nibi/research_revision/runs"))
        assert sha(audit_path) == manifest["gate_reports"][0]["sha256"]
        audit = json.loads(audit_path.read_text())
        assert audit["status"] == "passed" and audit["target_run"] == str(target)
        assert audit["target_report_sha256"] == manifest["target"]["sha256"]["report.json"]
        prior = json.loads((source / "report.json").read_text())
        data = torch.load(data_path, weights_only=True, map_location="cpu")
        ids = [i for i, row in enumerate(data["rows"]) if row["episode"] == 0]
        assert ids == [0, 1, 2]
        rows = [data["rows"][i] for i in ids]
        assert rows == [{"episode": 0, "start": t, "split": "train"} for t in (0, 15, 30)]
        initial = data["inputs"]["initial_features"][ids].double()
        future = data["targets"]["features"][ids].double()
        # All numerical analysis below is restricted to the selected train rows.
        del data
        report["rows"] = rows
        assert initial.shape == (3, 256, 384) and future.shape == (3, 3, 256, 384)
        delta = future - initial[:, None]
        persistence = delta.square().mean((0, 2, 3))
        torch.testing.assert_close(persistence, torch.tensor(prior["persistence"]["tiny"]["feature_mse"], dtype=torch.float64),
                                   rtol=1e-9, atol=1e-10)
        energy = float(initial.square().mean())
        assert math.isclose(energy, prior["h0_target_energy"]["features"], rel_tol=1e-9, abs_tol=1e-10)
        cases = []
        for mode, y in (("residual", delta), ("absolute", future)):
            for name, horizons in (("H1", [0]), ("H3", [2]), ("H1_H3_joint", [0, 2])):
                cases.append((mode, name, y[:, horizons].reshape(-1, 384), 32,
                              float(.1 * persistence[horizons].mean()), horizons))
        cases.append(("old_h0", "H0", initial.reshape(-1, 384), 64, .01 * energy, None))
        for mode, name, y, rank, threshold, horizons in cases:
            assert torch.isfinite(y).all()
            centered = y - y.mean(0, keepdim=True)
            before = time.monotonic()
            u, singular, vh = torch.linalg.svd(centered, full_matrices=False)
            seconds = time.monotonic() - before
            tail = float(singular[rank:].square().sum() / y.numel())
            reconstructed = (centered @ vh[:rank].T) @ vh[:rank]
            residual = float((centered - reconstructed).square().mean())
            assert math.isclose(tail, residual, rel_tol=1e-8, abs_tol=1e-10)
            torch.testing.assert_close(vh @ vh.T, torch.eye(vh.shape[0], dtype=torch.float64),
                                       atol=1e-10, rtol=1e-8)
            target_energy = float(y.square().mean())
            tolerance = 1e-9 * max(1.0, target_energy)
            gap = tail - threshold
            decision = ("above_threshold_exact_arithmetic" if gap > tolerance
                        else "below_threshold_not_a_learnability_certificate" if gap < -tolerance
                        else "numerically_inconclusive")
            records = [x for x in prior["runs"] if
                       (x["phase"] == "h0" if mode == "old_h0" else x["phase"] == "tiny" and x["arm"] == mode)]
            assert len(records) == 2 and {x["seed"] for x in records} == {17, 29}
            observed = {}
            for x in records:
                values = x["final"]["feature_mse"]
                mse = values[0] if horizons is None else sum(values[h] for h in horizons) / len(horizons)
                assert mse >= tail - 1e-6 * max(1.0, target_energy)
                observed[str(x["seed"])] = mse
            report["cases"].append({
                "mode": mode, "horizons": name, "rows": y.shape[0], "features": y.shape[1], "head_rank": rank,
                "target_mean_square": target_energy, "minimum_affine_rank_mse": tail,
                "projection_reconstruction_mse": residual, "frozen_threshold": threshold,
                "threshold_applies_to_frozen_gate": mode != "absolute",
                "bound_over_threshold": tail / threshold if threshold else None,
                "comparison_tolerance": tolerance, "decision": decision,
                "observed_mse_by_seed": observed, "singular_values": singular.tolist(), "svd_seconds": seconds,
            })
            del u, singular, vh, centered, reconstructed
        assert len(report["cases"]) == 7
        report.update(status="passed", data_sha256=sha(data_path),
                      target_report_sha256=sha(source / "report.json"),
                      source_weights_modified=False, all_original_competence_gates_unchanged=True)
    except Exception as error:
        report.update(status="failed", error=repr(error), traceback=traceback.format_exc())
        raise
    finally:
        report["elapsed_seconds"] = time.monotonic() - start
        with (out / "report.json").open("x") as f:
            json.dump(report, f, indent=2)
        print(json.dumps({k: v for k, v in report.items() if k != "cases"}), flush=True)


if __name__ == "__main__":
    main()
