# F10 family dimensions and resource limits

Derived accounting, 20 October 2026. No measured performance or novelty claim.
Raw counts match the proposed code; generic quotient counts below are not
claims about the Jacobian rank at the special common-law initialization.

There are A=3 actions, m=4 outcomes and r=2 Kraus blocks per outcome.

| Family | Raw real parameters | Intrinsic normalized state DOF | Dense state bytes, FP64 | Dense operator bytes |
|---|---:|---:|---:|---:|
|Complex density4|800|15|256|6144|
|Real symmetric PSD6|900|20|288|6912|
|Classical8|776|7|64|6144|

Complex parameters and entries use two real numbers. The real control has
more raw parameters, more state DOF and more dense operator bytes.
The classical control has much less state storage. Packed Hermitian/symmetric
storage would alter byte counts, while preserving the family. Neither equal
parameter counts nor Hilbert dimension alone matches resources.

## Generic parameter redundancy

A stacked complex isometry of size(mrd)×d has real dimension
2mrd²−d². For minimal Kraus rank r, independent U(r) rotations within each
outcome leave its completely positive map unchanged, removing m r²
generic degrees. Thus a complex4 instrument has240−16=224 dimensions
per action. Include15 initial-state coordinates and remove15 simultaneous
unitary-basis gauge coordinates: three actions give672 generic coordinates.
This assumes minimal rank and a free generic simultaneous action; special
stabilizers or unreachable/unobservable subspaces change the count.

For a real isometry the dimension is mrd²−d(d+1)/2. Its per-outcome O(r)
Kraus gauge has dimension r(r−1)/2. Real6 consequently has267−4=263
per-action coordinates; including20 initial-state coordinates and removing
15 orthogonal-basis coordinates gives794 under analogous assumptions.

Classical8 has three column-stochastic32×8 operators and an8-state initial
simplex:3×8×31+7=751 normalized parameter coordinates **before continuous
realization similarity**. For a strictly positive instrument and initial
state, L'_y=S L_y S^-1 and pi'=S pi preserve every word probability whenever
1^T S=1^T. S sufficiently near identity preserves positivity of these finitely
many parameters. The invertible column-sum-one group has8²−8=56 dimensions;
a free minimal generic realization therefore has candidate local quotient
751−56=695. These S need not preserve the whole simplex and are not limited
to its global automorphisms (permutations). Sparse boundary points and
nonminimal initializations require separate treatment.

The density counts remove the stated known gauges; no proof that they
exhaust every observational equivalence is supplied here. Do not compare
672/794/751 as equally identifiable dimensions. These calculations do not
imply that the families are nested,
that all coordinates are identifiable from finite sequences, or that
optimization follows the generic quotient geometry.

## Implication for a later comparison

The common-law control removes an initial prediction difference. It leaves
different latent geometry, hidden trajectories, storage, conditioning and
optimization. A favorable complex4 score would need both the strong EM
baseline and the larger real-PSD control, plus actual costs and repeated
seeds, before supporting even a narrow feasibility claim. It would not
establish a pure phase cause, classical compute advantage, state-memory
savings or general visual usefulness. The F10 profile does not test that
performance hypothesis.
