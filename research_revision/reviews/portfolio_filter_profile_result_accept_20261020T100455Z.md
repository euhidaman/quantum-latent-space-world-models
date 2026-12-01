# F1 correctness/profile milestone — ACCEPT

UTC:2026-10-20T10:04:55.955301+00:00

Producer `0abd93f5734e034acab7ff0bf7bc671be0f23d3f71b3c5b7fa9a87f24fc328c5` and audit `c7005c7054733ce66ae46f89670839af8c8bf9461c45a32057cf59db6a22ae17`; exactpaths bound in sidecar. Both home/scratch report pairs match;15sources perpackage match. All10 producerartifact hashes independently matched by reviewer, including initial/finalweights,predictions,data,dependencies. Scheduled audit exactarm/artifact/seed/generator/mask/count/score/outcome checks passed; independent NumPyoracle error≤6.66134e-16 and CPU/GPUprediction error≤4.44090e-16. Shared model replay is output integrity, not an independent HQMM implementation. No reviewer model execution.

Observed CPUcompleteness4.44e-16,trace1.33e-15,realblocklikelihood5.55e-17,finite-differencegradient1.64e-11; maskedtarget/prefix/quotient/classical-liftchecks passed. Allfourarms completed25profileupdates with finite gradients and savedweights changed. Mean measuredsteps HQMM3=.02512466s,Classical9=.01616773s,Classical4=.01765626s,GRU8=.01595636s. These are instrumented,small-batch,single-seed engineering timings; not isolated hardware throughput or finallearning performance. Rawrealparameter counts450/981/196/476 and storedstate18/9/4/8 are not equal-memory controls.

Job24653688COMPLETED/0:0,27s1H1002CPU8GiB; audit24654045COMPLETED/0:0,23s1CPU8GiB. F1total.0075GPU-hours and77CPU-seconds=.021388888889CPU-hours. Globalspent.308055555556GPU/1.018888888889CPU,remaining3.691944444444GPU/10.981111111111CPU,zeroreservations/unaccountedjobs at inspection.

This establishes a valid trainable causal instrument implementation and feasible measured cost on this specifiedclassical simulator. It does not establish learned predictive competence, calibrated internal state, visual transfer, novelty or quantum advantage. Normalized probabilities and exactrealification are correctnessproperties. Preserve completedWallnegativeevidence separately.

## Prospective F2 design

PROTOCOL_LEARNING.md SHA256 `4858f1f85dcd760666ce9ff361480abc4d38cb655534fb772cf60cdf5941eec5` is consistent with a controlled competence-screening purpose:3pairedseeds,4arms,500fixedupdates,identicalperseedbatches,finalcheckpoint,oracleKL and strongclassicalgate. Initial/final twohistoryoutputTV is useful operationaldiagnosis but is neither worst-case contraction nor a matched-memory initialization. All comparisons retain this limitation. Conditionaltrajectorybootstrap does not quantify training-seedpopulationuncertainty. No seed/initializer selection frominitialscores.

Point trainingprojection112.36s plus setup/evaluation fits a proposed240srequest with200srunnerstop, subject to exactcodecost and nestedcap. F2 scientific scorethresholds remain prospective,not inferredfromprofilelosses. Highest next experiment is this boundedfeasibilitycomparison after exactexecutableacceptance; no blanketlearning/submissionacceptance here. Nextreview materialpackage orresult, no automaticwake.
