# Current disposition —21October2026, after J9

The finite hidden-heading/identity reference is completed, independently audited and closed with negative frozen regime selection: joint information matters, classical K32 already meets the selected accuracy need. No tensor comparison or practical visual claim. Current research decision is research_revision/portfolio_v2/observation/POST_J9_DECISION.md; STATUS.md and pilot_budget.json give current jobs/budget. No jobs or reservations. Dated prospective entries below are preserved historical reasoning, not pending instructions or authorization barriers.

--- Historical contract / design follows ---

# Dynamic identity task: common likelihood and reference contract

21 October 2026. Prospective mathematical/interface design; no job or result. This resolves specific reference ambiguities in DYNAMIC_INTEGRATION_DECISION.md before any visual experiment is selected. It is a controlled integration dependency, not a natural-video benchmark or an attempted SOTA result.

## Physical state and causal information

For object i, let s_i=(x_i,y_i,v_i), with position on a small two-dimensional periodic grid and a discrete heading v_i. Initialization reveals identity and position; subsequent observations never include identity or velocity. The command u_i is a known turn indexed by the persistent actuator ID. Independent bounded heading perturbation is sampled, then heading and position advance. Fix a physical transition before data generation. No simulator identity, hidden heading, future frame or true posterior enters approximate inference.

The torus avoids unmodeled wall reflections but limits physical realism. Identical objects may coincide; a detector must not silently return distinguishable per-object labels at overlap. If exclusion or collision dynamics are later introduced, that is a new material model and must be reviewed; it cannot be added solely to make a classical filter fail.

## Sensor and image path

A fixed known occluder changes the per-position detection probability d(x,y). Each object independently produces either one point at its cell or no point. An observation is an *unordered count vector* y over cells, including multiplicity. Its likelihood is the coefficient

L_y(s_1,...,s_n) = [z^y] product_i ((1-d(pos_i)) + d(pos_i) z_{pos_i}).

The coefficient is a sum over detection assignments, not a product of independently labeled measurements. The sum over all possible y is exactly one. Missing an entire frame means likelihood one; observing zero detections means product_i(1-d(pos_i)). These must never be conflated.

A clean raster can encode each detected count in a non-overlapping cell marker with additive intensity; a fixed image parser recovers cell counts without identity. That image path tests serialization/causal integration only and is intentionally solved by a simple frontend. It does not justify DINO or show learned perception. A genuinely visual evaluation additionally needs a prospectively specified perception nuisance and empirically checked common likelihood; this controlled count contract must not be renamed such an evaluation.

At this stage the primary information path is observation history/counts → recurrent joint belief over position/heading/identity → known ID-indexed action update → joint future occupancy and identity-sensitive displacement queries. All methods receive the same initial information, images/counts, commands and sensor model. Count all retained past context as memory.

## Exact reference and strong classical controls

For small state space, enumerate the joint state and perform exact normalized Bayesian updates. A separately implemented association-hypothesis filter is also exact before truncation: each hypothesis has a weight and product of finite single-object categorical distributions; a transition updates each factor, and a count observation branches over compatible assignments/missed detections. This is finite categorical closure, not an unjustified Gaussian/Kalman claim. Coalescing only demonstrably equal components preserves probabilities; any approximate coalescing needs its own bound.

Bounded classical controls retain the largest-weight hypotheses with saved discarded probability; report local discarded mass and actual retained bytes. Include a joint particle method only if it answers a distinct cost question, with disclosed resampling and seed costs. Do not weaken this control to independent means.

Independent reference checks must cover exact normalization, summed likelihood one, missing-versus-zero distinction, overlap multiplicity, permutation-invariant detection ordering, known action dependence, hidden-heading persistence, and exact dense/hypothesis agreement on finite fixtures. Neither reference learns from protected tests. Any eventual evaluation groups correlated windows by independent physical trajectory.

## Scientific selection gate

Before a tensor method is integrated, measure whether this task has prediction-relevant association/heading ambiguity and whether a competent bounded classical hypothesis filter loses consequential information at a practical memory limit. Identity entropy alone is not enough if all declared future outcomes agree. Evaluate occupancy under common future commands and at least one identity-sensitive query; show a material difference from an independent-object or point-estimate approximation without treating that weak comparator as competitive evidence.

If commands quickly resolve all relevant ambiguity or a small classical hypothesis list is sufficient, retire this selected regime rather than fabricate complexity. If useful joint memory remains, the next protocol must specify the tensor/density update, classical information parity, retained-memory accounting and accuracy/cost objective. The choice of grid, trajectories, horizons, memory caps and stopping threshold remains to be frozen before numerical inspection; this note is not execution authorization by itself.

## What remains unresolved

This supplies a mathematically explicit causal observation/reference path. It does not supply a learned perception advantage, a new quantum-inspired mechanism, an efficient tensor update for arbitrary dynamics, or evidence that this task warrants integration. An image renderer by itself would add no scientific value. A later natural visual benchmark would require appropriate existing approved assets or an exact new asset request. No such download is selected here.
