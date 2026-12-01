# F4 final result — ACCEPT validated improvement and failed competence

UTC: 2026-10-20T13:29:50.331398+00:00

Producer24655284 report `5aa9de3fa7cb824bb5474985d314cb04cb6f55541ea7bd5b7d84693da190e64f`; manifest `cfa537a7e27821cc1ca882ea226abc8c0dd8ecb702477678c22ec68e8992cb74`.
Audit24662587 report `a391ac8bdd5e34c1af469395538bb215132b8d417f96487da7930b5eabed00a9`; manifest `64e1167a6bfc769f8c5dba4b02d5e708dfaec0ba3eeb841fdf22961f204ad676`.
Audit code `bb957b4844dffc5d23298f7472920cd16c546f936389065ce122cae6fcb9df7f`, byte-identical to the pre-result frozen implementation.

## Evidence and accounting

All audit source hashes, producer report and22 saved artifact hashes remain valid. Producer inspection established all19 source hashes and all target receipts. Logs and accounting show both own jobs COMPLETED0:0 under approved accounts/base partitions. Producer225s1H100/2CPU/8GiB; audit22s1CPU/8GiB, no GPU. Total F4 cost0.0625GPUh/0.131111111CPUh, below0.12/.30 inclusive cap, zero reservations. Global spent0.408611111GPUh/1.632777778CPUh; remaining3.591388889GPUh/10.367222222CPUh with no reserved jobs in the inspected ledger.

The producer reports six complete2000-update fits and exactly zero500-update replay differences for weights, losses and predictions. Accepted independent audit validates inputs/streams/original initialization, optimizer state, causality, output hashes, predictions, Bayes oracle and metric reductions. Maximum CPU replay discrepancy1.0103e-14; independent metric discrepancy1.3323e-15. The reviewer inspected these runtime receipts and recomputed only small JSON descriptive aggregates; no tensor inference or training was rerun.

## Observed results

| Arm | Seed17 KL | Seed29 KL | Seed43 KL | Mean2000-minus500 | Seed SD of difference |
|---|---:|---:|---:|---:|---:|
| C9 | .250929 | .250718 | .251803 | -.283125 | .015537 |
| GRU8 | .151147 | .219998 | .217372 | -.040112 | .036975 |

Both duration-improvement screens pass: every seed improves by at least.01. Both competence gates remain false: median primary KL exceeds.1. Uniform KL=.808655. Thus500 updates materially understated classical performance, but2000 did not establish the required competent comparator. Improvement is not universal per trajectory: seed-averaged C9 improves127/128 trajectories, GRU112/128; one and16 worsen respectively. Frozen conditional trajectory bootstrap intervals are[-.290286,-.272532] and[-.051479,-.027360]; they condition on these trained seeds and this reused development population, not unseen-task or seed-general inference.

C9 primary parity/within-parity KL is approximately.0175/.2334,.0173/.2335,.0182/.2336 across seeds. Its final two-history response sum is18.48–18.78. This is compatible with learned ordinary retention/parity while substantial within-parity prediction error remains. The probe does not measure full latent-state inference or identify the cause of the residual error. Initial geometry remains a possible training-path confound, but lack of final observable retention is not an adequate standalone explanation. Unequal new optimization budgets prevent treating comparisons to500-step HQMM as a matched mechanism result. No quantum benefit, family impossibility or exact-realization success follows.

## One prioritized next hypothesis

Prefer one bounded controlled classical-EM competence test over an immediate initialization-only sweep. Hypothesis: same C9 starting instruments can learn substantially better masked predictions through ordinary full-sequence likelihood fitting. Use exactly the saved three F2 initial instruments and all existing training outputs; no hidden states, true transition/oracle initialization, new data, restart selection or development tuning. Fix one iteration count and all safeguards prospectively, preserve every seed, evaluate the unchanged masked development contract only after fitting, and independently audit saved predictions. This changes objective, optimization and possibly boundary sparsity together, so it is a practical competence test, not proof that EM alone caused any change. Failure under that fixed recipe does not establish classical impossibility.

Smallest fair comparison is those three final EM fits against their recorded Adam endpoints, with initial-state/parameter equality and identical development information. The existing≤.1 competence gate is the primary discriminator; development score regression or failed competence falsifies useful improvement for that frozen recipe. Validate expected-count posteriors/normalization on tiny enumerated cases and likelihood monotonicity first. Empty columns and pseudocounts must be explicit. CPU is the sensible initial route after F6, but iteration/runtime cost requires a concrete implementation estimate; a provisional120s producer plus60s audit would request0GPU/.05CPUh, with any inclusive cap frozen separately. This is a recommendation under standing portfolio authority, not exact executable acceptance or a reservation. No simultaneous initialization branch or broad sweep is recommended.

F4 can now close. Next reviewer action is the concrete next design/package or a correction; no F4 periodic monitoring is needed after its terminal accepted audit. No further experiment was executed or approved by this result binding.
