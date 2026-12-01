# J7 candidate: positive compression under owned recurrence

Prospective21October2026. Design draft only; NOT frozen, registered or accepted for execution. Depends on final J6 acceptance and independent design/material/package review. No new assets, training, optimizer, extra seeds after results, or reopening of F3/J4. The method is a proposed constructive integration of established local purification and canonical tensor rounding, not a novel mathematical theorem.

## Question, competing explanations and decision

Does bounded locally purified recurrence preserve future joint occupancy information better than a resource-comparable positive classical mixture under the same action/observation history? Snapshot compression alone does not answer this. Competing explanations include ordinary tensor-chain correlation structure, different compression objectives, conditioning sensitivity and capacity; a mixture comparison cannot uniquely identify a quantum mechanism.

Primary comparison: rank2 purified filter versus the fixed low-memory mixture at n4, mean future joint-occupancy TV across all original J3 conditions/origins/plans/horizons, grouped by16seed blocks. A candidate predictive gain requires mean improvement >=max(.002,10%mixture mean), with all16paired seed differences reported and a paired seed-block bootstrap95%interval (10000resamples,RNG73021) whose upper bound is belowzero. These are prospective feasibility criteria, not a clinical/practical or SOTA threshold. Rank4 is capacity context and cannot rescue a failed rank2criterion. Report runtime/memory even if this accuracy criterion passes; practical advantage additionally needs a credible measured tradeoff against the exact classical filter, not merely fewer logical coefficients. No new threshold is chosen from J7results.

An independently validated failure closes this constructive recipe as a negative controlled comparison, not the representation family. Saved local discarded norms, evidence masses, state errors and learning-free recurrence localize the cause. A further experiment needs a concrete unresolved question; no automatic rank/order/gauge sweep.

## Frozen-data proposal and information path

Reuse the accepted J3 locally generated observations/actions and exact reference artifacts for n2/3/4, seeds63001..63016,16steps, strong/mild contrast×gap0/4.192 paired filtering cases,48physical paths,16independent seed blocks. Same origins4/8/12/16, horizon1/2/4, two query plans including h4action-cancellation control. This is reused development data; no untouched evaluation or new natural-image claim. Reference outputs never enter approximate state inference beyond the shared deterministic initialization.

Observation history/counts/mask and known actions→own prior→known local stochastic transition→available count likelihood→positive approximation→future joint occupancy distribution. Missing observation means no conditioning; observed zero is informative. Query future actions have no future sensor input. Use allconditions, even those where simple classical inference is already sufficient. Do not reweight them after seeing results.

## Arms and fixed algorithms

1. Exact dense filter: shared truth/floor, replayed against J3. Count its native operations and storage; it is a competent practical alternative at these small sizes.
2. Purified rank2 and rank4: deterministic point prior, exact J5-style local action and count update, exact per-x auxiliary reduction, canonical bond rounding to the selected rank, normalization, then exact per-x auxiliary reduction. Round after every action and available observation; missing observations do nothing. During hypothetical future prediction use the same prescribed update/compression, not the archived future exact state. No optimizer or reference teacher.
3. Classical positive mixture at two capacities. Every component is a normalized product distribution; exact local dynamics, exact count-assignment branching, byte-identical component coalescing before deterministic largest-weight pruning. No tolerance-based merging. Normalize using full branch evidence, then selected mixture weights; record omitted mass. Missing frames do nothing. Tie-breaking uses a deterministic lexicographic component key and does not use reference error.
4. A single-product moment projection may be retained only as an explicitly weak diagnostic; it is not the main comparator and cannot replace either mixture or exact filter. Decide whether to include it before freezing, not after results.

Memory-budget proposal: for purified bond cap r, auxiliary cap after exact reduction<=L*R. Safe maximum FP64 scalar count at n>=2 is B(n,r)=12*r^2+6*(n-2)*r^4. Mixture component count M=floor(B/(1+6n)), counting weight plus6nprobabilities. For n2/3/4, r2 gives M3/7/9; r4 gives M14/90/130. These are fixed maximum retained-byte budgets, not equal current storage or equal expressivity. Early-step actual tensor ranks may be smaller. Count all index/shape bookkeeping, branch expansion, shared operators, query workspaces, saved diagnostics and processRSS separately. No inference dense q cache for either compact arm; dense expansion for audit is explicitly separated and costed.

