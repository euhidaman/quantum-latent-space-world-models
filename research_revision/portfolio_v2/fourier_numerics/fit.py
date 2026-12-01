"""Fixed nine-fit training comparison; final checkpoint only, no adaptive selection."""
import json
import hashlib
import time
import numpy as np
import torch
import process as p
from models import Compressor, objective, recurrence
from runtime import OUT, deadline, main, target, sha, storage

ARMS = ("A_H", "A_P", "E_P")
SEEDS = (101, 211, 307)


def unpack(z, split):
    return {k: z[split+"_"+k] for k in ("states", "actions", "obs", "mask",
                                      "condition", "block", "unit")}


def evaluate(model, z, device):
    data = unpack(z, "development")
    owned = recurrence(model, data, z["transition"], z["emission"], device)
    reference = z["development_reference"]
    result = p.scores(reference, owned, data["condition"], z["eval_queries"])
    immediate = []
    with torch.no_grad():
        flat = reference.reshape(-1, 256)
        for start in range(0, len(flat), 256):
            immediate.append(model(torch.tensor(flat[start:start+256],
                                  dtype=torch.float32, device=device)).cpu().numpy())
    immediate = np.concatenate(immediate).reshape(reference.shape)
    result.update(owned=owned, immediate=immediate,
                  immediate_hellinger2=.5*((np.sqrt(reference)-np.sqrt(immediate))**2).sum(-1),
                  immediate_tv=.5*abs(reference-immediate).sum(-1),
                  immediate_kl=p.scores(reference, immediate, data["condition"],
                                        z["eval_queries"])["kl"])
    return result


def decisions(values, conditions):
    """Scores arrays [model_seed, trajectory]; deterministic frozen C1/C2."""
    detail = {}
    for baseline in ("A_H", "amplitude6", "E_P"):
        candidate = values["A_P"]
        other = values[baseline]
        if other.ndim == 1:
            other = np.broadcast_to(other, candidate.shape)
        difference = candidate-other
        cm, bm = [], []
        for ci in range(4):
            ix = conditions == ci
            cm.append(float(candidate[:, ix].mean()))
            bm.append(float(other[:, ix].mean()))
        grand_c, grand_b = float(np.mean(cm)), float(np.mean(bm))
        seed_diff = [float(np.mean([difference[s, conditions == c].mean()
                                   for c in range(4)])) for s in range(3)]
        safeguard = all(c <= (1.25*b if b >= 1e-12 else 1.25e-12)
                        for c, b in zip(cm, bm))
        passed = (grand_b-grand_c >= max(.001, .1*grand_b)
                  and all(d < 0 for d in seed_diff) and safeguard)
        detail[baseline] = dict(candidate=grand_c, comparator=grand_b,
                                improvement=grand_b-grand_c, seed_differences=seed_diff,
                                condition_candidate=cm, condition_comparator=bm,
                                safeguard=safeguard, passed=passed)
    return dict(C1=detail["A_H"]["passed"] and detail["amplitude6"]["passed"],
                C2=all(v["passed"] for v in detail.values()), comparisons=detail)


def bootstrap(values, conditions):
    rng = np.random.default_rng(44071)
    # Independent data uncertainty, average fitted seeds first.
    averaged = {k: v.mean(0) if v.ndim == 2 else v for k, v in values.items()}
    indices = {ci: np.flatnonzero(conditions == ci) for ci in range(4)}
    samples = {k: [] for k in averaged if k != "A_P"}
    # Batched fixed paired draws: all arms use the same indices.
    for _ in range(100):
        draws = {ci: rng.choice(ix, (100, len(ix)), replace=True)
                 for ci, ix in indices.items()}
        for k in samples:
            delta = averaged["A_P"]-averaged[k]
            samples[k].extend(np.mean([delta[ix].mean(-1) for ix in draws.values()], axis=0))
    return {k: np.quantile(v, [.025, .975]).tolist() for k, v in samples.items()}


