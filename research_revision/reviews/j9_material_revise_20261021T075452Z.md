# REVISE — J9 material implementation

UTC: 2026-10-21T07:54:52.915406+00:00
Reviewed all11 Python sources and PROTOCOL.md, hashes below; SOURCE_MANIFEST matches and stdlib AST parsing passes. No numerical/model code or job executed. The prospective design remains accepted; this is not an execution gate.

## Consistent elements

The36-state turn/noise/translation rule, dense axis transition, independently enumerated sparse transition, count-binomial versus detection-subset likelihood, own-prior categorical mixture updates and fixed64-case generation are coherent by inspection. Assignment enumeration does not duplicate indistinguishable detections. Producer byte coalescing and stable sorting are disclosed separately from independent branch probability checks. Saved selected-group verification against saved candidate weights implements the accepted tie policy. Primary coded-plan aggregation uses16seed blocks; primary K32 support failure prevents positive memory admission, with explicitly separate penalties. The ID marginal projection invariant is checked. No quantum, visual or efficient compact-inference result is inferred.

The initial resource mismatch has been corrected: evaluator uses two profile-target integrity allowances, auditor one. Adding the structural case estimates to whole-case timings is conservative and prospective. Numeric/schema byte bounds and separate retained-versus-shared-memory accounting are substantially implemented.

## Required corrections before freeze

1. **Failure-report robustness.** In runtime.py the exception handler writes JSON containing captured floats before setting result.status='failed'. If the original failure has NaN/Inf in e/scale/ev/mass, allow_nan=False can raise a new exception during diagnostics and leave the final result as 'running', masking the original error. Set failed status and original traceback first. Serialize nonfinite diagnostic scalars as explicit tagged values/strings/null with reason, and ensure bounded diagnostic I/O failure cannot replace the original exception. A tiny non-research serialization fixture can be included in the allocated checks. No tolerance change is needed.

2. **Complete the promised causal/reference fixtures.** There is no executed prefix/future-observation-or-command perturbation/repeat fixture in auditor.fixtures, despite the protocol's causality requirement. Exercise the actual shared inference path on a small fixed fixture and verify that changing inputs strictly after a query origin does not alter its state/prediction; current declared future-plan arguments should affect only the query as intended. Do not merely regenerate the same random seed or test an unrelated helper. Keep this bounded and charged within the existing profile.

   Also compare saved outcomes to the canonical occupancy ordering, and independently validate the small geometry/position-to-count mapping used by both readouts (currently auditor reuses model.geometry and never checks z['outcomes'] against it). This can be a simple exact enumeration/table check, not another campaign. The independently computed sparse dynamics and likelihood checks should remain separate.

3. **Finish interface and metadata verification.** The candidate NPZ header limits are useful, but load_case/audit should validate probability domains and normalized valid state/forecast rows before using them, with explicit zero placeholders for failed arms. Enforce exact metadata/step/arm/timing key sets, t=1..16 identities, valid lengths and Boolean failure flags; check case_files byte counts and final report64cases/16seed-block counts. Current timing .values() checks can accept missing keys, and meta['steps'][t-1]['t'] is not checked. Preserve the recently added independent retained/geometry byte checks. All of this is small validation logic; no new scientific comparison is requested.

The material verdict can be reconsidered after these fixes with a refreshed stable source manifest. Registration and exact profile review follow material acceptance; no submission or scientific validation is authorized here.

## Source hashes

```json
{
  "audit.py": "02d0de791b7076cf747a856c97139101a53d6ce0cb4a4d7259b0430d76d06576",
  "auditor.py": "4bfc79ff42b33d8778999767eb36be29ff35517eab1cc4cd7b757d6e292bfa44",
  "build.py": "47f15348ce290a87f0c61a8ad4e49dc248ae589f35621a1adda9de306d2572df",
  "evaluate.py": "bb5f70f4e83c178261b902bee2c1795c0e67492e6165cd3edc522d55df5a9e48",
  "experiment.py": "958912d5aa8c27e7bde617b861db27c1b2c9a7052a46b9457a32ab57ab2743cb",
  "files.py": "328f1fd2e029e4fec8fde7cdeec6ca9eef91742f18dfe860500f749b4eddd15c",
  "independent.py": "919378fbfc7b82fe4a7ecf81fb69b7e3b19baba4fe3bb719e3b1b1e9a7ece0f4",
  "model.py": "0ee7da86cb0f09aaae85e56f8dc27c9d22903183321db614c51f615e8fb336eb",
  "profile.py": "368162a0d7d6c984ffce2e9611577764306bf6819c903d994138d164c501c106",
  "register.py": "8b39db360ed1b44a72c45ffb47917bdf506e06c80c2e1632ea73af25b55f8b4c",
  "runtime.py": "69f0fbfff17c91067e3ebea51162005aafc4d7dc38489d155823cbd4a814f98f",
  "PROTOCOL.md": "30b52acb8c5738af79470b3fb7b56ac4bba66ce83523d882d6c917f6dcb2b7f7"
}
```
