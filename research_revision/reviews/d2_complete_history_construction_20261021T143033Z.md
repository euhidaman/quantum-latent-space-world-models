# ACCEPT — D2 first mathematical construction gate, with explicit scope

UTC: 2026-10-21T14:30:33Z. Design mathematics only; no executable, numerical result, resource admission, or submission is accepted. D1 remains closed. No scientific numerical work was performed. I read the supplied paper text and inspected the actual PDF diagrams for Eqs. (13) and (17), rendering those two pages under reviews/.

## Decision

A fixed-horizon W/Y process tree **does permit causal conditional prediction with every observed/action slot populated, at polynomial cost and linear node count in the history length for fixed dimensions**. The low-order identity-cone argument does not establish this result; ordinary bottom-up contraction of the complete tree does. Conversely, the paper's expensive full-process fitting discussion does not make a single product-history likelihood exponentially expensive in history length.

This clears the first construction question sufficiently to specify a bounded correctness/profile package. It does not establish predictive usefulness, inexpensive learning at larger bond dimensions, constant-memory streaming, or a quantum advantage.

## 1. Explicit chronological fusion

Use physical Hilbert dimensions explicitly: coarse register S has dimension q, ancilla E has dimension k, tau is a normalized positive ancilla state. Define preparation J_tau(X)=X tensor tau and final partial trace T_E. Let A and B be the earlier and later child instruments. A direct realization of Eq. (13)'s chronological two-slot comb is

    F_Y(A,B) = T_E o G_post o B_tilde o G_mid o A_tilde o G_pre o J_tau,

where all three G maps are CPTP on S tensor E, and the tildes extend the child operations by an identity on the unacted-on register. Composition acts from right to left. These chronological names deliberately avoid ambiguity from extracted Lambda labels and misplaced daggers.

For the system-register convention proposed by the parent, take two unitaries V,W on S tensor E and

    F_W(A,B)(X)
      = Tr_E[ Ad(W†) o (B tensor Id_E) o Ad(W V†)
               o (A tensor Id_E) o Ad(V) (X tensor tau) ].

Here Ad(U)(Z)=U Z U†. The actual Eq. (17) circuit, read right to left, is U1, first fine intervention, U1†, U2, second fine intervention, U2†. Its fine interventions act on the lower/ancilla wire. Thus the formula above is a valid W construction, and for equal register dimensions it is precisely the same unrestricted construction after setting V=SWAP U1 and W=SWAP U2. If dimensions differ, or the permitted unitary family is restricted, that swap equivalence must not be assumed; retain the paper's wire assignment or specify the different family. The arbitrary CPTP chronological realization is the corresponding Y construction.

The coarse operation is CP and trace-nonincreasing when both child outcome operations are CP/TNI. If both children are CPTP, it is CPTP. Bilinearity implies that summing all paired outcomes gives the fusion of the two nonselective CPTP channels. For W,

    F_W(Id,Id)(X)=Tr_E[X tensor tau]=X.

This is the scale-consistency identity. It does not say F_W(A,B)=B o A for arbitrary children, nor that the coarse-graining operation is an inverse map on process tensors. In the paper's Liouville/link convention this is the instrument contraction W^T(A tensor B), with the wire ordering fixed as above; T is not a license to replace a link product by a physical adjoint channel.

There is also an explicit no-backward-signalling check: if B is CPTP, Tr F_W(A,B)(X) is independent of B and W, since the later unitary, B, and the intermediate unitary preserve total trace. The same argument applies to general Y. Nesting these chronological two-slot combs preserves the ordering of all leaves.

## 2. Classical actions, observations, and conditional forecasts

Fix a maximum horizon L=2^h and a single tree, root state rho_0, and node maps for that horizon. For a concrete finite observation alphabet, specify CP maps A_{y|a} such that C_a=sum_y A_{y|a} is CPTP for every allowed action. For example,

    A_{y|a}(X)=sum_mu K_{y,mu}(a) X K_{y,mu}(a)†,
    sum_{y,mu} K_{y,mu}(a)† K_{y,mu}(a)=I.

A useful explicit chronology is action channel followed by observation instrument, A_{y|a}=M_y o U_a. The actual protocol must match its simulator's chronology; y-before-action is a different declared model. Actions are externally selected controls, not random outcomes whose probabilities are fitted. The node maps must be fixed parameters or have an explicitly causal dependence; conditioning an ancestor map on future observed data destroys the construction's causal argument.

Fuse all leaf maps bottom-up to M_root. Then

    p(y_1:L | do(a_0:L-1)) = Tr[M_root(rho_0)].

This is a normalized causal law. For an observed prefix, use its selected instruments. For a future query, use the selected target outcome instrument and the **nonselective C_a** at intervening unobserved/missing outcomes under the declared actions. Divide the resulting scalar by the prefix probability Z>0. Summing the query outcomes recovers Z. Future slots after the latest queried outcome can be any CPTP completion without changing that probability. Identity completion is therefore legitimate for computing a prefix alone, but identity is generally **not** the correct substitution for an intervening unobserved measurement before a future query.

A continuous observation requires a normalized instrument density and an integral, not arbitrary positive weights for the observed sample. Normalizing the posterior branch after seeing one y does not by itself normalize the observation likelihood. Missingness that depends on the hidden state is itself evidence and requires its own declared instrument/event law.

