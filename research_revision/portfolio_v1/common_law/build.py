"""Freeze F10 only; all submissions use the locked existing coordinator."""
import datetime
import hashlib
import json
import os
import shutil
import sys
import uuid
from pathlib import Path

ROOT = Path("/home/euhid/qiwm_nibi/research_revision")
SOURCE = ROOT/"portfolio_v1/common_law"
F1 = ROOT/"runs/portfolio_filter_profile_20261020T095218Z_e5d57706"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
task = sys.argv[1]
assert task in ("produce", "audit")
ledger = json.loads((ROOT/"pilot_budget.json").read_text())
stage = next(e for e in ledger["portfolio_programme"]["experiments"]
             if e["milestone"] == "portfolio_common_law_v1")
name = "portfolio_common_law_"+task+"_"+datetime.datetime.now(
    datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")+"_"+uuid.uuid4().hex[:8]
run, out = ROOT/"runs"/name, Path("/scratch/euhid/qiwm_nibi/runs")/name
for p in (run, out):
    assert p.parent.resolve() == p.parent and p.parent.stat().st_uid == os.getuid()
    p.mkdir()
for d in ("tmp", "cache", "mpl"):
    (run/d).mkdir()
for f in ("PROTOCOL.md", "common_models.py", "independent.py", "profile_common.py",
          "audit_common.py", "build.py"):
    shutil.copyfile(SOURCE/f, run/f)
for f in ("models.py", "verify_allocation.py", "installed_client_evidence.json"):
    shutil.copyfile(F1/f, run/f)
for f in ("scheduler_preflight.py", "approved_routing.py", "budget_scopes.py",
          "adaptive_coordinator.py", "adaptive_round_contract.py", "portfolio_contract.py"):
    shutil.copyfile(ROOT/"scripts"/f, run/f)
fr = json.loads((F1/"report.json").read_text())
data = next(f for f in fr["created_files"] if Path(f["path"]).name == "data.pt")
assert sha(data["path"]) == data["sha256"]
refs = {"data": dict(path=data["path"], sha256=data["sha256"])}
extra, gates = {}, list(stage["prerequisite_reports"])
if task == "audit":
    target = Path(sys.argv[2])
    assert target.resolve() == target and target.is_relative_to(ROOT/"runs")
    report = json.loads((target/"report.json").read_text())
    assert report["status"] == "passed"
    job = next(j for j in ledger["jobs"] if j["job_id"] == report["job_id"])
    assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED"
    assert job["exit_code"] == "0:0"
    extra["target"] = dict(job_id=job["job_id"])
    for label, p in (("manifest", target/"manifest.json"), ("report", target/"report.json"),
                     ("allocation", target/"allocation_check.json"),
                     ("accounting", Path(job["accounting_receipt"]))):
        extra["target"][label] = dict(path=str(p), sha256=sha(p))
    gates.append(extra["target"]["report"])
(run/"job.sh").write_text(f"""#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {ROOT}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES=""
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {out}/dependencies.json
python -u {run}/{'profile_common' if task == 'produce' else 'audit_common'}.py
""")
m = dict(milestone="portfolio_common_law_v1", task=task, kind="cpu",
         protocol_sha256=sha(run/"PROTOCOL.md"),
         authorization_sha256=ledger["portfolio_programme"]["authorization_sha256"],
         output_directory=str(out), references=refs, **extra,
         request=dict(account="rrg-lajoiepy_cpu", partition="cpubase_bycore_b1",
                      cpus=1, gpus=0, wall_seconds=120 if task == "produce" else 60, memory_gib=8),
         runtime_rationale="Nine25-update CPU fixtures plus controlled-word/gradient checks; F6 13.5ms smallcomplex update.90srunner/120srequest.Independent audit50srunner/60srequest,no fits.",
         gate_reports=gates, sha256={p.name: sha(p) for p in run.iterdir() if p.is_file()},
         created_files=["scratch:18small initial/final pt files,dependencies,report (<5MiB); failure evidence if any",
                        "home:scheduler/allocation/accounting receipts,log,compact report"])
assert m["protocol_sha256"] == stage["protocol_sha256"]
(run/"manifest.json").write_text(json.dumps(m, indent=2))
print(run)
