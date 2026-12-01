# Joint assignment memory: reachability and resource contract

21 October 2026. Derived design analysis; no numerical experiment or empirical advantage. This refines the prospective joint-identity direction and its independent review033923Z. The old three-object parity witness is not a benchmark or a lower bound against pairwise memory.

## Common causal information and a reachable source of ambiguity

A plausible controlled system is a small fleet of visually similar, independently radio-addressable actuators. The command log identifies actuator IDs but contains no position telemetry. Cameras report unordered detections with a specified common likelihood. Initially observed identities may become ambiguous after bounded motion through occluded crossings. Radio addressing does not reveal the current identity-to-position assignment. Appearance signatures, hidden simulator IDs, and future observations are unavailable to all inference arms. Past commands may disambiguate identities; that effect must be measured, not suppressed for a favorable comparison.

Let sigma be the permutation assigning n persistent IDs to n current detected positions. If prior assignments are uniform and one set of noisy identity/appearance measurements supplies positive likelihoods L_ij, then

p(sigma | y) = product_i L_i,sigma(i) / perm(L).

This is an ordinary reachable posterior under independent observation likelihoods and an all-different constraint. No parity-conditioned teacher or quantum generator is needed. However, this family already has a very compact classical description: n² likelihood entries plus a normalization computation. Full n! probability storage is an inappropriate sole baseline.

## Exact classical and amplitude costs for this subcase

For a subset S of used positions, define F(S) as the accumulated assignment weight for the first |S| identities. F(empty)=1 and

F(S)=sum_{j in S} L_{|S|,j} F(S without j).

Then F(all positions)=perm(L). Computing all subsets costs O(n 2^n) arithmetic and O(2^n) storage; forward/backward variants support exact assignment marginals and sampling. This is a direct dynamic-programming derivation, not a new algorithm or a guarantee for arbitrary dynamic posteriors. A MAP assignment alone is not a full predictive distribution.

Both the probability tensor p(j_1,...,j_n) and its positive square-root amplitude admit a subset-state tensor train: after k identities the bond records the k-element used-position set. A local entry is zero if j was already used; otherwise it transitions S to S union {j} and multiplies L_kj for direct probability or sqrt(L_kj) for amplitude. Bond sizes are at most binomial(n,k), with sparse transitions. Squaring the latter reproduces the former after normalization. Thus this basic association example supplies NO amplitude-specific storage advantage; the same combinatorial structure compresses both. Dense arbitrary tensor-core parameter counts would also conceal available sparsity.

Generic amplitude cores with local alphabet n and rank r have O(n² r²) stored coefficients; a standard double-layer norm contraction can cost O(n² r³) with suitable contraction order. These are upper-order counts for unconstrained dense cores, not measured cost or a superiority bound. Direct-probability normalization is cheaper when nonnegative cores are available; signed direct approximations need explicit positivity checks. Full density expansions, compression workspace, detector history and transition operators must be counted.

## Where the unresolved question actually begins

After several uncertain crossings, latent motion mixtures and action-conditioned prediction, the posterior may leave the single weighted-assignment family. Whether it develops many prediction-relevant hypotheses, and whether an amplitude/purified approximation retains them economically, is untested. An appropriate classical competitor can retain a mixture of weighted assignments, top-K complete hypotheses with tail-mass accounting, or Rao–Blackwellized motion conditional on assignments. It should not be reduced to independent identity marginals.

A next design must specify bounded dynamics and a normalized joint future-image/cell likelihood, define the same information path for every method, and show that ordinary histories yield meaningful uncertainty over joint outcomes after a declared action. Only then can rank/state-size comparisons distinguish mechanisms. Retaining a list of just a few hypotheses may solve the regime more efficiently; that would be a useful negative integration decision.

## Current decision

Do not launch a tensor-learning campaign for the static weighted-assignment example. It has an exact compact classical factorization and does not isolate a reason for amplitude learning. Continue the observation-conditioned memory direction only through a dynamic, reachable-ambiguity contract with explicit resources and strong structured classical controls. This is a narrowing of the proposed task, not a rejection of amplitude, density or tensor families. No compute reservation or data download is requested by this document.

Independent mathematical review034625Z accepted the scoped construction. With strictlypositiveL andidentity-site tensorization, eachcut groups sequencesbyusedsets; eachfeasibleblock is a nonzeroouterproduct on disjoint rows/columns. Thus both direct andpositive-root exactcutranks equalbinomial(n,k), notjustshareanupperbound. This saysnothing aboutapproximate ranks, alternateencodings,purification or dynamicbeliefs. Exactmarginal/samplingDP costs and arbitraryfuturejointquerycosts must be accounted separately. Missing/spuriousdetections,correlatedlikelihoods ornonuniformpriors requireadditionalterms.
