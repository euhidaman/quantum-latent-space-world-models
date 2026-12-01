# From oracle compression to a causal recurrent belief: a concrete cost boundary

21 October2026. Derived here for the declared J3 classical process, not a new quantum theorem. No new experiment or implementation is selected by this note. J4 only probes constructive snapshot compression; it does not exercise the recurrent operations below.

## Common causal filter

For known action u and observed count y, q_minus(x')=sum_x T_u(x'|x)q(x), and q_plus(x')=L_y(x')q_minus(x')/Z_y. When a sensor frame is discarded, omit the likelihood update but still apply dynamics. The actual J3 sensor alphabet is normalized; no observed-count zero may be confused with a missing frame. A recurrent approximation must own its prior state rather than repeatedly receive exact q from the reference.

## Direct-probability tensor update

Because the transition factorizes over identities, T_u(x'|x)=product_i T_(u_i)(x'_i|x_i), a probability TT with cores G_i updates by G'_i(x'_i)=sum_(x_i)T_(u_i)(x'_i|x_i)G_i(x_i). This exact prediction leaves TT bond dimensions unchanged, costs O(sum_i 6² r_(i-1)r_i), and uses only declared action/state. This is a strong classical advantage for this process and must not be hidden by a weak dense baseline.

The count likelihood is not generally identity-factorized: detections depend on aggregate occupancy. It can be represented by a finite-state count automaton across identity sites, accumulating the six partial occupancy counts and assigning L_y(c) at the end. There are choose(k+5,5) possible partial count vectors at site k. Pointwise product with a probability TT multiplies bond ranks before compression. The exact automaton may be reducible; its straightforward rank is only an upper bound, not optimal complexity. Signed-TT truncation plus dense clipping, as in J4, has no guaranteed nonnegative TT rank after clipping. A useful compact classical implementation needs a justified positivity/approximation procedure too.

## Squared amplitudes / purification

A pure amplitude a with q=|a|² cannot generally implement stochastic prediction by a single permutation/unitary: mixtures of displacements map a pure state into a mixed density under the natural channel. Let P_(u+e) translate each position and w(e) be the product noise probabilities. K_e=sqrt(w(e))P_(u+e) satisfies sum_e K_e†K_e=I. Phi(rho)=sum_e K_e rho K_e† is completely positive and trace preserving, with diag(Phi(rho))=T_u diag(rho).

A classical nonlinear pure-amplitude update a_prime=sqrt(T_u |a|²) is also valid for the probability law; it is not a linear quantum channel. It can reset phase and avoid explicit mixed-state storage, but compactly evaluating/compressing that nonlinear map still needs a cost/error analysis. Quantum-inspired latent computation is not required to obey physical quantum-channel dynamics.

A purification stores each local noise outcome in an auxiliary index; each local noise step can multiply its local auxiliary dimension by3. Without compression, those dimensions grow with time even though the physical transition is simple. Dense global rho costs S² rather than S entries; none of these exact facts gives a GPU memory benefit. A tensor-native approximation must measure joint bond/auxiliary truncation error, normalization, time and actual storage, against the probability-core update above. Existing square-root tensor filtering literature already studies related approximation problems; implementation/adaptation must add something useful.

For an observed y, M_y=diag(sqrt(L_y)) gives rho_plus=M_y Phi(rho) M_y† / trace(...). The diagonal is exactly Bayesian conditioning. The normalized J3 sensor satisfies sum_y M_y†M_y=I, but these operators encode an inference construction; no physical camera backaction is asserted. A missing classical sensor frame skips this correction rather than introducing an unobserved physical disturbance. This distinction is material to the earlier instrument analysis.

## What phases can and cannot establish in this regime

Every declared transition Kraus operator is a weighted permutation and every observed update is diagonal. Thus the next diagonal depends only on the current diagonal. By induction, all future count predictions from the exact filter depend only on diag(rho); states with the same diagonal and different coherences are observationally equivalent for this regime. This does NOT rule out different factorization/compression costs, or learned inference approximations using a useful internal parameterization. It does rule out claiming that preserving offdiagonal coherence itself adds predictive information to the exact J3 model.

Root signs/phases can alter how compact a factorization is while leaving its decoded q unchanged. J4 fixes a positive sqrt(q) teacher and a constructive real SVD, so it does not search those possibilities or settle their optimum. A compact representation result would still need recurrent closure and the same common observation/action/readout information.

## Decision consequence

If J4 has no useful advantage against its strong controls, do not launch dense purification training just to maintain a quantum narrative. If it shows a scoped advantage, first cost a tensor-native recurrent update/compression and compare against the exact local probability update, with positive-control reference and strict owned-state/no-future-observation checks. Any recurrent study must preserve J4 as a snapshot result and freeze new data/metrics/costs before execution. Natural-image integration additionally needs a justified shared likelihood; the count renderer alone is a controlled interface, not a practical visual breakthrough or SOTA benchmark.
