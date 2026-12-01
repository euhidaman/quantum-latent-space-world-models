# F6 prospective CPU viability profile

UTC: 2026-10-20T11:46:29.379484+00:00
Verdict: **ACCEPT as a useful bounded design direction; exact executable acceptance remains required.** No job submission is accepted by this prospective note.

Reference F1 profile source SHA256 `d7e1fe5e4fa3636244233005dfe40d7c9bc68dfb9a7b202af2b12c20862b7492` and accepted report `0abd93f5734e034acab7ff0bf7bc671be0f23d3f71b3c5b7fa9a87f24fc328c5` directly inspected. The source uses four arms, seed17, fixed first32 training rows, Adam.003, clip1,25updates; first5 warmup, last20 measured. The timed region includes forward/loss/backward, per-parameter finite-gradient checks, clipping and optimizer update, with CUDA synchronization around it. F1 preserves25 losses and gradient norms, final weights/predictions and20 timings, not25 per-step weight snapshots.

## Why this is useful

For these tiny matrices/recurrent loops, CPU viability cannot be inferred from GPU hardware throughput or queued start times. A small fixed CPU replay can support resource choices for future jobs without another scientific-model comparison. It is independent of F4 duration learning and must neither duplicate its fit nor motivate cancellation/resubmission of the queued job. This is a scheduling/implementation measurement, not learning advantage evidence.

## Frozen requirements before submission

- Use exact hashed F1 initial tensors and data/batch, FP64, same model code and optimizer settings. Seed reinitialization is an additional equality check, not a replacement for historical tensor binding.
- Preserve25 update losses and gradient norms, final model/predictions, fixed warmup/timed counts and identical instrumentation except CPU requires no CUDA synchronization. Do not claim comparison with nonexistent intermediate F1 parameter/optimizer snapshots.
- Freeze per-element absolute1e-8 plus relative1e-7 checks prospectively, stating the reference side for relative error. Report per-arm maxima/counts for loss, gradient, final weights and predictions. Cross-backend divergence is a measured restriction, not permission to widen tolerance after results. Preserve all arms/failures; stop on nonfinite values/deadline, and retain partial evidence.
- Record CPU model, actual allocation, threads/inter-op threads, library/backend versions, deterministic settings and peak resident memory. Do not infer energy, aggregate-system speed or equal occupied-device efficiency from one CPU node against a historical H100 allocation.
- Compare the fixed20-step instrumented distributions descriptively (mean/median/range), accounting separately for process setup and whole allocation. A25-step microprofile does not guarantee500/2000-step throughput, other batch sizes or concurrent load. Any future routing decision needs a conservative runtime margin and its own preflight.
- Independent output audit must bind source/data/initial/final artifacts and accounted producer, replay saved outputs, and recompute timing/trace parity. The CPU profile itself is new computation, not an independent repeat of F1's original algebraic certification.

## Costs, interpretation and next gate

Proposed60s oneCPU8GiB producer plus60s oneCPU8GiB audit requests0GPUh/0.033333333CPUh; inclusive0.05CPUh cap includes failures, with no automatic retry. A45s producer runner leaves15s for setup/teardown within allocation; this is plausible but unverified and timeout must remain charged. Preserve audit/closure resources and single-CPU concurrency. No model/data downloads or development evaluation are needed.

No new scientific hypothesis beyond future CPU viability is recommended. F4 remains the priority classical-competence test; parent reports pendingPriority around11:45UTC with uncertain12:27UTC estimate. No independent query in this design review. Existing F4 reviewer deadline remains11:58:45UTC or earlier substantive change. No computation job, inference, code/output/ledger change or delegated agent performed by reviewer.
