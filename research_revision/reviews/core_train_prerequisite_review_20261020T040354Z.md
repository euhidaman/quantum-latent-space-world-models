# Newly authorized core training: prerequisite review

UTC: 2026-10-20T04:03:54.574700+00:00

Verdict: **REVISE/freeze the concrete training package before submission; no architectural blocker identified in the existing proposal.** The parent reports new user approval of the .10GPUh/.20CPUh campaign and exactly one later result-justified follow-up within the remaining global budget. That authorization supersedes the proposal's historical unapproved label, but does not remove exact-package/result review gates. This note is not submission ACCEPT.

Reviewed proposal SHA256 `79c67ae0f8d496346c9660feeef7f236221e3d887b4a8752eb27944b1bb54489`. No jobs, experiments, model execution or source changes performed. The existing completed profile and auxiliary results remain preserved.

## Required concrete package checks

1. Archive the exact new authorization; reconcile current constraint/status records and register a separate core_train_v1 budget under the existing global ceiling. At this inspection AGENTS/ACTIVE still describe profile-only scope and the prior proposal still says unapproved. Update current status without rewriting historical approvals/reviews.
2. Verify all48rows against the exact12training/4validation episode IDs and three start indices, including cache hash and pinned normalization. Sanitization can be inside the same approved job and resource request; initial inputs, future loss labels and cached host-context metrics must remain separate. A tensorfile containing cached host outputs cannot become a hidden recurrent input merely because it is approved data.
3. Freeze and save500x4training-row indices per paired seed and assert matching initialization and streams for both arms. No validation row may enter optimizer updates or gradient diagnostics. Preserve seed/order information and count exactly500updates per arm, all six arms total. Initial/final gradient collection must not add optimizer steps or affect checkpoint selection.
4. Save initial/final predictions, per-coordinate gradient diagnostics, configuration/data/code hashes, all six final checkpoints and strict step counters. Verify final reload/output consistency and matched initial predictions. Preserve failures and partially completed arms; a subset is incomplete rather than successful.
5. Keep the predeclared physical-zero transformation, full15x2time reversal, static trained-readout ablation, horizon/trajectory aggregation and matching host-reference rows/units. No intervention is a measured physical counterfactual. No change in metrics or selection after observing outcomes.
6. The four-minute1H100/2CPU/16GiB request (.0666667GPUh/.1333333CPUh) fits the new .10/.20campaign cap but must include sanitization, diagnostic gradients, validation, artifact writes and failure spending. It cannot fund two complete four-minute allocations. Keep the existing fixed scientific update count if runtime estimate proves wrong; diagnose and account rather than reducing the comparison silently.

The prior accepted CPU/GPU core correctness checks cover unchanged architecture. New sanitizer/evaluator/aggregation/batch-stream interfaces still require meaningful small correctness checks and exact code review. No extra model/data download or unrelated environment change is needed.

## Scientific focus and follow-up boundary

The sole current hypothesis is that recorded actions improve host-free prediction relative to the same trained static readout, under the memory-matched orthogonal control. Ordinary recurrence, decoder learning, spatial/action correlations and unequal gradient geometry remain classical explanations. Absent static benefit or inconsistent deterioration under predeclared action interventions weakens that hypothesis. A purified-family difference alone cannot establish phase attribution, calibration, generalization or quantum advantage.

The newly authorized **one** follow-up must be selected only after the first campaign's complete outputs/accounting and independent result review. Before execution, freeze its result-linked hypothesis, falsifier, minimal fair control, exact resources and remaining-budget reservation, then review its package. Do not treat that authorization as unlimited optimization, automatic retries or permission to spend the whole remaining balance without a concrete costed decision.

Next review: exact immutable core_train_v1protocol/code/data/config/submission package before one submission. Once queued/running, prompt result/state review and parent-coordinated30minute cadence resume. No current submission acceptance follows from this prerequisite note.
