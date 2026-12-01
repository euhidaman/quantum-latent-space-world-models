# Runtime correction, 2026-10-20 07:22 UTC

Jobs24646793/24646798 failed before their first fit, during initial GRU prediction: deterministic algorithms require cuBLAS workspace configuration. No completed fits/checkpoints. The original diagnostic wrapper already used CUBLAS_WORKSPACE_CONFIG=:4096:8; the new builder omitted it. Add the same export before Python and a startup assertion. No loss, model, data, seed, stream, steps, numerical thresholds or scientific protocol changes. Preserve both failed packages/reports.

One retry per arm, unique recorded_retry1/blind_retry1 tasks, 180s/1H100/2CPUs each. Failed cost .038888889GPUh/.077777778CPUh; two full retry reservations .10GPUh/.20CPUh plus audit .05CPUh fit original round cap .15GPUh/.40CPUh. If either retry fails, stop and diagnose; no additional retry is preregistered. Actual failed runtime mostly setup/imports, no measured training-rate update.
