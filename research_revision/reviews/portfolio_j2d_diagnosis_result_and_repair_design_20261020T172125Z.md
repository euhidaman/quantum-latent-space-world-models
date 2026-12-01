# J2d diagnosis result ACCEPT; numerical stabilization design ACCEPT with conditions

UTC: 2026-10-20T17:21:25.063360+00:00

Diagnostic report SHA256 `82c748ba53c4c9c0e66ed010a27e8210f05aa651c844968085240c5a403553ee`. Source22-file manifest binding and both saved output hashes verified. Terminal receipt matches COMPLETED0:0, one CPU,26allocated seconds, no GPU; the prior24second failure remains charged. Total stage spent50CPU seconds, no reservations. This accepts diagnosis evidence, not the original failed correctness gate.

Observed gradient finite-difference error3.68e-11, operator error6.66e-16 and batch/solo retained-density error0 pass their original checks. Generic retained density replay errors are0, with both selected iterations0; generic complete-curve discrepancies are7.57658e-4 and1.28057e-5 and therefore fail1e-8. Predictive retained-density error is at most3.72e-16 and curve errors below4.85e-16. The original overall correctness gate correctly remains false. Sampled generic derivatives are near floating-point roundoff. This is consistent with the prospectively recorded stationary-initializer explanation, but does not alone verify the full-gradient and strict-positive-amplitude premises.

## Prospective stabilization boundary

A single shared per-case freeze rule at full gradient norm<=1e-12 can be evaluated as an explicit optimizer revision before any research run. Keep every original replay/gradient/batch tolerance unchanged and preserve all original failures. Archive the old protocol and bind the revised protocol prospectively; do not silently call the old algorithm verified.

Implementation prerequisites:

- Measure the full combined-core gradient norm before clipping or masking. Record its curve and first freeze iteration per case for both producer and independent replay.
- Once frozen, preserve that case's parameters exactly and clear its Adam moments. Merely zeroing the gradient while retaining nonzero momentum is insufficient. Verify batch independence; a frozen case must not alter another case's step sizes or moments.
- Continue all33 candidate forward evaluations and32 backward evaluations in both objectives, retaining the original selection rule. Do not obtain a runtime comparison by giving one objective fewer evaluations.
- Check the complete original initializer gradient and minimum reconstructed amplitude, plus a fixed prospectively defined perturbed nonstationary fixture. Reproduce independent manual updates and batch/solo consistency under the same frozen thresholds.
- The absolute gradient threshold is gauge/parameterization dependent and is a numerical stabilization convention, not proof of convergence, optimality, adequate fitting or a bound on predictive error. Report freeze frequency and loss curves when interpreting later outcomes.

One60-second check request plus both unchanged300-second downstream requests totals710CPU seconds including50spent, within the720-second stage ceiling with only10seconds worst-case slack. This is arithmetic feasibility, not a runtime guarantee. The new exact correctness/profile package must be reviewed, must profile the revised algorithm, and must pass admission before any producer. Further failures require diagnosis and a viable separately reviewed cost decision, not an automatic retry chain.

No model/numerical workload was run by this reviewer. Next action: prepare the revised exact correctness/profile package; no additional scientific hypothesis is selected.
