# Independent prospective training/analysis code review

UTC: 2026-10-19T16:54:04.032105+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: REVISE** the one prediction-retention mismatch below; no training submission acceptance is issued without the immutable package and validated feature cache. Active approved feature job24587768 has0.083333GPUh/0.166667CPUh reserved; remaining unreserved3.9038888889GPUh/11.5405555556CPUh. It must terminate and reconcile before any next job.

## Implemented corrections and code inspection

Final-model gradient diagnostics now use the first fixed training batch after the last optimizer step, record finite norms and exact-zero entries for every parameter tensor, and make no optimizer update. This resolves the earlier gradient-reporting discrepancy. The 48-window evaluation and four-candidate interface are synchronized for timing. Source model probability normalization, separate evidence-filter branch, cached host tensors, fixed seeds/batch streams and final-step-only checkpoint selection are consistent with the prospective engineering protocol. Arithmetic count31488 raw real parameters per arm is correct; MATH_MAPPING appropriately distinguishes unitary/nonnegative dynamics and null/gauge directions.

The frozen analyzer first averages windows within each trajectory, then reports mean/range across four validation trajectories separately per seed, plus paired PSC-minus-TT trajectory differences. No significance, final-test selection or post-score threshold fitting is introduced. It should only run on the exact complete report after all four arm/seed attempts are accounted for. Negative/zero/worse outcomes remain reportable; no loss-improvement pass criterion exists.

## Required correction before training package acceptance

PROTOCOL.md promises initial and final metrics/predictions, while `initial,_,_,_=evaluate(model,batch)` discards initial probability/residual tensors. Only final tensors are checkpointed. Preserve initial predictions too (small tensors), or prospectively and explicitly narrow that retention requirement before any model scores. Refresh exact hashes and retain this review as history. This is a recoverability/protocol issue, not a new scientific decision or authorization need.

## Interpretation limits

The 48-window evaluation timer includes evidence likelihood scoring and CPU result transfers; it is not pure open-loop inference latency. Candidate timing excludes the cached original-host rollout and feature extraction, so it is not end-to-end planner latency or a cost frontier. Peak allocation includes shared cached data/runtime context; report that basis rather than treating it as model-only memory. Checkpoint state equality validates tensor serialization, not complete optimizer/sampler continuation; no exact-resume claim follows. These limits do not prevent descriptive within-layout engineering.

The intervention remains auxiliary: host transitions remain in the graph through cached predictions. The single prioritized hypothesis remains valid trained action/filter/readout wiring for both arms. Classical explanations for a difference include raw position/action prediction, transition dissipation versus spectrum preservation, gauge redundancy, and residual capacity. Leakage, nonfinite/unnormalized outputs, dense mismatch or unmatched information falsifies validity. Smallest fair comparison is the frozen one-capacity/two-seed pilot; a prospective5min GPU training request would cost0.083333GPUh/0.166667CPUh, but its exact runtime/cost/manifests and prerequisite result still await acceptance. No replacement training is authorized.

Next review: corrected exact training snapshot after the feature result, or substantive feature failure; queued feature state review remains due by17:19:57UTC unless a substantive earlier change triggers review. Parent coordinates bounded monitoring; reviewer has no autonomous wake/service.

## SHA256 tuple

- `pilot_v1/train_auxiliary.py`: `106499487cca447f9c51c38e2a942d9d83c1aabfcc9fffbe1625270a0d741d19`
- `pilot_v1/analyze_report.py`: `093a20c449a3debbf553339b551fb2c59e0f32073142c27d45f6a4fb2545efb1`
- `pilot_v1/MATH_MAPPING.md`: `352352e3c6ab5ce5f1944f5d7e20f1adaa30ff46f0cb8742c2682f3bf39cc7f0`
- `pilot_v1/PROTOCOL.md`: `798a85ab25c1b93071fbff5230393fef38f79a444f9b12dea020e680c857bae9`
- `pilot_v1/config.json`: `c8b04a11803c22a2e0a7c88cb487a6efbdc33c15c780a983bfd5f7c1fbd311ad`
- `pilot_v1/data_manifest.json`: `2da95b2cb55035bb48ab08016098ed54144f4bdea4030c40f927161f16a63d0f`
- `pilot_budget.json`: `f2375aa02c880784a12d776e0aacad1c924309901dd40b30b387b8f543147faa`
