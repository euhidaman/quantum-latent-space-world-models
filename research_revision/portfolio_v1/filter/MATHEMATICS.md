# F1 mathematical and implementation boundary

Established: HQMM instrument filtering (Srinivasan/Gordon/Boots2018 Eq9) and controlled operator models; action indexing is not by itself new. Proposed: evaluate a useful constrained predictive-memory tradeoff on a classical controlled process. Empirical finding: none yet for F1; dense unitary visual pilots remain negative.

## Validity derivation

For full-column-rank W_a in C^(mrd × d), G=W†W is positive definite and L=chol(G). Q=W L^(-†) yields Q†Q=L^-1 G L^(-†)=I. Partition Q into m×r blocks K_yk of shape d×d. Then sum_yk K†K=I. Every map E_y(rho)=sum_k K_yk rho K_yk† is CP, its trace nonnegative, and sum_y tr(E_y(rho))=tr(rho)=1. Normalizing E_y by its positive trace produces PSD trace-one posterior. When y is unavailable, sum_y E_y is a trace-preserving channel; substituting a sampled or true hidden future outcome would leak information and is forbidden. Reject nonpositive likelihood, failed Cholesky, or numerical invariant violation; no unspecified probability floors.

Initial rho=LL†/tr(LL†) is full rank almost surely for the random nearidentity initialization. Here L is a separately trained dense complex factor, not the normalization Cholesky. Unitary similarity of rho and allK preserves outcome probabilities; Kraus rotations within eachoutcome do too. Operators/rawinitialfactors therefore have gauge redundancy. rho3×3 has8intrinsic realDOF but18storedreals. Classical9 simplex has8intrinsicDOF and9storedreals. Equality of intrinsic dimension is one fairness axis, not equivalent information geometry or optimization.

## Exact real representation

R(A)=[[ReA,-ImA],[ImA,ReA]] preserves multiplication and adjoint as transpose. R(KrhoK†)=R(K)R(rho)R(K)^T. tr R(rho)=2tr rho, so outcome probability is half the real-block trace. R(rho)/2 is a normalized real PSD state of twice matrix dimension; testing only matrix products without the trace factor would miss a likelihood bug. This is mathematical equivalence on classical hardware, not additional expressive directions or quantum speedup.

## Objective and identifiability

Let H_t contain past available y and actions. F1 scores sum_t -log p(y_t|H_t,a_t); masked y targets supply supervision but never the recurrent update. During a gap this sum scores individual conditional marginals, not the joint unobserved sequence likelihood. Exact Bayes conditional distributions minimize expected logscore; realized finite-sample score comparisons cannot establish superiority over Bayes. Latent density coordinates need not identify physical position/velocity; meaningful probabilities refer to declared sensor outcomes only. Oracle posterior-state calibration is not assessed by comparing unmatched learned coordinates.

## Cost and prior overlap

Per-action operators O(m r d²) complex entries, perstep dense CP costO(m r d³), stateO(d²), normalizationO(m r d³). Autograd stores sequence operations unless checkpointed (not implemented). Controls use full nonnegative transition/emission tensorsO(m n²), and a GRU with its own nonlinear update/readout; parameters/state/time/memory reported independently. Strong classical9 has981rawparameters vsHQMM450 and GRU476, to be verified from executable counts. No claim of equaldecoder architecture: instruments couple prediction/update; GRU separates recurrent update/readout. This difference is a central classical architectural explanation if scores differ.

Unitary-only old core could not contract arbitrary density spectra; F1 CP channels can dissipate/mix while observation updates condition on evidence. This repairs a mathematical limitation of that design, not proof the new implementation is useful or novel. UWM-JEPA and QSWM remain direct density/complex world-model overlap. Published uniform tensor-network/weighted-automaton connections already discuss controlled action indices (arXiv2010.10653v1§6).

## Interpretation addendum after F2/F3

Established scoring principle: a marginal log score for each target conditional on the available history is proper for that conditional distribution. Our sum also scores targets hidden from the recurrent update, so it is not the complete-sequence likelihood assumed by ordinary Baum–Welch. Replacing Adam by EM without changing the objective requires a derivation; directly comparing standard EM would change both objective and optimizer. This is why the next diagnostic changes duration alone.

Derived state comparison: a normalized3×3complexHermitian density has8real degrees of freedom, as does a9category probability vector. Equal dimension does not make the PSDspectraplex and simplex equivalent dynamical hypothesisclasses. Raw trainable counts also differ from identifiable degrees: classical9 has981rawlogits with column/initialsoftmaxgauges; complexKraus andpurification parameters have normalization/unitaryKraus/statebasis gauges. No representationseparation follows from reporting450versus981rawparameters.

Exactrealification: R(Z)=[[ReZ,−ImZ],[ImZ,ReZ]]. Represent a density by R(rho)/2 to retain trace1; maps R(K) give identical probabilities and state dynamics. This real6×6model is constrained to the complex block subspace, not an unconstrainedrealPSD6model. It is a correctness identity, not a new competitor or evidence for quantumcomputationaladvantage.

F3 empirical decomposition is a chain identity on outputprobabilities. Lowparityerror does not prove an internalparitybit, andwithin-parityimprovement does not prove velocityinference. Classicalrecurrence, initialization oroptimization remain alternatives. These interpretations are unchanged by revieweracceptance.
