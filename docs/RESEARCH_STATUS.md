# Research status and evidence

This summary describes recorded research through **23 October 2026**. The
repository was prepared for developer handoff on **1 December 2026**. Publication
preparation did not rerun scientific training.

## Outcome at a glance

| Area | Recorded outcome | Interpretation |
| --- | --- | --- |
| Two-slot package | Analytic and synthetic CPU checks | Numerical and software correctness within tested cases |
| Visual baseline / auxiliary pilot | Baseline execution and a narrower auxiliary intervention | Does not establish a successful latent-core replacement |
| D1 learned dynamics | Completed, numerically audited negative comparison | No competitive benefit under the frozen recipe |
| D2 multiscale memory | Correctness and profiling completed; resource admission failed | Learned comparison is scientifically inconclusive |

## D1: learned local dynamics

The study predicted a synthetic, fully observed system of four driven coupled
oscillators. The primary metric was normalized development MSE over horizons
1–32, averaged across three fitted seeds. Lower is better.

| Arm | Mean primary MSE |
| --- | ---: |
| Q-edge | 0.446493904 |
| Q-local | 0.470681747 |
| Orthogonal full control | 0.010553629 |
| GRU | 0.018625792 |

Both frozen mechanism and practical criteria failed. A strong inexpensive ridge
baseline also outperformed the learned arms. The quantum-inspired cores had
short-horizon competence but deteriorated at longer horizons. These observations
do not establish that a longer training run would close the gap or reject an
entire representation family.

Source: [full D1 report](../research_revision/portfolio_v2/local_dynamics/REPORT.md),
including per-seed results, numerical audit scope, costs, and limitations.

## D2: multiscale hidden memory

The recorded correctness stage passed 613 named checks. A first profile failed a
CUDA RNG schema assertion; the corrected retry completed all four arm profiles.
Its resource estimator rejected the full study:

| Component | Required request | Frozen limit |
| --- | ---: | ---: |
| Scientific fitting workload | 17,580 seconds | 7,200 seconds |
| Saved-output audit | 2,040 seconds | 1,200 seconds |

The prescribed 20-fit learning comparison did not run. Profile updates and timing
measurements are not scientific training results or evidence of quantum advantage.
The resource stop does not establish a failure of the representation family.

Source: [full D2 report](../research_revision/portfolio_v2/multiscale_memory/REPORT.md),
including the failed profile, correction lineage, all unrun arms/seeds, and costs.

## Reading the archive

- [Current historical status](../research_revision/STATUS.md)
- [Cumulative findings](../research_revision/RESULTS.md)
- [Claim-to-evidence ledger](../research_revision/CLAIM_EVIDENCE.md)
- [Interpretation correction](../research_revision/INTERPRETATION_CORRECTION.md)
- [Baseline report](../research_revision/BASELINE_REPORT.md)
- [Auxiliary pilot report](../research_revision/PILOT_REPORT.md)

Earlier documents contain prospective designs and dated execution decisions.
They are not a statement that every proposed system was built or every test ran.
Historical reports refer to run artifacts omitted from this source release;
their reported numerical results have not been independently recomputed during
publication preparation.
