# Independent baseline review

UTC: 2026-10-19T16:32:12.230336+00:00

## Verdict: ACCEPT — bounded untouched Wall latent-dynamics milestone

This accepts the original encoder/predictor/proprio/rollout implementation with local-only resource callbacks, strict checkpoint loading, omission of unused optional decoder heads, and documented runtime differences. It does not approve the next pilot code, any replacement training, or a benchmark reproduction claim. Separate next-stage status: **REVISE / prerequisites pending exact package**.

### What I independently checked

- Rehashed every file named by the immutable GPU run manifest, all 123 source files in the three pinned source manifests, GPU scratch/archive outputs and report, and the CPU oracle. All matched. The attached hash record pins this review to exact versions; mutable status documents are not evidence substitutes.
- Loaded only the saved small tensors with `weights_only=True`, on CPU with one thread; no model inference, training, GPU access, or job submission. Independently checked finite saved tensors, dimensions, CPU/GPU tolerance, factual/counterfactual initial-state equality, and bit-exact first two prediction prefix under a last-action-only intervention.
- Saved GPU visual rollout shape is [4,1,1,16,16,384], including the initial state. Action negation changes predicted features by maxabs 24.7896023; changing only the final group changes the final prediction by 19.9484177. These establish functional action dependence and ordering, not correct causal effects or useful prediction.
- CPU/GPU max differences: initial/one-step visual 0.00015449524, initial proprio 0, one-step proprio 3.5762787e-7. Saved tensors pass the prospectively declared atol=rtol=5e-4 without changing thresholds.
- Inspected the unchanged run harness and local adapter: they use raw frame0/proprio0 and grouped actions0:15 only for rollout, normalize images once, use source WallDataset/TrajSlicerDataset for alignment checks, invert official HF conversion with strict loading, freeze every parameter, and deny Python socket access. Source verification occurs before import. No future observed image enters unroll.
- Reviewed recorded fresh eligibility/test-only preflight for the sole approved GPU partition and one actual submission. Accounting receipt reports job24567810, user euhid, rrg-lajoiepy_gpu/gpubase_bygpu_b1, COMPLETED, exit0:0,46 allocated seconds,2CPUs,one H100. This is a review of the builder's newly acquired scheduler receipt; I did not independently requery Slurm.
- The ledger counts the earlier failed cv2 import and all seven attempts: 0.2772222222 CPU core-hours and0.0127777778 GPU-hours spent, zero reservations;11.7227777778 CPU core-hours and3.9872222222 GPU-hours remain. These totals are not new spending permission.

### Runtime evidence versus independently replayable evidence

The completed report/log and inspected hashed assertion code establish runtime checks of strict loads (175 encoder,92 predictor,2 proprio keys; zero missing/unexpected),223-key bit-exact conversion, exact first-frame preprocessing, source slicing (51 raw images ->50 exposed; groups of five actions), direct-reference one-step equality, repeated identical rollouts, and unchanged model-state digest18950aa8a1aa83f822583e6f0450b38f4948c14ae4517bdd368a8a8d7d42633e. I did not reload the models or repeat these calculations. The repeat and direct-reference tensors and full before/after weights were not saved separately; their acceptance rests on runtime assertions plus matching final artifacts, not an independent rerun. The saved causal-prefix/action/CPU agreement checks were independently recomputed.

### Limits and connection to the ultimate objective

This baseline is a necessary, reproducible host interface and classical reference for eventual action-conditioned latent-core work. It contains **no quantum-inspired recurrent core**, auxiliary learner, feature decoder training, learned uncertainty comparison, or replacement result. The approved HF encoder's conversion is exact; this is not an independent identity comparison against a second original-format DINO checkpoint. Python3.11.5 differs from upstream's declared <3.11 runtime; optional decoder heads are excluded. A single engineering episode and H=3 show wiring and numerical consistency, not task accuracy, closed-loop planning success, calibration, multimodal prediction, generalization, significance, or quantum advantage. Episode000 remains excluded from future untouched evaluation.

## Corrections/prerequisites before the next auxiliary run

1. Reconcile stale pending/unapproved/no-agent/no-loop text in live status/readme/findings/protocol headers with the passed evidence, existing approvals, single reviewer exception, and bounded session monitoring. Keep immutable run protocols and historical reports intact. Update scoped Stage B status; do not claim all Stage A/C or Stage0 passed.
2. Freeze an exact prospective Stage C amendment and implementation package: two declared seeds; capacity/real-parameter counts; identical image/proprio/action histories and labels; action-conditioned transition, normalized observation update, readout and candidate-scoring interface; matched optimizer/loss/stopping rules; explicit distinctions from a core replacement and from a full CEM/planning reproduction.
3. Freeze data-source/member hashes, episode/scene-family IDs, bin definitions, window/horizon convention, split memberships and mechanical exclusions before fitting. Audit related scene/duplicate grouping. Keep episode000 engineering/training only; no test-driven normalization or threshold choices. If only a small training/validation engineering subset is used, state its absence of an untouched scientific test explicitly.
4. CPU correctness gate must exercise the new learned modules, action response, normalization/channel and instrument conditions, finite gradients, tiny dense agreement, host freezing, and no future-image leakage. Existing25 primitive tests do not cover a new learner. Implement restart/state checks if continuation is possible; do not infer them from a successful forward pass.
5. Provide resource config, realistic timing rationale, cumulative remaining ledger, source/config/data hashes and reviewable submission snapshot. This review does not accept a future unknown tuple. Any submission still requires a fresh scheduler preflight and reservation; any new result requires review before interpretation/scaling.

## One prioritized next hypothesis

**Engineering hypothesis:** with the same frozen host/history inputs, a tiny action-conditioned PSC and nonnegative-TT auxiliary filter can both train and produce finite normalized future-coordinate distributions and compatible candidate scores without changing host weights or reading future observations.

**Classical explanation:** any score reduction could be ordinary supervised position prediction from current proprioception plus actions, or generic extra bridge capacity; it would not implicate phase or mixed-state structure. **Falsifier:** failure of either arm's invariants/gradients, future-label leakage, nonmatched inputs, or a normalization/readout defect invalidates this engineering comparison. TT parity is not failure of the wiring hypothesis and must be retained.

**Smallest fair comparison:** one fixed capacity, identical engineering train/validation trajectories/windows/labels, two fixed seeds, PSC versus nonnegative TT, unchanged host baseline, measured real parameters and actual time/memory; no broad sweep or scientific effect claim. **Cost/approval:** inside the existing small auxiliary-pilot authority only; exact next-job resource request and cost must be supplied and reviewed before submission. No replacement training is authorized. Replacement progress requires later evidence from a graph where the host transition is absent, trained core/readout, and separately costed matched controls.

Next review: immediately upon the exact pilot protocol/code/data/config package or material new result; while a job is queued/running, parent-coordinated review no later than30 minutes after a substantive state change. I do not schedule autonomous waking or background monitoring and will not repeat an unchanged review.
