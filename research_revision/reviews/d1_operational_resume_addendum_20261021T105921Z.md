# ACCEPT — operational addendum; existing review preserved

UTC 2026-10-21T10:59:21.481814+00:00. Supplements d1_external_block_and_theory_accept_20261021T105043Z.md (SHA 5891f05d1b1bf3c2b1d63adecd3777b2c8ebb8532b84eca7b08d796d77956d43) without altering it. No scheduler query, numerical workload, submission, source/output or ledger modification performed by reviewer.

## Updated evidence boundary

The captured supported-environment recheck at2026-10-21T10:54:39Z failed during Slurm auth_munge plugin initialization for both partition queries. Its error identifies an incompatible plugin under25.11.7p and plugin version25.11.8; this record does not independently diagnose the installation or authorize changing clients, shared libraries, authentication or security settings. The last successful observations remain GPUbaseDOWN10:45:02 and CPUbaseDOWN10:49:48. Current partition state is UNKNOWN through the failing supported client, not freshly verifiedDOWN. No inference of resource restoration follows.

STATUS, NEXT_ACTIONS and D1_RESUMABLE_HANDOFF all include the latest failed-query qualification and require a working supported client plus fresh eligible approved-route preflight. Their earlier DOWN statements are timestamped historical observations. No material inconsistency found. No new profile submission/job/uncertain reservation or expenditure is reported; completed CPUchecks remain the only D1 execution.

## Corrected resume procedure

Verified scheduler_preflight.py writes scheduler_preflight.json with exclusive open('x'). Therefore the105043 review's unchanged-package rerun instruction is superseded operationally: preserve blocked packages/receipts; once supported scheduler operation and approvedCPU eligibility are established, verify the unchanged accepted CPU source manifest, ledger and absence of prior/uncertain profile jobs, then build a FRESH immutable profile_cpu package. Obtain a narrow exact manifest/wrapper/path/prerequisite/resource review and new coordinator acceptance JSON before fresh preflight/reservation/single submission. Do not delete receipts, weaken exclusive-write protection, or reuse a sidecar bound to an old run.

The new snapshot changes package identity/wrapper paths, not the scientific recipe. Previous profiles never acquired a job ID; this is not duplicate execution or cancel/resubmit. OldGPUtasks remain inactive. If supported scheduler queries or approved eligibility still fail, retain the external block without a workaround. This is the sole resumable next action; no automatic polling/background work or new scientific variant is selected.

## Reviewed bindings

- STATUS.md: 17cf6ffdc9247f8a05427ecf3f8beb9f90473d1812f03a167c981a732764bdac
- NEXT_ACTIONS.md: 542224fb28f64ebd2cd1c4b9fb5fcbcdd54bf62b5b341f42504786ed0795417c
- D1_RESUMABLE_HANDOFF.md: e4d73accd1a195f1b77fcf3103f50fbb81174d447f8d9bb5ef783e799b18dd2f
- portfolio_v2/local_dynamics/FINAL_SCHEDULER_RECHECK.json: fff6f9629c18cddb43b1d474c3337acc943cd8f44df4c66be6376986589f1cbf
- scripts/scheduler_preflight.py: 1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446
