# D2 disposition: inconclusive at the frozen resource gate

23 October 2026. Full comparison stopped before training. [Independent review](../../reviews/d2_resource_stop_result_accept_20261023T152219Z.md) accepted the resource-bound stop after independently reproducing the estimator arithmetic and verifying artifacts/accounting. Operational execution is closed; the scientific comparison and its final output audit remain unperformed. D1 remains closed with its negative result.

## Completed evidence

Checks job **24851291** completed (0:0), using 30 CPU core-seconds. All 613 named correctness checks passed, and independent review `d2_checks_result_accept_20261023T093259Z` accepted the frozen task-information prerequisite. The three memory-gate values were 0.646256417747 (required >=0.05), 0.044953576788 nats (>=0.002), and 0.004305802647 nats (>=0.0005). These establish relevant history for the prescribed classical task and tested implementation correctness; they do not establish learned predictive advantage.

First profile job **24851617** failed (1:0): an incorrect checkpoint assertion required CUDA RNG length >100 bytes although the pinned generator emits 16 bytes. Its seven finite Q-tree debug updates, partial predictions, checkpoint, log and report remain preserved. Its 39 H100 seconds and 78 CPU core-seconds are charged. The reviewer accepted one implementation-only correction and unique `profile_retry1` task. Only checkpoint_validation.py, build.py and runtime.py changed; no model, data, learning recipe, criteria or numerical tolerance changed. CPU metadata regression tests and allocated canonical-generator validation passed.

Retry job **24862538** completed (0:0), using 89 H100 seconds and 178 CPU core-seconds. All four isolated arm profiles completed, with 472 passed named checks and all 44 listed output files verified by hash. Report status `passed` means profiling executed successfully; **resource_admission.accepted=false** prevents training. No failed gate is registered as an eligible prerequisite.

## Exact resource boundary

| Frozen admission component | Measured projection | Required request with frozen margin | Limit |
|---|---:|---:|---:|
| Full 20-fit, 104,000-update comparison, evaluation and outputs | 8,697.366953 seconds | 17,580 seconds (4h53m) | 7,200 seconds (2h) |
| Independent saved-output audit | 972.098031 seconds | 2,040 seconds (34m) | 1,200 seconds (20m) |
| Combined prescribed output storage | 349,877,950 bytes | Same | 1,073,741,824 bytes |

The request is ceil-minute(2*projection+180s) for fitting and ceil-minute(2*projection+60s) for audit. Fitting also exceeds the cluster's three-hour per-job ceiling. Storage passes; time and budget admission fail. The required future allocations total **4.883333333333 GPU-hours and 10.333333333333 CPU core-hours**, including two CPUs for fitting and one for audit. These exceed both reconciled D2 and global remaining resources. The rejection persists after releasing the retry's unused reservation. No shorter recipe, divided alternative campaign, extra retry, reduced safety margin or relaxed criterion is executed.

Per-arm complete-fit projections are 569.491648s Q-tree, 5223.001437s Q-chain, 1729.145899s C-multiscale, and 1117.216096s C-GRU, plus 58.511873s shared work. Audit includes all prescribed independent replays, all checkpoint validations, references, reductions, bootstrap, durable records, serialization and hashing. Its 8192-event durability bound contributes 757.737800s. These components and their frozen counting rules remain in `resource_profile.json` and the immutable profiler source.

## Arm and seed coverage

| Arm | Parameters | Measured median debug update | Median batch-1 context+64-query latency | Peak CUDA allocated | Scientific pilot/final fits |
|---|---:|---:|---:|---:|---|
| q_tree | 55 | 19.104 ms | 5.312 ms | 108,488,704 bytes | Not run |
| q_chain | 55 | 198.575 ms | 34.518 ms | 109,363,200 bytes | Not run |
| c_multiscale | 3589 | 64.449 ms | 26.667 ms | 72,577,024 bytes | Not run |
| c_gru | 3585 | 41.750 ms | 18.728 ms | 71,988,736 bytes | Not run |

