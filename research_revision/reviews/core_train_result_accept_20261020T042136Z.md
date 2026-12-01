# Independent completed core training comparison and one follow-up recommendation

UTC: 2026-10-20T04:21:36.019734+00:00

Verdict: **ACCEPT — first-stage comparison complete, with negative/mixed evidence for useful feature dynamics and no consistent purified-family benefit.** This is an engineering result, not a reason to discard unsuccessful metrics. The single authorized follow-up may now be concretely designed as below; its package still requires a separate ACCEPT before submission.

Job24637139; run `runs/core_train_20261020T040604Z_0ec03226`.
Report SHA256 `a688de62fee6c6dede4d2e65b736da1b872a8549b67bae81a8dcca074980e235`; manifest SHA256 `016796813d49966774dde457af1ce4f815f3897a0c076a75a78e2ece4cd2b665`.

## Evidence and recoverability

All17immutable source/config hashes,10compact-evidence hashes, accepted verifier hash,13actual scratch tensor files/byte counts/hashes, run allocation/accounting and log were independently inspected. I independently recomputed saved per-window-to-trajectory metric arithmetic. The bounded CPU saved-tensor audit `core_train_saved_tensor_audit_20261020T041958Z.json` additionally inspected all12initial/final checkpoints and sanitized targets:72482parameters, report parameter digests,500Adamsteps in every final model, empty initial optimizers/zeroheads, paired initial predictions, finite full gradients, output shapes/normalization and every saved-mode MSE from predictions/targets using FP64 reduction. Maximum absolute discrepancy1.3262e-6 falls within the frozen1e-6absolute/1e-5relative arithmetic tolerance. No model import/forward/backward/training was performed by the reviewer; tensor audit runtime8.1seconds.

The Slurm job's immutable code supplies successful repeat/prefix and strict reload assertions, exact500updates each,6arms total3000updates, and allowed tensor-path evidence. These runtime assertions are distinguished from the independent saved-tensor arithmetic above. All stages and metrics are retained; no best seed/checkpoint selection. Large predictions/checkpoints remain scratch, compact provenance is archived home. Future retention/recovery must preserve their recorded hashes and filesystem protections.

Terminal evidence: COMPLETED/0:0,127allocated seconds,2CPU,1fullH100,16GiB,1node on approved GPU account/base. All client/allocation checks passed using the reviewed installed-client correction. Program77.755seconds includes3.394seconds preparation; per-arm training times5.917–8.093seconds are descriptive and include instrumentation. No further inference about hardware superiority is justified by this one job.

## Fixed endpoint findings

| Seed | Purified featureMSE | Orthogonal featureMSE | Purified-minus-orthogonal | ProprioMSE difference |
|---|---:|---:|---:|---:|
|17|1.88114929|1.88055682|+.00059247|+.03304905|
|29|1.86802724|1.86809117|−.00006393|−.00804268|
|43|1.90560168|1.90547049|+.00013119|−.09818207|

These are four-validation-trajectory means, with equal within-trajectory windows/horizons. Feature ordering reverses by seed; proprio effects also vary. There is no consistent purified-family benefit across the two fixed endpoints. Large decline from initial feature error≈6.59–6.64 to≈1.87–1.91 establishes optimization changed predictions, not that actions explain the improvement.

The static trained-readout ablation has **lower mean feature error in all6runs**, with static-minus-recorded deltas−.0008662 to−.0001940. This is contrary to the feature-level useful-dynamics expectation and must remain visible. Proprio static-minus-recorded is positive in5runs but negative for orthogonal43; the endpoints do not support an undifferentiated claim that recurrence is useful or useless.

Physical-zero mean effects are mixed: feature error lower in4runs/higher in2, proprio lower in3/higher in3. Reversing action time increases **mean** feature and proprio errors in every run, but not every trajectory: feature effects positive20/24trajectory-run pairs and proprio22/24. Therefore reversal sensitivity is present, yet distribution shift and action-independent evolution remain plausible explanations. Counterfactual-target accuracy is not measured.

