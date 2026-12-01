# Realification/resource review and F4 periodic execution review

UTC: 2026-10-20T11:01:48.130145+00:00
Verdict: **ACCEPT realification algebra; REVISE exact-classical-capacity wording to distinguish the implemented softmax family.** F4 execution remains accepted and unchanged.

Resource note SHA256 `c80391ef1d6c7fd7b0ce35d6bfac1df0ca8cac196c6e6f90f41fc394c93d8f12`. Model source remains `8db9eb1cb8992bc0f9f124050c8e6123ec6fbed75d98dff72c271617f1d438bd`; process `d1c4c6119249309654834104723ab4fc4ae18f7219af0558df79b40c3dbe558b`.

## Algebra and resource measures

R preserves multiplication and adjoints. For sigma=R(rho)/2 and L=R(K), L sigma Lᵀ=R(K rho K†)/2. Trace of a realification doubles the real part of the original trace, so the1/2 normalization restores identical outcome probabilities. Completeness maps to I_(2d), and conditioning/marginalization commute, yielding identical finite-word distributions by induction.

Each rho eigenvalue lambda becomes two sigma eigenvalues lambda/2. Thus S(sigma)=S(rho)+ln2, including zero eigenvalues; both terms in Holevo chi acquire the same additive constant, which cancels. Unconstrained real2d density instruments constitute a larger family; their maximal ln(2d) information bound does not describe the restricted image of a specific realified ensemble. These conclusions are direct linear algebra, not a performance or novelty claim.

State-coordinate and dense storage counts in the table are correct. Packed storage, instrument parameters, temporary working memory and optimizer costs remain separate. Neither equal raw parameter count nor one matched initial-memory scalar establishes equal capacity or dynamical geometry. Arbitrary nonlinear GRU hidden width does not imply the same Hilbert-dimension bound.

## Necessary interpretation correction: zeros and finite logits

An exact eight-state classical quotient exists in the family of **nonnegative** stochastic instruments, and can be embedded into a nine-state simplex. However the implemented Classical9 maps finite logits through softmax, so every joint outcome-transition entry, and hence every entry of the summed transition, is strictly positive. The sparse quotient's zero transitions are not attained by that parameterization at finite logits. Label the table statement as a fact about the full nonnegative simplex-instrument family, not a demonstrated exact realization within the current finite-logit implementation.

There is also a direct obstruction to exact infinite-process realization by this strictly positive transition family under neutral actions. True position parity alternates deterministically, and independent emission noise leaves the stationary observed parity autocorrelation equal to (0.95)²(-1)^k for k≥1. It does not decay. By contrast, a strictly positive n×n stochastic transition T has epsilon=n*min(T)>0 and decomposes as epsilon*U+(1-epsilon)*S with U uniform stochastic and S stochastic (epsilon=1 is immediately mixing). Its state-distribution differences contract at least geometrically, so fixed bounded output correlations converge to their stationary product; they cannot retain this nondecaying alternating correlation. This is our mathematical inference, not an additional numerical result.

The caveat **does not invalidate F4**. F4 asks about a fixed finite masked-score competence threshold, not exact infinite-horizon representation. Near-boundary probabilities can approximate long retention, and the duration intervention remains useful. Keep exact realizability, finite-score approximation and optimizer behavior distinct. No parameterization change to the active job is recommended.

## Independent F4 state check

Read-only supported-environment scontrol query of recorded job24655284 around11:00UTC returned PENDING,Reason=Priority,RunTime0,AllocTRES=null; requested fullH1001,CPU2,8GiB,5minutes,approved rrg-lajoiepy_gpu account and base/automatic-backfill route. Requeue0/Restarts0; command/workdir still the accepted snapshot. Scheduler estimated12:50local(16:50UTC), uncertain. No log/output exists and the unique scratch output directory is empty, consistent with pending state. This is no new execution or scientific evidence.

Manifest remains `cfa537a7e27821cc1ca882ea226abc8c0dd8ecb702477678c22ec68e8992cb74`; all19 source hashes match. Ledger retains0.083333333GPUh/0.166666667CPUh reservation. Global spent0.346111111GPUh/1.110277778CPUh; unreserved3.570555556GPUh/10.723055556CPUh. No cancellation, submission, inference, source edits or ledger changes performed by reviewer.

One prioritized action remains F4 completion followed by its exact dependent audit. Parent maintains5–10minute scheduler cadence. Next reviewer deadline **2026-10-20 11:31:48 UTC**, or prompt state/failure/result/material change. No automated reviewer wake or background service exists.
