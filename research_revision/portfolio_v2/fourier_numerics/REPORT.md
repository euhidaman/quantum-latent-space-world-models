# F3 numerical diagnosis —21 October 2026

Job24718806 completed0:0 with82allocatedCPU seconds;0GPU. Runner46.3777s, peakRSS702248KiB. All18initial/final checkpoints and sixroutes completed,108comparisons. ReportSHA7449ff401dd9a7324242f52009082bfaa9b2c9a64bdee724ada516aa7be31cd2. Exact package and report: ../../runs/portfolio_fourier_numerics_diagnose_20261021T033633Z_a0c50aa4. Independent diagnostic result review034128Z accepted completion only; final qualified disposition034816Z retains F3 numerical failure.

| Route | Passing arrays | Maximum state discrepancy | Maximum KL discrepancy | Descriptive C1/C2 |
|---|---:|---:|---:|---|
| numpy64_basis | 154/162 | 5.40121433e-06 | 0.000121299088 | true / false |
| numpy64_exact | 154/162 | 5.2897022e-06 | 0.000118795463 | true / false |
| numpy64_tables | 154/162 | 5.35945704e-06 | 0.000120362121 | true / false |
| torch32 | 150/162 | 8.31857324e-06 | 0.000186736392 | true / false |
| torch64_basis | 154/162 | 5.40121434e-06 | 0.000121299088 | true / false |
| torch64_tables | 154/162 | 5.35945705e-06 | 0.000120362121 | true / false |

All FP64routes fail KL checks for A_H211/307final and E_P allinitial/final models; all state/forecast checks pass. Samebasis/table NumPy versus Torch64 disagreement across outputs is at most3.245e-13. The original exactbasisroute reproduces the original failed maximum. Substituting savedroundedbasis or operatorrounding does not repair the failure. CPU32 does not reproduceGPU32 within the original limits either. This supports numerical recurrence/backend sensitivity rather than a basis-only verifier defect; it does not isolate every GPU arithmetic operation.

Worst exactroute discrepancy is A_H211final, trajectory133, origin24, query1: replayKL.2085431781 versus saved.2084243826. Mean absoluteKL discrepancy for that model is7.426e-8, but16of18144elements exceed1e-5. Worst-case predicted outcome probabilities are all above.0062; therefore do not attribute this example simply to probability-floor tails. All arrays and worst-case contributions remain in the report; aggregate stability does not pass an elementwise gate.

Original audit24718159 and all fixed tolerances remain failed/unchanged. No fitting, checkpoint selection, new data or threshold change occurred. Full producer/reference/checkpoint/summary audit was interrupted by the first failure; independently reviewed completion of the remaining checks may be justified, but cannot convert the numerical failure into a pass. Dependent fitting remains paused pending that decision.
