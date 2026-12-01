# QIB resource scope and recurrent closure — ACCEPT

UTC: 2026-10-20T19:08:56.577977+00:00
Note SHA256: 2ea0beae33fe5bfb725424b3652a7d6c62c732ea24bf42565cdf91875d0d8e09
Mathematical and primary-source review only; no numerical execution or change to F3.

## Primary literature verified

Grimsmo–Still1510.01023v1 §III.2 and AppendixB.2 make the stated classical-optimum claim for their mutual-information tradeoff, and explicitly distinguish memory entropy from correlation with the source. This should be attributed as that paper's claim, not used as a blanket veto on useful classical-process adaptation. [Primary text](https://arxiv.org/html/1510.01023v1).

Hayashi–Yang2208.10342v2 Remark4 explicitly challenges the earlier measurement-invariance argument; §4 deliberately fixes memory dimension, and Lemmas6–7 compare its quantum and diagonal-classical domains. Eq3 is the objective written in the note. This is a restricted physical-dimension result, not an equal-array-bytes result. The PDF text's displayed Lemma6 phase lacks dependence on summed basis index; taken literally it is only a global phase and cannot give the claimed mixed average. Browser screenshot verification was unavailable, so report this as the expression visible in the retrieved PDF text, not as a checked publisher correction or an invalidity of the lemma. The explicit trine construction independently avoids this expression. [Primary PDF](https://arxiv.org/pdf/2208.10342v2).

## Independent derivations

The three trine projectors average to I/2, giving both classical–quantum mutual informations ln2 when Y=X. For beta>1 the alpha1 objective is(1−beta)ln2. It is optimal among qubit codes in this particular example because I(X:T)<=ln2 and the prefactor is negative. For binary classical stochastic encodings, convexity of mutual information in the channel ensures a maximizing deterministic extreme point exists. Its best partition has masses1/3 and2/3, so the note's strict objective comparison is correct. A larger classical alphabet or unrestricted numeric encoding changes the constraint and must not be silently excluded from a software comparison.

The single-copy classification bound follows from rho_j<=I and sum E_j=I: average success<=2/3. E_j=2rho_j/3 is a valid POVM and attains it. A two-symbol deterministic classical code also reaches2/3. Thus the note correctly distinguishes the entropic objective gap from this task's optimal classification accuracy. This does not assert equality of accessible mutual information, log loss, all downstream tasks or multi-copy protocols.

For each fixed(action,outcome), preservation of every linear relation among input density codes is necessary and sufficient for a well-defined linear map on their span. For Hermitian codes, formulate this on the real Hermitian span; its complex-linear extension is then well-defined on the complex span. Complete positivity and compatible trace-preserving sum extensions to the entire matrix algebra do not follow. On-span trace consistency already follows from normalized codes and normalized outcome probabilities, but does not remove the extension problem. Approximate recurrent models need an explicitly quantified approximation criterion rather than an exact closure assertion.

## Decision

The note supplies a useful resource/readout/causal-maintainability checklist without implying a new theorem, global learning guarantee or empirical advantage. No additional trine numerical experiment is needed: the finite example is settled by algebra. The immediate experimental priority remains the already frozen F3 comparison and its independent audit; no new fit is admitted by this note. Maintain both the positive fixed-dimension result and its software/recurrent limitations, avoiding premature family rejection.

Next execution review remains19:30:50UTC or prompt terminal evidence, coordinated by the parent. This reviewer has not queried the queued job or launched monitoring.
