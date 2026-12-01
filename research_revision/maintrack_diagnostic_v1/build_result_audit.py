"""Prepare a CPU saved-tensor audit after a successful, accounted diagnostic."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import shutil
import sys
import uuid

root = Path("/home/euhid/qiwm_nibi/research_revision")
source = root / "maintrack_diagnostic_v1"
target = Path(sys.argv[1])
assert target.resolve() == target and target.is_relative_to(root / "runs")
original = json.loads((target / "manifest.json").read_text())
target_output = Path(original["output_directory"])
assert target_output.resolve() == target_output and target_output.is_relative_to(Path("/scratch/euhid/qiwm_nibi/runs"))
report = json.loads((target_output / "report.json").read_text())
assert report["status"] == "passed" and (target_output / "gates.json").is_file()
ledger = json.loads((root / "pilot_budget.json").read_text())
job = next(j for j in ledger["jobs"] if j["job_id"] == report["job_id"])
assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED" and job["exit_code"] == "0:0"
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
name = "maintrack_audit_" + stamp + "_" + uuid.uuid4().hex[:8]
run = root / "runs" / name
output = Path("/scratch/euhid/qiwm_nibi/runs") / name
for path in (run, output):
    assert path.parent.resolve() == path.parent and path.parent.stat().st_uid == os.getuid()
    path.mkdir()
for name in ("tmp", "mpl", "cache", "cuda", "triton"):
    (run / name).mkdir()
for name in ("verify_results.py", "build_result_audit.py", "submit.py"):
    assert (source / name).resolve() == source / name
    shutil.copyfile(source / name, run / name)
for name in ("latent_core.py", "models.py", "evaluate_gates.py", "verify_allocation.py",
             "installed_client_evidence.json", "PROTOCOL.md", "config.json"):
    shutil.copyfile(target / name, run / name)
for name in ("scheduler_preflight.py", "approved_routing.py", "budget_scopes.py"):
    shutil.copyfile(root / "scripts" / name, run / name)
(run / "job.sh").write_text(f"""#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {root}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg CUDA_CACHE_PATH={run}/cuda TRITON_CACHE_DIR={run}/triton
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {output}/dependencies.json
python -u {run}/verify_results.py {output}
""")
sha = lambda path: hashlib.sha256(Path(path).read_bytes()).hexdigest()
manifest = {
    "milestone": "maintrack_diagnostic_v1", "kind": "cpu",
    "request": {"account": "rrg-lajoiepy_cpu", "partition": "cpubase_bycore_b1",
                "cpus": 1, "gpus": 0, "wall_seconds": 120, "memory_gib": 8},
    "output_directory": str(output),
    "runtime_rationale": "Read-only saved-tensor hashes/metric reductions for14small fits, no forwards/training.2minutes includes module imports and bounded artifact IO.",
    "audit_target": {"run": str(target), "manifest_sha256": sha(target / "manifest.json"),
                     "report_sha256": sha(target_output / "report.json"),
                     "gates_sha256": sha(target_output / "gates.json")},
    "gate_reports": [],
    "sha256": {p.name: sha(p) for p in run.iterdir() if p.is_file()},
    "created_files": ["scratch:report.json", "scratch:dependencies.json", "allocation_check.json",
                      "slurm.out", "scheduler_preflight.json", "submission.json", "accounting_*.json"],
}
(run / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(run)