Queries for individual future marginals do not require enumerating all possible intervening histories: their sums are already represented by C_a. Enumerating the entire joint distribution of all future outcomes still has exponential output size. Open-loop action plans fit the product-instrument contraction directly; outcome-adaptive future policies require their causal policy branches to be represented, rather than silently replaced by a fixed product plan.

The W identity alone does not make separately constructed trees of different heights prefix-consistent. Adding a root generally changes the effective state entering the old subtree. A fixed 128-slot tree with history and query positions defined within it avoids that particular assumption. Sliding-window resets, unlimited extrapolation, and changed tree heights need separate boundary/state and consistency definitions.

## 3. Complete-history cost, without a correlation-cone shortcut

For equal physical dimension q on child and coarse registers, a Liouville instrument is a q² by q² matrix, with q^4 complex entries. Vectorizing it yields a message of size m=q^4. A general bilinear fusion coefficient array has m³=q^12 complex entries:

    F(A,B)_i = sum_{j,k} C_{i,j,k} A_j B_k.

Consequently, a safe dense contraction bound for one fully populated L-leaf history is **O((L-1) q^12)** arithmetic, plus construction of node coefficients. Messages can be kept at fixed size q^4 throughout; concatenating Kraus lists and incurring exponential Kraus-rank growth is unnecessary. General Y has the same tree-topology bound at fixed dimensions; W mainly supplies additional identity cancellations. The paper's Liouville dimension is already squared: if D=q², the same bound is O(L D^6), not O(L q^6).

At q=2 a coefficient array has 4096 complex entries. At q=4 it has 16,777,216. Thus tractable in L is not a small-dimension-free cost claim. Factorized contractions through the small circuit may lower storage/arithmetic, but their actual order, intermediate sizes, gradients, and precomputation must be profiled; the dense coefficient bound is an explicit feasible construction, not an assertion of the optimal implementation.

A bottom-up pass evaluates all L-1 nodes. Untied node parameters or coefficient arrays cost O(L) storage; sharing within each scale costs O(log L) copies and full sharing O(1) copies, but sharing is a modelling restriction. Caching all subtree messages uses O(L q^4) message storage. After such a cache is built, changing one target leaf and recomputing its ancestor path costs O(q^12 log L); all outcome candidates or horizons multiply that query work unless further linear contractions are shared. Initial full-history loading remains O(L). A depth-first single evaluation can reduce message workspace, but is not the same as a reusable all-subtree query cache.

Training on a sampled complete sequence can differentiate this O(L)-node computation without enumerating outcomes or constructing the exponentially large full process tensor. It still pays for every active node, batch, optimizer update, circuit/coefficient construction, and autograd intermediate. Parameter changes invalidate cached learned messages. No logarithmic full-history training cost, constant-size sufficient recurrent state, or practical training-time advantage follows from the paper's one-instrument cone.

The warning in the paper's discussion about Sec. VI fitting an already available full process tensor concerns that objective and target representation. It is not a proof that sampled-trajectory likelihood training with the construction above is intractable. Conversely, sampled-trajectory training is an adaptation to be validated here, not an empirical result established by that fitting experiment.

## 4. What this first gate does and does not select

DeepSITH is a relevant classical multiscale-memory control, not merely an optional short-memory RNN replacement. Its supplied paper uses logarithmically spaced gamma-history filters and describes a Laplace-state realization; importantly, its reported implementation uses numerical convolution. A comparison must state which implementation and actual history/storage costs it uses rather than giving that baseline an unimplemented constant-memory advantage or handicap. A classical causal tree with comparable sharing and a competent chain/filter also distinguish multiscale geometry from complex/CP parameterization. These are design controls, not additional selected experiments in this review.

**One next action:** freeze one bounded construction-and-profile package for the explicit fusion above. It should compare complete-history bottom-up contraction against a small directly composed/enumerated comb; verify outcome normalization, all prefix marginals under changed future actions, nonselective missing-slot semantics, causal gradients, and one full prospective training/query workload with all slots populated. Freeze dimension, parameter sharing, horizon/boundaries, observation/action instrument and realistic independent-audit workload before execution. Do not substitute an identity-filled correlation benchmark for this gate. The mathematical construction is accepted; executable correctness and resource admission remain separate gates.

## Source bindings

- side_research_20261021/RESEARCH_NOTE.md: 0155f5eea1f27e15f5d94e9e6bb62a1eae1481b8f0a524c08e919db60bbf5ab6.
- Dowling et al., PRX14,041018 (2024), supplied PDF: de83af83920bedc148d800a2710024a27d07537b9776d9c2e7baf78e9c50043f; supplied text: 7161ac9a32fda941ebe05978dcfecc8dff3defb308cd9cada5a679b57a7abd49. Read Secs. II–IV, VI.B/C, discussion, Appendix C; actual PDF pp.6/8 resolve Eq13/17 wire convention. Primary: https://doi.org/10.1103/PhysRevX.14.041018 .
- Jacques et al., DeepSITH, NeurIPS2021, supplied PDF: e09b72571ecd7b2f2124a4ba978017a4f9811fbad9599466685d225a327189e7; text: 689b677bfb671997455426fc0d6fa40d324a55805ec7312ad87890f76eeb34e2. Secs.1.1–1.2, Eqs.1–4. Primary: https://proceedings.neurips.cc/paper_files/paper/2021/file/e7dfca01f394755c11f853602cb2608a-Paper.pdf .

No new job, model run, download, budget mutation, or D1 extension occurred in this review.
