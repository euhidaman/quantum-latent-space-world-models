# D2 stopped: inconclusive at frozen resource admission

23 October 2026. Checks 24851291 passed and were independently accepted. First profile 24851617 failed a CUDA RNG schema assertion; one reviewed implementation correction was applied and all failure artifacts/costs were preserved. Retry 24862538 completed all four arm profiles, but full-workload resource admission is false: fit request 17,580s exceeds 7,200s; audit 2,040s exceeds 1,200s. Required future 4.883333333GPUh / 10.333333333CPUh exceeds both remaining budgets. Output storage passes. [Independent resource-disposition review](reviews/d2_resource_stop_result_accept_20261023T152219Z.md) accepted the resource-bound stop; operational milestone closed.

No scientific pilots/final fits or final saved-output audit ran. All four arms and every frozen seed remain unrun at scientific-fit level; debug profiles are not comparative results. No quantum advantage or family failure established. D1 remains closed negative. Do not build or submit fit/audit, shorten the recipe, relax margins or create another direction.

Three D2 jobs terminal/accounted; no reservations; owned queue empty at15:20:39UTC. D2 spent0.035555555556GPUh /0.079444444444CPUh; global spent0.466666666667 /2.739444444444, remaining3.533333333333 /9.260555555556. Closure0.02GPUh /0.10CPUh protected. No background monitoring.

See [D2 report](portfolio_v2/multiscale_memory/REPORT.md) for exact evidence, costs, all arm/seed coverage, source correction lineage and limits.

--- Preserved historical record; operational status above is current ---

# D2 profile implementation failure accounted — 23 October 2026

Checks job 24851291 passed all 613 checks and the frozen task-information gate; independent result review d2_checks_result_accept_20261023T093259Z accepted this prerequisite. No learned comparison is admitted yet.

Profile job 24851617 failed (1:0) after seven finite Q-tree debug updates because checkpoint_validation.py incorrectly required CUDA RNG state length >100; the pinned generator uses 16 bytes. Failed artifacts and original immutable source package remain preserved. Accounting: 39 H100 seconds and 78 CPU core-seconds; checks: 30 CPU core-seconds. Global spent 0.441944444444 GPU-hours / 2.69 CPU core-hours; remaining 3.558055555556 / 9.31, zero reservations. D2 spent 0.010833333333 / 0.03; remaining 2.489166666667 / 5.97. Closure allowance 0.02 / 0.10 remains protected.

The sole reviewer accepted the diagnosis and one implementation-only retry plan in reviews/d2_profile_failure_correction_plan_accept_20261023T143703Z.md. Corrected source material is under review. Metadata tests pass (3 tests, 0.121s, CUDA hidden; no model replay). Only checkpoint schema and explicit profile_retry1 package lineage change; protocol and recipe remain frozen. No retry package or reservation exists yet. After material acceptance, add the single retry task under the existing milestone, build a fresh package, obtain exact acceptance, then use the coordinator once. A failed retry does not authorize another retry.

Original failed run: runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d. Terminal accounting: accounting_20261023T143402282690Z.json. Plan review binds failed outputs and allocation. Source archive: archive/d2_profile_schema_correction_20261023T143831Z. No full 20-fit / 104,000-update comparison or independent output audit has run; no predictive-performance or quantum-benefit conclusion. D1 remains closed negative.

--- Preserved earlier record; current state above supersedes operational status below ---

# D2 checks accepted —23October2026,09:32:59UTC

Checks job24851291 completed0:0 and independent review d2_checks_result_accept_20261023T093259Z accepted correctness plus frozen task-information admission. All613named checks passed. History witness0.646256418>=0.05; CALKLfull64/last1=0.044953577>=0.002; CALKLfull64/last16=0.004305803>=0.0005. This demonstrates relevant history under the exact classical reference, not learned predictive performance or quantum benefit.

Actual30CPU seconds,0GPU; cumulative remaining3.568888889GPUh/9.331666667CPUh, no reservations at checks closure. Prerequisite recorded through existing workflow. Fresh profile package runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d is prepared for exact review:1H100/2CPU/16GiB/300s. Full20fits/104000updates and output audit remain unexecuted, conditional on complete-workload cost admission. D1 remains closed.

--- Preserved earlier dated record ---

# Recovery update — 23 October 2026

