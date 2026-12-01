# J2c prospective tree-control protocol — ACCEPT for implementation

UTC: 2026-10-20T16:30:22.805574+00:00
Protocol: `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/tree_control/PROTOCOL.md`
SHA256: `96ab524b1c488e80266c25f9559d3a40a0d57767bc49416fb5413ec5d7a093f1`

This is the one prioritized explanatory control recommended in the16:27:38 addendum. The protocol preserves causal information, uses new trajectories, retains paired masks and TT/particle/product controls, and explicitly fits each tree to its OWN preprojection belief. Adaptive topology is a meaningful classical control strength, not oracle access. Its difference from fixed TT ordering and distinct capacity/storage are appropriately disclosed.

The projection identity is correct for positive p: the expected log tree density is minus the sum of univariate entropies plus the selected-edge mutual informations. Maximizing the latter minimizes forward KL for that input over the stated tree family. This does not optimize future-query error, recurrent filtering or runtime. The n12 counts23independent Bernoulli parameters/46stored probabilities plus12int16parents are correct. The n4 exhaustive fixture requires16labeled trees, equivalently4^(4-2), and a separate declared tree distribution is useful for exact recovery.

## Required implementation details at the next gate

- Verify every stored parent array has root0=-1, exactly n-1 legal distinct edges, no self edges/cycles and full connectivity. Validate each conditional row sums to1, marginals/edge-table orientation and positive normalization; parent indices need not be less than child indices.
- Reconstruct saved q from saved tables and compare it to the actual recurrent posterior, then replay the next update from that q. Do not merely audit a tree fitted to the oracle.
- Independent Prim should compare optimal weight with saved-tree weight, not require identical topology under ties. Enforce finite MI/weights before tolerance maxima; exact uniform/generic/tree fixtures and independently enumerated Prufer trees exercise tie and optimality behavior.
- Report raw negative numerical MI if any without changing the frozen no-clipping rule; normalization/support assertions remain separate. Count selection, table fitting and reconstruction time and topology bytes alongside dense workspace.
- Preserve all48cases,12trajectory differences per size/gap and3seed summaries. Temporal windows and paired masks are not extra independent samples. If root-minus-tree differences are negligible or mixed, describe that result; do not create a post-result success threshold.

The comparison can weaken a task-specific need for tensor factors if a compact tree performs as well, or identify residual non-tree dependencies if it does not. Neither outcome establishes family-level impossibility or superiority. The visual-integration paragraph properly separates this known-dynamics diagnostic from a trained world model and avoids assuming unresolved Wall semantics. A shared continuous causal simulator is also a valid future integration path; Wall repair should not become a universal prerequisite.

The180+180second one-CPU/8GiB plan (.10CPU-hour request, .15inclusive cap, zeroGPU) is plausible relative to J2b workload, with fewer cases and an added pairwise-marginal calculation. Exact runtime remains uncertain; retain165second guards,300MiB output bound, independent audit and protected closure budget. This design acceptance authorizes no submission by itself: exact source and immutable package review, live registration/budget and scheduler admission remain required. No numerical workload was executed in this review.

Next review: material implementation/exact package or correction, parent-triggered.
