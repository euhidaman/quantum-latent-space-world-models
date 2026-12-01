# F4 per-input coefficient diagnostic: prospective design review

UTC: 2026-10-21T03:50:39.076071+00:00

**Verdict: REVISE two narrow design definitions, then suitable for implementation. No executable acceptance yet.** Protocol SHA256 `89fac2f74fd34685ea23414d8362a9a3381d2aa05295cbfdc30cd14e451833c4`.

The64TRAIN posteriors/16trajectory units, two families×K3/K6, three fixed starts,1000fixed independent-row Adam updates and FP64 computation form a proportionate diagnostic. Retaining learned K3 anchors, ordinary projections, every start and the unoptimized K3→K6 embedding is informative. Sum-of-row objectives correctly prevents batch-size scaling of individual gradients. The same supplied posterior/query targets make this privileged coefficient fitting rather than a deployment or recurrence result.

## Required clarifications before freezing

1. Define the best-final-start envelope precisely: for each input/family/degree, select the finalstep1000 start minimizing the declared four-query predictiveKL+0.01H² TRAIN objective, with a predetermined tie order. Report predictiveKL and other metrics from that same selected coefficient vector. Do not select independently by KL, H², reported criterion or each query set. State explicitly that per-input selection is oracle-assisted and more flexible than choosing one global initialization.
2. Add the existing six evaluation-query plans as a separate diagnostic on these SAME TRAIN posteriors. These query operators are not development examples and require no calibration/development arrays. Optimize and choose starts only with the original four TRAIN query plans; retain those as the primary diagnostic and frozen effect criterion. Report held-query KL for the identical selected vectors to distinguish selected-query attainability from broader predictive preservation. No extra fitting or threshold adjustment.

## Interpretation protections

A feasible optimized K3 vector with lower error than learned anchors demonstrates headroom on that input, even though it does not determine whether network expressivity, training objective implementation or optimization produced the mapping gap. Comparing mean three-seed learned anchors is a valid declared descriptive comparator; retain all individual anchor results rather than calling that mean a single deployable model.

K3 embeds exactly into K6 under both family definitions via zero padding; the witness should also cover the fixed-constant amplitude chart and shared mixture/readout floors. If optimized K6 loses to that feasible vector, this is optimization failure. Conversely K6 success does not prove K3 incapacity; the local optimization procedure yields upper bounds, while the earlier box relaxation gives separate lower bounds. A plateau or small gradient is not a global certificate.

The fixed original capacity family, exact FP64 basis, precision comparison for saved K3 anchors and no-amortizer-rerun rule are appropriate. Do not silently broaden amplitude parameterization, optimize a different positivity floor or treat six independent starts across seeds as population evidence. Starts are optimization trials; trajectories are the16data units.

The proposed90sprofile + at-most300sfit +120saudit requests total510CPU seconds (0.141667CPUh), inside0.20CPUh inclusive cap with failure margin. Admission must include actual four-arm/three-start workload, initialization and final/per100 checkpoint serialization, learned-anchor forwards, both query readouts, independent audit forecast, and startup allowance. The tiny profile is required before a concrete fit request; no numerical cost projection is accepted without it. No GPU or new assets.

Use the accepted diagnostic only as an integrity prerequisite and preserve the failed-qualified F3 disposition as history; no gate may infer F3 numerical success. Next action: revise these definitions, implement and present source/profile package for independent review. This is the sole recommended next experiment, not approval for larger scalar studies.