D2 remains unexecuted and scientifically inconclusive. Fresh supported-client checks at 06:59:17–06:59:25 UTC failed on socket permission/database connectivity, so current routes, owned queue and recent accounting are **unknown**, not newly observed DOWN/empty. No new package/job/reservation; all 19 source hashes match. D1 remains closed negative and its recorded outputs rehash correctly. Recorded remaining budget is unchanged at 3.568888889 GPUh / 9.34 CPU coreh, zero recorded reservations; no fresh scheduler reconciliation is claimed. [Recovery evidence](portfolio_v2/multiscale_memory/RECOVERY_EVIDENCE_20261023T070027Z.json) and [current handoff](D2_RESUMABLE_HANDOFF.md). No numerical D2 result or background monitoring.


--- Preserved earlier record; dated scheduler observations are historical ---

## Current operational disposition — 17:54:59 UTC

The authorized two-hour monitoring window is complete: 13 supported-client receipts all show both approved bases DOWN and an empty owned queue. No D2 job, reservation or numerical result. Source/protocol unchanged; D1 stays closed. Remaining cumulative budget 3.568888889 GPUh / 9.34 CPU coreh. The unresolved dependency is the approved CPU route for the first correctness/task-information gate; the GPU route is also unavailable. No scientific conclusion follows. Monitoring has ended, with no background mechanism. Do not silently restart the expired monitoring window.

[Complete receipts, hashes, cadence and accounting](portfolio_v2/multiscale_memory/MONITORING_CLOSURE_20261021T175459Z.md). Standing frozen-study continuation and all exact-package/resource/review gates remain as below. Earlier timestamps describe preserved observations, not current availability.

--- Earlier records follow ---

# Current D2 disposition — 21 October 2026, 15:38 UTC

D2 is the only active study. Its causal process-tree construction, four-arm implementation and complete source manifest have independent static acceptance. Numerical checks, the frozen memory-information gate, profiling, all 20 fits and saved-output audit remain **unexecuted**. No D2 predictive or efficiency finding exists. Both approved base partitions remain DOWN; the owned queue is empty. The original CPU preflight rejected before reservation/submission, and all receipts are preserved.

[Current report](portfolio_v2/multiscale_memory/REPORT.md) and [resumable handoff](D2_RESUMABLE_HANDOFF.md) govern continuation. Remaining global balance 3.568888889 GPUh / 9.34 CPUh, zero reservations; live ledger governs. D2 cap 2.5 / 6 is drawn from this balance. D1 and all earlier negative/qualified findings remain closed and preserved. No new direction, family-level rejection or quantum advantage follows.

--- Preserved previous record ---

# Current evidence index —20October2026,19:16UTC

Latest completed scientific/interface evidence remains V2's narrow classical visual interface and the preserved negative F12/J2d/Wall records below. F3 correctness/profile passed (24686619,28CPU seconds); fixed nine-fit job24687325 is queued. F3c TRAIN-only capacity producer24688931 is submitted, no result yet. Neither active experiment has accepted scientific outputs. Live balances/reservations are in STATUS.md/pilot_budget.json; historical balances below are snapshots, not current authority.

QIB resource/readout/linearclosure derivations independently accepted190856Z: portfolio_v2/observation/QIB_SCOPE_NOTE.md. These are mathematics/source findings, not measured performance.

--- Completed results and earlier evidence snapshots, preserved ---

# Current milestone — V2 completed, 20 October 2026 18:38 UTC

The shared classical visual interface passed its saved-output audit and independent final review. On24 independent development trajectories, spatial DINO initial/H8 RMSE is0.4833px (own H8 persistence2.8663); centroid0.00261px is substantially better. Fitted action gain is essentially exact on this free-motion support: forecast error equals initial perception error. No learned complex dynamics, calibrated uncertainty, planning or quantum benefit follows. Historical failures remain unchanged. [Report](portfolio_v2/visual_interface/REPORT.md), [review](reviews/portfolio_v2_final_result_accept_20261020T183736Z.md).

All four jobs, including the original timeout, used39GPU/267CPU seconds. Global remaining3.580555556GPUh/9.996666667CPUh, zero reservations. F3's new question is amortized predictive versus reconstruction compression, with classical exponential and standard Fourier controls; design accepted for implementation, no fits yet. F12/J2d fixed screens stay closed. No SOTA claim.

