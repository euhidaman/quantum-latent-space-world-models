# Developer handoff

## First session

Follow the root [quick start](../README.md#quick-start). Read
[`models.py`](../src/qiwm_nibi/models.py) alongside
[`test_correctness.py`](../tests/test_correctness.py), then inspect the belief
modules and their tests. Use the analytic example to see the output format before
working with external data.

The checked-in empty `data/incoming/`, `results/`, and `logs/` directories support
the existing CLI test. Keep them when packaging a checkout. Generated contents
are ignored by Git.

## Local commands

Run these from the repository root after installing the editable package:

```bash
# All portable core tests
python -m pytest -q

# Numerical construction checks
python -m pytest tests/test_correctness.py -q

# Analytic example; no training or downloads
python examples/belief_demo.py

# Validate a dataset you have supplied
python -m qiwm_nibi.check_data data/incoming/two_slot_v1

# Check that preserved scientific Python sources match the release manifest
python scripts/verify_source_integrity.py
```

The CLI integration test executes a one-step run for each of four arms and two
seeds on a deterministic synthetic fixture. It writes ignored result records and
checkpoints. This is engineering validation, not a new scientific experiment.

## Data contract

See [DATASETS.md](../DATASETS.md) and
[`configs/dataset.example.json`](../configs/dataset.example.json). A dataset
directory contains `dataset.json`, `train.csv`, and `validation.csv`. CSV rows
declare `sample_id,z0,z1`; both splits must have unique sample identifiers, valid
category labels, and truthful metadata. The bounded training recipe expects
4,096 rows per split.

The loader rejects symlinked inputs, inconsistent metadata, reused identifiers,
and protected-data provenance. It does not download datasets. The template is
not a dataset and must be completed before validation.

## Training interface

The preserved trainer is intentionally constrained to the recorded four-arm,
two-seed recipe. It is not a general hyperparameter-search framework.

```bash
python -m qiwm_nibi.train \
  --dataset data/incoming/two_slot_v1 \
  --config configs/gpu_validation.json \
  --device cpu
```

This command runs real training when valid local data is present. The configuration
filename reflects its historical GPU proposal; `--device` controls the actual
execution device. Select a suitable machine and inspect the configuration first.
CUDA use requires an appropriate PyTorch installation and explicit `--device cuda`.

Each run records input/source hashes, settings, per-arm/per-seed outcomes, curves,
and checkpoints under `results/`. Failed assignments remain in the summary.

## Where to make changes

| Goal | Start here | Validation |
| --- | --- | --- |
| Extend two-slot model behavior | `src/qiwm_nibi/models.py` | Correctness and training tests |
| Change belief operations | `belief.py`, `classical_belief.py` | Belief and adjacent-update tests |
| Adjust data validation | `data.py` | Data rejection tests and CLI test |
| Inspect learned dynamics | `research_revision/portfolio_v2/local_dynamics/` | Read protocol, report, and independent replay first |
| Investigate hidden memory | `research_revision/portfolio_v2/multiscale_memory/` | Read resource-stop report before planning execution |
| Port historical launchers | `research_revision/scripts/` and study runtimes | Explicit paths, assets, scheduler, and cost review |

`pytest` defaults to `tests/`. Tests in `research_revision/` can depend on omitted
checkpoints and cluster paths; they are not included in the portable suite.

## Integration work still needed

Historical studies import sibling modules directly and contain fixed Nibi paths.
They need configuration-driven paths and separate dependency declarations before
they can become a portable experiment runner. The baseline also needs separately
obtained, licensed weights and matching asset receipts. Preserve source hashes,
data split rules, classical controls, and numerical tolerances when porting.

No pretrained model or raw result bundle is included. Reports are historical
records; reproducing them requires the original assets and run outputs or a
separately specified new experiment.
