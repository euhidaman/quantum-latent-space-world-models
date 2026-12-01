# Inspected official source snapshots

User authorization: official public JEPA-WM source linked by its paper, plus necessary official source dependencies over HTTPS. No authentication, private repository, push or research upload. These are selected source/config/license files, not full repository archives; no model/dataset/media payloads were fetched.

| Repository | Pinned commit | Files / bytes | License |
|---|---|---:|---|
| facebookresearch/jepa-wms | 13cf1d9c7e476f53c17714d2e0f1dc239a883ce0 |87 /852173|Main CC-BY-NC4.0; inherited per-file MIT/Apache2 notices and THIRD-PARTY-LICENSES.md apply|
| facebookresearch/dinov2 |7764ea0f912e53c92e82eb78a2a1631e92725fc8|33 /190549|Apache2.0|
| huggingface/transformers (v4.32.0 conversion reference) |41aef33758ae166291d72bc381477f2db84159cf|3 /53582|Apache2.0|

Each directory contains SOURCE_MANIFEST.json with exact paths and SHA256 hashes; JEPA-WM and DINOv2 downloads additionally verified Git blob SHA1 against the official tree. Each invocation rechecks all listed hashes. Upstream source files remain unchanged.

## Inspected execution boundary

JEPA-WM `app/vjepa_wm/modelcustom/simu_env_planning/vit_enc_preds.py`, `utils.py`, `video_wm.py`, `app/plan_common/models/dino.py`, predictor modules, dataset/preprocessor/transforms and their source imports were inspected. `torch.hub.load`, URL checkpoint fetching and optional LPIPS/image decoder initialization can download weights. Local adapter scopes the first two callbacks to exact approved local assets; optional decoders are not constructed. The source's import-time hub validator override is restored immediately; no permission bypass is used. Local config fields referring to external paths/URLs are never followed.

DINOv2 `hub/backbones.py`, vision_transformer/layers use `pretrained=False`, then strict local state loading. xformers optional path is disabled. The original encoder's interpolation offset0.1, antialiasFalse, patch tokens and final normalization remain in use.

Transformers conversion **entry point is never executed**: it contains hub/image fetches and optional upload. Only inspected pure AST functions `create_rename_keys` and `read_in_q_k_v` are executed with a tiny local config to verify exact inverse renames/QKV concatenation and round trip. The manifest's inspection-only note refers to the full script. No Transformers package or HF forward model substitutes for the original encoder.

`baseline/offline_wall.py` installs an in-process socket-connect/name-resolution denial before imports. Environment offline flags and local cache paths add independent protection. No external tracking or persistent service is started. Python bytecode and plotting caches are redirected/disabled in each run. Cluster wheels are installed offline into a new project environment; the setup run records wheel hashes and resolved versions.
