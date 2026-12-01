"""Preserve compact descriptive summaries without changing frozen metrics."""
import csv
import hashlib
import json
from pathlib import Path
import statistics
import sys

root = Path("/home/euhid/qiwm_nibi/research_revision")
run = Path(sys.argv[1])
assert run.resolve() == run and run.is_relative_to(root / "runs")
report = json.loads((run / "report.json").read_text())
assert report["status"] == "passed"
rows = []
for rec in report["runs"]:
    if rec["phase"] != "development":
        continue
    for unit in rec["final"]["per_trajectory"]:
        if unit["split"] != "validation":
            continue
        for h in range(3):
            persistence = next(x for x in report["persistence"]["development"]["per_trajectory"]
                               if x["episode"] == unit["episode"])
            rows.append({"arm": rec["arm"], "seed": rec["seed"], "episode": unit["episode"],
                         "raw_horizon": (h + 1) * 5,
                         "feature_mse": unit["feature_mse"][h], "proprio_mse": unit["proprio_mse"][h],
                         "persistence_feature_mse": persistence["feature_mse"][h],
                         "persistence_proprio_mse": persistence["proprio_mse"][h]})
assert len(rows) == 72
with (run / "development_per_trajectory.csv").open("x", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
effects = []
for horizon in (5, 15):
    for endpoint in ("feature_mse", "proprio_mse"):
        for control in ("persistence", "absolute", "residual_blind"):
            by_episode = {}
            for row in rows:
                if row["arm"] != "residual" or row["raw_horizon"] != horizon:
                    continue
                if control == "persistence":
                    reference = row["persistence_" + endpoint]
                else:
                    reference = next(x[endpoint] for x in rows if
                                     x["arm"] == control and x["seed"] == row["seed"] and
                                     x["episode"] == row["episode"] and x["raw_horizon"] == horizon)
                by_episode.setdefault(row["episode"], []).append(reference - row[endpoint])
            averaged = {ep: statistics.mean(values) for ep, values in by_episode.items()}
            assert len(averaged) == 4 and all(len(v) == 2 for v in by_episode.values())
            effects.append({"control": control, "raw_horizon": horizon, "endpoint": endpoint,
                            "control_minus_residual_by_trajectory_averaged_over_seeds": averaged,
                            "mean": statistics.mean(averaged.values()),
                            "trajectory_min": min(averaged.values()), "trajectory_max": max(averaged.values()),
                            "sample_sd_across_four_trajectories": statistics.stdev(averaged.values())})
summary = {"report_sha256": hashlib.sha256((run / "report.json").read_bytes()).hexdigest(),
           "summary_code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "effects": effects,
           "interpretation": "Positive control-minus-residual favors residual; 4 reused trajectories, 2 seeds. Descriptive SD/range, not independent 8-unit confidence or significance."}
with (run / "descriptive_effects.json").open("x") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(effects, indent=2))
