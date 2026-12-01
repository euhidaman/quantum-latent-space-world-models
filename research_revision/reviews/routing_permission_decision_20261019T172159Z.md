# Independent scheduler-routing permission decision

UTC: 2026-10-19T17:21:59.367083+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: BLOCK execution pending the user's specific automatic-backfill routing permission.** The earlier feature code ACCEPT remains scoped to its unchanged code; it does not expand allowed partitions.

I inspected accessible installed `/etc/slurm/job_submit.lua` lines1524–1527: noncontributed, nonpreemptable jobs within the stated wall-time boundary have the corresponding backfill queue appended automatically. The original submitted request named only gpubase_bygpu_b1. This explains the controller-added gpubackfill; it is not evidence the builder deliberately selected a new partition. However, the existing budget approval explicitly excludes alternate partitions without user approval. Cluster eligibility and automatic routing do not supply that approval.

I independently queried only recorded job24587768 through the supported environment. It is PENDING, elapsed0:00, Reason=JobHeldUser, priority0, usereuhid, accountrrg-lajoiepy_gpu, partition listgpubase_bygpu_b1,gpubackfill. The builder's hold therefore prevents allocation while the requested permission is unresolved. No cancellation, resubmission, account/resource increase or action on other users' jobs occurred in this review. Preserve the full0.083333GPUh/0.166667CPUh reservation; held is not completed/accounted.

Resume action: await the already-asked concrete permission. If granted, record its exact scope, verify the held job still has the same account/resources/code and approved routing, and release this same recorded job following current user/scheduler requirements; do not mint a duplicate or reset budget. If declined, do not execute through backfill or invent a policy workaround; retain evidence and continue independent permitted work. Future submissions must handle the now-understood routing explicitly in the approval/preflight record.

No change to the single prioritized auxiliary engineering hypothesis, classical controls, scientific interpretation or compute ceiling. Core replacement remains proposed and separately costed. Preparation/literature work may continue, but feature-dependent training cannot proceed without a passed/accounted cache and exact execution review.

Next review: immediately on permission or job-state change; cadence checkpoint by **2026-10-19 17:51:59 UTC** if needed. Avoid another unchanged substantive review while simply awaiting permission. Parent coordinates the session; no background daemon or autonomous wake is running. Live STATUS/MONITORING should now reflect the held state and this permission blocker instead of Priority waiting.

Evidence hashes:
- Installed readable policy SHA256 `1c94271c95f24670eb0c655dfc631a8ce0061f9544581b47745aaefbc23f6963`.
- Budget request SHA256 `5c628c7e42754dea8c581b965dc5399d2b9236985148b2e354857f10796df3c5`.
- Ledger watermark SHA256 `f2375aa02c880784a12d776e0aacad1c924309901dd40b30b387b8f543147faa`.
