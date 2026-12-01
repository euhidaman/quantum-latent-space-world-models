# ACCEPT — D2 corrected CPU construction/task checks only

UTC: 2026-10-21T15:03:51.658931+00:00. Exact run: /home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_checks_20261021T150021Z_82c3bc33. Manifest SHA256 826d55414fb2e7578286c4ee538b94061871b6d3664762422c6eb34af66225b9.

Material SOURCE_MANIFEST.json SHA256: **47031a780f5dfa9cc63aa91aaf6a658d1d27b85ee9f574425c18434b1b9e2822**.
Protocol SHA256: 09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d.
Authorization SHA256: f30d81fb6b71e1218ca2c69a3dd1485fc8d79f87907ce929e0667722ef74e8d5.

This resolves the CPU-check findings in d2_checks_material_revise_20261021T145536Z.md. The prior unsubmitted snapshot and its REVISE record remain preserved. Acceptance is confined to the checks.py execution path and its construction, task-admission and independent-replay timing evidence. Later fit.py, learning.py, metrics.py, profile_study.py and profile_worker.py are present and hash-bound but **are not approved for execution by this review**; AST import inspection confirms that this CPU checks entry point does not import them. Their separate material and exact-package gates remain required.

## Corrected material findings

- The independent selected_recontraction uses complete unscaled bottom-up scalar contractions, not outside messages, and checks three fixed future positions at context64 on both topologies and both dt values. The independent Gamma is constructed by direct joint-circuit operations on the complete elementary map basis. This provides a distinct contraction check rather than comparing two copies of the outside algorithm alone.
- The tiny action-conditioned fixture explicitly sums intervening and later outcomes and checks the conditional marginal against nonselective-channel contraction. Complete L2/4/8 outcome laws are checked. Full128-slot future-action, dummy-action and future-observation invariance assertions remain in place.
- The classical reference has separate dt1 hidden-path and dt2 hidden-intermediate-y enumerations, as well as independently built joint-state filtering. The original initial law and all actions are retained in each observation-suffix reference. Generated split schemas, transition/initial mass and finite oracle states/forecasts are checked. Reference errors are tested for finiteness before their maximum is accumulated.
- Both float64 and float32 predictions are compared to independent complex128/NumPy predictions on the fixed mixed-dt batch under the frozen tolerances. Quantum predictions check finite evidence/ratios, positive evidence and imaginary residuals before returning real values. No clipping or tolerance change was introduced to repair a numerical result.
- Named construction, reference, conditional, causality, precision and gradient diagnostics are appended and flushed/fsynced before the associated assertions. Diagnostic-write failure preserves an explicit failed-check label rather than turning a failed invariant into success. Per-arm progress and partial artifacts remain available if later work fails.
- The dt2 correctness data use separate fixed seed94003. Development arrays are generated/frozen but are not read for these prediction/reference checks. The immutable dt predicate is hoisted out of the classical time loop without changing its recurrence.

## Package, resource and gating verification

All manifest source hashes and every SOURCE_MANIFEST entry match the snapshot. Home and scratch paths resolve to their expected owned locations. The output directory is empty. The wrapper invokes this run's checks.py, hides CUDA, uses one CPU with single-thread numerical settings, the approved isolated environment, offline assets, allocation verification and dependency capture. Existing coordinator/routing/preflight/allocation guard hashes match the standing reviewed guard versions. The exact request is CPU1/8GiB/300seconds, zero GPU, on rrg-lajoiepy_cpu/cpubase_bycore_b1.

The checked request reserves0.083333333CPUh. At the latest reconciled ledger state there are no reservations, with3.568888889GPUh/9.34CPUh remaining. Registration is deliberately pending this material acceptance. The parent must register this same protocol/source review under the prospective D2 cap, then run the mandatory fresh eligibility/test-only/coordinator reservation gates. This is not approval to bypass an unregistered or mismatched scope; the ordinary coordinator must reject such a submission.

The300second ceiling and270second in-process work guard are bounded for the specified CPU checks and all four independent512-row replay timings. No result or resource admission is presumed before execution. A passed numerical report with memory_gate=false/admission=false does not admit the GPU profile. Failure of a numerical check is preserved as failure. This package does not train the104,000-update comparison and cannot establish its scientific benefit.

No numerical modules were imported or executed by the reviewer; only source/AST/JSON/hash/path inspection was performed. No job, download, ledger/source/output change or D1 extension occurred. Review writes are restricted to reviews/.
