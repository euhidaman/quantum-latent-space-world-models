# Independent head diagnosis result review — ACCEPT

UTC: 2026-10-20T07:08:55.453396+00:00

Scope: final evidence acceptance for the prepared conditional affine-head diagnosis only. No round submission is accepted by this review.

## Exact evidence

- Fit manifest: `9465977bf8ffe2a7440412b86ea2682e4e7ef8547fb4b940235ac5003d8bf536`; report: `f3bf5b1044fb5b60016e43e2143dfa834c290bb43bc2db70cd63f909c8cd43ab`.
- Audit manifest: `e06f921622cf9c608b3f4e3033a9e744c2cae985ec248619336189248171db10`; report: `18bdcdfdba940a5cc7a3b01f76545934713bb18d5ec05804aa262b575200def8`.
- All 12 source hashes in each manifest were reread and matched. Allocation receipts bind jobs 24645905 and 24646176 to the approved CPU account/base partition, one CPU, 8 GiB, and respective 60/120-second requests. Saved sacct receipts show both COMPLETED/0:0, 12 allocated seconds each. The initial failed job 24645699 remains charged 17 seconds.
- Stage total: 41 CPU allocation seconds = 0.011388888889 CPU core-hours, zero GPU. Ledger has no reservations; global remaining 3.831388888889 GPU-hours / 11.343888888889 CPU core-hours. This review inspects archived scheduler receipts, not a new live scheduler query.

## Observed findings and verification limits

The accepted audit implementation independently reloaded pinned states, checked saved hidden/design/coefficient bindings, recomputed projections and metrics, and replayed original/refitted models. Its completed report records both seeds rank 33, zero cross-node CPU replay differences, bit-identical unaffected proprioception, and passed independent projection checks. I inspected source and recorded output; I did not execute model inference or personally rerun the tensor reductions.

Fit results: seed 17 aggregate feature MSE 0.0476327219052 to 0.0446328938375 (6.297830% reduction); seed 29 0.0468377888145 to 0.0436559525533 (6.793310% reduction). Both still miss the historical tiny-fit feature criterion. Conditions approximately 51.21/48.35 and normal residuals below 6e-15 support the numerical conditional least-squares result; no formal interval certificate is claimed.

The original strict parity failure remains documented: two seed-29 feature entries exceeded the earlier near-zero element tolerance. Revised element tolerance 1e-5 absolute/relative passes while independently frozen per-horizon metric parity remains below 3e-9, well within 1e-7. Scientific success criteria were not relaxed.

Interpretation: the existing affine feature head was suboptimal conditional on its learned hidden states, but refitting that head alone does not repair competence. This is not a bound on jointly trainable representations, all optimizers, or generalization; it does not establish any quantum benefit. All three overlapping windows belong to one training episode.

## One prioritized next hypothesis

Fixed additional end-to-end optimization of the same classical recorded/blind residual models may reduce the remaining errors. The fair comparison continues original pre-LS model **and Adam** states for seeds17/29 with identical streams; prospective seed43 is a separately labeled fresh replication. Failure under that fixed schedule would not prove a capacity floor. Proposed planned cost .10 GPUh/.25 CPUh with round cap .15 GPUh/.40 CPUh is within the adaptive authorization, subject to exact package, atomic parallel guard, and dependent audit review. No quantum comparison is unlocked by this result.

Next review: exact Round1 package/guard before submission, then execution change/result or within30 minutes of active jobs.
