# Independent core CPU result review

UTC: 2026-10-20T03:09:20.823986+00:00

Verdict: **ACCEPT — CPU correctness/data-preparation gate passed.** Preparation of the exact GPU package may proceed; no GPU submission is accepted by this result review.

Job24632748; run `runs/core_cpu_20261020T030138Z_eb33e980`.
Report SHA256 `f83ea462487ae62e559d6cc55289317551b9466a5900c4603271c7289de57ec9`.
Manifest SHA256 `187b3de1cc91883225fb8c57f18c10a0430dc269c1b18accbe0d8a36f7247e35`.
Companion JSON contains independently checked source, report, allocation/accounting, preflight and output hashes.

## Evidence independently inspected

All 15 immutable source/config/package hashes remain identical to the pre-submission accepted manifest. Home report matches the archived postrun verification digest. The two actual scratch artifacts exist at the recorded owned locations, match byte sizes and independently recomputed SHA256: sanitized bundle6,294,745bytes and nonzero CPU references7,941,599bytes. I read report, log, allocation record, terminal sacct receipt and ledger. I did not execute model code, rerun tests or infer values from an unexecuted plan.

Terminal receipt records COMPLETED, exit0:0, euhid/rrg-lajoiepy_cpu/cpubase_bycore_b1, 27 allocation seconds, 1CPU,8GiB,1node and noGPU. The live-allocation record confirms approved three-minute request, exact command/workdir and no requeue. Logs record both arms passing and total checker runtime2.6243seconds; allocated elapsed time correctly determines spending. Ledger charges **.0075 CPU core-hours** to both global and core_profile_v1 totals, zero GPU use, zero outstanding reservation. Global remaining is 3.9477777778 GPUh/11.6208333333 CPUh; milestone remaining is 0.2500000000 GPUh/0.5425000000 CPUh.

## Observed numerical record and limits

Both arms report72,482real parameters, identical initial parameter digest/predictions, unchanged sanitized inputs/predictions after host/future-target poisoning, and only declared initial-feature/proprio/action inference keys. Selected rows are exactly the four predeclared training windows; no evaluation subset has been used.

Reported identity-memory max error is0 for purified and2.98023224e-8 for orthogonal, under1e-6. Perturbation-distance errors are0 and1.86264515e-9. Nonzero decoded feature response is.00478692/.00514219, proprio response.00201125/.00294151, probability response.01972244/.01755669; every value exceeds1e-8. Probability normalization error is at most1.19209290e-7, under1e-5. Thus the shorthand that every decoded delta exceeds.0047 would be inaccurate: that lower bound describes feature output, not proprio output.

Double unitarity/orthogonality errors are at most1.9984e-15; density oracle max error9.7145e-17; global-phase decoded error1.3878e-16. All satisfy the fixed thresholds. The six selected finite differences have maximum absolute error3.6554e-11. Initial hidden action-layer gradients are exactly zero as predicted by zero final heads; transition-head, bridge and decoder gradients are finite/nonzero. After nonzero fixture insertion, all recorded parameter-tensor norms are positive, including hidden action layers. These are aggregate norms, not proof that every coordinate is identifiable or nonzero.

These numbers are **runtime assertions/results of the reviewed immutable checker**, supported by successful terminal execution and matching artifacts. They are not a second independent execution of dense algebra or gradients by the reviewer. The checkpoint/repeat/prefix, PSD/trace, basis Gram and shape conditions are enforced in that checked source; report success means they executed without raising. Saved nonzero model states/outputs provide the forthcoming GPU reference. Source cache unchanged is a runtime hash assertion plus the parent's postrun evidence, not a new reviewer model/cache execution.

## Next action, sole hypothesis and review time

The accepted engineering hypothesis remains that a host-free causal recurrent state and decoder can work with matched initial memory and measured bounded cost; ordinary orthogonal recurrence is the classical explanation/control, not a presumed quantum-specific benefit. CPU evidence supports algebra/interface correctness on these fixtures, not useful learned prediction, training convergence, scalability or advantage. The smallest next comparison is the already authorized two-arm13-update/5-forward GPU profile, request1H100/2CPU/16GiB5minutes (.0833333333GPUh/.1666666667CPUh), subject to exact package review, corrected exact-TRES validator, fresh live preflight and dual-budget reservation. No full training campaign or extra data is accepted.

Next review: exact immutable GPU profiling package before submission, or substantive new evidence. During any queue/run, parent-coordinated review within30minutes and promptly at state/result changes; there is currently no unaccounted job.
