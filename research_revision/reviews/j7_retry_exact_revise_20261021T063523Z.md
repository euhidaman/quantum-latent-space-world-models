# REVISE — J7 retry task identity and frozen-stage admission

UTC: 2026-10-21T06:35:23.180313+00:00
Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_recurrent_compression_profile_20261021T063403Z_35e9d225`
Manifest SHA256: `cd66928a1d5e91b6a98ec2925cd0b9670b90d5d3f4ef30e3f1c67b89f0da542c`

All33 package hashes and bound references match. Diff against original profile confirms only profile160MiB/full16GiB resource constants changed in runtime.py and profile.py; scientific computations/thresholds remain byte-identical. Failure/report/accounting and approved storage-review hashes are correctly bound; original failure remains accounted22CPU seconds. Scratch output is owned and empty. The prospective storage revision remains accepted.

Two concrete submission blockers remain in the unchanged portfolio_contract.py:

1. Live experiment state is profile_retry_prepared, whereas validate_portfolio requires state exactly frozen.
2. New manifest still has task=profile. The guard rejects every prior same milestone/task, including failed or uncertain jobs. Failed24729850 already has task=profile. retry_of_job is metadata and is not read by this guard.

Register a unique explicit task such as profile_retry1 under the same milestone, preserve the old job and duplicate-task prohibition, explicitly map that task to the unchanged profile entrypoint and its profile storage/time behavior (including dependent builder admission), and restore frozen stage state under lock. Create a fresh immutable package and request exact review. Do not weaken the coordinator or erase/relabel the historical failed task. A local rejection would spend no allocation, but there is no reason to attempt a known-rejected submission.

No coordinator-compatible ACCEPT is issued for this snapshot. No numerical workload or scheduler operation was performed. Existing .60CPUh/global ceilings,120s1CPU4GiB retry request and all numerical safeguards remain unchanged.
