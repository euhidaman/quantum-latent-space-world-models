"""Bounded, new two-slot engineering experiment; not the registered T0/P1 run."""
from __future__ import annotations
import argparse
import copy
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import time
import torch
from qiwm_nibi.data import load_dataset, sha256
from qiwm_nibi.metrics import EPSILONS, nll
from qiwm_nibi.models import ARMS, make_model


@torch.no_grad()
def initialize(model, samples, seed):
    """Spec 22:171,770: smoothed marginal product + TV-calibrated noise.

    This implementation is new. Calibration uses a seeded fixed noise direction,
    a bracket and at most 20 geometric bisections, with the written +/-20% window.
    """
    d = model.d
    marginal = torch.stack([torch.bincount(samples[:4096, i], minlength=d).double()
                            for i in range(2)])
    marginal = marginal / marginal.sum(1, keepdim=True)
    marginal = (1 - 1e-6) * marginal + 1e-6 / d
    model.set_product(marginal)
    product = torch.outer(marginal[0], marginal[1])
    base = [p.clone() for p in model.parameters()]
    generator = torch.Generator().manual_seed(seed)
    noise = [torch.randn(p.shape, generator=generator, dtype=p.dtype) for p in model.parameters()]

    def at(scale):
        for p, b, z in zip(model.parameters(), base, noise):
            p.copy_(b + scale * z)
        return (0.5 * (model.joint() - product).abs().sum()).item()

    # Search bounds are implementation details, not new scientific criteria.
    low, high = 1e-12, 1.0
    target = 1e-2  # later written initialization amendment, design 22:770
    if at(low) > target or at(high) < target:
        raise ValueError("initialization target is not bracketed; no uncalibrated fallback")
    for _ in range(20):
        scale = math.sqrt(low * high)
        tv = at(scale)
        if 0.8 * target <= tv <= 1.2 * target:
            return {"init_rule": "smoothed_product_plus_calibrated_raw_noise",
                    "init_noise": scale, "tv_init_product": tv, "target": target}
        if tv < target:
            low = scale
        else:
            high = scale
    raise ValueError("initialization missed the documented calibration window")


def batches(samples, seed, steps, batch_size):
    """Fixed-data epochs, shuffled once per epoch; same indices for every arm."""
    generator = torch.Generator().manual_seed(seed)
    order = torch.randperm(len(samples), generator=generator)
    offset = 0
    for _ in range(steps):
        parts = []
        remaining = batch_size
        while remaining:
            n = min(remaining, len(order) - offset)
            parts.append(order[offset:offset+n])
            offset += n
            remaining -= n
            if offset == len(order):
                order = torch.randperm(len(samples), generator=generator)
                offset = 0
        yield samples[torch.cat(parts)]


def fit(arm, train, validation, seed, config, device):
    model = make_model(arm)
    init = initialize(model, train, seed)
    model = model.to(device=device, dtype=torch.float32)
    optimizer = torch.optim.Adam(model.parameters(), lr=config["learning_rate"])
    started = time.perf_counter()
    curve = []
    stream_hash = hashlib.sha256()
    if device == "cuda":
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.synchronize()
    for step, batch in enumerate(batches(train, seed, config["steps"], config["batch_size"]), 1):
        stream_hash.update(batch.numpy().tobytes())
        # Written cosine rule, applied to the explicitly shorter NEW smoke budget.
        progress = (step - 1) / max(1, config["steps"] - 1)
        rate = config["learning_rate"] * (0.001 + 0.999 * 0.5 * (1 + math.cos(math.pi * progress)))
        optimizer.param_groups[0]["lr"] = rate
        optimizer.zero_grad(set_to_none=True)
        loss = -model.log_prob(batch.to(device)).mean()
        if not torch.isfinite(loss):
            raise ValueError(f"nonfinite unsmoothed training NLL at step {step}")
        loss.backward()
        if not all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters()):
            raise ValueError(f"nonfinite gradient at step {step}")
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        optimizer.step()
        if step == 1 or step == config["steps"] or step % config["eval_every"] == 0:
            with torch.no_grad():
                probability = model.joint()
                score = nll(probability, validation.to(device), 1e-6).item()
            curve.append({"step": step, "train_nll": loss.item(), "development_nll": score, "lr": rate})
    if device == "cuda":
        torch.cuda.synchronize()
    elapsed = time.perf_counter() - started
    # Final state only. No validation-based selection, test split or holdout access.
    final = copy.deepcopy(model).to(device="cpu", dtype=torch.float64)
    with torch.no_grad():
        joint = final.joint()
        if not torch.isfinite(joint).all() or (joint < 0).any():
            raise ValueError("invalid final joint distribution")
        row = {"status": "OK", "implementation": "qiwm_nibi_new", "role": "engineering",
               "arm": arm, "seed": seed, "steps": config["steps"],
               "selection": "final_state_no_selection", "n_real_params": final.n_real_params(),
               "train_batch_sha256": stream_hash.hexdigest(), "wall_seconds": elapsed,
               "probability_sum": joint.sum().item(), **init,
               "development_nll": {str(eps): nll(joint, validation, eps).item() for eps in EPSILONS},
               "peak_cuda_allocated_bytes": torch.cuda.max_memory_allocated() if device == "cuda" else 0,
               "curve": curve, "joint": joint.tolist()}
    return row, final.state_dict()


