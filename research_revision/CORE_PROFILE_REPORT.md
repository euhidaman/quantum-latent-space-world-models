# Standalone latent-core correctness and profiling

**Status:** CPU and GPU checks passed and accounting is reconciled. Independent final result review **ACCEPTED** the milestone; see `reviews/core_profile_final_result_accept_20261020T034945Z.md`. This is a completed execution milestone, not a trained world-model quality result. The accepted auxiliary pilot remains preserved in `PILOT_REPORT.md`.

## What was implemented

The frozen design was independently accepted before implementation. Both cores use the approved, verified frozen DINOv2 features, initial normalized proprioception and causal action prefixes. Future outputs come solely from the new recurrent state and its decoder. No original host predictor, host residual or future observation enters inference. The GPU tensor-open record contains only the sanitized bundle, CPU references and this run's checkpoints.

| Component | Purified core | Classical control |
|---|---|---|
| State | Complex 16×4 factor; density AA† | Real 32×4 state |
| Real state scalars | 128 | 128 |
| Action transition | Skew-Hermitian matrix exponential | Real skew-symmetric matrix exponential |
| Initial transition | Identity | Identity |
| Decoder | Same probability-to-feature/proprio architecture | Same |
| Trainable real parameters | 72,482 | 72,482 |
| History | One initial observation and causal actions | Same |

The state payload is **512 bytes/example**, or 1,024 bytes at batch two, derived from 128 real FP32 scalars. This excludes activations, operators, gradients and optimizer memory. Generator families and fixed basis buffers differ; equal raw parameter counts do not establish equal effective capacity.

## Correctness evidence

CPU job **24632748** passed and was independently accepted. Both initial models retain their state and normalized perturbation distances for 50 steps: maximum state error 2.98e-8 and distance error 1.86e-9, below the frozen 1e-6 tolerance. Dense density error was 9.71e-17; selected finite-difference error at most 3.66e-11. Poisoning discarded host/future fields did not change sanitized inputs or predictions. Shape, PSD/trace, nonzero action response, causal-prefix, repeat and checkpoint checks passed.

Corrected GPU job **24634366** completed with exit 0:0, one full H100, two CPUs, 16 GiB and **39 allocated seconds**. The instrumented program took 18.329 seconds. All frozen GPU criteria passed:

- Nonzero-operator CPU/GPU output difference at most **1.1921e-7**, within the declared 5e-4 absolute/relative tolerance.
- Exactly **13 optimizer updates per arm**: three warmups and ten timed updates. Shared batches and alternating arm order were recorded. Five timed forwards per arm followed; additional correctness forwards were untimed.
- Finite gradients, changing parameters, normalized outputs, action sensitivity, repeat/prefix invariance, strict checkpoint restoration and bit-exact restored predictions.
- Final decoded feature response to the changed last action: **4.4164e-4 purified / 2.1526e-4 orthogonal**, both above 1e-8. Probability normalization error at most 5.96e-8.
- Both action-hidden layers initially had zero gradients, as expected from zero final heads; their final gradient norms were nonzero. Relevant bridge, transition-head and decoder gradients flowed.
- Immutable source, configuration, input and output hashes verified; four model/optimizer/RNG checkpoints archived under the home run's `artifacts/`, preserving scratch originals.

The original encoder and host are not executed in this profile. Frozen-encoder provenance comes from the already verified cache. This is not an end-to-end image-to-planning performance measurement.

## Measured cost

H100 80GB HBM3; Python 3.11.5, PyTorch 2.7.0, CUDA 12.6; deterministic algorithms, TF32 disabled; batch two, horizon three, seed 17.

| Measurement | Purified | Orthogonal |
|---|---:|---:|
| Median instrumented training step | **12.853 ms** | **11.963 ms** |
| Step range, ten timed updates | 12.783–12.906 ms | 11.914–12.199 ms |
| Median forward, five timings | **4.721 ms** | **4.231 ms** |
| Peak allocated during arm's steps, shared process | 90.046 MiB | 90.057 MiB |
| Maximum timed-step increment above existing allocation | 12.308 MiB | 12.318 MiB |
| Trainable parameter bytes | 289,928 | 289,928 |
| Fixed buffer bytes | 528,384 | 2,101,248 |

Both models and common tensors remained resident. The maximum recorded training-step reserved allocator peak was **96 MiB**; common tensor payload was 6,292,064 bytes. These are not isolated per-model memory requirements, whole-program peaks or total device VRAM measurements. Later correctness/reload phases were not peak-profiled. Warmup increments depend on allocator history; the first purified warmup's larger increment is not evidence of a larger isolated requirement. Step timing includes gradient checks, clipping and Adam, and excludes encoder execution. The purified median was 7.44% slower in this one instrumented profile; ten timing repetitions are not independent scientific replicates.

