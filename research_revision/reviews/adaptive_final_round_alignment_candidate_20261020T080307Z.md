# Final-round alignment candidate and pinned-source audit — REVISE conditional-training scope

UTC: 2026-10-20T08:03:07.584436+00:00

Source commit13cf1d9c7e476f53c17714d2e0f1dc239a883ce0. Read-only inspected files:

- `/home/euhid/qiwm_nibi/research_revision/sources/jepa-wms-13cf1d9c7e476f53c17714d2e0f1dc239a883ce0/app/plan_common/datasets/wall_dset.py` SHA256 `796481642a6be27b5ebc55667d2963486c62b3ef4e9568f0fd8c2b0261c5444b`.
- `/home/euhid/qiwm_nibi/research_revision/sources/jepa-wms-13cf1d9c7e476f53c17714d2e0f1dc239a883ce0/evals/simu_env_planning/envs/wall_env/envs/wall.py` SHA256 `b7e1ae48a5d3c63497605d4dd7ed63f1f19dcbdbb44574d227b9e268a39ba463`.
- `/home/euhid/qiwm_nibi/research_revision/sources/jepa-wms-13cf1d9c7e476f53c17714d2e0f1dc239a883ce0/evals/simu_env_planning/envs/wall_env/data/wall.py` SHA256 `4e37f98d059ac3ab829a58d39c1af94959041cceb84524b172058b5cc4fb7d46`.

WallDataset.get_frames directly indexes images,states,actions with the same indices. DotWall.reset/step renders the returned dot_position; _render_dot is deterministic conditional on location/configuration. Its RGB conversion masks the dot where wall pixels are black. The dataset generator starts a locations list at the initial location, appends transitions, and renders that locations sequence. This supports checking alignment but does not identify the export convention of the specific approved ZIP: I did not find archive-producing code proving the stored50state/51image convention. The unequal lengths alone do not prove an offset.

One highest-priority next test, conditional on accepted Round2 evidence: a prospectively fixed raw-image/state/action alignment and cache-provenance diagnostic on exactly the16already used episodes. Compare all declared lags−1/0/+1 with valid-index masks, report per-episode and state-equal-pair raw-image differences and fixed geometric alignment errors, preserve every candidate rather than selecting favorable examples. No new dataset, encoder campaign or model training is needed to establish this first dependency.

Important controls:

- Define lag sign explicitly as the image/state index equation. Deduplicate and hash raw members; verify cached frame IDs/payload hashes/preprocessing against approved references.
- Fix raw224pixel versus source coordinate scaling, axis order and resize convention from code. A red-dot intensity centroid can be displaced by quantization and wall/border masking; calibrate its expected bias or use an explicitly defined visible-pixel render match. Do not interpret a small centroid residual as exact physical-state truth without this control.
- Check action-to-state transition timing independently of image-to-state lag, including collisions/stops. A state reindex that helps images can break action conditioning.
- Compare raw images for identical physical states before attributing feature differences to latent stochasticity or encoder/cache bugs. Source determinism does not establish archive determinism. If raw images match but encoded features differ, investigate the already pinned preprocessing/cache path separately.
- Treat all16episodes as previously used engineering data. No corrected-data generalization claim or protected-test access follows.

Do not yet freeze an automatic 'one changed state index' training branch. A lag requiring state[t−1] makes the current initial frame0 undefined; endpoint labels, raw action blocks, normalization and comparable window set all need an explicit deterministic rule. Altering the window set or extracting position from pixels introduces more than the proposed simple reindex. A paired correction is reviewable only after the prospective conditions fully specify valid inputs/actions/targets and a scientifically fair as-is comparator, with total cap including diagnostic, failures, training and audit. If no such matched correction is justified, close the finalround with verified alignment findings rather than spend on scaling.

Current status: Round2 audit pending at task receipt; this review authorizes no job or numerical computation. Exact last-round protocol/cost/implementation remains gated after Round2 results. No new quantum training recommended.
