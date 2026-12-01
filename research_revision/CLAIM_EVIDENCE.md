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

# Current D1 evidence disposition —21October2026

D1 completed and independently audited:20fits,57344updates,244checkpoints; numericalaudit991958comparisons passed. Mechanism/practicalcriteriafalse; all12H0gatespass. MeanH1:32normalizedMSE:Q-edge.446494,Q-local.470682,O-full.010554,GRU.018626,ridge.000112175,persistence1.733723. Edgecontrastchanges signacrossseeds;95%conditionaltrajectoryintervalcrosseszero. Long-horizondeterioration andongoingoptimization remain unresolved, notfamilyrejection. No usefulquantum-inspiredbenefit,planning,SOTAclaim. Fullreport: portfolio_v2/local_dynamics/REPORT.md; finalreview reviews/d1_final_result_accept_20261021T141153Z.md.

Currentdecision: close fixedD1negative; no practicaladvantage or positiveabstract. D2retainedmemory/dissipation contract is the one prospective nextresearchquestion; D3geometry notselected. No newnumericalexperiment. STATUS.md/liveledger governresources. Previousdatedplans below are historical and do not override this completeddisposition.

--- Preserved prior record ---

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

## J2c completed — classical tree strongly explains root2 result

Independent audit/review ACCEPT. Tree lower forecastKL in all48paired maskcases (24underlyingtrajectories); root4 retains an accuracy/storage/time tradeoff. No quantum advantage. Cost73allocatedCPU seconds,zeroGPU. [Report](portfolio_v2/tree_control/REPORT.md). Next: reviewed equal-work predictive-refinement adaptation, held-out queries and classical tree context; no additional hardness/ordering sweep.

## J2b completed — 20 October 2026

Audited144cases: complete contacts expose material fixed-rank compression error. Root2 recipe lower than Direct2 in all six complete-contact cell means; not every seed/trajectory. At n12/gap0 .00510636 versus .01813588 nats. Geometry/clipping, adaptive classical structure and dense workspace remain confounds. No family/visual/SOTA advantage established. Cost112CPU seconds, zeroGPU. [Full report](portfolio_v2/contact_range/REPORT.md). Next: prospectively reviewed correlation-tree control.

## Current additions and interpretation — 20 October 2026

- **J2a OBSERVED/AUDITED:** joint rank2/4 filters preserve selected action-conditioned forecasts on the declared local classical process. [Report](portfolio_v2/compression/REPORT.md) links immutable producer/audit, numerical gates and cost. Maximum rank-four condition forecast KL<4.5e-13 does not imply exact posterior recovery. Both root and direct representations succeed; no useful square-root advantage follows.
- **J2b PROPOSED:** contact range may explain the easy compression regime. A separately frozen line-versus-complete-contact comparison will vary the joint transition/sensor graph; no result yet.
- **F2a OBSERVED/AUDITED:** normalized Gaussian instrument, missing-observation overlap channel and exact real/Bloch controls. All24 fixtures passed independent replay, finalreview161532Z; no practical or learned-world-model claim.
- **INTERPRETATION CORRECTION:** classical implementability/known ingredients do not preclude an adaptation, integration or empirical contribution. F12 is a negative result for its frozen recipe, not every density representation. [Theory map](THEORY_TO_EXPERIMENT.md).

Historical claims below retain their dates; descriptions of unexecuted/weak controls must be read with later F12 and current additions.

# Claim-to-evidence register

