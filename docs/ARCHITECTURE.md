# Architecture

The repository has a reusable numerical core and a historical experiment layer.
They answer related questions but have different inputs and execution requirements.

## Reusable core

The `qiwm_nibi` package models two categorical slots. The default alphabet has
17 labels per slot, including label 16 for absence, so its joint distribution has
shape `[17, 17]`. The package name is retained to preserve imports and source
compatibility with the original experiments.

| Module | Responsibility |
| --- | --- |
| `models.py` | Two-slot model constructors, probability normalization, analytic fixtures |
| `belief.py` | Structured belief primitives and numerical reference operations |
| `classical_belief.py` | Classical structured comparison models |
| `auxiliary.py` | Auxiliary belief models used by the historical pilot |
| `data.py` | Strict, local development-data loading and content hashes |
| `metrics.py` | NLL with documented evaluation floors and analytic fixture scores |
| `train.py` | Paired sampling, initialization, training, checkpoint and result records |
| `check_data.py` | Command-line validation without training |

### Four two-slot models

| Arm | Representation | Real parameters at the default dimensions |
| --- | --- | ---: |
| `PSCr-2-1` | Real purified tensor chain, bond dimension 2, purification dimension 1 | 68 |
| `TT-2` | Nonnegative tensor-train factors represented through squared parameters | 68 |
| `IND` | Product of two independent categorical distributions | 32 |
| `TABLE` | Dense categorical table with one reference logit | 288 |

`joint()` returns a normalized distribution. `log_prob(pairs)` takes a `torch.long`
tensor of shape `[n, 2]`. Exact zero probability produces negative-infinite log
probability; invalid or zero total mass raises an error. Evaluation smoothing is
explicit in `metrics.nll`, not hidden in the model distribution.

The analytic fixture in `examples/belief_demo.py` uses `anti_oracle()` to construct
a known distribution. Generic models must be initialized before their joint
distribution is evaluated: the chain constructors start with zero parameters.

## Historical experiment layer

```mermaid
flowchart TD
    A[Observed state or frozen visual features] --> B[Encoder or auxiliary interface]
    B --> C[Candidate latent or belief representation]
    U[Actions] --> C
    C --> D[Predictions]
    D --> E[Fixed metrics and classical comparisons]
    E --> F[Independent numerical checks]
    F --> G[Report with passed and failed criteria]
```

This diagram describes the research pattern, not one unified callable pipeline.

- **Visual baseline and auxiliary work:** `research_revision/baseline/` and
  `pilot_v1/` depend on pinned external sources, local asset receipts, and weights.
- **Latent-core studies:** `core_*_v1/` and `adaptive_*_v1/` retain their original
  interfaces, configurations, and study-specific checks.
- **D1 local dynamics:** `portfolio_v2/local_dynamics/` contains the oscillator
  process, learned cores, training code, metrics, and independent replay.
- **D2 multiscale memory:** `portfolio_v2/multiscale_memory/` contains the hidden
  process, tree/chain models, classical controls, checkpoint checks, and profiling.

Historical `build.py`, `register.py`, `submit*.py`, and runtime scripts can create
run packages or interact with Slurm. They retain original paths and resource
guards for source review. Portability work must make paths and asset requirements
explicit before these entry points are used on another machine.

## Boundaries

The core package has no camera interface, tokenizer, learned image discretizer,
robotics environment, planning service, or quantum-hardware backend. The archived
visual baseline does not turn the package into a visual world-model SDK. Data
loading accepts declared two-slot labels and rejects unsupported input instead
of inventing a conversion.

Historical protocols and reports preserve the distinction between construction
correctness, trained prediction quality, and evidence of a useful mechanism.