## Canonical rounding and correctness

Combine physical x and auxiliary alpha into local index. Left QR then right-to-left thinSVD; retain all available values up to fixed bond cap, no singular threshold. No intermediate normalization; final normalization once, failure if zero/nonfinite. Record input/final norm, each retained/discarded singular norm, QR isometry and reconstruction residuals, SVD reconstruction residuals, pre/post bonds and auxiliary dimensions. After per-x reduction, subsequent approximation depends on that chosen auxiliary basis; this is a disclosed algorithmic choice.

The exact-arithmetic local bound min(1,2sumdiscarded_norms) is evaluated numerically, not called a formally certified floating-point enclosure. For fixed small fixtures, check dense actual stateTV<=evaluatedbound+1e-10 and all norm/QR/SVD residuals<=1e-10 relative to appropriate inputnorm (absolute floor1). Preserve failed cases. No global filtering bound is asserted after selective conditioning.

Correctness fixtures before evaluation: product/deterministic prior, full-rank no-loss equality, normalized random rank-deficient/gauged states, fresh action/sensor path, missing versus zero, impossible evidence handling, all-probability positivity/normalization, independent mixture branch law and omitted-mass TV bound. Same1e-10FP64 gates; no backend tolerance relaxed after execution. Full decoded probability checks cover these tiny fixtures and saved benchmark states; compact forecast queries must agree with independent dense scatter from decoded saved state at the appropriate forecast endpoint.

## Metrics, saved evidence and audit

Per-step stateTV to exact reference (diagnostic), evidence mass, omitted/discarded norms, actualcore/component bytes and update time; per-origin/plan/horizon full joint-occupancy forecasts and TV. Preserve allfinal/state checkpoints and enough PRE/POST data to replay owned recurrence, not only aggregates. Per-trajectory/seed/condition/horizon summaries and practical effect sizes. Pairedbootstrap resamples16blocks, not windows or timing repeats. No trainingloss/learningcurves because there is no fit.

Independent audit reconstructs known dynamics/sensor and every saved state transition, validates positivity, normalization, local approximation residuals and forecast reductions, and rehashes outputs. It does not reuse producer reducer/mixture-pruner implementation. Source/code/config/dependency hashes, allocated/resources/timers/failures and reviewer records bound immutable runs. Distinguish algorithm-only timings from diagnostics/serialization/allocation; no historical cross-node speed ratio as matched benchmark.

## Cost and gates

Proposed total stage0GPU/.60CPUh, deducted from remaining global allowance, not added. One CPU4GiB job at a time.120s correctness/profile job; up to900s full comparison; up to900s independent audit;120s retained for a diagnosed separately reviewed retry only. This totals2040CPU seconds (.566667h), leaving stage slack. Runtime requests for full run/audit must be reduced or justified from measured frozen-profile work before exactpackage review; no automatic900s target. Internal timeout leaves time to write failure evidence.512MiB outputcap perrun, explicit intermediate allocations bounded and prechecked. Recent scratch quota ample; fresh check before writes.

Profile is a prerequisite, not an excuse to drop expensive arms/cases. It must assess representative largest-core/branch/query work and all correctness fixtures without model selection. If complete execution/audit cannot fit the stagecap, stop and revise the costed design transparently before submission; no partial result called complete. No automatic retries, ambiguous submissions or duplicate packages. Existing locked coordinator/closure reserve/Lajoie base+automaticbackfill/preflight rules apply.

## Interpretation and integration

This is known-dynamics multi-object belief inference, not learned visual prediction. The count sensor has an exact simple frontend; V2centroid remains stronger than DINO and no encoder is required. Success would justify assessing a genuinely ambiguous visual likelihood or a larger controlled scale only after classical alternatives and costs are understood. Failure should distinguish recurrence loss, approximation objective, optimization-free representation and task-specific classical suitability; it does not dismiss all density/tensor models.

The source-supported adaptation opportunity is positive structured approximation under causal observation updates. Whether that yields a novel useful method remains open. No planning, uncertainty-calibration, quantum-computation or main-track-readiness claim follows from this experiment alone.
