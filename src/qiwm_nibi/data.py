"""Local development labels only. No downloads, checkpoint loads or holdouts."""
from __future__ import annotations
import csv
import hashlib
import json
from pathlib import Path
import torch


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_dataset(directory: Path) -> dict:
    directory = directory.resolve(strict=True)
    project = Path(__file__).resolve().parents[2]
    incoming = (project / "data/incoming").resolve()
    if not directory.is_relative_to(incoming):
        raise ValueError("datasets must be local copies under qiwm_nibi/data/incoming")
    files = {name: directory / name for name in ("dataset.json", "train.csv", "validation.csv")}
    for path in files.values():
        if path.is_symlink() or not path.is_file() or path.stat().st_uid != __import__("os").getuid():
            raise ValueError(f"requires a regular user-owned file: {path}")
    manifest = json.loads(files["dataset.json"].read_text())
    if manifest.get("schema_version") != 1 or manifest.get("implementation") != "qiwm_nibi_new":
        raise ValueError("unsupported manifest or missing new-implementation namespace")
    if manifest.get("purpose") != "development_only" or manifest.get("contains_fir_registered_data") is not False:
        raise ValueError("only explicitly declared non-Fir development data is accepted")
    if manifest.get("d") != 17 or manifest.get("n_slots") != 2 or manifest.get("absent_label") != 16:
        raise ValueError("the specified experiment has two fixed slots and 17 labels, absent=16")
    if not isinstance(manifest.get("dataset_id"), str) or not manifest["dataset_id"] or "REPLACE" in manifest["dataset_id"]:
        raise ValueError("dataset_id is required")
    if (not isinstance(manifest.get("slot_names"), list) or len(manifest["slot_names"]) != 2
        or not all(isinstance(v, str) and v and "REPLACE" not in v for v in manifest["slot_names"])
        or len(set(manifest["slot_names"])) != 2):
        raise ValueError("two distinct fixed slot names are required")
    if not isinstance(manifest.get("label_meanings"), dict) or set(manifest["label_meanings"]) != {str(i) for i in range(17)}:
        raise ValueError("provide explicit meanings, or 'unused', for labels 0..16")
    if not all(isinstance(v, str) and v and "REPLACE" not in v for v in manifest["label_meanings"].values()):
        raise ValueError("replace template label meanings with actual definitions or 'unused'")
    if manifest["label_meanings"]["16"].lower() != "absent":
        raise ValueError("label 16 must mean absent")
    if not isinstance(manifest.get("split_provenance"), str) or not manifest["split_provenance"] or "REPLACE" in manifest["split_provenance"]:
        raise ValueError("describe how independent development splits were produced")
    result = {"manifest": manifest, "hashes": {k: sha256(v) for k, v in files.items()}}
    ids = set()
    for split in ("train", "validation"):
        pairs = []
        with files[split + ".csv"].open(newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != ["sample_id", "z0", "z1"]:
                raise ValueError("CSV header must be exactly sample_id,z0,z1")
            for row in reader:
                if set(row) != {"sample_id", "z0", "z1"} or any(v is None for v in row.values()):
                    raise ValueError("each CSV row must contain exactly three fields")
                sid = row["sample_id"]
                if not sid or sid in ids:
                    raise ValueError("sample IDs must be nonempty and disjoint within/across splits")
                ids.add(sid)
                if row["z0"] not in {str(i) for i in range(17)} or row["z1"] not in {str(i) for i in range(17)}:
                    raise ValueError("labels must be canonical integers 0..16")
                if any(manifest["label_meanings"][row[k]].lower() == "unused" for k in ("z0", "z1")):
                    raise ValueError("sample contains a label declared unused")
                pairs.append([int(row["z0"]), int(row["z1"])])
        if not pairs or manifest.get("rows", {}).get(split) != len(pairs):
            raise ValueError("row count must be positive and match dataset.json")
        result[split] = torch.tensor(pairs, dtype=torch.long)
    return result
