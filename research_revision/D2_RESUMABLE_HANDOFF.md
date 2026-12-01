# D2 stopped: inconclusive at frozen resource admission

23 October 2026. Checks 24851291 passed and were independently accepted. First profile 24851617 failed a CUDA RNG schema assertion; one reviewed implementation correction was applied and all failure artifacts/costs were preserved. Retry 24862538 completed all four arm profiles, but full-workload resource admission is false: fit request 17,580s exceeds 7,200s; audit 2,040s exceeds 1,200s. Required future 4.883333333GPUh / 10.333333333CPUh exceeds both remaining budgets. Output storage passes. [Independent resource-disposition review](reviews/d2_resource_stop_result_accept_20261023T152219Z.md) accepted the resource-bound stop; operational milestone closed.

No scientific pilots/final fits or final saved-output audit ran. All four arms and every frozen seed remain unrun at scientific-fit level; debug profiles are not comparative results. No quantum advantage or family failure established. D1 remains closed negative. Do not build or submit fit/audit, shorten the recipe, relax margins or create another direction.

Three D2 jobs terminal/accounted; no reservations; owned queue empty at15:20:39UTC. D2 spent0.035555555556GPUh /0.079444444444CPUh; global spent0.466666666667 /2.739444444444, remaining3.533333333333 /9.260555555556. Closure0.02GPUh /0.10CPUh protected. No background monitoring.

See [D2 report](portfolio_v2/multiscale_memory/REPORT.md) for exact evidence, costs, all arm/seed coverage, source correction lineage and limits.

Previous full record preserved at `archive/d2_resource_stop_20261023T152233Z/D2_RESUMABLE_HANDOFF.md`.

Resume from the accepted resource-disposition evidence, not from a new checks package. The only eligible prerequisite is the passed checks report; profile resource admission is false. No active or uncertain submission exists. The one diagnosed implementation retry is consumed. Existing coordinator and builders reject a dependent fit. Under current authority there is no numerical next step; changing resources/protocol requires a separately resolved authorization boundary and must preserve this stop. Do not rerun register.py or any D1 audit. Reuse sole reviewer /root/d2_reviewer if accessible. Immutable package paths and hashes are in the report.
