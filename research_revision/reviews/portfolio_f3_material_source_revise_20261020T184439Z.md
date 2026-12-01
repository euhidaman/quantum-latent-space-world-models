# F3 material implementation — REVISE before freeze

UTC: 2026-10-20T18:44:39.209762+00:00
Source directory: `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/fourier_amortization`
No numerical execution by reviewer.

## Consistent scientific core

Grid column orientation and reverse-plan query construction match chronological action application. Visible t0 assimilation, transition/available-likelihood/compression order, missing masks and own-prior recurrence match the revised protocol. A_H/A_P share the amplitude architecture and initialization recipe; E_P uses the disclosed alternative output law. Training inputs/targets are reference-supervised, while development recurrence owns its state; no realized future observation enters inference. Fixed Fourier controls,256/512 grid check and all1000updates per arm remain appropriate. The real-to-complex and translation fixtures have the correct algebra. No new scientific arm or family-level veto is requested.

## Required executable/audit corrections

1. Complete exact schemas/dtypes/cardinalities and finite/unitmass checks for data.npz, predictions.npz, all9initials/90stepcheckpoints and9model reports. Verify saved scores_* equal the actual pertrajectory reductions of their saved *_kl arrays BEFORE using them for bootstrap. Currently arbitrary scores arrays could pass mean-only checks elsewhere and produce an unchecked interval. Independently reduce C1/C2 and compare the full condition/model-seed detail, not only Booleans through the imported producer decisions function.
2. Independently verify every claimed numerical output, including TV/Hellinger, immediate TV/Hellinger/KL, saved control forecasts and uniform arrays, not just final-owned KL and selected densities. The present auditor leaves those reportable outputs unchecked. Use existing declared replay tolerances; keep exact saved-array arithmetic tolerance distinct from cross-FP32/FP64 model replay.
3. Regenerate seed-defined initial model tensors and verify common hidden initialization/paired A_H-A_P states. Save or hash actual sampled indices per seed/arm and validate paired1000x128 streams. Check exact100,200,...1000 curve entries, finite losses/gradient norms, finalcheckpoint identity, parameter/storage counts. No optimizer-retraining audit is required or represented by this check.
4. Verify the nested checks-manifest SHA before reading its contents to derive data_path; guard the resolved owned scratch data path and original checks provenance. Current target() binds producer records but audit directly follows the nested manifest without that check. Add pre-write and actual-size bounds for the fixed data/prediction/checkpoint artifacts, preserving any failed partial outputs.
5. Replace the loose full-workload timing claim with separately measured producer and auditor admission estimates. Current20x Torch recurrence/readout omits its evaluate() immediate-prediction work and does not measure the independent NumPy audit path;18initial/final model evaluations plus3controls/reference generation,90calibration/checkpoint events, serialization andbootstrap need countable coverage. Measure representative real paths and extrapolate fixed counts with margin. Include observed import/shell overhead in whole-allocation requests. This may remain under proposed caps, but180s audit is presently not justified by an independent audit measurement.
6. Preserve named check diagnostics/maxima and phase progress before assertions. Existing grid tuple is useful; recurrence/gradient/causal assertions need enough saved/logged context to distinguish failure. Avoid repeating the earlier unlocalized-check failure pattern.

## Limitations retained

FP64 audit reconstruction uses a freshly evaluated basis versus the saved FP32 model buffer; the frozen1e-4state/forecast and1e-5KL criteria define the permitted implementation discrepancy. Initial/final finite schema and decision-boundary checks must prevent silent mismatch acceptance. Same network size/updatecount does not equal training work or optimization fairness, especially A_H without future-query loss. The1024-byte cached dense belief must remain distinguished from24logical coefficient bytes. Shared model tables, networks and exponential workspace are real costs.

No performance or family conclusion follows before independently verified results. Revise these implementation controls without changing the prospective scientific criteria; then request source/exactpackage review.

Next review: corrected material source and later exact checks package.

Reviewed hashes:

- `process.py`: `1a3d7b36cdc06ebdf4c71142e51b9043d295a4baa4421dbe37d96142bd37570c`
- `models.py`: `0300a201ff70bb434508c6550e5bb4c11aafedb395cf6320caf25d1cee6ba6b7`
- `checks.py`: `81f6c67721dcf5791ed1f1efdf8a10e9570b9d74573464d4af2a950733a2cc51`
- `fit.py`: `ce405da90fb6ad4f5b39c2c9bfaab2e9c917a6fbdebeda94a70be4815725a9f7`
- `audit.py`: `ce222dd5da25331402a3aefcffa458a6c2abec869cb70881b8f00ff3e3c94946`
- `runtime.py`: `0bd07d5074f7631849d91da5f45b8c89ac94ce214179950d85bed5bc05ce9341`
- `build.py`: `93e40de1968274b7663463db13ac8dd49ed1f6b20cab031742d5d3125e9a563e`
- `PROTOCOL.md`: `3b44ec2439b32a603d4b42a0faf3eb17f70e713badaae0451484718b20fec722`
