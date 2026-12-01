# F2a continuous-observation interface — design review

UTC: 2026-10-20T15:50:15.374604+00:00

**ACCEPT the bounded interface-check rationale, with the clarifications below to be included before freezing. No executable is accepted yet.** No numerical computation or job was run by the reviewer.

## Mathematical assessment

For rho±=(I±r sigma_x)/2, r=.8, and equal-variance Gaussian means±d/2, the missing-output map preserves diagonals and multiplies each offdiagonal by g=exp(−d²/8). Thus after L missing emissions the trace distance is r*g^L. With the explicitly defined rotation R(theta)=[[cos(theta),−sin(theta)],[sin(theta),cos(theta)]], the difference of subsequent mixture weights has magnitude r*g^L*|sin(2theta)|. Consequently outcome-density TV is r*g^L*|sin(2theta)|*erf(d/(2sqrt(2))), and the absolute mean difference is r*g^L*|sin(2theta)|*d. The supplied theta=0,pi/4 special cases are correct. At d=0 the outcome laws agree even if the latent trace distance persists.

This is a real-valued two-state matrix fixture. Its three-coordinate Bloch representation is an ordinary exactly equivalent implementation. It tests the observation-to-state-update coupling and action conversion of retained information, not a specifically complex-arithmetic benefit.

## Why the fixture is useful, and what it cannot show

A scalar/independent quadrature audit of normalized conditional updates and missing-output integration can prevent a genuine integration error: treating unavailable output as identity dynamics or feeding back a predicted mean. The analytic answer being known is desirable for a correctness test. Its value is strongest if the verified update/normalization/overlap functions are reused in the later filtering implementation. A standalone plot of these known equations would not establish a new research contribution or empirical advantage.

No learned classical baseline is needed to validate this identity; exact Bloch/realification controls and the quadrature are adequate here. Subsequent predictive learning requires shared emission/history access and competent classical filters/recurrent controls. Successful F2a does not automatically justify fitting or imply that this instrument is suitable for a classical motion environment. Missing-emission backaction remains a declared statistical-model choice, not physical camera disturbance.

## Clarifications before protocol freeze

1. State the rotation matrix explicitly. Use |sin(2theta)| in the general derived formula, even though the selected grid specializes it to0 or1.
2. The rho± inputs are supplied valid states, not yet demonstrated to arise from two histories of one shared prior/model. At d=0 the instrument provides no distinguishing information, so equal histories/prior cannot generate this pair through it. This does not invalidate the operator fixture; avoid claiming learned/reachable history aliasing or a task-level memory separation from this example. A later causal generator must establish its own histories and access assumptions.
3. Specify whether the diagonal control dephases at initialization or only after each missing step. For the latter L=0 leaves the original state unchanged; an initial diagonal restriction is a separate control. Preserve distinct labels and do not pool them. Identity-on-missing is deliberately a different generative law, not a competitive proper marginalization baseline.
4. The absolute1e-8/1e-7 tolerances permit tiny predicted differences to round to zero, especially d=6,L=12. Report absolute error and analytic magnitude; do not infer relative accuracy of an exponentially small memory tail. No outcome-dependent tolerance widening or dropping cells. Conditional-update tests at the declared extreme z values must check finite positive densities before division and eigenvalue/trace bounds afterward.
5. Independently audit the full24(d,L,theta) grid for each declared state/control with exact keys/shapes, analytic bounds, normalization, moments and saved provenance. State whether the128-node Gauss–Hermite rule integrates under a standard-normal reference or transformed Hermite weight; this convention matters. The audit's analytic TV check is complementary to independent quadrature of normalization/overlap/moments, not an independent numerical TV integral.

## Scope and cost

One60-second producer plus one60-second audit on one CPU is .033333333 CPU core-hours, zero GPU, within the proposed .05 inclusive cap. No fresh asset or fitted dataset is required. Runtime remains an estimate until implemented and profiled in Slurm.45-second internal guards and failure preservation are appropriate. An exact code/package review, registration, preflight and reservations remain mandatory.

One prioritized next dependency after a passing fixture: freeze a conventional controlled switching-motion process with a declared shared continuous emission law and proper predictive score, then cost a learning comparison from measured throughput. Do not silently turn this successful identity check into proof of modeling advantage or reopen F12. Continuous integration and J2 compression remain separate questions.

Reviewed versions:

- PROTOCOL_DRAFT.md: `d139c43a5bae9c4e3da6a04651de2f7ed546afc8af821751670fd98b78eceead`
- RESEARCH_LOG.md: `9872489ae19dd3fd1a5193bf6b6db5380af1142a9202f39b0c343b7a8b60dcc8`

J2a producer24673574 is separately monitored by the parent; no new execution evidence was inspected here. Its next periodic review remains16:18:33UTC unless terminal evidence arrives sooner.
