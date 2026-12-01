# Common observable initialization: prospective derivation, not a selected experiment

20 October 2026. This note creates no training reservation. F9 output audit and
result review remain prerequisites for choosing the next experiment. Generic
HQMM learning and classical embeddings are established prior work
(Srinivasan–Gordon–Boots, AISTATS2018, §3; Adhikary et al., AISTATS2020).
The construction below is a proposed experimental control, not a novelty claim.

## Why a new control would be needed

F2 initialized a near-reset classical instrument against a density filter with
different observable retention. F8 now supplies a competent classical EM
comparator. Neither matching parameter counts nor matching one output-TV
statistic resolves initial predictive-law differences. Any new comparison must
also respect F5: d=3 cannot exactly realize this process when the density is the
whole persistent memory. d=4 sufficiency is not established.

## A shared initial law for complex and real positive instruments

Partition a d-dimensional space into two nonempty orthogonal groups, with
projectors P0,P1 summing to I. Choose strictly positive categorical columns
e[y,g] satisfying sum_y e[y,g]=1. Set E_y=sum_g e[y,g] P_g.
For each action a and branch k choose a block-diagonal unitary U[a,k] commuting
with both projectors and weights w[k]>0, sum_k w[k]=1. Define

    K[a,y,k] = sqrt(w[k]) sqrt(E_y) U[a,k].

**Derived:** sum_y,k K†K=I. Each outcome map is completely positive. For any
density rho, including states with cross-group coherence,

    tr(P_g Phi[a,y](rho)) = e[y,g] tr(P_g rho).

Consequently the output probability is sum_g e[y,g] q[g], where q[g]=tr(P_g rho).
An observed y updates q by ordinary Bayes; a missing observation leaves q
unchanged. Equal initial q yields the *same entire observable process* for
every action sequence, outcome history and missingness pattern across all
such models. This is a static two-component categorical mixture, not a
simulator-informed transition or an already competent model.

The same construction with real orthogonal U and real PSD rho has that law.
A classical state partition with column-stochastic within-group transitions
and joint output operators L[a,y]=diag(e[y,group(i)]) T[a] also realizes it.
These statements are exact algebra under their hypotheses; no numerical
test has yet been run.

## What this does and does not control

It controls the complete initial observable law, including every observable
retention probe, rather than one scalar. It does **not** match unobservable
internal state trajectories, gradients, conditioning, effective capacity or
learning speed. Those differences could themselves be ordinary optimization
advantages. The mixture prior may be a poor initialization for the rotating
process; it is not selected from its fitted results.

Care is needed to avoid symmetry traps. A completely block-diagonal initial
rho and operators can give zero first-order cross-block gradients. A proposed
full-rank initialization epsilon I/d+(1-epsilon)|v><v| with nonzero components
in both groups supplies cross-group coherence. Equal-size groups and uniform
|v_i| give q=(1/2,1/2). Generic complex within-group unitaries can avoid the
trivially real invariant subspace; this does not guarantee useful gradients.
Real and complex initializations must be checked explicitly. No noise floor,
perturbation, restart or learning-rate adjustment should be added after seeing
outcomes without a new frozen protocol.

## Decision value required before implementation

The static-mixture version has a serious classical-control limitation:
cross-group transitions are exactly zero. Finite softmax parameters cannot
represent those zeros, and EM preserves them. Using it unchanged would
handicap the classical family. It is therefore **not an executable proposal**.

One possible correction is a shared, strictly mixing two-group process.
For equal-size groups, let S exchange them and use branches U[a,k] S^b with
b in {0,1}, weights w[k] t[b], t=(1-eta,eta), 0<eta<1. Their instruments
remain complete, and group masses become

    q_minus = ((1-eta) I + eta X) q,
    q_after[g] proportional to e[y,g] q_minus[g].

Thus all models implement the same ordinary two-state HMM at initialization.
Classical transitions can have strictly positive entries within *and between*
groups, with column group sums fixed to this 2x2 transition. They then admit
finite logits and need not inherit an EM zero-support trap. Initial laws still
match for every history, while internal dynamics and gradient geometry need
not. This extension also requires numerical and independent mathematical
review before use; selecting eta after looking at fitting outcomes would
turn it into tuning, not a predeclared control.

A possible test would ask whether a capacity-correct small density filter
learns a better accuracy/cost tradeoff than real-PSD recurrence and a competent
classical instrument when all start from the common observable law. The saved
EM control remains a practical reference, with its different fitting procedure
disclosed. A real-PSD control may require a larger matrix to match intrinsic
state dimension; a classical simplex can match dimension with more operator
parameters. Report all these differences and measured costs rather than claim
perfect fairness.

This would still be a feasibility experiment on a classical controlled
categorical simulator. It cannot establish visual usefulness, planning,
novelty, quantum speedup or a general memory advantage. Before selecting it,
specify the exact claimed resource advantage and continuation criterion,
check closest prior work, and obtain independent review. A generic parameter
sweep or another weak-classical comparison would not justify the run.
