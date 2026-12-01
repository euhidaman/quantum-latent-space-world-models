# J2d mathematical mechanism and limits

20October2026. Supporting derivation; frozen executable protocol remains PROTOCOL.md. No new theorem or quantum computational advantage claimed.

## State and information path

For eight binary hidden coordinates x, a real rank-two TT amplitude is a(x)=G1[x1]...G8[x8], with boundary ranks one. Store56FP64 core coefficients (448bytes). The normalized belief is q(x)=a(x)^2/sum_z a(z)^2. Positivity and unit mass follow algebraically for nonzero a; amplitude signs and TT bond-gauge changes are nonidentifiable. Local Adam is gauge-dependent, which is why independent replay starts from the exact saved initial gauge.

Derived parameter count on the smooth full-rank TT stratum: sum_i 2r_(i-1)r_i minus sum_(internal i) r_i² is the amplitude-manifold dimension; remove one normalization degree for q. Thus rank-two n8 has27 local continuous degrees of freedom, conditional on full TT ranks and nonzero amplitudes. This is not a global dimension statement at singular/zero strata or an entropy/memory advantage. Rank-four has168 stored coefficients and79 corresponding generic normalized degrees. A selected binary Chow–Liu tree has15 continuous conditional parameters plus discrete topology. Therefore the tree and TT contexts differ in capacity as well as storage; only the two refinement arms have exactly matching parameterization. No phase freedom exists in these real amplitudes beyond discrete signs; complex extensions are not implemented.

Past available sensors and known actions determine an own-prior update p_t. The compressor sees p_t, independently generated probe actions, and known transition operators. It never sees hidden states, oracle posteriors, future measurements or the evaluation action sequence. Given each probe plan u and queried future outcome y, K_u(x,y)=P(y|x,u) is row-stochastic. Future query laws are p_t K_u and q_theta K_u. A squared amplitude is a classical positive representation here; probabilities refer to classical hidden configurations and declared future binary-pair outcomes, not internal neural coordinates.

## What changes

Generic refinement minimizes H²(p_t,q_theta). Predictive refinement minimizes mean_u KL(p_t K_u || q_theta K_u)+.05H²(p_t,q_theta), using the protocol's common scoring mixture. Both start from TT-SVD of sqrt(p_t), use32fresh-moment Adam updates and retain the best own-objective iterate. This is local approximation adaptation, not training a transition/emission model or reconstructing future targets. Each arm then carries its own q forward, so later p_t values can differ despite equal information access.

The hypothesis is a task-relevant allocation of finite representational capacity. A classical explanation is ordinary objective targeting; no specifically quantum superiority follows even if it succeeds. The held-out outcome-pair score tests whether benefit extends beyond directly optimized queries, with tree/root4 context testing practical competitiveness. Equal work includes an artificial zero-weight query graph in the generic arm, so this is not an optimized generic runtime benchmark.

## Costs and missing guarantee

The current implementation explicitly enumerates D=2^n states. Core storage is O(nr²), contraction materialization and dense target/operator work remain exponential; a batch of B query kernels with Q four-outcome queries stores B*D*Q*4 FP64 values. The independent forward audit additionally materializes D-by-D transitions. Report actual peak RSS, timings and retained arrays; factor bytes alone cannot support memory-efficiency claims.

Derived contraction equivalence: real doubled cores G_i⊗G_i represent a(x)² as an ordinary probability TT with bond ranks at most r_i². This does not equate optimization recipes or prove practical uselessness. Positivity is automatic, while compactness, training suitability and predictive quality remain empirical.

Query KL controls selected linear functionals, not all future observation-conditioned beliefs. In particular, unqueried interactions can matter after later evidence. The H² tether does not have a proven stability coefficient; published sequential squared-TT bounds condition on achieved state approximation errors. Normalized beliefs do not by themselves establish calibration under model misspecification. This study uses known transition/sensor parameters and oracle conditional laws for evaluation, so it cannot establish learned visual-world-model competence or planning benefit.
