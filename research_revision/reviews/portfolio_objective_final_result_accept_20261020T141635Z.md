# F9 final independent result review

UTC: 2026-10-20T14:16:35.547689+00:00

Verdict: **ACCEPT verified negative evidence and stage closure.** Both competence screens and the objective-improvement screen are **false**. Acceptance does not mean a scientific performance gate passed.

## Bound evidence

- Producer job 24665392: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_objective_produce_20261020T135819Z_87fd4b06/report.json`, SHA256 `c09174192d46da6c32c32f584f9ad7a6897370608e5a9ba03586ee24c281ffd3`. Manifest `6927fd4df9b20c973dead108e162eed53c5706aafa15a20b0b311f8a4c382069`.
- Audit job 24666181: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_objective_audit_20261020T140331Z_1146313e/report.json`, SHA256 `ca11bdfb3a17f9f141bf7439e6f4445fe056415fdcd552ae99f23872df50c530`. Manifest `42aa4d47f674335d5de214630a2523765c2f04830dc32c2426d4f83b8281b921`.
- Exact audit acceptance: portfolio_objective_audit_accept_20261020T141351Z.md/json. Code was frozen before observing producer scores.

Directly checked reports, source/reference/output hashes, terminal accounting receipts and postrun integrity receipts. Producer retains all 19 declared artifacts, all six 2,000-update fits and paired initial/batch bindings. Each snapshot's 20 sources and 12 references still match. The independent scheduled audit reports final saved prediction replay error exactly zero, independently recomputed metric error 8.8818e-16, and passes checkpoint/optimizer/interface/provenance checks. I did not personally rerun tensor workloads. Runtime trace and checkpoint assertions are evidence from the reviewed scheduled implementation.

## Observed result

| Seed | Masked-training primary KL | Full-history-training primary KL | Full minus masked |
|---|---:|---:|---:|
| 17 | 0.250929087 | 0.263354000 | +0.012424913 |
| 29 | 0.250717608 | 0.262563057 | +0.011845449 |
| 43 | 0.251803260 | 0.264517752 | +0.012714492 |

The paired mean is +0.012328285, seed SD 0.000442506. The predeclared trajectory bootstrap interval is [0.009747150, 0.015899618], conditional on these fixed three seeds and this reused development set. It is not independent confirmation or a population/method superiority claim. Of 128 seed-averaged trajectory effects, 125 are positive and 3 negative; range [-0.004060465, 0.104438325]. Thus all seed means worsen, not necessarily every trajectory.

Historical CPU-masked versus F4-GPU comparison has maximum parameter error 2.3759e-14, maximum prediction error 9.9921e-16 and no prospective 1e-8 platform flag. This supports numerical equivalence of this fixed recipe, not every CPU/GPU training workload.

Full-trained final models also have higher full-training-history NLL than their masked-trained counterparts in all three seeds. That is a descriptive sign that the fixed full-history Adam recipe has not demonstrated superior fitting of even its own objective; it does not isolate a unique optimization pathology or prove a global minimum was missed.

## Scientific interpretation and next decision

Changing only training history/conditioning under the same paired CPU Adam contract did not reproduce F8's competent EM performance. Therefore full-history conditioning alone is insufficient **under this specified initialization, learning rate, minibatches and 2,000-update budget**. F8 remains positive evidence for an ordinary competent classical fitting pipeline. Differences involving full-batch expected-count optimization, parameter geometry, support boundary and convergence remain unresolved. EM necessity, a universally inferior full-history objective, and quantum advantage do not follow.

No further classical hyperparameter sweep is recommended. **One next prerequisite:** finish the concrete common-law mechanism design and demonstrate an observable escape direction for both its classical and density initializers, as specified in portfolio_common_law_math_review_20261020T141527Z.md. Only a predeclared intervention with a resource-based falsifier would justify another categorical learning comparison. Otherwise retire this categorical learning branch and preserve it as supporting feasibility evidence; existing results do not establish visual world-model or planning readiness.

## Accounting and recoverability

Both own CPU jobs are COMPLETED/0:0 on the approved base CPU route, one CPU, 8 GiB, no GPU. Allocation time is 131+11=142 CPU seconds, 0.039444444 CPU-hours, within F9's 0.10 CPU-hour cap. All failures/seeds are retained; this stage has no failed job or reservation. Ledger currently records global spent 0.408611111 GPU-hours / 1.688611111 CPU-hours, remaining unreserved 3.591388889 / 10.311388889, with zero reservations. This is remaining cumulative authority, not a new experimental allocation.

Next review: a materially new authorized exact package, correction, or report interpretation; no active F9 monitoring remains necessary.
