# Wall baseline evidence — 2026-10-19

**Milestone status: bounded untouched Wall latent-rollout baseline PASSED and independently ACCEPTED.** Job24567810 completed successfully; no resubmission. See [independent review](reviews/baseline_review_20261019T163212Z.md) and [postrun verification](runs/wall_gpu_baseline_20261019T110055Z_769bc8b8/postrun_verification.json). See [STATUS.md](STATUS.md) and the live [budget ledger](pilot_budget.json).

## Observed CPU evidence

[Successful report](runs/wall_cpu_interface_20261019T105947Z_7788c6d1/report.json), [immutable harness/config manifest](runs/wall_cpu_interface_20261019T105947Z_7788c6d1/manifest.json), [saved one-step tensors](runs/wall_cpu_interface_20261019T105947Z_7788c6d1/outputs.pt), [archive hashes](runs/wall_cpu_interface_20261019T105947Z_7788c6d1/artifact_archive.json).

| Check | Observed result |
|---|---|
| Original DINOv2 encoder load |175 original keys, zero missing/unexpected|
| Approved HF encoder conversion |223 source keys; inverse official conversion and forward round trip bit-exact|
| Official Wall predictor/proprio load |92/2 keys respectively, zero missing/unexpected|
| Parameters |39,683,104 total; zero trainable|
| Image transform |Exact full-frame224 ImageNet normalization, maximum difference0.0; no generic HF256 crop|
| Original encoder interpolation |offset0.1, antialiasFalse; original patch-token output|
| Alignment |51 raw images; unchanged WallDataset exposes50; unchanged slicer returns frames0,5,10,15 and four10-D action groups|
| One-step interface |Wrapper unroll equals direct reference forward_pred exactly, visual and proprio|
| Visual output shape |[2,1,1,16,16,384], including initial frame|
| Proprio output shape |[2,1,256,16], including initial frame|
| Numerical validity |Inputs and one-step outputs finite|
| Weight preservation |Before/after SHA256 `18950aa8a1aa83f822583e6f0450b38f4948c14ae4517bdd368a8a8d7d42633e`|
| Harness runtime |21.5716 seconds;20.3685 seconds imports/model loading|
| Slurm allocation |Job24567737,24 seconds,1 CPU,8GiB, noGPU|

This executes the original encoder, predictor, proprio embedding and rollout classes using the approved weights. Only local resource-loading callbacks and a strict-load check are supplied externally. Original sources and trained tensors are untouched. A one-step call receives the recorded normalized actions, but action sensitivity and three-step causal ordering are now verified by the completed GPU run and saved-tensor reinspection.

## Source and interface resolution

Exact source commits/licenses/hashes and inspected download sites: [sources/README.md](sources/README.md). Reference paths:

- `app/plan_common/datasets/wall_dset.py`: trajectory length comes from50 actions; image indexing follows that range, excluding image50.
- `app/plan_common/datasets/traj_dset.py`: frameskip5/action_skip1 concatenates consecutive2D actions, no averaging.
- `app/plan_common/datasets/transforms.py` and the pinned Wall YAML: divide raw[0,255] pixels once, use224 full-frame fallback crop and ImageNet normalization; no flip/augmentation.
- `app/plan_common/datasets/__init__.py`: published normalization statistics. No statistics fitted to episode000 or evaluation data.
- Original DINOv2 `hub/backbones.py`/`models/vision_transformer.py`: ViT-S/14, original positional interpolation and normalized patch-token path.
- `app/vjepa_wm/modelcustom/simu_env_planning/vit_enc_preds.py`: frozen reference encode/unroll, context window2, predicted proprio recurrence.

Only training-side episode000 was read (five bounded ZIP members, member hashes in reports). It is excluded from future untouched evaluation. No full archive extraction, future-frame input to rollout, new weights, data downloads, or optimizer steps.

## Runtime and preserved failure

