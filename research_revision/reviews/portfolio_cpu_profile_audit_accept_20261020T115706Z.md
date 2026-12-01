# F6 dependent audit — ACCEPT; F4 periodic execution review

UTC: 2026-10-20T11:57:06.423132+00:00

Exact audit run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_cpu_profile_audit_20261020T115607Z_e25e35c6`
Manifest SHA256: `05ddcba8d5bd9f8fbdc9f0ad0b0c045b3cc3832a516c884d36a26bf3bb5a1470`.
Runner SHA256: `e502d84360ca152c87aec066310e6d51b9e3ecae0ee09a36275f13f92e12b54f`.

## Producer evidence inspected

Producer24658413 report SHA256 `144e56c6a67563d952afebe66f59f30fea70cb16fd89db68332806c788d37b3b` passes execution and all four prospective numerical-agreement gates. Its five saved artifact hashes and all four bound target provenance receipt hashes match. Recorded terminal accounting is COMPLETED/0:0, euhid, approved CPU account/base partition, one CPU/8 GiB/one node/no GPU,41 allocated seconds=0.011388889 CPU-hours. The ledger charges it once and clears its reservation.

Producer reports one Xeon6972P CPU, single torch/inter-op threads, CUDA uninitialized,21.7463 runner seconds. All25 losses/gradient norms, final predictions and model tensors agree with F1 GPU within the fixed tolerance; maximum reported parameter difference6.592e-15. Mean instrumented CPU steps HQMM/C9/C4/GRU are13.495/8.342/6.249/7.050ms, versus prior GPU25.125/16.168/17.656/15.956ms. These remain preliminary fixture-specific results pending this audit, with different hosts and setup costs. No general hardware performance claim follows.

## Exact audit acceptance

All13 snapshot source hashes match. The new branch binds target manifest/report/job/allocation/accounting, completed exit status, owner/account/route, actual CPU/GPU absence, exact four arms/five artifacts and checkpoint identities. It rehashes producer code, checks exact optimizer parameter IDs/count and finite moments/step25/settings, independently applies NumPy elementwise tolerance logic and recomputes timing summaries, replays final CPU predictions, and checks aggregate agreement. It executes no optimizer updates in audit mode. Completion rehashes current sources, manifest and reference assets.

Accept one costed60-second,1CPU/8GiB,zero-GPU audit after fresh preflight and reservation. Producer actual41s plus requested audit60s totals0.028055556 CPU-hours, within0.05 inclusive cap. No automatic retry, additional fit or F4 intervention is accepted. Later final result acceptance remains required. This reviewer inspected saved JSON/hashes and source; did not execute tensor replay.

## F4 periodic check

Supported own-job query during this review confirms24655284 PENDING(Priority), elapsed0, AllocTRES null, no allocation; approved account/base+automaticbackfill, one requestedH100/twoCPU/8GiB/300s, Requeue0/Restarts0. Start estimate10:10 local=14:10 UTC is uncertain. Manifest `cfa537a7e27821cc1ca882ea226abc8c0dd8ecb702477678c22ec68e8992cb74` and all19 source hashes match; scratch output is empty and slurm.out absent. There is no new execution evidence or reason to duplicate/cancel/resubmit. Full reservation remains necessary.

Next reviewer cadence: 2026-10-20T12:27:06.423132+00:00, or promptly on state/result change. Parent continues modest scheduler monitoring. No new scientific hypothesis is proposed.