|ID / type|Claim|Evidence|Limit / status|
|---|---|---|---|
|E1 OBSERVED|Untouched Wall model loads and produces action-conditioned causal rollouts|BASELINE_REPORT.md; GPU24567810 immutable report/hashes; independent baseline review|Engineering interface, not benchmark/planning reproduction|
|E2 OBSERVED|Both dense learned families lose persistence; no consistent purified advantage|CORE_TRAIN_REPORT.md; CORE_BLIND_REPORT.md; exact runs24637139/24638033; independent saved-tensor audits|4reuseddevelopmenttrajectories,1geometry,3seeds; not useful-world-model/SOTA evidence|
|E3 OBSERVED|Recorded-action fitting improves over trained action-blind fitting|CORE_BLIND_REPORT.md; paired_trajectories.csv; final reviewerACCEPT|Not physical counterfactual truth; may affect decoder/bridge fitting|
|D1 DERIVED|Current initial bridge is patch-permutation-invariant; current instantaneous feature decoder factors through≤15readout DOF|core_profile_v1/latent_core.py; RESEARCH_THESIS.md|Not proof of data collisions or an irreducible MSE floor; future readouts can expose hidden state|
|D2 DERIVED / OBSERVED|Exact complex-to-real block representation preserves predictions and derivatives|RESEARCH_THESIS.md; maintrack_diagnostic_v1/interface_checks.py|Generic SO32control is not the realification oracle; CPU24643511 passed: forward max 1.33e-15, gradient max 1.43e-13; independent review 20261020T060921Z|
|D3 DERIVED|Unitary-only latent dynamics preserve spectrum and cannot express arbitrary dissipative state updates|RESEARCH_THESIS.md|Neural outputs can vary; this restriction alone does not prove empirical failure|
|D4 DERIVED / IMPLEMENTED|Kraus completeness gives CPTP prediction; normalized instrument gives valid outcome conditioning|RESEARCH_THESIS.md; HQMMprimaryreference; portfolio_v1/filter/PROFILE_REPORT.md|F1 categorical implementation audited; continuous visual interface remains design-only|
|P1 PRIOR WORK|Density/unitary JEPA and quantum-structured world-model designs predate this contribution|UWM-JEPA/QSWM rows in LITERATURE_MATRIX.md|No first-of-kind claim|
|H1 PARTLY INVESTIGATED|Shared reconstruction/parameterization may explain the current competence deficit|Frozen maintrack_diagnostic_v1/PROTOCOL.md|DIAGNOSTIC_REPORT.md: H0fails, residualhelps, allfourfrozengatesfail; no unique componentcause|
|H2 CONJECTURE|Structured channel memory improves ambiguous action-outcome prediction at matched resources|RESEARCH_THESIS.md; F2/F3 reports|Unsupported: symbolic likelihood implemented, but classical competence and mechanism controls fail/remain unresolved; no visual or planning evidence|
|N1 UNSUPPORTED|QIWM is SOTA, useful for planning, calibrated, quantum-advantaged or main-track ready|None|Explicitly prohibited as a conclusion from current evidence|

## Verified diagnostic additions

- **E4 OBSERVED:** GPU24643953 completed14fits/13,000updates, allfourfrozengatesfailed. Saved-tensor CPU24644263 passed; independentresultreview20261020T062554Z accepts evidence, not competence.
- **E5 OBSERVED:** ordinaryresidualPatchGRU beats persistence on meanfeature/proprio error, but missesH1visualimprovementcriterion. Blindfeatureerror is lower; actionsimproveproprio. DIAGNOSTIC_REPORT.md and exactpertrajectoryrecords boundthisclaim.
- **D5 DERIVED / OBSERVED:** fixed affinefeatureheads imply a target-matrix centeredrank oraclelowerbound. Sevenprospectivecases in maintrack_readout_bound_v1/PROTOCOL.md; job24644613 passed/accounted/independently reviewed. Residual/H0 bounds fall below thresholds; rank-only impossibility is unsupported. Absolute bound exceeds a contextual threshold. Exact-arithmetic bound, not IEEE-certified impossibility or learnability.

No SOTA/planning/calibration/quantum-mechanism claim follows. At the time of this historical diagnostic, filtering was unexecuted; current symbolic F1–F6 evidence is recorded below. Full published-benchmark work remains unexecuted.

## E6 — conditional visual-head diagnosis (observed, audited)
Original fixed hidden features admit6.30%/6.79% lower aggregate tiny trainingMSE via FP64LS/FP32replay; both historical tinycriteria remain failed. Evidence: adaptive_feasibility_v1/HEAD_REPORT.md; acceptedfit+auditreports and finalreview linked there. Nonvisual/proprio invariant; full33columnrank. Not a generalization result, capacity bound, quantum benefit or proof that all jointoptimization methods fail. One failed numericalparity attempt preserved/charged; corrected tolerance affects arithmeticverification only.

