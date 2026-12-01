# Prospective finite-block information capacity diagnostic

UTC: 2026-10-20T10:48:49.779536+00:00
Verdict: **ACCEPT the mathematical question and bounded design direction; exact executable review remains required.** This is not submission acceptance.

Process reference: portfolio_v1/filter/process.py SHA256 `d1c4c6119249309654834104723ab4fc4ae18f7219af0558df79b40c3dbe558b`. Proposal inspected from the parent message: exact stationary neutral-action block distributions for L=1,2,3,4, primary L4; certify I(past;future)>ln3 if possible; no fitting or F4 changes. No numerical experiment performed in this review.

## Mathematical validity

Let H be a fully observed length-L past block and F the immediately following, disjoint length-L future block, with every action fixed to neutral. In any d-dimensional normalized quantum instrument realizing their joint law, the past prepares ensemble {p(h),rho_h}. For each future word f, composition of its completely positive outcome maps has effect E_f=K_f^*(I); completeness gives E_f≥0 and sum_f E_f=I. Thus p(f|h)=tr(E_f rho_h) is a single POVM on the boundary memory. The Holevo bound yields I(H;F)≤χ≤ln d in nats.

This requires the d-dimensional density matrix to be the entire persistent state crossing the boundary. Exclude uncounted persistent classical registers, past-dependent externally selected future instruments, shared environment memory or adaptive action policies carrying history. Fresh per-step environments used to implement a channel are allowed. The actual fixed-action HQMM instrument family meets these memory assumptions. A deterministic time-dependent but history-independent future schedule also defines a POVM, so no stationarity of the candidate quantum state itself needs to be assumed.

The known classical process can be initialized in its exact uniform stationary8-state quotient and fully observed over2L outputs. These are population probabilities under a fixed action intervention, not empirical learned predictions or the masked-history score. If a certified lower bound for I exceeds a certified upper bound for ln3, exact complex3 realization is impossible. The Hankel result d≥3 was only necessary, so a stronger d≥4 obstruction is consistent with it.

Primary support: Preskill, *Quantum Shannon Theory*, arXiv:1604.07450v5 (8 July2025), §10.6.2 Eqs10.211–10.214 and §10.6.3 explicitly give accessible-information≤Holevoχ and χ≤log2d ([primary author text](https://arxiv.org/pdf/1604.07450v5)). Convert both sides to natural logarithms consistently. The block-instrument application above is our derivation.

## Required frozen design and independent audit

1. Freeze all four L values with L4 primary before any numerical result. No adaptive enlargement if L4 is inconclusive. Bound enumeration by4^8=65536 full words.
2. Use exact rational/integer probabilities. Here each outcome-transition matrix has denominator800: velocity weights9/10 or1/10 times emission77/80 or1/80. Uniform initial mass1/8 yields common length-n denominator8·800^n. Verify nonnegativity, exact total probability, exact stationarity, and exact agreement of row/column marginalization with separately generated length-L distributions.
3. Use a proved outward error enclosure for logarithms, products, sums and subtraction, including ln3. Arbitrary precision or agreement at two precisions alone is **not** interval certification. Directed interval arithmetic or explicit analytic log-series remainder plus controlled arithmetic are acceptable. Freeze precision and failure/inconclusive handling; do not round to float before the strict comparison.
4. Audit probabilities with a genuinely separate recurrence/formulation and information with an independent reduction, e.g. entropy H(H)+H(F)−H(H,F) versus the log-ratio sum. Verify exact distribution equality before trusting overlapping MI intervals. Include independent/fully correlated small fixtures and log-bound edge cases. Report interval widths, endpoints, arithmetic implementation/version and source/output hashes.
5. Declare positive obstruction only when lower_MI>upper_ln3; overlapping intervals mean inconclusive. A value below ln3 does not construct a valid d3 instrument or establish its capacity. L monotonicity and I≤ln8 are useful consistency checks, not substitutes for the bound calculation.

## Usefulness, costs and limits

This is justified as a small independent capacity question while F4 queues, because it can prevent interpreting a complex3-versus-real4 control as equivalent exact capacity. It does not depend on or alter F4's outcomes. It cannot by itself establish a nonzero lower bound on the particular finite masked evaluation KL, explain optimization trajectories, or demonstrate quantum benefit. A favorable quantum compression conclusion remains unsupported.

Proposed120s oneCPU producer plus60s oneCPU audit costs0GPUh/0.05CPUh requested. Freeze a finite inclusive milestone cap and reserve the audit before permitting computation; current global budget and one-CPU concurrency ceiling still apply. Runtime feasibility and genuine certification implementation require exact source/package review. No extra agent, fitting, assets, or numerical work is authorized by this note. This is the one prioritized independent capacity diagnostic; retain F4 as its separate already-approved learning question.

Next review: frozen proof/protocol/executable for this diagnostic, or F4 state/result/failure change under its existing cadence.
