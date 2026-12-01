# F3 failed-audit disposition and bounded diagnostic design

UTC: 2026-10-21T03:28:59.704000+00:00

**Result verdict: BLOCK final scientific acceptance. Diagnostic design: ACCEPT in principle, pending exact executable review.**

## Verified failure

Job 24718159 failed exit 1:0 after 13 allocated CPU seconds, one CPU/4 GiB, approved CPU account/base partition. The accounting receipt records the failed allocation; nested spending is now 0.034722222 CPU-hours and 0.011666667 GPU-hours, without reservations. Report SHA256 `957482acd2f5e662acda60251b6a87e7965114ea3de5a5d43bdfd893c591931b`. Audit source SHA256 `ef59bab421142c4aec54d053e9a47ff0cfe722b6f5b87c28b574190cf85a87a9`.

The first failing assertion reports `A_H_211_final_kl` maximum discrepancy 0.00011879546271553743 against frozen 1e-5. This is an approximately 11.88-fold exceedance. It does not establish that all other checkpoints passed: execution stopped here. The preserved producer's scientific results remain provisional.

## Source-based diagnosis

`models.numpy_model` loads the saved basis into its FP64 state dictionary but uses `process.project/decode` without supplying that basis. Those functions regenerate ideal FP64 Fourier values. The producer uses the rounded checkpoint FP32 basis. This is a real implementation-fidelity discrepancy, not evidence that it explains the observed error. The producer also casts transition/emission operators to FP32 and performs recurrent filtering in FP32; the existing independent replay keeps exact saved FP64 tables. Small arithmetic differences can accumulate and KL tails can amplify them. No cause is established without the fixed diagnostic.

## Required diagnostic contract

One 120-second, one-CPU/4-GiB diagnostic with no fitting or checkpoint selection is proportionate and affordable (0.033333333 CPU-hours). Preserve the failed audit and unchanged original tolerances. Compare all 18 fixed initial/final models, including immediate and recurrent outputs. Compare exact versus saved-rounded basis while holding other arithmetic fixed; compare NumPy64 versus Torch64 with the same basis and tables; isolate FP32-rounded transition/emission tables promoted to FP64 from truly FP32 arithmetic. Tensor contents/weights remain unchanged.

Persist per-comparison finite checks, maximum/mean error, argmax, first divergent recurrent time and unchanged-tolerance pass counts before later assertions. For KL discrepancies, report true/predicted outcome probabilities and relevant tail contributions at fixed worst-error indices. Record CPU/Torch/NumPy versions, thread/determinism settings and all source/output hashes. Recompute aggregate decisions only as descriptive stability evidence. Stable C1/C2 cannot replace failed elementwise replay. Diagnostic completion must be distinct from correctness acceptance.

No new scientific fit, widened tolerance, modified primary gate or dependency on a preferred diagnosis is accepted. Exact immutable diagnostic package review and standard preflight/reservation are still required. Next review: that package, then diagnostic terminal evidence; no recurring numerical retries.
