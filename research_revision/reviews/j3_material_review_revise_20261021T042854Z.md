# REVISE — J3 material implementation before freeze

UTC: 2026-10-21T04:28:54.818934+00:00. Source inspection only, no numerical workload. Exact hashes:

- PROTOCOL.md: `58d7f22955cff8ffa17b4344eadeec1a21b13533299554485ab3a732a4688775`
- core.py: `e12b7a78f2dd5a4b6a3571a6fbcc7496e0452672201e7f602d89616f5440440d`
- evaluate.py: `290f4d9a6664dab5eefbfec9ee6d34c6ea5500592efab9fc14c93c215a108cf0`
- audit.py: `9da722b428a25cb7b503d8deffec43ae12591f0c65fe423303e55b760b46aae1`
- runtime.py: `43d52875c8276b3f36e6fe7d219fd36b8479635fcfc93dbf2c7205b2ffdb340b`
- build.py: `2a2b1b920586cefe9c92bc3680d2508f470406755cf724e1d8a34dc37206124f`
- register.py: `f2a81866c6b47c4dc854a3a86529ee53734dbec1c2267e08d78a29f2af6996cc`

## Correctable findings

1. **Action/query cancellation.** Independent additive displacement kernels commute with circular translations. Over four steps the balanced code sums to zero for every identity, so coded and zero-action h4 transition/readout kernels are exactly equal (apart from arithmetic). At h1 identities1/3 both receive0. Therefore the currently observed query horizons do not exercise different cumulative action effects for that pair, despite distinct full code sequences. Preserve h4 explicitly as a null-action control, or prospectively add/replace a query horizon such as h2 before execution; h1/h2 cumulative signatures distinguish the intended identities. Record the fixed choice and verify its expected equality/inequality with a declared fixture. This is not a request to force favorable compression scores.

2. **Promised interface checks are incomplete.** checks() verifies kernel/sensor algebra and action sensitivity but does not execute the claimed deterministic repeatability, prefix causality or ignored-observation invariance fixture. Add a small fixed case: repeat identical filtering, change only ignored y during a gap and ensure retained posteriors unchanged, change only observations/actions after an origin and ensure its filtered posterior unchanged. Ensure actual future query plans remain separate from history. Keep a zero-count-versus-ignored distinction, already present.

3. **Audit completeness.** Explicitly validate producer top-level exact case count/independent blocks/distinct paths, arms/order, origins/horizons/training=false, by_n keys, expected NPZ identities/count, n metadata, positive finite timings, and recompute recorded array/geometry/logical product/topK storage plus max_contraction_excess. Current audit checks core numerical arrays and reductions but silently accepts incorrect resource/count metadata and extra NPZ files. Add nonnegative omitted mass/range checks with numerical tolerance and strict finite/unit checks before producer summary/write, not only in the subsequent audit.

4. **Failure localization.** Preserve small named progress events (normalization case, n/seed/condition/origin and current comparison maximum) before significant assertions, with bounded flushed output or JSONL. Prior project failures repeatedly lost their numerical cause behind combined assertions; this new reference need not repeat that avoidable omission. No extra research computation is needed for logging. Include progress in existing50MiB bound.

## Sound parts and scope

Tensor-axis transition matches the declared independent motion; the binomial occupancy sensor is normalized and explicitly differs from a discarded observation. Known initial IDs are legitimate causal inputs; simulator paths are used to generate data, not condition the filter beyond sensor/history. Shared uniform draws correctly pair conditions/masks, with16 independent seed blocks and48 physical motion paths. Product/topK reference compression and future TV contraction are meaningful optimistic classical controls, not deployed approximate filtering. Using the saved q for topK tie order after independent q replay is appropriate and transparently scopes numerical independence; it does not conceal different physical input information.

The proposed120+120 CPU seconds inside.10CPUh remains a reasonable bounded candidate for this small NumPy-only workload, subject to source corrections, a concrete operation/output bound and exact immutable package review. No result-selected reduction or automatic retry. A passed useful-target screen would justify examining structured approximation, not select an amplitude learner or establish advantage. No executable ACCEPT is issued here. Next action: resolve the four narrow findings, then freeze/review the corrected package.
