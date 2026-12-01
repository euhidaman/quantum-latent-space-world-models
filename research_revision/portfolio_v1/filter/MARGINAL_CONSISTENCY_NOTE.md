## Decision — numerical proposal retired before implementation

[Independent reviewer](../../reviews/portfolio_marginal_consistency_prospective_20261020T121041Z.md) at12:10UTC judged the algebra and caveats sound but the proposed numeric probe non-decisive: either outcome leaves the need for a competent classical positive filter unchanged. No code, reservation or job was created. The draft below is preserved as a rejected prospective proposal. Retain the analytic fairness distinction; revisit measurement only if it can change a concrete later decision.

# Missing-observation consistency — prospective F7 audit candidate

Written before inspecting this statistic. No fitting, development scoring or new asset is proposed. F4 remains the next learning dependency. Existing F2/F4 thresholds and interpretations are preserved.

## Derived identity and the comparison confound

For a normalized state rho and complete instrument I_y at current actiona, let p_y=tr I_y(rho), rho_y=I_y(rho)/p_y, and rho_minus=sum_y I_y(rho). The next actionb prediction for outcomez satisfies

tr I_z^b(rho_minus) = sum_y p_y tr I_z^b(rho_y).

Linearity proves this identity when p_y>0; zero-probability branches contribute zero and their conditional state is undefined. A classical nonnegative instrument satisfies the same identity. This is closure under marginalization, established probability/channel algebra, not a quantum-specific mechanism. It holds at arbitrary learned parameters that satisfy completeness, not just the true simulator.

Our GRU uses an explicit visibility flag and zero previous-outcome vector for a missing observation; with an observed outcome it instead feeds its one-hot vector and visibility1. Its nonlinear recurrence need not make the missing prediction equal to the probability-weighted mixture of those hypothetical conditioned predictions. This is a possible ordinary architectural explanation for comparison differences, not proof that GRU forecasts are worse or uncalibrated.

A conditional predictor can define different distributions for different mask schedules. Interpreting consistency as a law-of-total-probability requirement assumes observation availability does not affect physical dynamics and the schedules describe one underlying generative process. The simulator mask is exogenous, but alternate visibility schedules are outside the single training schedule. Report that limitation; do not call every nonzero GRU discrepancy a software bug, invalid probability vector, or proof of performance loss.

## Smallest saved-checkpoint probe proposed

Use only F2 initial/final checkpoints and first16 training trajectories from the frozen F1 tensor. Four arms HQMM3/C9/C4/GRU8, three paired seeds17/29/43, both endpoints. At index8 (first missing step), retain the observed0..7 prefix and known actions8/9. Record p(y8), prediction of y9 with y8 missing, and four predictions of y9 after conditioning on hypothetical y8=0..3. Form the p(y8)-weighted mixture and per-row total variation/max absolute discrepancy. All predictions are evaluated before observing y9; actual outcomes8onward are replaced by deterministic placeholders. No hidden states/oracle quantities/development trajectories enter this probe.

Completeness implies a frozen maxabs<=1e-9 identity check for both instrument families at all endpoints/seeds; probabilities must be finite/nonnegative within1e-9 and normalized within1e-9. GRU discrepancy is descriptive with no post-hoc acceptance threshold, ranking or effect attribution. Save every vector and per-row statistic; report all seeds and endpoints. The16 rows are selected for a structural check, not independent confirmatory evidence of generalization. Paired initial/final values may identify learning changes in this particular consistency statistic, not causality.

Producer uses existing forward interface; independent saved-output audit should separately implement prefix state propagation and one-step branch algebra (direct GRU cell/head, classical matrix product and density Kraus application), replay all predictions and recompute mixtures/statistics. Preserve source parameters and hashes, exact inputs, checkpoints, dependencies and receipts. No model modification. An algebraic instrument failure stops interpretation and is diagnosed.

Provisional resource request: producer60s1CPU8GiB, audit60s1CPU8GiB, hard runner45s each; planned0GPU/.033333333CPUh, inclusivecap0/.05 with no automatic retry. F6 supports this small CPU route but does not guarantee timing. Exact executable review and full reservations are required before either submission. No new fit is selected by this proposal.

## Connection and stop rule

This is a baseline-fairness audit for an observation-conditioned world-model core. If the GRU update differs, future matched-mechanism tests must include a capable classical positive filter with the same exact marginalization property. If it agrees here, the tested probe weakens this particular explanation; it does not establish global consistency. Either outcome completes this audit; do not tune the probe, add horizons or retrain to favor a result. F4 continuation and later competence decisions remain unchanged. The reviewer may reject this audit if the analytic distinction is sufficient and numeric evidence would not change a decision.
