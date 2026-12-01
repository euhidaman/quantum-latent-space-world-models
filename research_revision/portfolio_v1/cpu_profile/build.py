"""Prepare immutable F6 package; no submission or numerical execution."""
import datetime
import hashlib
import json
import os
import shutil
import sys
import uuid
from pathlib import Path

ROOT = Path("/home/euhid/qiwm_nibi/research_revision")
SOURCE = ROOT / "portfolio_v1/cpu_profile"
F1 = ROOT / "runs/portfolio_filter_profile_20261020T095218Z_e5d57706"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
task = sys.argv[1]
assert task in ("produce", "audit")
ledger = json.loads((ROOT / "pilot_budget.json").read_text())
stage = next(e for e in ledger["portfolio_programme"]["experiments"]
             if e["milestone"] == "portfolio_cpu_profile_v1")
name = "portfolio_cpu_profile_" + task + "_" + datetime.datetime.now(
    datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8]
run, out = ROOT / "runs" / name, Path("/scratch/euhid/qiwm_nibi/runs") / name
for p in (run, out):
    assert p.parent.resolve() == p.parent and p.parent.stat().st_uid == os.getuid()
    p.mkdir()
for d in ("tmp", "cache", "mpl"):
    (run / d).mkdir()
for f in ("PROTOCOL.md", "cpu_profile.py", "build.py"):
    shutil.copyfile(SOURCE / f, run / f)
for f in ("models.py", "verify_allocation.py", "installed_client_evidence.json"):
    shutil.copyfile(F1 / f, run / f)
for f in ("scheduler_preflight.py", "approved_routing.py", "budget_scopes.py",
          "adaptive_coordinator.py", "adaptive_round_contract.py", "portfolio_contract.py"):
    shutil.copyfile(ROOT / "scripts" / f, run / f)
fm = json.loads((F1 / "manifest.json").read_text())
assert sha(run / "models.py") == fm["sha256"]["models.py"]
fr = json.loads((F1 / "report.json").read_text())
refs = {}


def ref(label, path):
    path = Path(path)
    assert path.resolve() == path and (path.is_relative_to(ROOT) or path.is_relative_to(
        Path("/scratch/euhid/qiwm_nibi")))
    refs[label] = dict(path=str(path), sha256=sha(path))


for label, path in (("gpu_report", F1 / "report.json"),
                    ("gpu_manifest", F1 / "manifest.json"),
                    ("gpu_dependencies", Path(fm["output_directory"]) / "dependencies.json")):
    ref(label, path)
for item in fr["created_files"]:
    p = Path(item["path"])
    assert sha(p) == item["sha256"]
    if p.name == "data.pt":
        ref("data", p)
    elif p.suffix == ".pt":
        ref(p.stem.replace("_profile", "_final"), p)
extra, gates = {}, list(stage["prerequisite_reports"])
if task == "audit":
    target = Path(sys.argv[2])
    assert target.resolve() == target and target.is_relative_to(ROOT / "runs")
    rep = json.loads((target / "report.json").read_text())
    assert rep["status"] == "passed"
    job = next(j for j in ledger["jobs"] if j["job_id"] == rep["job_id"])
    assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED" and job["exit_code"] == "0:0"
    extra["target"] = {"job_id": job["job_id"]}
    for label, p in (("manifest", target / "manifest.json"), ("report", target / "report.json"),
                     ("allocation", target / "allocation_check.json"),
                     ("accounting", Path(job["accounting_receipt"]))):
        extra["target"][label] = dict(path=str(p), sha256=sha(p))
    gates.append(extra["target"]["report"])
(run / "job.sh").write_text(f"""#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {ROOT}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES=""
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u {run}/cpu_profile.py
""")
m = dict(milestone="portfolio_cpu_profile_v1", task=task, kind="cpu",
         protocol_sha256=sha(run / "PROTOCOL.md"),
         authorization_sha256=ledger["portfolio_programme"]["authorization_sha256"],
         output_directory=str(out), references=refs,
         request=dict(account="rrg-lajoiepy_cpu", partition="cpubase_bycore_b1",
                      cpus=1, gpus=0, wall_seconds=60, memory_gib=8),
         runtime_rationale="Four tiny25-update CPU fixtures, or no-training saved-output audit; runner45s/request60s. No encoder, raw images or development evaluation.",
         gate_reports=gates, **extra,
         sha256={p.name: sha(p) for p in run.iterdir() if p.is_file()},
         created_files=["scratch: four tiny CPU checkpoints, report/dependencies <5MiB",
                        "home: scheduler/allocation/accounting receipts and log"])
assert m["protocol_sha256"] == stage["protocol_sha256"]
(run / "manifest.json").write_text(json.dumps(m, indent=2))
print(run)
