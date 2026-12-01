# F9 paired training-history contrast — completed and independently accepted

20 October 2026. Six fixed CPU fits completed: C9, three paired seeds,
masked versus fully observed training histories, 2,000 Adam updates.
Initial weights, minibatch streams, learning rate, clipping and masked
development evaluation were identical within each pair.

| Seed | Masked training KL | Full training KL | Full minus masked |
|---|---:|---:|---:|
|17|0.2509290866|0.2633539996|+0.0124249130|
|29|0.2507176080|0.2625630569|+0.0118454489|
|43|0.2518032601|0.2645177517|+0.0127144916|

Both arms fail the unchanged competence criterion. Full training is worse
in all three paired seeds, so the prospective improvement screen also fails.
Mean difference +0.0123282845 nats, seed SD0.0004425061.
The fixed-trained-seed trajectory bootstrap interval is
[0.0097471500,0.0158996178]; this is conditional reused-development
uncertainty, not a confidence interval over training populations or new tests.
All per-trajectory/per-horizon values and all six outcomes are retained.

## Interpretation

Within this fixed Adam contract, supplying all available past training
outputs does not repair prediction and modestly worsens the scored masked
development outcome. F8's competent classical EM result therefore cannot
be attributed simply to full training visibility. This does not prove an
isolated EM advantage, optimizer necessity, a boundary effect, or a general
failure of full-output likelihood. EM additionally changes update geometry,
batching and boundary access. Both objectives remain proper scores for
their declared conditioning problems; see OBJECTIVE_INTERPRETATION.md,
written before these outputs were inspected.

The competent classical F8 filter remains the practical comparator.
Neither F9 nor the old density lead establishes a quantum-inspired benefit.
No learning-rate/duration/initialization sweep follows automatically.

## Verification and resources

Exact initial states and all2,000 minibatches, six final and six500-step
checkpoints, optimizer states, RNG states, gradients/losses/timings,
both final-training NLL conventions, causal-prefix/missing-label invariance,
action responses, observable memory probes and parity decompositions passed
the frozen audit. CPU masked weights agree with the historical F4 GPU
weights within2.38e-14, predictions within1e-15, loss traces within6.67e-16;
all prospective1e-8 platform flags are false.

Independent checkpoint prediction replay is bit-exact; independent score
discrepancy is at most8.8818e-16. All20 producer sources,12 references and19
producer artifacts were rehashed after completion; the audit's20 sources
and12 references also match. No CUDA initialization or new asset download.

Producer24665392: COMPLETED0:0,131allocated CPU seconds,123.289017runner
seconds,574276KiB peakRSS. Audit24666181: COMPLETED0:0,11allocated CPU
seconds,0.862758runner seconds,491692KiB peakRSS. OneCPU8GiB each,
approved base/automatic backfill route, no failure/retry. Total142CPU
seconds =0.039444444CPU core-hours, zeroGPU. Requests were180+60seconds.

Producer report:
`runs/portfolio_objective_produce_20261020T135819Z_87fd4b06/report.json`
(relative to research_revision), SHA
`c09174192d46da6c32c32f584f9ad7a6897370608e5a9ba03586ee24c281ffd3`.
Manifest
`6927fd4df9b20c973dead108e162eed53c5706aafa15a20b0b311f8a4c382069`.

Audit report:
`runs/portfolio_objective_audit_20261020T140331Z_1146313e/report.json`,
SHA `ca11bdfb3a17f9f141bf7439e6f4445fe056415fdcd552ae99f23872df50c530`.
Manifest
`42aa4d47f674335d5de214630a2523765c2f04830dc32c2426d4f83b8281b921`.
Protocol
`0a838a704751d19c168de6786f37cfed5fd504e7d85d88f1b77fb05a9521c87e`.

Final interpretation [ACCEPT](../../reviews/portfolio_objective_final_result_accept_20261020T141635Z.md) records this as negative evidence, not competence. The common-observable-law
initialization note is a mathematical candidate, not an approved training
package or a result. No active Slurm job or reservation remains.
