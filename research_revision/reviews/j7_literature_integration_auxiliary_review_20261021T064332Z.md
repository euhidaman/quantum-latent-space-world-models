# REVISE — auxiliary-coordinate mechanism; literature interpretation accepted with clarifications

Primary-source and mathematical review only. No numerical execution, scheduler action or experimental protocol change.

## Literature and integration

Hauschild Eq1 and §§II–III preserve full density through ancilla-only transformations and use approximate disentangling optimization; there is no demonstrated efficient global optimum guarantee. The local note accurately distinguishes this from J6's physical-label-dependent operation. [Primary](https://arxiv.org/html/1711.01288v2).

Godinez-Ramirez Eqs28–29 impose Kraus completeness through an isometry; the later objective compares an approximate layered channel with the reference evolution. Optimization can change the channel, so treating all its search directions as a fixed-channel gauge would be incorrect. The stated real/nearest-neighbor/translation assumptions and application limits are appropriate. [Primary](https://arxiv.org/html/2409.08127v2).

Vo §§II-C/D require the specified conditionally independent detection and transition model; Proposition5 gives exact unnormalized discarded mass and a normalized L1 upper bound, not equality or universal normalized-error optimality. Ranked association is a substantive classical control. [Primary](https://arxiv.org/html/1312.2372v2).

Keep an additional explicit distinction in the visual design: fixed external occlusion may preserve per-object likelihood factorization, but state-dependent p_D(x) still destroys generic Gaussian closure. Even a missed detection multiplies a prior by 1-p_D(x). An exact GLMB-family statement with arbitrary single-object densities is different from claiming exact finite Gaussian/Kalman implementation. Joint mutual occlusion or merged detections can additionally break the factorization itself. The existing later caveats are correct; qualify the opening Gaussian-control sentence accordingly.

Known ingredients do not exclude a useful causal adaptation. Conversely neither a familiar filter name nor a normalized tensor establishes the likelihood or reference accuracy. Preserve the proposed common sensor/commands/information path and assess whether bounded classical hypotheses already suffice. No new integration experiment is recommended before that contract is explicit.

DIRECTION_PORTFOLIO currently has stale J7 text ('no job yet' and .60CPUh as the prospective plan). Update status to the accounted failed first profile and completed retry with false original resource admission; separately describe the reviewed prospective cost revision. 'Both classical implementations remain cheaper' should identify the classical probability-TT comparator and the partial measured timing scope, rather than suggest a total-runtime theorem. The scientific family-level qualifications are otherwise sound.

## Material correction: auxiliary note's proposed mechanism

The Gram identities in AUXILIARY_GAUGE_QUESTION.md are correct for the real, K>LR thin-SVD case. Let d=LR, M_x=U_x S_x V_x^T, N_x=S_x V_x^T and H_x=V_x N_x. Since V_x is d-by-d orthogonal, H_x is obtained from N_x by an orthogonal transformation of the auxiliary row index conditioned on the local physical label.

For a tensor-chain site with physical index x and auxiliary index k, this is the on-site orthogonal operator U_i=direct_sum_x V_x acting on the combined (x,k) index. The total purification changes by a product of on-site orthogonal operators. Across every cut between sites, the unfolding therefore transforms as A_left X A_right^T with orthogonal A_left/A_right. **All Schmidt singular values across those cuts are unchanged.** Physical-label dependence can change the traced physical density, but does not invalidate this on-site Schmidt-spectrum invariance.

Consequently the claim that this specific N_x→H_x coordinate replacement can change exact canonical bond-truncation spectra is incorrect. For uniquely separated retained singular subspaces, each canonical truncation is covariant under these local orthogonal maps; repeating the sweep preserves this relationship, so discarded norms and diagonal output probabilities also agree in exact arithmetic. At an exact retained/discarded degeneracy the algorithm may select inequivalent tied subspaces; floating-point implementations can also differ. Those are qualified tie/numerical questions, not evidence for the proposed generic purification-improvement mechanism.

This does not contradict Hauschild: its entanglement-reducing ancilla gates can couple different sites across a cut, whereas this proposed map is strictly on-site. It also does not prove every observable-preserving representation change is irrelevant. More general nonlocal or non-unitarily related transformations can have a different question, with their own cost and recurrence contract.

Remove or revise the claimed spectrum-changing mechanism and do not select the proposed N→H comparison on that rationale. Symmetric roots remove local singular-vector convention dependence as matrices, but this alone gives no exact canonical-compression advantage. Frozen J7 remains unchanged; no additional numerical follow-up is justified by this algebra.

## Reviewed local hashes

- `literature/source_notes.md`: `f0293d44fe8fda3b999a79526193a19a11325e52aa5b93023f011205f0878973`
- `DIRECTION_PORTFOLIO.md`: `73f3ed1728f91b56e3bb54b925cf90e87ee996be69e787683decc0b8f23c348e`
- `portfolio_v2/observation/DYNAMIC_INTEGRATION_DECISION.md`: `8f7d216335ce86eab2f2909de138a6e044ae56a234943c439cc9b40e5434e67d`
- `portfolio_v2/observation/AUXILIARY_GAUGE_QUESTION.md`: `c33a2f80e328f4e754f8a878e0d5a3583cf945482f635beb379cb7dff3956af2`
