# Round1 paired runtime failure review — REVISE

UTC: 2026-10-20T07:21:53.511415+00:00

No scientific result accepted. Historical package acceptance remains a pre-execution assessment; these executions failed. A narrowly corrected retry is justified, but exact replacement packages must receive review before submission.

- `adaptive_r1_recorded_20261020T071141Z_16de3135`: report SHA256 `3d8febd6a49603b2c8256d9f560888c246fa3c1b2d4e958f4688a92d5d51b318`; log `d13bdf1fab02e8c5cb23fa9f49af3ee73f0b72f95e0ace417d0a3d2b902f4d46`.
- `adaptive_r1_blind_20261020T071142Z_2f7ae164`: report SHA256 `d8ad56f6522f3fc0e1d46430786ab399bb449d307fda88fa8f9b581a0b88906a`; log `b1aea00be660bbb04d4ed34d537217e4339b83b1ff6d1f7f41ea09fec918ed2f`.

Both reports have status failed, no run records and no created checkpoint files. Both traces terminate at initial source-model prediction in GRUCell before the fit loop: deterministic CUDA execution requires CUBLAS_WORKSPACE_CONFIG. Both scratch directories currently contain only report.json and dependencies.json. This is a reproducibility-environment regression, not evidence for or against the optimization hypothesis. The source diagnostic job.sh explicitly exported `CUBLAS_WORKSPACE_CONFIG=:4096:8`; the new job scripts omitted it. My prior review missed that omission.

Minimal correction: restore exactly that process-local variable before any Python execution and assert the value at training startup. Retain deterministic algorithms, source parity checks, model/data/objective/steps/seeds, scientific criteria, requested resources and independent audit. No shared environment or scheduler configuration change is required. Preserve failed evidence; use separately registered, uniquely named retry tasks with new immutable manifest/sidecars. No blind resubmission of the original tasks.

Archived accounting shows24646793 FAILED1:0 after69seconds and24646798 FAILED1:0 after71seconds, each one H100/two CPUs/16GiB on approved base. All140 GPU allocation seconds and280 CPU seconds are charged: .038888888889GPUh/.077777777778CPUh. Round remainder .111111111111GPUh/.322222222222CPUh; global remainder3.7925GPUh/11.266111111111CPUh; zero reservations.

Two180-second retries reserve .10GPUh/.20CPUh; a180-second one-CPU audit reserves .05CPUh. Together they remain within the existing round cap even if every requested second is charged, leaving .011111111111GPUh/.072222222222CPUh. That remainder does not fund another full paired retry. Require fresh scheduler preflight and atomic budget reservation; diagnose any subsequent failure and stop if its justified correction cannot fit. No additional scientific round is consumed by correcting this pre-fit failure, and no broader scope is authorized.

One prioritized hypothesis remains the unchanged optimization-duration question. Next review: exact corrected packages before launch, then prompt state/result/failure or within30minutes while active.