def work():
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    assert torch.cuda.is_available()
    device = "cuda"
    tm, tr = target()
    assert tr["admission"]
    z = np.load(tm["output_directory"]+"/data.npz", allow_pickle=False)
    data = unpack(z, "development")
    reference = z["development_reference"]
    output = {}
    values = {}
    control_start = time.monotonic()
    for name, kind, degree in (("amplitude6", "amplitude", 3),
                                ("amplitude12", "amplitude", 6),
                                ("log6", "exponential", 3)):
        owned = p.filter_grid(data, z["transition"], z["emission"],
                             lambda q: p.decode(p.project(q, kind, degree), kind,
                                                p.basis(256, degree)))
        scored = p.scores(reference, owned, data["condition"], z["eval_queries"])
        output.update({name+"_"+k: v for k, v in scored.items()})
        output[name+"_owned"] = owned
        values[name] = scored["kl"].mean((1, 2))
    uniform = np.full_like(reference, 1/256)
    scored = p.scores(reference, uniform, data["condition"], z["eval_queries"])
    output.update({"uniform_"+k: v for k, v in scored.items()})
    values["uniform"] = scored["kl"].mean((1, 2))
    control_seconds = time.monotonic()-control_start
    streams = {seed: np.random.default_rng(seed+90000).integers(0, 6400, (1000, 128))
               for seed in SEEDS}
    output.update({f"batch_indices_{seed}": indices for seed, indices in streams.items()})
    train = torch.tensor(z["train_reference"].reshape(-1, 256), dtype=torch.float32, device=device)
    ci = np.repeat(z["train_condition"], 25)
    ci = torch.tensor(ci, device=device)
    qops = torch.tensor(z["train_queries"], dtype=torch.float32, device=device)
    cal = torch.tensor(z["calibration_reference"].reshape(-1, 256), dtype=torch.float32, device=device)
    cci = torch.tensor(np.repeat(z["calibration_condition"], 25), device=device)
    models = []
    for arm in ARMS:
        per_seed = []
        for seed in SEEDS:
            model = Compressor("exponential" if arm == "E_P" else "amplitude", seed).to(device)
            prefix = f"{arm}_{seed}"
            storage(1024**2)
            torch.save(model.cpu().state_dict(), OUT/(prefix+"_initial.pt"))
            model.to(device)
            initial = evaluate(model, z, device)
            output.update({prefix+"_initial_"+k: v for k, v in initial.items()})
            optim = torch.optim.Adam(model.parameters(), lr=.001, betas=(.9, .999), eps=1e-8)
            curve = []
            torch.cuda.synchronize()
            start = time.monotonic()
            update_time = 0
            for step in range(1, 1001):
                idx = torch.tensor(streams[seed][step-1], device=device)
                tick = time.monotonic()
                optim.zero_grad(set_to_none=True)
                loss = objective(model, train[idx], qops[ci[idx]], arm)
                loss.backward()
                grad = torch.nn.utils.clip_grad_norm_(model.parameters(), 1)
                assert torch.isfinite(loss) and torch.isfinite(grad)
                optim.step()
                torch.cuda.synchronize()
                update_time += time.monotonic()-tick
                if step % 100 == 0:
                    with torch.no_grad():
                        cl = float(objective(model, cal, qops[cci], arm))
                    curve.append(dict(step=step, batch_loss=float(loss), calibration_loss=cl,
                                      gradient_norm=float(grad), elapsed_seconds=time.monotonic()-start))
                    storage(1024**2)
                    torch.save({k: v.detach().cpu() for k, v in model.state_dict().items()},
                               OUT/(prefix+f"_step{step}.pt"))
                    print(prefix, curve[-1], flush=True)
                    deadline()
            result = evaluate(model, z, device)
            output.update({prefix+"_final_"+k: v for k, v in result.items()})
            per_seed.append(result["kl"].mean((1, 2)))
            models.append(dict(arm=arm, seed=seed, curve=curve,
                               parameters=sum(v.numel() for v in model.parameters()),
                               parameter_bytes=sum(v.numel()*v.element_size() for v in model.parameters()),
                               logical_coefficient_bytes=24, actual_cached_recurrent_density_bytes=1024,
                               grid_workspace_bytes_per_trajectory=1024,
                               mean_training_step_seconds=update_time/1000,
                               total_fit_seconds=time.monotonic()-start,
                               batch_stream_sha256=hashlib.sha256(streams[seed].tobytes()).hexdigest(),
                               final_checkpoint=prefix+"_step1000.pt"))
            deadline()
        values[arm] = np.array(per_seed)
    output.update({"scores_"+k: v for k, v in values.items()})
    storage(sum(v.nbytes for v in output.values())+1024**2)
    np.savez(OUT/"predictions.npz", **output)
    metrics = dict(decisions=decisions(values, data["condition"]),
                   paired_trajectory_bootstrap95=bootstrap(values, data["condition"]),
                   means={k: float(v.mean()) for k, v in values.items()},
                   models=models, control_seconds=control_seconds,
                   shared_tables_bytes=sum(z[k].nbytes for k in
                       ("transition", "emission", "train_queries", "eval_queries")),
                   peak_cuda_bytes=torch.cuda.max_memory_allocated(),
                   data_sha256=sha(tm["output_directory"]+"/data.npz"),
                   evaluation_scope="144 new development trajectories; known dynamics/sensor; no visual or planning result")
    (OUT/"metrics.json").write_text(json.dumps(metrics, indent=2, allow_nan=False))
    return metrics


if __name__ == "__main__":
    main(work)
