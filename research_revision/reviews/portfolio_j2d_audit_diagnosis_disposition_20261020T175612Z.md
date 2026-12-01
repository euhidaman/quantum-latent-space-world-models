# J2d audit diagnosis — evidence ACCEPT; scientific validation remains FAILED

UTC: 2026-10-20T17:56:12.656616+00:00

Diagnostic24682853 report SHA256 `2e5dd28c655530a2efedcc8aa47e37ccfc38eb6c162e0c325d7f9fa188bc7dd5`; diagnostic event-log SHA25656342e94f19393e2370fe366f5e87f3c7dcb0f21fd97c6a992e1892f30e28e87. All27 source hashes and both output hashes verified. Terminal accounting matches COMPLETED0:0, one CPU/4GiB/no GPU,36allocated seconds. Stage actual180CPU seconds=.05CPUh, with all failures included and .15CPUh remaining under its unchanged ceiling.

## Validity disposition

The diagnostic completed, but correctness_gate_passed remains false. Its generic selected-density replay discrepancy1.764568e-3 at step4/case10 is material relative to the fixed1e-8 requirement. Generic candidate-curve discrepancy1.950068e-3 and gradient-norm discrepancy.0586953 occur at step5/case14. Two selected-step disagreements remain. This is not merely an unselected stationary curve discrepancy, unlike the earlier n4 failure. The scientific adaptation screen is therefore not validated and must not be labeled passed or failed on performance alone.

A narrower statement is supported: the saved density's objective agrees within7.26e-16, all saved forecasts recompute within6.67e-16, and per-case metrics within2.22e-16. Preprojection reconstruction differences are at most1.39e-16 and SVD checks pass within1.28e-14. These establish arithmetic consistency of saved artifacts and known-model evaluation, not independent reproduction of the full optimizer recipe. The posterior check in this auditor uses the saved selected cores after separately comparing the independent selected result; its tiny posterior error must not be mistaken for successful manual-optimizer replay. Predictive retained densities agree far more closely, but selectively validating one arm does not validate the paired recipe comparison.

No conclusion about positive-tensor usefulness, quantum benefit, natural visual competence or a broad family failure follows. Preserve the scientific gate failure, original artifacts and provisional scores with explicit status.

## One useful final diagnostic, conditional on exact review

A bounded local factor isolation can answer a concrete engineering question: are mismatches driven by mathematically equivalent input/arithmetic perturbations or a solver implementation defect? Freeze the generic step4 and step5 full24-case batches now, selected because they contain the largest saved-density and curve discrepancies. Retain exact saved initial core gauge and batch shape. Cross two solvers (original producer and independent manual Adam) with two input routes (saved preprojection plus original adjoint kernel, versus independently rebuilt preprojection plus forward kernel). Compare all four routes to saved curves/norms/selected steps/densities; save exact input differences/hashes, initial full gradient and minimum amplitude, numerical environment and durable component diagnostics. Do not change any optimizer setting, threshold or scientific data.

This is one failure-isolation experiment, not new fitting/evaluation or a favorable-case search. A <=60second one-CPU/4GiB request would cost <=.016666667CPUh, within the remaining stage balance; actual package and runtime require review. Even perfect exact-input replay would not by itself pass the original independent-replay requirement: it may instead expose an unstable approximation procedure. No automatic broader audit rerun, tolerance widening or optimizer sweep follows. After this one diagnostic, record an explicit validity disposition and proceed only on a genuinely distinct justified question.

Reviewer performed hashes/JSON inspection only, not numerical execution. Immediate next gate is the exact local diagnostic if selected. The shared visual-interface direction remains independently useful, but no new scientific execution is accepted by this note.
