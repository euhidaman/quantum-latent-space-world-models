# Candidate: controlled positive rounding in an owned joint belief

21October2026. Prospective mathematical/design work during J6review. Not a frozen protocol, submitted job, selected rank or empirical claim. Conditional on J6verified cost and independent review. F3/F4/J4 remain closed; this separate direction does not reopen or seek to retroactively pass their failed criteria.

## Distinct question

Can a bounded positive tensor state retain useful multi-object correlations through repeated action/observation updates at a practical cost, compared with a positive classical mixture carrying the same information? J4 only projected exact snapshots; J5established exact recurrence; J6may remove irrelevant auxiliary labels. None establishes useful bounded recurrent approximation. This question concerns a constructive inference algorithm, not learned world dynamics or intrinsically quantum expressive superiority.

The state is a real purification X(x,alpha) represented by a tensor chain; q(x)=sum_alpha X(x,alpha)^2 / ||X||_F^2. All supplied actions and sensor laws remain shared and causal. The algorithm would perform exact local action/count update, exact per-x auxiliary reduction, canonical bond rounding, normalize, then exact auxiliary reduction again. The choice of auxiliary gauge can change the subsequent approximate result; this is an explicit algorithmic choice, not an irrelevant full-density gauge. No hidden posterior reset or future observation.

## Conservative per-round validity derivation

Combine each physical index x and local auxiliary alpha into one site index. A left QR sweep makes prefix maps isometric. A right-to-left SVD sweep keeps a prespecified number of singular vectors on each bond. At a cut, with the surrounding canonical maps isometric, the Frobenius norm of the removed singular values equals the norm of that local change in the global purification tensor. No inverse singular value is required. Zero state is a failure, not a normalized output.

Let d_i be the removed Frobenius norm at each sequential cut of this unnormalized sweep, and X the normalized input factor. Triangle inequality gives the conservative bound ||X-Y||_F <= sum_i d_i. This avoids relying on a stronger discarded-weight orthogonality identity. Set Z=Y/||Y||_F. Then ||X-Z||_F <= 2||X-Y||_F, since |1-||Y|||| <= ||X-Y||. For real factors, Cauchy–Schwarz gives TV(X^2,Z^2) <= ||X-Z||_F because both have unit norm. Marginalizing auxiliary indices cannot increase TV. Hence TV(q_X,q_Z) <= min(1,2 sum_i d_i). This is a conservative exact-arithmetic local bound for this sweep, not a useful bound if it saturates; numerical evaluation needs the residual qualifications below.

Exact per-x Gram refactorization before/after rounding preserves q but changes X, so only compare each rounding to its own input factor. Do not apply a full-density trace-distance theorem across this refactorization. A later stochastic transition contracts TV; conditioning on a rare observation can amplify it. Neither adding local TV bounds naively across all conditioned updates nor reporting a one-step certificate proves long-horizon filtering stability.

## Essential classical comparisons and limitations

Positive mixtures of product laws admit exact local actions and exact count-observation branch expansion, followed by deterministic coalescing and top-weight pruning. The omitted branch mass bounds single-step TV, but not unqualified accumulated conditioned error. See ../joint_instrument/POSITIVE_CLASSICAL_CONTROL.md. An exact classical reference remains the floor and must include its actual small-n memory/runtime; no useful practicality claim if it is cheaper and more accurate in the tested regime.

Mixtures and general tensor chains differ beyond positivity. A purified-chain versus mixture advantage would only support that disclosed algorithm/resource comparison. Dense-clipped directTT snapshot accuracy may supply context but cannot be reported as a compact positive causal control. A strongest positive classical structured approximation still needs justification before any quantum-specific mechanism claim. Equal parameter counts alone are insufficient.

## Prospective decision value and world-model path

A bounded check should retain original task conditions and independent trajectory grouping, measure accumulated forecast/state error and all update/storage costs, and include enough object counts/history lengths to exercise correlation and growth. Do not optimize only on favorable count records or change forecast metrics after results. If exact classical filtering remains inexpensive, this is an algorithmic mechanism check, not a replacement recommendation.

Visual integration would require genuinely ambiguous identity/location observations whose common likelihood cannot already be recovered by the centroid/count frontend. The current controlled sensor is useful for isolating inference, but rendering it adds no perception contribution. Before a visual fit, specify the detector/likelihood, task ambiguity, common classical filters and predictive outcome; count retained images/features. No new data or model is selected here.

Next: independently verify this derivation and decide after J6whether the expected information gain warrants a small recurrent comparison. No automatic rank sweep or scaling follows exact correctness.

## Relation to the earlier compression audit

../../COMPRESSION_BOUND_AUDIT.md already documented the canonical-environment requirement and the version-specific Werner1412.5746v2 constant issue. The conservative derivation above uses elementary norm inequalities, does not rely on that disputed constant and does not assert a correction to a published version. Reusing an established rounding construction is allowed as an adaptation; its scientific value would have to come from a useful causal algorithm or a rigorous empirical finding, not from renaming SVD.

## Independent mathematical review054410UTC

The exact-arithmetic conservative bound is accepted under canonical maps and no intermediate rescaling. A floating-point implementation must report QR isometry, SVD reconstruction and normalization residuals. The evaluated2sum discarded-norm expression is an estimated theoretical bound, not a formally certified numerical enclosure unless roundoff terms are included. A prospective correctness check must verify actual dense small-case TV against it with a separately declared numerical tolerance; no post-hoc enlargement. See ../../reviews/recurrent_rounding_math_review_20261021T054410Z.md. No executable protocol is accepted by this note.
