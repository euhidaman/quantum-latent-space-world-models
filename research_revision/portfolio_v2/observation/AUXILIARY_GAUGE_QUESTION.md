# Auxiliary-coordinate hypothesis withdrawn —21October2026

Independent review [064332UTC](../../reviews/j7_literature_integration_auxiliary_review_20261021T064332Z.md) identified an error in the earlier proposed mechanism. Original note preserved in [archive](../../archive/auxiliary_gauge_speculation_20261021T0645.md). No job was proposed for execution or run on this hypothesis. J7 fixed algorithm/criteria are unaffected.

For K>LR, thinSVD gives N_x=S_x V_x^T and symmetric root H_x=V_x N_x. Both have the same Gram, but the important additional fact is that diag_x(V_x) is an on-site orthogonal map on the combined physical-plus-auxiliary index. Its product across sites transforms every cut unfolding as A_left X A_right^T with orthogonal factors. All inter-site Schmidt values therefore stay unchanged. With separated retained subspaces, canonical truncation is covariant and declared post-truncation probabilities agree in exact arithmetic.

The earlier claim that this particular coordinate replacement could generically improve canonical truncation by changing its spectra was incorrect. Tied-cut subspace choices and floating-point implementations may differ, but they do not support that proposed improvement mechanism. Do not launch the SV^T versus VSV^T comparison on this rationale.

This restriction applies to this on-site change; it does not dismiss all purification selection. Cross-site ancilla gates in the reviewed Hauschild work can change entanglement, and other observable-preserving approximations need their own assumptions/costs. No broader representation-family rejection follows.
