# Observable-preserving local Kraus reduction for the J5 belief

21October2026. Established channel algebra adapted to the declared classical belief queries; no new theorem or observed performance. This is a separate candidate after J5, not a correction to its immutable output.

## Exact local construction

For a real purification core A[l,x,alpha,r], fix physical label x and reshape its entries into M_x[alpha,(l,r)] of size k by LR. A reduced SVD gives M_x=U_x S_x V_x^T. Set N_x=S_x V_x^T with k_prime=min(k,LR) rows, retaining ALL returned singular values including zeros. Use N_x as the new core's auxiliary slices, padded consistently across x if needed. No numerical rank threshold, fitting or singular-value truncation is introduced.

N_x^T N_x=M_x^T M_x. Thus for each x, every entry sum_alpha A[l,x,alpha,r]A[l_prime,x,alpha,r_prime] is unchanged. A complete diagonal probability is a chain contraction of exactly these local fixed-x Gram entries, so ALL physical probabilities and their normalization are preserved, for any surrounding cores. No canonical gauge or global density reconstruction is needed for this exact equality. Bond dimensions stay L,R and auxiliary size becomes at mostLR. The zero Gram map is handled by retaining a zero factor, not dividing by singular values.

This is precisely the finite Kraus-rank compression of a completely positive transfer map associated with one physical outcome. It is established mathematics: Watrous, The Theory of Quantum Information(2018), Theorem2.22(4–5) and Corollary2.23 characterize Kraus representations and their unitary freedom. [Author chapter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), printedpp82–84. The new object under investigation is its utility in our action-conditioned belief implementation, not the algebra itself.

## Why full-density and predictive equivalence differ

The rotations U_x depend on physical x. They need not preserve cross-physical entries rho(x,x_prime): those contain different auxiliary bases U_x and U_x_prime. This is therefore not generally a gauge of the full density matrix. The J3/J5 observable model depends only on its diagonal under all declared action/noise/count updates, so changing those offdiagonals cannot change any exact later observation probability. This must not be applied to an arbitrary quantum channel or world model whose subsequent readout mixes coherences.

For example, one physical site with two outcomes and factor A=diag(sqrt(p),sqrt(1-p)) has a diagonal density. Per-outcome compression gives the one-column factor(sqrt(p),sqrt(1-p)); its diagonal is the same but its offdiagonal is sqrt(p(1-p)). The method can remove unused mixed-state storage; it does not discover new predictive information or physical quantum memory savings.

## Cost and what remains unresolved

Per core the six SVDs cost O(6*k*LR*min(k,LR)) arithmetic in dense conventional bounds and store O(k*LR+(min(k,LR))*LR) working entries, plus library workspace. Result storage is6*LR*min(k,LR). Record both pre/post core bytes, explicit temporaries, RSS and elapsed time. If k<=LR, the dimension does not shrink; performing the SVD is still overhead and may change a later approximation gauge. A prospective implementation may skip this case only if frozen beforehand.

At fixed bonds the auxiliary bound is independent of elapsed history, addressing the explicit noise-label growth measured by J5. Observation updates can still increase BOND dimensions; this construction does not solve that growth or guarantee economical whole-model inference. Subsequent bond approximation may depend on the chosen per-x Kraus basis even when the exact belief is unchanged. Any such approximation requires its own controlled algorithm and comparator review.

The classical probability-TT never had J5's local noise auxiliary labels and remains the stronger operational baseline. Reducing an inefficient purified implementation is not a quantum-inspired advantage over it. The mixture-of-products note in joint_instrument/POSITIVE_CLASSICAL_CONTROL.md gives another possible positive approximation control, with its tensor-versus-mixture confound explicit.

## Smallest useful next check

After J5final acceptance, freeze one separate check of exact reduction on the saved cores and its insertion into the same fixed owned-state causal paths. Independently verify every local Gram, fixed output/normalization and updated prediction, and measure actual storage/time including SVD. Preserve classical costs and all J5uncompressed outputs. No training, lossy truncation or favorable task selection. Only then decide whether a bounded compressed recurrent prediction experiment is justified. This candidate has not yet passed mathematical/design or executable review.
