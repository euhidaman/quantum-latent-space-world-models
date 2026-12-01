# REVISE

## Scope

Static review of the remaining D2 training, resource-profile and independent-audit implementation. No numerical execution, scheduler query, submission, source modification or ledger change was performed. This verdict does not revoke the earlier CPU construction-package acceptance; it does not admit profiling or training before the CPU numerical/task gate.

The latest source corrections were inspected, rather than attributing earlier findings to their new hashes. Nested original-checks provenance and end-of-work rehashing, intermediate CAL predictions, most canonical checkpoint fields, all-curve arithmetic, fixed-history replay, aggregate/simple/bootstrap reductions, cost-to-profile bindings, and actual sampled/H2D update timing are now present. Training writes its CAL selection lock before loading development splits. No future-observation selection leak was found in that path.

## Remaining material corrections

1. **Validate schemas before arithmetic and bind the complete recipe.** `audit.compare` computes `abs(a-b)` before checking shapes/finiteness; move those checks first, so malformed input cannot broadcast or abort without the intended diagnostic. Enforce exact dataset and prediction keys, dtypes, shapes/counts and allowed values before reference/reduction calls, including the final CAL/DEV and fixture arrays. Verify the exact 228 checkpoint filenames and corresponding CAL files; explicitly tie each record's arm/tag/seed to its canonical fit ID and final filenames. Update logs need exact keys/types, finite nonnegative losses and gradient norms. Current ID-set/length checks do not establish these correspondences by themselves.

2. **Verify seeded initial states, not just agreement between producer archives.** The new validator checks shapes/Adam moments and exact consumed NumPy RNG state, but step-zero tensors are compared only with another producer-written initial archive. Regenerate the four declared seeds and the two family initializations in a scoped audit initialization helper (without importing or invoking producer prediction/reduction), compare paired tensors and initial RNG schema/state, and validate the eight initial archives' complete keysets. Check optimizer step tensor dtype/finiteness and the remaining declared Adam flags/defaults. This is checkpoint validation, not a request to replay training trajectories.

3. **Pin all dependencies of the admitted workload.** `build.py` still requires equality with the predecessor for only model/data/independent/protocol. Bind the learning, metrics, checkpoint-validation, fit/profile and audit dependencies used for the measured admission and subsequent execution, allowing only an explicitly reviewed packaging/reporting delta. Otherwise the numerical model can remain unchanged while the measured workload or auditor changes after profile admission. Current nested `verified_target` work is a substantial correction and should be retained.

4. **Complete the measured admission and storage accounting.** Actual sampled update timing and truthful step-seven profile checkpoints are fixed. Remaining admission should explicitly cover the complete validation helper plus its durable comparison/checkpoint events, all CAL/DEV/fixture/reference prediction serialization, the full per-fit metric/reduction/selection/record/JSON work and both bootstraps, and projected output hashing. The current repeated `24*shared` sample performs one whole-array summary and one bootstrap together with repeated unrelated reference work; its incidental overestimate does not document coverage of the three-slice summaries and other omitted operations. A small shared routine or explicit measured/count-scaled component ledger is sufficient; no additional study arm or fit is requested. Add a concrete complete-output byte projection against the existing 1 GiB cap (228 checkpoints and CAL arrays, initial archives, final predictions, 104000 log rows and bounded metadata/audit files) before fitting. Include the new seeded-initial validation in the profile. Preserve the fixed resource ceilings and recipe.

5. **Report the cache and profile scope accurately.** `history_leaf_cache_bytes_batch1` explicitly counts only one leaf array. The protocol also promises complete scoped cache accounting: report tree level/prefix messages, outside environments and other retained leaf/channel/positive arrays with shapes, dtype, aliases/lifetime qualifications, alongside measured peak allocation. Do not label their sum as measured total workspace. Practical latency/memory currently come from the seven-update profile models; label these as identically measured architecture-profile proxies, not measurements of final trained checkpoints. This does not require silently adding post-training benchmarks or changing the frozen practical criterion.

These are bounded implementation/audit corrections, not a request for new scientific controls, optimization sweeps, or stronger outcome thresholds. Numerical feasibility and the prospective history-information gate remain untested.

## Interpretation and operational evidence

The added attribution paragraph in DESIGN_NOTE is appropriate: the tree/comb contrast isolates association within the selected channel family, while the classical comparisons do not establish that quantum constraints or complex numbers are necessary. Hierarchy, parameterization, normalization and optimization remain possible explanations. This qualification neither negates a useful adaptation nor supplies positive evidence.

The supplied supported-client receipt at 2026-10-21 15:10:50 UTC records both approved base partitions DOWN and an empty owned queue. It is timestamped evidence, not a perpetual scheduler-state claim. No D2 job or reservation is inferred from the blocked preflight. Preserve the blocked package and receipt; a later eligible attempt needs the established fresh-package/exact-review path. Current scientific work can proceed as static corrections only.

## Bound source hashes

- `learning.py`: `7135672e25f78d67e4f91f7ab90c6c71a4d0571de1a376f8da0bc1c62283b190`
- `metrics.py`: `1aa9aec2e558d316aef33e178aae18cce24c93a54cef910d0382b4aee8deca08`
- `profile_worker.py`: `e10dca459757d7b74e8dbb9c5903a3808ebb81607671c1583279acc800a99a3c`
- `profile_study.py`: `cb89f5b58c505c2888f355e34069ccbbb546a7f8ff7309ac4b004d919afe675c`
- `fit.py`: `f2c5f8b2c605882f3ac4a995ce228c0b3b16af6168c6dea08e8738d209aa3001`
- `audit.py`: `3e5bada7d0fc28900e4c93747c1c7bca7a5878e868b285c1bba9357344e89e9f`
- `checkpoint_validation.py`: `c231324e8ab30feda74cd24a083129b7db93253ca7f2a71bc99b06a0ceb5ccfd`
- `runtime.py`: `81185614cbaa0c37322170a8454da7b9b76c740948dc383a3ef968ff1b01792b`
- `build.py`: `a4ca2bce745671a70d8f678694e013ca08128224ab20490f9d3568544f281837`
- `PROTOCOL.md`: `09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d`
- `DESIGN_NOTE.md`: `653d78a093b7dc698f4ccb29d686e618da77e93af166b267aab9b7b734d1583c`
