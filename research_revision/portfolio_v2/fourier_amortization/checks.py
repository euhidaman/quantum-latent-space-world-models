"""Slurm-only numerical correctness, fixed data construction and cost admission."""
import time
import json
import numpy as np
import torch
import process as p
from models import Compressor, numpy_model, recurrence, objective
from runtime import OUT, deadline, main, storage


def diagnostic(name, value):
    print("F3 check", name, value, flush=True)
    with (OUT/"check_progress.jsonl").open("a") as f:
        f.write(json.dumps(dict(check=name, value=value, monotonic=time.monotonic()))+"\n")


def work():
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    started = time.monotonic()
    t, e = p.operators()
    qt, qe = p.query_operators(t, e, True), p.query_operators(t, e)
    arrays = dict(transition=t, emission=e, train_queries=qt, eval_queries=qe)
    refs, datasets = {}, {}
    for split in p.SPLITS:
        data = p.generate(split)
        datasets[split] = data
        refs[split] = p.filter_grid(data, t, e)
        arrays.update({split+"_"+k: v for k, v in data.items()})
        arrays[split+"_reference"] = refs[split]
        deadline()
        diagnostic("generated_"+split, len(data["obs"]))
    generation_seconds = time.monotonic()-started
    # Grid refinement uses only predeclared first two trajectories per condition/split.
    th, eh = p.operators(512)
    qh = p.query_operators(th, eh)
    grid_tv = []
    for split, data in datasets.items():
        idx = np.concatenate([np.flatnonzero(data["condition"] == c)[:2] for c in range(4)])
        small = {k: v[idx] for k, v in data.items()}
        hi = p.forecasts(p.filter_grid(small, th, eh)[:, 4:], small["condition"], qh)
        lo = p.forecasts(refs[split][idx, 4:], small["condition"], qe)
        grid_tv.extend((.5*abs(hi-lo).sum(-1)).ravel())
    mean_tv, max_tv = float(np.mean(grid_tv)), float(np.max(grid_tv))
    diagnostic("grid_tv", dict(mean=mean_tv, maximum=max_tv))
    assert mean_tv <= 1e-4 and max_tv <= 1e-3, ("grid", mean_tv, max_tv)
    # Independent NumPy versus Torch owned recurrence in FP64.
    fixture = {k: v[:4] for k, v in datasets["train"].items()}
    model = Compressor("amplitude").double()
    # Basis is regenerated directly in FP64, avoiding FP32 buffer round-trip.
    model.basis.copy_(torch.tensor(p.basis()))
    with torch.no_grad():
        model.head.bias.copy_(torch.linspace(-.02, .03, 6, dtype=torch.float64))
    tq = recurrence(model, fixture, t, e)
    nq = p.filter_grid(fixture, t, e, numpy_model(model.state_dict(), "amplitude"))
    recurrence_error = float(abs(tq-nq).max())
    diagnostic("recurrence_error", recurrence_error)
    assert recurrence_error < 1e-8
    # Future observation changes cannot affect earlier states; skipped likelihoods have no effect.
    altered = {k: v.copy() for k, v in fixture.items()}
    altered["obs"][:, 13:] = (altered["obs"][:, 13:]+5) % 17
    changed = recurrence(model, altered, t, e)
    diagnostic("causal_prefix_maxabs", float(abs(tq[:, :13]-changed[:, :13]).max()))
    assert np.array_equal(tq[:, :13], changed[:, :13])
    gapidx = np.flatnonzero(datasets["train"]["condition"] == 1)[:4]
    masked = {k: v[gapidx].copy() for k, v in datasets["train"].items()}
    before = recurrence(model, masked, t, e)
    masked["obs"][~masked["mask"]] = (masked["obs"][~masked["mask"]]+7) % 17
    after = recurrence(model, masked, t, e)
    diagnostic("hidden_observation_maxabs", float(abs(before-after).max()))
    assert np.array_equal(before, after)
    # Complex coefficients reconstruct the same real amplitude; translation has declared sign.
    c = np.array([.11, -.07, .05, .04, -.02, .09])
    angle = (np.arange(256)+.5)*2*np.pi/256
    amplitude = 1+p.basis()@c
    complex_amp = np.ones(256, dtype=complex)
    for k in range(1, 4):
        z = (c[2*k-2]-1j*c[2*k-1])/np.sqrt(2)
        complex_amp += z*np.exp(1j*k*angle)+z.conjugate()*np.exp(-1j*k*angle)
    complex_error = float(np.max(abs(amplitude-complex_amp)))
    diagnostic("complex_error", complex_error)
    assert complex_error < 1e-10
    u = .31
    shifted = 1+sum(np.sqrt(2)*(c[2*k-2]*np.cos(k*(angle-u))
                               +c[2*k-1]*np.sin(k*(angle-u))) for k in range(1, 4))
    transformed = c.copy()
    for k in range(1, 4):
        cc, ss = c[2*k-2:2*k]
        transformed[2*k-2:2*k] = [cc*np.cos(k*u)-ss*np.sin(k*u),
                                  cc*np.sin(k*u)+ss*np.cos(k*u)]
    translation_error = float(np.max(abs(shifted-(1+p.basis()@transformed))))
    diagnostic("translation_error", translation_error)
    assert translation_error < 1e-10
    # Gradient check at explicitly nonzero residual parameters, both output laws/objectives.
    gradient_errors = {}
    pq = torch.tensor(refs["train"][:4, 3], dtype=torch.float64)
    oq = torch.tensor(qt[np.zeros(4, dtype=int)], dtype=torch.float64)
    for arm in ("A_H", "A_P", "E_P"):
        m = Compressor("exponential" if arm == "E_P" else "amplitude").double()
        m.basis.copy_(torch.tensor(p.basis()))
        with torch.no_grad():
            m.head.bias.copy_(torch.linspace(-.02, .03, 6, dtype=torch.float64))
        loss = objective(m, pq, oq, arm)
        loss.backward()
        analytic = float(m.head.bias.grad[0])
        delta = 1e-6
        with torch.no_grad():
            m.head.bias[0] += delta
            plus = float(objective(m, pq, oq, arm))
            m.head.bias[0] -= 2*delta
            minus = float(objective(m, pq, oq, arm))
            m.head.bias[0] += delta
        finite = (plus-minus)/(2*delta)
        relative = abs(analytic-finite)/max(abs(analytic), abs(finite), 1e-8)
        gradient_errors[arm] = relative
        diagnostic("gradient_"+arm, dict(analytic=analytic, finite=finite, relative=relative))
        assert relative < 1e-4
    # Admission uses TRAIN only; no development criterion selects representation degree.
    data = datasets["train"]
    projection = p.filter_grid(data, t, e, lambda q: p.decode(p.project(q)))
    no_update = np.full_like(projection, 1/256)
    ks = p.scores(refs["train"], projection, data["condition"], qe)["kl"].mean((1, 2))
    ku = p.scores(refs["train"], no_update, data["condition"], qe)["kl"].mean((1, 2))
    competence = {}
    for ci in range(4):
        ix = data["condition"] == ci
        competence[str(ci)] = dict(projection=float(ks[ix].mean()), uniform=float(ku[ix].mean()))
        diagnostic("task_admission_"+str(ci), competence[str(ci)])
        assert ks[ix].mean() < ku[ix].mean(), ("task_admission", ci)
    # Profile all three training arms on real train inputs; each20steps is disposable.
    timings = {}
    for arm in ("A_H", "A_P", "E_P"):
        m = Compressor("exponential" if arm == "E_P" else "amplitude")
        optim = torch.optim.Adam(m.parameters(), lr=.001)
        batch = torch.tensor(refs["train"].reshape(-1, 256)[:128], dtype=torch.float32)
        operators = torch.tensor(qt[np.zeros(128, dtype=int)], dtype=torch.float32)
        start = time.monotonic()
        for _ in range(20):
            optim.zero_grad(set_to_none=True)
            objective(m, batch, operators, arm).backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(), 1)
            optim.step()
        timings[arm] = (time.monotonic()-start)/20
        diagnostic("step_profile_"+arm, timings[arm])
        deadline()
    from fit import evaluate, bootstrap
    from audit import independent_filter, independent_evaluation
    # Profile the complete actual evaluation function, including immediate teacher-input outputs.
    eval_model = Compressor("amplitude")
    start = time.monotonic()
    evaluated = evaluate(eval_model, arrays, "cpu")
    evaluation_seconds = time.monotonic()-start
    # Independent auditor's distinct NumPy path, not a Torch timing proxy.
    forward = numpy_model(eval_model.state_dict(), "amplitude")
    data = datasets["development"]
    start = time.monotonic()
    owned = independent_filter(data, t, e, forward)
    immediate = forward(refs["development"].reshape(-1, 256)).reshape(refs["development"].shape)
    independent_evaluation(refs["development"], owned, immediate, data["condition"], qe)
    independent_audit_seconds = time.monotonic()-start
    # Calibration loss plus checkpoint read/write and representative full result serialization.
    cal = torch.tensor(refs["calibration"].reshape(-1, 256), dtype=torch.float32)
    cops = torch.tensor(qt[np.repeat(datasets["calibration"]["condition"], 25)], dtype=torch.float32)
    start = time.monotonic()
    with torch.no_grad():
        objective(eval_model, cal, cops, "A_P")
    storage(1024**2)
    torch.save(eval_model.state_dict(), OUT/"profile_checkpoint.pt")
    torch.load(OUT/"profile_checkpoint.pt", map_location="cpu", weights_only=True)
    checkpoint_calibration_seconds = time.monotonic()-start
    start = time.monotonic()
    storage(sum(v.nbytes for v in arrays.values())+1024**2)
    np.savez(OUT/"data.npz", **arrays)
    data_serialization_seconds = time.monotonic()-start
    start = time.monotonic()
    storage(sum(v.nbytes for v in evaluated.values())+1024**2)
    np.savez(OUT/"profile_predictions.npz", **evaluated)
    prediction_serialization_seconds = time.monotonic()-start
    start = time.monotonic()
    score = evaluated["kl"].mean((1, 2))
    bootstrap({"A_P": np.tile(score, (3, 1)), "fixture": score}, data["condition"])
    bootstrap_seconds = (time.monotonic()-start)*6  # six comparisons
    # Full counts:18 model evals,3controls,90cal/checkpoint events,99auditcheckpoint reads.
    estimate = (2*(3000*sum(timings.values())+21*evaluation_seconds
                   +90*checkpoint_calibration_seconds+18*prediction_serialization_seconds
                   +bootstrap_seconds)+90)
    audit_estimate = (2*(21*independent_audit_seconds+2*generation_seconds
                         +99*checkpoint_calibration_seconds+bootstrap_seconds)+60)
    admission = estimate <= 500 and audit_estimate <= 180
    diagnostic("full_workload_estimate", dict(producer=estimate, audit=audit_estimate,
                                             admission=admission))
    return dict(generation_seconds=generation_seconds, grid_mean_tv=mean_tv,
                grid_max_tv=max_tv, recurrence_error=recurrence_error,
                complex_error=complex_error, gradient_errors=gradient_errors,
                competence=competence, per_update_cpu_seconds=timings,
                evaluation_cpu_seconds=evaluation_seconds,
                independent_audit_cpu_seconds=independent_audit_seconds,
                checkpoint_calibration_cpu_seconds=checkpoint_calibration_seconds,
                data_serialization_seconds=data_serialization_seconds,
                prediction_serialization_seconds=prediction_serialization_seconds,
                bootstrap_seconds=bootstrap_seconds,
                complete_fit_seconds_upper_surrogate=estimate, admission=admission,
                complete_audit_seconds_upper_surrogate=audit_estimate,
                profile_scope="CPU surrogate:9000updates,21full evals,90cal/checkpoints,18resultwrites,bootstrap,90s overhead; independent21NumPyreplays+2referencegeneration+99checkpoint/cal cost+bootstrap+60s overhead; times2 safety factor",
                training_examples=6400, no_research_fit=True)


if __name__ == "__main__":
    main(work)
