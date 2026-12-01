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
SOURCE = ROOT/"portfolio_v2/fourier_oracle"
BASE = ROOT/"runs/portfolio_visual_interface_audit_20261020T182748Z_24d6291c"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
task = sys.argv[1]
assert task in ("checks", "fit", "audit")
ledger = json.loads((ROOT/"pilot_budget.json").read_text())
experiment = next(e for e in ledger["portfolio_programme"]["experiments"]
                  if e["milestone"] == "portfolio_fourier_oracle_v2")
name = "portfolio_fourier_oracle_"+task+"_"+datetime.datetime.now(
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
        assert report["admission"] and report["audit_admission"]
    pm = json.loads((previous/"manifest.json").read_text())
    for name in ("core.py", "process.py", "models.py", "fit.py", "audit.py", "checks.py", "runtime.py", "PROTOCOL.md"):
        assert sha(run/name) == pm["sha256"][name], "checked scientific source changed"
    extra["target"] = {
        key: dict(path=str(p), sha256=sha(p))
        for key, p in (("manifest", previous/"manifest.json"),
                       ("report", previous/"report.json"),
                       ("allocation", previous/"allocation_check.json"),
                       ("accounting", Path(job["accounting_receipt"])))}
    gates.append(extra["target"]["report"])
anchor=ROOT/'runs/portfolio_fourier_amortization_fit_20261020T185939Z_acadf798'
aj=next(j for j in ledger['jobs'] if j['job_id']=='24687325')
assert aj['status']=='accounted' and aj['scheduler_state']=='COMPLETED'
extra['anchor']={key:dict(path=str(p),sha256=sha(p)) for key,p in [('manifest',anchor/'manifest.json'),('report',anchor/'report.json'),('allocation',anchor/'allocation_check.json'),('accounting',Path(aj['accounting_receipt']))]}
closure=ROOT/'reviews/portfolio_f3_final_qualified_disposition_20261021T034816Z.json'
assert json.loads(closure.read_text())['scientific_validation_passed'] is False
references={'qualified_closure':dict(path=str(closure),sha256=sha(closure))}
seconds=120 if task=='checks' else 120 if task=='audit' else report['fit_wall_seconds']
assert 0<seconds<=300
request=dict(account='rrg-lajoiepy_cpu',partition='cpubase_bycore_b1',cpus=1,gpus=0,wall_seconds=seconds,memory_gib=4)
gpu=False
cpu_mask='export CUDA_VISIBLE_DEVICES=""\n'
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
manifest = dict(milestone="portfolio_fourier_oracle_v2", task=task,
                kind="gpu" if gpu else "cpu", protocol_sha256=sha(run/"PROTOCOL.md"),
                authorization_sha256=ledger["portfolio_programme"]["authorization_sha256"],
                output_directory=str(out), references=references, gate_reports=gates,
                request=request, **extra,
                runtime_rationale="CPU120sprofile with60spostimportguard; fitceil60(40+2*measuredfullwork) atmost300s; audit120s80sguard. NoGPU. Stage .20CPUh fromglobal4/12; originalF3failedclosure preserved.",
                sha256={p.name: sha(p) for p in run.iterdir() if p.is_file()},
                created_files=["scratch:generateddata,queries,allcheckpoints,predictions,metrics,dependencies",
                               "home:immutable package, allocation/scheduler/accounting receipts,logs,reports"])
assert manifest["protocol_sha256"] == experiment["protocol_sha256"]
(run/"manifest.json").write_text(json.dumps(manifest, indent=2))
print(run)
