# Benchmark comparability and precise SOTA target — 2026-10-20

Status: prospective; no new benchmark computation or downloads authorized. This resolves paper-level settings, not executable reproduction. Literature cutoff2026-10-20; refresh before a SOTA claim.

|Protocol|Task / metric|Planning / evaluation budget|Outstanding comparison issues|
|---|---|---|---|
|JEPA-WM v4 PushT|Visual initial-to-goal state matching; pinned wrapper position/angle success, not95%coverage|Table10:CEM300candidates,30iterations,10elites,H6,execute6blocks,frameskip5,context2,M30rawsteps. One plan, not repeated closed-loop control. G.2:96episodes/epoch,3seeds,last10epoch aggregation|Exact executable YAML/goal episode IDs, dataset split and checkpoint mapping still need reproduction audit. Historical repeated validation is distinct from protected finaltest.|
|ALeWM v2 PushT|Its paper's success protocol|Distinct split/planner; see EXPERIMENT_PLAN.md review refinement|No direct score transfer; active capacity is not latency.|
|Controlled QIWM mechanism proposal|Matched success and declared joint-outcome likelihood|Shared planner/history/decoder/resource contract in EXPERIMENT_PLAN.md; not a published default|Must be frozen after competence; no protected test accessed.|

Paper settings source: [JEPA-WM v4 AppendixF/Table10/G.2](https://arxiv.org/html/2512.24497v4). This resolves the earlier claim that planner settings were wholly missing. Missing executable/split identifiers remain an external reproducibility task, not permission to guess them.

**Absolute task-performance target:** success on visualgoalPushT, with train/split/goal-generation/actioninterval/encoderaccess/proprio/checkpointselection/plannerbudget/episodes fixed to the selected standard and measured for currentstrongcomparators. Primary score is episode success proportion, with pairedscenario andtrainingseed variation. Compare optimizedJEPA-WM andDINO-WM; includeLeWM/ALeWM after protocolalignment, plus competent recurrentcontrol. V-JEPA2-AC onlywhere a compatible standardimplementation exists. PLDM is a navigation/generalization comparator, not an inventedPushTpublishedscore. Keep published/reproduced/newmeasurements separate. No absoluteSOTAclaim is currently supportable.

**Protected confirmation target (distinct from legacy aggregate):** after developmentalmodelselection, freeze finalcheckpoints and common untouchedgoalepisodes, initially propose200independentepisodes and≥3seeds, revising sample size only from developmentvariance beforetestaccess. Evaluateallmethodsunderthatcommonprotocol. This is a prospective matchedtestbenchmark; do not call a change in evaluation a win over unmatched publishednumbers.

**Efficiency target:** frozenapprovedDINOencoder, identicaltrainingtrajectories/history and commonplanner, oneH10080GiB at a time, fixedprecisionforruntimecomparisons, measuredend-to-endlatency/peakmemory/trainingcost. Reportpretrainingcost separately and totalwhereknown. A Paretoimprovement atthisrestrictedsetting is not generaltaskSOTA. No newallocationis implied.

**Cost realism:** the primary paper's Table6 reports48minutes/epoch on32H100s for its1-stepPushTmodel; Table5uses50epochs. Straight multiplication is **1280GPU-hours for that reported configuration**, before extra seeds/evaluation/tuning. This is a derived illustration of scale, not our measured cost or request. Ourremainingbudget cannot reproduce that fullcampaign. A different cached-feature/minimalfeasibilityconfiguration requires itsownprofile and limitedclaim; tinyPatchGRUstepcost cannot price a transformer/planningcampaign.
