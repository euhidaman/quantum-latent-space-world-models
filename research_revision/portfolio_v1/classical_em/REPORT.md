# F8 controlled classical EM — completed and independently accepted

All three exact saved C9initial instruments completed500full-batch EM updates on the original256training trajectories. They pass the unchanged masked-development competence criterion. No seed or checkpoint was selected; all128development trajectories and all outcomes were retained.

| Seed | Primary oracleKL | Final full-output training NLL | Mean EM update seconds |
|---|---:|---:|---:|
|17|.0735966651|.5877965276|.01043056|
|29|.0252960350|.5300373800|.01050113|
|43|.0232939161|.5298096974|.01081767|

MedianKL=.0252960≤.1, all seeds beat uniform=.8086554, and median improves by more than25%. Every seed also improves≥.01 over F4C9. Paired mean change versus F4−.2104211nats,seedSD.0286972; fixed-trained-seed trajectory bootstrap95%[−.2235548,−.2017956]. This interval does not quantify population training randomness. Seed17remains materially weaker than the other two; its result is preserved, not removed.

## What this establishes

A competent ordinary classical learned predictor exists for the current controlled categorical process. Its architecture has the same9state joint instrument and exactinitial distributions as F2/F4, but full-output sequence EM changes objective, training information usage and optimization; count parameters also admit boundary zeros. All observable labels were already available to F2/F4 losses. No hidden-state or oracle target entered fitting. These changes prevent attributing the improvement solely to the optimizer or training objective. They show the earlier weak classical gradient fits were not evidence of classical-family inadequacy or a quantum mechanism.

This is a small reused-development filter experiment, not a visual world-model benchmark, calibrated visual uncertainty, planning result or SOTA. No universal conclusion against density models follows. The density d3exact-capacity obstruction and the generic HQMM prior-art overlap remain separate facts.

## Verification

Exhaustive tiny hidden-path likelihood/posterior/count fixtures, monotonic EM update, zero-column retention and explicit impossible-visible/masked-zero support fixtures passed before fitting. All501training likelihoods perseed are finite/nonincreasing. Saved initial,step10,step100andfinal states preserve exact provenance. No development zero-support failures occurred; no floor or fallback was used.

The independent audit replays all predictions with row-wise NumPy propagation and the original Torch implementation using logoperators. Maxdifference1.44329e-15; independent metric difference1.33227e-15. Independent Bayes reconstruction, full trajectory/time scores, causal prefixes/masking, action response, memory probes, parity decomposition, training likelihood checkpoints, operator/state normalization and support semantics passed. All20source,6reference and13producer-artifact hashes were verified after execution as well as at entry. NoCUDAinitialization.

Producer24663643: COMPLETED0:0,36allocatedCPU seconds,runner16.999987s,peakRSS459252KiB. Audit24663847: COMPLETED0:0,23allocatedCPU seconds,runner3.236442s,peakRSS479280KiB. Total0GPUh/.016388889CPUh,59CPU-seconds, no failure/retry. Requests180+60seconds were based on prospective workload estimates; future comparable jobs should use these measured costs. ApprovedCPUbase/automaticbackfill and preflight/accounting receipts preserved.

[Producer](../../runs/portfolio_classical_em_produce_20261020T133923Z_0f0e9613/report.json): SHAc250056745eff61d89a81e728350e31d17914256a6e37c355f40317f946dd12a, manifest72a2c2a40c731d12a634ba1287eab67ebd52d4c3957e6d7b91c97da1db778f6e.

[Audit](../../runs/portfolio_classical_em_audit_20261020T134756Z_daa55405/report.json): SHAc8cce8eaba54da113828c822cfb4fef17bfe088c528971ac84613d7a09e7401f, manifestb174469883006b71f6ec63cf1f8972a9b776486fce5823b98ba97e3dc67750ed.

Protocolb2ae1c7995bb609acac1e52a90cd1bf361f54381e3e2f793418f00a8a1ad4198. DependencySHA46eabc8e21d5a53cb7252fdcea6e8dbed4b8cf716c6a2a3f8c49987f02c79348. Complete checkpoints/traces/predictions remain in unique scratch directories. Final independent result [ACCEPT](../../reviews/portfolio_classical_em_final_result_accept_20261020T135207Z.md). Next selected question: an exactly paired CPU C9Adam masked-versus-full training-history/objective test, keeping masked development evaluation fixed. This resolves the fitting-contract confound before another density comparison; it is not an optimizer sweep.
