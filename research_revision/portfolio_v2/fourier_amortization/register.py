"""Register the reviewed F3 scope atomically; does not reserve or submit resources."""
import datetime
import fcntl
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT = Path("/home/euhid/qiwm_nibi/research_revision")
sys.path.insert(0, str(ROOT/"scripts"))
from adaptive_coordinator import save

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
review = Path(sys.argv[1])
assert review.resolve() == review and review.is_relative_to(ROOT/"reviews")
assert "ACCEPT" in review.read_text()
name = "portfolio_fourier_amortization_v2"
protocol = ROOT/"portfolio_v2/fourier_amortization/PROTOCOL.md"
v2 = ROOT/"reviews/portfolio_v2_final_result_accept_20261020T183736Z.json"
accepted = json.loads(v2.read_text())
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
with (ROOT/"pilot_budget.lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    ledger = json.loads((ROOT/"pilot_budget.json").read_text())
    assert name not in ledger["milestones"]
    archive = ROOT/"archive"/("f3_registration_"+stamp)
    archive.mkdir()
    shutil.copyfile(ROOT/"pilot_budget.json", archive/"pilot_budget.json")
    shutil.copyfile(ROOT/"portfolio_v1/experiment_registry.json", archive/"experiment_registry.json")
    ledger["milestones"][name] = dict(
        ceilings=dict(gpu_hours=.18, cpu_core_hours=.50),
        existing_job_ids_excluded=[j["job_id"] for j in ledger["jobs"]],
        purpose="One fixed9-fit amortized predictive Fourier compression comparison and independent audit; no new assets")
    experiment = dict(
        milestone=name, state="frozen",
        hypothesis="Predictive supervision helps a Born-form compressor in owned recurrence; compare the same reconstruction-trained map and classical exponential/Fourier controls.",
        protocol_sha256=sha(protocol), permitted_tasks=["checks", "fit", "audit"],
        prerequisite_reports=accepted["reports"],
        result_acceptances=[dict(verdict="ACCEPT", review_path=str(v2),
                                 review_sha256=sha(v2), reports=accepted["reports"])],
        planned_request=dict(gpu_hours=.15, cpu_core_hours=.40),
        registered_utc=stamp, material_review=str(review),
        material_review_sha256=sha(review))
    ledger["portfolio_programme"]["experiments"].append(experiment)
    save(ledger)
    registry = json.loads((ROOT/"portfolio_v1/experiment_registry.json").read_text())
    registry["experiments"] = ledger["portfolio_programme"]["experiments"]
    pending = ROOT/"portfolio_v1/experiment_registry.pending.json"
    with pending.open("x") as f:
        json.dump(registry, f, indent=2)
    pending.replace(ROOT/"portfolio_v1/experiment_registry.json")
print(json.dumps(experiment, indent=2))
