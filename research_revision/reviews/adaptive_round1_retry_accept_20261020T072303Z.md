# Round1 deterministic-environment retry packages — ACCEPT

UTC: 2026-10-20T07:23:03.575369+00:00

ACCEPT these exact two retry packages, each once through the reviewed atomic coordinator with fresh scheduler preflight and reservation. Dependent audit remains separately gated.

- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_recorded_retry1_20261020T072145Z_7b6117d1` manifest `a1666e5f3567fba7899bb2e086b6a72cf7a589a5795ceb6c7c28cc79c2c4cd54`.
- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_blind_retry1_20261020T072146Z_8bcdfc9d` manifest `29f5e05fbff9a462e47fb26d3b4973b814f285acf88f77a5e6d1ecb330eb06de`.

All17 source hashes per package match, and both new scratch directories are empty. Relative to failed packages, training changes only the startup assertion of CUBLAS_WORKSPACE_CONFIG. Each shell now exports `:4096:8` before the first Python invocation, restoring the successful original diagnostic's process setting. The additional changes are the explicit failure/cost note, unique retry task/path support, and stronger future audit checks for fresh-seed source equality and exact row/trajectory metadata. Original model, config, scientific protocol hash, assets, source checkpoints, loss, step counts, seeds, streams, parity thresholds and deterministic algorithms are unchanged. Allocation, routing, atomic coordinator and round contract code are unchanged from accepted versions.

The ledger registers exactly recorded_retry1/blind_retry1 in the existing frozen Round1, retains the failed original tasks/accounting, and shows no active reservations. These are pre-fit correctness retries, not score-driven reruns. All failed artifacts must remain preserved.

## Runtime and budget assessment

I reread the original completed diagnostic's measured PatchGRU residual/blind training times: approximately3.89–3.92ms/update for tiny/development.18,000 new updates therefore project about70–71seconds per retry. Latest failed allocations took69/71seconds before fitting, including28.24/28.24seconds inside the runner. Conservatively adding the entire failed pre-fit allocation overhead to projected training gives approximately140–142seconds, leaving about38–40seconds of the180-second request for remaining source loads, final/early evaluation, serialization, hashing and verification. These overlap imperfectly and are uncertain, but180seconds is a defensible bounded request; no completion guarantee or walltime inflation for priority is implied. If runtime exceeds it, preserve partial evidence and diagnose; do not silently increase scope or restart completed work.

Prior failures consumed .038888888889GPUh/.077777777778CPUh. Two full180-second retry requests add .10GPUh/.20CPUh; the planned180-second one-CPU audit adds .05CPUh. Total worst case .138888888889GPUh/.327777777778CPUh remains within Round1 .15GPUh/.40CPUh. Remaining after that worst case is only .011111111111GPUh/.072222222222CPUh, insufficient for another full paired retry. Global budget and closure reserve are unaffected by this local ceiling arithmetic and must still pass live admission.

No scientific result or quantum benefit is accepted. The fixed-duration classical optimization question remains the only current hypothesis. Next review: prompt state/result/failure, otherwise within30minutes while active. Exact dependent audit manifest must bind completed/accounted retry outputs and allocation receipts.
