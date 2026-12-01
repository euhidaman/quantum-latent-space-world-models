# F4 prospective design and implementation review

UTC: 2026-10-20T10:32:07.423757+00:00
Verdict: **REVISE supporting audit before exact executable acceptance**. The duration-only scientific design is acceptable as a bounded classical competence diagnostic; no submission is accepted here.

## Inspected draft hashes

- `PROTOCOL_DRAFT.md`: `226e0f54898a41cbc4efb9d3e2f2217b26482014604b5794fc3e2c56b950e593`
- `train_continuation.py`: `dd789a859490f02e824222b27b0cffff0097f5267b8977a60cb08a9ee5d0a2b4`
- `audit_continuation.py`: `3c8f17b0e4dfee4bf837c78b9e2ed0a77444f986ab1b86a1ba2875031a5ae786`

The first500 replay gate precedes continuation, preserves the original Adam/lr/clip/batch stream, and reconstructs unavailable optimizer state by actual replay. This is a useful single-factor intervention for each classical model. The fixed2000 endpoint and unchanged competence criterion avoid favorable intermediate selection. Initial/final memory response remains a measured confound, not a controlled mechanism variable. A duration effect does not uniquely identify why earlier training failed. No inference about quantum advantage follows from a larger classical optimization budget.

## Required corrections for the exact audit package

- Bind parsed allocation job_id and manifest_sha256 to the producer target, in addition to its passed status and hashed accounting receipt.
- Explicitly compare saved initial weights with the hashed F2 initial artifacts and batch-prefix with hashed F2 streams. Seed regeneration is an additional check, not a substitute for binding both historical artifacts.
- Independently validate every reported scalar metric/bin used for conclusions (including missing/return NLL/Brier aggregates), memory sums, chain residual, finite model/optimizer tensors and unchanged Adam hyperparameters. Current array recomputation is sound but leaves some summaries unchecked.
- Independently replay final masked-outcome and prefix causality assertions rather than trusting a producer boolean. Preserve saved500 and final optimizer/RNG for recovery.

The 300-second one-H100/two-CPU request is plausible from the measured roughly16ms classical updates and12000 total steps. The proposed inclusive0.12GPUh/0.30CPUh cap does not justify a full rerun automatically. Require final frozen manifest/code/guard/resource review, then scheduler preflight. Next review: exact corrected package. No jobs, fitting or source edits performed by this reviewer.
