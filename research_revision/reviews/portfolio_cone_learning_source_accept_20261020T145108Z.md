# F12 material source review before freeze

UTC: 2026-10-20T14:51:08.606792+00:00

Verdict: **ACCEPT reviewed source design for freezing; exact submission package remains pending.** No concrete implementation correction identified in the inspected files.

- `produce.py` SHA256 `c2e1a8f71ae6a512b7d8508a2740cd72f7f7234bd24ba2d993c341edcabf7f0f`
- `audit_learning.py` SHA256 `e7e9bde974afc7d2de6e4813c9070885652c3992b62b360d4e8653ae674f4ff3`
- `build.py` SHA256 `87ffd26ea05c52fff9ef550f9ada63f77b6a880f05fd86150c7bbf569e3a9079`

## Training dataflow and recoverability

The producer loads exact F10 initial parameter dictionaries for all nine kind/seed combinations and creates fresh Adam, never reusing25-update weights or moments. Generated2,000x32 streams are checked against the pinned F4 streams. Full visibility is applied only to training minibatches; development uses its original missingness. Hidden/oracle tensors enter metric reductions only. Step500 recovery is serialized immediately and has no development score. Final predictions remain intact while additional training-history losses are computed. The imported F4 metric/causality/memory helpers are generic across the supplied models; the old GPU main is guarded and not called by import.

All nine final parameter/prediction/Adam/RNG artifacts plus initial/recovery and three batch streams are preserved. Fixed390second runner checks, partial traces and failed-state serialization exist. Model probability validation rejects invalid likelihoods; no epsilon floor or seed/trajectory filtering is introduced. Fresh final-only metrics, neutral-action responses, parity terms and memory probes remain descriptive controls under the frozen protocol.

## Independent audit

The auditor checks exact initial and minibatch provenance; first minibatch loss;500/2000optimizer step/hyperparameters and finite states; final model/count/byte records; all31expected artifacts; independent NumPy final and training-history probabilities; realification for complex4; causal/missing-label invariants; independent oracle and all metric arrays/reductions. It recomputes fixed competence and both primary paired comparison gates, using the previously independently accepted F11 EM per-trajectory scores. EM source checkpoints are additionally hash-bound; no second EM fit or selected checkpoint is used.

The raw-count ratio is a model-coordinate budget, not equality of identifiable dimensions. The common observable initial law leaves hidden dynamics and gradient geometry different. The secondary classical Adam comparison does not replace EM. Fixed seed/trajectory bootstrap and conditional interpretation remain appropriate for this reused development set. Failure must close the candidate as specified rather than trigger fitting extensions.

## Remaining exact-package checks

Confirm the frozen snapshot copies the exact F10common_models/independent modules, exact F4helper dependencies, corrected run paths, accepted F11 report/initial/final hashes and source hashes inspected here. Bind final protocol and stage budget under the atomic coordinator, verify empty authorized scratch output and cache destinations, and perform fresh eligibility/test-only. The planned420second1CPU producer plus60second1CPU audit remains0.133333333CPU-hours under0.20cap; noGPU or new assets. These guards and final immutable bytes have not yet been reviewed as a package.

One next step: exact frozen F12 submission gate. No numerical workloads were executed by this reviewer, and no submission is accepted by this source-only verdict.
