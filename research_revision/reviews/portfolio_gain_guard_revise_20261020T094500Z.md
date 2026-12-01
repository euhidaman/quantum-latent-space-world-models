# Portfolio guard and gain package — REVISE

UTC:2026-10-20T09:45:00.368240+00:00

Run `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_gain_produce_20261020T094344Z_7a686365`; manifest `293f7e56db1d9f0e5a9ba89bba3da1869c523840565284ae602380162780f5ec`; all12 source hashes matched. Coordinator90647dae34ce23bcaafbb6b089d04b1cf63a7e5c6f9b3fae4676fe6c9406cc70; portfolio contract90e10fcdea9ef68d01a6e399e150d0d0647653d654fec8fcf7dec4794fd308f3; gain diagnostic79f021190950ba1f6f9b93b08270ccf93b58c0222506e9a409b5c2e517c76e49. No submission sidecar issued.

## Required corrections

1. `solve` returns infinite condition for some rank-deficient matrices; report serialization with allow_nan=False then raises instead of recording the promised inconclusive calibration. Represent nonfinite conditions as null and preserve the rank/status. Add costed in-job synthetic correctness fixtures for known differing gains, ties including bothzero, and rank-deficient serializable output. These tests address actual decision semantics; no change to scientific thresholds or real-data tuning.
2. New portfolio contract needs specific lightweight guard tests, not only reused lock/race tests: wrong authorization/protocol/task, duplicate task including failed/uncertain records, missing prerequisite report, inactive/unknown/duplicate experiment, closed historical stage, and valid independent branch. Pin tested coordinator/contract hashes in the receipt. Preserve the existing successful race evidence.

## Inspected protections and scope

The coordinator still verifies exact reviewer/run/manifest/source hashes, executes hash-bound helpers, checks authorization bytes and accepted prerequisite results under the shared lock, reserves fully before single sbatch, preserves uncertainty, and retains global/nested/closure and aggregate resource limits. Historical stages follow their old contract and completion guard. The current gain registry correctly binds R3 accepted evidence. No blanket acceptance for future portfolio tasks follows.

Gain code uses train initial frames only, common transitions0..48, fixed gains1/2, exact first-transition10x/tie logic and initial development RMSE. No model/data downloads or fitting.120s1CPU8GiB=.033333CPU-hours fits the prospective0GPU/.10CPU-hour cap. The later audit package must bind producer job/manifest/accounted terminal state, not just its statuspassed report. Source/asset checks at completion and bounded failure reporting would make recovery stronger; preserve Slurm errors regardless.

F/J/U disposition is scientifically reasonable: F active normalized instruments, J design-only dynamic joint compression, U parked. Known-HMM Bayes oracle/classical matched-information controls prevent interpreting synthetic fitting success as quantum advantage. Wall uncertainty is not a universal prerequisite. One mathematical wording precision for J: local diagonal likelihood multiplication is Bayes on the chosen configuration probabilities when implemented as sqrt-likelihood congruence; arbitrary scalar multiplication of a density matrix is not that update. Independent simulator/compression executable acceptance remains pending their concrete models/tasks/costs.

Highest-priority experiment remains the gain screen once these corrections pass; no scope or threshold expansion. Reviewer performed code/hash/JSON inspection only, no numerical research execution or jobs.
