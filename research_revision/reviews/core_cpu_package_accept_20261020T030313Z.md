# Independent standalone-core CPU package review

UTC: 2026-10-20T03:03:13.578448+00:00

Verdict: **ACCEPT — exact CPU package only**, subject to the already required fresh live scheduler preflight and durable budget reservation. This is acceptance to execute the correctness checks, not a claim that they passed. GPU implementation/submission remains a separate gate.

Package: `runs/core_cpu_20261020T030138Z_eb33e980`.
Manifest SHA256: `187b3de1cc91883225fb8c57f18c10a0430dc269c1b18accbe0d8a36f7247e35`.
All 16 manifest-listed files independently hash-verified from the reviewed snapshot; companion JSON records these hashes plus the lightweight budget-test receipt, current ledger and authorization. Paths resolve inside the authorized owned project/scratch roots; output scratch directory is currently empty. No model code, tests, jobs or inference were executed by this reviewer.

## Code and scientific checks

I read the complete latent core, CPU checker, package builder, job, allocation checker, submission wrapper, both budget helpers, routing/preflight code and budget-test source/receipt. Config and protocol hashes are unchanged from the accepted pre-implementation design.

The implementation initializes the two arms with the same seed, common real parameter shapes and zero action heads; the saved parameter digest excludes differing non-trainable bases. It maps the normalized bridge's 32x4 real state into the intended 16x4 complex purification, computes action-only matrix exponentials, and decodes only recurrent probabilities and fixed positions. No original predictor, model checkpoint loader, external service or encoder execution is imported. The inference function accepts only initial features, initial proprioception and actions. Target tensors occur only in the loss. The sanitizer clones the three whitelisted fields; future targets and cached host predictions are deliberately poisoned then compared for unchanged inputs and predictions. The bundle includes separate loss targets, which is appropriate supervised profiling data rather than an inference input.

The checker validates the four selected training rows, source cache hash, normalization statistics from the pinned accepted encoder-cache report, exact parameter count, matched initialization/predictions, 50-step identity memory, normalized perturbation-distance retention, informative nonzero action effects on **all decoded outputs**, last-action prefix invariance, repeatability, checkpoint reload, density/trace/PSD/unitarity oracles and three central finite differences. Nonzero CPU model/output fixtures are saved before conversion to double, avoiding an identity-only GPU comparison. Global-phase decoder invariance is checked explicitly. All relevant parameter groups must receive finite/nonzero gradient norms; the expected initial hidden action-layer zero gradient is recorded and asserted.

These checks are meaningful engineering evidence if they pass. Finite differences sample one transition-head coordinate, one bridge coordinate and one visual bias; they do not establish every Jacobian entry. The purified basis constants originate in float32, so Gram comparison uses the explicit 1e-7 tolerance while double skew/unitarity/density checks use 1e-9; this is numerically reasonable and does not change the frozen dense-oracle threshold. Equal raw parameters still do not imply equal effective capacity or observable generator directions. The completed auxiliary results are not modified or rerun.

## Files, execution and accounting

The shell uses the existing project environment and read-only authorized environment reference, routes temporary/cache writes to owned run directories, disables bytecode/external tracking/asset access and uses one CPU thread. The Python socket audit blocks attempted network connections. Outputs use exclusive creation, retaining failures and partial evidence. All substantial checks are inside Slurm.

The fixed CPU request is **1 CPU, 8 GiB, 3 minutes**, consuming at most **0.05 CPU core-hours**, no GPU. The submission wrapper accepts only the exact core request and milestone, verifies all snapshot hashes, blocks unresolved or duplicate submissions, locks the ledger, performs live approved-base eligibility/test-only and a second queue check, then durably reserves before one sbatch call. Ambiguous submission remains reserved. Automatic routing validation is unchanged and confined to the approved matching route.

The new budget helper recomputes actual plus reserved usage, rejects missing/invalid/negative/nonfinite usage and untagged post-authorization jobs, counts failed accounted jobs, and enforces both global and milestone remaining balances. The five supplied stdlib test cases cover historical exclusion, failed/queued usage, both cap exhaustion cases, unknown/missing information and invalid values. I inspected these tests and their successful receipt; I did not relabel the builder's test execution as my own. Reconciliation retains reservations for missing/nonterminal accounting and validates owner/account/routing/CPU/GPU allocations before charging actual elapsed allocations. Current ledger has no outstanding reservation and retains full core caps .25 GPUh/.55 CPUh within global remaining 3.9477777778 GPUh/11.6283333333 CPUh.

## Required correction before GPU package review

The allocation checker's GPU branch currently tests substrings in `AllocTRES`; strings such as `gres/gpu=10` would contain `gres/gpu=1`. This branch is not executed by the accepted CPU job, whose no-GPU substring exclusion is sufficient. Before the future GPU package, parse AllocTRES into exact key/value pairs, require aggregate GPU count exactly one, and invoke the already reviewed full-H100 subtype validator. Preserve the current CPU snapshot. No GPU acceptance follows from this verdict.

## Next hypothesis and review

The sole prioritized hypothesis remains the accepted host-free causal recurrent graph with matched initial memory and bounded profiling cost. Ordinary orthogonal recurrence is its classical control/explanation; leakage, missing decoded action response, invalid density, failed gradients or memory mismatch falsifies the engineering check. The immediate smallest test is this exact CPU package at .05 CPUh, explicitly authorized inside the milestone. Next review is prompt CPU terminal output/accounting review or a substantive code change, and within 30 minutes while a job queues/runs as coordinated by the parent. Full training remains outside approval.
