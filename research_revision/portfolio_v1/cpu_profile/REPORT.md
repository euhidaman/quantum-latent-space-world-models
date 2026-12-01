# F6 CPU viability — completed and independently accepted

All four fixed 25-update fixtures passed the frozen elementwise abs1e-8 + rel1e-7 CPU/GPU comparison. The independent saved-output audit reproduced each CPU prediction bit-exactly. This establishes numerical and resource-routing feasibility for these tiny fixtures, not predictive competence or a quantum-inspired benefit.

| Arm | CPU mean step ms | CPU median ms | Prior H100 mean ms | CPU/GPU mean ratio |
|---|---:|---:|---:|---:|
| HQMM3 | 13.4951 | 13.2889 | 25.1247 | 0.5371 |
| Classical9 | 8.3423 | 8.0708 | 16.1677 | 0.5160 |
| Classical4 | 6.2492 | 6.2094 | 17.6563 | 0.3539 |
| GRU8 | 7.0505 | 7.0126 | 15.9564 | 0.4419 |

One Intel Xeon 6972P CPU/thread; FP64, exact saved seed17 initial parameters and first32 training rows. Each arm has five warmup and twenty measured updates. Maximum final parameter discrepancy was 6.60e-15; all25 loss/gradient scalars and all final prediction elements passed. No CUDA initialization. The timing regions preserve F1 checks, with GPU synchronization absent on CPU. Different hosts and one short run limit generalization; neither long-run timing nor a universal CPU speedup is established.

## Evidence and costs

Producer job24658413: COMPLETED0:0,41 allocated CPU seconds,21.7463 runner seconds,564388 KiB peakRSS. [Report](../../runs/portfolio_cpu_profile_produce_20261020T115315Z_4d25340e/report.json), SHA144e56c6a67563d952afebe66f59f30fea70cb16fd89db68332806c788d37b3b. Manifest SHA4523210e14716850ac04d69f1eefa710dad3d643386b097a716399cb6e72d068.

Audit job24658587: COMPLETED0:0,7 allocated CPU seconds,.4980 runner seconds,476984 KiB peakRSS. [Report](../../runs/portfolio_cpu_profile_audit_20261020T115607Z_e25e35c6/report.json), SHA64d35fa1c16ce9f98f90ed950a5f979d62e4eecbac33293aa593ce79fa35b115. Manifest SHA05ddcba8d5bd9f8fbdc9f0ad0b0c045b3cc3832a516c884d36a26bf3bb5a1470.

Independent audit recomputed elementwise comparisons and timing summaries, checked exact expected artifact/arm sets, source and manifest integrity, checkpoint paths/hashes, optimizer moments and step25, and bound allocation/accounting receipts. All four forward replay maxima are zero. Dependencies SHA46eabc8e21d5a53cb7252fdcea6e8dbed4b8cf716c6a2a3f8c49987f02c79348. Full checkpoints, traces and outputs remain in unique scratch directories linked by manifests.

Total actual0 GPU-hours /0.013333333 CPU core-hours (48 allocated CPU seconds); requested0/.033333333, inclusivecap0/.05. No failed execution/retry. The first prepared producer snapshot failed provenance review before submission, was corrected in a new snapshot and remains preserved. No development scoring, model selection, new data or protected evaluation occurred.

## Decision

Following final result acceptance, prefer a reviewed single-CPU route for future similarly small filter fits when their measured workload fits a realistic cap. Re-profile materially larger workloads. F4 job24655284 remains queued with its original GPU request: no cancellation, duplicate or resource change follows from this result. F4's scientific competence/replay criteria are unchanged. These observations help conserve resources; they do not resolve the initialization, capacity or predictive-performance confounds.

Final independent review: [ACCEPT](../../reviews/portfolio_cpu_profile_final_result_accept_20261020T120343Z.md).
