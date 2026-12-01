"""Prepare one immutable V2 task; no numerical imports or submissions."""
import datetime
import hashlib
import json
import os
import shutil
import sys
import uuid
from pathlib import Path

ROOT = Path("/home/euhid/qiwm_nibi/research_revision")
SOURCE = ROOT/"portfolio_v2/visual_interface"
BASE = ROOT/"runs/portfolio_common_em_produce_20261020T143803Z_22c5537e"
OFFICIAL = ROOT/"sources/jepa-wms-13cf1d9c7e476f53c17714d2e0f1dc239a883ce0"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
task = sys.argv[1]
assert task in ("checks", "checks_profiled", "produce", "audit")
ledger = json.loads((ROOT/"pilot_budget.json").read_text())
experiment = next(e for e in ledger["portfolio_programme"]["experiments"]
                  if e["milestone"] == "portfolio_visual_interface_v2")
name = ("portfolio_visual_interface_"+task+"_"+
        datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")+
        "_"+uuid.uuid4().hex[:8])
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
shutil.copyfile(ROOT/"baseline/offline_wall.py", run/"offline_wall.py")
shutil.copyfile(OFFICIAL/"evals/simu_env_planning/envs/wall_env/envs/wall.py",
                run/"official_wall_source.py")
assert sha(run/"official_wall_source.py") == "b7e1ae48a5d3c63497605d4dd7ed63f1f19dcbdbb44574d227b9e268a39ba463"
for name in ("verify_allocation.py", "installed_client_evidence.json"):
    shutil.copyfile(BASE/name, run/name)
for name in ("scheduler_preflight.py", "approved_routing.py", "budget_scopes.py",
             "adaptive_coordinator.py", "adaptive_round_contract.py",
             "portfolio_contract.py"):
    shutil.copyfile(ROOT/"scripts"/name, run/name)
references = {}
for p in (
    OFFICIAL/"SOURCE_MANIFEST.json",
    ROOT/"sources/dinov2-7764ea0f912e53c92e82eb78a2a1631e92725fc8/SOURCE_MANIFEST.json",
    ROOT/"sources/transformers-conversion-41aef33758ae166291d72bc381477f2db84159cf/SOURCE_MANIFEST.json",
    ROOT/"runs/encoder_assets_20261019T102219Z_be247d04/model.safetensors.receipt.json",
):
    references[str(p.relative_to(ROOT))] = dict(path=str(p), sha256=sha(p))
gates = list(experiment["prerequisite_reports"])
extra = {}
if task in ("produce", "audit"):
    previous = Path(sys.argv[2])
    assert previous.resolve() == previous and previous.is_relative_to(ROOT/"runs")
    report = json.loads((previous/"report.json").read_text())
    assert report["status"] == "passed"
    assert report["task"] in (("checks", "checks_profiled") if task == "produce" else ("produce",))
    job = next(j for j in ledger["jobs"] if j["job_id"] == report["job_id"])
    assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED"
    assert job["exit_code"] == "0:0" and job["run_directory"] == str(previous)
    if task == "produce":
        assert report["admission"]
    pm = json.loads((previous/"manifest.json").read_text())
    for name in ("core.py", "audit_math.py", "PROTOCOL.md", "official_wall_source.py"):
        assert sha(run/name) == pm["sha256"][name], "checked material implementation changed"
    extra["target"] = {
        key: dict(path=str(p), sha256=sha(p))
        for key, p in (
            ("manifest", previous/"manifest.json"), ("report", previous/"report.json"),
            ("allocation", previous/"allocation_check.json"),
            ("accounting", Path(job["accounting_receipt"])))}
    gates.append(extra["target"]["report"])
gpu = task == "produce"
request = dict(account="rrg-lajoiepy_gpu" if gpu else "rrg-lajoiepy_cpu",
               partition="gpubase_bygpu_b1" if gpu else "cpubase_bycore_b1",
               cpus=2 if gpu else 1, gpus=int(gpu),
               wall_seconds=240 if gpu else 60 if task == "checks" else 180 if task == "audit" else 120,
               memory_gib=16 if gpu else 4)
entrypoint = "checks" if task == "checks_profiled" else task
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
python -u -c 'import faulthandler,runpy,time; print("V2 entrypoint", time.monotonic(), flush=True); faulthandler.dump_traceback_later(30, repeat=False); runpy.run_path("{run}/{entrypoint}.py", run_name="__main__")' 
""")
manifest = dict(
    milestone="portfolio_visual_interface_v2", task=task, kind="gpu" if gpu else "cpu",
    protocol_sha256=sha(run/"PROTOCOL.md"),
    authorization_sha256=ledger["portfolio_programme"]["authorization_sha256"],
    output_directory=str(out), references=references, gate_reports=gates,
    request=request, **extra,
    runtime_rationale="V2 local pinned DINO: CPU four-frame correctness/load and Gram profile first; "
                      "756-frame GPU encoding, two fixed FP64 ridge fits and <400MiB write under "
                      "240s/200s guard; audit four CPU frames plus full saved-array replay120s/100s. "
                      "CPU measured admission required before producer. RESOURCE_ADMISSION.md supersedes audit request to180s after measured import overhead; scientific protocol unchanged.",
    sha256={p.name: sha(p) for p in run.iterdir() if p.is_file()},
    created_files=["scratch:images,features,states,actions,probes,predictions,metrics,dependencies",
                   "home:immutable package,scheduler/allocation/accounting receipts,logs,compactreport"])
assert manifest["protocol_sha256"] == experiment["protocol_sha256"]
(run/"manifest.json").write_text(json.dumps(manifest, indent=2))
print(run)
