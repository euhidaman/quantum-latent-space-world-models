# Wall host integration audit — 2026-10-19

## Current source resolution

The latest user authorization permits official public HTTPS source and necessary official dependencies. Pinned, inspected JEPA-WM, original DINOv2 and HF conversion source are now under `sources/`, with licenses and per-file hashes. Exact reference preprocessing, encoder conversion and frame/action contract are specified in [BASELINE_PROTOCOL.md](BASELINE_PROTOCOL.md). Runtime gates and current jobs are recorded in [STATUS.md](STATUS.md). A fresh isolated environment is being built; the earlier environment remains unchanged.

## Historical audit before the source exception

## Source-supported contract

The pinned [official JEPA-WM model card](https://huggingface.co/facebook/jepa-wms/blob/9b9c41ef249466630dbf1a20e78391865d07b3b9/README.md) identifies Wall's encoder as DINOv2 ViT-S/14, with 224-pixel observations and a depth-6 predictor. Its generic loading example is not a verified description of the Wall checkpoint's components. The actual Wall file contains no top-level image encoder.

[Paper v4, Appendix C and E](https://arxiv.org/html/2512.24497v4) describes a frameskip of five, concatenated action/proprioception inputs, dataset-level normalization, and trajectory-level training/validation splitting. This independently supports the hypothesis that a ten-dimensional Wall action input represents five 2D actions. It does not establish the exact boundaries or preprocessing of this released checkpoint.

The pinned HF model repository lists only its card and upload script among Python/config/text files. The pinned dataset repository lists conversion/upload/visualization scripts and packaging metadata, but no host predictor/encoder implementation. The official card directs code users to GitHub; GitHub was not accessed. No official non-GitHub source snapshot has been established. A compatible host must not be silently substituted or described as reproduced.

## Observed downloaded assets

- M1 and D1 receipts: `runs/assets_20261019T100016Z_865c8837/`.
- M2 receipts: `runs/encoder_assets_20261019T102219Z_be247d04/`; all three approved files downloaded. Weight SHA-256 matches HF's digest; exact revision/bytes and config hashes recorded.
- The image encoder is Transformers format, 223 F32 tensors, hidden dimension 384, 12 layers, six heads, patch size 14. Position embeddings have shape `[1,1370,384]`, consistent with a 37-by-37 pretrained patch grid plus CLS. Runtime interpolation is necessary at 224 pixels; its exact implementation needs verification.
- M2's generic preprocessor config resizes the shortest edge to 256 and center-crops to 224, rescales by 1/255, then uses ImageNet mean/std. These are observed config values, **not an approved Wall preprocessing choice**. Applying them to already-scaled/normalized float tensors could corrupt inputs.
- The current QIWM environment has PyTorch but lacks Transformers, safetensors and torchvision. No environment was changed. Installing a pinned isolated host environment is routine authorized work once the needed code/runtime versions are established; it does not authorize additional model/data assets.

## Dataset metadata and unresolved alignment

The approved compressed archive contains image episode 000 with shape `[51,3,224,224]`; states/actions each have `[1920,50,2]`. No full archive extraction occurred (declared expanded size 58,963,686,178 bytes).

Opcode inspection of the custom config pickle shows literal field/value adjacency: `normalize=False`, `l2_step_skip=4`, `n_steps=51`, `img_size=65`, `repeat_actions=1`, `n_steps_reduce_factor=1`. These are observations from opcode syntax only: no custom object was instantiated, and its runtime meaning is unverified. The generation image-size field differs from the stored 224-pixel tensors. It does not resolve resizing, pixel range, normalization or the extra frame.

Before running the host, require all of:

1. Pin and inspect an allowed source snapshot implementing the checkpoint architecture and action/frame slicing; strict state-dictionary loading with no missing or unexpected keys.
2. Verify encoder tensor conversion, positional interpolation, patch-token ordering and output normalization against the intended reference. A 384-wide tensor match is insufficient.
3. Audit raw values on a bounded training-side episode through Slurm; establish whether states are pre- or post-action and how the 51st image is handled. Keep temporal indexing explicit and preserve raw tensors.
4. Freeze trajectory/scene splits before any fitting or normalization-statistics estimation. Do not compute fitted statistics from validation/holdout data.
5. Use only approved local assets; no torch.hub/from_pretrained network fallback. Inspect scripts for automatic downloads and external tracking.
6. Validate a small CPU/interface run before requesting the next GPU allocation, charging every job to the existing 4/12 budget.

## Implementation decisions while host work is blocked

Continue mathematically grounded Stage A primitives independently. Adjacent LPS updates apply a local unitary and SVD split; truncation is opt-in with a recorded local residual and normalizers. That residual is gauge dependent and does not certify event error. TT updates apply a local stochastic matrix and use an exact identity-core nonnegative factorization with a conservative rank cap; nonnegative compression is not implemented. These algorithms support an engineering comparison, but do not establish matched representational capacity or a learned-world-model benefit.

## Completed bounded raw-value audit

CPU job 24566533 inspected episode 000 only ([report](runs/wall_raw_audit_20261019T102738Z_50fe8091/raw_value_audit.json)). Images are finite float32 in [0,255], and adjacent frames differ. Two action/displacement diagnostic RMSEs are approximately 0.576 and 0.642 for same-index versus next-index hypotheses. Neither establishes the source convention, particularly with collisions or action transformations; no mapping was selected. Episode 000 is now reserved as engineering/training material, not a future untouched evaluation episode. No fitted dataset-level statistics, full extraction or model execution occurred.
