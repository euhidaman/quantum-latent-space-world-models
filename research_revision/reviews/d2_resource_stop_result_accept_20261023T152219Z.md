# ACCEPT — completed profile; resource admission refused; D2 inconclusive stop

UTC: 2026-10-23T15:22:19.125293+00:00. Sole independent reviewer `/root/d2_reviewer`.

Accept the validity of the completed profile output and its **resource-bound stop**. Job24862538 completed successfully, but resource_admission.accepted is false. D2's scientific comparison remains unperformed and inconclusive. This is an accepted result/disposition review, **not an eligible passed resource gate**: do not add this refused profile to prerequisite_reports through record_portfolio_result.py. Preserve it in the final resource-result/disposition record. No fit or further experiment is admitted.

## Integrity, execution and accounting

Exact retry manifest SHA256 is c82b56ac4c829d492b9fd204e69ce6b4ce44a99872c5fc0655ddba209bf77fbd. Corrected source manifest is cb4ee47fafc9181936723a98ad9dc495d615c57fc7253548046afcb4e2f84846; frozen scientific protocol remains09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d. All package/source hashes, passed-checks prerequisite bindings and preserved original-failure/review lineage rehash correctly. Collected and scratch report hashes agree. All44 listed artifacts are present and rehash correctly. Four complete per-arm profiles agree with the aggregate report, each has seven finite sequential debug-update records, five measured update timings, ten latency repetitions and complete workload components. All472 named profile reduction/schema/finiteness/durable-event checks pass. No completed arm is omitted.

Allocation verification identifies an H100 with2CPUs/16GiB on the approved GPU base. Terminal receipt records COMPLETED0:0 and89allocated seconds, charging0.024722222222GPUh/0.049444444444CPU coreh. The reported73.387044832s process runtime is not substituted for allocation cost. Original profile24851617 remains FAILED1:0 with39H100seconds/78CPU seconds charged and partial artifacts retained. Checks24851291 remains passed with30CPU seconds charged. The one implementation-only retry has been used; no additional automatic retry remains.

D2 total allocated cost is128H100seconds/286CPU seconds = **0.035555555556GPUh/0.079444444444CPU coreh**. Global cumulative spending is0.466666666667GPUh/2.739444444444CPU coreh. Remaining global3.533333333333GPUh/9.260555555556CPU coreh; remaining D2scope2.464444444444GPUh/5.920555555556CPU coreh; reservations zero. Closure0.02GPUh/0.10CPU coreh remains protected. All historical spending is retained.

## Independently reproduced workload arithmetic

I recomputed update/latency medians, every per-arm fit/audit cost formula, shared maximum-based components, serialization/hash terms, output-byte formulas, and rounded admission requests directly from saved JSON, without executing producer estimators or model/training/replay code. The results reproduce:

| Admission component | Projection | Required allocation after frozen margin | Ceiling |
|---|---:|---:|---:|
| Full20-fit/104000-update comparison |8697.366953351s|17580s =293min|7200s =120min|
| Prescribed independent output audit |972.098030997s|2040s =34min|1200s =20min|
| Total output storage |349877950bytes|same|1073741824bytes|

The fit projection includes26000updates and57CAL/checkpoint passes per arm, all final ID/GAP evaluation, initial/final probes, construction, references, Markov controls, reductions, bootstrap, serialization and hashing. The audit projection covers20final CAL and24final development replays,228checkpoint validations, independent references/reductions/selection/bootstrap, durable evidence and hashing. It does not omit slow arms or compress the declared scientific recipe.

The required fit alone consumes4.883333333333GPUh. Fit with2companionCPUs plus the audit consumes10.333333333333CPU coreh. These exceed both current global and D2 remaining balances; they also exceeded the conservatively reserved balances during profiling. The fit wall request exceeds both D2's120-minute stage limit and the approved route's180-minute maximum. Audit exceeds its20-minute stage limit. Storage passes. Therefore the false admission is supported by multiple independent constraints, not rounding or a threshold-straddling discrepancy.

The largest per-arm fit component is Q-chain5223.001437278s; Q-tree569.491647807s, C-multiscale1729.145899024s and C-GRU1117.216095915s, plus shared58.511873327s. These are fixed-estimator projections from seven-update profile fixtures, not observed full-training runtimes or evidence of useful memory. The audit includes a conservative757.737799644s durable-event allowance from8192 times the maximum measured0.092497290s event. Filesystem variation may affect that estimate, but the frozen margin/estimator cannot be weakened after seeing it. Even disregarding this audit component would not remove the independent fit time/GPU-budget failures. No claim of intrinsic or universal computational impossibility follows.

## Scientific interpretation and final disposition

The allocated correctness and task-information gates passed earlier: the task has relevant history under its known-parameter reference. The implementation schema defect was corrected under one reviewed retry, and complete profiling now executed. These are distinct facts. **None of the eight1000-update learning-rate pilots or twelve8000-update final fits ran.** Q-tree,Q-chain,C-multiscale,C-GRU all lack the frozen scientific fit/evaluation outcomes; pilotseed92101 and finalseeds92901/92902/92903 have no prescribed fit result. The seven-update profile fixtures are not substitutes. No final model selection, learned classical competence result, predictive comparison, mechanism criterion, practical full-training criterion or prescribed full-output audit exists.

Decision: **stop authorized execution at the frozen resource boundary; scientific disposition inconclusive**. Preserve the failed original profile, successful retry profile, all partials, correctness/data artifacts and every review. Close operational execution as inconclusive_resource_boundary while explicitly recording that the full study's scientific comparison/audit was not completed. Do not characterize this as a negative prediction result, a quantum-family rejection, advantage, efficiency superiority, planning/generalization/SOTA result or publication readiness. D1 remains closed negative. No shortening, extended stage, loosened audit, further retry, altered control or automatic new direction is justified under current authorization.

The parent should retain the exact refusal and balances in final records and cease new submissions. A resource result accepted for truthful reporting does not transform resource_admission=false into an eligible prerequisite. This distinction agrees with the result-registration script's documented prohibition on registering failed gates.

Reviewer work comprised authorized file/hash/log inspection and lightweight saved-JSON arithmetic. No scheduler query, model replay, training, new job, code/output/ledger edit or download was performed.

## Bound evidence

- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c/report.json`: `99446e1d6d26f90e284af4bf49af7f45649bed6bc7eeaca40a9184e481f6c821`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c/manifest.json`: `c82b56ac4c829d492b9fd204e69ce6b4ce44a99872c5fc0655ddba209bf77fbd`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c/allocation_check.json`: `b6b669d6020734455d3127a0d9a1cba408b69096b4eaf29714126f9fa64ed102`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c/accounting_20261023T151856184643Z.json`: `b6fd818fc74c9a15cf8b4b575ea9da9ea10219caf22569997a04f81ed1518238`
- `/scratch/euhid/qiwm_nibi/runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c/resource_profile.json`: `5131c871674a0e1acbe3d91553930110504b0112a0d680f58e78afe5d54a70eb`
- `/scratch/euhid/qiwm_nibi/runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c/named_checks.jsonl`: `b3b1147097003cad76fd6cb03dffb21a3137503fb4a43619c36e6066f941f239`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c/slurm.out`: `b4bff94f28ed1a0dee9aa606c1e9574478b8ff4d98687ef31911940ff1da56df`
- `/home/euhid/qiwm_nibi/research_revision/pilot_budget.json`: `aaed53364e704391eb7b7a33b9d02fbcc1c99ebe2ac7c50534401c188e220991`
