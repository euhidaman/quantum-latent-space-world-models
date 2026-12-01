# NS-RIS polynomial concern — primary-source and algebra ACCEPT

UTC: 2026-10-20T18:16:54.371984+00:00
Reviewed local source-note bytes SHA256: `2842df20cc0cc0515531ea5f5ae4343dfff06376fad4298f7bb61032db2b5f6d`
Scope: final NS-RIS section only.

## Primary-source evidence

Directly read [arXiv2608.06554v1, §3.1.2, Algorithms1–2 and §3.2](https://arxiv.org/html/2608.06554v1). Algorithm2 first rescales by Frobenius norm plus epsilon, then uses the stated quintic coefficients. Algorithm1 uses this approximate routine for both direction and parameter updates. Assumption3 bounds direction approximation; Theorem1 also retains correction/noise terms and assumes smoothness and unbiased projected sampling. Its conclusion concerns stationarity, not global or predictive optimality. Some surrounding prose describes feasibility more categorically than the explicitly approximate algorithms. These observations do not validate executed code or reported experiments.

## Independently derived conclusion

ACCEPT the local concern with its existing scope. Under the displayed iteration, a scalar singular value s evolves through f(s)=3.4445s−4.7750s³+2.0315s⁵. Direct algebra gives f(1)=0.701 and f(1)²=0.491401. Thus the inner polynomial does not preserve unit singular values. Continuity also means an iteration converging to1 would require the false fixed-point identity f(1)=1. This does not exclude accidental proximity for a selected finite iteration count or establish the residuals reached in reported runs.

For the full routine, Frobenius rescaling matters: a multi-column Stiefel input enters with singular values approximately 1/sqrt(n), not1. Therefore do not report0.508599 as the actual completeness defect for arbitrary matrices, dimensions, epsilon or iteration counts. The local note correctly uses a one-column, one-iteration, zero-epsilon counterexample. With positive epsilon, its zero-epsilon limit still disproves a universal exact-feasibility interpretation; actual residuals must be measured.

The theorem is conditional. This review has not verified its complete proof or that a chosen finite polynomial loop satisfies every assumption. In particular, do not infer arbitrary-accuracy polar convergence from the name Newton–Schulz alone, nor automatically transfer an on-manifold argument to materially off-manifold iterates.

## Practical consequence

Keep this as a concrete normalization/adoption check, not a broad rejection of HQMM learning or the paper's empirical findings. If this update is selected later, inspect the entire implementation and probability calculation, measure completeness and sequence mass, and distinguish an approximate search direction from an accurately corrected feasible parameter update. Exact polar/QR correction changes the executed recipe and must be disclosed. No numerical job or new comparison is approved by this note.

V2 checks remain independently active; next execution review is their terminal evidence or30minutes after submission, parent-triggered.
