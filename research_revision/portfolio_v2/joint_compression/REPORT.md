# J4: joint-belief constructive compression

21 October2026. Producer and numerical audit completed; final independent result review ACCEPT050315Z (scientific primary remains false). Frozen protocol d14abda7fdf3714606bcb655bd2b31756a2df282479fbf440db4d06a6a9fd827. No fitting, no new data, no protected evaluation. All768 saved J3 posteriors,192 paired cases,16 independent seed blocks, n2/3/4. The primary n4/rank2 criterion remains **FAILED**, despite successful numerical validation.

## Complete aggregate prediction results

Future occupancy total variation, equally weighted across conditions, origins, plans and horizons.

|Arm|n2|n3|n4|
|---|---:|---:|---:|
|exact|0|0|0|
|product|0.0206765189|0.0505110958|0.083543143|
|top32|0.000104665234|0.0123790706|0.0317336416|
|tree|5.96923377e-19|0.00565786134|0.0193569457|
|root2|2.27002559e-05|0.00392199254|0.0146136563|
|direct2|9.24939147e-17|0.00381473974|0.0141220075|
|root4|3.20156416e-08|4.67980052e-05|0.00186221293|
|direct4|9.31910721e-17|7.08202148e-08|0.00172219039|

Root2 improves over tree by .00474329 (24.50%), exceeding the frozen .002 minimum. It is .000491649 worse than direct2 (3.48%); both comparator conditions were required. Rank4 cannot rescue this criterion. Both rank4 methods improve substantially, but direct4 remains better on the aggregate metric. These are fixed projections on development posteriors, not optimized representational limits.

## Variation and objective effects

root2_minus_direct2_seed: mean 0.000491648827, paired standard error 0.000274017892; root2 better in 7/16 blocks. These blocks share fitted-free algorithms; correlated windows are not extra independent samples.

root2_minus_tree_seed: mean -0.0047432894, paired standard error 0.00124554371; root2 better in 14/16 blocks. These blocks share fitted-free algorithms; correlated windows are not extra independent samples.

|n4 arm|State TV|Hellinger squared|State L2|Compression seconds,256 inputs|Query seconds|
|---|---:|---:|---:|---:|---:|
|tree|0.0690819888|0.0324600925|0.0299745075|0.0522642171|0.091796238|
|root2|0.057241232|0.0234154399|0.0314527576|0.0494940486|0.0915710093|
|direct2|0.0524271369|0.0260523076|0.0281132121|0.0340636491|0.0914314683|
|root4|0.0087081186|0.00186709989|0.00377873695|0.0422952985|0.0909157696|
|direct4|0.00682891013|0.00275172076|0.00265383791|0.0385344464|0.0909976291|

Root projections have lower state Hellinger error while direct projections have lower TV/L2 here. This is compatible with their distinct constructive objectives; it is not a causal attribution proved by an ablation. Root2 is better than direct2 only in the mild-sensor/no-gap condition aggregate. Horizon4 is a declared action-plan cancellation control; results were not reweighted to favor any method. Full per-condition, plan/horizon and seed tables remain in the report JSON. No learning or calibration curves exist in J4 because it has no optimizer; F3/F4 curves remain separately preserved.

## Integrity and cost

Evaluator24724517: COMPLETED0:0,10 allocated CPU seconds,4.90488 runner seconds,170396KiB peak RSS. Audit24724834: COMPLETED0:0,9 CPU seconds,5.26367 runner seconds,123256KiB peak RSS. Total19CPU seconds (.005277778CPUh),zeroGPU. All768 factor/tree/forecast inputs independently checked; maximum replay error2.77556e-16, spectral error4.99600e-16 under frozen tolerances. Core sign/gauge, full-rank reconstruction and zero-marginal tree fixtures pass. All source/output hashes verified. No failed arrays suppressed.

At n4, rank2/rank4 raw TT storage is72/240 FP64 coefficients (576/1920 bytes), with generic normalized dimensions59/191 subject to nondegeneracy. Tree stores114 probabilities plus48 edge bytes. These are logical descriptions only: evaluator caches all eight expanded densities (82944 bytes), shared geometry120960bytes and saved forecasts/factors, with48,906,036 output bytes before report. SVD workspace, Python/library overhead and dense query cost count. No operational memory advantage is demonstrated. Timers are single-run component measurements, not statistically precise speed benchmarks.

Root2 probability admits a direct rank<=4 double-core representation; direct2 is equal raw rank, not an equal probability family. Direct4 is included as capacity context. Signed direct clipping may destroy its original TT rank. No fitting opportunity, rank/order search or phase search was provided to any arm.

## Decision

Close this fixed snapshot projection recipe as a failed primary screen. It establishes useful joint compression by both tensor families and a scoped gain over a tree, but no uniquely quantum or practical filtering advantage. Do not infer a family impossibility or change thresholds. Further snapshot fitting is not selected.

The next concrete dependency is a positivity-preserving **owned-prior** action/sensor update whose intermediate tensors, likelihood representation and truncation costs are explicit. The probability TT has an exact efficient local stochastic update and must remain a strong comparator. A classical count-sensor frontend already suffices; V2 centroid superiority over DINO remains visible. This is not natural-image world modelling, planning, learned dynamics, calibrated uncertainty or SOTA.

## Exact artifacts

- Evaluator: [portfolio_joint_compression_evaluate_20261021T045335Z_8850ee97](../../runs/portfolio_joint_compression_evaluate_20261021T045335Z_8850ee97/report.json), manifest SHA256 `c2a5e9e4878e8757c4c1005d5f0cd087e5e48a05b5784a1bbd4a4ada7a99e4b9`, report SHA256 `fe42a549467e55eb4c9f9655a66b6b57f5a6fb780862dacdd149beb577683f80`. Scratch output directory has the same basename.
- Audit: [portfolio_joint_compression_audit_20261021T050001Z_4958b094](../../runs/portfolio_joint_compression_audit_20261021T050001Z_4958b094/report.json), manifest SHA256 `d0c3c98e1c60256c2fcc2f7370b494592e06ce05f135b157853fba813c90754a`, report SHA256 `388ad139ac8794d6724b42daa019554fd85d370ff4185de5e8d2a232b4907dbf`. Scratch output directory has the same basename.
