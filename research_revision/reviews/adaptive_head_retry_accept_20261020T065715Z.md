# Independent exact analytic-head numerical retry review

UTC: 2026-10-20T06:57:15.974959+00:00
Verdict: **ACCEPT one exact numerical-correction fit retry**, subject to fresh approved preflight and durable reservation; no further tolerance expansion and no automatic extra fit.

Run `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_head_fit_20261020T065605Z_b5254950`
Manifest SHA256 `9465977bf8ffe2a7440412b86ea2682e4e7ef8547fb4b940235ac5003d8bf536`
All12source hashes verified and direct code diff inspected. Core model, three pinned assets, seeds17/29, three tiny windows, objective, SVD cutoff and scientific metrics unchanged. Revised cross-device atol1e-5/rtol1e-5 plus aggregate and each-horizon MSE parity≤1e-7 are implemented before fitting; original/revised mismatch counts and max/metric errors recorded. Same-execution hook/proprio/nonvisual state checks stay exact. Original failure24645699 and partial seed17remain preserved/accounted. The prospective retry section explicitly supersedes earlier numerical/runtime text in this snapshot's historical protocol paragraphs. A future audit snapshot should present the current effective thresholds plainly.

Request60seconds×1CPU,8GiB,0GPU=0.016666667CPU-hour.17seconds already spent plus this60-second reservation plus intended120-second dependent audit total197seconds≤240seconds inclusive head cap. All previous jobs accounted and no active reservation at direct ledger read. Coordinator/routing/budget helpers match the accepted head-only version; no adaptive round capability is enabled. Unique owned resolved output is empty. Exact structured sidecar authorizes only this manifest. Parent must submit once after fresh actual-resource eligibility/test-only checks; unavailable accounting or ambiguous submission retains reservation and blocks dependent work.

This acceptance is based on numerical identity checks and preserved costed diagnosis, not on favorable partial metrics. Partial6.3percent seed17 reduction remains provisional. Neither old failed competence gates nor future interpretation thresholds are changed. No FP64 full-model reference, extra data, new recurrent training or hidden asset download is added. Included audit source is not executed by job.sh and still requires separate exact audit package acceptance after fit success/accounting.

Next review: prompt retry state/result, otherwise30minutes from this timestamp while active. Repeated failure requires diagnosis; do not continue widening tolerances or resubmitting. No reviewer job/model computation occurred.

## Source hashes

- `PROTOCOL.md`: `9a82291dce521c4592cfad641a98bb984cff67f13fc5f1bddde32252ce54dc55`
- `adaptive_coordinator.py`: `a97a6cbafb613593040c5ef51360f8118c35022e27348da3eca43935a84e7159`
- `approved_routing.py`: `99a321a67ae7445b08e6f515058da40eb3107ec2807950b53bea4e278d8a0833`
- `audit.py`: `f2ab218105aca2fd9faa354f30a813410da5721b12551145e743bfbf415b8bd4`
- `budget_scopes.py`: `0f6bb9be33fc874792af77033d8786e00ba102042512cf12244f107c8cb9ecfb`
- `build.py`: `1907777a22477a1505fa3ce7bc4dc07b43ec2e51cf3188b671dc02129ccb79fa`
- `installed_client_evidence.json`: `eb148cee0252ec45b383c6ae504327c3a78051c955599a29db862be9843d3523`
- `job.sh`: `33dd63b048d6d0d87e7b7ad2e47e3b6fb901d58bc7912e0b1c4c4d336751a01e`
- `models.py`: `b0b68ab98c2b044c0689d7ebb5b9d92c036090d5ed9fab4df56e2ec372641422`
- `run.py`: `90c4ff0da3a3b23d64cee0a9cfbb7a76367ac332e3795bafcb4b0fd7d169c5e2`
- `scheduler_preflight.py`: `1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446`
- `verify_allocation.py`: `7cdde7707386581cacfd687c1e4cb2d2989564e3aad4ff4f5170b608cf1d3f49`
