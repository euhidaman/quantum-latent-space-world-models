# Research portfolio — 2026-10-20

## Thesis and evidence boundary

**Proposed contribution, not established:** a resource-characterized observation-conditioned structured belief core for action-conditioned prediction under occlusion, tested against classical filters with identical information and predictive objectives.

Current evidence establishes executable baselines and negative feasibility findings, not useful learned-core prediction, novelty or SOTA. Dense purified and classical cores lose to persistence; longer classical optimization and frozen-head refits did not repair development competence. The original foundations principally concern joint probabilistic beliefs, whereas the implemented dense core is unitary deterministic feature regression without observation updates. Failure of that implementation does not refute all density filtering or tensor beliefs. Historical results and thresholds remain unchanged.

## Selected portfolio (priority order)

| Direction | Problem / mechanism | Classical explanation and decisive control | Novelty / feasibility / disposition |
|---|---|---|---|
| F: observation-conditioned density filtering | Retain ambiguous hidden dynamics through observation gaps; complete positive instruments give normalized outcome probabilities and Bayesian-style state updates | Ordinary finite-state filtering, recurrence or normalization; compare exact Bayes, learned HMM at state-DOF and expanded capacity, GRU; outcome NLL/Brier and open-loop gap predictions | HQMM already supplies instruments; no claim of inventing filtering. Active design/implementation priority. Begin a separately specified classical causal simulator, not quantum-generated-only sequences; then sensor/visual integration only if informative |
| J: locally purified joint belief | Compress correlated object futures while preserving positive probabilities and local evidence updates | Ordinary low rank, mixtures, nonnegative TT and autoregression; measure joint likelihood/error and actual latency/storage, not only marginals | Glasser rank results and locally purified simulation are prior work. Active mathematical/design record, no training reservation yet. Needs a dynamic correlated task rather than repeating the accepted auxiliary pilot or static kernel fitting |
| U: unitary/complex feature transition | Long-term norm-preserving memory | Exact real blocks, orthogonal recurrence, normalization and decoder capacity | Parked: direct UWM-JEPA/QSWM overlap, unitary spectra cannot express general dissipation, existing competence failures. Reopen only for a specific mechanistic discriminator; no generic retry |

F ranks highest for practical motivation and falsifiability, moderate implementation feasibility and currently low demonstrated novelty. J offers a different compression mechanism but needs stronger task justification and cost accounting; it is not a second set of F hyperparameters. U has the weakest immediate evidence. This is a manageable portfolio, not a mandatory sweep.

## Independent infrastructure experiment G

The Wall initial-frame-calibrated gain screen tests whether visual displacement and stored-state displacement favor different action gains. It is independent of F's causal simulator. Budget0GPU/.10CPU inclusive, planned.05CPU. Exact protocol/code review required. A positive screen cannot identify the historical exporter or authorize silent relabeling; an inconclusive result closes this particular explanation without moving thresholds.

## F mathematical proposal

For actions a and categorical sensor outcomes y, define Kraus blocks K[a,y,k] with sum_y,k K†K=I for each a. State rho is PSD, trace1, d²−1 real DOF (stored dense complex d² entries). Predict p(y|history,a)=tr(sum_k K rho K†); after observing y normalize that same map. During missing observations apply the sum over y; future labels never enter rollout. Training is observed-sequence NLL, not a neural decoder masquerading as a likelihood. A stacked thin QR can enforce completeness, but phase/gauge and gradient stability require explicit checks. For m outcomes and r Kraus blocks, dense cost O(m r d³) per step and O(m r d²) operators per action; QR similar cubic scaling. Similarity/unitary gauge makes coordinates nonidentifiable. Real block representation doubles matrix side and exactly reproduces complex operations; no computational quantum advantage is implied.

Hypothesis: finite-dimensional positive instruments can offer a useful predictive memory/optimization tradeoff, not exceed correctly specified Bayes risk. Falsifier: matched classical controls dominate accuracy/cost across paired seeds, or performance only appears on quantum-generated teacher data. A known classical partially observed controlled process supplies oracle conditional distributions and independent trajectories; learning competence and missing-observation behavior precede visual claims. Initialization retention, information access, effective state size, actual storage and tuning must all be reported.

## J mathematical proposal

rho=XX†/||X||F² with X represented as a locally purified chain. Joint configuration probabilities are diagonal entries; local likelihood multiplication is exact Bayes before truncation. Truncating X preserves positivity but can change dynamics and rare-event probabilities. Rank separation is established prior mathematics, not an empirical world-model advantage. Proposed discriminator: dynamic correlated-object beliefs under occlusion, compare error-vs-measured-resource frontiers against nonnegative TT and exact enumerated Bayes. First derive representable transition/update families and a meaningful task; no fitting until those are concrete. Failure to justify a dynamic dependency retires this branch rather than turning static distribution fitting into the final objective.

## Path to a paper

Track A is controlled mechanism evidence. Track B remains the recognized benchmark protocol in EXPERIMENT_PLAN.md (visual prediction and planning only with matched downstream planner/evaluation). Synthetic tasks are not SOTA benchmarks. Approved assets support Wall engineering; known Wall export semantics and adequate independent evaluation remain unresolved. New assets need explicit approval. Main-track novelty requires a specific method or empirical insight beyond known HQMM/TN constructions and current overlapping world models. No positive abstract or submission-ready claim.

Each experiment receives a frozen protocol, finite nested cap, immutable snapshot, prerequisite/result bindings and independent review. Global budget and closure reserve govern continuation; no fixed round counter. Current global balance before new work3.699444444GPUh/11.005833333CPUh. Live ledger is authoritative.
