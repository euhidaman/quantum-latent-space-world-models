# J2a: sequential positive-compression regime diagnostic

Prospective, 20October2026. New question/namespace; no F12 refit. Known classical dynamics, no new external assets or fitted model. Does square-root tensor compression retain useful joint forecasts as system size, interactions and observation gaps change, and where is predictive-aware refinement needed?

## Process and causal access

Binary chain x∈{0,1}^n, n=4,8,12. Independent initial bits P(x_i=1)=.2+.6*i/(n−1). For each t an action i∈{0,...,n−2} is uniformly generated. With probability c∈{0,.8}, update x_(i+1)←x_(i+1) XOR x_i; then independently flip each bit with probability .03. This is a classical controlled stochastic permutation/noise process. No quantum-generated teacher. All arms know the same transition and prior; learning and sample-efficiency are NOT tested.

Observed binary sensor at step t: if t even, bit i; if t odd, parity x_i XOR x_(i+1); error probability .1. Actions are recorded before transition. Observations refer to post-transition state. Gap0 means all sensors available. Compare full observations and an8-step gap t=8..15.24steps. Same underlying realization across gap masks; future targets never enter filtering. Three generation seeds1701,2901,4301, four trajectories each condition,12independent trajectories per size/coupling cell. Matched masks are paired, not independent. All are exploratory, no protected or historical validation accessed.

## Arms

1. Dense exact Bayes oracle.
2. Real positive-square-root TT-SVD, fixed maximum bonds2 and4; reconstruct squared amplitude and normalize after every observation/missing update.
3. Signed direct-probability TT-SVD, same bonds2/4; reconstruct, clip negatives to0 and normalize. Record negative mass. This is a diagnostic compression control, not globally nonnegative TT cores.
4. Product-of-marginals projection after every step.
5. Bootstrap particle filter128 and512particles, known transitions, resample systematically after available observations; no resampling during gaps. Keep particle states and weights.

All scored distributions use q_score=(1−1e-10)q+1e-10/number_of_outcomes, after native projection/normalization. This is scoring support only, applied equally to every arm including oracle; no defensive term enters recurrence. Report zero-support counts and minimum native probability. Signed TT: reconstruct raw vector, record sum of absolute negative entries, clip at0, then normalize; zero/nonfinite mass is a failure, not silently repaired. Product projection multiplies normalized one-bit marginals. Particles start from prior, propagate stochastic transitions, weight by current available sensor, systematic-resample every observed step; no weighting/resampling in gaps. Histogram represents their native posterior. Each approximate arm recurs from ITS OWN previous posterior/particles; oracle never resets an approximate arm.

TT-SVD uses FP64, deterministic cut ordering x0,...,x_(n−1), truncates via standard sequential SVD without tuning signs/phases. Same maximumrank yields same fixed core shapes and counts across root/direct arms. This is one amplitude gauge and no local-purification auxiliary dimension. No general Born/LPS capacity conclusion.

## Metrics, selection and stopping

Primary: mean oracle predictive KL for the joint adjacent-bit outcome (x_j,x_(j+1)) at horizons1,4, over every adjacent pair j PLUS the fixed nonlocal pair(0,n−1), and origins t=8..19. Future actions are common known controls; no future observations used. Score forecasts by exact application of the common known dynamics to each arm’s current reconstructed belief, then the two-bit readout. This separates state/compression error from Monte Carlo rollout noise, but charges dense forecast workspace/time separately. Report per-horizon/per-trajectory results and all conditions, including no-transition-coupling c=0 controls (parity observations still create posterior dependence).

Secondary: posterior TV/Hellinger and joint KL, bit/parity errors, negative clipped mass, compressed coefficients/bytes, actual stored state, process/forecast/compression time (PF compression field means resampling, not tensor truncation), total wall/RSS. No GPU byte advantage inferred from entropy. Paired seed and trajectory summaries are descriptive; no claim of statistical confirmation. Do not treat timesteps or pairs as independent units.

Correctness: exact transition mass/positivity; n4 independently materialized transition agreement; untruncated TT reconstructs to1e-10; amplitude TV bound; masks hide current outcomes; causal action prefix; common trajectory hashes. Audit saved outputs/cores, oracle and scores independently; max FP64 replay discrepancy1e-9 and metrics1e-8. Any failing correctness gate blocks interpretation. No score threshold defines scientific success.

Decision rule: if approximation error is negligible (<1e-6 primaryKL throughout), this regime cannot assess task-aware adaptation; redesign a documented correlation/observation dependency rather than celebrate trivial performance. If errors exist, identify whether root/direct/particles trade accuracy for storage or runtime and whether predictive versus whole-state error diverge. One separately frozen objective-refinement study is justified only by a concrete such discrepancy. Domination narrows this compressor/regime; does not retire density/tensor families. No visual performance claim.

## Cost and artifacts

Producer:1CPU,8GiB,300s; independent audit:1CPU,8GiB,180s;0GPU, full requested total.133333333CPUh. Stage cap.20CPUh includes failures/retries, no automatic retries. Conservative first workload bound:144paired-mask trajectory cases,24steps, ranks≤4, at most4096states; no training. Timeout diagnostic before280s producer/165s audit; preserve failure. If too slow, diagnose from measured costs before any new request. Audit replays dense transitions/contractions and saved scores with only bounded n4 independent SVD fixtures and full particle RNG replay, using vectorized scatter instead of Python per-state loops; runtime remains a bounded estimate;180s remains a measured-risk estimate. Global closure reserve remains untouched.

Save unique per-trajectory action/latent/observation/mask records (hidden values audit-only), every arm’s posterior, TTcores, particle states, per-horizon predictions, timings, all metrics and dependencies; expected<500MiB personal scratch, quota check before creation. Immutable source/config manifest and independently accepted package before submission. Dense2^n expansion is deliberate for diagnostic ground truth; compressed-storage scaling does NOT imply scalable end-to-end inference. Larger or visual integration needs a separately frozen justified package within standing budget.
