# J2d corrected producer/auditor source — ACCEPT

UTC: 2026-10-20T17:10:06.493675+00:00

This closes both corrections in `portfolio_j2d_material_source_review_20261020T170801Z.md`. It is a material source acceptance, not an executable-package or result verdict. Checks job24679727 is reported submitted by the parent; no results have been inspected here.

The audit now independently enumerates every saved array shape and dtype. Rank-2/rank-4 bond dimensions are fixed from the declared n8 representation, not inferred from producer metadata. Selected steps must be int64 in0..32; complete probe, data, tree and initial/best schemas are enforced. The prior numerical replay/own-prior/independent-unit findings remain applicable.

Per-arm native state storage is now explicit and independently checked. Rank2 requires56 FP64 coefficients (448bytes), tree30 probabilities plus8 int16 parents (256bytes total), and rank4 uses its larger declared cores. The dense implementation also retains2048 posterior bytes per case; native-factor storage is not a claim that the implementation avoids dense state/workspace. Query batch bytes are separate. The parameter/gradient/two-moment figure is explicitly only an optimizer lower bound and excludes initial/best copies and autograd buffers; peak process RSS remains a different measurement.

No scientific threshold or objective was changed. The caller must still wait for passed checks and profile admission, reconcile allocation usage, and obtain independent acceptance of the exact frozen producer package before its fresh scheduler preflight/reservation/submission. Its helpers must match the measured check snapshot. Future audit package and observed outputs require their own gates. The measured timing remains uncertain until observed, and failure does not authorize an automatic retry or larger scope.

No numerical computation was executed in this review. Next review is the check result and exact producer admission; no additional experiment is proposed.

## Exact source hashes

- `PROTOCOL.md`: `c1db190a079f3e0dbc043af0589ca05e771578effae93b6d9a1f2cca0a5514b8`
- `produce.py`: `05b40771b1caccbb568b26d27fe35bc797749997e69f49a388fa022bb7de972c`
- `audit.py`: `8cb0e9873ca46982a1ae8ca64db157769b509ea9a25dbf22258f282dca719f35`
- `build.py`: `21d77a3380db73eb5a9b745612e411477f58e5beaf11633321a6b134614ddd66`
- `io_guard.py`: `2baa33e1a54c8505ce397cf606f747a054a7ea658a111ec66372b1f04abbaba0`
- `refine.py`: `22bb9dceb59f5ae1e3327557d3714b1f517c1001e577579617f2ceb9652255cf`
- `replay.py`: `4721d6f481b2f49b46a484a9975dc34b2675c29a1b476b06c6df5ad303015383`