Each successful arm profile used seed 92101, two warm-up plus five timed updates. These 28 debug updates are not the prescribed learning-rate pilots. The failed first profile adds seven retained Q-tree debug updates. All eight scientific 1000-update pilots (two per arm, seed 92101) and all twelve 8000-update final fits (each arm with seeds 92901, 92902, 92903) are **unrun**. Thus no 20-fit learning curves, 228 scientific checkpoints, final predictions, selected learning rates, CAL-selected classical comparator, scientific bootstrap, mechanism/practical criterion or final output audit exists. Preserved debug loss logs/checkpoints/predictions are explicitly profile proxies. No failed arm or seed has been silently omitted.

Host peak RSS was 1,495,004 / 1,500,176 / 1,342,464 / 1,280,984 KiB for Q-tree / Q-chain / C-multiscale / C-GRU respectively, before independent audit-component work; complete post-component RSS and CUDA reserved memory are also saved. Quantum shared operators, leaf caches, autograd saved storage, optimizer state and allocator peaks are reported separately. A small parameter count or logical qubit state is not actual memory use. Profile latency differences are not learned-performance or quantum-advantage evidence.

## Accounting and operational closure

| Scope | GPU-hours spent | CPU core-hours spent | GPU-hours remaining | CPU core-hours remaining |
|---|---:|---:|---:|---:|
| D2, including failure and retry | 0.035555555556 | 0.079444444444 | 2.464444444444 | 5.920555555556 |
| Global cumulative, all historical allocations | 0.466666666667 | 2.739444444444 | 3.533333333333 | 9.260555555556 |

All three D2 jobs are terminal and accounted. Reservations are zero. The owned queue was empty at 2026-10-23 15:20:39 UTC. The global closure allowance remains 0.02 GPU-hours / 0.10 CPU core-hours within these balances. Approved partitions were UP at the last eligibility check; the final blocker is resource admission, not scheduler access or partition availability. No job is being monitored in the background.

## Evidence and provenance

- Passed checks: `runs/portfolio_multiscale_memory_v2_checks_20261023T092518Z_76deacae`; report SHA256 `f0a675aa7f04fbd6b9177d3b96f32c0508e18ae54c7f2a6ca58b96f569c6768b`.
- Preserved failure: `runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d`; report SHA256 `ccd07b664c28338fe8aea29ac0e2167f1908a7055709d85bd8468daf3ab8b95c`.
- Completed retry: `runs/portfolio_multiscale_memory_v2_profile_retry1_20261023T144506Z_1c76324c`; report SHA256 `99446e1d6d26f90e284af4bf49af7f45649bed6bc7eeaca40a9184e481f6c821`; manifest SHA256 `c82b56ac4c829d492b9fd204e69ce6b4ce44a99872c5fc0655ddba209bf77fbd`; terminal receipt `accounting_20261023T151856184643Z.json`.
- Large artifacts: matching run basenames under `/scratch/euhid/qiwm_nibi/runs/`.
- Frozen protocol SHA256 unchanged: `09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d`.
- Original complete source manifest SHA256 `677eca36f88dbd0dffcf696ba27487b1008bd0dbfebe348e1e4f262fa17c4bcf` is preserved in the original snapshots and `archive/d2_profile_schema_correction_20261023T143831Z`.
- Corrected source manifest SHA256 `cb4ee47fafc9181936723a98ad9dc495d615c57fc7253548046afcb4e2f84846` binds the three reviewed implementation changes and original manifest lineage.
- Reviews: `d2_profile_failure_correction_plan_accept_20261023T143703Z`, `d2_profile_retry_material_accept_20261023T144426Z`, and `d2_profile_retry1_exact_accept_20261023T144628Z` under reviews/.

The study is **scientifically inconclusive**, with a verified resource boundary under the frozen implementation and protocol. Construction validity, numerical correctness and relevant task history survived their gates. Optimization outcomes, competitive predictive performance, mechanism evidence and publication readiness remain unestablished. A resource stop does not reject the representation family. No new direction or further experimental action is authorized by remaining budget alone.
