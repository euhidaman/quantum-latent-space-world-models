"""Saved-output NumPy audit. No fitting or oracle/development scoring."""
import hashlib
import json
import os
import resource
import time
from pathlib import Path
import numpy as np
import torch
from independent import operators, initial, forward, hankel, coarse, realified
from common_models import Common
from approved_routing import validate_actual_route

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return torch.load(p, weights_only=True, map_location="cpu")


def main():
    start = time.monotonic()
    root = Path(__file__).resolve().parent
    m = json.loads((root/"manifest.json").read_text())
    out = Path(m["output_directory"])
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    for f, h in m["sha256"].items():
        assert sha(root/f) == h
    for ref in m["references"].values():
        assert sha(ref["path"]) == ref["sha256"]
    for label in ("manifest", "report", "allocation", "accounting"):
        assert sha(m["target"][label]["path"]) == m["target"][label]["sha256"]
    report = json.loads(Path(m["target"]["report"]["path"]).read_text())
    pm = json.loads(Path(m["target"]["manifest"]["path"]).read_text())
    allocation = json.loads(Path(m["target"]["allocation"]["path"]).read_text())
    assert report["status"] == "passed" and not report["cuda_initialized"]
    assert report["job_id"] == m["target"]["job_id"] == allocation["job_id"]
    assert report["manifest_sha256"] == allocation["manifest_sha256"] == m["target"]["manifest"]["sha256"]
    assert allocation["status"] == "passed"
    row = json.loads(Path(m["target"]["accounting"]["path"]).read_text())[
        "sacct_stdout"].strip().split("|")
    assert row[0] == report["job_id"] and row[1] == "euhid"
    validate_actual_route(row[2], pm["request"]["partition"], row[3])
    assert row[4] == "COMPLETED" and row[6] == "1" and row[8] == "0:0"
    assert "gres/gpu" not in row[7]
    source = Path(pm["output_directory"])
    assert source.resolve() == source and source.is_relative_to("/scratch/euhid/qiwm_nibi/runs")
    expected = {"dependencies.json"} | {f"{k}_{s}_{when}.pt"
              for k in ("complex4", "real6", "classical8") for s in (17, 29, 43)
              for when in ("initial", "final")}
    assert len(report["created_files"]) == 19
    assert {Path(f["path"]).name for f in report["created_files"]} == expected
    for f in report["created_files"]:
        p = Path(f["path"])
        assert p.resolve() == p and p.parent == source
        assert sha(p) == f["sha256"] and p.stat().st_size == f["bytes"]
    assert len(report["arms"]) == 9
    assert {(e["kind"], e["seed"]) for e in report["arms"]} == {
        (k, s) for k in ("complex4", "real6", "classical8") for s in (17, 29, 43)}
    data = load(m["references"]["data"]["path"])
    a, y, v = [data["train"][k][:32].numpy() for k in ("actions", "outcomes", "visible")]
    full = np.ones_like(v, dtype=bool)
    arms, max_replay = [], 0.
    for e in report["arms"]:
        if time.monotonic()-start > 50:
            raise RuntimeError("F10 audit50s stop")
        kind, seed = e["kind"], e["seed"]
        density = kind != "classical8"
        saved0, saved1 = [load(source/f"{kind}_{seed}_{t}.pt") for t in ("initial", "final")]
        regenerated = Common(kind, seed).state_dict()
        assert regenerated.keys() == saved0["model"].keys()
        assert all(torch.equal(z, saved0["model"][k]) for k, z in regenerated.items())
        raw, init = [saved0["model"][k].numpy() for k in ("raw", "initial")]
        d = saved0["direction"].numpy()
        assert abs(np.linalg.norm(d)-1) < 1e-12
        torch.manual_seed(seed+900000)
        target_direction = torch.randn_like(saved0["model"]["raw"])
        target_direction /= torch.linalg.vector_norm(target_direction)
        assert torch.equal(target_direction, saved0["direction"])
        for mask in (v, full):
            p = forward(raw, init, density, a, y, mask)
            assert np.max(abs(p-coarse(y, mask))) < 1e-10
        initial_nll = float(-np.log(np.take_along_axis(p, y[..., None], -1)).mean())
        assert abs(initial_nll-e["losses"][0]) < 1e-10
        if kind == "complex4":
            assert np.max(abs(realified(raw, init, a, y, v)-
                              forward(raw, init, True, a, y, v))) < 1e-10
        h = hankel(raw, init, density)
        np.testing.assert_allclose(h, saved0["hankel"].numpy(), atol=1e-12, rtol=0)
        u, singular, vh = np.linalg.svd(h)
        assert singular[1]/singular[0] > 1e-6 and singular[2]/singular[0] <= 1e-10
        # Full-dimensional null projectors, independent of producer's reduced bases.
        left, right = np.eye(16)-u[:, :2]@u[:, :2].T, np.eye(16)-vh[:2].T@vh[:2]
        projected = []
        for i, eps in enumerate((1e-4, 5e-5)):
            plus, minus = hankel(raw+eps*d, init, density), hankel(raw-eps*d, init, density)
            oldeps, oldplus, oldminus = saved0["plusminus"][i]
            assert oldeps == eps
            np.testing.assert_allclose(plus, oldplus.numpy(), atol=1e-12, rtol=0)
            np.testing.assert_allclose(minus, oldminus.numpy(), atol=1e-12, rtol=0)
            projected.append(left@((plus-minus)/(2*eps))@right)
        norms = [float(np.linalg.norm(x)) for x in projected]
        error = float(np.linalg.norm(projected[0]-projected[1]))
        escape = min(norms) > 1e-8 and error <= 1e-8+1e-3*norms[1]
        np.testing.assert_allclose(norms, e["derivative"]["projected_norms"], atol=1e-10, rtol=0)
        assert abs(error-e["derivative"]["derivative_agreement_error"]) < 1e-10
        assert escape == e["derivative"]["first_order_escape"]
        loss_pm = []
        for eps in (1e-5, -1e-5):
            p = forward(raw+eps*d, init, density, a, y, full)
            loss_pm.append(float(-np.log(np.take_along_axis(p, y[..., None], -1)).mean()))
        gradient = (loss_pm[0]-loss_pm[1])/(2e-5)
        assert abs(gradient-e["numerical_directional_gradient"]) < 1e-8
        # Analytic gradient is producer autograd evidence, checked against this independent difference.
        assert abs(gradient-e["analytic_directional_gradient"]) <= 1e-7+1e-4*abs(gradient)
        for key in ("losses", "gradient_norms", "all_step_seconds"):
            assert len(e[key]) == 25 and np.isfinite(e[key]).all()
        assert min(e["all_step_seconds"]) > 0 and min(e["gradient_norms"]) > 0
        assert abs(np.mean(e["all_step_seconds"][5:])-e["mean_step_seconds"]) < 1e-12
        assert len(saved1["optimizer"]["state"]) == 2
        for state in saved1["optimizer"]["state"].values():
            assert int(state["step"]) == 25
            assert all(torch.isfinite(z).all() for z in state.values() if torch.is_tensor(z))
        for group in saved1["optimizer"]["param_groups"]:
            assert group["lr"] == .003 and tuple(group["betas"]) == (.9, .999)
            assert group["eps"] == 1e-8 and group["weight_decay"] == 0 and not group["amsgrad"]
        raw1, init1 = [saved1["model"][k].numpy() for k in ("raw", "initial")]
        for name, mask in (("predictions", v), ("full_predictions", full)):
            p = forward(raw1, init1, density, a, y, mask)
            diff = float(np.max(abs(p-saved1[name].numpy())))
            assert diff < 1e-10
            max_replay = max(max_replay, diff)
        changed = y.copy()
        changed[:, 8:16] = (changed[:, 8:16]+1) % 4
        p = forward(raw1, init1, density, a, y, v)
        assert np.array_equal(p, forward(raw1, init1, density, a, changed, v))
        changed = y.copy()
        changed[:, 18:] = (changed[:, 18:]+1) % 4
        assert np.array_equal(p[:, :19], forward(raw1, init1, density, a, changed, v)[:, :19])
        hf = hankel(raw1, init1, density)
        np.testing.assert_allclose(hf, saved1["hankel"].numpy(), atol=1e-12, rtol=0)
        sf = np.linalg.svd(hf, compute_uv=False)
        ratio = float(sf[2]/sf[0])
        assert abs(ratio-e["final_hankel_ratio"]) < 1e-10
        assert bool(ratio > 1e-8) == e["update_escape"]
        count = sum(z.numel()*(2 if z.is_complex() else 1) for z in saved1["model"].values())
        assert count == e["raw_real_parameters"] == {"complex4": 800, "real6": 900, "classical8": 776}[kind]
        if density:
            op = operators(raw1, True)
            np.testing.assert_allclose((op.conj().swapaxes(-1, -2)@op).sum((1, 2)),
                                      np.broadcast_to(np.eye(raw1.shape[-1]), (3, raw1.shape[-1], raw1.shape[-1])),
                                      atol=1e-10, rtol=0)
            rho = initial(init1, True)
            assert np.linalg.eigvalsh(rho).min() >= -1e-10 and abs(np.trace(rho)-1) < 1e-10
        arms.append(dict(kind=kind, seed=seed, first_order_escape=bool(escape),
                         projected_norms=norms, derivative_agreement_error=error,
                         independent_directional_gradient=gradient,
                         final_hankel_ratio=ratio, update_escape=bool(ratio > 1e-8),
                         mean_step_seconds=e["mean_step_seconds"],
                         raw_real_parameters=count))
    all_escape = all(e["first_order_escape"] and e["update_escape"] for e in arms)
    assert all_escape == report["all_escape_gates"]
    result = dict(status="passed", job_id=os.environ["SLURM_JOB_ID"],
                  manifest_sha256=sha(root/"manifest.json"), arms=arms,
                  all_escape_gates=all_escape, max_numpy_replay_abs=max_replay,
                  elapsed_seconds=time.monotonic()-start,
                  max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    (out/"report.json").write_text(json.dumps(result, indent=2, allow_nan=False))
    print(json.dumps({k: result[k] for k in ("status", "all_escape_gates", "max_numpy_replay_abs")}))


if __name__ == "__main__":
    main()