## D-action — derived population squared-error identity

For identical information X plus optional actions A, unrestricted conditional means satisfy R_blind*−R_action*=E||E[Y|X,A]−E[Y|X]||²≥0 under finite second moments and a fixed distribution. Derivation and nontransfer to finite trained classes: adaptive_feasibility_v1/ACTION_INFORMATION_NOTE.md. This is established projection algebra derived here, not novelty or evidence that current visual features use actions well. No evaluation criterion changed.

## E7 — fixed-duration classical continuation (observed negative evidence)

All12fits completed, all3scientific gates failed. For continued seeds17/29, tiny fit improved but development feature errors worsened at both H1/H3. Blind visualH1 remains better.40same-backendGPUreplays and savedmetrics verified; originalCPUelementwiseparity remainsfailed. Evidence: adaptive_feasibility_v1/ROUND1_REPORT.md and reviews/adaptive_round1_final_result_accept_20261020T074351Z.md. This rejects the tested duration-only repair, not all optimizers/capacities; no quantum benefit.

## E8 — anchored readout (observed negative evidence)

Round2 fixed kernel improves tiny fit but fails all3gates and worsens all12 H1/H3 development comparisons against saved recurrent heads. A true-state oracle also loses to persistence on development. Evidence: adaptive_feasibility_v1/ROUND2_REPORT.md and independent result review20261020T080708Z. This rejects this fixed readout repair, not all decoders; sparse coverage/representation/timing remain confounded. Same-state feature variance is observed; its cause is unverified pending finalround.

## E9 — raw temporal/cache diagnostic (observed, audited)

No±1imageoffset meets the frozen conjunction;61equal-state cachedendpointpairs differ inrawpixels;0rawidentical/cache-inconsistentpairs detected. Independent raw extraction/marginalcentroid/normal-equation audit and reviewer comparison of327floats agreewithin7.96e-13. Shared pair-enumeration code and missing exporter provenance remain limits. Evidence: adaptive_feasibility_v1/ROUND3_REPORT.md, reviews/adaptive_round3_final_result_accept_20261020T083536Z.md. This does not validate lag0, verify everyencoding, prove anarchivebug or establish stochasticity.

## H3 — source-convention hypothesis (prospective only)

Pinned source generator gain1 and evaluator gain2/collision differences are verified in adaptive_round3_v1/source_gain_evidence.json. Their role in the approvedarchive is unverified. The next proposed initial-calibration gain screen is unapproved; no correction or training follows. Allthreeadaptive roundsclosed; no quantum/SOTA/maintrackreadinessclaim.

- Observed G1: fixed gain/convention screen inconclusive; producer24653379 and audit24653555, portfolio_v1/gain/REPORT.md, independent finalreview095610Z. Necessary conditions failed, no data relabeling.
- Derived F1: complete instrument normalization/realification and masked-history score semantics in portfolio_v1/filter/MATHEMATICS.md; executable correctness still pending at this entry. No novel filtering theorem claimed.
- Derived J: exact local diagonal likelihood conditioning has a classicaljointBayes equivalent; stochastic transition/rankcompression costs unresolved (portfolio_v1/joint/MATHEMATICAL_FEASIBILITY.md). No empiricalcompressionbenefit established.

## F2 observation and limitation —2026-10-20

Observed: the tested HQMM3 configuration has lower development oracle KL than three tested classical configurations across three paired seeds. Evidence: portfolio_v1/filter/LEARNING_REPORT.md and its immutable reports/review. Not established: quantum mechanism, classical representational inadequacy, resource dominance or visual transfer. Both classical competence gates failed; markedly different initial memory and training costs remain. Proposed ordinary-parity explanation will be tested by a no-fit KL decomposition before further fitting.

## Process-specific rank derivation — independently reviewed

