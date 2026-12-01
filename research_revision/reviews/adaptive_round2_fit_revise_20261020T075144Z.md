# Round2 exact fit package — REVISE numerical checks and storage guard

UTC: 2026-10-20T07:51:44.605771+00:00

Manifest `499c94c51446d5bbcb0f9318a29fe6037b1c9f9ec36077ca7a0d4882cbef3e5a` at `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r2_fit_20261020T075008Z_dd9ea1cc`; all15 source hashes match,13 pinned existing assets, approved2CPU/16GiB/180second request. The registered Round2/head/Round1 prerequisite structure and .30CPUh cap are consistent with authorization. No model or numerical computation was run by reviewer.

The anchored kernel construction,9/108target pairs,10/120frame dedup, training-only bandwidth,lambda.001 convention, Cholesky residual and shared frozen proprio controls match the accepted design. Independent audit reconstructs incidence and frame Gram with a distinct distance expression and checks the solve/query/metrics. No conceptual blocker in the experiment.

Required before fit submission:

1. Strict blind equality currently compares a12development-row render to a slice of a48-row render. Each render is one GEMM with a different output row dimension (36versus144 horizon rows). BLAS shape-dependent arithmetic can break bit equality for identical inputs, which would be a spurious semantic-invariance failure. Use a fixed window batch size for all rendering (for example3windows), or compare same-shaped development rerenders exactly and use frozen FP64 tolerance for slice parity. Fixed batching preserves the existing strict criterion and avoids another numerically fragile gate.
2. The claimed3GiB hard storage cap is checked only after all16files are written. Bound cumulative estimated storage before each save and check actual cumulative bytes after each save, preserving any failure artifacts. Account for serialized storage behind tensor views, not merely displayed tensor numel, or explicitly save contiguous owned tensors. This is a recoverability/write-budget check, not a scientific endpoint.
3. In the future independent audit, duplicate-state feature variance dictionaries are compared with exact Python equality despite2-thread producer versus1-thread audit reductions. Require exact frame IDs/grouping, but numerical variance comparisons at the declared arithmetic tolerance; exact scalar equality is not the intended mathematical invariant.

Before the separately gated audit, also ensure its exact artifact/arm/seed set, finite values, and FP32 diagnostic semantics are verified. Its current check validates saved FP32 metrics/drift but does not independently reproduce the FP32 rendering; describe that limit or implement a frozen independent FP32 replay without changing primary FP64 criteria.

One hypothesis remains the fixed anchored readout repair. No new kernel/loss/seed/data choice is requested. Freeze a new snapshot after these corrections; earlier package stays preserved/unsubmitted. Next review: corrected exact package before submission.