--- Earlier records (historical) ---

# Current evidence — 20 October 2026, J2d closed

J2d prediction-directed rank2 compression is **closed: failed validation**. Independent optimizer replay exceeded its frozen tolerance; exact same-route replay alone did not repair that failure. Saved score arithmetic was consistent, but its descriptive 5.95% mean reduction also missed the 10% criterion and worsened two of three seed means. This is evidence against this fixed recipe, not a rejection of squared amplitudes, tensor representations or adaptation research. All seven jobs and 201 CPU-seconds are retained.

[Detailed report](portfolio_v2/predictive_refinement/REPORT.md) · [Independent failure-disposition review](reviews/portfolio_j2d_final_failed_disposition_accept_20261020T180449Z.md).

V2 is the next independent dependency: test an unchanged approved DINO encoder and fixed spatial linear probe on newly generated, fully specified official-renderer images, with pooled features and raw-image centroid controls. It is a shared visual observation/causal-interface check, not a quantum comparison or a repair/relabeling of historical D1. Exact package review is pending. Full planned resources .066666667 GPUh/.183333334 CPUh; inclusive stage cap .10/.25 from the existing budget.

No active jobs or reservations. Live totals: spent .408611111 GPUh/1.929166667 CPUh; remaining 3.591388889 GPUh/10.070833333 CPUh; .02/.10 retained for closure. No quantum-inspired practical benefit, planning benefit or SOTA demonstrated. F12 and historical visual failures stay closed.

--- Historical/current detailed records follow ---

## J2d pre-experiment failure —20October2026

Checks job24679727 failed before profiling/research data at a combined gradient/replay/batch consistency assertion.24allocatedCPU seconds (.006666667CPUh),0GPU; all original artifacts preserved. The failure receipt omitted individual values, so no specific numerical cause is established yet. [Failure record](portfolio_v2/predictive_refinement/FAILURE_DIAGNOSIS.md); [independent gate](reviews/portfolio_j2d_checks_failure_review_20261020T171239Z.md). Diagnosis24680214 is separately reviewed and running/submitted; it cannot pass the research gate merely by producing a diagnostic report. No scientific result or representation-family conclusion follows from this implementation check.

---

## J2c completed — classical tree strongly explains root2 result

Independent audit/review ACCEPT. Tree lower forecastKL in all48paired maskcases (24underlyingtrajectories); root4 retains an accuracy/storage/time tradeoff. No quantum advantage. Cost73allocatedCPU seconds,zeroGPU. [Report](portfolio_v2/tree_control/REPORT.md). Next: reviewed equal-work predictive-refinement adaptation, held-out queries and classical tree context; no additional hardness/ordering sweep.

## J2b completed — 20 October 2026

Audited144cases: complete contacts expose material fixed-rank compression error. Root2 recipe lower than Direct2 in all six complete-contact cell means; not every seed/trajectory. At n12/gap0 .00510636 versus .01813588 nats. Geometry/clipping, adaptive classical structure and dense workspace remain confounds. No family/visual/SOTA advantage established. Cost112CPU seconds, zeroGPU. [Full report](portfolio_v2/contact_range/REPORT.md). Next: prospectively reviewed correlation-tree control.

# Latest cumulative evidence — 20 October 2026, 16:09 UTC

**J2a completed and independently audited:** 144 compression cases, 72 underlying trajectories, all preserved. Low-rank joint filters retain the selected forecasts much better than product/limited-particle approximations in this serial-local process. Both rank-four variants have very small forecast KL; rank-two root/direct differences are small. No practical quantum-inspired benefit is established. [Detailed result and costs](portfolio_v2/compression/REPORT.md), [final review](reviews/portfolio_j2a_final_result_accept_20261020T160440Z.md).

J2a cost **91 allocated CPU seconds (.025277778 CPUh), zeroGPU**. F2a continuous-observation producer24674350 and audit24674765 both completed:10CPU seconds total. All24 supplied-state interface cases passed; independent replay8.88e-16 and quadrature4.44e-15. [Report](portfolio_v2/observation/REPORT.md), [final independent review](reviews/portfolio_f2a_final_result_accept_20261020T161532Z.md). This establishes numerical correctness of the declared instrument, not practical performance.