Derived: the declared controlledring has exactlinear predictive rank8; necessaryexactrealizationdimensionsHMM≥8,complexdensity≥3,realsymmetricdensity≥4. Evidence: portfolio_v1/filter/CAPACITY_DERIVATION.md; independent review portfolio_filter_capacity_math_accept_20261020T104103Z.md. This is a standardrankargumentappliedtotheprocess, not a newgeneraltheorem. No finite-scoreKLfloor, positive-realizationexistence, learnability or computationaladvantage established. It prevents usingrealPSD3as an allegedlyequalexact-capacitycontrol withoutdisclosure.

## Prospective F5 capacity screen

Established Holevo bound plus our fixed-action instrument-to-POVM derivation gives I(past;future) <= ln(d) when the density matrix is the whole persistent memory. See portfolio_v1/capacity/PROTOCOL.md and independent prospective review104849Z. The numerical screen is pending exact-package review/execution. A strict certified violation would exclude exact d3 process realization; it would not quantify the finite masked prediction error or establish quantum advantage.

## F5 accepted capacity update — 20 October 2026

The exact integer and directed-interval calculation in `portfolio_v1/capacity/REPORT.md` (project-relative to research_revision) gives primary block mutual information1.33491193nats > ln3. With the density as the whole persistent memory, the established Holevo bound excludes exact d3 realization. This strengthens the earlier necessary rank bound; d4 sufficiency and a finite masked-score error floor are unproved. No more d3 fitting aimed at exact realization is justified. Approximate prediction remains a separate empirical question. F4 is unchanged; no quantum benefit is established.

2026-10-20 J formulation audit: local purification is a marginal squared-amplitude representation; the currently proposed stochastic probability update admits the ordinary square-root joint-density construction. Derived in portfolio_v1/joint/SQUARED_TT_MAPPING.md, independently accepted in reviews/portfolio_joint_mapping_and_f4_cadence_20261020T112845Z.md. Does not identify all optimization algorithms or refute tensor-belief efficiency generally. Current generic proposal retired; no quantum benefit observed.

## F6 infrastructure observation

**OBSERVED:** Four saved25-update CPU fixtures passed frozen CPU/GPU comparisons; independent final output replays were bit-exact. Mean step costs and full artifacts: portfolio_v1/cpu_profile/REPORT.md; final review120343Z. OneCPUhost/shorttiming sample supports routing comparable tiny fixtures, not a universal speedup, longrun guarantee or predictive mechanism claim.

**DERIVED:** Cholesky-normalized raw Kraus stacks have a scale gauge with inverse gradient scaling; joint-softmax scaling instead changes the initial classical transition. Equal raw variances/default learning rates therefore do not establish fair optimization. portfolio_v1/filter/PARAMETERIZATION_GEOMETRY.md; independent algebra review121430Z. No causal effect size or benefit is measured.

## Observed F4 duration result

All six longer classical fits improved, but both competence gates failed: see [F4report](portfolio_v1/continuation/REPORT.md) and bound independent review132950Z. This establishes duration mattered in the prior comparison; it does not establish classical-family incapacity, quantum benefit or world-model utility. C9within-parity error remains≈.233 and output-history response no longer resembles the near-reset initialization. Stronger ordinary fitting is the next dependency.

## Observed F8 classical competence

A learned classical9instrument now passes the original masked categorical-development gate with ordinary full-output EM. [F8report](portfolio_v1/classical_em/REPORT.md) and finalreview135207Z bind all three seeds, replay, outputs and accounting. This rules out classical-family inability as an explanation for F2/F4 weakness on this task; it does not isolate objective versus optimizer or establish visual generalization. No quantum mechanism benefit follows.

|Full training history alone repairs C9Adam competence|Refuted for fixedF9contract, not universally|portfolio_v1/objective/REPORT.md; finalreview141635Z|AllthreeKLmeansworse,bothgatesfail; EMoptimization/boundaryconfoundsremain|

|Common initial observable law with usable escape directions|Derived and observed for fixedF10families/seeds|portfolio_v1/common_law/REPORT.md;finalreview143708Z|Doesnotmatchoptimization,provecompetence,phasecause,noveltyoradvantage|

