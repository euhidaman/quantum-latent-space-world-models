# Translate J before claiming a new filtering mechanism

Status: algebraic design audit; no numerical experiment. This addresses the independent review's requested discriminator. The identities below are derived applications of established tensor/probability constructions, not proposed theorems of novelty.

## Current two-object proposal

For two discrete positions i,j, J proposed a real amplitude B_ij=sum_a U_ia V_ja and probability P_ij=B_ij²/Z. This is exactly a two-site real squared tensor train of bond rank r, on a finite grid. Local likelihoods l_i,m_j update U_ia to sqrt(l_i)U_ia and V_ja to sqrt(m_j)V_ja, followed by normalization. The same operation is ordinary square-root density conditioning. This translation removes no approximation or computational step. A defensive probability component, if used for support, must be added and charged equally in both descriptions. Changing that component is a model change, not a label change.

## Local purification as a marginal squared amplitude

For n sites define X(x,z)=A_1[x_1,z_1] ... A_n[x_n,z_n], with scalar boundary bonds and finite local auxiliary indices z_i. Then

P(x) = sum_z |X(x,z)|² / Z.

It is a marginal of a squared-amplitude TT on paired variables (x_i,z_i). Equivalently, the double-layer density core is B_i[x_i]=sum_z A_i[x_i,z] tensor conj(A_i[x_i,z]), with a consistent pair-index convention. Contracting these B cores produces the same unnormalized P; virtual bond dimension is at most chi² when the amplitude bond is chi. The B entries need not be nonnegative, even though their complete contraction is. Do not equate this representation with a TT whose every core entry is constrained nonnegative.

For uniform physical dimension q, auxiliary dimension k and bond chi, amplitude storage is O(n q k chi²) scalars (twice as many real scalars for complex entries). Contracting a fixed configuration through chi-by-chi environments costs O(n k chi³) with dense products. Summing all physical variables costs O(n q k chi³). Materializing double-layer cores instead costs O(n q chi⁴) storage and can be wasteful. Thus a fair squared-TT comparator should use the factorization, not be forced to materialize a weaker expanded representation. These are fixed-rank operation counts, not a guarantee that rank stays small under prediction/truncation.

## A complete stochastic prediction identity

Given normalized column-stochastic T_a(x'|x) and an amplitude X(x,z), define an expanded amplitude

Y_a(x',x,z)=sqrt(T_a(x'|x)) X(x,z).

Then sum_(x,z) |Y_a(x',x,z)|² = sum_x T_a(x'|x) P(x) Z. Normalization is preserved before observation or truncation. Multiplication by sqrt(l_y(x')) supplies the usual observation update. This is the square-root joint-density and old-state marginalization construction in ordinary probability notation. Its usefulness depends on the factorization rank and evaluation cost of sqrt(T_a), the interleaving of old/new variables and compression costs. A dense T or full old-state sum is not silently linear-time.

This identity preserves the classical predictive probabilities. It does not claim equality to every density-matrix channel with that same classical diagonal dynamics. If Y is treated as a purification matrix with row x' and auxiliary (x,z), its offdiagonal output can be nonzero. For example the Kraus family K_x=|sqrt(T_a(:,x))><x| produces this coherent output while discarding input offdiagonals. The earlier family K_(x',x)=sqrt(T_a(x'|x))|x'><x| instead produces a diagonal output. Both give the same diagonal probabilities, but they are different channels. A later transition that ignores input offdiagonals keeps the process classical; arbitrary coherent evolution would introduce a different model. Compression/re-encoding must therefore specify what object and predictive law it preserves.

## Decision implied by this mapping

The currently described real Born two-object filter supplies no distinct update or cost saving beyond square-root TT filtering and marginalization. A Born-versus-NMF comparison would study known representation/solver differences; it would not validate a new quantum-inspired world-model mechanism. Local purification supplies useful positivity structure, but that structure and its marginal interpretation are established prior.

Retire the generic two-object Born-versus-NMF numerical proposal in its present form, subject to independent review. This retires a formulation, not all tensor-network belief research. Reopening J requires a concrete update/compression or learned-observation algorithm whose resource/error difference survives the translation above, on a dynamic task where joint predictions matter. No new run, training, source download or benchmark expansion is selected by this note. Direction F remains the executable priority; its queued classical duration test is unaffected.

Primary anchors: Glasser et al., NeurIPS2019 (already verified in literature/source_notes); Zhao and Cui, JMLR25(244),2024, §3.1/Algorithm2 (same record). This note's finite-grid and channel comparisons are our explicit derivations, not claims that those papers run our proposed task.

Independent review accepted this formulation-level decision: ../../reviews/portfolio_joint_mapping_and_f4_cadence_20261020T112845Z.md. The mapping proves probability/contraction identities, not equality of all optimization procedures. A signed/complex amplitude solver may differ from a positive-square-root approximation objective; such a difference still needs its own concrete hypothesis and fair controls.
