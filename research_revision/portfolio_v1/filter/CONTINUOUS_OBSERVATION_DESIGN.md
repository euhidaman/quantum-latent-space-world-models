# A valid continuous-observation interface for direction F

Status: mathematical design, not implemented, fitted or selected for a run. Independent mathematical review [accepted](../../reviews/portfolio_continuous_observation_revision_accept_20261020T110841Z.md). This connects the symbolic filter to frozen visual features without treating an arbitrary feature-conditioned matrix as a normalized measurement. The construction is an application of established generalized measurement mathematics; novelty is not claimed.

## Observation space and complete instrument

Let z in R^D be a fixed, explicitly defined feature transform of an image from the approved frozen encoder. All arms use exactly the same transform and train-only normalization. Its probability density is with respect to Lebesgue measure in these D coordinates, not a density over raw images or a calibrated physical-state distribution.

Choose d normalized component densities f_i(z;c), for example diagonal Gaussians with positive variances, and set M(z;c)=diag(sqrt(f_1),...,sqrt(f_d)). Context c must be fixed conditional on PRE-observation history and supplied actions; begin with no extra context for mathematical analysis. Choosing c=c(z) from the current target generally destroys the integral-normalization argument. For every fixed c, integral M(z;c)^† M(z;c) dz = I because each f_i integrates to one. Therefore J_z(rho)=M(z)rho M(z)^† is a completely positive instrument density. Its outcome density is

p(z|rho)=tr J_z(rho)=sum_i rho_ii f_i(z),

and the observed update is rho_z=J_z(rho)/p(z|rho). Positivity and normalization follow for positive likelihood. With an action channel Phi_a, the full step is J_z(Phi_a(rho)). Its Kraus density can be written M(z)K_(a,k), whose integrated completeness follows from both component completeness relations. No target or future image is used to choose Phi_a or the pre-observation distribution.

The likelihood alone does not uniquely determine the instrument: replacing M(z) by U(z)M(z), for a unitary U(z), preserves M†M and the immediate density but changes the posterior and missing-output channel. Choosing the positive diagonal square-root instrument is an explicit modeling restriction, not backaction identified from feature densities.

The immediate likelihood is an ordinary mixture. Any difference from a classical mixture/filter must enter through transition and retained offdiagonal memory, not through newly invented observation probabilities. A classical Gaussian-emission HMM using the same component densities is mandatory context; a strong recurrent mixture-density predictor is another ordinary explanation.

## Missing observations require marginalization

For an outcome generated but unavailable to the predictor, the update is integral J_z(rho) dz = G elementwise-multiplied by rho, where

G_ij = integral sqrt(f_i(z) f_j(z)) dz.

G is the Gram matrix of the unit L2 functions sqrt(f_i), hence PSD with diagonal1. Its Schur map is completely positive and trace preserving. Open-loop rollout applies G elementwise-multiplied by Phi_a(rho). Feeding back the predicted mean feature generally does not equal marginalizing unobserved outcomes.

This generally is NOT the identity: missing the measurement result does not mean deleting the corresponding generative step. One must distinguish a latent generative emission whose output is hidden from a different intervention in which emission is disabled. Observation availability should not silently change the modeled environment law. In a classical latent-state world this is a statistical model construction, not a claim that a camera causes quantum backaction.

For Gaussian components N(mu_i,Sigma_i) with positive definite covariances, let S_ij=(Sigma_i+Sigma_j)/2. Completing the square yields

G_ij = |Sigma_i|^(1/4) |Sigma_j|^(1/4) / |S_ij|^(1/2) * exp[-(mu_i-mu_j)^T S_ij^(-1) (mu_i-mu_j)/8].

For a shared diagonal covariance Sigma this reduces to exp[-||mu_i-mu_j||_(Sigma^-1)^2/8]. Thus both observed updates and exact missing-observation integration are tractable without enumerating future images. If all components coincide, G is the all-ones matrix and the emission carries no state information or disturbance. If their overlaps are small, missing emissions suppress offdiagonal memory. This creates an important coupling between decoder separability and retained coherence; a stronger decoder is not automatically a cleaner mechanism test.

## Cost, stability and restrictions

With diagonal covariance, likelihood evaluation costs O(dD), observed congruence O(d²), and pairwise Gaussian overlaps O(d²D); if the decoder parameters/context are fixed, overlap calculation is reusable across time. Dense action channels add O(r d³), with O(r d²) operator storage per discrete action. Density storage remains O(d²), and decoder/feature/context storage must also be counted. Full covariance changes these costs substantially and is not proposed here.

Log-domain likelihoods and a prospectively fixed positive variance floor are necessary for stable fitting. Gaussian-mixture likelihood can otherwise become unbounded by variance collapse. Numerical underflow, Cholesky failure or PSD drift must be diagnosed rather than hidden with an unreported projection or denominator epsilon. No variance floor or feature dimension is selected from development results in this note.

The observation basis fixes a preferred coordinate system. Arbitrary simultaneous basis changes preserve the general instrument model, but need not remain inside this diagonal-emission parameterization. Component permutations remain a symmetry; state and decoder parameters are not generically identifiable from outputs. Dephasing in this basis removes state coordinates and changes the model's effective capacity. It is not a pure isolated test of complex arithmetic. Exact realification remains an equivalence check.

If the visual decoder conditions on the first frame or retained history, that context is additional persistent memory. It must be shared across controls and counted; F5's density-only dimension obstruction cannot simply be transferred to such a larger system. High-dimensional deterministic encoder features may have a singular or highly structured distribution; an ambient Gaussian likelihood is a modeling assumption, not automatically a faithful uncertainty model. Learned low-dimensional projections also change retained information and require matched controls.

## Falsifiable use and next gate

A possible mechanism is efficient, internally consistent integration of missing observations while preserving useful state information. Classical HMMs have the same exact marginalization property, so this alone is not quantum novelty. Any practical advantage must survive their information/capacity/initialization controls and a strong recurrent alternative. Required checks before a prospective run include analytic versus quadrature normalization/overlap on low-dimensional fixtures, PSD/trace, masked-outcome invariance, causal rollout, exact realification, log-density stability and shared decoder parity. Finite feature prediction and sensor calibration do not establish planning success.

First complete F4 and resolve the competent-classical dependency. Then choose whether this continuous interface answers an actual remaining question; do not implement an unrelated toy likelihood campaign just because it is tractable. A visual experiment needs a concrete dataset/split, meaningful ambiguity, decoder, resource cap and separate exact-package review. No new assets or compute are requested here.

## Primary context

Jacobs and Steck, *A straightforward introduction to continuous quantum measurement*, Contemporary Physics47(5),279–303, DOI10.1080/00107510601101934, author PDF https://steck.us/papers/straightforward.pdf, §3 and§4 Eq22–24: Gaussian-weighted generalized measurement and trace density. Our finite-dimensional component-density construction and overlap algebra above are derived applications, not the stochastic differential-equation limit analyzed there. HSE-HQMM/quantum graphical models (NeurIPS2018) already address continuous observations; a Gaussian interface cannot be advertised as the first continuous HQMM. Full novelty/empirical benefit remain unresolved.