def write_json(path, value):
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("x") as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--device", choices=("cpu", "cuda"), required=True)
    args = parser.parse_args()
    os.umask(0o027)
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    root = Path(__file__).resolve().parents[2]
    config = json.loads(args.config.read_text())
    if config.get("implementation") != "qiwm_nibi_new" or tuple(config.get("arms", ())) != ARMS:
        raise ValueError("this runner implements only the declared four-arm NEW experiment")
    if (not isinstance(config.get("steps"), int) or not 1 <= config["steps"] <= 2000
        or config.get("seeds") != [0, 1] or config.get("batch_size") != 256
        or config.get("learning_rate") != 0.01 or config.get("eval_every") != 250
        or config.get("rows") != {"train": 4096, "validation": 4096}):
        raise ValueError("config differs from the bounded new validation proposal; re-plan explicitly")
    if args.device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA requested but unavailable; no silent CPU fallback")
    data = load_dataset(args.dataset)
    for split in ("train", "validation"):
        if len(data[split]) != config["rows"][split]:
            raise ValueError(f"{split} row count differs from the costed experiment")
    name = dt.datetime.now(dt.timezone.utc).strftime("new_%Y%m%dT%H%M%S_%fZ")
    output = root / "results" / name
    output.mkdir(mode=0o750)
    source_files = sorted((root / "src/qiwm_nibi").glob("*.py"))
    manifest = {"implementation": "qiwm_nibi_new", "role": "engineering", "config": config,
                "config_sha256": sha256(args.config), "dataset": data["manifest"],
                "dataset_sha256": data["hashes"], "source_sha256": {str(p.relative_to(root)): sha256(p) for p in source_files},
                "specification_provenance": json.loads((root / "specs/PROVENANCE.json").read_text()),
                "python": platform.python_version(), "torch": torch.__version__, "cuda_runtime": torch.version.cuda,
                "device": torch.cuda.get_device_name() if args.device == "cuda" else "cpu",
                "slurm_job_id": os.environ.get("SLURM_JOB_ID"), "results": []}
    write_json(output / "manifest.json", manifest)
    failures = 0
    for seed in config["seeds"]:
        shared_batch_hash = None
        for arm in config["arms"]:
            run_dir = output / f"{arm}_seed{seed}"
            run_dir.mkdir(mode=0o750)
            try:
                row, state = fit(arm, data["train"], data["validation"], seed, config, args.device)
                if shared_batch_hash is not None and row["train_batch_sha256"] != shared_batch_hash:
                    raise ValueError("arm consumed a different training stream from its paired controls")
                shared_batch_hash = row["train_batch_sha256"]
                torch.save(state, run_dir / "checkpoint.pt")
                row["checkpoint_sha256"] = sha256(run_dir / "checkpoint.pt")
            except Exception as exc:
                failures += 1
                row = {"status": "FAILED", "implementation": "qiwm_nibi_new", "role": "engineering",
                       "arm": arm, "seed": seed, "error": f"{type(exc).__name__}: {exc}"}
            write_json(run_dir / "result.json", row)
            manifest["results"].append({"path": str(run_dir.relative_to(output)), "status": row["status"]})
            print(json.dumps({"arm": arm, "seed": seed, "status": row["status"]}), flush=True)
    manifest["failed_runs"] = failures
    manifest["finished_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
    write_json(output / "summary.json", manifest)
    print(f"NEW implementation engineering results: {output}")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
