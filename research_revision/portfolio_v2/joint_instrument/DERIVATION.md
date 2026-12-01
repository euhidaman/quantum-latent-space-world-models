# J5 candidate: local detection branches as a positive count-sensor instrument

21 October2026. Derived adaptation for the independently defined J3 process. Not a novelty theorem, not measured performance, and not an accepted executable protocol yet. This resolves a specific interface question left by J4; it does not reopen J4's failed criterion.

## State and action

Store a real locally purified tensor A(x,alpha)=contract_i A_i[l,x_i,alpha_i,r], with probability q(x)=sum_alpha A(x,alpha)^2 / ||A||_F². Each local x has six values; alpha is a local unobserved auxiliary label. Positive probabilities follow from squares, regardless of signs in cores. The state is neither an entropy budget nor an actual quantum device. All core bytes and workspaces count.

For independent action-conditioned displacement e in {-1,0,1} with weights(.1,.8,.1), define B_i[l,x',(alpha,e),r]=sqrt(w_e)*A_i[l,(x'-u_i-e) mod6,alpha,r]. Tracing each added e gives the exact classical stochastic transition on the diagonal. Existing bond sizes are unchanged; local auxiliary size multiplies by3 in this implementation. That is bookkeeping, not a necessary lower bound. No future observation or host prediction enters.

## Sensor without a full joint square-root likelihood

Observed count y has six nonnegative entries and total<=n. For a full configuration x, an identity-specific latent detection bit d_i is Bernoulli(p[x_i]). Its observed value forgets identity: y_c=sum_i d_i*1[x_i=c]. Thus

L_y(x)=sum_{d: count(x,d)=y} product_i p[x_i]^{d_i}(1-p[x_i])^{1-d_i}.

This equals the J3 product of binomial probabilities because for each cell there are binomial(count_c,y_c) assignments. No unproved sensor relabelling is involved.

Define a diagonal Kraus operator for each compatible bit vector d:
K_(y,d)(x,x)=1[count(x,d)=y]*product_i sqrt(p[x_i]^{d_i}(1-p[x_i])^{1-d_i}).
Then sum_d K_(y,d)†K_(y,d)=diag(L_y), and summing also over all y gives identity. The posterior purification can append local d to alpha and multiply its local square-root Bernoulli factor. A deterministic bond automaton accumulates detected counts from0 to y, forbids any count exceeding y, and accepts only final y. Each x,d has exactly one count path, so contraction does not introduce extra coherent multiplicities. Tracing d yields L_y(x)q_minus(x)/Z exactly. Different d are auxiliary alternatives, not coherently summed amplitudes before squaring.

Unlike the single diagonal operator diag(sqrt(L_y)), this instrument generally changes offdiagonal density entries differently. Under J3's weighted-permutation dynamics and diagonal readout, those entries cannot change exact future observed probabilities. Approximation can differ: that is an algorithmic choice to disclose, not an equality of density matrices. Missing sensor frames skip correction entirely. No physical backaction is asserted.

## Actual intermediate size, classical comparator, and limits

A simple count-state set is V_y={v:0<=v_c<=y_c}; width B_y=product_c(y_c+1)<=2^(sum y)<=2^n. Restrict each cut to reachable totals and enough remaining identities to finish, but do not claim this upper bound is optimal. Boundaries fix0 and y. Observation multiplies bond r by B_y and local auxiliary k by2. An elementary dense core implementation stores O(n*6*(2k)*(r B_y)^2) entries before compression; transitions are sparse but that does not make dense storage free. Action followed by sensor gives local auxiliary6k. For n4 width<=16, this is manageable for correctness, not proof of an advantageous scaling law. For the declared fixed six-cell alphabet, AM–GM gives B_y<= (1+n/6)^6, so its growth in n is polynomial;2^n is a valid but loose bound. If the cell alphabet grows with n and detected counts occupy distinct cells, width can be exponential. The complete six-cell occupancy readout has choose(n+5,5)=O(n^5) outcomes. Neither construction avoids its actual association/normalization costs automatically.

The same count automaton acts on a direct nonnegative probability TT with local weights p or1-p, adding contributions over d in its physical core. It multiplies bonds by B_y without auxiliary doubling. Its action update is the exact local stochastic matrix contraction. This is the required strong exact classical comparator for interface correctness/cost. Before truncation both give identical probability predictions, not different scientific hypotheses. Future approximation comparisons additionally need appropriate nonnegative classical compression or particle/mixture controls; naive clipping of signed cores is not a competent positivity method.

All normalization can be obtained by sequential transfer contraction: for the purified state, E_i[(l,l'),(r,r')]=sum_(x,alpha) A_i[l,x,alpha,r]A_i[l',x,alpha,r']; direct probability uses single-layer sums. These do not require enumerating6^n physical configurations. Count readout similarly propagates a finite count-state message through double layers, with width choose(n+5,5) for the complete occupancy distribution; output size itself is unavoidable. In an implementation, avoid explicitly forming r^4 double-layer matrices where ordered contractions suffice, record peak intermediates, and report caches as well as final state.

## Truncation: prospective, not implemented by this derivation

Canonicalize the purification with physical/auxiliary indices combined, then truncate an orthogonal bond or auxiliary subspace by SVD. The factor still defines a PSD density after any truncation. If a normalized purification loses squared norm delta in an orthogonal projection and is renormalized, its overlap with the original is sqrt(1-delta); trace distance of the pure purifications is sqrt(delta), and partial trace plus diagonal measurement cannot increase it. Thus classical TV<=sqrt(delta) for that single truncation. Repeated bounds need the actual sequential losses, and conditioned observations can amplify prior errors; do not quote a Markov-contraction bound across normalized conditioning. Gauge-dependent raw core SVD without canonical environments does not certify this delta. This standard projection derivation is not claimed as new.

## Next smallest informative check

Implement only exact local action and count-instrument construction, sequential normalization and finite count readout; compare with direct probability TT and a dense independent reference on n2/3/4 fixtures. Verify the full sensor outcome law, missing-versus-zero distinction, impossible outcomes, causal action dependence and sequential owned-state updates. Profile core/workspace growth before deciding whether a truncated recurrent comparison is worth implementing. No fitting or advantage criterion belongs to this engineering check. Do not initiate repeated exact growth over16 steps; a fixed two-transition correctness horizon is enough to expose composition errors and cost. A profile failure is an implementation/cost finding, not a representation-family rejection.

## Primary-literature boundary

Werner et al., PRL116,237201(2016), arXiv1412.5746v2, Algorithm and supplemental truncation discussion, establishes prior locally purified positivity-preserving simulation techniques; it does not establish efficient visual inference for this sensor. Adhikary et al., AISTATS2021, Theorem5.1 relates non-terminating uniform LPS and HQMMs; our nonuniform identity-axis construction is not a direct instance of that equivalence theorem. Source verification is recorded in literature/source_notes.md. Existing COMPRESSION_BOUND_AUDIT.md already identifies the v2 Eq20 constant discrepancy; use the independently derived conservative bound there, not the printed constant. Classical automaton and purification ingredients are established; a useful adaptation would need measured recurrent error/cost and eventually shared perception and meaningful action-conditioned outcomes.