The cached original pretrained-host feature context is.01327119 on matching validation rows/horizons, far below the new cores'≈1.88. This is a contextual system-level gap, not a fair isolated-core capacity comparison: pretraining, decoder/spatial information and optimization budgets differ. It supports caution about feature reconstruction, not attribution of the gap specifically to phase or one module.

Saved initial purified diagonal-head gradient maxima are1.42e-12/1.83e-12/2.13e-12 across seeds, whereas other head coordinates reach≈8.86e-5–2.49e-4. These diagnostics are consistent with the derived identity-phase first-order null behavior, despite no exactly zero head entries in FP32. They do not prove Jacobian rank or eliminate global-phase/gauge/optimizer confounds. Initial memory was matched; effective gradient geometry remains different.

## Budget

First campaign actual **.0352777778GPUh/.0705555556CPUh**, below approved.10/.20. Its remaining balance is.0647222222GPUh/.1294444444CPUh, with no reservations. Global remaining **3.9002777778GPUh/11.5258333333CPUh**, all16ledger jobs accounted. Do not silently charge the follow-up to the completed campaign or treat remaining profile/training caps as renewed permission; register the new concrete follow-up cap under the standing one-follow-up authorization and global ledger.

## Exactly one recommended follow-up

**Hypothesis:** the real recorded action content provides predictive benefit beyond a comparably trained action-blind recurrent clock with the same initial observations, history length and decoder.

Classical explanation addressed: static ablation removes recurrent evolution entirely; an action-blind model can still learn horizon-dependent autonomous transitions and decoder/bridge priors. Reversal and zero-action interventions applied only after training are distribution shifts. Neither existing control isolates whether actual action information improves learnable prediction over a trained autonomous recurrence.

Smallest fair comparison: for **both existing families and the same3paired seeds**, train one action-blind counterpart for500updates with the exact original initialization, train-only batch streams, target/split/loss/optimizer/decoder and fixed-final evaluation. Replace every action supplied to the core with the same pinned normalized physical-zero vector during **both training and evaluation**; the recurrent operator still advances3times. Compare to the already completed action-conditioned counterparts; do not rerun them. Retain feature/proprio, all seed/trajectory effects and static context. Verify blinded outputs cannot depend on supplied recorded/reversed actions, and that the constant replacement is inside the actual training/inference boundary.

Falsifier: if the recorded-action models do not consistently outperform these trained blind controls on the fixed validation endpoints/trajectories, the claim that useful recorded-action information drives their performance is weakened. A positive paired effect remains within-layout engineering evidence, not causal physical-world validity or quantum advantage. If endpoints disagree, report that disagreement rather than redefining success.

A prospective input-persistence context (repeat the initial feature/proprio overH3, no fit/no model execution) is a reasonable fixed contextual diagnostic within this one follow-up. It can locate an overall reconstruction/prediction gap but cannot by itself identify pooling, latent state, decoder or optimization as the specific bottleneck. Declare it before follow-up results and keep it separate from the primary recorded-versus-trained-blind comparison.

Resource recommendation: preserve the conservative **oneH100/2CPU/16GiB/four-minute** first request (.0666666667GPUh/.1333333333CPUh), supported by127seconds actual first comparison including preparation/artifact work. Set a bounded follow-up sub-cap no larger than **.10GPUh/.20CPUh** including diagnostics/failures/retries inside current global remainder. This is a costed recommendation under the user's standing one-follow-up authorization, **not exact-package submission acceptance**. The cap cannot fund two full four-minute attempts. No new data, architecture sweep, horizon increase or additional follow-up is recommended.

Next review: frozen follow-up protocol/config/data/input-ablation tests and exact package before submission. After its result/accounting review, stop as instructed. No active task job remains at this first-stage decision point.
