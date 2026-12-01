# J3 finite joint-memory reference

21October2026. Evaluator24723222 and independent audit24723503 completed0:0, all outputs accounted. Numerical replay passed; final independent interpretation ACCEPT is reviews/j3_final_result_accept_20261021T043930Z.{md,json}. No quantum-inspired compressor or learner was tested in this stage.

## What was tested

Reachable beliefs over2/3/4 labelled point emitters moving on a six-cell ring, observed through unordered noisy detection counts with a specified occluder. Identity-specific commands are known; IDs/hidden positions are not observed after initialization. Exact tensor-axis filtering is compared with independently implemented roll-sum filtering. At origins4/8/12/16, compress each exact posterior by independent marginals or top8/top32 complete configurations and predict joint physical occupancy under fixed zero/coded commands at horizons1/2/4. h4 is a deliberate null-action control because the balanced code cancels; h2 separates an otherwise ambiguous identity pair. This issue was corrected before execution, with old source/review preserved.

This is oracle compression: every approximation receives the exact posterior at each origin. It is not a recurrent approximate filter, image-understanding result, natural benchmark or learned-generalization experiment. Six count patches could implement the declared sufficient visual statistic; learned DINO features are not needed for this controlled sensor. V2's stronger centroid/raw baseline remains visible.

Sixteen independent seed blocks give48 motion paths shared across two sensor contrasts and two gap masks:192 paired filtering cases, not192 independent trajectories. All conditions and seeds are reported. No protected test data was read. Reuse for selecting the next algorithm is development work.

## Audited result

Mean future joint-occupancy total variation (probability units; lower is better), equally averaging origins, two plans and three horizons within each case:

| Objects | Product | Top8 | Top32 | Uniform |
|---|---:|---:|---:|---:|
|2|.0206765|.0169281|.000104665|.511651|
|3|.0505111|.0457971|.0123791|.506509|
|4|.0835431|.0711988|.0317336|.493713|

Exact reference error is zero by definition. Standard errors across16 seed-block means for product/top32 are .005371/.00001975 (n2), .005511/.0006499 (n3), .008798/.0017514 (n4). These describe sampled histories under this fixed process, not variation across learned models or confirmatory significance.

At n4, product/top32 errors by condition are:

| Outside/inside detection; gap | Product | Top32 |
|---|---:|---:|
|.95/.05;0|.086469|.001858|
|.95/.05;4|.075667|.047431|
|.75/.25;0|.094824|.015699|
|.75/.25;4|.077212|.061947|

The frozen useful-target criterion requires product>=.02 AND top32>=.01 in a condition with n>=3. It passes for both n3 gap conditions and three n4 conditions. It fails in the n4 sharp/no-gap condition because32 configurations suffice well. This is a task-feasibility gate, not an amplitude success criterion.

For n4 zero/coded plans, product TV at h1 is .134356/.116033, h2 .087692/.077327, and h4 .042926/.042926. Top32 respectively .044004/.047657, .030915/.032075, .017875/.017875. Longer dynamics smooth the approximation error; equal h4 values confirm the null control. No horizon was selected or reweighted after seeing these outcomes.

## Interpretation and next question

Independent marginals lose prediction-relevant joint information in reachable histories. A small list of exact configurations can work very well without gaps, but becomes less accurate with gaps and diffuse state uncertainty. Mean n4 omitted masses are .208636 for top8 and .097912 for top32; forecast TV contracts below this exact state-TV bound. This separates ordinary diffuseness from correlation loss only partially: neither failure implies that a tensor amplitude is the best solution, and a classical dependence tree may capture the relevant structure cheaply.

The next proposed question is a small constructive structured-compression comparison against strong classical trees and direct-probability factors, documented in STRUCTURED_COMPRESSION_QUESTION.md. It must be independently reviewed and frozen before execution. No amplitude learner, operational memory claim or larger visual campaign follows automatically. The known small-system task cannot support a main-track/SOTA claim on its own.

## Correctness, resources and provenance

Passed normalization, explicit small-state transition enumeration, exact repeatability, changed-future observation/action prefix invariance, ignored-observation invariance, zero-count versus ignored distinction, h4 cancellation and h2 identity effect. Independent audit regenerated all paired paths/count observations and replayed all192 full histories and query distributions. Max absolute replay discrepancy4.4409e-16 under frozen1e-10. TopK selection is independently checked from saved q after independent q replay, because exact numerical ties are discontinuous; this limitation is explicit. Every schema, probability sum/range, condition/seed reduction, resource/count field and TV-contraction bound was checked.

Evaluator21allocatedCPU seconds,18.0557 runnerseconds,peakRSS113528KiB. Audit15allocatedCPU seconds,10.8061 runnerseconds,peakRSS86464KiB. Stage36CPU seconds=.01CPUh,zeroGPU,within .10CPUh cap. Output arrays31,939,728bytes; producer total before report31,968,739bytes. Reported wall times include progress/fsync/startup costs; these were not isolated, so timings do not establish pure contraction scaling. At n4 exact belief10368bytes, shared geometry120960bytes, product192probabilitybytes, top32 weights+flat indices512bytes; this implementation additionally caches expanded beliefs/forecasts and cannot claim those logical counts as full operational memory.

Protocol536c8fed685aa9ff94d0c39ea62c87932c9a79d387f588061c4d638ebf8e32d2. Producer home runs/portfolio_joint_reference_evaluate_20261021T043238Z_b5c0888b, manifesta69295affd8b1a0d4ea6ea880c4de79fa77c2d180a6e32dcbc2934d6dd83e02b, report81162ff26cbe4f5b5f435a0a15a40be21d4e67474695a43f8e5cd2e91205a168. Audit home runs/portfolio_joint_reference_audit_20261021T043531Z_052173e3, manifestc112a33e68a8435d760f6cee3d058e37bd1ef3e58044c5cf97f770fc75bd78a0, report2646c90b1b112ea49962eb2eb291b2d5822217a697eb5cf3a95e333de9146d87. Matching scratch directories contain arrays/progress; no original result was overwritten. Dependency hash46eabc8e21d5a53cb7252fdcea6e8dbed4b8cf716c6a2a3f8c49987f02c79348. Exact reviews/accounting/preflight receipts retained.
