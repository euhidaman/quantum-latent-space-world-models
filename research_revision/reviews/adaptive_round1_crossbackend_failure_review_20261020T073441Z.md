# Round1 cross-backend audit failure and diagnostic completion design

UTC: 2026-10-20T07:34:41.481472+00:00

Verdict: **REVISE** original audit outcome; **ACCEPT design only** for one bounded same-backend diagnostic audit. No executable package is accepted by this document.

Failed audit report `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_audit_20261020T072934Z_8d056421/report.json` SHA256 `9b83d252f80a31abb404b14c004612d90071bcbec2392e95dc035c99f8d435e9` records6/884736 feature elements outside the unchanged1e-5 absolute/relative tolerance at the first final-model CPU replay. Greatest offending absolute error1.811981201171875e-5; original criterion failed. The trace cannot by itself prove floating-point implementation differences are the only cause. Original source hashes and saved model/output integrity need the remaining checks. Job24647607 FAILED1:0 after51 one-CPU allocation seconds, correctly charged and preserved.

A GPU replay of existing saved snapshots is a useful next diagnostic without retraining: require bit equality against saved predictions using the producer's backend settings, batch3, deterministic algorithms, TF32 disabled, cuBLAS workspace :4096:8, unchanged pinned software/model/data and exact state loading. This can establish consistency of saved outputs under that backend. It cannot turn the failed CPU/GPU elementwise reproducibility criterion into a pass or establish universal hardware/software reproducibility.

Required prospective reporting separation:

- Explicit original cross-backend criterion/tolerance and `original_cpu_parity_pass=false` when any original test fails; preserve the existing failed report.
- Per-final/source/early/physical-zero/reversed-output CPU mismatch counts, maximum errors and CPU metric drift, including both endpoints. No silent dropping after the first failure and no tolerance widening.
- Separate GPU same-backend bit-equality checks and saved-tensor metric/invariant integrity checks. Retain1e-10 metric arithmetic tolerance and frozen scientific thresholds; these are not substitutes for the failed original elementwise criterion.
- Record environment/device/dependency settings and qualify reproducibility claims. Do not summarize amended audit status as 'all original checks passed'. Any later round decision must acknowledge this remaining limitation.

Remaining Round1 resources after failed audit: .035277777778GPUh/.156388888889CPUh. A120-second1H100/2CPU request reserves .033333333333GPUh/.066666666667CPUh, fitting the unchanged cap with only .001944444444GPUh (7GPU seconds) and .089722222222CPUh worst-case remainder. This is effectively the last meaningful GPU audit attempt within this round; no automatic retry. Request is for diagnosis only, with reviewed unique task/package, fresh scheduler preflight and reservation. No new training or scientific branch is authorized by this review.

One prioritized hypothesis is that the saved-output discrepancy is backend arithmetic rather than a saved state/input mismatch; exact same-backend replay can falsify that narrow explanation. Defer the next scientific branch until this result is inspected. Next review: exact diagnostic audit package before submission, then immediate result/failure.
