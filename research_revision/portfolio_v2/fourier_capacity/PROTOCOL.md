# F3c: training-only bandwidth and predictive-capacity diagnostic

Frozen prospective draft,20October2026. Independent of queued F3 learned results; does not alter, extend, or rethreshold F3. Material design/math and exact implementation review required before execution.

## Question and competing explanations

Does the ideal finite-bandwidth Born representation impose a nontrivial predictive-error floor on this task's training beliefs, or does the state-level concentration restriction disappear through the future-outcome readout? A sharp posterior alone does not establish a predictive limitation. This diagnostic evaluates a necessary-capacity relaxation without fitting. It cannot establish actual attainable errors or explain a learned result by itself.

Source: independently reviewed F3 correctness/profile checks24686619 (complete TRAIN-array regeneration is newly required here), runs/portfolio_fourier_amortization_checks_20261020T185057Z_a32bfa15/report.json and its bound data.npz. Read only train_reference,train_condition,transition,emission,train_queries; never load development/calibration arrays or learned F3 results. No new assets. Exact full NPZ hash verified but other arrays not materialized.

## Derived mathematical relaxation

For the ideal orthonormal degree-K amplitude family on N=256midpoints, p_j<=(2K+1)/N. With epsilon=1e-8uniform mixing, every q_j lies in [l,u], l=epsilon/N,u=(1−epsilon)(2K+1)/N+epsilon/N. Use K=3and6, the two previously specified amplitude bandwidths. This box is a superset of the family, so its optimal scores bound representational limitations from below; it ignores phase/gauge and most algebraic constraints. It is not a bit-level certificate for rounded FP32 networks.

For reference p, minimal state TV over the box is max(sum_j(p_j−u)_+,sum_j(l−p_j)_+). Both bounds follow from mass conservation; feasibility follows by redistributing excess mass within available box slack. Here p comes from the floor-normalized FP64 reference.

For a future-event indicator subset S of the17outcome bins, w_j=sum_{y in S}Q_yj. Max q.w over l<=q<=u,sumq=1 is obtained by setting q=l, then allocating residual mass to descending w with at most u−l per coordinate. Minimum is the ascending order. These are exact LP optima in real arithmetic. For r=Qp, max(0,r(S)−upper(S),lower(S)−r(S)) lower-bounds TV(r,Qq). Take the maximum over all nonempty proper contiguous bin intervals,152events (17*18/2−1). Pinsker gives KL(r||Qq)>=2*TV_lower² in nats. Round numerical bounds conservatively downward by1e-10, clamp0. These are ideal-family numerical lower bounds with disclosed FP64 tolerance, not interval-arithmetic proofs.

Queries: same four training operators, horizons1/4 and constant±1plans. Use all25posterior times; summarize origins4..24 separately for comparison with fixed F3 scoring. No final development decision is made here. Preserve every per-trajectory/time/query/bandwidth bound, state concentration, all event optima and witnesses, plus projected amplitude6/amplitude12 actual errors as upper witnesses (not global minima). Decode/project uses pinned F3 process.py.

## Fixed checks and outputs

- Check all source hashes/accounting, finite normalized source masses and stochastic query columns at1e-12.
- Verify analytic box optimality through complementary threshold/order and primal feasibility1e-12. Independent audit uses a dual bound formulation: for any threshold lambda, maxq.w=l*sumw+lambda*(1−Nl)+(u−l)*sum(max(w−lambda,0)). Choose the order-statistic threshold yielding matching primal optimum. Minimum uses−w. Independent sorted greedy implementation not reused by audit.
- Verify saved projections satisfy l/u within1e-12 and their observed stateTV/futureTV/KL dominate lower bounds within1e-9. For this comparison use direct linear Qp (no readout floor); all probabilities positive and logs finite. State bound implementation independently audited through feasible clipped/waterfilled distribution and TV, at1e-10.
- Independent saved-output audit regenerates required operators and TRAIN posterior trajectories from pinned source; compares regenerated arrays<=1e-12, all saved reductions<=1e-10. No model updates or new evaluation labels.
- Record trajectory grouped means by fourconditions and K, reference peak/cap ratio; descriptive only. No success threshold or new scientific acceptance rule. A positive bound quantifies an ideal structural limitation; a zero bound is inconclusive because relaxation can be loose. A bandwidth trend is not a natural-task scaling result.
- Outputs NPZ of bounds/witnesses and JSON grouped summaries, allhashes/dependencies/timing/RSS. Unique run dirs, snapshots, no overwrite.

## Cost and stopping

One CPU producer120s1CPU4GiB plus dependent independent audit120s1CPU4GiB:0GPUh/.066666667CPUh full requested resources, nested cap0GPUh/.10CPUh including failures. Global4/12ledger unchanged, closure reserve preserved. Actual work expected<30s plusimports;90srunnerguard. Max50MiB perrun. Stop on integrity/math/numerical failures; preserve and diagnose, no blind retry. Compatible with one queuedGPU plus oneCPU reservation under current parallel limits. Exactpackage review, eligibility/test-only, durable reservation, single submission each. No training.
