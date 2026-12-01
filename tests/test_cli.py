"""One-step end-to-end CPU execution on a public synthetic test fixture only."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import qiwm_nibi.data as data_module


def test_cpu_cli_records_all_assignments_and_separate_provenance():
    root = Path(data_module.__file__).resolve().parents[2]
    incoming = root / "data/incoming"
    directory = Path(tempfile.mkdtemp(prefix=".cpu-test-cli-", dir=incoming))
    try:
        manifest = {"schema_version": 1, "implementation": "qiwm_nibi_new", "purpose": "development_only",
                    "contains_fir_registered_data": False, "dataset_id": "synthetic_cpu_correctness_fixture",
                    "d": 17, "n_slots": 2, "absent_label": 16, "slot_names": ["fixture0", "fixture1"],
                    "label_meanings": {str(i): ("absent" if i == 16 else f"fixture label {i}") for i in range(17)},
                    "split_provenance": "Public deterministic unit-test fixture, not a user dataset or scientific result.",
                    "rows": {"train": 4096, "validation": 4096}}
        (directory / "dataset.json").write_text(json.dumps(manifest))
        for split in ("train", "validation"):
            (directory / f"{split}.csv").write_text("sample_id,z0,z1\n" + "".join(
                f"{split}_{i},{i % 2},{1 - i % 2}\n" for i in range(4096)))
        config = json.loads((root / "configs/gpu_validation.json").read_text())
        config["steps"] = 1
        config["purpose"] = "synthetic_cpu_correctness_only"
        config["request"] = {"gpus": 0, "allocation": "included in CPU correctness test job"}
        (directory / "cpu_config.json").write_text(json.dumps(config))
        env = os.environ.copy()
        env["PYTHONPATH"] = str(root / "src")
        completed = subprocess.run([sys.executable, "-m", "qiwm_nibi.train", "--dataset", str(directory),
                                    "--config", str(directory / "cpu_config.json"), "--device", "cpu"],
                                   cwd=root, env=env, capture_output=True, text=True, timeout=120)
        assert completed.returncode == 0, completed.stdout + completed.stderr
        result = Path(completed.stdout.strip().splitlines()[-1].split(": ", 1)[1])
        assert result.is_relative_to(root / "results")
        summary = json.loads((result / "summary.json").read_text())
        assert summary["implementation"] == "qiwm_nibi_new"
        assert summary["dataset"]["dataset_id"] == "synthetic_cpu_correctness_fixture"
        assert summary["device"] == "cpu" and summary["config"]["request"]["gpus"] == 0
        assert summary["failed_runs"] == 0 and len(summary["results"]) == 8
        for seed in (0, 1):
            rows = [json.loads((result / f"{arm}_seed{seed}/result.json").read_text()) for arm in config["arms"]]
            assert len({row["train_batch_sha256"] for row in rows}) == 1
            assert all(row["steps"] == 1 and row["status"] == "OK" for row in rows)
        # Retain explicit test-run evidence; never present it as user-data validation.
        (root / "logs/cpu_cli_smoke_result_path.txt").write_text(str(result) + "\n")
    finally:
        assert directory.parent == incoming and directory.name.startswith(".cpu-test-cli-")
        shutil.rmtree(directory)
