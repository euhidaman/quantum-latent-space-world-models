# J2b audited contact-range result — ACCEPT

UTC: 2026-10-20T16:26:58.113077+00:00

## Evidence and accounting

Both producer and independent audit passed their frozen contract. Rechecked13source bindings per package and all145 producer output hashes plus audit dependency output. Allocation receipts bind exact manifests; archived accounting gives jobs24674944/24675648 COMPLETED0:0 on approved CPU base,1CPU/8GiB/noGPU,46+66allocation seconds. Stage112CPU-seconds=.031111111CPU-hour, zero reservations. Global spent .408611111GPU-hours/1.853055556CPU-hours; unreserved remaining3.591388889GPU-hours/10.146944444CPU-hours, no active reservations.

The audit reports144mask-cases/72underlying graph trajectories, paired-mask hashes passed, maximum independent replay3.1086e-15 and metric discrepancy7.1054e-15. It independently regenerates trajectories/particles, own-prior recurrences, saved cores and all-pair forecasts/aggregates. This reviewer inspected sources, hashes, receipts and JSON arithmetic; did not execute numerical replay.

## Observed findings

All-pair oracle forecast KL cell means at complete contacts:

| n,gap | Root rank2 | Direct rank2 | Root rank4 | Direct rank4 |
|---|---:|---:|---:|---:|
|4,0|.00047546|.00090610|numerical zero|numerical zero|
|4,8|.00075579|.00090091|numerical zero|numerical zero|
|8,0|.00596302|.01668097|.00009673|.00039127|
|8,8|.00198296|.00914244|.00002223|.00007347|
|12,0|.00510636|.01813588|.00028905|.00125411|
|12,8|.00164053|.00883852|.00003607|.00015744|

The corresponding line rank2 cell means range from1.33e-7 to1.92e-5 for root, and8.60e-7 to1.70e-5 for direct; line rank4 forecast means are at most3.22e-11. Complete contact therefore supplies appreciably larger errors under the frozen evaluation. Small negative KL around1e-17 is roundoff, not a negative divergence. n=4 rank4 is full rank, so its exactness is expected and does not establish compression efficiency.

Root rank2 has lower complete-contact mean KL than direct rank2 in all six cells. It does not win every trajectory or seed: n4/gap8 seed3001 reverses the mean difference; trajectory win counts range8/12 to12/12. No significance/independent-seed asymptotics are claimed. Whole-state discrepancy remains material: n12/gap0 mean TV .1480(root2),.1684(direct2),.03353(root4),.03995(direct4). Better selected-query scores do not imply exact posteriors. Product and particles are not uniformly dominated: n12/gap0 product KL .01640 is below direct2 .01814.

## Interpretation

The within-size joint transition/sensing contact intervention exposes a useful compression regime; dismissing J as universally trivial would be unsupported. The root/direct comparison simultaneously changes approximation geometry and positivity repair (signed direct clipping). It is not isolated proof of positivity, a complex-phase mechanism, or intrinsic family superiority. Tensor factor storage is smaller than the dense belief, but dense propagation/projection/workspace are still used by each approximate filter from its own prior; the oracle posterior is evaluation-only. Runtime and particle accuracy comparisons are not equal-work proofs. Fixed24steps confound exposure with n; graph orientation/prior/order are fixed. Masks share trajectories. J2a and J2b primary query sets differ, so aggregate values should not be compared as one unchanged benchmark. No natural visual/planning/learning or quantum advantage follows.

## One next informative experiment

Prospectively compare query-aware refinement with equal-work generic amplitude/Hellinger refinement in the SAME rank2 squared-TT representation, initialized from the same truncation. Use one declared nontrivial complete-contact n8 regime, new paired seeds/trajectories, fixed iteration/evaluation budgets and own-prior recurrence; retain unrefined root as a reference. The hypothesis is that reallocating fixed compression effort toward legitimate future prediction improves held-out queries beyond merely optimizing the state approximation. The strongest classical explanation is extra optimization or query-specific overfitting; equal work and disjoint optimization/evaluation queries address it. Preserve whole-state errors, normalization, recurrence and full runtime/workspace reporting. Refutation is no held-out forecast benefit over equal-work refinement, or gain confined to optimized queries with unacceptable other-query/recurrence deterioration.

Count construction of backward queries and disclose whether actions are supplied or drawn from a fixed planning distribution. No future observations/hidden labels may enter compression. Attribute the observable-aware principle to established tensor/predictive compression work; the possible contribution is a tested causal positive-belief adaptation. This is a conditional recommendation, not a submission acceptance. A small CPU-only implementation should be profiled and frozen within a separately registered bounded stage (planning ceiling .20CPU-hour including audit, zeroGPU; exact request must follow measured work). Do not add a broad sweep or claim the ceiling is an obligation to spend.

Next review: concrete material protocol/package or interpretation correction. This completed stage needs no recurring monitoring; parent must trigger any new review.

## Bound reports

- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_contact_range_produce_20261020T161214Z_6c5b3a56/report.json`: `3c8e1e277280c3abe87cc232058bb57dbfd4a1110891af3bdbd2ac2c48915e45`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_contact_range_audit_20261020T161859Z_a851c5c1/report.json`: `a8f7500b5368be5a90e1294068f1f67edee9f584a6531aa755b0b1d3ff504f82`
