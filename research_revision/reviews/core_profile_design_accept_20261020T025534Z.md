# Independent core-profile design review

UTC: 2026-10-20T02:55:34.578446+00:00

Verdict: **ACCEPT — design for implementation only.** No implementation or job has been accepted by this design review. Exact executable packages, dual-budget guards, CPU correctness results and subsequent GPU package remain separate gates.

## Evidence and assessment

I read the explicit new user authorization, current constraints, ledger and both frozen design files. Their hashes match the frozen design manifest; exact read-buffer hashes are in the companion JSON. No training, model execution, scheduler change or source edit was performed.

The proposed dependency directly advances the latent-core objective: the recurrent state and its decoder supply every future prediction, with only the initial encoder representation/proprioception and grouped actions available to inference. Removing all cached host predictions and predictor imports addresses the previous auxiliary architecture's central limitation. A sanitized four-training-window bundle, distinct loss targets, poisoned-discarded-input checks and exact argument rejection are appropriate leakage guards. Implementation review must follow the entire call/data path; an API signature or AST check alone cannot establish absence of leakage. Cached frozen-encoder provenance is acceptable here and excludes encoder cost from the profile.

The algebra is internally consistent. For normalized complex A, AA† is positive semidefinite with trace one; a skew-Hermitian generator produces a unitary update preserving this density's spectrum/rank. Real skew-symmetric generators yield orthogonal real updates. I independently counted the ring construction: all 256 unordered edges are distinct (offsets 1..8 on 32 vertices never overlap their reverse offsets 24..31). Its basis is linearly independent because each edge has unique matrix support. The purified basis has 16+120+120=256 real linearly independent skew-Hermitian matrices. Realification doubles complex Frobenius norm squared, so the stated basis norms match in ambient real matrix space. I independently recomputed **72,482 trainable real parameters per arm**.

The common 128-real-scalar initial state, bridge, decoder and zero-initialized action heads give identical initial outputs and identity transitions for both arms. The 50-step state/perturbation-distance test directly addresses the prior initialization memory-retention difference. Nonzero-generator fixtures and post-update action-response checks prevent an identity-only implementation from satisfying the full gate. Both transition families also preserve Euclidean distances between states under the same fixed action sequence in exact arithmetic; numerical normalization requires the stated tolerance.

The proposed CPU oracles, selected finite differences, nonzero CPU/GPU references, prefix/repeat checks, shape checks and checkpoint round trip are meaningful. CPU dense fixtures must use double precision for the 1e-9 tolerance. Action sensitivity should be measured on an informative nonzero fixture and decoded outputs as well as state; global phase or another invisible direction must not be the sole fixture. Report the anticipated zero upstream hidden-head gradient at initialization and distinguish it from an incorrectly disconnected transition head. No acceptance threshold may be adjusted after results.

## Limits to retain in implementation and report

- Equal scalar counts and ambient generator norms do not equate effective capacity, Jacobian norms, reachable dynamics or optimization difficulty. In particular, the purified generator includes the iI global-phase direction: A -> exp(i theta) A leaves rho and every decoder output unchanged. Right-unitary purification gauge likewise leaves rho unchanged. Thus 256 linearly independent generator matrices do not mean 256 independently observable transition directions. Record this caveat and gradient/null-direction diagnostics; no architecture redesign is required for this correctness/profile milestone.
- The readout observes only the 16 diagonal probabilities. Off-diagonal information can influence later probabilities through mixing but is not directly decoded. Unitary evolution preserves density eigenvalues, and the classical orthogonal control has its own restrictions. Neither is a general dissipative world model or evidence-update mechanism.
- The positional patch decoder is a new small spatial decoder; it is not the original frozen predictor and no reconstruction quality is established by these checks. Four cached training windows and thirteen updates per arm cannot establish useful prediction quality, generalization, advantage, or scaling.
- Alternate arm order and synchronized full-step timings are suitable for this bounded profile. Preserve raw times and identify both-model residency and input/optimizer allocations. Report measured costs, not a claim of isolated end-to-end planner speed.

## Cost and execution gates

The user authorizes at most **0.25 H100 GPU-hours / 0.55 CPU core-hours** for this milestone inside the unchanged global 4/12 budget, including failures/retries. Current ledger has no reservation: global remaining GPU 3.9477777778 hours, CPU 11.6283333333 core-hours. Planned CPU 1 core x 3 minutes plus GPU 1 H100 / 2 cores x 5 minutes requests **0.0833333333 GPU-hours / 0.2166666667 CPU core-hours**, within both limits. The durations are reasonable bounded first-integration requests; contingency is not an authorized uncontrolled retry loop.

Before any submission, require exact code/config/data/package hashes, fail-closed milestone and global budget reservation/reconciliation, concurrency one, fresh eligibility/test-only on approved base partitions, and existing approved automatic routing only. CPU outputs/accounting and independent review must pass before the GPU job. Preserve completed auxiliary outputs and all failures. No new download, full training campaign or expanded comparison is covered.

## One prioritized next hypothesis

**The proposed host-free recurrent graph can pass causal/action/gradient invariants with initial memory retention matched, at a measurable bounded cost.** The classical explanation is ordinary orthogonal recurrent dynamics with matched initialization and common decoder; no quantum-specific benefit is presumed. A decoded output independent of actions after informative nonzero fixtures/updates, future-target dependence, mismatched initial memory, invalid density or failed gradients falsifies the engineering hypothesis. The smallest fair comparison is exactly these two arms, four predeclared training windows, seed 17, CPU checks then the 13-update/5-forward profile. Planned requested cost is the amount above; this milestone is explicitly approved. Further training remains unapproved pending the later concrete proposal.

Next review: promptly when the immutable CPU implementation/submission package and budget-guard tests are ready; no active job requires a timed cadence at this decision point. Once a job queues/runs, review state changes/results promptly and at most 30 minutes between active-job reviews coordinated by the parent.
