# J2d correctness/profile package — ACCEPT

UTC: 2026-10-20T17:06:28.932398+00:00

Scope: exact checks-only admission; no producer/audit or scientific-result acceptance.

Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_predictive_refinement_checks_20261020T170145Z_daa759ec`

Manifest SHA256: `1e53d38c4ce4b5bd561c1ce6f0cbf9da63317c72f5d5317810b12b602eb4aa28`

All 17 manifest source hashes and both accepted J2c prerequisite report hashes verified. Resolved owned run/output paths verified; scratch output was empty. Live ledger has no nonterminal jobs, a frozen matching protocol/stage and .20 CPU-hour / zero-GPU inclusive ceiling. The 120-second one-CPU / 4-GiB request costs .033333333 CPU-hours; the full proposed three-job requests consume .20 CPU-hours. Fresh coordinator reservation, eligibility and test-only preflight remain mandatory.

## Inspection

- The adjoint query construction reverses independent bit noise and the involutive controlled permutation correctly. Its independent forward matrix construction supplies a useful numerical cross-check, rather than another invocation of the same function.
- Both objectives use normalized real squared amplitudes, the declared absolute-value subgradient, finite norm >1e-12, fresh Adam moments and per-case clipping. Summing case losses avoids batch-size changes to Adam epsilon semantics. The separate replay explicitly checks finite gradients and moments through its finite gradient-norm checks and subsequent finite objective evaluations.
- Scheduled tests cover finite differences of both objectives, independent manual Adam/density/curve replay, batch/solo consistency, repeatability, masked sensor invariance and causal prefixes. The finite-difference fixture samples one coordinate per core; it is a meaningful smoke check, not an exhaustive derivative proof.
- The full n8/B24/32-step timing fixture includes both refinement arms, independent forward-operator construction and replay, SVD/reference work and serialization. Admission uses twofold margins, 24 filtering steps and 15 seconds overhead, with both estimates below 240 seconds. A passed correctness report with admission=false must block the producer. The builder checks that distinction.
- No external assets, downloads or GPU execution are required. The checked snapshot excludes the later incomplete producer/auditor. Source/hash and allocation guards, offline environment, unique output and final failure receipt are retained.

## Limits and next gate

I did not execute any numerical workload. Numerical correctness and timing remain unobserved until this job completes. Profiling estimates are uncertain; the later exact producer/audit review must confirm that their complete operation counts and serialization fit the measured workload. The inherited generic manifest created-files description is broader than this checks task; actual created_files hashes in its receipt, including its serialization fixture, govern observed artifacts.

Next action: submit this checks package once through the supported coordinator, then inspect/account the result before preparing dependent submissions. No additional hypothesis or experiment is recommended here. Next review: promptly on result/failure, otherwise 30 minutes after submission while active.

## Exact source hashes

- `PROTOCOL.md`: `c1db190a079f3e0dbc043af0589ca05e771578effae93b6d9a1f2cca0a5514b8`
- `adaptive_coordinator.py`: `90647dae34ce23bcaafbb6b089d04b1cf63a7e5c6f9b3fae4676fe6c9406cc70`
- `adaptive_round_contract.py`: `f9df353c045ce61e121db82836f0379cb598ae1f9df40d64e7535e859e9f7bad`
- `approved_routing.py`: `99a321a67ae7445b08e6f515058da40eb3107ec2807950b53bea4e278d8a0833`
- `audit_process.py`: `870bb0b39b5d2994a54c7f5b1a548cce82671744053d765096d02d0d7cd68037`
- `budget_scopes.py`: `0f6bb9be33fc874792af77033d8786e00ba102042512cf12244f107c8cb9ecfb`
- `build.py`: `2de94aacd681ffc79a342408ddac481bbc93917657aa8183f7158de049b3afb2`
- `checks.py`: `c038ef1b797a8ce928faab923d4a1bcdce06f56fff24eccb5f7d730052eab2bd`
- `installed_client_evidence.json`: `eb148cee0252ec45b383c6ae504327c3a78051c955599a29db862be9843d3523`
- `io_guard.py`: `2baa33e1a54c8505ce397cf606f747a054a7ea658a111ec66372b1f04abbaba0`
- `job.sh`: `dfdbe1e91069af88c8862dce934e71c031ec1d2ad96b9fc2938dbb57afdf4fbc`
- `portfolio_contract.py`: `90e10fcdea9ef68d01a6e399e150d0d0647653d654fec8fcf7dec4794fd308f3`
- `process.py`: `b0cb7f19c6fc17aaa31e1a55a74821a910215305e01377aa977ee2b18009f028`
- `refine.py`: `22bb9dceb59f5ae1e3327557d3714b1f517c1001e577579617f2ceb9652255cf`
- `replay.py`: `4721d6f481b2f49b46a484a9975dc34b2675c29a1b476b06c6df5ad303015383`
- `scheduler_preflight.py`: `1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446`
- `verify_allocation.py`: `7cdde7707386581cacfd687c1e4cb2d2989564e3aad4ff4f5170b608cf1d3f49`
