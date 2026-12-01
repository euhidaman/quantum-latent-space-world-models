# F4 whole-minute request correction

UTC: 2026-10-21T04:03:55.344886+00:00

**Verdict: ACCEPT the resource-format source delta for a new freeze; prior exact90-second package must remain unsubmitted.**

The earlier reviewer acceptance missed the coordinator's existing `wall_seconds % 60` rejection. The coordinator correctly rejected locally before reservation/preflight/submission. No scheduler failure, compute charge or retry allocation occurred. Preserve that prepared package and historical review; do not alter or reuse its manifest.

Corrected source requests120seconds for checks, retaining the60-second postimport guard; future measured fit requests round upward to60-second granularity and remain capped300seconds; audit stays120seconds. Maximum programme request540CPU seconds=0.15CPUh remains below the existing0.20CPUh inclusive stage cap and global allowance. This is no scientific or spending-authority expansion and no priority manipulation.

Confirmed core.py,fit.py,audit.py,runtime.py,models.py andprocess.py are byte-identical to the accepted package. Only request formatting/projection text/checks formula and planned-request metadata change. Protocol/registry binding must be updated atomically before a fresh immutable package is reviewed. No new correctness computations are necessary on the login node.

Next gate: new exact120-second profile snapshot, then normal fresh coordinator preflight/reservation/single submission.

## Delta source hashes

- `PROTOCOL.md`: `bb19d19acb45b1d7d5334089b0746463568def4f8aef858ab0761768e7e03371`
- `checks.py`: `5df857019bb734176cfba94aacdcf9ab344ca9f47617d93512dca2a30366cfff`
- `build.py`: `773946c1a2a47b0691e138f5b92182348d10ce29c2f75d9159ac98183e78c70d`
- `register.py`: `ff574153529bc44e26feafb5a75a81109a0a94106eafc5b6062e11e8ece7a9c1`