Isolated environment: `envs/wall_py311_20261019_v1`. Setup job24567160 completed in784 CPU seconds. [Wheel hashes/resolution](runs/wall_env_setup_20261019T104336Z_84901bdb/pip_report.json), [dependency lock](runs/wall_env_setup_20261019T104336Z_84901bdb/requirements.lock.txt), [dependency check](runs/wall_env_setup_20261019T104336Z_84901bdb/pip_check.txt), [license metadata](runs/wall_env_setup_20261019T104336Z_84901bdb/dependency_licenses.json), [additional license text hashes](runs/wall_env_setup_20261019T104336Z_84901bdb/dependency_license_texts.json). All52 installed wheel URLs are local `/cvmfs` files and record SHA256. The wheel environment is separate from the original QIWM environment.

Python3.11.5 differs from upstream's declared Python>=3.10,<3.11. CPU runtime validates torch2.7.0, torchvision0.22.0, NumPy2.2.2, cluster OpenCV4.11.0 with scipy-stack/2026a. Full loaded module list is in the report. No exact original-runtime reproduction is claimed.

Job24567724 failed during transform import because cv2 was missing; no inference occurred. [Failure report](runs/wall_cpu_interface_20261019T105128Z_8d2c97a8/report.json), logs and41 CPU seconds are retained. Loading the existing compatible OpenCV module resolved the diagnosed dependency. The successful corrected run was submitted once with a fresh preflight.

## Completed GPU verification

[Run](runs/wall_gpu_baseline_20261019T110055Z_769bc8b8/manifest.json), [scheduler preflight](runs/wall_gpu_baseline_20261019T110055Z_769bc8b8/scheduler_preflight.json), [submission receipt](runs/wall_gpu_baseline_20261019T110055Z_769bc8b8/submission.json).

Job24567810 requests1 fullH100,2 CPUs,16GiB,2 minutes:0.0333333 GPU-hours and0.0666667 CPU core-hours reserved. CPU evidence justified reducing the preliminary3-minute allowance to2 minutes. Only approved `rrg-lajoiepy_gpu`/`gpubase_bygpu_b1` was eligible within authorization; test-only estimated19:55:02 UTC on2026-10-19. That estimate is uncertain, not a start guarantee. Slurm accounting now reports COMPLETED, exit0:0,46 allocated seconds,1H100/2CPUs. The earlier estimate was uncertain and is retained as provenance. Actual GPU use0.01277778 hours and companionCPU use0.02555556 core-hours.

[GPU report](runs/wall_gpu_baseline_20261019T110055Z_769bc8b8/report.json) and [saved tensors](runs/wall_gpu_baseline_20261019T110055Z_769bc8b8/outputs.pt) are hash-verified durable copies. Three-step visual shape[4,1,1,16,16,384]; action-negation max difference24.7896023, last-action intervention difference19.9484177, unchanged earlier prefix, bit-exact repeats, unchanged weights. CPU/GPU visual max difference0.00015449524 and proprio3.57628e-7 satisfy the fixed5e-4 tolerance. Harness42.58s; peak allocated CUDA memory255,874,560 bytes (allocator peak, not total process/GPU memory). Runtime repeat/direct-call/strict-load assertions are confirmed by hashed harness and completed log; repeated tensors were not separately archived. All saved-tensor invariants and source/output hashes were independently rechecked without rerunning inference.

## Limits and next research step

Optional image/state visualization decoders have separate unapproved checkpoints and are not constructed; latent encode/unroll do not use them. This does not reproduce decoded videos, CEM success rates, paper benchmark scores or calibrated uncertainty. There is no evidence of quantum advantage, scientific improvement or real-world safety.

The [latent-core replacement design](LATENT_CORE_REPLACEMENT.md) replaces the host transition, trains a recurrent purified state and shared feature decoder, and requires matched nonnegative-TT/recurrent controls. Its training and additional cost are separate from this baseline and the earlier auxiliary-belief proposal. No replacement campaign was launched.
