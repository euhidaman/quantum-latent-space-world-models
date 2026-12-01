# F3 final qualified disposition and next-question review

UTC: 2026-10-21T03:48:16.371394+00:00

**Verdict: ACCEPT complete adjudication and the qualified failed-validation disposition. F3's original numerical criterion remains FAILED; this is not acceptance of a fully validated successful experiment.**

## Verified evidence

Producer report `0d4604892740dd21817e3c3db984ec02726f46d1c60cb66134db9b045e92d539`; six-route diagnostic report `7449ff401dd9a7324242f52009082bfaa9b2c9a64bdee724ada516aa7be31cd2`; adjudication report `fcd2f1d7d7cf24689d0851cea79e875574ce3f61e577b333a6c8aa1ed21a7760`. Adjudication manifest `dbdfe6a299cdab5442c2bcf30b5674365e56b75f043b6e2caa31e9fd807ac956`. All17source hashes, two adjudication output hashes and12producer/diagnostic/failed-audit reference hashes match. The durable event log contains162model-array comparisons,18completed model replays,90intermediate/final checkpoint validations, and a completed-check event retaining8failed arrays. Together with9validated initial checkpoints this accounts for all99checkpoints.

Job24719659 intentionally exited1 with statusFAILED after56allocatedCPU seconds, approved1CPU/4GiB/0GPU; the terminal receipt and ledger agree. Runner23.467s,584264KiB peakRSS. All original checks completed, including generator/reference/query/control, schema/finiteness, initialization, paired training streams,90curve entries, final-step selection, detailed-to-summary score reductions, fixed decision comparisons and exact saved-score bootstrap. This is independent executable audit evidence; reviewer inspected sources, compact records and hashes without rerunning numerical workloads.

Eight retained KL-array failures comprise61element exceedances. Maximum1.187954627e-4 exceeds the unchanged1e-5 limit. Other checks passing does not erase that gate. Diagnostic24718806 already ruled out checkpoint-basis/operator rounding alone as a remedy; matched FP64 implementations agree closely, and CPU32 also fails against GPU32. No further replay/tolerance hunt is recommended.

## Scientific statements now supportable with the failed-gate qualification

Independent replay and saved-score arithmetic agree on C1true/C2false. Mean forecast KL: A_H0.06020144, A_P0.04881576, E_P0.02848425, amplitude6projection0.06104536, amplitude12projection0.01898658. A_P improves both same-family reconstruction and six-coefficient projection under the frozen descriptive effect/seed/condition screen; it loses to the six-coefficient exponential pipeline in every seed mean. This is evidence of a useful task-directed approximation signal in this fixed simulator, **with failed cross-precision numerical validation**. It establishes neither quantum benefit nor broad family superiority. The stronger amplitude12 projection also prevents treating six-coefficient amplitude performance as a family-wide limit.

The recomputed paired trajectory bootstrap is conditional on the fixed fitted models and reused development design; averaging model seeds before trajectory resampling does not quantify new-training-seed uncertainty. Immediate A_P errors already exceed E_P errors on reference inputs, so learner-input shift alone is not a sufficient explanation for their relative gap. Remaining differences include representational bandwidth, fixed-constant amplitude parameterization, neural-map approximation and optimization. Calibration plateaus are not proof of global optimality.

## One priority next action

Prepare a **TRAIN-only coefficient-fitting diagnostic**, not another amortizer campaign: select a small fixed balanced subset of original training posteriors without inspecting their scores; compare the exact frozen amplitude and exponential families atK3/K6 using the same FP64 implementation, predictiveKL+0.01H² objective, fixed projection plus predetermined seeded starts and fixed optimization budget. Use the existing learned K3 outputs on those same inputs as descriptive anchors. Embed K3 coefficients in K6 by zero padding as an explicit feasible starting point. Select only by the declared training objective; report every start/failure, objective curve and final gradient measure, and score the separate frozen query set without using it for selection.

A good attainable K3 solution that substantially improves the learned map demonstrates optimization/amortization headroom and refutes a capacity-only account on those posteriors. A poor local optimizer result does **not** establish a representation lower bound. A K6 improvement shows achievable benefit under greater bandwidth/parameters, not uniquely the reason the K3 solver failed. These optimized coefficients use exact posterior targets and are an oracle-assisted approximation diagnostic, not a deployable filtering algorithm, recurrent result or rescue of F3.

Freeze sample/starts/solver/convergence diagnostics and numerical audit before execution; profile a tiny bounded case to cost the full package. No concrete executable or spending request is accepted by this recommendation. A modest CPU-only envelope is plausible, but an invented runtime is not admission. Do not automatically launch input-shift training, a degree sweep or additional model-seed fits.

Global spent0.431111111GPUh/2.0825CPUh; remaining3.568888889GPUh/9.9175CPUh, zero reservations. F3 checks+fit+original audit+diagnosis+adjudication used42GPU seconds and263CPU seconds. Preserve each failed report and its accounting. Next review: a concrete separately frozen diagnostic design/package or a necessary closure correction.
