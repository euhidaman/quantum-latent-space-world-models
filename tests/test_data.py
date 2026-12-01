import json
from pathlib import Path
import shutil
import tempfile
import pytest
import qiwm_nibi.data as data_module
from qiwm_nibi.data import load_dataset


@pytest.fixture
def local_dataset():
    incoming = Path(data_module.__file__).resolve().parents[2] / "data/incoming"
    directory = Path(tempfile.mkdtemp(prefix=".cpu-test-", dir=incoming))
    manifest = {"schema_version": 1, "implementation": "qiwm_nibi_new", "purpose": "development_only",
                "contains_fir_registered_data": False, "dataset_id": "cpu-fixture-only",
                "d": 17, "n_slots": 2, "absent_label": 16, "slot_names": ["left", "right"],
                "label_meanings": {str(i): ("absent" if i == 16 else f"test label {i}") for i in range(17)},
                "split_provenance": "deterministic public analytic unit-test fixture; no real dataset",
                "rows": {"train": 2, "validation": 2}}
    (directory / "dataset.json").write_text(json.dumps(manifest))
    for split in ("train", "validation"):
        (directory / f"{split}.csv").write_text(f"sample_id,z0,z1\n{split}_0,0,1\n{split}_1,1,0\n")
    yield directory
    # Only this fixture's newly-created, owned temporary directory is removed.
    assert directory.parent == incoming and directory.name.startswith(".cpu-test-")
    shutil.rmtree(directory)


def test_local_csv_contract_and_hashes(local_dataset):
    result = load_dataset(local_dataset)
    assert result["train"].tolist() == [[0, 1], [1, 0]]
    assert all(len(v) == 64 for v in result["hashes"].values())


def test_rejects_cross_split_ids(local_dataset):
    p = local_dataset / "validation.csv"
    p.write_text(p.read_text().replace("validation_0", "train_0"))
    with pytest.raises(ValueError, match="disjoint"):
        load_dataset(local_dataset)


@pytest.mark.parametrize("label", ["17", "-1", "1.0", "01", "", "unseen"])
def test_rejects_undefined_labels(local_dataset, label):
    p = local_dataset / "train.csv"
    p.write_text(f"sample_id,z0,z1\ntrain_0,{label},1\ntrain_1,1,0\n")
    with pytest.raises(ValueError, match="canonical"):
        load_dataset(local_dataset)


def test_rejects_wrong_row_count(local_dataset):
    p = local_dataset / "train.csv"
    p.write_text("sample_id,z0,z1\ntrain_0,0,1\n")
    with pytest.raises(ValueError, match="row count"):
        load_dataset(local_dataset)


def test_rejects_template_metadata(local_dataset):
    p = local_dataset / "dataset.json"
    manifest = json.loads(p.read_text()); manifest["label_meanings"]["0"] = "REPLACE_ME"
    p.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="template"):
        load_dataset(local_dataset)


@pytest.mark.parametrize("field,value", [("purpose", "holdout"), ("contains_fir_registered_data", True)])
def test_rejects_holdout_or_fir_declarations(local_dataset, field, value):
    p = local_dataset / "dataset.json"
    manifest = json.loads(p.read_text()); manifest[field] = value
    p.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="non-Fir development"):
        load_dataset(local_dataset)


def test_rejects_files_outside_the_new_data_root(tmp_path):
    with pytest.raises(ValueError, match="local copies"):
        load_dataset(tmp_path)


def test_rejects_symlinked_input(local_dataset):
    p = local_dataset / "train.csv"
    p.rename(local_dataset / "saved.csv")
    p.symlink_to(local_dataset / "saved.csv")
    with pytest.raises(ValueError, match="regular user-owned"):
        load_dataset(local_dataset)
