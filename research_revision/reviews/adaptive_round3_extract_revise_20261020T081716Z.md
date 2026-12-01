# Final Round3 extraction package — REVISE protocol checks

UTC: 2026-10-20T08:17:16.166502+00:00

Exact manifest `0f3b4da377c087b969ce8d6ac89acaf03a19b81d92896c4fb582652babbd36cc` at `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r3_extract_20261020T081549Z_42ddba51`; all14source hashes match. Request1CPU/8GiB/180seconds is .05CPUh; no GPU or world-model execution. Scoped approved archive/member hashing and selected16episode extraction are consistent with boundaries. Raw-coordinate lag math, training-only affine fits and conservative candidate conjunction match the protocol. No numerical tests or raw-image computation executed by reviewer.

Required corrections:

1. The protocol declares repeat-state identity fixtures, but tests() currently checks only centroid axes and nonlinear lag calibration. Add a small known equal-state/equal-image and equal-state/different-image fixture through the actual pair-statistic implementation; test the statistic used by the strict candidate conjunction.
2. calibrate() may return condition=inf for rank-deficient input. Since write_json uses allow_nan=False, that intended inconclusive outcome would instead cause serialization failure. Represent nonfinite conditioning explicitly as null plus a reason/flag; preserve the prescribed inconclusive status and no regularization. An inconclusive calibration is an interpretable result, not a reason to invent a fit.
3. The protocol says8MiB JSON per task, while write_json enforces8MiB per file. Enforce cumulative output budget or prospectively clarify the intended bound before the snapshot is accepted; include observations/report/dependencies as appropriate. Preserve error evidence if the bound is exceeded.

Before the later separately gated dependent audit, require target manifest hash, completed/accounted ledger and allocation evidence, and validated output paths before loading target created_files. Current audit checks report/artifact hashes but does not consume the manifest binding already supplied by the builder. Also distinguish independently implemented centroid/calibration arithmetic from the shared equal-state pixel-statistic code; do not describe every computation as independently implemented.

Archive validation is appropriately scoped to receipt/size and exact accessed member SHA/CRC rather than claiming the entire archive was rehashed. Freeze corrected package, preserve this unsubmitted version and request exact review. No data-index correction, reencoding, training or fourth round is accepted.

One priority remains the declared raw timing/cache consistency diagnosis. Next review: corrected immutable extractor package before submission.
