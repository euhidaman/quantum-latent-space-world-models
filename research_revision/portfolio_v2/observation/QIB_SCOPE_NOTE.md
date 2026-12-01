# Information-bottleneck scope and a predictive readout check

20 October 2026. Primary-literature assessment plus derivation; no numerical run, no new research claim. Independent mathematical/source review ACCEPT: reviews/portfolio_qib_scope_math_accept_20261020T190856Z.md. F3 remains frozen and queued; this note does not change its experiment.

## Primary-source conflict: do not adopt a blanket impossibility claim

Grimsmo and Still, *Quantum Predictive Filtering*, PRA94:012338(2016), arXiv1510.01023v1, DOI10.1103/PhysRevA.94.012338. [Primary](https://arxiv.org/html/1510.01023v1), §II equation16, §III.2 and AppendixB.2: objective trades I(M:R) against I(M:Y); the paper claims a classical optimum for a diagonal source/classical relevance channel. §III.2 explicitly distinguishes this resource from the memory entropy used by Gu. **Do not treat its no-advantage claim as settled:** the later source below challenges its proof. Neither formulation measures GPU bytes or neural learnability.

Hayashi and Yang, *Efficient algorithms for quantum information bottleneck*, Quantum7:936(2023), arXiv2208.10342v2, DOI10.22331/q-2023-03-02-936. [Primary PDF](https://arxiv.org/pdf/2208.10342v2), §3 Remark4 and §4 Lemmas6–7: fixed-dimension quantum versus diagonal-classical encodings can differ even for classical input/target. Their objective is (1−alpha)H(T)+alpha I(T:X)−beta I(T:Y). The retrieved PDF text of the Lemma6 construction shows a phase independent of basis index (publisher rendering not independently verified), which alone cannot yield a maximally mixed average. The explicit construction below verifies the relevant alpha=1 example without relying on that expression. No claim of disproving the lemma. The algorithm's conditional objective descent (§2.4,A1) is not a guarantee of global optimum or world-model training success.

## Derived finite example (ordinary algebra; not novel)

Let Y=X be uniform on {0,1,2}. Encode j as psi_j=(|0>+exp(2pi i j/3)|1>)/sqrt(2), rho_j=psi_j psi_j^dagger. The three phases sum to zero, so mean rho=I/2. Each rho_j is pure. Consequently I(X:T)=I(Y:T)=ln2 and, for alpha=1 and beta>1, f=(1−beta)ln2.

For a classical two-symbol stochastic code, I(Y:T)=I(X:T). Mutual information is convex in the channel at fixed input law, so its maximum is attained at a deterministic channel; among partitions of three equiprobable symbols into two outputs, the maximum is binary entropy H(1/3,2/3). Hence f_classical_min=(1−beta)H(1/3,2/3) > f_quantum. This is a restriction to two classical symbols versus a two-dimensional physical quantum system. It is not comparison with an arbitrary real-valued vector of equal software storage.

Now ask a distinct prediction question: recover the realized Y from a *single* encoded physical state using a three-outcome POVM. For any E_j>=0 with sum E_j=I, success=(1/3)sum tr(E_j rho_j)<= (1/3)sum tr(E_j)=2/3, because rho_j<=I. Equality is attained by E_j=(2/3)rho_j, since sum rho_j=3I/2. A deterministic classical two-symbol code also succeeds with probability2/3. Thus a strict QIB objective gap need not imply a strict classification-accuracy gap even in this example. This does not establish equality for all losses, measurements, multiple copies or communication settings.

A software implementation storing psi_j or rho_j can inspect its numbers directly; it is not constrained to one physical POVM sample. The comparison then changes, and classical numeric encodings can also store three distinguishable values. Entropic information, physical system dimension, accessible measurement performance and array bytes are separate resources.

## Connection to an actual recurrent world model

A fitted history code is not automatically recursively maintainable. Suppose finite histories h have density codes rho_h and desired unnormalized successors tau_hay=p(y|h,a)rho_hay. A common *linear* instrument E_ay can exist only if every real linear relation on the Hermitian span, sum_h c_h rho_h=0 also obeys sum_h c_h tau_hay=0. Conversely, preservation of all such relations defines a well-defined linear map on the span of the input codes. Extension to a completely positive map on the full matrix algebra and sum_y E_ay trace preservation require additional conditions. This is a derived linear-algebra prerequisite, not a sufficient physical-realizability theorem.

Prospective bridge: before training a density-history compressor on visual outcomes, test predictive quality together with recurrent closure, an explicit readout and actual storage. Compare a classical compressed belief/PSR with equivalent information and numerical state budget. A code with good static information scores but poor causal update is not a useful world-model core. This remains a design dependency; no new fitting or numerical experiment is selected merely to reproduce the finite example.
