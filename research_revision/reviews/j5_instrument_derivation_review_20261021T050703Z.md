# REVISE — narrow J5 scaling correction; construction supported

UTC: 2026-10-21T05:07:03.993824+00:00
Source `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/joint_instrument/DERIVATION.md`, SHA256 `a036675de81403edb6fa104ed7735defecdb213bda16e0a80a1db717546ff8f0`. Mathematical/design inspection only; no numerical execution, source edits or executable approval.

## Correct construction

Local stochastic translations append the noise label to a purification and reproduce the classical diagonal law. Independent Bernoulli detections, constrained to the observed occupancy counts, sum to the product-binomial J3 likelihood. Keeping each local detection label in the auxiliary index is essential: sum probabilities over branches, not amplitudes before squaring. For a fixed x,d there is one admissible automaton path, so it introduces no coherent path multiplicity. The declared Kraus completeness and normalized Bayesian posterior follow; impossible outcomes have zero mass and must not be normalized.

The direct nonnegative probability-core update can use exactly the same count automaton with Bernoulli weights summed over d and no auxiliary doubling. This is a necessary strong classical comparator. The branch instrument is generally not the same full density update as a single sqrt-likelihood operator. Its exact diagonal and all J3 observable predictions agree, because the subsequent permutation/diagonal model is insensitive to coherences; later approximation quality may differ. Missing frames skip conditioning under the stated inference convention.

Sequential normalization/count readout and the single normalized orthogonal-projection TV<=sqrt(delta) derivation are valid with the stated canonical/global-environment assumptions. It is a single-step bound; raw-core SVD loss without appropriate environments is not certified delta, and normalized conditioning can amplify prior error. Local auxiliary growth is a construction cost, not an intrinsic information lower bound.

## Required correction

For the declared fixed SIX sensor cells, the statement that the count-state width is exponential for large distinct observed counts is misleading. B_y=product_c(y_c+1)<= (1+sum(y)/6)^6 <=(1+n/6)^6 by AM–GM. It is polynomial in n for fixed six cells; the valid 2^n bound is loose. Exponential width with n distinct detected cells concerns a different scaling regime where the number of cells grows with n. Similarly complete physical occupancy output count choose(n+5,5) is O(n^5) for fixed six cells. Dense physical state count6^n still is exponential, and repeated rank multiplication/auxiliary growth remains a real difficulty. State both regimes explicitly rather than using the loose upper bound as a lower bound or unavoidable barrier.

## One useful next check, with prerequisites

A fixed one/two-transition exact correctness/profile fixture is informative as a real implementation dependency, provided it actually runs the compact contractions and compares to independent dense reference. It can establish the sensor/action interface and intermediate costs; it cannot establish comparative predictive performance because both exact constructions must agree. No compression or learning sweep is recommended here.

Before freezing its protocol: specify initial core ranks/auxiliary sizes, all fixed y branches and reachable per-cut count-state sets, maximum ranks after both transitions, contraction order and pre-allocation byte/work bounds. The naive upper r multiplied twice by16 with auxiliary36 is not a runtime estimate; double-layer contraction cost matters even if cores fit in RAM. Do not construct explicit r^4 transfer matrices. Enumerating the full sensor law involves choose(n+6,6) possible detected-count vectors (210 at n4), so freeze whether that check uses contractions or independent scalar/reference reductions and include it in the workload.

Include at least one joint/collision fixture that exercises multiple latent detection assignments, unequal cell detection rates, missing versus observed all-zero counts, impossible outcomes, nontrivial identity actions and two-step owned-state composition. Verify all-outcome normalization and dense/direct/purified predictive agreement; no exact-posterior replacement between steps. Save actual core/auxiliary/count widths, bytes, contraction peaks and elapsed time. The classical comparison should begin with explicitly nonnegative cores when claiming corewise nonnegativity; a signed probability TT with positive decoded density is a different representation condition. Numerical tolerances, resource request and failure handling require a separate protocol/exact-package review.

## Prior and report interpretation

Primary records support established locally purified positivity techniques ([Werner et al.](https://arxiv.org/abs/1412.5746v2)) and the uniform/infinite-sequence scope of tensor-network/stochastic-process equivalences ([Adhikary et al.](https://proceedings.mlr.press/v130/adhikary21a.html)). They do not establish sensor-specific efficiency or novelty. The new construction is a legitimate adaptation to test, not disqualified by those ingredients; its value depends on useful recurrent accuracy/cost.

J4 REPORT.md SHA256 `58267b31dfc20935fb216143f847c1ea112cf081c4828e032fcc6d9bd30ec46f` is consistent with the accepted evidence: primary false, root2/direct2 seed variation retained, tree comparison and rank4 context scoped, no operational memory or family-level claim. Its description of useful joint compression is limited to the tested snapshot approximation. No correction to the J4 result or threshold is needed.
