# ACCEPT — completed D1 CPU workload profile

UTC 2026-10-21T13:47:54.003232+00:00. Report /home/euhid/qiwm_nibi/research_revision/runs/portfolio_local_dynamics_profile_cpu_20261021T134424Z_9bea8758/report.json, SHA 483c9748606aca7490aab120b5c06e7bee4a752718743df833057a203d8fe315. Scope: measured full-programme resource prerequisite, not scientific performance.

Verified26package hashes,5reported output hashes, four prior-target provenance hashes, allocation manifest/job/status binding, terminal log and receipt. Job24750785 COMPLETED0:0, approvedCPUroute1CPU4GiB,20allocated seconds=.005555556CPUh. Ledger accounted/zero reservations; D1 cumulative47CPU seconds. Global remaining3.568888889GPUh/9.627777778CPUh.

Four arms measured with frozen full workload:14336updates/arm,61calibrations,6DEV-sized passes,61checkpoints,5initializations, plus inherited measured CPU parsing/reductions/serialization/hash overhead. Report raw986.589997s leads to ceil-minute(2*raw+120)=2100s; independent audit upper114.240065s yields120s. Storage93,276,102bytes<500MiB. Arithmetic checked from scalar report values; preparation duration is not separately reported but inferred remainder 0.308394189s is positive and consistent with complete runner10.5773s. Admissiontrue matches frozen<=3600/600limits.

Measured update times Q-edge22.249ms,Q-local19.355ms,O-full15.999ms,GRU7.839ms apply only to this fixture/node. Q-edge initialization6.803s includes first-use startup overhead and is conservatively multipliedfive; do not present this as comparative model initialization cost or steady-state speed superiority. PeakRSS590376KiB; noCUDA work. No profile losses are used for scientific selection.

Fit2100s1CPU8GiB plus audit120s1CPU8GiB request .616666667CPUh; including47spentseconds gives plannedstage .629722222CPUh, within2.75stage and global capacity with protected closure. Measured admission is an estimate, not guaranteed execution duration. Preserve all20runs/244checkpoints and frozen validation if execution later fails.

One next action: register this result prerequisite before building the unchanged complete fit_cpu package, then obtain exact package acceptance and fresh coordinator preflight/reservation. Scientific interpretation waits for fit and independent audit.
