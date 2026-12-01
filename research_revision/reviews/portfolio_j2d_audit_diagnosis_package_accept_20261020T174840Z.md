# J2d audit failure / exact diagnostic admission

UTC: 2026-10-20T17:48:40.352510+00:00

Verdict: **ACCEPT diagnostic package only; BLOCK scientific acceptance pending discrepancy resolution.**

Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_predictive_refinement_audit_diagnose_20261020T174355Z_b1b53b82`

Manifest SHA256: `86d906e83445eb80cd6bfb6eac111454bb61343748eca2d4cee96f2c9237e31d`

## Failure evidence

Audit24681819 failed its unchanged combined max-replay/max-metric<1e-8 gate after24 logged replay steps. Report SHA2568a3275600322472ef3f3e4d221b07afac1cf62bc93e153eec626685510da9171. The failure report contains no component maxima; the traceback alone cannot identify which component failed. It is incorrect to infer successful scientific validation from completed loop messages. Its31allocated CPU seconds are correctly charged, FAILED1:0 on approved one-CPU/base allocation. Stage actual spent144CPU seconds, no reservations. Earlier failures remain preserved.

## Exact diagnostic inspection

All27 package source hashes, producer target provenance and original failed-audit evidence hashes were verified. Numerical helpers remain byte-identical to the accepted auditor. The target is the existing producer artifact, not a new producer fit. Owned resolved output is empty; unique audit_diagnose task and matching protocol are registered with no active/reserved jobs.

The instrumented auditor retains independent data/schema/SVD/tree/Adam/forecast logic and original tolerances. It now fsyncs component errors and argmax locations before the final decision: preprojection, gradient norms, candidate curves, selected density/objective, posterior, forecasts and each metric. Earlier completed comparisons survive a later exception. The final response separates execution completion from correctness_gate_passed and omits scientific means/criterion interpretation. No threshold, seed, data, optimizer or saved research output is changed.

The60-second, one-CPU/4-GiB request and45-second guard are reasonable against the previous17.52-second audit runner, while acknowledging added I/O overhead. It reserves60CPU seconds;144+60=204seconds remains within720-second milestone cap. Fresh eligibility/test-only/atomic reservation remain required. Only this unique diagnostic package is accepted; no automatic retry or inference that a passed execution report means scientific acceptance.

No numerical workload or job mutation was performed by this reviewer. Next action: this single diagnostic, terminal accounting and component-specific diagnosis. Defer the next scientific experiment and interpretation of preliminary scores until output validity is resolved.

## Exact hashes

- `AUDIT_DIAGNOSIS_PROTOCOL.md`: `cb05320ed181661bd2ff500a1d24809b4beb4b8118df3d668613a4d55a1d0bfc`
- `audit_diagnose.py`: `56460165a40256b671dfb96ad83752868b922f62d6fafce2d839355aed11b93e`
- `replay.py`: `59ed1b5e38055627081771f7af9f827a08ed8cf589525b8bfd4feed1740bd74e`
- `audit_process.py`: `870bb0b39b5d2994a54c7f5b1a548cce82671744053d765096d02d0d7cd68037`
- `io_guard.py`: `633024b9681a79901b1b74d112e250f46e0499d9f6a7da4627502b7975cfe0f1`
- `job.sh`: `df4d1301a05d47aece3fe5a7c7eb7714ed3edc872297aed5df5b38cc930ddfed`
