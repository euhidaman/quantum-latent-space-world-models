# F3 numerical diagnosis material review

UTC: 2026-10-21T03:32:31.883937+00:00

**Verdict: REVISE source before exact package acceptance.** The six-route diagnostic and prospective 180-second CPU request are appropriate. It changes no scientific criterion and cannot turn aggregate decision stability into numerical acceptance.

## Required corrections

1. **Preserve immediate-forward batching.** The original producer evaluates immediate predictions in batches of 256 rows. The diagnostic Torch path currently evaluates all 3,600 rows together. Use the exact 256-row slices, including the final partial slice, for Torch32 and preferably all Torch routes. Otherwise the CPU32-versus-savedGPU contrast includes an unnecessary batch-shape factor alongside backend arithmetic. Keep own-prior recurrence unchanged.
2. **Persist complete diagnostics.** Flush and fsync each JSONL comparison before proceeding. Add compared-element count, threshold-exceeding element count, and aggregate unchanged-tolerance pass counts. Current per-array booleans do not implement the promised complete counts. Preserve maxima/argmax and per-time discrepancies even when later work fails.
3. **Bind the failed evidence fully.** Include original failed manifest, allocation and terminal accounting hashes alongside the failed report; validate own job, accounted FAILED/1:0 status and manifest/receipt binding. The passing producer target validation remains required separately.
4. **Validate checkpoint inputs before replay.** Restore exact expected key/shape/FP32/finiteness and basis checks (including seeded initial-state identity) before any NumPy replay. Passing producer hashes establish identity but the failed audit never reached all 18 model states. Strict loading later in a Torch route is not a complete upfront schema check.

## Valid design and limits

Exact-versus-rounded basis contrasts, NumPy/Torch64 comparisons with matched tables, promoted rounded-table contrasts and final TorchCPU32 comparison separate useful factors. All routes must recompute their own recurrent beliefs; the current source does so. FP64 query scoring stays common, matching the producer's scoring intent. CPU32-versus-GPU32 is a backend-sensitive comparison, not guaranteed bit-exact GPU replay. Small errors in tails can amplify KL; diagnostic tail details establish sensitivity, not permission to relax tolerance.

180s/1CPU/4GiB (0.05 CPU-hours) with 150-second postimport guard is proportionate to 108 replays, immediate outputs and scoring; it fits the proposed 0.10 CPU-hour diagnostic cap and global remainder. No retry or new fitting is implied. After corrections: freeze and request exact-package review; next result review is diagnostic terminal evidence.

## Stable source hashes inspected

- `PROTOCOL.md`: `67570a5f66c563c1a81116233fe46d488f820b09d94046109357508737d68d57`
- `diagnose.py`: `44bc0e8d07410474ab9db3ae1502678ae74ca4c5376107b7d7d8a230aa5dc0f2`
- `runtime.py`: `8a752a95d57a8f5fd7cf0ee6e05967f80446c2f1cca2ed92433fe9b139a6e467`
- `build.py`: `b872056782da6dd73e1a9fd048e78e149a586487c836546fafa23353e503cbe8`
- `register.py`: `9cffc10e719e32b0b975c2763a5f342fb7c1fb4f887dc14ab5194cc1d3450fb7`
