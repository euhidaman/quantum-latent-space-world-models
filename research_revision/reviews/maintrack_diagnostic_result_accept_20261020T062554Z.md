# Independent diagnostic execution and saved-output result review

UTC: 2026-10-20T06:25:54.218038+00:00
Verdict: **ACCEPT execution/evidence; scientific competence gates FAILED. Stop scaling.** This is not acceptance of predictive competence, a bottleneck attribution or quantum usefulness.

## Evidence and accounting

GPU job24643953 completed0:0 with147allocated seconds,1H100/2CPU/16GiB/one node on approved base allocation; program114.625seconds. CPU audit24644263 completed0:0 with66allocated seconds,1CPU/8GiB/noGPU; numerical audit19.670seconds. Read both allocation/accounting receipts, unchanged source hashes (19GPU and14audit), audit log and identical home/scratch audit reports. Reviewed implementation of the independently coded saved-tensor reductions before execution. Audit binds all21saved tensors (1,441,932,417bytes),14fits,13,000updates, all metric/variant/schema/state/stream checks, six old checkpoint parity comparisons, decomposition and frozen gates. I did not rerun inference or repeat all tensor reductions in this reviewer process; this acceptance relies on inspected audit code and its verified execution/report, rather than claiming a second model run. Causal/repeat/strict-forward-restore checks remain producer runtime assertions.

GPU report SHA256: d37f1feb77a4a31c1669578306f14bd284b8456901bebd3b4326a768b09cf10b
Gates SHA256: 5231069178f0c5090485266d1b7fc19f95443050fda8faaa556153d2b3e55177
Audit report SHA256: f17d43deb46f3ac83a85928b8bb9e90fa32d696b91873e1d92aafcfc9ca0cd1c
GPU manifest SHA256: 1a144a45ef2a155ffbfa0469b2d5b84a7604768aa58c247211cfb4e5caff9fde
Audit manifest SHA256: 3dd08d08d0c9917c538a2f512a3e909c72d2781906e9be4501c19d2e3d81c97c

Global spent0.168611111GPU-hour/0.641388889CPU-hour, remaining3.831388889/11.358611111,zero reservations at inspection. Diagnostic spent0.040833333GPU-hour/0.111111111CPU-hour,remaining0.459166667/1.388888889. Charges include full GPU-associated CPU allocation and CPU audit. These are the same original global and nested budgets.

## Observed findings and interpretation

- Old H0 tiny feature reconstruction energy ratios0.18372/0.18269 miss0.01, while proprio ratios0.000632/0.000126 pass. This feature failure already occurs without recurrence. It does not identify an irreducible pooling floor.
- The ordinary residual predictor substantially improves over its paired absolute-output control. Tiny feature persistence ratios approximately0.146–0.221 still miss0.10 at required horizons; tiny proprio fits are much closer. Zero output heads and identical shared initialization make the absolute/residual comparison interpretable as this skip/fitting intervention, not as equal initial predictions.
- Development residual H1 feature persistence ratios0.97120/0.97096 miss0.90; H3 ratios0.83174/0.84000 pass. Proprio ratios are below1 at all horizons. Thus a blanket claim that the new residual control loses persistence is false, but the prespecified across-horizon competence gate still fails in both seeds.
- Trained blind residual feature means beat recorded-action residual at every horizon in both seeds; recorded actions improve proprio means and every listed development trajectory's proprio error relative to blind. Action-information failure is endpoint-specific; it does not mean actions contain no useful information. Neither controlled fitting comparison establishes physical counterfactual truth.
- Existing dense models have development H0 feature error1.895–1.930 and similar future error. Decomposition shows substantial negative cross terms, so the terms cannot be read as independent additive causal percentages. Old fresh-rollout metric differences versus pinned prior metrics are at most2.34e-7, inside declared tolerance. These observations motivate a reconstruction/readout diagnosis, not a proof that dynamics are irrelevant.

All four frozen scientific gates fail. Two seeds, three tiny train windows and four repeatedly reused development trajectories in one geometry cannot support a generalization, SOTA, planning/calibration or quantum-mechanism claim. Preserve all controls and failed criteria; do not lower thresholds, tune or add fitting to rescue a conclusion.

## One next hypothesis

The fixed affine feature head may itself preclude the tiny visual threshold in exact arithmetic. The separately prospective, costed rank-bound analysis is the smallest target-only check; a low bound would leave optimization/earlier compression unresolved. No new fitted experiment or scaling follows. Next review: exact bounded-analysis submission/result; final report must keep all four failed gates and scope limits visible.
