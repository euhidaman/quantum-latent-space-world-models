"""F6 infrastructure fixture. Execute only a reviewed snapshot under Slurm."""
import hashlib
import json
import os
import platform
import re
import resource
import time
import traceback
from pathlib import Path

import numpy as np
import torch
from models import create, nll
from approved_routing import validate_actual_route

ATOL, RTOL = 1e-8, 1e-7


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def comparison(actual, reference, audit=False):
    a, b = np.asarray(actual), np.asarray(reference)
    assert a.shape == b.shape
    assert np.isfinite(a).all() and np.isfinite(b).all()
    error = np.abs(a - b)
    # Two formulations of the fixed elementwise condition.
    failed = error > ATOL + RTOL * np.abs(b) if not audit else ~np.isclose(a, b, atol=ATOL, rtol=RTOL)
    return dict(max_abs=float(error.max()), failures=int(failed.sum()), elements=int(error.size))


def load(p):
    return torch.load(p, map_location="cpu", weights_only=True)


def main():
    started = time.monotonic()
    root = Path(__file__).resolve().parent
    m = json.loads((root / "manifest.json").read_text())
    out = Path(m["output_directory"])
    assert out.resolve() == out
    report = dict(status="failed", job_id=os.environ["SLURM_JOB_ID"],
                  manifest_sha256=sha(root / "manifest.json"), arms=[])
    try:
        for name, h in m["sha256"].items():
            assert sha(root / name) == h
        for ref in m["references"].values():
            assert sha(ref["path"]) == ref["sha256"]
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        torch.use_deterministic_algorithms(True)
        report["host"] = dict(platform=platform.platform(), processor=platform.processor(),
                              cpu_model=next((line.split(":", 1)[1].strip() for line in
                                              Path("/proc/cpuinfo").read_text().splitlines()
                                              if line.startswith("model name")), "not reported"),
                              affinity=sorted(os.sched_getaffinity(0)),
                              torch_threads=torch.get_num_threads(),
                              torch_interop_threads=torch.get_num_interop_threads(),
                              torch_config=torch.__config__.show(),
                              cuda_initialized=torch.cuda.is_initialized())
        assert not torch.cuda.is_initialized()
        refs = m["references"]
        data = load(refs["data"]["path"])
        batch = [data["train"][k][:32] for k in ("actions", "outcomes", "visible")]
        gpu = json.loads(Path(refs["gpu_report"]["path"]).read_text())
        target = None
        if m["task"] == "audit":
            for ref in m["target"].values():
                if isinstance(ref, dict):
                    assert sha(ref["path"]) == ref["sha256"]
            target = json.loads(Path(m["target"]["report"]["path"]).read_text())
            assert target["status"] == "passed"
            tm = json.loads(Path(m["target"]["manifest"]["path"]).read_text())
            target_root = Path(m["target"]["manifest"]["path"]).parent
            for name, expected in tm["sha256"].items():
                assert sha(target_root / name) == expected
            ta = json.loads(Path(m["target"]["allocation"]["path"]).read_text())
            tc = json.loads(Path(m["target"]["accounting"]["path"]).read_text())
            assert target["job_id"] == ta["job_id"] == m["target"]["job_id"]
            assert target["manifest_sha256"] == ta["manifest_sha256"] == m["target"]["manifest"]["sha256"]
            assert ta["status"] == "passed" and tm["references"] == refs and tm["task"] == "produce"
            assert tm["request"] == m["request"] and tm["protocol_sha256"] == m["protocol_sha256"]
            fields = dict(re.findall(r"(\w+)=([^\s]+)", ta["scontrol"]))
            assert fields["JobId"] == target["job_id"] and fields["Account"] == tm["request"]["account"]
            assert fields["UserId"].split("(")[0] == "euhid" and fields["NumCPUs"] == "1"
            assert fields["NumNodes"] == "1" and fields["MinMemoryNode"] == "8G"
            assert fields["TimeLimit"] == "00:01:00"
            assert "gres/gpu" not in fields["AllocTRES"]
            assert fields["WorkDir"] == str(Path(m["target"]["manifest"]["path"]).parent)
            assert fields["Command"] == str(Path(fields["WorkDir"]) / "job.sh")
            validate_actual_route(fields["Account"], tm["request"]["partition"], fields["Partition"])
            accounting = [x.split("|") for x in tc["sacct_stdout"].splitlines()
                          if x.split("|")[0] == target["job_id"]]
            assert len(accounting) == 1
            row = accounting[0]
            assert row[1:3] == ["euhid", tm["request"]["account"]]
            assert row[4] == "COMPLETED" and row[6] == "1" and row[8] == "0:0"
            assert int(row[5]) > 0 and "gres/gpu" not in row[7]
            validate_actual_route(row[2], tm["request"]["partition"], row[3])
            assert len(target["arms"]) == 4
            assert {a["kind"] for a in target["arms"]} == {"hqmm3", "classical9", "classical4", "gru8"}
            expected_files = {kind + "_cpu.pt" for kind in ("hqmm3", "classical9", "classical4", "gru8")}
            expected_files.add("dependencies.json")
            assert len(target["created_files"]) == 5
            assert {Path(f["path"]).name for f in target["created_files"]} == expected_files
            for ref in target["created_files"]:
                assert Path(ref["path"]).parent == Path(tm["output_directory"])
                assert sha(ref["path"]) == ref["sha256"]
        for kind in ("hqmm3", "classical9", "classical4", "gru8"):
            if time.monotonic() - started > 45:
                raise RuntimeError("fixed runner deadline")
            g = next(a for a in gpu["arms"] if a["kind"] == kind)
            initial = load(refs[kind + "_initial"]["path"])
            old = load(refs[kind + "_final"]["path"])
            torch.manual_seed(17)
            model = create(kind)
            model.load_state_dict(initial, strict=True)
            assert all(torch.equal(model.state_dict()[k], v) for k, v in initial.items())
            if target is None:
                optimizer = torch.optim.Adam(model.parameters(), lr=.003)
                times, losses, norms = [], [], []
                for step in range(25):
                    if time.monotonic() - started > 45:
                        raise RuntimeError("fixed runner deadline")
                    t = time.perf_counter()
                    optimizer.zero_grad()
                    pred = model(*batch)
                    loss = nll(pred, batch[1])
                    loss.backward()
                    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
                    gn = float(torch.nn.utils.clip_grad_norm_(model.parameters(), 1))
                    assert gn > 0
                    norms.append(gn)
                    optimizer.step()
                    if step >= 5:
                        times.append(time.perf_counter() - t)
                    losses.append(float(loss.detach()))
                with torch.no_grad():
                    pred = model(*batch)
                checkpoint = out / (kind + "_cpu.pt")
                torch.save(dict(model=model.state_dict(), predictions=pred,
                                optimizer=optimizer.state_dict()), checkpoint)
                saved = load(checkpoint)
                item = dict(kind=kind, seed=17, losses=losses, gradient_norms_before_clip=norms,
                            step_seconds=times, mean_step_seconds=float(np.mean(times)),
                            median_step_seconds=float(np.median(times)),
                            gpu_mean_step_seconds=g["mean_step_seconds"],
                            descriptive_cpu_to_gpu_time_ratio=float(np.mean(times))/g["mean_step_seconds"],
                            checkpoint=dict(path=str(checkpoint), sha256=sha(checkpoint)))
            else:
                source = next(a for a in target["arms"] if a["kind"] == kind)
                assert source["checkpoint"]["path"] == str(Path(tm["output_directory"]) / (kind + "_cpu.pt"))
                listed = [f for f in target["created_files"] if f["path"] == source["checkpoint"]["path"]]
                assert len(listed) == 1 and listed[0]["sha256"] == source["checkpoint"]["sha256"]
                assert sha(source["checkpoint"]["path"]) == source["checkpoint"]["sha256"]
                saved = load(source["checkpoint"]["path"])
                model.load_state_dict(saved["model"], strict=True)
                with torch.no_grad():
                    pred = model(*batch)
                np.testing.assert_allclose(pred.numpy(), saved["predictions"].numpy(), atol=1e-10, rtol=1e-10)
                item = dict(kind=kind, source_checkpoint=source["checkpoint"],
                            replay_max_abs=float((pred-saved["predictions"]).abs().max()))
                losses, norms, times = (source[k] for k in
                                       ("losses", "gradient_norms_before_clip", "step_seconds"))
                assert abs(sum(times)/len(times)-source["mean_step_seconds"]) < 1e-12
                assert abs(float(np.median(times))-source["median_step_seconds"]) < 1e-12
                assert abs(source["mean_step_seconds"]/g["mean_step_seconds"] -
                           source["descriptive_cpu_to_gpu_time_ratio"]) < 1e-12
            assert len(losses) == len(norms) == 25 and len(times) == 20
            assert all(np.isfinite(v) and v > 0 for v in times + norms)
            parameters = list(model.parameters())
            assert len(saved["optimizer"]["param_groups"]) == 1
            assert saved["optimizer"]["param_groups"][0]["params"] == list(range(len(parameters)))
            assert set(saved["optimizer"]["state"]) == set(range(len(parameters))) and parameters
            for index, state in saved["optimizer"]["state"].items():
                for key in ("exp_avg", "exp_avg_sq"):
                    assert state[key].shape == parameters[index].shape
                    assert torch.isfinite(state[key]).all()
            assert all(int(s["step"]) == 25 for s in saved["optimizer"]["state"].values())
            for group in saved["optimizer"]["param_groups"]:
                assert group["lr"] == .003 and group["betas"] == (.9, .999) and group["eps"] == 1e-8
            nll(saved["predictions"], batch[1])
            comparisons = dict(losses=comparison(losses, g["losses"], target is not None),
                               gradients=comparison(norms, g["gradient_norms_before_clip"], target is not None),
                               predictions=comparison(saved["predictions"].numpy(), old["predictions"].numpy(),
                                                      target is not None),
                               parameters={k: comparison(v.numpy(), old["model"][k].numpy(), target is not None)
                                           for k, v in saved["model"].items()})
            item["comparisons"] = comparisons
            item["numerical_agreement"] = all(v["failures"] == 0 for k, v in comparisons.items()
                                              if k != "parameters") and all(
                                                  v["failures"] == 0 for v in comparisons["parameters"].values())
            if target is not None:
                assert comparisons == source["comparisons"]
                assert item["numerical_agreement"] == source["numerical_agreement"]
            report["arms"].append(item)
            print(json.dumps(dict(kind=kind, numerical_agreement=item["numerical_agreement"])), flush=True)
        # A mismatch is an observed infrastructure result, never silently discarded.
        report["all_numerical_agreement"] = all(a["numerical_agreement"] for a in report["arms"])
        if target is not None:
            assert report["all_numerical_agreement"] == target["all_numerical_agreement"]
        for ref in refs.values():
            assert sha(ref["path"]) == ref["sha256"]
        for name, h in m["sha256"].items():
            assert sha(root / name) == h
        assert sha(root / "manifest.json") == report["manifest_sha256"]
        assert not torch.cuda.is_initialized()
        report["source_integrity_unchanged"] = True
        report["status"] = "passed"
    except Exception as e:
        report.update(error=repr(e), traceback=traceback.format_exc())
        raise
    finally:
        report.update(elapsed_seconds=time.monotonic()-started,
                      max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      created_files=[dict(path=str(p), bytes=p.stat().st_size, sha256=sha(p))
                                     for p in out.iterdir() if p.is_file()])
        (out / "report.json").write_text(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
