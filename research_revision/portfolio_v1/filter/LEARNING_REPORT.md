# F2 learning comparison — audited, competence failed

Four families × three paired seeds ×500 updates on the fixed classical controlled ring process. Same256training trajectories,128development trajectories, observation gaps8..15, batch32, Adam.003, clipping1, FP64. No hidden-state or oracle targets used in fitting. Target symbols during gaps are scored for training but never fed back into inference. These are development results, not protected confirmation or visual transfer.

| Family | Oracle KL seed17 | seed29 | seed43 |
|---|---:|---:|---:|
| HQMM3 |.199817|.215446|.231754|
| Classical9 |.551961|.523938|.526926|
| Classical4 |.509696|.546286|.533976|
| GRU8 |.233846|.236191|.238817|

Uniform KL=.808655. Both declared classical competence gates failed: median primary KL had to be≤.1, plus improvement criteria. All12fits completed; no failed allocation/retry. HQMM-minus-GRU paired mean−.020612nat, seed SD.013483; conditional trajectory bootstrap95%[−.024448,−.017163]. This interval conditions on the three trained runs, not population training uncertainty. HQMM-minus-Classical9 mean−.318602. These measured contrasts do not establish a quantum mechanism.

Initial two-history memory TV sums differ sharply: HQMM.0748–.1300,Classical9.0000221–.000365,GRU.0185–.0812. Final HQMM/GRU≈18–20,Classical9≈1.7–2.1. This one probe does not characterize full state capacity. HQMM steps≈26–27ms versusGRU≈15ms. Parameter/state size and initialization/optimization confounds remain; no resource dominance established.

Producer24654197:137allocatedseconds,1H100,2CPU,8GiB. Audit24654475:31seconds,1CPU,8GiB. Stage cost.038055555556GPUh/.084722222222CPUh. [Producer](../../runs/portfolio_filter_learning_train_20261020T100521Z_d83df861/report.json),[audit](../../runs/portfolio_filter_learning_audit_20261020T101136Z_f27b3bc1/report.json),[independent review](../../reviews/portfolio_filter_learning_result_accept_20261020T101727Z.md). All12checkpoints/initialweights and batch streams preserved; CPU replay max2.676e-14 and independent metric max4.441e-16. Optimizer states were not saved; deterministic retraining inputs are preserved, not optimizer-continuation recovery.

Next: no-fit parity predictor and exact KL decomposition. Known ordinary parity dynamics may explain much of the gap. This is a prospective explanation audit, not a change to F2 thresholds. Defer additional fitting until the decomposition is audited.
