# ACCEPT — F4 audited TRAIN-only coefficient diagnostic

UTC: 2026-10-21T04:22:27.397833+00:00. Producer24721186/report `2a229bc9ba74762b3065d3960d6f032beb611a78f90107b24806e83a30eba5f7`; audit24721601/report `dc4a52fb91e3eda1c30d78983d87550060a09016d247bc7af8746506562c0d94`. Exact manifest hashes `6edc677609b9b47677433ae4f12ac34054e213e1cad935b307156f3e55364a4d` and `0f113f003dec45f48d9575bfb43d3863092cd3a622567a04053ca512be1e3924`. Independent reviewer inspected source/protocol, reports, logs, allocation/terminal receipts and ledger; no tensor workload rerun.

## Evidence and accounting

Rehashed20 sources/47 reported artifacts for producer and20 sources/one output for auditor. All hashes match. Independent audit completed all44 coefficient checkpoints, exact schemas/TRAIN IDs/starts, saved curves, final selection, density/query scores, trajectory/condition reductions, projections, anchor readouts and every zero-padding witness. Maximum final-output replay error9.4369e-16 under unchanged tolerances. These are source-inspected recorded independent numerical checks, not my own rerun; optimizer trajectories were not independently replayed and no global optimality was certified.

Both jobs COMPLETED0:0 on approved CPU account/base,oneCPU4GiB0GPU,116+12 allocated CPU seconds. Profile61seconds makes189CPU seconds=.0525CPUh for the stage; no GPU and no reservation remains. Global remaining3.568888889GPUh/9.865CPUh, including previous spending/failures, is not a new budget or automatic reason to launch another fit. Audit runner3.260s/RSS573880KiB. F3's failed numerical gate remains failed and unchanged.

## Accepted scoped findings

| Family | K3 chosen TRAIN KL | K6 chosen TRAIN KL | Frozen finding |
|---|---:|---:|---|
| amplitude |.0479766331|.00755470117|K3 anchor gap not material; K6 opportunity material|
| exponential |.0000982293550|.000000186687308|K3 anchor gap material; further K6 gap below absolute criterion|

Amplitude learned-anchor mean.0489562029 versus optimizedK3.0479766331 decreases only.000979570, below frozen.00979124 requirement. This says the tested direct optimizer did not expose a material K3 gap, not that no such solution exists. K6 supplies a constructive .0404219 decrease, exceeding.00959533; all16 paired trajectory means improve (range.00607891–.07684829). This is attainable improvement under the larger fixed representation and recipe, not proof that bandwidth uniquely caused F3 error.

Exponential K3 improves its learned-anchor mean.00327026504 to.0000982293550, exceeding the .001nat criterion: substantial achievable map/fitting headroom exists. K6 improves every trajectory as well but the mean decrease.0000980427 is below the .001 absolute criterion; this is not 'no capacity benefit.' ExponentialK3 is also better than amplitudeK6 on all16 selected trajectory means, despite fewer coefficients. This favors the ordinary exponential family for this particular controlled query set and recipe; it is not a universal family theorem, learned recurrent result, or equal computational-resource comparison.

All starts were retained; final per-input selection uses the frozen four-query composite objective, not the six additional plan scores. Six-plan scores remain descriptive nonselection evaluations on the SAME TRAIN posteriors.64inputs are16trajectory units, not64independent samples; no held-out generalization, planning, calibrated uncertainty or quantum advantage follows. Different starts and late curves do not yield a capacity lower bound.

## Decision and one next action

Close this fixed scalar diagnostic and pause further scalar amplitude fitting at current priority. Preserve its positive adaptation evidence and negative comparative evidence together; do not retire the entire quantum-inspired family. The next highest-value action is a concrete small joint-identity finite reference contract with strong classical controls, to determine whether action-relevant correlations provide a useful integration target before selecting a learner. This is a separate design dependency, not an automatic new experiment or mandatory gate for all branches.

No active job in inspected ledger; next review on a materially specified package/design correction. No ongoing background monitoring claimed.
