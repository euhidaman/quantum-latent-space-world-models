# Independent feature-preparation preflight review

UTC: 2026-10-19T16:48:43.183885+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: REVISE — do not submit this exact package until cache-path correction is reviewed.**

Run `aux_features_20261019T164749Z_49c511b4`.1H100/2CPU/16GiB/5min costs0.083333GPUh/0.166667CPUh, within reconciled remaining3.987222GPUh/11.707222CPUh. No budget expansion or new assets are needed. This is preparation for the auxiliary engineering pilot, not core training.

## Required correction

`job.sh` omits MPLCONFIGDIR and XDG_CACHE_HOME, although load_wall imports the reference VideoWM and matplotlib. The default matplotlib cache may create files under `/home/euhid/.cache/matplotlib`, outside the user's permitted write roots. Set explicit MPLCONFIGDIR and XDG_CACHE_HOME inside existing checked/owned per-run directories and MPLBACKEND=Agg; record those directories in the created-files manifest. Refresh hashes and obtain a corrected-version ACCEPT. Relying on an unrecorded inherited shell variable is insufficient here.

Also add explicit float32 and [0,255] validation for every selected image payload, to establish the baseline preprocessing contract across all16 episodes rather than assuming it from episode000. Current code checks finite values and shape only. These are routine preparation corrections, not a new scientific decision.

## Otherwise inspected

All reviewed manifest hashes match. Fixed metadata member hashes, trajectory hashes, CRC/size checks and48 cross-split RMS pairs precede selected image reading. Frozen-source verification and strict local model loading are reused unchanged. Only initial encoded observation enters each H3 rollout; independently encoded future images are targets. Reference unroll explicitly expands a single context across the four action candidates, so candidate batching is supported. Host weights are frozen and hashed before/after. Inputs/output paths and unique writes are guarded; no training or new download path is present. The new one-shot launcher retains budget/concurrency/preflight/reservation guards, with passed gate reports verified by hash. Actual output validity remains unobserved until execution.

The data remains a single-layout training/validation engineering sample. Near-trajectory screening cannot establish scene independence. Cached features or future scores cannot validate quantum-inspired core replacement, because the host transition remains intact.

One prioritized hypothesis remains valid learned auxiliary plumbing in both PSC and TT. Classical explanation is ordinary position/action prediction plus residual capacity; leakage, invariant failure or information mismatch falsifies validity. Smallest fair comparison remains the frozen one-capacity/two-seed pilot. Only this preparation cost is under review; training and replacement scope are not approved by this verdict.

Next review: corrected package immediately, before submission; then its output/accounting, with parent-coordinated bounded cadence. No autonomous monitoring is running in this reviewer.

## Exact reviewed SHA256 tuple

- `manifest.json`: `164b3da78b129969f69f82181b90ea39acdb288d602d278816ead02c56c0d52f`
- `config.json`: `c8b04a11803c22a2e0a7c88cb487a6efbdc33c15c780a983bfd5f7c1fbd311ad`
- `data_manifest.json`: `2da95b2cb55035bb48ab08016098ed54144f4bdea4030c40f927161f16a63d0f`
- `job.sh`: `ce092805d7a9d9bebd71b8e58fb7e223ece516a1034fa69a5aab47793b8887f2`
- `offline_wall.py`: `f43afe9329e533b5696e23b0c1ebaa61e05937411c669a0db78427c58870aeba`
- `prepare_features.py`: `980483925ad7a265b65dd2a8e81995810f4c79f495df0131bebb951ec6ca6a9c`
- `protocol.md`: `798a85ab25c1b93071fbff5230393fef38f79a444f9b12dea020e680c857bae9`
- `submit_pilot_gpu.py`: `fbd9d360ead23b0de1123ab7e89939b51f97e9b223d2754206410ab0582e16ad`
