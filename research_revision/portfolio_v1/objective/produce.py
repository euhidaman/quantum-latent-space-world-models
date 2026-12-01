"""One-factor paired training visibility experiment; frozen CPU Slurm package."""
import hashlib
import json
import os
import resource
import time
import traceback
from pathlib import Path
import numpy as np
import torch
from models import create, nll
from train_continuation import metrics, memory_probe, causality
from diagnose_parity import components

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    start = time.monotonic()
    root = Path(__file__).resolve().parent
    m = json.loads((root/"manifest.json").read_text())
    out = Path(m["output_directory"])
    report = dict(status="failed", job_id=os.environ["SLURM_JOB_ID"],
                  manifest_sha256=sha(root/"manifest.json"), arms=[])
    current = None
    try:
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        torch.use_deterministic_algorithms(True)
        assert not torch.cuda.is_initialized()
        for f, h in m["sha256"].items():
            assert sha(root/f) == h
        for ref in m["references"].values():
            assert sha(ref["path"]) == ref["sha256"]
        data = torch.load(m["references"]["data"]["path"], weights_only=True, map_location="cpu")
        train, dev = data["train"], data["development"]
        old = json.loads(Path(m["references"]["f4_report"]["path"]).read_text())
        oldarms = {e["seed"]: e for e in old["arms"] if e["kind"] == "classical9"}
        for seed in (17, 29, 43):
            initial = torch.load(m["references"][f"initial_{seed}"]["path"],
                                 weights_only=True, map_location="cpu")
            torch.save(initial, out/f"initial_{seed}.pt")
            indices = torch.randint(256, (2000, 32),
                                    generator=torch.Generator().manual_seed(seed+100000))
            assert torch.equal(indices, torch.load(m["references"][f"batches_{seed}"]["path"],
                                                   weights_only=True, map_location="cpu"))
            torch.save(indices, out/f"batches_{seed}.pt")
            first_initial = None
            for mode in ("masked", "full"):
                torch.manual_seed(seed)
                model = create("classical9")
                model.load_state_dict(initial)
                assert sum(p.numel() for p in model.parameters()) == 981
                with torch.no_grad():
                    p0 = model(*[dev[k][:4] for k in ("actions", "outcomes", "visible")])
                    nll(p0, dev["outcomes"][:4])
                if first_initial is None:
                    first_initial = p0.clone()
                else:
                    assert torch.equal(first_initial, p0)
                assert causality(model, dev)
                initial_memory = memory_probe(model)
                opt = torch.optim.Adam(model.parameters(), lr=.003)
                losses, gradients, times = [], [], []
                report["partial_arm"] = dict(seed=seed, mode=mode, losses=losses,
                                             gradient_norms=gradients, step_seconds=times)
                for step, ix in enumerate(indices):
                    current = (seed, mode, step, model, opt)
                    if time.monotonic()-start > 150:
                        raise RuntimeError("fixed150second_runner_deadline")
                    a, y, visible = [train[k][ix] for k in ("actions", "outcomes", "visible")]
                    if mode == "full":
                        visible = torch.ones_like(visible)
                    tick = time.perf_counter()
                    opt.zero_grad()
                    p = model(a, y, visible)
                    loss = nll(p, y)
                    loss.backward()
                    grad = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.)
                    assert torch.isfinite(grad)
                    opt.step()
                    times.append(time.perf_counter()-tick)
                    losses.append(float(loss.detach()))
                    gradients.append(float(grad))
                    if step == 499:
                        torch.save(dict(model=model.state_dict(), optimizer=opt.state_dict(),
                                        torch_rng=torch.get_rng_state()),
                                   out/f"{mode}_{seed}_step500.pt")
                with torch.no_grad():
                    p = model(*[dev[k] for k in ("actions", "outcomes", "visible")])
                    nll(p, dev["outcomes"])
                    neutral = model(torch.ones_like(dev["actions"]), dev["outcomes"], dev["visible"])
                    train_losses = {}
                    for label, v in (("masked", train["visible"]),
                                     ("full", torch.ones_like(train["visible"]))):
                        train_losses[label] = float(nll(model(train["actions"], train["outcomes"], v),
                                                       train["outcomes"]))
                assert causality(model, dev)
                drift = None
                if mode == "masked":
                    ref = torch.load(m["references"][f"f4_final_{seed}"]["path"],
                                     weights_only=True, map_location="cpu")
                    drift = dict(weights=max(float((value-ref["model"][key]).abs().max())
                                             for key, value in model.state_dict().items()),
                                 predictions=float((p-ref["predictions"]).abs().max()),
                                 losses=float(np.max(abs(np.array(losses)-oldarms[seed]["losses"]))))
                    drift["exceeds_1e_minus8"] = max(drift.values()) > 1e-8
                path = out/f"{mode}_{seed}_final.pt"
                torch.save(dict(model=model.state_dict(), predictions=p, optimizer=opt.state_dict(),
                                torch_rng=torch.get_rng_state()), path)
                terms, residual = components(dev["oracle"].numpy(), p.numpy())
                report["arms"].append(dict(mode=mode, seed=seed, updates=2000, losses=losses,
                    gradient_norms=gradients, step_seconds=times,
                    mean_step_seconds=float(np.mean(times)), metrics=metrics(p, dev),
                    parity_components={k: v.tolist() for k, v in terms.items()},
                    maximum_chain_residual=residual,
                    action_neutral_tv=float((p-neutral).abs().sum(-1).mean()/2),
                    initial_memory=initial_memory, final_memory=memory_probe(model),
                    train_nll=train_losses, platform_difference=drift,
                    checkpoint=dict(path=str(path), sha256=sha(path))))
                report.pop("partial_arm")
                print(json.dumps(dict(seed=seed, mode=mode,
                                      primary_kl=report["arms"][-1]["metrics"]["primary_kl"],
                                      mean_step_seconds=float(np.mean(times)))), flush=True)
        report["status"] = "passed"
    except Exception as exc:
        report.update(error=repr(exc), traceback=traceback.format_exc())
        if current is not None:
            seed, mode, step, model, opt = current
            torch.save(dict(seed=seed, mode=mode, step=step, model=model.state_dict(),
                            optimizer=opt.state_dict(), torch_rng=torch.get_rng_state()),
                       out/"failed_state.pt")
        raise
    finally:
        report.update(elapsed_seconds=time.monotonic()-start,
                      max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      cuda_initialized=torch.cuda.is_initialized(),
                      created_files=[dict(path=str(p), bytes=p.stat().st_size, sha256=sha(p))
                                     for p in out.iterdir() if p.is_file()])
        (out/"report.json").write_text(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
