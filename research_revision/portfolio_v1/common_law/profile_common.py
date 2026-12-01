"""F10 producer; execute only immutable reviewed Slurm package."""
import hashlib
import json
import os
import resource
import time
import traceback
from pathlib import Path
import numpy as np
import torch
from common_models import Common, KINDS, SEEDS, direction, nll, realblock
from independent import coarse, derivative_receipt

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check_interface(model, a, y, v):
    with torch.no_grad():
        p, states = model(a, y, v, True)
        q = model(a, y, torch.ones_like(v))
        errors = [float(np.max(abs(z.numpy()-coarse(y.numpy(), mask.numpy()))))
                  for z, mask in ((p, v), (q, torch.ones_like(v)))]
        assert max(errors) <= 1e-10
        yy = y.clone()
        yy[:, 8:16] = (yy[:, 8:16]+1) % 4
        assert torch.equal(model(a, yy, v), p)
        yy = y.clone()
        yy[:, 18:] = (yy[:, 18:]+1) % 4
        assert torch.equal(model(a, yy, v)[:, :19], p[:, :19])
        assert torch.isfinite(p).all() and (p > 0).all()
        normalization = float((p.sum(-1)-1).abs().max())
        assert normalization < 1e-10
        ops = model.operators()
        if model.density:
            complete = float(((ops.mH@ops).sum((1, 2))-torch.eye(model.d)).abs().max())
            eigenvalue = float(torch.linalg.eigvalsh(states).min())
            trace = float((states.diagonal(dim1=-2, dim2=-1).sum(-1)-1).abs().max())
            assert complete < 1e-10 and eigenvalue >= -1e-10 and trace < 1e-10
        else:
            complete = float((ops.sum((1, 2))-1).abs().max())
            eigenvalue, trace = None, float((states.sum(-1)-1).abs().max())
            assert complete < 1e-10 and trace < 1e-10 and (ops > 0).all()
        real_error = None
        if model.kind == "complex4":
            k = realblock(ops)
            state = realblock(model.initial_state(len(a)))/2
            preds = []
            ix = torch.arange(len(a))
            for t in range(a.shape[1]):
                kt = k[a[:, t]]
                post = (kt@state[:, None, None]@kt.mT).sum(2)
                prob = post.diagonal(dim1=-2, dim2=-1).sum(-1)
                preds.append(prob)
                chosen = post[ix, y[:, t]]/prob[ix, y[:, t], None, None]
                state = torch.where(v[:, t, None, None], chosen, post.sum(1))
            real_error = float((torch.stack(preds, 1)-p).abs().max())
            assert real_error < 1e-10
    return dict(coarse_law_errors=errors, probability_error=normalization,
                completeness_error=complete, minimum_eigenvalue=eigenvalue,
                state_trace_error=trace, realification_error=real_error,
                missing_label_invariance=True, causal_prefix=True)


