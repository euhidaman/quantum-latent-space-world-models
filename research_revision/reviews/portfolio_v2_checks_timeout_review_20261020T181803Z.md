# V2 CPU timeout — failure disposition and bounded diagnosis

UTC: 2026-10-20T18:18:03.640311+00:00
Verdict: BLOCK GPU advancement; ACCEPT the narrow diagnosis design only, pending exact package review.

Job24684459 exhausted its60-second allocation. The scheduler state TIMEOUT controls despite exit_code0:0. Its allocation check passed for own approved CPU account/base partition,1CPU/4GiB/noGPU. The log contains only allocation evidence and the scheduler time-limit message; no checks report or CPU reference exists. Thus no scientific/interface/profile criterion is established. Absence of encoder warnings does not identify whether imports, source verification, rendering or loading stalled.

The reconciled ledger charges60CPU-seconds (.016666667CPUh), zeroGPU, no remaining reservation. The proposed one120-second instrumented CPU retry, followed only if justified by the originally planned240-second2CPU GPU producer and120-second1CPU audit, totals780CPU-seconds including failure, below the900-second stage cap. This arithmetic is not admission of future jobs; global/concurrency/preflight/actual-usage guards remain required.

Install the first timestamp and faulthandler before numerical imports; flush phase records through import/data/render/hash/load/conversion/forward/Gram/posthash. Preserve all original criteria and failure artifacts. A second failure requires diagnosis rather than another automatic retry. A passed diagnostic cannot substitute for the complete checks/profile gate. No experiment or workload was executed by this reviewer.

Evidence hashes:

- manifest: `c91b86a5eb9eb304642d188b48fd01b38f0e2fddc31102ac507b6474b59b9bb3`
- slurm.out: `c79550c6bcc1f9c77ccba50ebb9ba4afaf4d8bcde2fd36d4ff797ebb4070a7cd`
- allocation_check.json: `c4a3bddd6be4b35f2862f9df745ef76080d1d1efe89d54362e3a37aa603bb099`
- accounting `accounting_20261020T181701706375Z.json`: `5fb31434c4aa64686a5ac5e82ba8d823b97e23f60e3005558182d5764c4a71dc`

Next review: exact instrumented package, then terminal evidence; no automatic monitoring.
