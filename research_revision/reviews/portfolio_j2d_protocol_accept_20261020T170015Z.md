# J2d revised protocol — ACCEPT for implementation

UTC: 2026-10-20T17:00:15.463220+00:00
Protocol: `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/predictive_refinement/PROTOCOL.md`
SHA256: `c1db190a079f3e0dbc043af0589ca05e771578effae93b6d9a1f2cca0a5514b8`

All five narrow points from16:54:20 are resolved in this version: abs subgradient0 and finite norm>1e-12 failure; reset Adam moments at every local projection and exact saved initial gauge for replay with separate SVD checking; generation-independent but not value-disjoint probes; explicit artificial zero-weight-Q graph in the generic work control; full24case producer/independent-replay/query/SVD/reference/serialization profile with24-step projection,2xmargin+15seconds and both totals<240seconds before producer admission. The protocol now counts36864individual case updates and acknowledges no guaranteed retry allowance under fully consumed requests.

ACCEPT the design for implementation. The central question remains a useful causal approximation adaptation, not a new world-dynamics fit or generic quantum superiority test. The disjoint21nonadjacent outcome-pair primary and independent actual future plans address a concrete overfitting alternative; same distribution and shared dynamics limit generalization claims. Fixed local best-candidate selection does not imply monotonic held-out risk. Tree/root4/unrefined-root context and full-state/compute costs remain necessary. No additional control arm or hyperparameter sweep is requested.

Preliminary reading of incomplete refine.py/replay.py found compatible contraction/probe/Adam formulas but is NOT a material-source or executable acceptance. Before source freeze, the independent replay must explicitly fail on nonfinite objective values, gradients and squared gradient norms; checking only a finite clipping factor can miss an infinite norm that yields zero factor. Final source and profile correctness must test this implementation, not rely on this preliminary inspection.

The separate120second CPU-check package still requires exact review, and producer/audit admission is conditional on its measured feasibility. No numerical workload, job, code/result/ledger mutation or asset download was performed. Next review: complete stable source/exact check package, parent-triggered.
