# J2d prediction-directed refinement design — REVISE narrowly before freeze

UTC: 2026-10-20T16:54:20.418561+00:00
Protocol SHA256: `9fbaf5b1650ed1b056c71e1334dc7a6da22ea6b8e8bda4e6e2c9923f501ffcb4`

The core experiment is justified: one rank2 positive representation, paired generic versus prediction-directed refinement, fresh trajectories, competent tree/root4 context and held-out outcome-pair evaluation. It advances an approximation algorithm instead of adding another control family. The fixed meaningful-effect criterion and all-three-seed direction requirement are prospective exploratory gates, not retrospective changes to J2a/J2b/J2c. They do not confer statistical or visual-world-model significance.

## Mathematical/design checks

For normalized p and nonzero amplitude a, the stated squared Hellinger objective is correct. Positive scoring mixture makes categorical query KL finite. Backward propagation of the known stochastic dynamics produces legitimate linear query operators; it uses no future observation. Two independent probe plans, seven adjacent pairs and two horizons give28optimization queries. The21nonadjacent outcome pairs are correctly excluded from Q. Actual forecast plans are not supplied to refinement. Each arm's target comes from its own prior, so this tests recurrent algorithms with equal information, not identical inputs after their trajectories diverge.

The coefficient .05,lr.03,32steps and own-objective best-candidate retention are an explicit recipe, not optimized fairness over all objectives. Retaining initialization prevents deterioration of each LOCAL own objective, not of downstream evaluation or the alternative objective. Report both curves and all states; do not infer held-out benefit from the local retention rule.

## Required precision before freeze

1. Define Hellinger differentiation at zero amplitude entries (the chosen abs subgradient), reject zero/nonfinite global amplitude norm, and state any normalization/clamping convention. Do not silently alter the mathematical objective during implementation. Nondegenerate finite-difference fixtures do not cover this boundary.
2. Independent Adam replay must start from the exact saved initial core gauge and reset moments as declared for each local projection. A different TT gauge can represent the same density yet yield a different Euclidean-gradient/Adam trajectory. Independently verify initial TT-SVD reconstruction/canonicality or equivalent approximation checks, then replay from the saved cores. Comparing final densities/objectives instead of demanding arbitrary alternative-gauge core identity is appropriate.
3. Probe and actual plans are independent random draws, not guaranteed unequal by value. State this distinction; occasional coincident plans are not information leakage. Outcome-pair sets are genuinely disjoint. Do not claim generalization to a new action distribution.
4. Generic H²+0Q intentionally computes otherwise unnecessary query graphs to control work. Disclose that it is an equal-work experimental comparator, not the most efficient Hellinger-only implementation. Actual timings remain required because different gradient values/best-step operations may still change execution.
5. The feasibility profile must cover expensive independent-audit Adam replay/contraction and output serialization, with margins, as well as producer batched iterations.1536batched iterations is not1536individual case updates:24cases participate, and work for both arms and all32steps must be counted. The .20CPU-hour requested total leaves no guaranteed retry allowance if every request is fully consumed.

## Scope and next gate

No change to the central hypothesis, arms or criterion is requested. Keep Hellinger/full-state risks, held-out errors, tree accuracy and construction/optimization costs visible. An improvement over generic refinement can still be noncompetitive with the tree or unrefined root. Known observable-aware principles constrain attribution but do not veto useful causal adaptation. Tensor-native execution or learned shared-model integration remains a later dependency if this recipe earns further work.

REVISE only the above numerical/information/work definitions before freezing. Then inspect material source and exact CPU-check package before submission; the separate profile gate must establish producer/audit feasibility. No job, numerical workload, code, result or budget mutation was performed by this reviewer. Next review: corrected protocol/source or exact checks package, parent-triggered.