Current cumulative spent **.408611111 GPUh / 1.821944444 CPUh**, after F2a. [Live ledger](pilot_budget.json) governs reservations and remaining balance. J2b reviewed contact-range producer24674944 is submitted and addresses the weak compression challenge without extending F12 or optimizing trivial rank-four residuals.

**F12 remains closed negative evidence:** competent classical EM beats complex4 on all three paired seeds. All earlier visual failures, failed gates and historical records below are preserved. The correction concerns overly broad family-level interpretations, not those observations. No learned visual benefit, planning gain or SOTA is demonstrated.

--- Preserved cumulative record through F12; its dated decisions/balances are historical ---

# Cumulative QIWM results — 20 October 2026

The common-initializer comparison is complete, numerically audited and independently accepted as **negative practical-improvement evidence**. Complex4 and realPSD6 pass the frozen basic competence gate; competent classical8 EM beats complex4 in all three paired seeds. No quantum-inspired benefit, visual-core improvement, planning gain or SOTA is established. All evaluation remains reused development.

## Latest controlled comparison

Mean oracle KL on128 reused development trajectories, t=4..23; lower is better. Three paired fitting seeds17/29/43. Training uses256 generated trajectories; hidden states/oracle distributions are not fit targets.

| Model | Mean KL | Frozen basic competence |
|---|---:|---|
| Complex density4, Adam | .09954442 | Pass |
| Real PSD6, Adam | .06673184 | Pass |
| Classical8, Adam | .22967365 | Fail |
| Classical8, EM | .02086452 | Pass |

Complex-minus-EM mean **+.07867990 nats**; EM wins all3seeds. RealPSD6 wins2of3. The fixed .01nat improvement over both competent controls in every seed fails. Conditional trajectory intervals and seed variation are in the [complete F12 report](portfolio_v1/cone_learning/REPORT.md). Equal initial observable laws do not equalize hidden capacity or optimization. EM versus Adam is a disclosed pipeline comparison. Weak classical Adam cannot justify superiority over classical methods.

All9F12fits and independent replay passed execution checks. Jobs24669851/24670149 used286CPU seconds,0GPU, no retries. [Final review](reviews/portfolio_cone_learning_final_result_accept_20261020T151034Z.md) accepts verified negative evidence and fixed-candidate closure.

## Evidence index and preserved negative results

| Stage | Established result | Record |
|---|---|---|
| Untouched Wall baseline | Local checkpoints/action-conditioned rollout verified; separate from replacement | [Baseline report](BASELINE_REPORT.md) |
| Auxiliary and standalone visual pilots | Auxiliary distinct from latent replacement; learned visual cores lose persistence; no consistent purified advantage | [Historical cumulative record](RESULTS_HISTORY_20261020T151432Z.md) |
| Visual diagnostics/head/adaptive repairs | Failed competence gates and inconclusive alignment screen preserved; no visual quantum benefit | [Diagnostic report](DIAGNOSTIC_REPORT.md), [adaptive report](adaptive_feasibility_v1/PROGRAMME_REPORT.md) |
| F1–F4 | Instrument correctness; early apparent advantage had weak classical controls; longer classical fitting still failed competence | [Filter log](portfolio_v1/filter/RESEARCH_LOG.md), [history](RESULTS_HISTORY_20261020T151432Z.md) |
| F5–F7 | Exact information bound excludes exact d3 whole-memory realization under assumptions; CPU fixtures reproduce; uninformative proposed diagnostic retired before compute | [Capacity](portfolio_v1/capacity/REPORT.md), [history](RESULTS_HISTORY_20261020T151432Z.md) |
| F8–F9 | Classical EM achieves competence; changing Adam to full-history objective worsens all3seeds | [EM](portfolio_v1/classical_em/REPORT.md), [objective contrast](portfolio_v1/objective/REPORT.md) |
| F10–F11 | Common initial observable law and usable parameter directions verified; matched-initializer EM is competent | [Common-law](portfolio_v1/common_law/REPORT.md), [EM](portfolio_v1/common_em/REPORT.md) |
| F12 | Complex basic competence achieved; fixed practical-improvement hypothesis fails | [Full report](portfolio_v1/cone_learning/REPORT.md) |

All dated snapshots, failed arms, earlier balances and decisions remain in [the unchanged historical cumulative record](RESULTS_HISTORY_20261020T151432Z.md), immutable run directories, manifests and the experiment registry. No negative result was removed by this concise index.

