# Independent training postrun-verifier review

UTC: 2026-10-20T04:09:15.475328+00:00

Verdict: **REVISE the supporting verifier before using it as the completion/follow-up gate.** Active training package ACCEPT is unchanged. No model execution or scientific endpoint change is requested.

Reviewed `core_train_v1/verify_results.py` SHA256 `b8cb4ce5e60224c7bbe1b0dc97afd0d58e8e8483f228665a8dfd5cf4a2f0b474`. I read the whole standard-library script; no result has been run through it by this reviewer.

The script correctly checks source hashes, terminal accounted success, six arm/seed identities,500recorded update indices, reported causal/reload checks, reported tensor hashes and paired parameter digests. Mean-of-trajectory summary matches the frozen descriptive aggregation. However, several completeness checks are currently vacuous or trust derived fields without checking their underlying saved record:

- Require exactly13tensor artifact names: sanitized_data.pt plus initial/final checkpoints for2arms x3seeds. Reject duplicates/missing/unexpected paths, including symlinks or wrong owned root. An empty created_files list currently passes.
- Require exactly the3configured seed keys in batch_streams,500x4indices each, no repeated index within a batch, all train-only. An empty streams dictionary currently passes. Compare data_audit ordered rows/status/manifest hash to the pinned12/4split and starts.
- Bind ledger run_directory and allocation receipt job_id/manifest_sha256 to this run and report, rather than accepting any passed allocation receipt or same-request job.
- Require exact5metric groups: initial_recorded/final_recorded with48windows and16trajectories, plus physical_zero/time_reversed/static with12validation windows and4trajectories. Require exact metadata, horizon length3 and finite nonnegative error values. Recompute each trajectory/horizon/overall mean from per-window values with a stated small floating-point consistency tolerance; do not merely trust metrics.per_trajectory. This is arithmetic integrity, not a performance-selection threshold.
- Add verifier source hash and hashes of copied compact data/stream/metrics evidence to the verification receipt. Preserve exclusive new-file behavior. Check all prerequisites before copying so failed verification is readily recoverable without overwriting archives.

No checkpoint/model inference is necessary for these checks. The saved tensors still need separate output inspection or a clearly labeled reliance on immutable runtime assertions; this JSON verifier must not claim to recompute predictions or gradients. Keep its scope explicit.

The one scientific hypothesis remains the accepted action-conditioned core comparison; no follow-up is selected until first results pass review. Next review: corrected verifier delta, then prompt job result/state review; active-job deadline remains04:37:47UTC.
