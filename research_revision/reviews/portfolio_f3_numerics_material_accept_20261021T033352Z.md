# F3 numerical diagnostic corrected source review

UTC: 2026-10-21T03:33:52.171941+00:00

**Verdict: ACCEPT material source and diagnostic design for freezing; exact immutable package review remains required before submission.**

The four prior material corrections are implemented. All immediate routes use the producer's fixed 256-row batches. Checkpoint keys/shapes/FP32 finiteness, basis identity and seeded initial identity are validated before replay. Each comparison records unchanged-threshold element/array counts, maximum/mean/location errors and recurrent time errors; JSONL is flushed and fsynced per row. The builder binds the failed manifest/report/allocation/accounting, and runtime checks the accounted FAILED/1:0 own-job evidence and source hashes separately from the passing producer target.

Six routes preserve each model's own prior recurrence and isolate basis representation, matched NumPy/Torch64 implementation, transition/emission rounding, and finally CPU32 backend arithmetic. Common FP64 readout matches the original scoring intent. The original exact-basis NumPy route now uses 256-row immediate batches; its recurrence remains the failed-audit route, and the batching change is prospective and explicit. No successful diagnostic status is numerical or scientific acceptance. All original elementwise criteria and failed artifacts remain preserved.

180s/1CPU/4GiB, 150-second guard, 300MiB output ceiling and prospective 0.10 CPU-hour nested cap are reasonable for 108 fixed replays. This stage remains deducted from the existing global budget. No model fitting, new asset, automatic retry or widened tolerance is accepted. A possible future repaired verifier must be separately reviewed against the evidence; stable aggregate C1/C2 alone is insufficient.

Next action: freeze exact package, review manifest/provenance/resource bindings, then parent performs fresh preflight and reservation. Next review thereafter: terminal diagnostic results.

## Bound source hashes

- `PROTOCOL.md`: `43bdcf5f2629e1ccd0d81d6e6d9bbc5a838535dd0ed92b70ef4f02e050dd1ac2`
- `diagnose.py`: `e0778d2849c53d898e2219dffa4ae8913a6a4014914732d034f0c04a3726d2c3`
- `runtime.py`: `8a752a95d57a8f5fd7cf0ee6e05967f80446c2f1cca2ed92433fe9b139a6e467`
- `build.py`: `9cab4d87428467d17294cdc3352a7906358c53cc606831a75ecca2c5ad97a290`
- `register.py`: `9cffc10e719e32b0b975c2763a5f342fb7c1fb4f887dc14ab5194cc1d3450fb7`
- `models.py`: `0300a201ff70bb434508c6550e5bb4c11aafedb395cf6320caf25d1cee6ba6b7`
- `process.py`: `1a3d7b36cdc06ebdf4c71142e51b9043d295a4baa4421dbe37d96142bd37570c`
- `fit.py`: `ce405da90fb6ad4f5b39c2c9bfaab2e9c917a6fbdebeda94a70be4815725a9f7`
- `audit.py`: `ef59bab421142c4aec54d053e9a47ff0cfe722b6f5b87c28b574190cf85a87a9`
