# REVISE — J8 material implementation

UTC: 2026-10-21T07:23:43.239276+00:00

Scope: source/design review only. No numerical computation, job, registration, or execution acceptance. Reviewed the fourteen Python sources and protocol listed below. The accepted diagnostic question remains appropriate; corrections below are pre-execution requirements, not changes to the scientific criteria.

## Sound elements

The reverse-physical-axis decomposition followed by reversing/transposing virtual cores implements the declared right-to-left sweep. Independent right-canonical projection and spectral-tail checks avoid requiring an arbitrary tied basis to match. The fixed last-history-operation selection, own-PRE compressor input, shared exact future operators, separate exact-reference scoring, sixteen seed blocks, and primary/secondary decision rules are consistent with the design. The two forecast implementations use the correct phase because every selected origin is a multiple of four. No recurrent rescue or representation-efficiency conclusion follows.

## Required corrections

1. **Complete admission accounting and output protection.** `profile.py` projects only the 384 case files. It omits full summary/case-index/progress/report bytes from the output projection; `evaluate.py` writes `case_files.json` without its own prewrite storage check. Full jobs also validate the profile target, a hash pass not represented by H (which covers J7/J3 only). G_e/G_a currently time `json.dumps`, without the corresponding full metadata write/read work. Prospectively add explicit measured or conservative bounded allowances for these operations, with labels, before freezing. Include aggregate metadata in projected output/hash costs and guard every final write. Retain the hard 120-second/.10-hour rejection rule and no post-result favorable retuning. It is acceptable to group small fixed overhead in a declared bound; no need to benchmark each trivial field.

2. **Validate interfaces before arithmetic.** `source_io.reference()` currently accepts q/case/forecasts without exact shape/dtype/finiteness/mass/identity validation. Selected LPS cores need boundary/bond/physical/auxiliary shape validation against their recorded metadata before contraction. `auditor.audit_case()` performs several output dtype/finiteness/key checks only after contractions and square roots. Establish the complete expected array/core/spectrum/forecast schema up front, including exact metadata/decision keys and Boolean types, then compute. Precheck NPZ members/declared sizes before loading candidate outputs. Immutable prior hashes remain necessary but do not replace this interface validation. Resolve the domain inconsistency where producer PRE/POST allows values down to -1e-10 and then directly takes square roots: fail explicitly on negative square-root inputs, or specify any strictly bounded roundoff treatment prospectively and audit it; no silent clipping of source probabilities.

3. **Exercise a retained-boundary tie.** The current product fixture contains repeated zero singular values, but does not test a positive tie crossing the retained rank-four boundary. Add a fixed nonnegative input with five equal positive Schmidt values (for example a six-by-six diagonal distribution supported equally on five entries), run both representations, and verify subspace/tail optimality and decoded validity without requiring equal coordinates. Preserve the rank-deficient, full-rank, sign, negative-clipping and zero-mass fixtures.

4. **Deliver the promised resource evidence.** Record explicit core shapes and source index identifiers/metadata accounting, and a conservative shape-derived maximum explicit array/working-storage estimate for contraction and SVD, independently checked by the auditor. Current numeric payload and process RSS do not supply the promised workspace accounting. Distinguish retained payload, dense diagnostic arrays, metadata/serialization and explicit temporary estimates from opaque library memory and measured process RSS. A small deterministic shape bound is sufficient; no additional numerical campaign is needed.

These corrections should preserve arms, inputs, sweep, tolerances and decision thresholds. Source acceptance and exact immutable-package review remain required before the one bounded profile. A later failed profile closes this selected diagnostic under the accepted stop rule.

## Source binding

```json
{
  "audit.py": "e0e08cd3e69ba418d240c21d6a5e9cf4e16d218c8eddb6e8ca0deb2247da2f02",
  "audit_ops.py": "b3af8be5b5a85353f2a0953de13558f0976815b3b6260abec5ff4bac3df67df4",
  "auditor.py": "7a4b663838310afd4da1ef3399c7dff477c7680d0f14b3fae121b82c5eda3812",
  "build.py": "d97c02a4101ed3e8230a370e250ebb8dee85339a811b6c091336cc22789a43f9",
  "diagnostics.py": "84ccb700d28c73f9b686e7436c63627ccc554b48dc3a2a80c3eff8ac0ded7ff7",
  "evaluate.py": "dd2945276f3ca43c33b7da925ef694af0491c206b5f21e38f31a7eb0c25c2279",
  "kernel.py": "86582a242212bcd2a9be92666358063af8ff7396e13fa19301fa1ad4765754e9",
  "process.py": "36bd8f8f2ec714719896368fc6c5362cc41eb47f07280253a81a244dcf31e3de",
  "producer.py": "2d0deb90f52b895dae04cace186ef102fd4ffbd4d4e833d49ce0c06d5bb5285c",
  "profile.py": "7ab219c6eccccd5c271176ef73aedcfbf837d8ef3c9225ff19d59af010b2d0ed",
  "register.py": "704259c8bc1466c8f408516d1589a726ce87d63d6fc1f2de6b038795a9ffb19d",
  "replay.py": "56a1565bea9aea398f49fb8f0a9b7b756afaca9bcdadcacb455432d4aaef4500",
  "runtime.py": "e953d6cc2eefec178aaea0c83d8f7fb3eca4e7d015131b01cf0cf7ba964dca00",
  "source_io.py": "0bbec037827666bf1767de055c2c3ab079a570bbb286d825ba5d3dddd3265ca2",
  "PROTOCOL.md": "0d16d370260e8d98dc1ddebe15349e61e6490a77087cf3371fd11aba1743b8d6"
}
```
