# Fourier belief candidate — mathematical ACCEPT, numerical design incomplete

UTC: 2026-10-20T18:25:18.249638+00:00
Source: `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/observation/FOURIER_BELIEF_CANDIDATE.md`
SHA256: `2b5a11dd5f67991b38497714632d7654f6e5f614f3908bfd1b356358089b27c0`

## Primary checks

Read [Dritschel–Rovnyak, author manuscript §1,p2](https://uva.theopenscholar.com/files/james-rovnyak/files/p71.pdf): the scalar nonnegative degree-m Laurent polynomial admits a same-degree analytic squared-modulus factor. Also reread the scope of [Pfaff–Kurz–Hanebeck,FUSION2015](https://isas.iar.kit.edu/pdf/Fusion15_Pfaff.pdf): finite square-root Fourier representations support recurrent circular filtering with truncation and multimodal likelihoods. These are substantive precedents, not evidence against a useful adaptation.

## Independently checked algebra

ACCEPT the density normalization, scalar factorization implication, action sign and averaged-channel statements. Integrating v†rho v removes off-diagonal terms and leaves trace(rho)=1. D(u)†v(theta)=v(theta−u), hence conjugation implements the claimed translation. Mixtures of those unitary conjugations are completely positive and trace preserving. Scalar spectral factorization plus the unit integral gives a normalized rank-one Gram representation of every static density in this declared degree family. Do not extrapolate to multivariate degree bounds or recurrent optimization.

One useful precision: under ONLY translation/noise plus exact passive Bayesian likelihood multiplication, the current angular density is a sufficient belief. Distinct Gram matrices with the same density cannot reveal a new classical future by retaining invisible entries under that contract. If a learned transition uses those entries to predict differently, it is a richer predictive-state model or an approximation algorithm, and must be evaluated as such; it is not automatically a more accurate physical angular belief. This does not eliminate possible optimization or recurrent approximation benefits.

## Decision and one concrete bridge

The proposed two-noise/two-gap circular benchmark does not yet identify what algorithm differs from the established square-root filter. Do not launch it merely to demonstrate multimodality/phase shifts. This is a missing executable hypothesis, not a family rejection or a requirement for new fundamental mathematics.

The most useful single bridge to specify next is **amortized positive Fourier compression**: a fixed small causal coefficient-space map replaces expensive per-step projection, with one declared coefficient budget and shared learned-or-known observation likelihood. Compare the SAME normalized amplitude architecture trained on state reconstruction versus future-outcome proper score, and the standard Fourier projection at that budget; retain a converged classical grid as an evaluation reference. Training future outcomes are supervision only; inference receives current owned belief, present observation and supplied action, never realized future actions/observations. Freeze coefficient gauge, normalization, work/memory, trajectory splits, action/gap extrapolation and numerical replay before fitting. This directly tests a learning/integration adaptation rather than rank expressiveness. J2d's failed inner-Adam recipe is not reopened: its sensitivity motivates a separately specified amortized update and a meaningful correctness gate.

A falsifier is no held-out predictive improvement at comparable retained memory/work, or gains explained by different sensor information or state capacity. No positive result, cost estimate, training authority or new submission follows from this design sketch. First finish V2 evidence; then decide whether the map and supervision can be frozen into a small realistic package within existing limits. V2 success alone does not establish the usefulness of this representation and is not a universal prerequisite for other independently valid directions.

No numerical computation performed. Next review: V2 state/result or a material executable design, parent-triggered.
