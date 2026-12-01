<div align="center">

<img src="docs/assets/overview.svg" alt="Quantum Latent Space World Models — belief, dynamics, and memory" width="100%">

# Quantum Latent Space World Models

**Quantum-inspired representations. Classical controls. Explicit evidence.**

By **Euhid Aman**

[![CPU tests](https://github.com/euhidaman/quantum-latent-space-world-models/actions/workflows/tests.yml/badge.svg)](https://github.com/euhidaman/quantum-latent-space-world-models/actions/workflows/tests.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB)
![PyTorch 2.7.1](https://img.shields.io/badge/PyTorch-2.7.1-EE4C2C)
[![Original code: MIT](https://img.shields.io/badge/Original_code-MIT-0F766E)](LICENSE)

[Quick start](#quick-start) · [Architecture](docs/ARCHITECTURE.md) · [Developer guide](docs/DEVELOPER_GUIDE.md) · [Research findings](docs/RESEARCH_STATUS.md)

</div>

This repository studies whether structured probability representations and
quantum-inspired latent dynamics can help action-conditioned world models. It
contains a small, runnable PyTorch package, classical comparison models, and the
source and reports from a broader sequence of research experiments.

**Current status:** research prototype. The local CPU package supports synthetic
correctness checks. The latest learned-dynamics comparison was negative, and the
multiscale-memory comparison stopped at resource admission before scientific
training. No quantum advantage, planning improvement, or production readiness is
established. See the [evidence summary](docs/RESEARCH_STATUS.md).

## What is included

| Component | Purpose | Where to start |
| --- | --- | --- |
| Two-slot probability models | Purified tensor-chain, nonnegative tensor-train, independent, and dense-table models | [`models.py`](src/qiwm_nibi/models.py) |
| Belief operations | Conditioning, normalization, dense references, and structured belief updates | [`belief.py`](src/qiwm_nibi/belief.py) |
| Classical controls | Explicit baselines for testing representation and mechanism claims | [`classical_belief.py`](src/qiwm_nibi/classical_belief.py) |
| Validation and training | Strict development-data schema, paired batches, bounded training, and failure records | [`data.py`](src/qiwm_nibi/data.py), [`train.py`](src/qiwm_nibi/train.py) |
| Learned latent dynamics | Action-conditioned oscillator study with quantum-inspired and classical cores | [D1 study](research_revision/portfolio_v2/local_dynamics/REPORT.md) |
| Multiscale memory | Hidden-memory task, structured models, independent checks, and resource profiling | [D2 study](research_revision/portfolio_v2/multiscale_memory/REPORT.md) |

The quantum-inspired models run as numerical simulations on conventional
hardware. A quantum computer is not required.

## Quick start

Use Python 3.11 or newer. From a fresh clone on Linux or macOS:

```bash
git clone https://github.com/euhidaman/quantum-latent-space-world-models.git
cd quantum-latent-space-world-models
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -e '.[dev]'
python examples/belief_demo.py
python -m pytest -q
```

The explicit CPU wheel command is intended for Linux/Windows CPU installations.
On macOS, omit that command and let the editable installation select the native
PyTorch wheel. Windows activation is `.venv\Scripts\Activate.ps1` in PowerShell.
The locally verified environment is Linux with Python 3.11; other platforms have
not been verified for this release.

The example constructs an analytic anti-correlation fixture. Both structured
models assign probability `0.5` to each of `(0, 1)` and `(1, 0)` and zero to the
other pairs, up to floating-point precision. This demonstrates a correctness
property, not learned performance. No dataset download, pretrained checkpoint,
GPU, or cluster account is needed for the example or core tests.

## How the pieces connect

```mermaid
flowchart LR
    A[Two-slot development labels] --> B[Validated data]
    B --> C[PSC / TT / Independent / Table]
    C --> D[Joint probabilities]
    D --> E[Likelihood and fixture metrics]
    F[Observations and actions] --> G[Historical latent-dynamics studies]
    G --> H[Classical controls and independent replay]
    H --> I[Recorded findings and limitations]
```

The two-slot package and the latent-dynamics studies are separate implementations.
The package does not expose an end-to-end visual world-model or planning API.

## Repository map

```text
.
├── src/qiwm_nibi/        Reusable probability and belief implementation
├── tests/               Synthetic CPU tests, including the training CLI
├── examples/            Small runnable example
├── configs/             Data schema template and bounded training configuration
├── docs/                Architecture, handoff, evidence, and release notes
├── specs/               Mathematical and experimental source specifications
├── research_revision/   Historical studies, protocols, reports, and source snapshots
├── scripts/             Source-integrity check
└── .github/workflows/   CPU test and package-build workflow
```

`research_revision/` preserves research context and existing module paths. Its
cluster launchers retain historical absolute paths and external-asset assumptions;
they are not part of the portable quick start. Model weights, data, run outputs,
virtual environments, and downloaded papers are excluded from this repository.

## For the next developer

1. Run the quick start, then read the [architecture](docs/ARCHITECTURE.md).
2. Use the [handoff guide](docs/DEVELOPER_GUIDE.md) to locate APIs, tests, and integration boundaries.
3. Read the [research findings](docs/RESEARCH_STATUS.md) before interpreting experimental reports.
4. Review the [release notes](docs/RELEASE_NOTES.md) for the exact publication scope and validation limits.

Contributions follow [CONTRIBUTING.md](CONTRIBUTING.md). Original code is available
under the [MIT license](LICENSE). Vendored research sources retain their own
licenses, including JEPA-WM's noncommercial terms; see [NOTICE.md](NOTICE.md).
