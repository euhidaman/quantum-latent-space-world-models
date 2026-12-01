"""Freeze one package; no numeric imports, scheduler calls or asset downloads."""
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import sys
import uuid

ROOT = Path("/home/euhid/qiwm_nibi/research_revision")
SOURCE = ROOT/"portfolio_v2/fourier_amortization"
BASE = ROOT/"runs/portfolio_visual_interface_audit_20261020T182748Z_24d6291c"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
task = sys.argv[1]
assert task in ("checks", "fit", "audit")
ledger = json.loads((ROOT/"pilot_budget.json").read_text())
experiment = next(e for e in ledger["portfolio_programme"]["experiments"]
                  if e["milestone"] == "portfolio_fourier_amortization_v2")
name = "portfolio_fourier_amortization_"+task+"_"+datetime.datetime.now(
    datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")+"_"+uuid.uuid4().hex[:8]
run = ROOT/"runs"/name
out = Path("/scratch/euhid/qiwm_nibi/runs")/name
for p in (run, out):
    assert p.parent.resolve() == p.parent and p.parent.stat().st_uid == os.getuid()
    p.mkdir()
for name in ("tmp", "cache", "mpl"):
    (run/name).mkdir()
for p in [*SOURCE.glob("*.py"), *SOURCE.glob("*.md")]:
    assert p.resolve() == p
    shutil.copyfile(p, run/p.name)
for name in ("verify_allocation.py", "installed_client_evidence.json"):
    shutil.copyfile(BASE/name, run/name)
for name in ("scheduler_preflight.py", "approved_routing.py", "budget_scopes.py",
             "adaptive_coordinator.py", "adaptive_round_contract.py", "portfolio_contract.py"):
    shutil.copyfile(ROOT/"scripts"/name, run/name)
gates = list(experiment["prerequisite_reports"])
extra = {}
if task in ("fit", "audit"):
    previous = Path(sys.argv[2])
    assert previous.resolve() == previous and previous.is_relative_to(ROOT/"runs")
    report = json.loads((previous/"report.json").read_text())
    assert report["status"] == "passed" and report["task"] == ("checks" if task == "fit" else "fit")
    job = next(j for j in ledger["jobs"] if j["job_id"] == report["job_id"])
    assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED"
    assert job["exit_code"] == "0:0" and job["run_directory"] == str(previous)
    if task == "fit":
        assert report["admission"]
    pm = json.loads((previous/"manifest.json").read_text())
    for name in ("process.py", "models.py", "fit.py", "audit.py", "PROTOCOL.md"):
        assert sha(run/name) == pm["sha256"][name], "checked scientific source changed"
    extra["target"] = {
        key: dict(path=str(p), sha256=sha(p))
        for key, p in (("manifest", previous/"manifest.json"),
                       ("report", previous/"report.json"),
                       ("allocation", previous/"allocation_check.json"),
                       ("accounting", Path(job["accounting_receipt"])))}
    gates.append(extra["target"]["report"])
gpu = task == "fit"
fit_seconds = (min(540, max(120, 60*math.ceil(
    (report["complete_fit_seconds_upper_surrogate"]+30)/60))) if gpu else None)
request = dict(account="rrg-lajoiepy_gpu" if gpu else "rrg-lajoiepy_cpu",
               partition="gpubase_bygpu_b1" if gpu else "cpubase_bycore_b1",
               cpus=2 if gpu else 1, gpus=int(gpu), wall_seconds=fit_seconds if gpu else 180,
               memory_gib=16 if gpu else 4)
cpu_mask = '' if gpu else 'export CUDA_VISIBLE_DEVICES=""\n'
(run/"job.sh").write_text(f"""#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {ROOT}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8
{cpu_mask}python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u -c 'import faulthandler,runpy,time; print("F3 entrypoint", time.monotonic(), flush=True); faulthandler.dump_traceback_later(60, repeat=False); runpy.run_path("{run}/{task}.py", run_name="__main__")'
""")
manifest = dict(milestone="portfolio_fourier_amortization_v2", task=task,
                kind="gpu" if gpu else "cpu", protocol_sha256=sha(run/"PROTOCOL.md"),
                authorization_sha256=ledger["portfolio_programme"]["authorization_sha256"],
                output_directory=str(out), references={}, gate_reports=gates,
                request=request, **extra,
                runtime_rationale="CPU180s correctness/data/profile including import overhead; "
                                  "fixed9x1000fit admitted only by CPU surrogate including evaluation, "
                                  "serialization and90s overhead; maximum540sGPU then180sCPUaudit. "
                                  "150/500/150s runner guards, stage .18GPU/.50CPU, global4/12.",
                sha256={p.name: sha(p) for p in run.iterdir() if p.is_file()},
                created_files=["scratch:generateddata,queries,allcheckpoints,predictions,metrics,dependencies",
                               "home:immutable package, allocation/scheduler/accounting receipts,logs,reports"])
assert manifest["protocol_sha256"] == experiment["protocol_sha256"]
(run/"manifest.json").write_text(json.dumps(manifest, indent=2))
print(run)
