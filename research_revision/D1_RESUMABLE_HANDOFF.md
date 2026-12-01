# D1 completion handoff —21October2026

**Completed and independently accepted negative. Do not execute the historical resume commands below.** Profile24750785,fit24750887,audit24751531 allcompleted/accounted. See STATUS.md,NEXT_ACTIONS.md and portfolio_v2/local_dynamics/REPORT.md for currentstate and exactartifacts. No activejobs/reservations. Remaining3.568888889GPUh/9.34CPUh. Finalreview141153accepted; nextreviewonlyfornewmaterialprotocol/evidence, no automaticwake.

--- Historical resume procedures and receipts (preserved; superseded by completion above) ---

# D1 resumable handoff —21 October 2026

## Exact state

- CPU correctness job 24744710 is COMPLETED, exit 0:0, accounted at 27 CPU seconds. Its numerical prerequisite is independently accepted. Do not rerun it.
- No D1 throughput profile or scientific fit ran. Approved GPU base route DOWN at 10:45:02 UTC; approved CPU base route DOWN at 10:49:48 UTC. Both profile packages remain unsubmitted, with empty output directories and no reservation.
- Selected continuation is CPU-only. The original GPU tasks are inactive, preserved in registry history. No automatic fallback/racing submission.
- Budget is not reset: spent .431111111 GPUh / 2.366666667 CPUh; remaining 3.568888889 / 9.633333333. D1 stage includes its 27 seconds. Live ledger is authoritative.
- Full scientific recipe: four learned arms, two LR calibration pilots, three paired final seeds, 57,344 total updates, all fixed controls/splits/metrics. No shortening after a cost rejection.

## Read before continuation

`ACTIVE_CONSTRAINTS.md`, `STATUS.md`, `portfolio_v2/local_dynamics/REPORT.md`, original `PROTOCOL.md`, CPU fork `HARDWARE_ADDENDUM.md`, `SOURCE_MANIFEST.json`, `pilot_budget.json`, and reviews:

- `d1_checks_result_accept_20261021T104331Z.{md,json}`
- `d1_cpu_material_accept_20261021T104824Z.md`
- `d1_cpu_profile_exact_accept_20261021T104936Z.{md,json}`
- `d1_external_block_and_theory_accept_20261021T105043Z.md`

The accepted CPU source manifest SHA is `ad87b4e8d0873d281ad233de1535561ffd80f99f6fef4b8c8d2d5b05a463c69a`. Preserve scientific bytes and all old outputs.

## Resume procedure

1. Use the supported project environment, reconcile accounting, inspect only the user's queue, and check the approved CPU partition state. If DOWN, leave the numerical work blocked; no route/account substitution.

```bash
cd /home/euhid/qiwm_nibi
source /home/euhid/my_prompts/qiwm_research_env.sh
PYTHONDONTWRITEBYTECODE=1 python research_revision/scripts/reconcile_pilot.py
squeue -u euhid -h -o '%i|%T|%a|%P|%C|%m|%b'
scontrol show partition cpubase_bycore_b1
```

2. After availability returns, verify the accepted source hashes, confirm no profile_cpu job or uncertain reservation exists in the ledger, and build a **fresh** immutable profile package:

```bash
PYTHONDONTWRITEBYTECODE=1 python research_revision/portfolio_v2/local_dynamics_cpu/build.py profile_cpu /home/euhid/qiwm_nibi/research_revision/runs/portfolio_local_dynamics_checks_20261021T103853Z_acfb7f79
```

The old blocked package has an existing exclusive-create preflight receipt; preserve it rather than delete/overwrite it or blindly retry its coordinator command. A fresh snapshot changes wrapper paths and manifest identity only. This is not a duplicate experiment submission: neither previous profile acquired a job ID.

3. Reuse `/root/pilot_reviewer` to check the new manifest/source/resource/prerequisite bindings and write the exact acceptance JSON. Read it. Run the existing coordinator with that run and review path. It performs fresh eligibility/test-only comparison, atomic full reservation and a single submission. Request remains 180s, one CPU, 4 GiB, no GPU; approved CPU account/base routing only.
4. Monitor the recorded job at sensible intervals within the active session. On terminal state, reconcile and collect with existing scripts; inspect output hashes, logs and admission. Request independent result acceptance and record it **before building the next package**, so its gate_reports includes newly registered prerequisites.
5. Only if full measured admission passes, build `fit_cpu` using the profile run, obtain exact review and reserve requested fit plus protected future audit/closure. All 57,344 updates remain required. Then collect/review; build `audit_cpu` using the completed fit run, submit/audit, and obtain final independent result review. No learned claim before audit.
6. A cost/numerical failure is preserved and diagnosed; no blind retry, relaxed threshold or silent truncation. Further decisions remain within standing scope and remaining budget.

No job or monitoring daemon remains active. Last independent disposition review: 10:50:43 UTC, plus any listed operational addendum. Next review is at the fresh package gate or new evidence; there is no automatic wake after this session ends.

### Latest scheduler recheck —10:54:39UTC

The supported project environment now returns a Slurm authentication-plugin version mismatch for both partition queries. Latest successful states remain DOWN; current state cannot be refreshed. Evidence: portfolio_v2/local_dynamics/FINAL_SCHEDULER_RECHECK.json. No software/security changes or alternate-client workaround attempted. Resume only after the supported client works and the approved route passes fresh eligibility/preflight. No task job or uncertain submission was created.

Final operational review: [ACCEPT, 10:59:21 UTC](reviews/d1_operational_resume_addendum_20261021T105921Z.md). Last observed partition states are DOWN; current states remain unknown through the failing supported client. Preserve old receipts and use a fresh immutable profile package only after client/route recovery. No automatic monitoring after this session.

## Resume21October2026 13:44UTC

User reports recovery; independently confirmed supported commands and both approved base statesUP. Fresh CPUprofile snapshot runs/portfolio_local_dynamics_profile_cpu_20261021T134424Z_9bea8758 built; exact review pending. Old snapshots preserved. Current STATUS.md and ledger supersede earlier blocker.

13:49UTC fullfit24750887 submitted, home runs/portfolio_local_dynamics_fit_cpu_20261021T134808Z_e0bcb7e9. Profile24750785accepted/recorded. If session interrupted, query/reconcile recordedfit; NEVER buildduplicatefit. On successfulproducer readinessrecordreview beforebuildaudit_cpu from thisfit. Freshauditexactreview/preflight required.
