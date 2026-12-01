# Independent core GPU profiling package review

UTC: 2026-10-20T03:10:51.601591+00:00

Verdict: **ACCEPT — exact bounded GPU profiling package**, subject to fresh live eligibility/test-only and durable dual-budget reservation before one submission. No profile result or scientific performance claim has yet been accepted.

Package `runs/core_gpu_20261020T030939Z_717199fb`; manifest SHA256 `aeffc3da976e0397c9bf3d683b062fa99f052224343a8351d9307147986c0002`. I independently verified **16 manifest-listed file hashes**, CPU gate report hash/status, both actual CPU artifact hashes/sizes, owned resolved destinations and empty output directory. Companion JSON pins every reviewed artifact and records the unchanged files inherited from the accepted CPU package. No model execution, tests, jobs or source edits were performed by this reviewer.

## Implementation assessment

I read the full new GPU profiler and corrected allocation validator. The latent core, CPU oracle helpers, frozen protocol/config and all budget/submission/routing/reconciliation helpers remain byte-identical to their reviewed CPU versions. The GPU shell changes only the appropriate run path, profiler entry point and two-thread allocation. The allocation validator now parses exact TRES keys, requires aggregate GPU count exactly one and invokes the full-H100 subtype check, closing the prior substring weakness. Owner/account/base-or-approved-automatic-route, one node, two CPUs,16GiB,five-minute request and exact command/workdir are checked before profile execution.

The profiler loads only the sanitized bundle and the accepted nonzero CPU references. Original feature-cache path is provenance metadata, not a read performed by the GPU profiler. The runtime tensor-open audit rejects other recognized tensor/checkpoint files outside its own output directory and blocks network calls; this is supporting evidence alongside code inspection, not a general security proof. Initial features/proprio/actions feed the model; separate targets feed only loss. No original host predictor or encoder forward enters the graph.

Each nonzero fixture is strictly loaded and compared against CPU outputs using the frozen5e-4absolute/relative tolerances. Fresh seeded models then start the actual profile, preventing fixture parameters from contaminating initialization. Initial parameter hashes must match across arms; each has72,482real parameters. Both initial model/optimizer/RNG snapshots are written before updates.

The explicit loop performs exactly13optimizer updates per arm, with3warmup and10timed updates, shared alternating two-window batches and alternating arm order. Full-step timing synchronizes CUDA before/after and includes zeroing, forward/loss, backward, finite-gradient checks, clipping and Adam update. Timings therefore measure this instrumented correctness/profile step, not uninstrumented kernel cost. Five additional timed no-grad forwards per arm follow training; CPU comparisons, behavior checks and reload validation add untimed correctness forwards, so 'ten forwards' must be labeled **ten timed profiling forwards**, not total model executions.

Post-update checks require informative decoded action sensitivity, repeat/prefix invariance and normalized finite outputs. Changed parameter digest and strict checkpoint reconstruction with bit-exact saved predictions are enforced. Four checkpoints preserve model/optimizer/RNG states; failures write a failure report and retain created files, without a retry loop.

## Memory and interpretation

Both models and common data remain resident during measurements. Reports include parameter/buffer bytes, initial aggregate allocated memory, per-step baseline/peak/incremental allocated memory and peak reserved memory. Reserved memory includes allocator history and cannot be interpreted as an isolated arm's minimal requirement. Gradients/optimizer allocations are reflected in aggregate peaks. The shared recurrent-state payload is **128real FP32 scalars per example =512bytes/example,1024bytes for batch2**, excluding operators, decoder activations, gradients and optimizer state; report this as a derived representation size, since the profiler does not emit a separate state-payload field. Do not call this full activation memory. No extra execution is needed for this accounting clarification.

The accepted CPU evidence establishes matched identity-memory initialization and meaningful nonzero fixtures. This GPU profile tests implementability/cost; thirteen updates on four training windows cannot establish prediction quality, convergence, generalization, advantages of phase, or a superior world model. Gauge/null directions and unequal constrained dynamics families remain explicit limitations. The separately drafted training comparison is not authorized by this review.

## Scope, cost, next review

Exact request: **1fullH100,2CPU,16GiB,5minutes** =.0833333333GPUh/.1666666667CPUh. Current ledger is fully accounted with no reservation. Core remaining .25GPUh/.5425CPUh covers it, inside global remaining3.9477777778GPUh/11.6208333333CPUh. The unchanged wrapper recomputes both budgets, blocks unresolved/duplicate/concurrent jobs, compares eligible approved-base estimates using actual fixed requirements, durably reserves before sbatch, and retains ambiguous reservations. Approved automatic matching backfill routing only; no account changes or enlarged allocation.

The sole next hypothesis is still host-free, action-conditioned recurrent implementation with memory-matched orthogonal control at bounded measured cost. Classical recurrence explains any correctness or speed result absent further evidence. Failed CPU/GPU agreement, invalid gradients, target leakage, missing decoded action response or failed checkpoint reproducibility falsifies this engineering milestone. This exact comparison and cost are explicitly authorized; no additional study is inferred.

Next review: prompt state-change/failure/terminal outputs and reconciled accounting, with parent-coordinated active-job review no later than30minutes after this review if still queued/running. Any material code/config change requires a new exact-package verdict before execution.
