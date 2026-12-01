# Independent final affine-bound result and diagnostic closure review

UTC: 2026-10-20T06:33:06.979930+00:00
Verdict: **ACCEPT final no-fit evidence. Authorized diagnostic execution is complete; all four original scientific gates remain FAILED and scaling remains stopped.**

## Verified scope and accounting

Job24644613 COMPLETED0:0,12allocated seconds,1CPU/8GiB/noGPU/one node, approved Lajoie CPU base route. Allocation receipt binds the exact accepted manifest/run and resource request. Read accounting receipt and allocation/log/result evidence, rehashed14sources and pinned target manifest/report/gates/data plus passed saved-tensor audit report. Scratch result SHA256 `cc712a89445ae2e2e297c62f7bf7bca7a55e22f5ec43ce68816e8880680c9649`; manifest `d3a98ccfe14fc55e68ff28132a81416ee54ca81218350490bdebdc42fa9b2834`. Original data SHA remains0c79b9ec870fd67431f0c145b46f5377f92793051f0423f11c37e0b1a55e779a. No inference, fitting or SVD was rerun by this reviewer.

Reviewed numerical execution reports seven fixed cases, zero training updates, only episode0starts0/15/30 analyzed, elapsed1.1435seconds. Independently recalculated all seven tail-energy sums, MSE denominators, bound/threshold ratios and agreement with recorded projection residual from the saved384singular values per case using scalar arithmetic. Source-level checks verify orthogonality/projection consistency; this review does not claim an independent second decomposition of the input matrices.

All21ledger jobs accounted,zero reservations at review. Global spent0.168611111GPU-hour/0.644722222CPU-hour; remaining3.831388889/11.355277778. Diagnostic spent0.040833333GPU-hour/0.114444444CPU-hour, including CPU correctness, full GPU-associated CPUs, saved-tensor audit and bound analysis. No unused balance authorizes more training.

## Observed interpretation

|Case|Affine-rank oracle MSE|Frozen/contextual threshold|Conclusion|
|---|---:|---:|---|
|Residual H1 rank32|0.00812349|0.01890161|Below; rank alone does not rule out gate|
|Residual H3 rank32|0.01030752|0.03419316|Below; rank alone does not rule out gate|
|Residual H1+H3 rank32|0.01173157|0.02654739|Below joint necessary threshold|
|Old H0 rank64|0.02111776|0.06641296|Below; final-head rank alone does not rule out gate|
|Absolute H1 rank32|0.05996240|0.01890161|Above residual gate's contextual target|
|Absolute H3 rank32|0.05076561|0.03419316|Above residual gate's contextual target|
|Absolute H1+H3 rank32|0.05903136|0.02654739|Above contextual joint target|

This rejects the proposed *rank-only impossibility argument* for residual/H0 fits; it does not establish those gates are attainable by the causal learned hidden representation or that optimization alone caused failure. The arbitrary target-dependent subspace is an oracle relaxation, not a model using admissible inputs. The absolute bound supports a structural benefit of residual prediction for these targets, while remaining contextual because its threshold was formally assigned to the residual arm. All rank statements concern the exact-arithmetic affine-head family; no IEEE-roundoff impossibility certificate or quantum benefit follows.

The diagnostic report and manuscript draft preserve failed gates, partial residual progress, endpoint-dependent action effects, reused-development limitations and costs correctly. Keep the old H0 development error1.895–1.930 distinct from the separately refitted tiny H0 errors1.213–1.220. Update the draft's now-stale pending-bound sentence and archive the compact bound result/dependencies/hash receipt to home; at inspection those home copies were still being prepared. This is a closure-document action, not another experiment. Add the negative rank-bound finding without changing the four original gate outcomes.

## One prioritized next hypothesis — proposal only, requires new approval

**Conditional affine-head optimization may explain part of the residual tiny-fit deficit even with learned hidden states fixed.** Extract causal hidden activations from the two existing tiny residual checkpoints, freeze every nonvisual-head weight and all inputs, and solve one unregularized FP64 affine least-squares problem per checkpoint over all three tiny windows and H1–H3. Do not refit the recurrence, decoder class, support or split, and do not evaluate development for selection. Compare the original Adam head against the fixed-design least-squares optimum.

Freeze SVD/rank cutoff and solver before execution; report design rank/spectrum/conditioning, residual optimality checks, aggregate training objective and each H1/H3 metric. Aggregate least-squares optimality does not guarantee each horizon's gate improves. Save separate oracle coefficients and predictions; additionally distinguish FP64 optimum from actual FP32-loaded-head predictions and check original checkpoints unchanged. Improvement establishes conditional head suboptimality; little improvement leaves learned hidden-state quality, upstream optimization and causal constraints unresolved. Neither outcome proves global representational impossibility, generalization or a quantum mechanism.

Prefer a costed CPU-only preparation/fit job120seconds×1core plus saved-result audit120seconds×1core:0GPU-hour/0.066666667CPU-hour requested, subject to exact implementation/runtime justification and new user approval. A proposed0.10CPU-hour inclusive ceiling leaves0.033333333CPU-hour for diagnosed failures, not an automatic retry. No fallback GPU job or further fit follows without review and the applicable approval. The executable must be inspected before submission; this review accepts the research question only.

Next review: the new authorized material package or a final documentation correction; recurring active-job cadence ends with no active jobs. No background monitoring is claimed.

## Reviewed document hashes

- `DIAGNOSTIC_REPORT.md`: `2350312748b962c5fe7d04a8fa064df73ed55359170d97a5732123f645096cdb`
- `manuscript_evidence_draft.tex`: `731554880fe9edc875a49dbdf3debcde0bc59be9463dbac0347caf6515488ff9`
