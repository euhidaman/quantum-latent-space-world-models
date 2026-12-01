# Predictive semantics ACCEPT; V2 visual protocol REVISE narrowly

UTC: 2026-10-20T17:53:57.552058+00:00

## Observation semantics — ACCEPT

The diagonal embedding with K_ij=sqrt(T_ij)|i><j| has sumK†K=I for column-stochastic T and produces diag(Tq). A permutation-mixture alternative is restricted to doubly stochastic T, as stated. Diagonal normalized emissions implement classical Bayes on the diagonal, and their marginalized emission channel leaves every diagonal unchanged. If every later transition's output diagonal depends only on its input diagonal, induction gives the same future observable law for states sharing that diagonal. This distinguishes a preserved classical observable subalgebra from identity on the full matrix algebra without contradiction.

A generic normalized latent instrument can instead factor a classical sequence law without positing physical camera backaction. Coherence-to-output conversion is a property of that predictive representation. Such a representation still must marginalize generated/unobserved outcomes using its channel; a separately defined availability-conditioned discriminative predictor has a different contract. The note properly retains exogenous/state-dependent missingness distinctions and does not turn the special diagonal construction into a general no-usefulness theorem. No numerical fixture is needed to restate this algebra.

## Visual protocol — one required precision correction

Specify state/action/gain dtypes before freezing. The declared |g−2|<=1e-9 check is much tighter than rounding that can arise if official x+2a transitions are executed in FP32. This could produce a false physics failure. A straightforward prospective choice is FP64 generated states/actions/labels and gain fit, with explicit renderer conversion/precision; keep the official method bodies unchanged. Alternatively justify an explicitly specified arithmetic convention and tolerance before results. Do not decide this after observing the gate.

Otherwise the proposed data/information contract is sound for a bounded common-interface check. I inspected the four pinned DotWall methods directly: _generate_transition implements location+2*action; meshgrid(indexing='xy') supports column-x/row-y; RGB construction is channel-first uint8; the Gaussian dot is normalized by its own image maximum. The adapter must preserve those details. Initial support plus maximal eight-step displacement stays separated from walls, so no outcome-dependent rejection is needed. This is a new free-motion diagnostic, not an exported-data repair or full-environment reproduction.

The fixed432training-frame ridge formulation is a coherent dual linear solve with training-only centering/scaling. Complete spatial features and pooling differ in information and capacity, correctly disclosed. Calibration is diagnostic only. Rollouts initialize exclusively from development image0, share the training-fitted gain and use no future images. Per-trajectory, seed-block and own-initialization-persistence comparisons distinguish observation error from the simple displacement path. None establishes learned uncertainty or planning.

The stated resource plan is a prospective ceiling, not measured feasibility. Source implementation must verify actual method globals/dependencies, FP64 solves and source/frame alignment, local checkpoint/preprocessing guards and sufficient CPU/GPU profile margins before submission. Executable acceptance remains separate, after J2d validity disposition. No numerical work, jobs or assets were executed/downloaded by this reviewer.

Next action: settle the dtype convention and inspect J2d diagnostic evidence; no additional scientific experiment is selected by this review.

## Bound inspected hashes

- `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/observation/PREDICTIVE_STATE_SEMANTICS.md`: `e583f9dab62e6e9a58f4d82c584d251cd38aa23d54f89be9417e2d611a545034`
- `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/visual_interface/PROTOCOL.md`: `aca021f5558ce8e5b5a6a26cbdd93fbd421ee432779db95bc50398ba22bb4890`
- `/home/euhid/qiwm_nibi/research_revision/sources/jepa-wms-13cf1d9c7e476f53c17714d2e0f1dc239a883ce0/evals/simu_env_planning/envs/wall_env/envs/wall.py`: `b7e1ae48a5d3c63497605d4dd7ed63f1f19dcbdbb44574d227b9e268a39ba463`
