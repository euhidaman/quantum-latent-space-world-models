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
SOURCE = ROOT/"portfolio_v2/fourier_adjudication"
BASE = ROOT/"runs/portfolio_visual_interface_audit_20261020T182748Z_24d6291c"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
task = sys.argv[1]
assert task == "adjudicate"
ledger = json.loads((ROOT/"pilot_budget.json").read_text())
experiment = next(e for e in ledger["portfolio_programme"]["experiments"]
                  if e["milestone"] == "portfolio_fourier_adjudication_v2")
name = "portfolio_fourier_adjudication_"+task+"_"+datetime.datetime.now(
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
previous = Path(sys.argv[2])
assert previous.resolve() == previous and previous.is_relative_to(ROOT/"runs")
report = json.loads((previous/"report.json").read_text())
assert report["status"] == "passed" and report["task"] == "fit"
job = next(j for j in ledger["jobs"] if j["job_id"] == report["job_id"])
assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED"
assert job["exit_code"] == "0:0" and job["run_directory"] == str(previous)
pm = json.loads((previous/"manifest.json").read_text())
assert sha(run/"process.py") == pm["sha256"]["process.py"]
if task == "audit":
    for name in ("produce.py", "audit.py", "PROTOCOL.md"):
        assert sha(run/name) == pm["sha256"][name]
extra["target"] = {
    key: dict(path=str(p), sha256=sha(p))
    for key, p in (("manifest", previous/"manifest.json"),
                   ("report", previous/"report.json"),
                   ("allocation", previous/"allocation_check.json"),
                   ("accounting", Path(job["accounting_receipt"]))) }
gates.append(extra["target"]["report"])
failed_run=ROOT/'runs/portfolio_fourier_amortization_audit_20261021T032008Z_3e545239'
failed_job=next(j for j in ledger['jobs'] if j['job_id']=='24718159')
assert failed_job['status']=='accounted' and failed_job['scheduler_state']=='FAILED'
failed_refs={
 'failed_'+key:dict(path=str(p),sha256=sha(p)) for key,p in
 [('manifest',failed_run/'manifest.json'),('report',failed_run/'report.json'),('allocation',failed_run/'allocation_check.json'),('accounting',Path(failed_job['accounting_receipt']))]}
diagnostic_run=ROOT/'runs/portfolio_fourier_numerics_diagnose_20261021T033633Z_a0c50aa4'
diag_job=next(j for j in ledger['jobs'] if j['job_id']=='24718806')
assert diag_job['status']=='accounted' and diag_job['scheduler_state']=='COMPLETED' and diag_job['exit_code']=='0:0'
extra['diagnostic']={key:dict(path=str(p),sha256=sha(p)) for key,p in
 [('manifest',diagnostic_run/'manifest.json'),('report',diagnostic_run/'report.json'),('allocation',diagnostic_run/'allocation_check.json'),('accounting',Path(diag_job['accounting_receipt']))]}
gpu = False
request = dict(account="rrg-lajoiepy_cpu", partition="cpubase_bycore_b1",
               cpus=1, gpus=0, wall_seconds=120, memory_gib=4)
cpu_mask = 'export CUDA_VISIBLE_DEVICES=""\n'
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
manifest = dict(milestone="portfolio_fourier_adjudication_v2", task=task,
                kind="gpu" if gpu else "cpu", protocol_sha256=sha(run/"PROTOCOL.md"),
                authorization_sha256=ledger["portfolio_programme"]["authorization_sha256"],
                output_directory=str(out), references=failed_refs, gate_reports=gates,
                request=request, **extra,
                runtime_rationale="Complete18model original NumPy replays plus all99checkpoint/reference/summary/bootstrap checks. Six-route108replaydiagnostic took46.38srunner82sallocation;120s1CPU90srunnerguard coversone-routework/startup. No fitting or criterion change.",
                sha256={p.name: sha(p) for p in run.iterdir() if p.is_file()},
                created_files=["scratch:KLdiagnostic arrays,component progress,replay summaries,dependencies",
                               "home:immutable package, allocation/scheduler/accounting receipts,logs,reports"])
assert manifest["protocol_sha256"] == experiment["protocol_sha256"]
(run/"manifest.json").write_text(json.dumps(manifest, indent=2))
print(run)
