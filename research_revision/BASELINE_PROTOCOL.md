# Wall latent-rollout baseline protocol — v1, 2026-10-19

Prospective engineering checks, fixed before baseline execution. Authority: ACTIVE_CONSTRAINTS.md. No training, belief augmentation or checkpoint edits.

## Reference and scope

Use unchanged official JEPA-WM encoder wrapper, AdaLN predictor, proprio embedding, VideoWM and EncPredWM classes, commit `13cf1d9c7e476f53c17714d2e0f1dc239a883ce0`, and the published Wall ctxt2/r224 configuration. DINOv2 original implementation commit `7764ea0f912e53c92e82eb78a2a1631e92725fc8`. Approved M1 predictor/proprio checkpoint and M2 HF encoder only. Invert official Transformers v4.32 conversion at `41aef33758ae166291d72bc381477f2db84159cf`; demand bit-exact tensor round trip and strict loading with zero missing/unexpected keys. Every source file has a verified hash in its SOURCE_MANIFEST.json. Sources were read before execution; upstream source files remain untouched.

Local resource callbacks replace remote checkpoint resolution only. The upstream hub validation override is immediately restored. Python socket access is denied during inference; all loader paths are local. Optional image/state decoders are omitted because their separate weights are not approved and encode/unroll do not call them. This milestone is an untouched **latent dynamics** baseline, not a decoded-video or CEM planning reproduction.

Runtime deviation: cluster wheel availability supports Python 3.11.5 with torch 2.7.0 / torchvision 0.22.0, whereas upstream declares Python >=3.10,<3.11. Use a fresh isolated environment; record the full wheel report and lock, validate interfaces and numerical outputs. Do not silently claim the original runtime was reproduced. Disable optional xformers and use reference PyTorch attention fallback.

## Inputs and exact contract

Only approved Wall episode 000 is accessed, permanently engineering/training material, excluded from any future untouched evaluation. Read five bounded archive members, no full 58.96 GB extraction. Source WallDataset uses actions length 50, hence images 0..49; raw image50 is not used by its dataset interface. TrajSlicerDataset with frameskip5/action_skip1 concatenates actions in time-major order into 10-vectors. Check this by executing those unchanged dataset methods with the already loaded episode via a narrowly scoped local read callback.

Images: float32 raw [0,255], divide by255 exactly once. Published transform uses224 square crop, aspect1, resize scale1.777, no flip/augmentation, ImageNet mean/std. For224 square input, oversized crop falls back to full image; verify equality to explicit full-frame normalization (tolerance1e-6). Do not apply the generic HF resize256/center224 preprocessor. Preserve original DINO interpolation offset0.1 and antialias=False. Use published Wall action/proprio statistics, not fitted episode statistics.

Seed20261019; float32; no gradients or parameter updates. CPU interface run encodes frame0/state0 and predicts one step. GPU baseline uses only frame0/state0 as context and actions0:15 as three groups. Unroll H=3 with unchanged ctxt_window2. Latent outputs include initial state plus three predictions. Future observed frames are not supplied to inference.

## Gates

1. Verify all pinned source hashes and approved weight hashes; finite inputs, exact source interface slicing, preprocessing and encoder conversion; strict model load. Record trainable count zero.
2. CPU one-step unroll must equal direct call to the reference forward_pred with identical encoded context/action; finite outputs and expected visual [2,1,1,16,16,384]. Save this CPU oracle and initial context to a unique owned scratch run directory.
3. GPU one-step and initial context agree with CPU at atol=rtol=5e-4 (float32; any failure is reported/diagnosed, not silently relaxed). Three-step output visual [4,1,1,16,16,384], finite visual/proprio.
4. Identical repeat produces identical outputs. Negating raw actions before normalization must change predicted visual features by maxabs>1e-6. Change only the final action group: first two predicted steps must remain identical and final prediction must change by maxabs>1e-6. Initial state unchanged for every action condition. These checks establish action use and temporal causality only, not action accuracy.
5. Hash every model state tensor before/after inference and require equality. Record runtime, versions, hardware, peak GPU memory, source/config/input hashes, job ID, and accounting. Save outputs/metrics and a created-files manifest. No accuracy, uncertainty calibration, benchmark success rate, quantum or safety claim.

## Cost and scheduler

Environment setup job24567160 reserves1CPU x20min,8GiB, noGPU. CPU interface job requests1CPU x5min,8GiB: fresh imports, strict loading, bounded member reads and one small inference; measured time informs next request. GPU check proposes1H100,2CPU,16GiB,3min (0.05GPUh +0.10CPUh), subject to CPU evidence and current budget. This is bounded cold-start/validation allowance, not a training request. All jobs pass scheduler_preflight.py immediately before submission, on explicitly approved partitions only; record uncertain estimates, select earliest permitted option, submit once. Reconcile failures and completed elapsed allocation, concurrency1. No scaling after this milestone without a separate scientific protocol.

## Runtime dependency correction before inference

Job24567724 stopped during reference transform imports (missing cv2), before checkpoint loading or inference. Preserved failure and charged41 CPU seconds. Cluster opencv/4.11.0 with pinned scipy-stack/2026a resolves this import; lightweight check confirms the isolated NumPy2.2.2 remains selected. Corrected interface job24567737 records the change and unchanged scientific gates. No package/model/data download is needed.

## Measured resource refinement before GPU submission

CPU job24567737 passed in21.57s harness /24s allocation, including20.37s imports/loading. The actual GPU request is reduced to2min,1H100,2CPUs,16GiB (0.0333333GPUh/0.0666667CPUh reserved), with allowance for cold CUDA initialization and the additional bounded rollouts/hashes. Submission24567810 records its fresh eligibility/test-only estimate and one actual submission. No criterion or model setting changed.
