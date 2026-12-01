# J2a producer exact-package review — ACCEPT

UTC: 2026-10-20T15:48:20.970824+00:00

Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_compression_regime_produce_20261020T154719Z_076f0946`
Manifest SHA256: `7fdcaa2463564642c40b651c0131dee094d36fae3b5fbdebad7244ede84702b4`.

**ACCEPT this exact producer package for one submission through the approved coordinator, following fresh eligibility/test-only preflight and full reservation.** No submission was made by the reviewer. This is not result acceptance or authorization for a different package, automatic retry, downstream refinement or new assets.

Independently checked all13 manifest source hashes, resolved owned home/output locations, and the empty unique scratch output directory. Scientific sources and protocol are byte-identical to the154638Z source acceptance. Existing coordinator, portfolio/round contracts, resource guards and allocation checker match their reviewed versions. job.sh uses the supported isolated environment, one thread, offline clients and no visible GPU; project cache/temp paths are explicit. It invokes allocation verification before dependencies and producer execution.

New authority SHA `f30d81fb6b71e1218ca2c69a3dd1485fc8d79f87907ce929e0667722ef74e8d5` matches the prospective portfolio_v2 authorization, manifest and ledger. Protocol SHA `2f9df15769a811fe13e39b346e1554dc6cc54cb499662df1797993154c5a1522` matches the frozen registration and package. Only produce/audit tasks are registered. Compared the archived preregistration ledger: all62 historical job entries, cumulative ceilings and totals remain unchanged; the prior authority binding is preserved. The scope's exclusion of old jobs concerns its new sub-budget only; historical global usage still counts.

Request: approved CPU account/partition,1CPU,8GiB,300seconds,zeroGPU = .083333333 CPU core-hours reserved. Planned dependent audit180seconds brings requested stage total to .133333333CPUh within the inclusive .20CPUh cap. Current global remaining is3.591388889GPUh/10.206111111CPUh, no reservations or nonterminal ledger jobs. The quota receipt records home8748MiB/50GiB and scratch8126MiB/1024GiB; bounded planned scratch writes500MiB fit. Fresh scheduler state/preflight remains the coordinator's submission-time responsibility.

Scientific scope: 72 generated trajectories,144 paired-mask cases, known classical dynamics, recurrent own-belief approximations, h1/h4 adjacent and nonlocal forecasts. Exact dense materialization is explicitly diagnostic; coefficient bytes do not imply scalable end-to-end inference. All numerical fixtures still execute within Slurm. Runtime is a bounded first-workload estimate, not a guarantee. Failures preserve partial artifacts and require diagnosis; no cells may be silently omitted. Independent audit needs its own exact-package gate after accounting.

Next review: prompt terminal/failure evidence or30minutes after submission while active. No background reviewer wake is running.
