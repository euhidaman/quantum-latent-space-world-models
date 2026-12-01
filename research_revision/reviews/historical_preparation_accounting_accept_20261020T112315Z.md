# Final historical preparation accounting correction review

UTC: 2026-10-20T11:23:15.957377+00:00
Verdict: **ACCEPT** the completed exactly-once accounting correction. No new experiment or spending authority.

## Bound evidence

- `archive/historical_setup_inclusion_20261020T112223Z/fresh_accounting.json`: `9fdeb66d30f808daa2a1eae23a9814f5bab86e91753aa01eb1534734d3b095cd`
- `archive/historical_setup_inclusion_20261020T112223Z/pilot_budget_before.json`: `fe800f6acf1e8934bfc97625ab5eba5dc982996deba53c2a72256d71acc5e412`
- `archive/historical_setup_inclusion_20261020T112223Z/pilot_budget_after.json`: `16593795294d4079c0e136d485041b74b1bcb49b2350880ae69c1d3624feac31`

Independently inspected COMPUTE_LEDGER.md, logs/cpu_accounting.psv, original incremental PILOT_BUDGET_REQUEST.md wording, and current ledger; subsequently inspected parent's completed import and fresh targeted own-job accounting receipt. The before/after ledgers contain45/49 unique job IDs. Exactly24389277,24396958,24399548,24400838 were added; all45 existing job entries are byte-equivalent as parsed JSON, including F4 reservation. Current ledger equals archived after-ledger at review.

Fresh sacct rows verify all four jobs belong to euhid, approved Lajoie CPU account/base partition, oneCPU8GiB, zeroGPU. Allocation seconds917+206+158+80=1361CPU-seconds=0.378055555556CPUh. TIMEOUT/FAILED/FAILED/COMPLETED and original exit codes remain intact; timeout grace is counted. This matches the original evidence and is not a fictitious new allocation. Clearly named historical accounting directories contain import receipts, not newly executed experiment results.

No double count exists: all four IDs were absent before the import, and the previous ledger explicitly excluded COMPUTE_LEDGER.md. Original incremental authority is retained as history, with the latest all-earlier-spending interpretation recorded explicitly. The new closed historical milestone, no_new_submission flags, accounted status and zero reservations correctly distinguish bookkeeping from authorization. Its unused historical request allowance does not become permission to submit work. Expired0.55CPUh historical requests and the unsubmitted0.5GPUh proposal were not added as actual usage or outstanding reservations.

Corrected global CPU spent1.488333333333CPUh, reserved0.166666666667CPUh, unreserved10.345CPUh. GPU spent0.346111111111GPUh, reserved0.083333333333GPUh, unreserved3.570555555556GPUh. No change to global4GPUh/12CPUh ceiling. Parent reports applying this through the existing lock/atomic save; file evidence verifies the intended before/after effect, not an independent observation of locking at execution time.

F4 remains the sole nonaccounted job24655284. Parent latest report is pendingPriority/no allocation, with uncertain16:50UTC estimated start. I did not query it again during this accounting review. No reviewer ledger/source/output mutation or job performed. Next execution-review deadline remains11:31:48UTC or earlier substantive state/result/failure change.
