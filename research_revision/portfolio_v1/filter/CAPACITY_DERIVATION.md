# Exact linear predictive rank of the controlled ring process

Status: derived here from the declared simulator; independent mathematical review accepted (linked below). This is a standard realization-rank argument applied to our process, not a claimed new theorem or performance result. It requires no numerical experiment or new asset.

## Eight observable dynamical states

The8-position ring observed modulo4 has quotient state (x,v), x∈Z4 and v∈{−1,+1}. The opposite physical positions have identical future observation laws under every action. Fix neutral action index1 for this argument. Flip velocity with probability f=.1, then move by that velocity. The hidden transition is a permutation (movement) composed with four copies of [[.9,.1],[.1,.9]], hence invertible. Uniform distribution over8states is stationary.

The four-symbol emission matrix is E=.95I+.0125·11ᵀ. Its eigenvalues are1 and.95(thrice), so it is invertible. Observation corruption therefore does not destroy the linear span of two-symbol probability vectors: its action on the16pair coordinates is E⊗E, also invertible.

## Reachability

First consider noiseless symbols. Two consecutive observed positions (x_previous,x_current) with difference±1 uniquely determine current velocity and current position. All8allowedpairs have positive probability from the uniform initial distribution. Their unnormalized posterior state vectors are positive multiples of the8coordinate basis vectors. Thus the matrix of posteriors after length2histories has rank8. Applying invertible E⊗E to its history rows preserves rank8 under the declared noise. This concerns unnormalized forward states; normalizing positive-probability histories only rescales rows.

## Observability

Given a current state(x,v), the joint law of current and next noiseless symbols identifies x, and distinguishes v through the two possible nextpositions x±1 with weights.9/.1. Each x contributes an invertible2×2block; the16×8 observation-pair matrix has rank8. Noise left-multiplies by E⊗E and preserves rank. Future-only pairs start after one hiddentransition; right multiplication by the invertible transition also preserves rank8. This avoids counting the final history observation again as a future observation.

Combining full-rank reachability and observability gives rank8 for a finite past/future probability Hankel block under neutral actions. The8state classicalmodel supplies an upper bound, so the linear predictive dimension is exactly8. Other actions cannot lower this necessary dimension for a model required to handle all action sequences.

## Implications and limits

For a finite classical linear probability model with nstates, Hankelrank≤n, hence n≥8. For a complex d×d density instrument, unnormalized Hermitian states span at most d²realdimensions, hence d≥3 is necessary. For a real symmetric density instrument, the corresponding bound d(d+1)/2 requires d≥4. These are necessary conditions, not constructions of positive instruments at those dimensions. Our learned complex3 model is not shown to realize the process exactly.

A realPSD3 comparator would have a known rank obstruction here, whereas realPSD4 has no such linear-rank obstruction. This motivates realPSD4 as a closer structural control if a future comparison is justified. It does not guarantee successful fitting or establish a complex advantage. A nonlinearGRU does not satisfy this simple linear-state dimension bound.

Physical Hilbert dimension, real predictive degrees of freedom and classical storage are different. Dense complex3 stores18reals(8intrinsicnormalizedDOF); realPSD4 stores16reals(9intrinsicDOF); classical8 stores8probabilities(7intrinsicDOF). Operator parameters, working memory and runtime must also be counted. The rank argument grants no quantum computational advantage on classical hardware.

## Independent review and finite-score qualification

Accepted algebraic derivation: [review](../../reviews/portfolio_filter_capacity_math_accept_20261020T104103Z.md). Explicit factorization is H=OR, with O full column rank8 and R full row rank8. Exact rank supplies no quantitative floor for the finite masked-history KL metric; Classical4 or realPSD3 may approximate those scored predictions well. Removing the realPSD3 rank obstruction does not prove realPSD4 realizability, equal expressive capacity or fair optimization.

Standard context: Monras, Beige and Wiesner, [arXiv1002.2337v2§6,Eqs85–86](https://arxiv.org/html/1002.2337v2), describes Hankel factorization and the missing positivity constraints. Our rank8 application is a derivation for the declared process, not a new general theorem.

## F5 accepted capacity update — 20 October 2026

The exact integer and directed-interval calculation in `portfolio_v1/capacity/REPORT.md` (project-relative to research_revision) gives primary block mutual information1.33491193nats > ln3. With the density as the whole persistent memory, the established Holevo bound excludes exact d3 realization. This strengthens the earlier necessary rank bound; d4 sufficiency and a finite masked-score error floor are unproved. No more d3 fitting aimed at exact realization is justified. Approximate prediction remains a separate empirical question. F4 is unchanged; no quantum benefit is established.
