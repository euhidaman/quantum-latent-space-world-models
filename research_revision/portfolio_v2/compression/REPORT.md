# J2a — verified recurrent compression diagnostic

Completed 20 October 2026. [Frozen protocol](PROTOCOL.md), [final independent review](../../reviews/portfolio_j2a_final_result_accept_20261020T160440Z.md).

## What was tested

Known classical action-conditioned binary dynamics, sizes 4/8/12, contact coupling 0/.8, observed versus eight-step sensor gap, three seeds and four independent trajectories per size/coupling. Masks are paired. All 144 cases and seven approximate arms are retained. Each arm filters from its own posterior. No learning, new dataset or future-observation access.

## Verified observations

| Approximation | Largest condition-mean forecast KL (nats) |
|---|---:|
| Squared-root TT, rank 2 | 1.0484e-5 |
| Direct-probability TT, rank 2 | 1.3906e-5 |
| Squared-root TT, rank 4 | 3.6560e-13 |
| Direct-probability TT, rank 4 | 4.4820e-13 |
| Independent marginals | .06857 |
| Particle filter, 128 | .09473 |
| Particle filter, 512 | .02060 |

These maxima may come from different cells; they are not a paired effect size. Complete per-condition and per-trajectory values remain in the linked reports/artifacts. Rank-four forecast KL is tiny but the posterior is not generally exact: largest trajectory-mean TV is about8.61e-6 (root) and3.28e-6 (direct). Several rank-two cells exceed the frozen1e-6 negligible-error threshold; no historical gate is relabeled. The current research judgment is that the separation is too small to justify optimizing rank-four query error.

At n12, each rank-two tensor has88 FP64 coefficients and rank-four has296. These are factor counts, not actual total memory: every method uses a reconstructed4096-state posterior and common dense forecasting. Mean per-trajectory update times across all n12 cells were16.90ms root2,14.66ms direct2,16.80ms root4,16.03ms direct4,11.35ms product,1.74ms PF128 and1.93ms PF512, plus about9.2–9.4ms dense forecasting. These are descriptive single-process timings, not repeated benchmark confidence intervals. No end-to-end memory or speed advantage is established.

## Integrity and cost

Producer24673574 and audit24674021 both COMPLETED, exit0:0, approved CPU route. Allocated51+40 seconds = **.025277778 CPU core-hours**, zeroGPU. Numerical audit regenerated all trajectories and particle streams and replayed saved recurrences/forecasts: maximum discrepancy3.1086e-15, metric discrepancy1.0658e-14. Producer elapsed45.198s/RSS84,172KiB; audit31.385s/RSS107,536KiB. No failures/retries.

- [Producer report](../../runs/portfolio_compression_regime_produce_20261020T154719Z_076f0946/report.json)
- [Audit report](../../runs/portfolio_compression_regime_audit_20261020T155616Z_d3c093a5/report.json)
- Full144 trajectory arrays: matching producer directory under `/scratch/euhid/qiwm_nibi/runs/`; hashes are in the producer report.

## Interpretation and decision

Low-rank joint models retain these selected forecasts much better than independent marginals or limited particles. This does not isolate a square-root advantage, quantum necessity, learned dynamics, calibration, planning or SOTA. Fixed24steps change per-variable exposure as n grows. The process has serial-local transitions and sensors, favorable to the fixed tensor order.

Next investigate the **joint transition/sensor contact range** at fixed within-size exposure, keeping all other mechanisms unchanged. A prospective J2b protocol compares line versus random-pair contacts. The independent-pair ordering rank identity is recorded analytically as a classical explanation; it is not advertised as a novel experiment. No J2a fitting is extended, and F12 remains closed.