- **Observed/auditedF11:** common-law classical8+500EMupdates is competent on reused masked development. ThreeKL .02026/.02116/.02117. [Report](portfolio_v1/common_em/REPORT.md). Doesnotestablishdensitybenefit; F8contrastconfoundsstatecountandinitialization.

- **Derived/reviewed:** F10initialized complex4instrument fails the single-step linear-recovery assumption2603.25138v1Eq24: each outcome map is invertible(rank16), classicalmarginalrank≤4. Representation-specific, not a process-level impossibility; finallearnedoperators unclassified. [Derivation](portfolio_v1/filter/OBSERVABILITY_ASSUMPTION_NOTE.md), review145521Z.

## F12 final evidence — 20 October 2026, 15:13 UTC

**Observed:** complex4 meanKL.09954442 versus real6 .06673184 and competentEM .02086452; basic competence passes, frozen benefit screen fails. EM wins every paired seed, real6 two. **Limitation:** reused development,3fitted seeds, different latent capacities and EM/Adam pipelines; no phase attribution, visual/control result or general superiority claim. **Decision:** fixed candidate closed; broader quantum-inspired idea unrefuted. [Exact evidence](portfolio_v1/cone_learning/REPORT.md), [independent acceptance](reviews/portfolio_cone_learning_final_result_accept_20261020T151034Z.md). Primary-literature task contract is builder-verified; final reviewer accepted design boundaries, not independent verification of its new benchmark citations.

F2derived restriction: fixed diagonal emissions imply overlap-limited coherence; full-algebra identity instruments cannot be informative. Scope and countervailing classical restricted-state case are explicit in [INSTRUMENT_LIMITS](portfolio_v2/observation/INSTRUMENT_LIMITS.md), independently accepted. This is established mathematics applied to design, not new theorem/practical benefit.

J2capacity: rootr admits directr² via standard double cores, independently reviewed. No equal-rank matched-expressivity claim. Current real-valued experiments avoid complex-storage ambiguity; any future complex realization must count its storage/conversion explicitly.

J2d diagnostic24682853: saved forecast/metric arithmetic is independently reproduced, but local optimizer paths fail the unchanged1e-8gate; selected genericdensity differs by.001764568. No validated useful-adaptation or quantum-benefit claim. Final disposition pendingreview.

Normalization derivations independently accepted: [uniform completeness/sequence-mass bounds](reviews/portfolio_normalization_math_accept_20261020T181425Z.md); [NS-RIS primary-source polynomial scope](reviews/portfolio_nsris_primary_math_accept_20261020T181654Z.md). These are algebra/source reviews, not executed learning evidence.

- Derived/reviewed: F3 local predictive-KL weighting and controlled-cosine ambiguity (review185455Z); ideal amplitude bandwidth/peak restriction (review185737Z). These establish task relevance and a capacity confound, not empirical benefit, history necessity or novel mathematics. No numerical F3 result yet.

QIB scope/readout/linear closure derivations independently ACCEPT190856Z; see portfolio_v2/observation/QIB_SCOPE_NOTE.md and exact review. No numerical result or source-theorem novelty; fixed physical dimension is not array storage.

## F3c audited bounds,20October2026

Observed: TRAIN beliefs violate the ideal degree3/6 concentration constraints, and some future queries have positive event-based lower bounds. See portfolio_v2/fourier_capacity/REPORT.md and final review192401Z. Derived relaxation is a necessary restriction only. Unsupported: all error explained by bandwidth, small predictive optimum attained, learned/generalization advantage, or a family-wide negative conclusion. The independently audited arrays support neither claim of superiority nor retirement of amplitude representations.

Derived/query-closure: rank count, ideal kernel-invariance criterion and Bayes TV bound in portfolio_v2/observation/QUERY_CLOSURE_NOTE.md; independent review192837Z. They do not prove F3 failure, minimum useful state dimension, or sufficient/learnable recurrent memory. Actual nonlinear flooring and reachable-domain restrictions are explicit.

