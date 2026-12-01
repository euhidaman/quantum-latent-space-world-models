# ACCEPT — prospective rounding algebra, with numerical and scope qualifications

UTC: 2026-10-21T05:44:10.216227+00:00

- portfolio_v2/recurrent_compression/DERIVATION_DRAFT.md: `910571801e90055c35696c72b30e0b2626d4e1f2d969ad19a50b12e10a533523`
- portfolio_v2/recurrent_compression/CLASSICAL_COMPETENCE.md: `6c1383f5a4ed0cb9f7770c4a3439c1c3c3dd3c4f7ec65a8f9c0d89fd1be70e35`

The canonical left-QR/right-SVD construction is mathematically sound. At each right-to-left cut, the untouched left map and already processed right map must remain isometries. With discarded norms measured on the current unnormalized factor and no intermediate rescaling, each local global-factor change has norm d_i. Triangle inequality yields ||X-Y||≤sum d_i. For normalized X and nonzero Y, reverse triangle inequality then gives ||X-Y/||Y||||≤2 sum d_i. Cauchy–Schwarz applied to joint physical/auxiliary squared amplitudes gives TV≤that factor distance; marginalizing auxiliary labels contracts it. Therefore min(1,2 sum d_i) is valid in exact arithmetic. It need not be tight or informative.

Qualification before an executable protocol: calling raw floating-point discarded norms a numerical certificate is too strong without accounting for QR/SVD reconstruction and orthogonality residuals, normalization error, and their propagation. Either call the result an exact-arithmetic bound evaluated numerically and audit residuals plus dense small-instance inequality, or provide explicit residual/error allowances. No disputed published constant is required. This qualification does not reject the construction or require interval arithmetic for an engineering comparison.

The per-x Gram refactorization preserves decoded q, not the full density or the original global factor. Comparing rounding with its own post-refactorization input is therefore correct. It is an algorithmic choice affecting later bond approximation. Auxiliary labels must stay grouped with their own physical sites throughout canonicalization. Global normalization must occur only where declared; otherwise discarded norms require scale conversion. No normalized output is defined for a zero retained factor.

The rare-evidence caveat is correct: prediction contracts TV, conditioning need not. Summing these local bounds without evidence-dependent amplification is not a global filter certificate. A tiny local discarded norm also cannot establish prediction utility by itself.

The classical competence note correctly retains exact n4 filtering (1296 FP64 values) and an own-prior positive mixture with exact local dynamics and deterministic branch pruning. Coalescing should mean mathematically identical components, not an undeclared approximate-merging tolerance. Tree/probability-chain context and differing correlation families remain relevant; superiority over one mixture would not isolate a quantum mechanism. Conversely these established classical ingredients do not preclude useful recurrent adaptation or a bounded empirical tradeoff.

One wording correction is advisable: the opening sentence “not an extension until their failed criteria pass” could suggest that F3/F4/J4 must be rescued. Say instead that this is a separate prospective question and does not reopen or reverse those fixed dispositions. No such pass is a mathematical prerequisite.

Highest-priority conditional next question remains one fixed owned-prior recurrent compression comparison against exact and positive-mixture controls, only if J6 confirms its operational costs and a protocol specifies canonical residual checks, normalization handling, strong classical implementation, retained-state versus temporary-workspace accounting, and informative predeclared conditions. No rank search, learning campaign, submission or new workload is accepted here. No numerical computation was performed in this review.
