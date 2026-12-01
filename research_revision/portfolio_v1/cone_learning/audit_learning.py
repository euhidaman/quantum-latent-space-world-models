"""F12 independent NumPy replay/reduction. Execute only reviewed Slurm snapshot."""
import hashlib
import json
import os
import resource
import time
from pathlib import Path
import numpy as np
import torch
from common_models import KINDS, SEEDS
from independent import forward, operators, initial, realified, coarse
from audit import independent_oracle
from diagnose_parity import components

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: torch.load(p, weights_only=True, map_location="cpu")


def close(a, b):
    a, b = np.asarray(a), np.asarray(b)
    assert a.shape == b.shape and np.isfinite(a).all() and np.isfinite(b).all()
    error = float(np.max(abs(a-b), initial=0.))
    assert error < 1e-9
    return error


def scores(p, truth, y):
    assert (p > 0).all() and np.isfinite(p).all()
    kl = (truth*(np.log(truth)-np.log(p))).sum(-1)
    nll = -np.log(np.take_along_axis(p, y[..., None], -1)[..., 0])
    brier = ((p-np.eye(4)[y])**2).sum(-1)
    return dict(kl=kl, nll=nll, brier=brier, primary_kl=kl[:, 4:].mean(),
                primary_per_trajectory=kl[:, 4:].mean(1), nll_all=nll.mean(),
                brier_all=brier.mean(), kl_missing=kl[:, 8:16].mean(), kl_return=kl[:, 16].mean())


def memory(raw, init, density):
    a = np.ones((2, 24), dtype=int)
    y = np.zeros_like(a); y[1, 0] = 1
    v = np.zeros_like(a, dtype=bool); v[:, 0] = True
    p = forward(raw, init, density, a, y, v)
    tv = abs(p[0]-p[1]).sum(-1)/2
    return dict(per_horizon_tv=tv, sum_tv=tv.sum())