F3 final acceptance BLOCKED21October2026: original audit24718159 failed fixedKLtolerance. ProducerC1/C2/means are unaccepted numerical assertions; matching hashes do not validate inference. Basisfidelity discrepancy source-supported; causal explanation unverified. No uniquelyquantumbenefit or family-wide negative inference.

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

- J7-PROFILE-1: observed engineering storage failure, not scientific evidence. Job24729850/report01ed3c2591...;22CPU seconds charged. Full comparison remains gated. See RESULTS.md and storage revision review063307.

## Corrected local auxiliary-coordinate hypothesis,21October2026

The proposed SV^T→VSV^T local factor replacement preserves inter-site Schmidt spectra, because it is a product of physical-controlled on-site orthogonal maps. With separated retained subspaces canonical rounding is covariant; tied-cut/numerical exceptions are narrower. The previous generic compression-improvement rationale is withdrawn, original note archived and no experiment launched. See observation/AUXILIARY_GAUGE_QUESTION.md and reviewer064332UTC. This is a mathematical restriction on one proposed intervention, not a negative empirical finding about the whole purification family.

## 21 October — current decision boundaries

- **Observed producer, audit pending:** J7 evaluator24730878 completed192 cases; primary rank2 comparison failed (.097406 vs .025758 future TV). See immutable run report; independent audit24731593 pending. Do not state independently accepted numerical evidence until replay and final review.
- **Derived/independently reviewed:** global sqrt(q) representative is not a universal linear CPTP map or the rejected local-gauge operation. It may change spectra but has no proved optimality or efficient construction. See j7_next_mechanistic_design_review_20261021T070128Z and NEXT_MECHANISTIC_QUESTION.md.
- **Proposed integration dependency:** hidden identity/heading → common count likelihood → causal belief → action-conditioned future queries. Explicit common-likelihood contract prepared; no visual experiment or method benefit established. Clean rendering is not a perception contribution; centroid/count controls remain mandatory.

### J7 final adjudication —21 October, review070827

The preceding audit-pending entry is superseded: audit24731593 verified all192cases/59,520operations at2.19824e-14 maximum normalized error. Final independent review accepts the **negative primary comparison** and its cost limitations. Exact report links and hashes: portfolio_v2/recurrent_compression/REPORT.md. No practical quantum-inspired advantage; no family rejection. J8 remains proposed/implemented-under-review, not executed.

## J8 closed failed profile —21October2026

24733557 FAILED1:0,37CPU seconds. Complete resource/numerical admission not reached; combined probability validity assertion in n3case, predicate/PRE–POST/origin unresolved. No representative/capacity/quantum conclusion. Partialoutputs preserved; no retry. Independentreview073808 accepts hashes/accounting/failureclosure only. Details portfolio_v2/representative_diagnostic/REPORT.md. Remaining3.568888889GPUh/9.656666667CPUh, no reservations. J9 dynamicidentity reference remains prospective.

- Derived/J9: product of exact single-ID marginals preserves future single-ID distributions under independent local transitions. Proof inTHEORY_TO_EXPERIMENT.md. Jointoccupancy criterion is nontrivial; single-ID zero error cannot reject jointmemory. Implementation prepared, not numerically validated.

## J9 profile gate,21October2026

Observed engineering: profile24735045 completed and independently accepted080739,7CPU seconds. Seventeen fixtures and fourcompletecases passed frozen1e-10 checks; reported2.22e-16 maximum is fixturesonly, notallcases. Measured admission permits120s evaluation/240saudit withinexistingstage/globalbudget. This supports execution readiness only. No task-selection or quantum/mechanism result yet. Exactevaluatorprepared runs/portfolio_dynamic_reference_evaluate_20261021T080757Z_717c99c6.

## OBSERVED / independently audited: J9 — independently validated negative regime selection, 21 October 2026

Profile24735045/evaluator24735263/audit24735407 all COMPLETED0:0, respectively7/15/35 allocated CPU seconds. Total57CPU seconds,0GPU. Final independent review [081855](reviews/j9_final_result_accept_20261021T081855Z.md) ACCEPTS audited evidence and closure; ambiguity=true, memory_need=false, regime_admitted=false. All64cases/3072sensor updates replayed, max1.0325074129013956e-14<unchanged1e-10. No support failures. No repeat or tensor fit selected.