## Failures, remedy and accounting

| Job | Outcome | Allocated seconds | GPU-hours | CPU core-hours |
|---|---|---:|---:|---:|
| 24632748 | CPU correctness passed | 27 | 0 | 0.007500 |
| 24632997 | Allocation check failed before model | 4 | 0.001111 | 0.002222 |
| 24633954 | Diagnostic captured client/plugin mismatch | 1 | 0.000278 | 0.000556 |
| 24634366 | Corrected GPU profile passed | 39 | 0.010833 | 0.021667 |
| **Milestone total** | Includes both failures | — | **0.012222** | **0.031944** |

The diagnostic directly observed the default 25.11.7p client trying to load the node's 25.11.9 authentication plugin. The first failure did not preserve stderr, so attribution of that earlier failure to the same mechanism is an inference. The reviewed correction selects the matching installed client at `/opt/software/slurm/25.11.8/bin/scontrol` (compiled version 25.11.9-0pre1), verifies installed hashes, captures errors and requires every allocation check before model execution. It changes no shared software, authentication, configuration, permissions or network setting. Runtime client and allocation checks succeeded in the corrected run.

Every submission had fresh approved-account/partition eligibility and test-only estimates, durable reservations and one submission. Matching automatic backfill routes remained approved. No duplicate or cancel/resubmit cycle occurred.

Milestone cap remaining: **0.237778 GPU-hours / 0.518056 CPU core-hours**. Global cumulative spent: **0.064444 GPU-hours / 0.403611 CPU core-hours**; global remaining **3.935556 / 11.596389**. No active jobs or reservations. Unused profile allowance is not full-training authority.

## What the evidence establishes—and its limits

The new host-free recurrent graph is implementable, differentiable, action-conditioned and numerically consistent on these bounded fixtures. Initial memory retention is matched to the classical control. This resolves an engineering dependency for latent-core replacement.

Only four training windows from two already inspected trajectories, one seed and thirteen updates were used. No held-out predictive quality, convergence, planning, generalization, calibration or quantum advantage is established. The normalized 4×4 readout has no calibrated coordinate-event semantics merely from its shape. The positional decoder is new and needs training/evaluation.

Purified unitary evolution preserves density rank/spectrum and has global-phase/purification gauge. At identity, all sixteen imaginary-diagonal generator directions are first-order invisible to the diagonal readout: diag([iD,ρ])=0. The classical family need not share that initial null block. Thus matched initial memory does not match gradient geometry or observable capacity. Floating-point exact-zero counts do not measure this null subspace. There is no compression, dissipative channel or observation-likelihood instrument in this implementation.

## Smallest subsequent comparison — proposal only

`core_profile_v1/TRAINING_COMPARISON_PROPOSAL.md` specifies two arms × three paired seeds × 500 fixed updates, the existing 12/4-trajectory within-layout engineering split, final-only evaluation, physical-zero/full-action-reversal diagnostics and a static readout ablation. The validation set was previously inspected; it is not a new untouched holdout. A static ablation is not an independently trained static baseline.

Measured batch-two timings project 37.22 seconds for the 3,000 updates; an explicitly unmeasured doubled-batch scenario gives 74.45 seconds at batch four. Including estimated startup/evaluation gives about 145 seconds. Proposed first request: **one H100, two CPUs, 16 GiB, four minutes** (0.066667 GPU-hours / 0.133333 CPU core-hours). Proposed separate campaign ceiling: **0.10 GPU-hours / 0.20 CPU core-hours**, including failures, from the existing global balance. This requires separate scope/budget approval and exact protocol/package review. Nothing further has been submitted.

## Evidence paths

- Final report/proposal consistency review: `reviews/core_report_proposal_consistency_20261020T035230Z.md`; memory wording corrected, executable training prerequisites recorded, no extra run required.
- Frozen protocol/config: `core_profile_v1/PROTOCOL.md`, `config.json`, `design_manifest.json`.
- CPU: `runs/core_cpu_20261020T030138Z_eb33e980`.
- First failed GPU: `runs/core_gpu_20261020T030939Z_717199fb`.
- Diagnostic: `runs/core_gpu_diagnostic_20261020T032747Z_494742ea`.
- Successful GPU: `runs/core_gpu_20261020T033643Z_a1976332`, including report, allocation/accounting receipts, postrun verification, raw timings, summary and checkpoint archive.
- Successful report SHA256: `d8249b90d05f25604c65584c2292446bf887a7f67b7224a51c690b57a82f8fc5`.
- Successful manifest SHA256: `b62467961f0068ee53ab6f3cb1d92b9768257c61322e9d69d16ad958e5b672c4`.
