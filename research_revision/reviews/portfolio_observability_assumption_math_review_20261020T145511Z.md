# Single-step observability-assumption scope review

UTC: 2026-10-20T14:55:11.611108+00:00

Verdict: **ACCEPT the initialized-instrument rank obstruction; add the representation-specific clarification below.** No new experiment or F12 modification follows.

Note SHA256: `6a6613c9d79dcbbe07cb528c60777738908d25593c57c0ba2d033ca43af866f6`.
Frozen common_models.py SHA256: `16e98b6db0c45330479a18a7e781117f05eaa8c2e38fead82a9ace4082052a3c`.

## Primary-source verification

Read [Lumbreras et al., arXiv2603.25138v1, §3.1 Assumption3.1/Eq24 and Definition3.2](https://arxiv.org/html/2603.25138v1#S3.SS1). The recovery equality must hold on every input operator; the assumption only requires a linear recovery map. Robustness additionally bounds its norm. Treating recovery as necessarily a physical completely positive channel would impose an extra condition. This source does not automatically supply a guarantee for arbitrary fitted instruments or the present prediction-training algorithm.

## Independent algebra

Write M=Tr_S P. Since ker(P) is contained in ker(M), factorization P=RM exists exactly when their kernels coincide. In finite dimensions this is equivalent to rank(P)<=rank(M), because the opposite inequality already follows from M=Tr_S P.

At the exact F10complex4 initializer, conjugating the output of .75Ad_U0+.25Ad_U1 by U0† leaves .75(I+(1/3)Ad_(U0†U1)). Unitary conjugation has induced Hilbert–Schmidt norm1 on both complex operators and the real Hermitian subspace. The Neumann series therefore converges, so this map is invertible. Every D_y has strictly positive diagonal entries, making its congruence invertible. Thus every outcome block is injective, and the full initialized classical/quantum-output instrument is rank16 on Hermitian4x4 inputs. Its marginal lies in the **diagonal** four-outcome space, dimension4, even though a general M4 matrix space has dimension16. This proves the obstruction without any CP restriction on R. Restriction to traceless input differences gives15 versus at most3. Completion normalization leaves the exactly complete instrument unchanged in exact arithmetic.

## Clarification needed for claims

This is a property of the selected dense initialized realization, not of its observable process independent of representation. The same initial output law has the two-state HMM realization already derived in F10. Its four-by-two emission matrix E has rank2 and B is invertible at eta=.25. Hence the classical marginal EB is injective on that two-state input space; a linear left inverse gives a recovery of the corresponding post-state. One must not infer that every equivalent realization of the observable process fails the paper's assumption.

Likewise the initialized proof says nothing by itself about trained final instruments. Generic sequential identifiability, predictive competence, learnability under this finite recipe and the paper's single-step recovery hypothesis are distinct. F12 does not become impossible because its starting representation violates this assumption, and a positive F12 score would not import the paper's regret bound. Keep the note explicitly labeled initialized-representation scope and do not claim a new theorem or quantum computational advantage.

No numerical workload was executed. F12job24669851 was reported submitted14:52:56UTC by the parent; no scheduler state was independently queried here. Next execution review: terminal evidence or15:22:56UTC if active. No additional test is recommended by this algebra.
