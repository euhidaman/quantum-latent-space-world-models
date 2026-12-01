# Independent routing authorization and release review

UTC: 2026-10-20T02:10:19.049753+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: ACCEPT / CLEAR** the routing permission BLOCK in routing_permission_decision_20261019T172159Z.md, within the user's exact automatic-route scope. This does not accept new model/data downloads, replacement training, different accounts/resources, extra budget, or the future auxiliary training package.

I read the archived explicit user authorization: standard automatic gpubackfill/cpubackfill routing is permitted within the existing Lajoie budget/resource limits, and release of the same job24587768 was specifically requested after verification. Current ACTIVE_CONSTRAINTS and PILOT_BUDGET_REQUEST record that narrow approval. Base-partition submissions remain the approved request form; only the matching automatically added backfill route is included.

I independently rehashed every immutable feature manifest entry and matched the pre-release manifest hash. The archived controller record shows owner euhid, account rrg-lajoiepy_gpu,1H100/2CPU/16GiB,5-minute limit,zero prior allocation,held state and the original base-partition SubmitLine. The recorded release command targets only24587768 and returned0 with no error at2026-10-20T02:09:35.889289Z. This was a release, not cancellation or resubmission. I reviewed that controller/release evidence; I did not release or independently query the scheduler during this review. The builder reports pending immediately afterward; successful execution is still unobserved.

Keep the same full0.083333GPUh/0.166667CPUh reservation until terminal accounting is available. No budget reset or additional job is implied. Update routing/accounting code to admit only the corresponding scheduler-added route, retain strict owner/account/resource checks, test rejection of unrelated partitions/account changes, and obtain exact-code review before using the new implementation. Original immutable job snapshots remain unchanged.

Useful next action is still the approved auxiliary feature preparation, then cache verification/accounting and exact training-package review. The single prioritized hypothesis remains valid same-input PSC/TT auxiliary plumbing, with ordinary position/action supervision and residual capacity as classical explanations; leakage/numerical failure/input mismatch invalidate it. This is a dependency toward eventual core engineering, not evidence for a learned quantum-inspired latent-core replacement. No new experiment or cost is added by this decision.

Next review: promptly on feature state/result or material routing-code change; cadence checkpoint by **2026-10-20 02:40:19 UTC**. Parent coordinates bounded session monitoring; no autonomous service or wake is claimed.

## Exact evidence SHA256

- `archive/routing_authorization_20261020T020934Z/authorization.txt`: `d3b55c4eecc7bbde05617659e5d200927418f8c83bd403a264fdef16edd9175d`
- `archive/routing_authorization_20261020T020934Z/pre_release_verification.json`: `8d1829081bf7226dd7b779c848fab5a1e3d805c02b724d08097ed2c7c18ed510`
- `archive/routing_authorization_20261020T020934Z/release_receipt.json`: `282b85ec5c1ce0d83d08d1c0c209db92fe2b2bfe2023dd30573b2f5d4ff179c8`
- `ACTIVE_CONSTRAINTS.md`: `89f808f703f671478dbe821e7b58347103c30985ad2f2a1fd8e43a80ed6adbd1`
- `PILOT_BUDGET_REQUEST.md`: `1198451b48618fb0c9c1e576ef57ff89898120181dc0b4d73f06fffc3086beb2`
- `pilot_budget.json`: `f2375aa02c880784a12d776e0aacad1c924309901dd40b30b387b8f543147faa`
- `runs/aux_features_20261019T164918Z_47d4347f/manifest.json`: `9f8f73dfd0d9858e2f0a6204e653868fdeb06a2bff892e64daf9d0079137482d`
