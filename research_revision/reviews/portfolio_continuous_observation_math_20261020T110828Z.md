# Continuous-observation interface: independent mathematical review

UTC: 2026-10-20T11:08:28.361836+00:00
Verdict: **ACCEPT mathematical construction with the explicit restrictions below.** No implementation or experiment is accepted.

Inspected CONTINUOUS_OBSERVATION_DESIGN.md SHA256 `5ca8daba5fbf6b57f71e69d87eef44a56bf761c25152de722ea32af8c70a5b0f`. No model or numerical experiment executed.

## Verified derivations

For normalized component densities f_i and fixed context, M(z)=diag(sqrt(f_i(z))) satisfies integral M†M=I. Consequently J_z is completely positive, its trace gives the ordinary mixture density sum_i rho_ii f_i, and normalization on a positive-likelihood outcome preserves PSD/trace1. Action composition with a complete channel has Kraus densities M(z)K_(a,k) and integrated completeness sum_k K†IK=I. The density is with respect to the specified feature-coordinate measure; it is not an image-space likelihood or physical-state calibration claim.

Integrating J_z entrywise gives G_ij rho_ij with G_ij=<sqrt(f_i),sqrt(f_j)>. These unit-norm L2 functions produce a PSD Gram matrix with unit diagonal; its Schur map is CP and trace-preserving. The Gaussian Bhattacharyya coefficient shown is correct, including the determinant prefactor, mean covariance S=(Sigma_i+Sigma_j)/2, exponent−deltaᵀS^(-1)delta/8, and equal-covariance reduction. Identical densities yield G=all-ones and identity marginal channel. Separated components suppress offdiagonal memory. This is a modeling coupling between emission separation and memory retention, not a claim of physical camera backaction.

Diagonal Gaussian cost O(dD), congruence O(d²), overlap O(d²D), and dense action O(r d³) are consistent. Reuse of G requires unchanged decoder/context; learned parameters changing at each training step require recomputation. Positive variance floors and log-domain calculations must be selected prospectively; no hidden likelihood epsilon or PSD projection is justified. Context memory and feature-dimensional modeling assumptions are correctly identified.

## Restrictions to make explicit before implementation

1. Context c must be measurable from **pre-observation** available history and fixed while integrating over z. Choosing c from the current target z generally invalidates integral f_i(z;c(z))dz=1 even if every fixed-c density is normalized. Conditioning on past images is allowed only with its memory/information access shared and counted.
2. Observation likelihoods do not uniquely specify a state-update instrument. For any outcome-dependent unitary U(z), U(z)M(z) has the same effect M†M and immediate density, but generally a different posterior and marginalized channel. The positive diagonal square-root choice is a specific structural assumption. Its Gaussian overlap/dephasing relation follows from that choice, not from the component likelihoods alone.
3. With fixed open-loop actions and a generated-but-unobserved emission, propagate rho_next=G⊙Phi_a(rho). Substituting a predicted mean feature into the normalized observed update is generally not exact marginalization. A future protocol must state which predictive statistic is evaluated and preserve that distinction.
4. A classical same-emission HMM comparison needs a sufficiently capable state space and fair retention/initialization, not merely the same component count. Any dephasing ablation changes representational capacity and cannot alone isolate complex arithmetic. Exact realification remains an equivalence check.

## Primary-source check and claims

Independently read Jacobs and Steck's author PDF, *A straightforward introduction to continuous quantum measurement*, Contemporary Physics47(5),279–303, DOI10.1080/00107510601101934: §3 Eqs17–19 establishes normalized generalized measurement/update and §4 Eqs22–24 gives a Gaussian-weighted continuum instrument and trace density ([author paper](https://steck.us/papers/straightforward.pdf)). The finite component-mixture/overlap construction here is a derived application, not the paper's continuous-time stochastic limit. No first-continuous-HQMM or quantum advantage claim is supported.

## Next action and cadence

Keep F4's unchanged classical-duration diagnostic as the sole prioritized execution. This derivation resolves a potential visual-interface normalization dependency; it does not justify an unrelated likelihood campaign. Any later visual study needs frozen data/splits, ambiguity question, decoder/history access, capable controls and a separately reviewed costed package.

Latest parent report around11:07UTC has F4 job24655284 pendingPriority, changed uncertain estimated start14:20UTC; no result or allocation inferred. No new scheduler query made in this mathematical review. Existing reservation remains. Next execution review due11:31:48UTC or prompt substantive state/failure/result change; this design review does not defer that deadline.
