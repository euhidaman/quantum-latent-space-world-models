# D2 focused design record

21 October 2026. One proposed contribution, contingent on evidence: **learn a causal quantum process tree from classical observation/action histories to test whether its shared multiscale interaction geometry improves predictive memory at practical cost.** This is an adaptation and empirical hypothesis, not a claim of new channel mathematics or established superiority.

## Exact conditioning construction

The supplied primary paper is Dowling, Modi, Muñoz, Singh and White, *Capturing Long-Range Memory Structures with Tree-Geometry Process Tensors*, Physical Review X14,041018 (2024), arXiv2312.04624v2 (22October2024), DOI https://doi.org/10.1103/PhysRevX.14.041018. Eq17 and AppendixE motivate the W construction; the original graphical wire ordering was inspected. Our equal-dimension S-wire convention is swap-equivalent to that paper's fine-wire convention. This equivalence would need rechecking for restricted unitary families or unequal subsystem dimensions.

For earlier instrument element A and later B, define

F(A,B)(X)=Tr_E[W†(B⊗Id)[WV†(A⊗Id)[V(X⊗|0><0|)V†]VW†]W].

Bracketed operations mean conjugations as written chronologically in PROTOCOL.md; implementation uses their explicit Liouville matrices. V and W are unrestricted4x4 unitaries formed by Cayley transforms of traceless Hermitian Pauli expansions. The global unitary phase has no observable effect. The root is a normalized pure qubit state (normalization/global-phase redundancy); no claim of identifiable physical latent coordinates.

Established mathematics plus direct derivation: composition, tensor extension, preparation and partial trace preserve complete positivity. If A and B are trace preserving, the fused map is trace preserving; selected outcomes are trace nonincreasing. With identity interventions V,V† and W,W† cancel, so F(Id,Id)=Id. Tracing a later trace-preserving operation removes it from an earlier-outcome probability: this gives the required chronological causal normalization recursively. Unitary evolution alone is not claimed sufficient for filtering; observation instruments and traced ancillary systems provide nonunitary reduced maps.

Every actual observation selects an instrument element. Unknown intervening observations use the SUM of elements, including the corresponding known action; they are not identities. A future marginal is the complete128-slot numerator with its queried instrument divided by the same prefix probability. All other unknown future leaves are nonselective. The implementation uses inside/outside contractions, checked separately against unscaled bottom-up whole-network likelihood ratios. Extending the tree height need not preserve its prefix law; all evaluations retain128slots. No arbitrary-horizon extension guarantee is asserted.

For q-dimensional S and E, each map is q²xq², containing q⁴ complex scalars; generic bilinear fusion contains q¹² scalars. Here q=2, so Gamma has4096complex entries. Full histories cost O(L q¹²), with at least O(L q⁴) cached messages and additional autograd storage. Low-order O(log L) causal-cone statements do not imply logarithmic complete-history likelihood cost. The code uses full caches, not a claimed constant-memory online filter. Profiling reports bytes, GPU precision, actual time and optimizer/activation costs. Exact real block representations are mathematical equivalence checks, not evidence against useful inductive bias or for quantum computational advantage.

## Task connection and strong alternatives

The observed binary dynamical coordinate is driven by four hidden telegraph modes, exogenous controls and current-coordinate feedback. It is an independently specified classical stochastic dynamical system. Its exact32-state reference conditions only on the same observation/action history as learners; known transition parameters make it a privileged analytic reference, not a fitted competitor. A history-information gate checks whether older observations actually alter correct future predictions after controlling all past actions. Failure stops this fixed task rather than redesigning it for the candidate.

Q-tree versus Q-chain holds parameters, initialized tensors, instruments and number of fusions equal while changing association. A comb is an association control, not proof against all finite-state quantum filters. Classical multiscale and ordinary GRU arms share input access and cells; the former has learned retention timescales initialized to the true task scales. This deliberately strong design-informed baseline tests whether ordinary retention explains benefits. All arms receive equal training trajectories, paired sampling seeds, LR-selection opportunity and update counts; parameter counts, latent storage and elapsed costs are explicitly unequal and measured.

The relevant classical rationale is Jacques et al., *DeepSITH: Efficient Learning via Decomposition of What and When Across Time Scales*, NeurIPS2021, pp27530–27541, supplied paper PDF. Its logarithmic temporal representation motivates the timescale comparison. Our leaky GRU is not a DeepSITH reproduction and inherits none of its implementation-specific computational claims.

## What this can establish

This study can establish mathematical/numerical validity, attainable predictive results under one fixed learning recipe, and a conditional comparison of tree association versus classical memory on a controlled hidden-timescale system. It cannot establish visual-world-model transfer, calibrated uncertainty merely from latent normalization, planning benefit, SOTA, novelty of process trees, or a general impossibility result for quantum-inspired memory. The longer forecast and spacing shift remain inside the same finite tree; spacing results also depend on different fixed duration laws. D1's negative result is preserved and is not evidence against this distinct observation-conditioned memory mechanism.

Design acceptance: reviews/d2_protocol_design_accept_20261021T144412Z.md. Exact executable checks and resource admission remain separate gates. No comparative result has been used to choose this task or protocol.

### Attribution limit fixed before results

The four arms do not include an unconstrained real-valued tree with exactly the same contraction topology. Consequently, even success against both GRUs would not prove that positivity/unitarity, complex numbers, or specifically quantum constraints are necessary for the gain. Tree-versus-comb isolates association inside the chosen channel family; multiscale-versus-ordinary GRU tests one competent classical retention design. Cross-family gains can still reflect hierarchical computation, normalization, regularization, parameterization or optimization. Exact realification tests equivalence, not necessity. Any advance decision is a reason to investigate this quantum-inspired design further, not a uniquely quantum advantage claim.
