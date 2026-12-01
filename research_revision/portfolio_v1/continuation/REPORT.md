# F4 classical duration diagnostic — completed and independently accepted

The six fixed runs completed2000updates and passed independent saved-output checks. Every500-update reconstruction matched F2 weights, predictions and all500loss values bit-exactly. Longer optimization improved every seed by the frozen≥.01KL screen, but **both classical competence gates still failed**. No thresholds were revised.

| Family | Seed17 primaryKL | Seed29 | Seed43 | Median |
|---|---:|---:|---:|---:|
| Classical9 |0.250929087|0.250717608|0.251803260|0.250929087|
| GRU8 |0.151147116|0.219998478|0.217371983|0.217371983|

Primary metric is mean oracleKL overt4..23 on128reused development trajectories. Competence requires median≤.1,≥25%improvement over uniform, and everyseed better than uniform. Uniform=.808655360. Both exceed the absolute threshold. Data/model/initialization/Adam.003/clip1/batch32/FP64 are unchanged; only duration changed. No development checkpoint selection or new data occurred.

## Effect and interpretation

Relative to500updates, C9meanKL change−.283124968,pairedseedSD.015536914; conditional trajectory bootstrap95%[−.290286296,−.272531849]. GRUmeanchange−.040112269,pairedseedSD.036974768; conditional interval[−.051478945,−.027360055]. These intervals condition on the three trained seeds; they do not establish population training uncertainty. Independent units remain trajectories, not correlated time steps.

C9final parityKL is approximately.0173–.0182; within-parityKL remains.2334–.2336. All C9seeds converge to similar errors. Its final two-history output-response sums18.48–18.78 show that the original near-reset initialization is no longer its entire observable behavior. This does not prove equal hidden memory or rule out an optimization-basin effect. GRUvariation is substantial. Duration explains part of the original weakness, not all remaining error. HQMM500versus classical2000 is unequal training exposure; no fair new quantum/classical comparison or quantum benefit follows. F5's exactd3 obstruction remains.

## Integrity and resources

Producer24655284: COMPLETED0:0,225allocatedseconds,1H100/2CPU/8GiB; runner204.772968s,peakRSS1424124KiB. All19source and22created-artifact hashes verified. MeanstepC9 .01628–.01671s,GRU .01505–.01527s. All initial/replay500/final checkpoints, optimizer and RNG states,2000loss/gradient/timing values perarm and batchstreams remain preserved.

Audit24662587: COMPLETED0:0,22allocatedCPU seconds,runner1.279988s,peakRSS493000KiB. Maximum CPU prediction replay error1.0103e-14; independent metric difference1.3323e-15. Exact artifact/arm counts, independent Bayes oracle, causalprefix/maskedlabel checks, action response, optimizersteps/settings, parity decomposition and initial/final memory probes passed. No failed run/retry.

Total actual.0625GPUh/.131111111CPUh, below inclusivecap.12/.30. Producerbase GPU route and auditapproved CPU route passed eligibility/test-only and allocation checks. Dependencies SHA46eabc8e21d5a53cb7252fdcea6e8dbed4b8cf716c6a2a3f8c49987f02c79348.

[Producer report](../../runs/portfolio_continuation_train_20261020T103302Z_debada98/report.json), SHA5aa9de3fa7cb824bb5474985d314cb04cb6f55541ea7bd5b7d84693da190e64f; manifestcfa537a7e27821cc1ca882ea226abc8c0dd8ecb702477678c22ec68e8992cb74.

[Audit report](../../runs/portfolio_continuation_audit_20261020T132606Z_698f3c77/report.json), SHAa391ac8bdd5e34c1af469395538bb215132b8d417f96487da7930b5eabed00a9; manifest64e1167a6bfc769f8c5dba4b02d5e708dfaec0ba3eeb841fdf22961f204ad676.

## Next gate

Final independent result interpretation ACCEPT: [review](../../reviews/portfolio_continuation_final_result_accept_20261020T132950Z.md). Do not repeatedly double training duration or scale the quantum family from these findings. Select at most one precise classical learnability diagnosis after review. The conditional initialization and controlledEM notes are alternatives, not an approved sweep or permission to relabel scientific failure as success.

Selected next dependency: a bounded controlled classical9EM competence test, following the final reviewer recommendation. Protocol: ../classical_em/PROTOCOL.md. No new quantum comparison is authorized by this result review.
