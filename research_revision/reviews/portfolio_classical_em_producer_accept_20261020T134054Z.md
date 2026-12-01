# F8 exact controlled-EM producer — ACCEPT

UTC: 2026-10-20T13:40:54.918262+00:00

Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_classical_em_produce_20261020T133923Z_0f0e9613`
Manifest SHA256: `72a2c2a40c731d12a634ba1287eab67ebd52d4c3957e6d7b91c97da1db778f6e`.
Protocol `b2ae1c7995bb609acac1e52a90cd1bf361f54381e3e2f793418f00a8a1ad4198`.
EM `fe1f85547d169c25c3d9cdc547a2038eda6da4c3affdd7475acb16643b66e3d1`; fixtures `39869173ea946b0fb3f7c083defeeeb191c3a43eb1e8d1a69121312946fa1963`; producer `a32bb4990a930dca6f1e75e4408fe748da69082940fcfe579b891ca63787b323`; prospective audit `b973b27b54da4545d1d980aebd7831a9f27b3f6bf7f4fc4524c7b69b639b8776`.

All20 source hashes, six reference hashes and four prerequisite report hashes match. AST parsing passes without importing/running research modules. Registry binds accepted F4 and F6 results, exact protocol, finite0GPU/.10CPU milestone, permitted producer/audit tasks; no reservation exists yet. Output directory is unique and empty. Existing guard/routing/budget source hashes are unchanged.

## Implementation assessment

Scaled forward state updates and backward scaling are indexed consistently with L[action,outcome,next,current]. Smoothed xi uses the corresponding previous alpha and next beta; both adjacent posterior marginals and total mass are checked. Bincount aggregation flattens the action/outcome/next/current axes consistently. M step normalizes each action/input column and retains exactly zero-total columns. Initial posterior averaging is normalized.500 updates and501 likelihood checks per seed are fixed; no development metric controls fitting or stopping. Only training actions/outcomes enter E/M; oracle quantities enter final evaluation only.

Fixtures independently enumerate hidden paths for likelihood/state/pair/count checks, exercise one monotonic EM update, empty-column retention and both masked-zero-label and impossible-visible-prefix behavior. Exact original initial instrument/belief and fully-visible/masked Torch parity are checked before fitting. Runtime causality and masking checks retain the original prediction-before-label convention.

Support semantics preserve exact zero probabilities, undefined suffixes and JSON-null metrics with explicit reason/index masks. No epsilon floor or finite-only primary averaging is used. Positive Bayes probabilities are guaranteed by this frozen simulator's emission noise; therefore the implemented KL expression's lack of a generic0log0 convention does not affect this task. Boundary-invalid development support can produce a completed execution with failed competence, rather than an automatic retry. Final/partial checkpoints and failure traces are preserved.

The included future audit independently propagates rowwise states and recomputes metrics/support, with original Torch log-operator replay, initial bindings and likelihood checks at0/10/100/500. Its exact dependent manifest requires later review after producer accounting. Before final result acceptance, rehash source/reference files and verify allocation/output evidence; no end-of-run source-integrity assertion is currently emitted by this producer, so do not claim one without the separate postrun check.

## Accepted scope and cost

Accept one producer submission after fresh eligibility/test-only preflight and atomic reservation:1CPU/8GiB/180s,zeroGPU;150s runner deadline. Planned producer+60s audit requests0/.066666667CPUh under0/.10 inclusive cap and original global budget. The runtime estimate remains an extrapolation; failures are charged/preserved and no automatic retry is accepted. CPU visibility is disabled, tracking/offline paths are project-local, and execution occurs only through the guarded Slurm package.

This is a practical classical-competence comparator with objective/optimization/boundary changes disclosed. No scientific success, quantum advantage, extra initialization arm, restart sweep or dependent experiment is accepted. No model execution or substantive numerical workload was performed by this reviewer. Next review: prompt producer state/result and then exact dependent audit package; if active beyond30minutes, request the usual periodic review.