def main():
    start = time.monotonic()
    root = Path(__file__).resolve().parent
    m = json.loads((root/"manifest.json").read_text()); out = Path(m["output_directory"])
    torch.set_num_threads(1); torch.set_num_interop_threads(1)
    for f, h in m["sha256"].items(): assert sha(root/f) == h
    for ref in m["references"].values(): assert sha(ref["path"]) == ref["sha256"]
    for name in ("manifest", "report", "allocation", "accounting"):
        assert sha(m["target"][name]["path"]) == m["target"][name]["sha256"]
    report = json.loads(Path(m["target"]["report"]["path"]).read_text())
    pm = json.loads(Path(m["target"]["manifest"]["path"]).read_text())
    assert report["status"] == "passed" and report["job_id"] == m["target"]["job_id"]
    assert report["manifest_sha256"] == m["target"]["manifest"]["sha256"]
    assert report["cuda_initialized"] is False
    allocation = json.loads(Path(m["target"]["allocation"]["path"]).read_text())
    assert allocation["status"] == "passed" and allocation["job_id"] == report["job_id"]
    assert allocation["manifest_sha256"] == report["manifest_sha256"]
    fields = json.loads(Path(m["target"]["accounting"]["path"]).read_text())["sacct_stdout"].strip().split("|")
    assert fields[:3] == [report["job_id"], "euhid", "rrg-lajoiepy_cpu"]
    assert fields[3] in ("cpubase_bycore_b1", "cpubackfill") and fields[4] == "COMPLETED"
    assert fields[6] == "1" and fields[8] == "0:0" and "gres/gpu" not in fields[7]
    source = Path(pm["output_directory"])
    assert source.resolve() == source and source.is_relative_to("/scratch/euhid/qiwm_nibi/runs")
    expected = {"dependencies.json"} | {f"batches_{s}.pt" for s in SEEDS} | {
        f"{k}_{s}_{v}.pt" for k in KINDS for s in SEEDS for v in ("initial", "step500", "final")}
    assert len(report["created_files"]) == len(expected)
    assert {Path(f["path"]).name for f in report["created_files"]} == expected
    for f in report["created_files"]:
        p = Path(f["path"])
        assert p.resolve() == p and p.parent == source
        assert p.stat().st_size == f["bytes"] and sha(p) == f["sha256"]
    data = load(m["references"]["data"]["path"]); train, dev = data["train"], data["development"]
    a, y, v = [dev[k].numpy() for k in ("actions", "outcomes", "visible")]
    truth = independent_oracle(a, y, v); close(truth, dev["oracle"].numpy())
    em = json.loads(Path(m["references"]["em_audit"]["path"]).read_text())
    assert em["status"] == "passed" and em["classical_competence"]
    emarms = {e["seed"]: e for e in em["arms"]}
    assert len(report["arms"]) == 9 and {(e["kind"], e["seed"]) for e in report["arms"]} == {
        (k, s) for k in KINDS for s in SEEDS}
    arrays, results = {}, []
    max_replay = max_metric = 0.
    for e in report["arms"]:
        if time.monotonic()-start > 50: raise RuntimeError("F12 audit50s stop")
        kind, seed = e["kind"], e["seed"]; density = kind != "classical8"
        initial0 = load(source/f"{kind}_{seed}_initial.pt")
        reference = load(m["references"][f"initial_{kind}_{seed}"]["path"])["model"]
        assert initial0.keys() == reference.keys()
        assert all(torch.equal(z, reference[k]) for k, z in initial0.items())
        batches = load(source/f"batches_{seed}.pt")
        assert torch.equal(batches, torch.randint(256, (2000, 32),
            generator=torch.Generator().manual_seed(seed+100000)))
        assert torch.equal(batches, load(m["references"][f"batches_{seed}"]["path"]))
        assert e["updates"] == 2000
        for key in ("losses", "gradient_norms", "step_seconds"):
            assert len(e[key]) == 2000 and np.isfinite(e[key]).all()
        assert min(e["gradient_norms"]) >= 0 and min(e["step_seconds"]) > 0
        close(np.mean(e["step_seconds"]), e["mean_step_seconds"])
        raw0, init0 = [initial0[k].numpy() for k in ("raw", "initial")]
        p0 = forward(raw0, init0, density, a[:4], y[:4], v[:4])
        close(p0, coarse(y[:4], v[:4]))
        for key, val in memory(raw0, init0, density).items(): close(val, e["initial_memory"][key])
        ix = batches[0]
        ta, ty = [train[k][ix].numpy() for k in ("actions", "outcomes")]
        first = forward(raw0, init0, density, ta, ty, np.ones_like(ta, dtype=bool))
        close(-np.log(np.take_along_axis(first, ty[..., None], -1)).mean(), e["losses"][0])
        for label, step in (("step500", 500), ("final", 2000)):
            saved = load(source/f"{kind}_{seed}_{label}.pt")
            assert len(saved["optimizer"]["state"]) == 2
            for state in saved["optimizer"]["state"].values():
                assert int(state["step"]) == step
                assert all(torch.isfinite(z).all() for z in state.values() if torch.is_tensor(z))
            for g in saved["optimizer"]["param_groups"]:
                assert g["lr"] == .003 and tuple(g["betas"]) == (.9, .999)
                assert g["eps"] == 1e-8 and g["weight_decay"] == 0 and not g["amsgrad"]
            assert saved["torch_rng"].dtype == torch.uint8
            assert all(torch.isfinite(z).all() for z in saved["model"].values())
        assert e["checkpoint"]["path"] == str(source/f"{kind}_{seed}_final.pt")
        assert sha(e["checkpoint"]["path"]) == e["checkpoint"]["sha256"]
        raw, init = [saved["model"][k].numpy() for k in ("raw", "initial")]
        op, mu = operators(raw, density), initial(init, density)
        if density:
            d = len(mu)
            close((op.conj().swapaxes(-1,-2)@op).sum((1,2)), np.broadcast_to(np.eye(d),(3,d,d)))
            assert np.linalg.eigvalsh(mu).min() >= -1e-10 and abs(np.trace(mu)-1)<1e-10
        else:
            close(op.sum((1,2)), np.ones((3,8))); assert (op>0).all() and (mu>0).all()
        p = forward(raw, init, density, a, y, v)
        max_replay = max(max_replay, close(p, saved["predictions"].numpy()))
        changed = y[:4].copy(); changed[:,8:16] = (changed[:,8:16]+1)%4
        close(forward(raw,init,density,a[:4],changed,v[:4]),p[:4])
        changed = y[:4].copy(); changed[:,18:] = (changed[:,18:]+1)%4
        close(forward(raw,init,density,a[:4],changed,v[:4])[:,:19],p[:4,:19])
        neutral = forward(raw,init,density,np.ones_like(a),y,v)
        close(abs(neutral-p).sum(-1).mean()/2,e["action_neutral_tv"])
        if kind == "complex4": close(realified(raw,init,a,y,v),p)
        for key,val in memory(raw,init,density).items(): close(val,e["final_memory"][key])
        for label,mask in (("masked",train["visible"].numpy()),("full",np.ones_like(train["visible"].numpy()))):
            ta,ty=[train[k].numpy() for k in ("actions","outcomes")]
            tp=forward(raw,init,density,ta,ty,mask)
            close(-np.log(np.take_along_axis(tp,ty[...,None],-1)).mean(),e["train_nll"][label])
        z=scores(p,truth,y)
        for key,val in z.items(): max_metric=max(max_metric,close(val,e["metrics"][key]))
        parts,residual=components(truth,p,audit=True)
        assert residual<1e-12 and e["maximum_chain_residual"]<1e-12
        for key,val in parts.items():close(val,e["parity_components"][key])
        count=sum(z.numel()*(2 if z.is_complex() else 1) for z in saved["model"].values())
        assert count==e["raw_real_parameters"]=={"complex4":800,"real6":900,"classical8":776}[kind]
        assert e["parameter_bytes"] == sum(z.numel()*z.element_size() for z in saved["model"].values())
        assert e["optimizer_bytes"] == sum(z.numel()*z.element_size() for state in saved["optimizer"]["state"].values()
                                           for z in state.values() if torch.is_tensor(z))
        assert e["intrinsic_state_dof"] == {"complex4":15,"real6":20,"classical8":7}[kind]
        assert e["state_bytes"] == mu.nbytes and e["operator_bytes"] == op.nbytes
        arrays[kind,seed]=z["primary_per_trajectory"]
        results.append(dict(kind=kind,seed=seed,primary_kl=float(z["primary_kl"]),
            primary_per_trajectory=z["primary_per_trajectory"].tolist(),mean_step_seconds=e["mean_step_seconds"],
            raw_real_parameters=count))
    uniform=float((truth*np.log(truth/.25)).sum(-1)[:,4:].mean())
    competence={}
    for kind in KINDS:
        vals=[arrays[kind,s].mean() for s in SEEDS]
        competence[kind]=bool(np.median(vals)<=.1 and np.median(vals)<=.75*uniform and max(vals)<uniform)
    contrasts={};boot=np.random.default_rng(121009).integers(0,128,(500,128))
    for comparison in ("real6","classical8","em"):
        ds=np.stack([arrays["complex4",s]-(np.array(emarms[s]["primary_per_trajectory"])
                    if comparison=="em" else arrays[comparison,s]) for s in SEEDS])
        trajectory=ds.mean(0)
        contrasts[comparison]=dict(seed_means=ds.mean(1).tolist(),mean=float(ds.mean()),
            seed_sd=float(ds.mean(1).std(ddof=1)),per_trajectory_seed_mean=trajectory.tolist(),
            conditional_trajectory_bootstrap95=np.quantile(trajectory[boot].mean(1),[.025,.975]).tolist())
    screen=bool(em["classical_competence"] and competence["complex4"] and 800<=1.1*776 and
                all(max(contrasts[c]["seed_means"])<=-.01 for c in ("real6","em")))
    result=dict(status="passed",job_id=os.environ["SLURM_JOB_ID"],manifest_sha256=sha(root/"manifest.json"),
        arms=results,competence=competence,feasibility_screen=screen,contrasts=contrasts,
        uniform_primary_kl=uniform,max_replay_abs=max_replay,max_metric_abs=max_metric,
        elapsed_seconds=time.monotonic()-start,max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    (out/"report.json").write_text(json.dumps(result,indent=2,allow_nan=False))
    print(json.dumps({k:result[k] for k in ("status","competence","feasibility_screen")}))

if __name__=="__main__":main()