## Accounting and decision

Cumulative spent **0.408611111 H100 GPU-hours / 1.793888889 CPU core-hours**; remaining **3.591388889 / 10.206111111**, zero reserved. Original ceiling4/12 is unchanged and includes historical setup, failures, preparation and audits. Protected closure allowance .02GPUh/.10CPUh is included in the remaining balance. F12 used286CPU seconds and noGPU; F10–F12 together used379CPU seconds. No active jobs.

[Ledger](pilot_budget.json), [experiment registry](portfolio_v1/experiment_registry.json). No budget reset. The existing research authorization persists, but no next numerical experiment currently clears scientific justification. [Portfolio reassessment](portfolio_v1/REASSESSMENT.md) and [task/mechanism contract](TASK_MECHANISM_CONTRACT.md) identify the missing dependency. No useful visual replacement, planning benefit, calibrated visual uncertainty, novel competitive method or SOTA claim is established. Main-track objective remains unmet.

## V2 initial checks failure,20October2026
Job24684459TIMEOUT60seconds/1CPU/4GiB, no result report. Allocation and dependencies preserved in runs/portfolio_visual_interface_checks_20261020T181407Z_01536543. Full60CPU seconds charged. No scientific/model result. One instrumented retry pendingexactreview; original criteria unchanged.

## F3c capacity diagnostic — completed and independently accepted20October2026

[Report](portfolio_v2/fourier_capacity/REPORT.md): producer24688931/audit24689233,22allocatedCPU seconds total,0GPU. TRAIN-only known-model ideal bounds, independently regenerated/replayed with max discrepancy1.7382e-15. Degree3 state-TV lower bounds .301–.568; future-KL lower bounds5.46e-6–.00129nats. These are necessary restrictions, not attainable minima or learned recurrent results. Smaller degree6 bounds are descriptive paired capacity evidence, not a scaling law. No quantum advantage. Final review192401Z; stage closed, no rerun. Existing F3 job24687325 remains queued under unchanged protocol/reservation.

## F3 audit failure —21October2026

Fit24687325completed42GPU/84CPU seconds; producerC1true/C2false remainprovisional. Audit24718159failed13CPU seconds: A_H_211_final_kl maxdiscrepancy.00011879546271553743>frozen1e-5. Source and outputs preserved. Independent review032859Z blocks finalacceptance; exact-versus-roundedbasis mismatch found, causation pending no-fitdiagnosis. No threshold revision or new scientific fitting.

## F3 six-route numerical diagnosis,21October2026

Job24718806 completed/accounted82CPU seconds; reviewed diagnostic completion ACCEPT034128Z. [Detailed report](portfolio_v2/fourier_numerics/REPORT.md). Basis/operator corrections do not resolve the original1e-5KL gate. Independent matched64 paths agree<=3.25e-13, immediateKL passes but some recurrentKL fails. C1true/C2false stable descriptively acrosssixroutes; no passed scientific numerical gate. Complete adjudication24719659 submitted to finish remaining unchangedchecks, not rerun fitting or alter criteria.

## F3 final qualified closure —21 October 2026

[Complete report and exact artifacts](portfolio_v2/fourier_amortization/REPORT.md). All99checkpoints, summaries and bootstrap checked; original numerical gate remains failed in8KLarrays/61elements. [Independent disposition](reviews/portfolio_f3_final_qualified_disposition_20261021T034816Z.md) accepts the qualified record. C1positive/C2negative are stable descriptive findings, not a passed numerical experiment or quantum advantage. Exponential wins aggregate; amplitude wins longer-horizon submetrics without changing the frozen primarymetric. Twelve-coefficient projection stays stronger. TRAIN-only coefficient optimization is the next separately frozen diagnostic; no F3 extension.

## F4-oracle final accepted,21October2026

[Full report](portfolio_v2/fourier_oracle/REPORT.md): independent audit24721601 passed all44checkpoints; reviewer portfolio_f4_oracle_final_result_accept_20261021T042227Z accepts scoped findings. TRAIN mean KL amplitude6 .0479766/amplitude12 .00755470 versus exponential6 .0000982294/exponential12 .000000186687. Amplitude6 direct optimization missed the frozen material-gap criterion; larger amplitude capacity helped, yet exponential6 remained better on every selected trajectory mean. Constructive fixed-recipe evidence, not global capacity limits, deployable recurrence or generalization. F3's numerical failure remains unchanged. Stage189CPUseconds,zeroGPU,all accounted. No further scalar fit prioritized; finite multi-object belief reference is a separate prospective dependency.

