"""F11 CPU-only, fixed 500-update endpoint; execute frozen snapshot under Slurm."""
import hashlib
import json
import os
import resource
import time
import traceback
from pathlib import Path
import numpy as np
import torch
from models import create
from em import estep, mstep, predict, metrics
from checks import run_checks
from diagnose_parity import components

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def memory(ops, mu):
    a = np.ones((2, 24), dtype=int)
    y = np.zeros_like(a)
    y[1, 0] = 1
    v = np.zeros_like(a, dtype=bool)
    v[:, 0] = True
    p = predict(ops, mu, a, y, v)
    tv = np.abs(p[0] - p[1]).sum(-1) / 2
    return dict(per_horizon_tv=np.where(np.isfinite(tv), tv, None).tolist(),
                sum_tv=float(tv.sum()) if np.isfinite(tv).all() else None)


def interface_checks(ops, mu, state, train):
    model = create("classical8")
    model.load_state_dict(state)
    a, y = train["actions"][:4], train["outcomes"][:4]
    errors = []
    for v in (train["visible"][:4], torch.ones_like(a, dtype=torch.bool)):
        with torch.no_grad():
            expected = model(a, y, v).numpy()
        got = predict(ops, mu, a.numpy(), y.numpy(), v.numpy())
        errors.append(float(np.max(abs(got - expected))))
        assert errors[-1] < 1e-10
    v = train["visible"][:4].numpy()
    base = predict(ops, mu, a.numpy(), y.numpy(), v)
    changed = y.numpy().copy()
    changed[:, 8:16] = (changed[:, 8:16] + 1) % 4
    assert np.array_equal(base, predict(ops, mu, a.numpy(), changed, v), equal_nan=True)
    changed = y.numpy().copy()
    changed[:, 18:] = (changed[:, 18:] + 1) % 4
    assert np.array_equal(base[:, :19], predict(ops, mu, a.numpy(), changed, v)[:, :19],
                          equal_nan=True)
    return dict(initial_torch_max_abs=max(errors), mask_and_prefix=True)


def main():
    start = time.monotonic()
    root = Path(__file__).resolve().parent
    m = json.loads((root / "manifest.json").read_text())
    out = Path(m["output_directory"])
    report = dict(status="failed", job_id=os.environ["SLURM_JOB_ID"],
                  manifest_sha256=sha(root / "manifest.json"), arms=[])
    current = None
    try:
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        assert not torch.cuda.is_initialized()
        report["host"] = dict(cpu_model=next((line.split(":", 1)[1].strip()
            for line in Path("/proc/cpuinfo").read_text().splitlines()
            if line.startswith("model name")), "unreported"),
            affinity=sorted(os.sched_getaffinity(0)),
            torch_threads=torch.get_num_threads())
        for f, h in m["sha256"].items():
            assert sha(root / f) == h
        for ref in m["references"].values():
            assert sha(ref["path"]) == ref["sha256"]
        prerequisite = json.loads(Path(m["references"]["f10_report"]["path"]).read_text())
        assert prerequisite["status"] == "passed" and prerequisite["all_escape_gates"]
        report["correctness"] = run_checks()
        data = torch.load(m["references"]["data"]["path"], weights_only=True, map_location="cpu")
        train = data["train"]
        # Only observable labels/actions enter the fit; oracle used exclusively for final scores.
        actions, outcomes = [train[k].numpy() for k in ("actions", "outcomes")]
        assert actions.shape == outcomes.shape == (256, 24)
        dev = data["development"]
        da, dy, dv = [dev[k].numpy() for k in ("actions", "outcomes", "visible")]
        for seed in (17, 29, 43):
            state = torch.load(m["references"][f"initial_{seed}"]["path"],
                               weights_only=True, map_location="cpu")["model"]
            model = create("classical8")
            model.load_state_dict(state)
            with torch.no_grad():
                ops = model.operators().numpy().copy()
                mu = model.initial_state(1)[0].numpy().copy()
            interface = interface_checks(ops, mu, state, train)
            initial_memory = memory(ops, mu)
            np.savez(out / f"seed{seed}_initial.npz", operators=ops, initial=mu)
            losses, times, zeros, posterior_errors = [], [], [], []
            maximum_error = 0.
            report["partial_arm"] = dict(seed=seed, losses=losses, step_seconds=times,
                                         zero_total_columns=zeros)
            for step in range(501):
                current = (seed, step, ops, mu)
                if time.monotonic() - start > 45:
                    raise RuntimeError("fixed45second_runner_deadline")
                begin = time.perf_counter()
                stats = estep(ops, mu, actions, outcomes)
                losses.append(stats["nll"])
                posterior_errors.append(stats["max_posterior_error"])
                maximum_error = max(maximum_error, stats["max_posterior_error"])
                if step:
                    assert losses[-1] <= losses[-2] + 1e-9
                if step == 500:
                    break
                ops, mu, empty = mstep(ops, stats)
                zeros.append(empty)
                times.append(time.perf_counter() - begin)
                if step + 1 in (10, 100):
                    np.savez(out / f"seed{seed}_step{step+1}.npz", operators=ops, initial=mu)
            p = predict(ops, mu, da, dy, dv)
            score = metrics(p, dev["oracle"].numpy(), dy)
            neutral = predict(ops, mu, np.ones_like(da), dy, dv)
            changed = dy.copy()
            changed[:, 8:16] = (changed[:, 8:16] + 1) % 4
            assert np.array_equal(p, predict(ops, mu, da, changed, dv), equal_nan=True)
            changed = dy.copy()
            changed[:, 18:] = (changed[:, 18:] + 1) % 4
            assert np.array_equal(p[:, :19], predict(ops, mu, da, changed, dv)[:, :19],
                                  equal_nan=True)
            final = out / f"seed{seed}_final.npz"
            np.savez(final, operators=ops, initial=mu, predictions=p,
                     train_log_likelihood=stats["log_likelihood"])
            terms = None
            if np.isfinite(p).all() and (p > 0).all():
                terms, residual = components(dev["oracle"].numpy(), p)
                terms = {k: v.tolist() for k, v in terms.items()}
            else:
                residual = None
            item = dict(seed=seed, updates=500, initial_interface=interface,
                        initial_memory=initial_memory, final_memory=memory(ops, mu),
                        losses=losses, step_seconds=times, zero_total_columns=zeros,
                        posterior_errors=posterior_errors,
                        max_posterior_error=maximum_error, metrics=score,
                        parity_components=terms, maximum_chain_residual=residual,
                        action_neutral_tv=float(np.abs(p-neutral).sum(-1).mean()/2)
                        if np.isfinite(p).all() and np.isfinite(neutral).all() else None,
                        checkpoint=dict(path=str(final), sha256=sha(final)))
            report["arms"].append(item)
            report.pop("partial_arm")
            print(json.dumps(dict(seed=seed, primary_kl=score["primary_kl"],
                                  final_train_nll=losses[-1],
                                  mean_step_seconds=float(np.mean(times)))), flush=True)
        report["status"] = "passed"
    except Exception as exc:
        report.update(error=repr(exc), traceback=traceback.format_exc())
        if current is not None:
            seed, step, ops, mu = current
            np.savez(out / "failed_state.npz", seed=seed, step=step,
                     operators=ops, initial=mu)
        raise
    finally:
        report.update(elapsed_seconds=time.monotonic()-start,
                      max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      cuda_initialized=torch.cuda.is_initialized(),
                      created_files=[dict(path=str(p), bytes=p.stat().st_size, sha256=sha(p))
                                     for p in out.iterdir() if p.is_file()])
        (out / "report.json").write_text(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
