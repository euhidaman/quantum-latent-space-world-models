# Parameterization geometry — ACCEPT, with idealized-Adam clarification

UTC: 2026-10-20T12:14:30.218364+00:00

Note SHA256: `fb15feb0e8bccaedbfd7c25e277978c417f48cae51720421882efb11b1dc877c`.
Inspected models.py SHA256: `8db9eb1cb8992bc0f9f124050c8e6123ec6fbed75d98dff72c271617f1d438bd`.

For full-column-rank W, the actual solve implements Q=W L^(-dagger), L L^dagger=W^dagger W. Positive-diagonal Cholesky uniqueness gives L(cW)=|c|L(W) for any nonzero scalar c. Therefore Q(cW)=(c/|c|)Q(W), and the common phase cancels in every Kraus congruence. Separate action blocks may have separate such scalings. The claimed raw-amplitude invariance for a fixed sampled direction is correct; it does not equate independent random draws or all parameterizations.

For a differentiable real loss depending only on the instrument, apply the chain rule to F(cX)=F(X): c grad F(cW)=grad F(W) for c>0. Differentiating along the positive radial path yields Re tr[(grad F)^dagger W]=0. These statements use the real Euclidean inner product on complex coordinates and assume a well-defined differentiable loss, including away from singular normalization/zero likelihood. They do not predict finite-precision residual sizes without a test.

The classical implementation softmaxes over joint outcome/next-state entries separately for each action and input column. Adding a common offset along such a column is invariant; multiplying its logits generally changes probabilities and mixing. Thus raw initialization variances and identical learning-rate labels do not establish matched dynamics or optimization geometry.

The idealized Adam scaling argument is correct when both moment histories scale as m/c and v/c^2, bias corrections/time indices agree, and normalized coordinate updates are defined. Explicitly qualify epsilon=0 with nonzero second-moment denominators (or a specified zero-gradient convention): a zero coordinate otherwise gives0/0. Learning rate c times larger is necessary for the corresponding rescaled raw trajectory in that idealization. Actual epsilon, global clipping and differently scaled blocks/moments invalidate an unqualified equivalence for the current loop. The note already preserves these practical limits. This minor denominator qualification does not alter the confound or require numerical execution.

Accept as a prospective derived confound, not a measured causal explanation, a training recommendation or a novel theorem. F4 isolates additional duration and cannot by itself exclude these geometry differences. Reporting scales, effective memory, gradients/clipping and tuning effort is appropriate; no exhaustive fairness or quantum-specific inference follows.

No new experiment is proposed. Preserve F4 and await its reviewed result before selecting another diagnostic. No job, model execution, source/result/ledger change or scheduler query was performed for this review. Next F4 periodic review remains12:27:06UTC or earlier state change.