## J3 accepted reference target,21October2026

[Full report](portfolio_v2/joint_reference/REPORT.md), final independent review j3_final_result_accept_20261021T043930Z.192 paired cases/16independent seedblocks passed complete independent replay (max4.44e-16). Product/top32 future TV n4=.083543/.031734; useful-target conjunction passes in3/4conditions, not strong/no-gap where top32=.001858. This establishes reachable joint predictive information and diffuse-state limitations of simple approximations, not amplitude benefit.36CPU seconds,zeroGPU,all accounted. Next bounded question is root/direct TT versus strongChowLiutree with fixedprimaryrank2 and disclosed objectives/rank/gauge/clipping; design review required. F3/F4 historical findings remain unchanged.

## J4 completed and independently accepted evidence,21October2026

[Detailed report](portfolio_v2/joint_compression/REPORT.md). Jobs24724517/24724834 completed0:0,19CPU seconds total,zeroGPU. All768posteriors independently replayed max2.78e-16. Scientific primary **failed**: n4root2 TV .0146136563 versus direct2 .0141220075 andtree .0193569457. Root2beats tree but not direct2; rank4 root .00186221293/direct .00172219039 remains context. No rerun or threshold change. Fixed constructive snapshot methods only, with dense operational caches; no learned/recurrent/quantum advantage. Independent finalreview050315Z accepts evidence, not the hypothesis. Next is prospective exact tensor-instrument correctness, not further snapshot fitting.

## Current continuation —21October2026, J5 closed

J5 evaluator24725744/audit24725952 are complete/accounted and independently accepted052647UTC.72 states, max replay1.44e-15,15CPU seconds. This is exact causal probability-interface correctness only. Largest purified state684288B versus classical1920B in that history; no efficiency advantage. J6 exact auxiliary reduction is prospective, design review pending, no active jobs. Remaining3.568888889GPUh/9.845555556CPUh. See STATUS.md and live ledger. Older entries below/above describe dated history and are not current submission instructions.

Evidence: portfolio_v2/joint_instrument/REPORT.md; reviews/j5_final_result_accept_20261021T052647Z.{md,json}. Full n2/n3 diagonals; n4 partial readouts. No learned or compressed performance claim.

## J6 accepted exact reduction —21October2026,05:50UTC

[J6report](portfolio_v2/kraus_reduction/REPORT.md), finalreview j6_final_result_accept_20261021T054952Z:72states/7supplementals independently audited, maxerror1.36e-12<1e-10;29CPU seconds,zeroGPU. n4H1state684288→26112B, H2559872→503808B; classical1920/9984B remains smaller. Readout reduced1.317s/unreduced1.355s/classical.0861s acrossfixed matched repetitions; not wholefiltertime. Exactdiagonal-observable preservation holds, notfullrho equality or practicaladvantage. Observationbondgrowth remains. J7ownedrecurrentpositivecompression design is prospective; nojob/reservation. Remaining3.568888889GPUh/9.8375CPUh. Historicalpending descriptions above/below are dated; STATUS/liveledger are current.

## J7 profile storage failure —21October2026,06:31UTC

Job24729850 FAILED1:0 after22allocated CPU seconds (zeroGPU), all11reported output hashes verified. [Immutable report](runs/portfolio_recurrent_compression_profile_20261021T062838Z_f7b05e5c/report.json). The original100MiB profile cap stopped the structural fixture write at96,618,519existing+14,087,481additional bytes. No complete profile/admission or scientific result is claimed.

Four fixed natural-case producer/audit paths and in-memory structural checks preceded the guard, but do not constitute a passed gate. Original sources, outputs and failure remain intact. Reviewer063307 accepted prospective storage-only profile160MiB/full16GiB caps: natural file sizes already imply7,406,281,856bytes under the conservative full-output formula, beyond the original1GiB. No algorithm, seed, tolerance, scientific metric, time or compute cap changed. One120sCPU retry is prepared for exact review; no automatic further retry. Inclusive stage remains.60CPUh and originalglobal4/12.