Primary n3/occluder/coded-action future occupancy TV: product-of-exact-marginals .055456145; classical K8 .010599799, K32 .000115937, K128 .000007002. K32 seed-block95%interval [.000002407,.000333453]. Joint information matters; this fixed task does not meet its prespecified criterion for further richer-memory comparison. This does not show that K32 is optimal or that a tensor cannot match its error using fewer bytes. J9 did not test that frontier. Product's exact single-object marginals are an invariant of the independent transition, not evidence against joint memory.

K32 mean numeric state14660.5B; max numeric+logical28208B; shared geometry6020784B and whole-process/storage costs separate. Timers aggregate all mixture arms, so no per-K whole-filter speed claim. [Full results, hashes, costs and limitations](portfolio_v2/dynamic_reference/REPORT.md). No quantum, learned visual, calibration, planning or SOTA result follows.

Cumulative spent.431111111GPUh/2.359166667CPUh; remaining3.568888889/9.640833333; no jobs/reservations. No additional allowance. Preserve closure.02GPUh/.10CPUh. Next research decision: [task/reference/tradeoff synthesis](portfolio_v2/observation/POST_J9_DECISION.md); numerical expansion unselected, standing routine research authority continues.

**DERIVED:** independent object transitions preserve exact single-ID marginals after product projection; see THEORY_TO_EXPERIMENT.md. **PROPOSED/UNTESTED:** contact-conditioned predictive compression in POST_J9_DECISION.md; no practical advantage, reference adequacy or novelty established.

## Post-J9 application-selection closure —21October2026

The finite PushT source/reference audit is completed and independently accepted083244. [Task-selection card](portfolio_v2/observation/CONTACT_TASK_SELECTION_CARD.md) leaves contact-belief compression unselected: no supported residual-ambiguity/resource/reference/adaptation contract yet. No installation, numerical profile, fit or new asset request follows. This is prioritization, not an external blocker or family rejection. Current computational results are fully accounted and preserved; no jobs/reservations. Remaining3.568888889GPUh/9.640833333CPUh. Standing research authorization continues without an arbitrary stage limit.

## Dynamics brief extension —21October2026

- **Established prior/derived:** unitary Pauli products, realification and Cayley orthogonality; THEORY_TO_EXPERIMENT.md gives assumptions and costs. Numerical checks pending, not yet observed.
- **Proposed:** local edge generators improve a learned action-conditioned oscillator world-model pipeline. Fixed D1 protocol and reviewer design acceptance102418; no results yet. Not a new capability absent from old dense unitary cores.
- **Untested:** useful controlled dissipation, retained environment, task-matched projective optimization and adaptive tensor dynamics. Known ingredients/classical equivalence do not veto investigation; no advantage assumed.
- **Scope correction:** a validated observation likelihood and richer-memory need gate applies to belief/uncertainty mechanisms. It is not a universal admission requirement for deterministic learned dynamics. J9 gate remains failed for its specific regime.
- **Current preprint version:**2608.19779v2,2October2026, verified; finite-classical-state asymptotic theorem does not imply finite-precision or finite-horizon superiority over unrestricted real recurrent models.

## D1 independently reviewed engineering evidence —21October2026

Observed and independently accepted: CPU24744710 physics/action alignment, Pauli/unitary/realification/gradient/readout/orthogonal/GRU fixtures pass. Report37a37b2...; reviewd1_checks_result_accept_20261021T104331Z. Actual27CPU seconds. Initial retention differs strongly forGRU; no trained comparison exists. Auditcomponentcost114.24s estimate is not full-training throughput. Actual128byte latent is accompanied by173440byte shared buffers, model/optimizer/activation costs.

External dependency: both approved base routes DOWN in preserved1045/1049UTCpreflights; no profile orfit submitted. Finalreviewd1_external_block_and_theory_accept_20261021T105043Z accepts evidence/qualifiedderivations, not performance. D1hypothesis remains untested. Quantum-inspired benefit, practical competitiveness, planning andSOTA remain unsupported.
