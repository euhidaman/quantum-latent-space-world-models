# Independent automatic-routing implementation review

UTC: 2026-10-20T02:11:41.342879+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: ACCEPT** this exact routing/preflight/reconciliation implementation within the recorded user authorization. This authorizes no new budget, resource/account choice, model/data or training package.

I inspected all four immutable snapshot files and verified their hashes match current scripts. Independently ran the standard-library routing tests with bytecode writes disabled:3 tests passed, including positive CPU/GPU route combinations and rejection of empty/trailing/duplicate/whitespace/unrelated partitions, alternate account, mismatched CPU/GPU pair and direct backfill requests. No scheduler call or job was made by these tests.

The route table requires the exact approved account/base pair and allows only its matching automatic backfill route. Preflight accepts only the approved base candidate, records authorized automatic routes and permission source, retains identical actual requirements for test-only, and refuses missing estimates. Reconciliation queries recorded IDs only, validates owner/account/routing before accepting a terminal job, keeps missing/ambiguous/nonterminal records reserved, checks allocated CPU/GPU counts, and records the actual partition plus routing authorization in evidence/ledger. No route override, account switch, duplicate-submit or retry loop is introduced.

Scope limitation retained from earlier accounting code: automatic checks compare allocated CPU/GPU counts, not GPU subtype or exact memory. The actual-result review must independently confirm `gres/gpu:h100=1` and appropriate memory from AllocTRES before declaring complete resource compliance; alternatively add and review an explicit fail-closed subtype check. A matching totalGPUcount alone is not H100 evidence. This is not a defect in the reviewed routing expansion itself and does not authorize non-H100 allocations.

Feature job24587768 remains the one released, reserved job; parent last observed PENDING/Priority02:10:37UTC. No execution result is inferred. Keep0.083333GPUh/0.166667CPUh reserved until terminal accounting. A future submission still requires its own exact package ACCEPT, fresh eligibility/test-only receipt, reservation and concurrency check.

The single prioritized hypothesis remains valid same-input PSC/TT auxiliary plumbing, with ordinary supervised action/position prediction and extra bridge capacity as classical explanations; leakage/numerical failure/mismatched information invalidate it. Current dependency is unchanged: verify feature cache then the small fixed paired pilot. The ultimate latent-core replacement remains untrained and separately costed.

Next review: prompt feature result/state change or substantive code change; otherwise cadence checkpoint by **2026-10-20 02:41:41 UTC**. Parent coordinates bounded session monitoring, no autonomous reviewer wake/service.

## SHA256 tuple

- `approved_routing.py`: `2e2732a0274cf3297bf31dfe13f13b821cb8895fd4aed7bf4891676c0218151c`
- `test_approved_routing.py`: `271cbb7a57ce2b92d7dbee12300c1e2abd86f5c79d4390cd542bbcf39c076935`
- `scheduler_preflight.py`: `1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446`
- `reconcile_pilot.py`: `3db937caba01eacbb3205911232f706919d95d01bf1103de87d0955b68915e71`