Spent.431111111GPUh/2.168611111CPUh; noactivejobs/reservations; remaining3.568888889GPUh/9.831388889CPUh.

## J7 complete profile; original resource admission rejected

Retry job24730325 COMPLETED0:0,19CPU seconds,0GPU. All14output hashes verified; report7b1c5dc549bacdce53a7690e984f6736b46dfbeb55a75ed6caaeaf16d1e39de8. Four complete natural cases,180structuraloperations/36fixtures passed numerical checks, max1.1047292524484426e-14. Runner15.8496s/RSS187308KiB; output110728216B. This is numerical readiness only, not a comparative result.

Original measured admission **false**: requests1860/2640seconds exceed900s/job and.60CPUh stage; projected7,895,715,072bytes fits revised16GiB cap. Source/profile/criteria unchanged, no partial admission. [Explicit cost revision proposal](portfolio_v2/recurrent_compression/RESOURCE_REVISION_PROPOSAL.md) for inclusive1.30CPUh is under independent review within existing global budget. No fullcomparison or reservation. Both profile attempts total41CPUsec, allaccounted.

## J7 — independently validated negative recurrence, 21 October 2026

Evaluator24730878 and audit24731593 completed; all192 cases/59,520 operations checked with maximum2.19824e-14<1e-10. Final independent review070827 ACCEPTS the negative primary disposition. n4 future TV purified2 .097405956 vs mixture2 .025757929; paired difference+.071648027, development bootstrap95%[.054835142,.091371012], all16 seed means favor mixture. Purified4 .056546055 vs mixture-high .000510644; not a primary rescue.

Mean n4 retained numeric state bytes: purified2 1872 vs mixture2 1645; purified4 24279 vs mixture-high13384 and exact dense10368. Method-specific instrumented timing also disfavors purified here, without an optimized whole-filter speed claim. Exact code/protocol/data/checks, all prior resource failures and full costs: [J7 report](portfolio_v2/recurrent_compression/REPORT.md). Total614 allocated CPU seconds,0GPU, including failed22s profile and19s retry. Global remaining3.568888889GPUh/9.666944444CPUh, no reservations at closure.

No optimizer was used. This rejects the selected recurrence recipe on this development task, not all quantum-inspired or purification methods. J8 is a prospective same-input representative diagnostic, not new training or retroactive rescue.

## J8 closed failed profile —21October2026

24733557 FAILED1:0,37CPU seconds. Complete resource/numerical admission not reached; combined probability validity assertion in n3case, predicate/PRE–POST/origin unresolved. No representative/capacity/quantum conclusion. Partialoutputs preserved; no retry. Independentreview073808 accepts hashes/accounting/failureclosure only. Details portfolio_v2/representative_diagnostic/REPORT.md. Remaining3.568888889GPUh/9.656666667CPUh, no reservations. J9 dynamicidentity reference remains prospective.

## J9 — independently validated negative regime selection, 21 October 2026

Profile24735045/evaluator24735263/audit24735407 all COMPLETED0:0, respectively7/15/35 allocated CPU seconds. Total57CPU seconds,0GPU. Final independent review [081855](reviews/j9_final_result_accept_20261021T081855Z.md) ACCEPTS audited evidence and closure; ambiguity=true, memory_need=false, regime_admitted=false. All64cases/3072sensor updates replayed, max1.0325074129013956e-14<unchanged1e-10. No support failures. No repeat or tensor fit selected.

Primary n3/occluder/coded-action future occupancy TV: product-of-exact-marginals .055456145; classical K8 .010599799, K32 .000115937, K128 .000007002. K32 seed-block95%interval [.000002407,.000333453]. Joint information matters; this fixed task does not meet its prespecified criterion for further richer-memory comparison. This does not show that K32 is optimal or that a tensor cannot match its error using fewer bytes. J9 did not test that frontier. Product's exact single-object marginals are an invariant of the independent transition, not evidence against joint memory.

K32 mean numeric state14660.5B; max numeric+logical28208B; shared geometry6020784B and whole-process/storage costs separate. Timers aggregate all mixture arms, so no per-K whole-filter speed claim. [Full results, hashes, costs and limitations](portfolio_v2/dynamic_reference/REPORT.md). No quantum, learned visual, calibration, planning or SOTA result follows.

