# Amplitude/direct TT capacity control — ACCEPT

UTC: 2026-10-20T16:41:39.985182+00:00
Source: `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/compression/REPRESENTATION_CONTROL.md`
SHA256: `cf954da356e67fe65d834081af5527a79a6134f194071a9bf613684ec91fbcf6`

The construction is correct: mixed-product multiplication of A_i[x_i] tensor conjugate(A_i[x_i]) contracts to a(x)conjugate(a(x)), so squared amplitudes admit direct probability ranks no larger than r_i², with scalar normalization absorbed in one core. This is an upper bound, not a necessary rank or same-rank converse. For the present real-valued root implementation the constructed cores are real. For hypothetical complex amplitudes the displayed double cores are complex; arithmetic/storage accounting must retain that fact or explicitly convert to real Hermitian-coordinate cores. Either is a classical representation, not hardware speedup.

Equal stored ranks/core shapes in root2 versus direct2 do not match represented probability families, nor do their respective SVD objectives match. The n12 counts88 and296FP64 coefficients are consistent with clipped boundary ranks. Direct4 has enough probability-rank capacity for any root2 distribution, but independently truncating its own recurrent input need not find the root2 distribution or its trajectory. It would be invalid to infer a class-separation theorem from these two algorithms' output errors.

The note correctly keeps direct4 and the dynamic tree visible as accuracy/resource controls, distinguishes raw storage from identifiable parameters, and refuses deployment-memory claims from dense propagation. A useful positive-factor adaptation remains possible even with exact classical equivalence. Require a measured tradeoff and a usable approximation/inference procedure, not fundamentally new quantum mathematics. No universal dominance, optimization, sample-complexity or visual-world-model claim follows.

ACCEPT this interpretation note without a new numerical job. The optional complex-core accounting clarification above matters only if complex factors are actually introduced; current real experiments are unaffected. Next review: active J2c audit result or new material, parent-triggered. No numerical workload, code change or ledger mutation performed.