def main():
    root = Path(__file__).resolve().parent
    manifest = json.loads((root/"manifest.json").read_text())
    out = Path(manifest["output_directory"])
    start = time.monotonic()
    report = dict(status="failed", job_id=os.environ["SLURM_JOB_ID"],
                  manifest_sha256=sha(root/"manifest.json"), arms=[])
    try:
        for f, h in manifest["sha256"].items():
            assert sha(root/f) == h
        for ref in manifest["references"].values():
            assert sha(ref["path"]) == ref["sha256"]
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        torch.use_deterministic_algorithms(True)
        data = torch.load(manifest["references"]["data"]["path"], weights_only=True)
        a, y, v = [data["train"][k][:32] for k in ("actions", "outcomes", "visible")]
        full = torch.ones_like(v)
        for seed in SEEDS:
            for kind in KINDS:
                if time.monotonic()-start > 90:
                    raise RuntimeError("F10 fixed90s runner stop")
                model = Common(kind, seed)
                initial = {k: x.detach().clone() for k, x in model.state_dict().items()}
                d = direction(model, seed)
                checks = check_interface(model, a, y, v)
                with torch.no_grad():
                    h = model.hankel().numpy()
                    plusminus = []
                    for eps in (1e-4, 5e-5):
                        model.raw.copy_(initial["raw"]+eps*d)
                        plus = model.hankel().numpy()
                        model.raw.copy_(initial["raw"]-eps*d)
                        minus = model.hankel().numpy()
                        plusminus.append((eps, plus, minus))
                    model.load_state_dict(initial)
                derivative = derivative_receipt(h, plusminus)
                optimizer = torch.optim.Adam(model.parameters(), lr=.003)
                optimizer.zero_grad()
                loss = nll(model(a, y, full), y)
                loss.backward()
                assert all(p.grad is not None and torch.isfinite(p.grad).all()
                           for p in model.parameters())
                analytic = float((model.raw.grad.conj()*d).sum().real)
                with torch.no_grad():
                    eps = 1e-5
                    model.raw.copy_(initial["raw"]+eps*d)
                    plus = float(nll(model(a, y, full), y))
                    model.raw.copy_(initial["raw"]-eps*d)
                    minus = float(nll(model(a, y, full), y))
                    model.load_state_dict(initial)
                numerical = (plus-minus)/(2*eps)
                assert abs(analytic-numerical) <= 1e-7+1e-4*abs(numerical)
                torch.save(dict(model=initial, direction=d, hankel=torch.from_numpy(h),
                                plusminus=[(eps, torch.from_numpy(p), torch.from_numpy(n))
                                           for eps, p, n in plusminus]),
                           out/f"{kind}_{seed}_initial.pt")
                losses, times, norms = [], [], []
                for step in range(25):
                    if time.monotonic()-start > 90:
                        raise RuntimeError("F10 fixed90s runner stop")
                    tick = time.perf_counter()
                    optimizer.zero_grad()
                    loss = nll(model(a, y, full), y)
                    loss.backward()
                    assert all(p.grad is not None and torch.isfinite(p.grad).all()
                               for p in model.parameters())
                    gn = float(torch.nn.utils.clip_grad_norm_(model.parameters(), 1))
                    assert np.isfinite(gn) and gn > 0
                    optimizer.step()
                    elapsed = time.perf_counter()-tick
                    losses.append(float(loss.detach()))
                    norms.append(gn)
                    times.append(elapsed)
                with torch.no_grad():
                    predicted = model(a, y, v)
                    fully = model(a, y, full)
                    final_hankel = model.hankel()
                    singular = torch.linalg.svdvals(final_hankel)
                    ratio = float(singular[2]/singular[0])
                nll(predicted, y)
                nll(fully, y)
                torch.save(dict(model=model.state_dict(), optimizer=optimizer.state_dict(),
                                torch_rng=torch.get_rng_state(), predictions=predicted,
                                full_predictions=fully, hankel=final_hankel),
                           out/f"{kind}_{seed}_final.pt")
                rawcount = sum(p.numel()*(2 if p.is_complex() else 1)
                               for p in model.parameters())
                assert rawcount == {"complex4": 800, "real6": 900, "classical8": 776}[kind]
                item = dict(kind=kind, seed=seed, checks=checks, derivative=derivative,
                            analytic_directional_gradient=analytic,
                            numerical_directional_gradient=numerical,
                            gradient_abs_error=abs(analytic-numerical),
                            final_hankel_ratio=ratio, update_escape=ratio > 1e-8,
                            losses=losses, gradient_norms=norms, all_step_seconds=times,
                            mean_step_seconds=float(np.mean(times[5:])),
                            raw_real_parameters=rawcount,
                            intrinsic_state_dof={"complex4": 15, "real6": 20, "classical8": 7}[kind],
                            state_bytes=model.initial_state(1).numel()*model.initial.element_size(),
                            operator_bytes=model.operators().numel()*model.raw.element_size())
                report["arms"].append(item)
                print(json.dumps({k: item[k] for k in
                                  ("kind", "seed", "mean_step_seconds", "update_escape")}), flush=True)
        report["all_escape_gates"] = all(e["derivative"]["first_order_escape"] and
                                          e["update_escape"] for e in report["arms"])
        report["status"] = "passed"
    except Exception as e:
        report.update(error=repr(e), traceback=traceback.format_exc())
        raise
    finally:
        report.update(elapsed_seconds=time.monotonic()-start,
                      cuda_initialized=torch.cuda.is_initialized(),
                      max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      created_files=[dict(path=str(p), bytes=p.stat().st_size, sha256=sha(p))
                                     for p in out.iterdir() if p.is_file()])
        (out/"report.json").write_text(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
