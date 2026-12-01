# F2a — continuous-observation interface, verified

Completed and independently accepted20October2026. [Frozen protocol](PROTOCOL.md), [final review](../../reviews/portfolio_f2a_final_result_accept_20261020T161532Z.md).

## Result

All24 separation/gap/action cases passed. Producer integrated the normalized Gaussian instrument; the independent audit used Gauss–Hermite moments, analytic overlap/TV and independent Bloch/state replay. Maximum audit replay discrepancy **8.88e-16**, quadrature discrepancy **4.44e-15**. Conditional likelihoods, normalized positive states and exact real block representation passed the declared checks.

The modeling restriction is precise: for emission means separated by d at unit variance, each unobserved emission multiplies the tested off-diagonal memory by exp(−d²/8). After L such steps, the supplied pair's trace distance is .8exp(−Ld²/8). A common later rotation can expose that distinction to the output distribution. More distinct emissions can therefore erase this particular memory faster when their outcomes are hidden.

This validates the chosen instrument, not every possible observation update. Skipping the emission channel is a different generative law. A classical Bloch state or real block matrix reproduces the same operations; no quantum computational or practical performance advantage is established.

## Limits and next decision

The numerical fixture starts from supplied valid states. A subsequent [algebraic reachability construction](REACHABLE_HISTORY_DERIVATION.md) uses a common prior, distinct observed histories and a common action for d>0; it is not additional experimental evidence. d=0 gives no observational information. At d=6,L=12, predicted distinctions near1e-24 round to zero numerically; absolute checks do not establish relative resolution of that signal.

No model was trained and no learned-world-model, natural-visual, calibration or planning performance was measured. Before fitting, specify an independently defined classical causal task with shared sensors, meaningful missingness, reachable histories and competent classical Bayesian/learned controls. Observation availability must not silently change the physical process. This task is a design dependency, not authority to recycle F12 fitting.

## Artifacts and cost

- [Producer24674350](../../runs/portfolio_observation_interface_produce_20261020T155828Z_80ef8e03/report.json):6allocatedCPU seconds; runner.28884s,RSS86,016KiB.
- [Independent audit24674765](../../runs/portfolio_observation_interface_audit_20261020T160648Z_80a99ff5/report.json):4allocatedCPU seconds; runner.37062s,RSS46,080KiB.
- Both COMPLETED0:0, approved CPU route, oneCPU/4GiB, zeroGPU. Total **10CPU seconds=.002777778CPUh**, no failures/retries.
- Exact sources, manifests, allocation/accounting receipts and fixture hashes remain in the immutable run directories. Scratch fixture is preserved. No new assets/downloads.
