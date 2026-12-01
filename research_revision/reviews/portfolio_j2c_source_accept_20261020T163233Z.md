# J2c material source — ACCEPT for freeze

UTC: 2026-10-20T16:32:33.416408+00:00

Inspected the complete added tree producer/auditor functions, live update/dataflow, generalized cases/storage and builder; compared inherited portions with accepted J2b. Protocol remains96ab524b1c488e80266c25f9559d3a40a0d57767bc49416fb5413ec5d7a093f1. AST parsing only; no numerical workload run.

Kruskal uses descending unrounded finite MI with lexicographic edge tie-breaks; BFS root0 assigns parents. Producer transposes pair tables when parent index exceeds child and divides rows by the parent's marginal. Child-indexed saved conditional tables and reconstruction agree. The update uses native[tree] from the preceding projected tree belief, then known transition/available likelihood; oracle posteriors do not enter. Exact-tree and generic/uniform exhaustive16tree fixtures check reconstruction, identity and optimal objective.

Independent auditor calculates marginals by masked sums, checks valid int16 rooted parent paths (including cycle/disconnection rejection), positive normalized conditionals, correctly oriented table equality, reconstructed q and selected-edge marginals. Independent Prim verifies optimal total weight rather than topology under ties. Prufer enumeration checks16trees independently; per-step KLidentity remains1e-10, marginal/table/weight checks1e-12. Both use finite-value checks before aggregate tolerance acceptance. Saved q drives the next audited update, and all-pair future forecasts are independently replayed.

The complete48case grid,49expected artifacts,9x24diagnostic identities, exact saved tree array keys/shapes, paired mask streams and12trajectory/3seed summaries per size/gap are covered. Stored probabilities and topology bytes are reported separately. Existing TT/PF controls and score support remain unchanged. A bounded SVD cross-check now uses n8 (first seed/episode/time pair), since the new scientific grid omits n4; this is a modest correctness-fixture change, not a scientific arm change. No comparison is silently removed.

Builder uses a new milestone and unique owned paths, offline one-CPU wrapper,180second requests/165second runner guards and existing reviewed admission/allocation controls. Producer guards300MiB before data writes; all case arrays remain local. No model/data access or new fitting objective appears.

ACCEPT for immutable preparation and exact-package review. This source acceptance does not bypass live budget/concurrency/preflight or authorize another experiment. Frozen practical interpretation remains: an adaptive classical tree is a strong different-capacity/topology comparator, not an equal-parameter causal test of positivity. Tree projection minimizes current forwardKL, not future predictive risk. Next review: exact package or material correction.

## Stable hashes

- `PROTOCOL.md`: `96ab524b1c488e80266c25f9559d3a40a0d57767bc49416fb5413ec5d7a093f1`
- `produce.py`: `257aea923592f9bc7b552b3244cbf0bbab28e2aaefe3631e5e8840d848ff1b37`
- `audit.py`: `3a94b290c8bd318fe5887ad870a5f0a0706e1d0aa43aa56cf22e2c98fc8e56b6`
- `build.py`: `72b58c2982bd75c4715d51306d0f35b266bc0f93a53029282e5dc06d43b847fc`
