# ACCEPT — exact J8 CPU profile package

UTC: 2026-10-21T07:32:32.233642+00:00

Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_representative_profile_20261021T073120Z_66b60849`
Manifest SHA256: `f3745ff664ca0c3877d313bed7e08367cead1e3938f306c1f6d83af6487a4d17`

Acceptance is limited to this one profile package, contingent on the parent's mandatory fresh eligibility/test-only preflight, atomic reservation and single submission. No job or numerical workload was run by the reviewer.

## Verified

- All25 manifest files rehashed; all14 scientific/support Python files and protocol match the material acceptance `j8_material_accept_20261021T073104Z.md` and SOURCE_MANIFEST. Python sources parse without execution. Coordinator/routing/budget/preflight/allocation guard hashes match the previously reviewed versions. The job sets one CPU thread, offline flags and no visible CUDA; it invokes allocation verification before profile.py.
- Owned real run/output paths; output directory is empty. References bind J7 producer24730878, J7 independent audit24731593 and J3 reference24723222 to exact manifest/report/allocation/accounting hashes. Their owned completed0:0 receipts, matching requests/elapsed times, ledger entries, source hashes and passed allocation gates were checked. Large tensor artifacts were not rehashed in this source/package review; the frozen runtime performs the complete prescribed integrity passes before and after the numerical work.
- Stage `portfolio_representative_diagnostic_v2` is frozen with matching protocol/authority and accepted J7 result bindings. Registered tasks are profile/evaluate/audit. The material-review path/hash matches. All ledger jobs are accounted, with zero reservations at inspection.
- Request is60s ×1CPU,4GiB,0GPU on `rrg-lajoiepy_cpu/cpubase_bycore_b1`: requested cost1/60CPUh. Inclusive stage cap.10CPUh; original cumulative4GPUh/12CPUh remains. Unreserved balance3.568888889GPUh/9.666944444CPUh, with protected.02GPUh/.10CPUh closure allowance. Worst proposed profile+two120s dependent jobs is300CPU seconds within the360-second stage cap.

## Hard boundaries

The profile executes the four prescribed complete cases, independent correctness checks and full measured admission accounting, with a40s runner boundary. A successful process is insufficient unless all numerical checks and the frozen resource-admission gate pass. Dependent requests must each remain at most120s and receive separate exact-package review after profile result acceptance. A failed numerical/resource gate closes this selected diagnostic under the no-automatic-retry/no-extension rule. No scientific aggregate from replicated timing metadata, recurrent repair or quantum benefit is accepted here.
