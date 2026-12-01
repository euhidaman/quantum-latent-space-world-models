# Stage C1 auxiliary pilot report

## Outcome and evidence

**All four fixed arm/seed runs completed and passed the frozen engineering checks.** The [independent final review](reviews/stage_c1_final_result_accept_20261020T023807Z.md) ACCEPTS completion of the fixed pilot. This is an auxiliary module added to the frozen Wall host, not the proposed latent-core replacement.

Training job **24630416** completed on 2026-10-20: 47 allocated seconds, one full H100, two CPUs, 16 GiB, one node, exit 0. Feature job **24587768** completed in 95 allocated seconds. Both used the approved Lajoie GPU account and base partition; the original feature job was released once after automatic routing approval. No duplicate or retry was needed.

Frozen protocol: 12 training and four validation trajectories, one layout; seeds 17 and 29; PSC and TT; 200 Adam steps per arm; final checkpoints only. Three windows per trajectory are averaged before comparing four validation trajectories. Seeds/windows are not independent environments. See [protocol](pilot_v1/PROTOCOL.md).

## Validation outcomes

Lower is better for both reported losses. Joint NLL is the fixed capped score; see [interpretation audit](PROPER_SCORE_AUDIT.md).

| Arm | Seed | Joint NLL | Feature MSE | Observation NLL | Training seconds |
|---|---:|---:|---:|---:|---:|
| PSC | 17 | 1.864869 | 0.01236146 | 1.370388 | 10.649 |
| TT | 17 | 2.576445 | 0.01234389 | 2.516886 | 4.158 |
| PSC | 29 | 2.023756 | 0.01243343 | 1.413585 | 7.927 |
| TT | 29 | 2.522295 | 0.01228723 | 2.505874 | 4.436 |

Untouched-host validation feature MSE: **0.01327119**. Both auxiliary arms lower this descriptive feature error, but TT has the lower mean feature MSE in both seeds. PSC has lower mean joint and observation NLL. No convergence or statistical significance claim follows from the fixed 200 steps.

### Paired trajectory variation

PSC minus TT final joint NLL; negative favors PSC.

| Validation trajectory | Seed 17 | Seed 29 |
|---|---:|---:|
| 772 | +0.009269 | +0.651237 |
| 858 | -1.434546 | -1.673944 |
| 1119 | -1.073642 | -0.637934 |
| 1232 | -0.347386 | -0.333516 |
| Mean | -0.711576 | -0.498539 |

PSC is worse on trajectory 772 in both seeds. Its mean feature-MSE differences from TT are +0.00001758 and +0.00014621. Keep these mixed and negative findings; do not select only favorable trajectories or seeds.

## Integrity and measurement limits

- Initial weights and batch streams match between arms within each seed; each has 31,488 raw real parameters. All four final checkpoints, optimizer/RNG states and initial/final prediction tensors are preserved with hashes.
- Saved-tensor verification independently recomputed initial/final joint NLL and feature MSE. Maximum runtime probability normalization error was 1.79e-7, below the frozen 1e-5 limit. All parameter-tensor gradients were finite; repeat/prefix checks, strict checkpoint restoration and host/cache immutability passed. Those forward/gradient assertions were not model-rerun by the saved-tensor verifier.
- PSC has 264 exact-zero gradient entries in the final fixed-batch diagnostic in both seeds; TT has none. This is consistent with the eight canceled real diagonal generator outputs and their 256 incoming weights. Tensor gradient norms remain nonzero. Raw parameter equality does not imply effective-capacity equality.
- Harness runtime was 37.56 seconds. PSC training took 7.93–10.65 seconds versus TT 4.16–4.44 seconds. Peak CUDA allocator usage was 313.25–313.54 MB including the common cache. Arm order is fixed; these are implementation timings, not a randomized speed benchmark or full planner cost.

## Descriptive audits after the fixed run

These audits add interpretation only; they do not alter the primary scores, acceptance rules or checkpoint selection.

1. All 1,152 saved initial/final observed-label probabilities exceed the 1e-8 floor; the minimum is 0.00382344. Clipping therefore did not change those recorded NLL values. Intermediate optimization steps and unobserved outcomes were not audited; no calibration claim follows.
2. All four auxiliary candidate rankings are recorded, time-reversed, zero, negative. The untouched host alone gives the identical ranking, with terminal feature costs 0.020478, 0.037947, 0.536332, 0.668493 in that order. This example shows no changed selection or demonstrated planning benefit. No environment execution occurred.

## Classical explanations and connection to the core

The position/proprio inputs already reveal the supervised coordinates, and the common learned feature residual can improve the frozen prediction without representing ambiguity. At zero generator outputs the PSC transition is identity, whereas each TT softmax factor is the uniform stochastic matrix and their product remains uniform. The actual initial dynamics therefore need not match despite equal raw weight values. Different memory retention and conditioning are plausible explanations for the NLL contrast; this run does not identify their causal contribution.

Arjovsky, Shah and Bengio (ICML 2016, [§2 Eq.3 and §4.1 Eq.7](https://proceedings.mlr.press/v48/arjovsky16.pdf)) provide relevant recurrent-conditioning and realification context. Their RNN assumptions do not directly establish an advantage for this normalized belief model.

The reusable result is working, differentiable, action-conditioned belief/filter/readout plumbing with verified shared inputs and recoverable outputs. The host transition remains present. Interacting latent-core dynamics, compression, replacement decoder training, fair recurrent classical controls and ambiguity/calibration evaluation remain unimplemented or untested. See [replacement design](LATENT_CORE_REPLACEMENT.md). Further replacement training requires a separately costed approval; unused pilot budget is not permission for it.

## Accounting and artifacts

All pilot jobs, including the earlier failed CPU attempt, are accounted. Cumulative spending: **0.05222222 GPU-hours / 0.37166667 CPU core-hours**. Reservations: zero. Remaining approved ceiling: **3.94777778 GPU-hours / 11.62833333 CPU core-hours**. No further job is planned within this completed fixed pilot.

- Run: `runs/aux_train_20261020T022537Z_5588e83b`.
- [Detailed trajectory analysis](runs/aux_train_20261020T022537Z_5588e83b/analysis.json), [saved-output verification](runs/aux_train_20261020T022537Z_5588e83b/postrun_verification.json), [archive hashes](runs/aux_train_20261020T022537Z_5588e83b/artifact_archive.json).
- Report SHA256: `734a329f16cc6cde6e53d24845c269a41a6ac68cb07a8412a574fe5044168298`.
- Training manifest SHA256: `17ec607ec76d8ae5aef53f2f58d7e9ed7beedb09309ac58e92c186f9a5002beb`.
- Feature cache SHA256: `5152a7fb9aa61e283824d62afc9fdeaca6df8030d694f0fb6ebd8a0d00d6e0b4`.
- Original checkpoints/results remain in scratch; compact report and four checkpoints also archived under the home run’s `artifacts/`.
