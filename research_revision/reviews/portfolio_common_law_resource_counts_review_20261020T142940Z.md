# F10 resource-count derivation review

UTC: 2026-10-20T14:29:40.114437+00:00

Verdict: **REVISE the classical quotient interpretation.** Raw parameter/state/operator counts and the stated complex/real gauge arithmetic are correct. This documentation issue does not change or block the accepted F10 correctness/profile job, whose gate uses raw counts.

Source SHA256: `0487bd39297bcb83ac529d0216cae06bdc90e64431dc35ee25c0fc2a1e2bacfa`.

## Counts that check

Complex4 raw800/stateDOF15/state256bytes/operators6144bytes; real6 raw900/stateDOF20/state288bytes/operators6912bytes; classical8 raw776/stateDOF7/state64bytes/operators6144bytes are correct at the specified FP64/complex128 representation. Complex per-action isometry dimension240 minus four U(2) Kraus gauges16 gives224; 3*224+15-15=672. Real per-action267 minus four O(2) gauges4 gives263; 3*263+20-15=794. These require the stated generic rank/stabilizer assumptions. They count removal of specified physical representation gauges and should not be asserted as a full proof of observable-law identifiability.

## Classical local similarity gauge

The normalized classical parameter count is3*8*31+7=751. State-label permutations are discrete **global automorphisms of the whole simplex**, but they are not the only local observational redundancy of an interior stochastic realization.

Let S be invertible with 1^T S=1. Set L'[a,y]=S L[a,y] S^-1 and pi'=S pi. Then 1^T sum_y L'[a,y]=1^T and pi' remains normalized. Every finite word probability is unchanged by cancellation of adjacent S^-1 S. At a strictly positive instrument and strictly positive initial state, all transformed entries remain positive for S in a sufficiently small neighborhood of identity. Consequently these are still valid members of the same full positive classical family, even if S itself does not bijectively preserve the entire simplex.

The local group has n^2-n=56 dimensions at n=8. Under free/minimal generic realization assumptions, quotienting this additional similarity yields751-56=695. This is not the initial common-law Jacobian rank: that initializer deliberately has an unobservable internal structure, and may have further nonidentifiability.

## Required presentation correction

Either label751 explicitly as the normalized pre-similarity parameter count, or describe the local56-dimensional similarity redundancy and qualified695 count. Do not present672/794/751 as matched identifiable capacities. The complex/real counts remove the listed unitary/orthogonal and Kraus gauges; no claim that every possible operational equivalence has been exhausted is needed for F10. Comparisons should continue to rely on explicit raw counts, measured costs, state coordinates and observed performance with limitations.

No numerical computation or new experiment is recommended by this review. F10 job24668532 was reported submitted by the parent; no new scheduler observation was made here. Result review remains due promptly on terminal evidence, or by14:58UTC if active.
