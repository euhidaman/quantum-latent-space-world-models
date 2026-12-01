"""Independent final-checkpoint and metric audit; no fitting."""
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
from audit_continuation import score
from diagnose_parity import components

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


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
    target = m["target"]
    for key in ("manifest", "report", "allocation", "accounting"):
        assert sha(target[key]["path"]) == target[key]["sha256"]
    report = json.loads(Path(target["report"]["path"]).read_text())
    pm = json.loads(Path(target["manifest"]["path"]).read_text())
    assert report["status"] == "passed" and report["job_id"] == target["job_id"]
    assert report["manifest_sha256"] == target["manifest"]["sha256"]
    assert report["cuda_initialized"] is False
    allocation = json.loads(Path(target["allocation"]["path"]).read_text())
    assert allocation["status"] == "passed" and allocation["job_id"] == target["job_id"]
    assert allocation["manifest_sha256"] == target["manifest"]["sha256"]
    fields = json.loads(Path(target["accounting"]["path"]).read_text())["sacct_stdout"].strip().split("|")
    assert fields[0] == target["job_id"] and fields[1:3] == ["euhid", "rrg-lajoiepy_cpu"]
    assert fields[3] in ("cpubase_bycore_b1", "cpubackfill") and fields[4] == "COMPLETED"
    assert fields[6] == "1" and fields[8] == "0:0" and "gres/gpu" not in fields[7]
    source = Path(pm["output_directory"])
    assert source.resolve() == source and source.is_relative_to("/scratch/euhid/qiwm_nibi/runs")
    expected = {"dependencies.json"} | {f"{label}_{s}.pt" for label in ("batches", "initial")
                                       for s in (17, 29, 43)} | {
        f"{mode}_{s}_{step}.pt" for mode in ("masked", "full") for s in (17, 29, 43)
        for step in ("step500", "final")}
    assert len(report["created_files"]) == 19
    assert {Path(f["path"]).name for f in report["created_files"]} == expected
    for f in report["created_files"]:
        p = Path(f["path"])
        assert p.resolve() == p and p.parent == source
        assert sha(p) == f["sha256"] and p.stat().st_size == f["bytes"]
    data = torch.load(m["references"]["data"]["path"], weights_only=True, map_location="cpu")
    dev, train = data["development"], data["train"]
    truth = independent_oracle(*[dev[k].numpy() for k in ("actions", "outcomes", "visible")])
    np.testing.assert_allclose(truth, dev["oracle"].numpy(), atol=1e-9, rtol=0)
    old = json.loads(Path(m["references"]["f4_report"]["path"]).read_text())
    oldarms = {e["seed"]: e for e in old["arms"] if e["kind"] == "classical9"}
    assert len(report["arms"]) == 6
    assert {(e["mode"], e["seed"]) for e in report["arms"]} == {
        (mode, s) for mode in ("masked", "full") for s in (17, 29, 43)}
    for seed in (17, 29, 43):
        initial = torch.load(source/f"initial_{seed}.pt", weights_only=True)
        oldinitial = torch.load(m["references"][f"initial_{seed}"]["path"], weights_only=True)
        assert initial.keys() == oldinitial.keys()
        assert all(torch.equal(v, oldinitial[k]) for k, v in initial.items())
        batches = torch.load(source/f"batches_{seed}.pt", weights_only=True)
        assert torch.equal(batches, torch.randint(256, (2000, 32),
                                                 generator=torch.Generator().manual_seed(seed+100000)))
        assert torch.equal(batches, torch.load(m["references"][f"batches_{seed}"]["path"],
                                              weights_only=True))
    results, scores = [], {}
    max_replay = max_metric = 0.
    for e in report["arms"]:
        mode, seed = e["mode"], e["seed"]
        assert e["updates"] == 2000
        for key in ("losses", "gradient_norms", "step_seconds"):
            assert len(e[key]) == 2000 and np.isfinite(e[key]).all()
        assert min(e["step_seconds"]) > 0
        assert abs(np.mean(e["step_seconds"])-e["mean_step_seconds"]) < 1e-9
        path = Path(e["checkpoint"]["path"])
        assert path == source/f"{mode}_{seed}_final.pt" and sha(path) == e["checkpoint"]["sha256"]
        saved = torch.load(path, weights_only=True, map_location="cpu")
        at500 = torch.load(source/f"{mode}_{seed}_step500.pt", weights_only=True, map_location="cpu")
        for ck, step in ((at500, 500), (saved, 2000)):
            assert set(ck["model"]) == {"raw", "initial"}
            assert all(torch.isfinite(v).all() for v in ck["model"].values())
            assert len(ck["optimizer"]["state"]) == 2
            assert all(int(s["step"]) == step for s in ck["optimizer"]["state"].values())
            assert all(torch.isfinite(v).all() for s in ck["optimizer"]["state"].values()
                       for v in s.values() if torch.is_tensor(v))
            for group in ck["optimizer"]["param_groups"]:
                assert group["lr"] == .003 and tuple(group["betas"]) == (.9, .999)
                assert group["eps"] == 1e-8 and group["weight_decay"] == 0 and not group["amsgrad"]
            assert ck["torch_rng"].dtype == torch.uint8
        model = create("classical9")
        model.load_state_dict(saved["model"])
        assert sum(p.numel() for p in model.parameters()) == 981
        with torch.no_grad():
            p = model(*[dev[k] for k in ("actions", "outcomes", "visible")])
            delta = float((p-saved["predictions"]).abs().max())
            assert delta < 1e-9
            max_replay = max(max_replay, delta)
            changed = dev["outcomes"].clone()
            changed[:, 8:16] = (changed[:, 8:16]+1) % 4
            assert torch.equal(model(dev["actions"], changed, dev["visible"]), p)
            changed = dev["outcomes"].clone()
            changed[:, 18:] = (changed[:, 18:]+1) % 4
            assert torch.equal(model(dev["actions"], changed, dev["visible"])[:, :19], p[:, :19])
            neutral = model(torch.ones_like(dev["actions"]), dev["outcomes"], dev["visible"])
            assert abs(float((p-neutral).abs().sum(-1).mean()/2)-e["action_neutral_tv"]) < 1e-9
            for label, v in (("masked", train["visible"]), ("full", torch.ones_like(train["visible"]))):
                tp = model(train["actions"], train["outcomes"], v).numpy()
                q = np.take_along_axis(tp, train["outcomes"].numpy()[..., None], -1)[..., 0]
                assert np.isfinite(tp).all() and (q > 0).all()
                assert abs(float(-np.log(q).mean())-e["train_nll"][label]) < 1e-9
        z = score(saved["predictions"].numpy(), dev)
        for key in ("kl", "nll", "brier"):
            diff = float(np.max(abs(z[key]-np.array(e["metrics"][key]))))
            assert diff < 1e-9
            max_metric = max(max_metric, diff)
        np.testing.assert_allclose(z["primary"], e["metrics"]["primary_per_trajectory"],
                                   atol=1e-9, rtol=0)
        for key, value in (("primary_kl", z["primary"].mean()),
                           ("kl_missing", z["kl"][:, 8:16].mean()),
                           ("kl_return", z["kl"][:, 16].mean()),
                           ("nll_all", z["nll"].mean()), ("brier_all", z["brier"].mean())):
            assert abs(float(value)-e["metrics"][key]) < 1e-9
        terms, residual = components(truth, saved["predictions"].numpy(), audit=True)
        assert residual < 1e-12 and e["maximum_chain_residual"] < 1e-12
        for key in terms:
            np.testing.assert_allclose(terms[key], e["parity_components"][key], atol=1e-9, rtol=0)
        for label, state in (("initial", torch.load(source/f"initial_{seed}.pt", weights_only=True)),
                             ("final", saved["model"])):
            model.load_state_dict(state)
            a = torch.ones((2, 24), dtype=torch.long)
            y = torch.zeros_like(a)
            y[1, 0] = 1
            v = torch.zeros_like(a, dtype=torch.bool)
            v[:, 0] = True
            with torch.no_grad():
                mp = model(a, y, v).numpy()
            tv = abs(mp[0]-mp[1]).sum(-1)/2
            np.testing.assert_allclose(tv, e[label+"_memory"]["per_horizon_tv"], atol=1e-9, rtol=0)
            assert abs(float(tv.sum())-e[label+"_memory"]["sum_tv"]) < 1e-9
        drift = None
        if mode == "masked":
            previous = torch.load(m["references"][f"f4_final_{seed}"]["path"],
                                  weights_only=True, map_location="cpu")
            drift = dict(weights=max(float((v-previous["model"][k]).abs().max())
                                     for k, v in saved["model"].items()),
                         predictions=float((saved["predictions"]-previous["predictions"]).abs().max()),
                         losses=float(np.max(abs(np.array(e["losses"])-oldarms[seed]["losses"]))))
            drift["exceeds_1e_minus8"] = max(drift.values()) > 1e-8
            for key in ("weights", "predictions", "losses"):
                assert abs(drift[key]-e["platform_difference"][key]) < 1e-12
            assert drift["exceeds_1e_minus8"] == e["platform_difference"]["exceeds_1e_minus8"]
        else:
            assert e["platform_difference"] is None
        scores[(mode, seed)] = z["primary"]
        results.append(dict(mode=mode, seed=seed, primary_kl=float(z["primary"].mean()),
                            per_trajectory=z["primary"].tolist(), platform_difference=drift,
                            train_nll=e["train_nll"], mean_step_seconds=e["mean_step_seconds"]))
    uniform = float((truth*np.log(truth/.25)).sum(-1)[:, 4:].mean())
    competence = {}
    for mode in ("masked", "full"):
        means = np.array([scores[(mode, s)].mean() for s in (17, 29, 43)])
        competence[mode] = bool(np.median(means) <= .1 and
                                np.median(means) <= .75*uniform and (means < uniform).all())
    diff = np.stack([scores[("full", s)]-scores[("masked", s)] for s in (17, 29, 43)])
    trajectory = diff.mean(0)
    bootstrap = np.random.default_rng(91003).integers(0, 128, (500, 128))
    paired = dict(mean=float(diff.mean()), seed_means=diff.mean(1).tolist(),
                  seed_sd=float(diff.mean(1).std(ddof=1)),
                  conditional_trajectory_bootstrap95=np.quantile(
                      trajectory[bootstrap].mean(1), [.025, .975]).tolist(),
                  per_trajectory_seed_mean=trajectory.tolist())
    result = dict(status="passed", job_id=os.environ["SLURM_JOB_ID"],
                  manifest_sha256=sha(root/"manifest.json"), arms=results,
                  max_replay_abs=max_replay, max_independent_metric_abs=max_metric,
                  classical_competence=competence,
                  objective_improvement_screen=bool((diff.mean(1) <= -.01).all()), paired=paired,
                  elapsed_seconds=time.monotonic()-start,
                  max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    (out/"report.json").write_text(json.dumps(result, indent=2, allow_nan=False))
    print(json.dumps({k: result[k] for k in ("status", "classical_competence",
                                             "objective_improvement_screen", "paired")}))


if __name__ == "__main__":
    main()
