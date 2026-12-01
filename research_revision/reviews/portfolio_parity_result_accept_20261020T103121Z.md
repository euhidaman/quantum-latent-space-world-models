# F3 parity diagnostic — final independent result review

UTC: 2026-10-20T10:31:21.001944+00:00
Verdict: **ACCEPT** the verified no-fit diagnostic evidence. This does not establish classical competence, a quantum mechanism, or main-track readiness.

## Bound evidence

- Producer job 24654887, manifest `69451e025039cc74c755061c4eda5dbb18300ef5284f4dcaf4709b84e1190472`; report `3e9a6f190573676401e8ffe2422ea79f79e58ac00f47d7727f812180afb85d2c`.
- Independent numerical audit job 24654995, manifest `6c75f61a4f725196c659e4988b4d3569ac59299d284f3278a28ff33853877543`; report `b5431edbc4f80c2f78bdbe1de3924e467d66a4a1fc1f429ba442b4827a70a350`.
- Frozen protocol SHA256 `927ca8cfde208bb59af18950930e2f2e83c9b88e3af2890f6358f9bf7c9e4442`; diagnostic source `c06cb003bde0ebcbc9712e0a27f65d9d9e6063fbf17bcbad3930bf48de31a97c`.

I inspected the exact source/manifest bindings, saved producer and audit reports, source hashes, equality of home/scratch reports, and terminal accounting receipts. The allocated audit independently reconstructed four-phase parity predictions and KL components; maximum recomputed difference is 6.66134e-16 and KL chain residual 5.55112e-16. Both jobs completed with exit 0:0, one CPU and 8 GiB, respectively 7 and 8 allocated seconds. This stage used 15 CPU seconds (0.004166667 CPUh), zero GPUh. No fitting or deferred privileged physics fit ran. I did not rerun model or tensor computations in the reviewer session.

## Observations and interpretation

HQMM minus Classical9 mean oracle KL is -0.3186023: parity component -0.2973287 (93.32% of the signed gap), within-parity component -0.0212736. Against Classical4, the corresponding parity fraction is 93.29%. Ordinary parity prediction therefore accounts for most of these particular predictive error gaps.

HQMM minus GRU8 is -0.0206121: parity -0.00111146 (5.39%), within-parity -0.0195007. It would be incorrect to say the parity-only explanation resolves the HQMM–GRU difference. Within-parity improvement does not identify an internal velocity representation or quantum mechanism.

The parity-only baseline has oracle KL approximately 0.232429. HQMM seed17 is better by 0.0326116 and fails the frozen similarity screen; HQMM29/43 and all three GRUs pass that screen. Thus the simple parity baseline does not describe every learned HQMM equally well. Signed gap fractions and conditional trajectory resampling do not estimate variation across new training runs. The original F2 classical competence gates remain false. Unequal initial memory and optimization geometry remain unresolved confounds.

## One prioritized next hypothesis: classical optimization duration

Recommend a single fixed extension of Classical9 and GRU8 from 500 to 2000 updates, three paired seeds, unchanged architecture, initialization, Adam, learning rate, clipping, objective and data. This tests whether the original classical failure partly reflects limited optimization duration. The existing late training trace supports this most strongly for Classical9: mean losses over steps 401–450 versus 451–500 decline from about 1.2333→1.1636, 1.2088→1.1372 and 1.1988→1.1339. GRU traces are comparatively flat/noisy; this is descriptive, not proof of convergence and not a new adaptive stopping rule.

Before any exact package acceptance:

1. Reconstruct the first 500 updates using the exact saved initialization and batch prefix. Optimizer state was not saved: call this replay reconstruction, not restoration of a stored optimizer. Require prospectively fixed same-backend model/prediction/loss parity at step500 before continuation; archive the recreated optimizer state and diagnostics.
2. Freeze one batch-stream extension and all 2000-update endpoints before execution. Preserve the original 500-update evidence; no development-selected stopping, checkpoint, initialization or learning-rate change.
3. Keep the competence threshold and parity/within-parity decomposition unchanged. Explicitly report 2000 classical updates versus 500 HQMM updates as unequal optimization budgets; this is a classical-competence diagnostic, not an equal-budget superiority ranking.
4. Save initial, replay500 and final model/optimizer/RNG states, streams, timing and all predictions needed for an independent audit. Full source/allocation/output hashes and failure accounting remain mandatory.

A 300-second one-H100/two-CPU producer plus 60-second one-CPU audit requests 0.0833333 GPUh and 0.1833333 CPUh. A proposed inclusive cap of 0.12 GPUh/0.30 CPUh fits the current global remainder but does not authorize arbitrary retries. This is design advice only; require a frozen executable, guard registration, independent exact submission acceptance and scheduler preflight. No additional experiment is accepted by this review.

## Closure and next review

Global accounted usage at this review: approximately 0.346111111 GPUh/1.107777778 CPUh; remaining 3.653888889 GPUh/10.892222222 CPUh, zero reservations. F3 may close with validated limited evidence. Next review: the new exact F4 package, a substantive correction, or a new result; no unchanged periodic review is needed while no job is active.
