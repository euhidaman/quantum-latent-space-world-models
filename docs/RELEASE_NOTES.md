# Developer handoff — 1 December 2026

## Publication scope

This is a separate source repository prepared from the `qiwm_nibi` project.
The working research directory and its existing outputs remain unchanged.
Original project authorship and commit attribution are **Euhid Aman**.

The release includes:

- The `qiwm_nibi` Python implementation, its core tests, and configurations.
- Mathematical specifications and selected research source, protocols, reports,
  bibliographies, and technical review records.
- Selected upstream source snapshots with their original licenses and manifests.
- A developer-oriented README, architecture diagram, example, handoff guide,
  installable package metadata, and CPU continuous integration workflow.

## Publication edits

Scientific implementation files are preserved byte-for-byte. The original
selection hashes are in [`source-manifest.json`](source-manifest.json).
Run `python scripts/verify_source_integrity.py` from the repository root to
check all 433 retained scientific and upstream Python source files.

Presentation and packaging changes include a new root README, research index,
package metadata, MIT license for original code, citation metadata, and contributor
guide. `DATASETS.md` now uses checkout-relative paths. Four historical review
documents omit reviewer attribution metadata while retaining their technical
findings. Operational authorization and monitoring records are excluded.

One existing test, `test_rejects_files_outside_the_new_data_root`, now uses
pytest's temporary directory instead of an author-specific absolute path. Its
rejection assertion is unchanged. This portability edit is intentionally outside
the scientific-source integrity check, which excludes `tests/`.

## Validation performed for this release

| Check | Result |
| --- | --- |
| Full core CPU suite | 67 passed in 22.35 seconds before the test-path portability edit |
| Data tests after the portability edit | 14 passed in 1.28 seconds |
| Analytic belief example | Both chain models returned total mass 1, TV 0, forbidden mass 0 |
| Scientific Python source integrity | 433 files matched the selected source hashes |
| Python distribution | Wheel built successfully with dependencies already present |

Local numerical checks used Python 3.11.5, PyTorch 2.7.1, NumPy 2.4.2, and
pytest 9.1.1. PyTorch emitted its existing warning that complex modules are an
experimental feature; no core test failed.

The local wheel check used `pip wheel --no-deps --no-build-isolation --no-index`
with the existing environment. It does not claim that a fresh dependency install
was tested locally. The GitHub workflow performs that installation separately.

No scientific training, GPU validation, numerical replay of historical run
outputs, or cluster submission was performed for publication. Historical
reported results are preserved records, not newly reproduced findings.

## Omitted artifacts

Datasets, pretrained weights, checkpoints, generated predictions, run directories,
virtual environments, logs, downloaded papers, duplicate source archives, and
machine-specific authorization records are not part of this public repository.
Historical documents may name or link those items; such references identify
original artifacts rather than files available in this release.

Archived research launchers still depend on fixed paths, Slurm configuration,
asset receipts, and resource ledgers. They need deliberate porting before use
on another machine. The supported onboarding path is an editable source checkout
of the core package; the existing data/training CLI resolves workspace directories
relative to that checkout. The wheel exposes numerical modules but is not a
standalone packaged experiment runner.

The root MIT license does not relicense third-party snapshots. See
[NOTICE.md](../NOTICE.md) for their scope and license locations.
