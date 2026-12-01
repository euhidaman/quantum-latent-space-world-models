# J2d: fixed refinement recipe fails validation and useful-adaptation screen

20October2026. Final independent disposition requested; all original artifacts/failures preserved. This is a negative result for the specified rank2/32-step Adam compression recipe, not a representation-family rejection.

## What happened

Producer24681412 completed. Audit24681819 failed the frozen1e-8 combined replay/metric gate. Diagnostic24682853 independently reproduces saved forecasts below6.7e-16 and metrics below2.3e-16, but generic selected densities differ by.001764568 under independent optimizer replay; two best-step selections differ. Predictive selected density agrees to3.85e-10 but its unselected curves/gradient norms also fail. No successful scientific validation is claimed.

Final factor isolation24683507 examines only generic t4/t5 with the saved B24gauges. Exact savedpre/originalkernels with originalsolver reproduce allsaved outputs bit exactly. At t4, changing only the input route (pre difference4.16e-17,kernels1.78e-15) changes selecteddensity by.001757294 and two beststeps. Changing only solver/objective arithmetic changes selecteddensity by5.58414e-5. At t5 selectedstate is unchanged, while unselected paths differ materially (gradientnorm~.0587). Thus the local optimization amplifies tiny input-rounding differences, and mathematical-equivalence replay is not robust. This does not isolate every floating-point primitive or certify a general cause outside these two batches. Exact-source repeat cannot retroactively pass independent-replay requirements. No tolerance, data, seed or optimizer was changed after the research run.

## Descriptive saved-output scores, not a validated mechanism comparison

PrimaryoracleKL on nonadjacent pairs, horizons1/4,12underlying trajectories with paired masks:

|Arm|Mean saved-outputKL (nat)|
|---|---:|
|root2|.0027182264|
|root4|.0000287082|
|Chow–Liu tree|.0003589470|
|genericrefinement|.0027055660|
|predictiverefinenement|.0025446764|

The arithmetic of these saved scores is verified. Predictive−generic seedblockmeans are +.0000679200,−.0008867938,+.0003362050. Mean reduction5.9466% misses10%criterion and two ofthree seeds worsen. This fails the prospective useful-adaptation screen even before considering the failed numerical gate; do not interpret it as a reliable estimate of a successful method. Tree/root4 remain much stronger context. All24maskcase metrics and12underlyingtrajectory identities remain in the producerreport; masks/windows are not independent samples. The planned bootstrap/optimization summary was not reached after the audit assertion; no significance claim is made.

## Costs and resource honesty

Allstage jobs, including failures/diagnosis:24679727(24CPUsec,failedchecks),24680214(26,diagnosis),24680799(16,repairedchecks),24681412(47,producer),24681819(31,failedaudit),24682853(36,auditdiagnosis),24683507(21,factorisolation). Total201allocatedCPU seconds=.055833333CPUh,zeroGPU,within inclusive.20CPUhcap. Noactivejob/reservation. Producer runner27.01s,RSS605972KiB. Generic19.67s/predictive2.53s timings include order-dependent firstoptimizerstartup, so not a steady-state speed comparison. Dense256-state workspace and5.5MB querybatch preclude a tensor-native memory claim.

## Decision

Close this fixed recipe with failed validation and failed practical-effect criteria. Preserve the useful evidence that objective targeting and optimizer geometry require separate treatment. Do not run another optimizer extension to rescue this result. A future canonical/geometry-aware solver would be a new protocol, not a repaired historical success, and is lower priority than the common visual observation dependency.

The next selected direction is the reviewed V2 interface design: newly generated pinned-renderer trajectories, shared frozen encoder, train-only spatial/pooled probes and strong centroid control, followed only by a separately specified genuine ambiguity task if competent. It is independent of J2d score acceptance; no claim of learned visual dynamics/uncertainty/planning/SOTA follows from either currentstage.

## Exact evidence

- [Producer](../../runs/portfolio_predictive_refinement_produce_20261020T173024Z_e67e6e83/report.json):3ae216651664e9d6c74e31f8ef30d5e54f0cfa20e8462dd4ca7256e445203250; predictions8d52358e0acded7b0cd1d8abbdd2a8a989976c9e656996a76a14552e3881de68.
- [Failed audit](../../runs/portfolio_predictive_refinement_audit_20261020T173720Z_82c802b9/report.json):8a3275600322472ef3f3e4d221b07afac1cf62bc93e153eec626685510da9171.
- [Diagnosis](../../runs/portfolio_predictive_refinement_audit_diagnose_20261020T174355Z_b1b53b82/report.json):2e5dd28c655530a2efedcc8aa47e37ccfc38eb6c162e0c325d7f9fa188bc7dd5; events56342e94f19393e2370fe366f5e87f3c7dcb0f21fd97c6a992e1892f30e28e87.
- [Factor isolation](../../runs/portfolio_predictive_refinement_audit_isolate_20261020T175650Z_28addbe4/report.json):9c8504279e625ebfcbf607a5a93a2b6f656c9b296c242bda75898008b20a6990; archivec1ec6c5d2499248d962c78d5aad54b8e6e89569f722609ad210decd3fc0903ac.
- Exactprotocol c9d0ebb803935d9de00748d5b38b420482b390eb0c7717b3bb708dd1778fca80; source/config/manifest/accounting receipts in these immutable runs and pilot_budget.json.