Cumulative spent.431111111GPUh/2.359166667CPUh; remaining3.568888889/9.640833333; no jobs/reservations. No additional allowance. Preserve closure.02GPUh/.10CPUh. Next research decision: [task/reference/tradeoff synthesis](portfolio_v2/observation/POST_J9_DECISION.md); numerical expansion unselected, standing routine research authority continues.

## Post-J9 application-selection closure —21October2026

The finite PushT source/reference audit is completed and independently accepted083244. [Task-selection card](portfolio_v2/observation/CONTACT_TASK_SELECTION_CARD.md) leaves contact-belief compression unselected: no supported residual-ambiguity/resource/reference/adaptation contract yet. No installation, numerical profile, fit or new asset request follows. This is prioritization, not an external blocker or family rejection. Current computational results are fully accounted and preserved; no jobs/reservations. Remaining3.568888889GPUh/9.640833333CPUh. Standing research authorization continues without an arbitrary stage limit.

## D1 — local-interaction learned dynamics: correctness passed, training externally blocked (21October2026)

[Detailed report](portfolio_v2/local_dynamics/REPORT.md). CPU job24744710 COMPLETED0:0,27allocatedCPU seconds,0GPU. Independent review104331 accepted numerical prerequisite: physics reference error3.754e-7<5e-6, complex/real gradient2.22e-16, orthogonality1.78e-15, separate forward replay~1e-16. This is implementation evidence, not learned predictive performance. Fixed4arm/20fit programme has not run.

GPUbaseDOWN1045UTC blocked GPUprofile before submission. Reviewed CPU-only adaptation preserves the scientific recipe; CPUbaseDOWN1049UTC also blocked it before submission. No profile job, reservation or failed-compute charge. Both immutable packages/receipts preserved. No new useful quantum advantage or family rejection. D2memory andD3geometry remain prospective, distinct mechanisms; previous F3/J7/J9/F12 negatives remain.

New charge .0075CPUh; cumulative remaining3.568888889GPUh/9.633333333CPUh, no reservations. [Exact handoff](D1_RESUMABLE_HANDOFF.md) resumes accepted CPU profiling after approved availability returns, with fresh immutable package/preflight and independent gates. Full fitting remains conditional on measured cost admission. No new model/data download or protected evaluation access occurred.

Final operational review: [ACCEPT, 10:59:21 UTC](reviews/d1_operational_resume_addendum_20261021T105921Z.md). Last observed partition states are DOWN; current states remain unknown through the failing supported client. Preserve old receipts and use a fresh immutable profile package only after client/route recovery. No automatic monitoring after this session.

## D1 full learned comparison and independent audit —21October2026

D1 completed and independently audited:20fits,57344updates,244checkpoints; numericalaudit991958comparisons passed. Mechanism/practicalcriteriafalse; all12H0gatespass. MeanH1:32normalizedMSE:Q-edge.446494,Q-local.470682,O-full.010554,GRU.018626,ridge.000112175,persistence1.733723. Edgecontrastchanges signacrossseeds;95%conditionaltrajectoryintervalcrosseszero. Long-horizondeterioration andongoingoptimization remain unresolved, notfamilyrejection. No usefulquantum-inspiredbenefit,planning,SOTAclaim. Fullreport: portfolio_v2/local_dynamics/REPORT.md; finalreview reviews/d1_final_result_accept_20261021T141153Z.md.

Allarmsbeatpersistence butridgebeatsall; Qedge/Omeanratio42.31. Edge-localmeancontrast−.024188,95%conditionaltrajectoryinterval[−.054617,.005418]; seedcontrasts[−.190929,+.192940,−.074575]. H8→H32 deteriorationstrong; allQ/GRUand2/3Ooptimizationflagsstillimproving. These qualifyfamilyinterpretation, do notrescuefrozencriteria.

Job24750785profile20CPU seconds,24750887fit1006,24751531audit30; priorchecks24744710count27. D1total1083CPU seconds,0GPU; nofailures/retriesduringresume. Globalspent.431111111GPUh/2.66CPUh; remaining3.568888889/9.34,noreservations. Frozen20fits/57344updates/244checkpoints,293produceroutputs retained; allmodeldata/dependencies/manifests/hashes/receipts in linkedreport. CloseD1; nextD2taskcontractresearch only.
