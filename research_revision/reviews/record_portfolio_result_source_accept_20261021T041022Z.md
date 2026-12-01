# ACCEPT — corrected passed-result recording helper

UTC: 2026-10-21T04:10:22.110408+00:00; source SHA256 `ea05dea12a9cbb42f48f4f724682cfbf9f1948531bd2bb9c8c90d8dbbd87ee44`. Source inspection only, no helper execution or ledger edits by reviewer.

The corrected helper requires a nonempty reviewer ACCEPT report list, verifies review MD hash, each report hash/status, exact same-stage accounted COMPLETED0:0 job/run binding, report/run ownership, manifest/request equality, allocation job/manifest binding and terminal receipt owner/account/route/CPU/GPU/memory/node/elapsed checks. It explicitly rejects failed-qualified F3 reports. Duplicate review-path insertion is rejected. All validation precedes archive/save under the existing coordinator lock; it neither reserves resources nor submits jobs.

Accept for this scoped recording operation. Ledger and registry replacement are sequential, not a two-file transaction: an interruption after ledger save can leave the registry stale. Treat ledger as authority and reconcile the registry under lock after such a failure; do not bypass duplicate protection by reinserting a review. This limitation does not alter experiment/accounting totals. The helper has not been dynamically tested by this reviewer; current exact result acceptance is separately recorded.

Next review on a material helper change or concrete failure. No new experiment recommended.
