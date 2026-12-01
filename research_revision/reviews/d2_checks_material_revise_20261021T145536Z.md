# REVISE — D2 CPU construction/checks source and exact package

UTC: 2026-10-21T14:55:36Z. Exact package: /home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_checks_20261021T145038Z_baba52f7. Manifest SHA256 b36d4ac065d052509fb288c861c722897d1b44f8515747315496d9dadfcdfa41. SOURCE_MANIFEST.json SHA256 5edc5547281f7cbe0f396af32705d439d9d4aebc39a800b9b79a155f614a6e14. Protocol SHA256 09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d.

All manifest source hashes match. The home/scratch run paths are owned and the output directory is empty. The scope is intentionally not yet registered. Requested CPU1/8GiB/300s, zero GPU, fits the prospective envelope and global remaining3.568888889GPUh/9.34CPUh; no reservations exist. This review does not authorize submission. Preserve this unsubmitted snapshot and prepare a fresh package after correction.

## Findings that appear sound

The producer Gamma index contraction matches the independently constructed bilinear circuit: its output is indexed by coarse output/input, first child output/input, then second child output/input. Joint Liouville ordering, ancilla preparation/trace, Kraus extraction and the root contraction are consistent on inspection. The tree and comb messages are maps with positive scalar normalization; the outside environments use bilinear contractions without an inappropriate Hermitian conjugation. The action follows each observation, the last dummy action is identity, and classical t=63 first produces y64. The explicit fixed alternating actions start+1 and the initial weights are (.4,.6,.8,1.0).

Both oracle implementations retain all past actions, marginalize omitted observations, and use the joint32-state transition for duration2. The proposed memory gate is implemented with the correct suffixes and thresholds. The runtime separates passed checks from admission=false if that gate fails. No scientific outcome is inferred from static inspection.

## Required narrow corrections before this checks execution

### 1. Complete the declared independent conditional-contraction tests

`independent.quantum` independently builds Gamma, but then repeats the same inside/outside algorithm as `model.Quantum.environments`. Their agreement does not test the outside-environment algorithm against the promised independent selected-leaf recontraction. Add a separate bottom-up likelihood contraction that inserts the target selected leaf, contracts the complete128-leaf history, and divides by the similarly contracted prefix likelihood. Use unnormalized complex128 or explicitly retain all normalization factors. Compare its future marginals against inside/outside for both topologies, on a small fixed batch including dt1/dt2. Do not call the outside helper from this reference.

The L2/4/8 enumeration currently verifies only that all-outcome probabilities sum to one with no actions. Add the frozen conditional/missing-slot check: for a selected nonempty prefix and a future queried outcome under a nontrivial fixed action plan, enumerate the intervening outcomes and compare with the nonselective-channel contraction and the conditional ratio. Verify an appropriate prefix probability is unchanged by changed later actions. This exercises the central construction being admitted, without relying solely on an algebraically true total-normalization test.

### 2. Complete reference validation and finite/schema guards

The protocol promises a short-path independent enumeration for the classical reference; the code currently compares two transition-matrix filters but does not implement it. Add a short directly enumerated hidden/observed path fixture and compare its likelihood/conditional result, including the hidden intermediate observation at dt2. Keep the path small and bounded.

Validate generated split shapes, exact dtypes/counts, outcome/action ranges, dummy action and dt before saving/using them; validate transition row mass, initial mass, and finite normalized oracle distributions before reductions. In particular, `refdiff=max(refdiff,float(...max()))` can conceal NaN because Python max can retain its finite first argument. Check arrays/differences for finiteness before any max aggregation. Record the checked maximum and mass errors explicitly.

### 3. Exercise the actual float32 model path

Every learned model in these checks is currently created with torch.float64. Add the frozen float32-vs-independent64 prediction comparison on small fixed dt1/dt2 batches for all four arms, under the already declared tolerances. This does not require additional fitting or changed thresholds. Explicitly check finite/nonzero denominators and bounded imaginary residuals before discarding the complex part of quantum ratios; do not permit a `.real` projection to hide a malformed complex prediction. Retain the existing float64 circuit and finite-difference checks.

### 4. Persist named numerical diagnostics before assertions

Most construction/causality/gradient assertions currently execute before their errors are saved; `progress` flushes but does not fsync. Add a bounded named compare/check helper that saves observed error/value, tolerance, arm/topology/fixture/target metadata, and pass/fail before asserting, with flush/fsync. In a failure, the original exception must survive diagnostic-I/O errors. This should cover the first Gamma/identity/Choi check through each conditional, reference and finite-difference check, not only the per-arm completion marker. It prevents another failure whose only evidence is a combined assertion and lost local maximum.

### 5. Keep development inputs outside construction testing

The reference check currently reads four actual `dev_gap` rows. Generate/freeze the declared development split if needed, but use a separately seeded, declared dt2 correctness fixture (or the fixed CAL input fixture with dt2 for algebraic comparison) for these tests. This preserves the protocol's CAL-only profiling and held-out development separation before final selection. No additional research dataset or asset is needed.

## Accepted implementation-only efficiency delta

Hoisting `bool((dt==2).any())` out of the classical time loop is sound: dt is immutable within a forward call, so values and gradients are unchanged. It removes repeated GPU-to-host synchronization. Include the changed source hash in the fresh snapshot. This review does not cover later fitting/profile/audit executables being developed concurrently; they remain separate material gates.

The corrections above implement already declared correctness and evidence requirements. No task, arm, optimizer, gate, tolerance, history length or budget change is requested. No numerical model/import/workload was run by the reviewer; only source/JSON/hash/path inspection occurred. Writes are confined to reviews/.
