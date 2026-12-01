# ACCEPT — D2 queued-profile cadence check

UTC: 2026-10-23T10:06:11.160177+00:00. Operational review only; no numerical result or new submission acceptance.

The saved actual-resource preflight at09:40:41UTC accepted rrg-lajoiepy_gpu/gpubase_bygpu_b1 with1H100/2CPU/16GiB/300seconds and an explicitly uncertain estimate. The single submission receipt returns job24851617 at09:40:42UTC. Ledger has exactly one nonterminal job, this exact run, with its full0.083333333333GPUh/0.166666666667CPU coreh reservation intact. There is no duplicate, retry, competing submission, changed account or direct backfill submission in the inspected records.

Four saved owned-queue observations at09:49:04,09:54:21,09:59:36 and10:04:36UTC show PENDING/Priority via the approved base plus automatically matching gpubackfill. The first saves stdout/state without a separate command return code; the latter three preserve exit0 tool results. Last receipt reports07:31:57 Canada/Eastern (11:31:57UTC) estimated start. These are sampled states and uncertain estimates, not a guaranteed start or continuous observation. The scratch output remains empty and no profile scientific/resource result exists.

Manifest remains400804e371aee751e0488ca18f319a5f578fa05b54be908050dbed94a4a1404a; every manifest-listed source hash matches. Prior exact-package acceptance therefore still applies. I did not repeat the source audit or make scheduler queries. Current global unreserved room is3.485555556GPUh/9.165CPU coreh after the intact reservation; D2unreserved2.416666667/5.825. Spending is unchanged; closure allowance and concurrency limits remain satisfied. Pending time is not charged as allocated execution or used to release reservations.

Continue the same parent's active-session monitoring at approximately5–10-minute cadence. Preserve this job and reservation until terminal accounting, then collect and independently review the result. No queue racing/cancellation/resubmission, background service or automatic wake follows from this review. The next scientific gate remains complete frozen workload admission; no fit may be launched from queue status alone.

## Bound evidence

- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/manifest.json`: `400804e371aee751e0488ca18f319a5f578fa05b54be908050dbed94a4a1404a`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/scheduler_preflight.json`: `22c7f536b5bd6b6bf39dd7c0f1d96e61cafe4d1fe12e35a9e210b5b45fe4b7a8`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/submission.json`: `51063921254a85a6e005cf36546c67318c73eda2b9e0d31b85768150c6440b3f`
- `/home/euhid/qiwm_nibi/research_revision/pilot_budget.json`: `1375ffd33be483466e9935d1e3e6499aeb1bcf104c574697dea8aaa60ba9e767`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/monitor_20261023T094904Z.json`: `95b53f5c6dc2e896dfa512fc7b5a7a571157a2852a036fe23c1c112ad1aa8d80`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/monitor_20261023T095421Z.json`: `ae8aa6057581aa57c33733987a6465c2ffabba30f9f0b9b9a1a814a2a155cc0e`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/monitor_20261023T095936Z.json`: `5f478e28ff3699e2a5b874f62463ec31d41ee874ed6cc2f00b0668d5be081033`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/monitor_20261023T100436Z.json`: `85d1d2604634b0978d5308dceffa0fa469092eaa64faea592af11870a8f8c5c6`
