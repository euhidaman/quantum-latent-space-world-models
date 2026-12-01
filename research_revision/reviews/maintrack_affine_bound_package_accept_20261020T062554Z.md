# Independent exact affine-readout analysis package review

UTC: 2026-10-20T06:25:54.218038+00:00
Verdict: **ACCEPT** exact package for one no-fit CPU analysis, subject to fresh required preflight, concurrency and durable dual-budget reservation. No further training/scaling accepted.

Package `/home/euhid/qiwm_nibi/research_revision/runs/maintrack_bound_20261020T062422Z_fd756cf3`
Manifest SHA256 `d3a98ccfe14fc55e68ff28132a81416ee54ca81218350490bdebdc42fa9b2834`
All14 source hashes directly verified; passed audit report binds the successful/accounted GPU target, source manifest, report/gates and sanitized data hash. Resolved own unique output directory is empty. Submission, routing, allocation and dual-budget helpers match the previously accepted hashes; CPU request120seconds/1core/8GiB costs0.033333333CPU-hour within both remaining caps. Model code is copied for provenance but the analysis imports no model, performs no forward/backward/fitting and opens only the pinned data tensor. Offline/path controls and exclusive outputs preserved.

Reviewed all seven fixed cases: residual/absolute affine-rank32 at H1,H3 and joint H1+H3, plus old H0 final affine-rank64. The seventh case is a justified prospective extension of the same readout hypothesis: the old visual decoder ends with Linear64→384, even though preceding layers are nonlinear. The rank64 bound therefore applies to its output rows, unlike an invalid claim that the entire old decoder is linear or has only15 linear output dimensions. It allows unrestricted hidden rows and is only a lower bound, not learnability evidence.

The analyzer selects only episode0starts0/15/30 for numerical analysis, converts stored tensors toFP64 before subtraction, centers rows, takes full reduced SVD, checks right-vector orthogonality and projection residual against singular tail energy, and reports all spectra/denominators/threshold comparisons/observed seed errors. H1/H3 joint necessary threshold is correctly the equal-weight average; absolute thresholds are labeled contextual. It checks observed errors are not spuriously below the oracle bound beyond declared numerical allowance. No rank sweep or target-subspace inference baseline is introduced.

The distinction between exact-arithmetic representational bound and non-certified FP32 implementation is explicit. A bound above threshold diagnoses the ideal affine-head family; below threshold does not prove optimizer/causal recurrence attainability. Fixed tolerance guards do not change the experimental thresholds. The older H0 gate and all other failed scientific gates remain unchanged regardless of this analysis.

After completion, account actual CPU allocation, verify source/data/output hashes and all seven case calculations, then close diagnostic execution with one costed prospective next-stage recommendation, not another automatic experiment. Next reviewer followup: result/state change, otherwise30minutes from this timestamp while active.

## Source SHA256

- `PROTOCOL.md`: `5fd39646c82f1641b76debb146cbf087df16453b53f6d999f245a596dfd94900`
- `analyze.py`: `e4ed1e8a7597694f6cc0099d84a90cf7f6a0d63ba9f7172fe4d176a01f561b1a`
- `approved_routing.py`: `99a321a67ae7445b08e6f515058da40eb3107ec2807950b53bea4e278d8a0833`
- `budget_scopes.py`: `0f6bb9be33fc874792af77033d8786e00ba102042512cf12244f107c8cb9ecfb`
- `build_package.py`: `a17987cfc163b19b6f2ec0d90514eef2da1a08d11843879fd4dad5fca5a61686`
- `config.json`: `d69124c5c6efdb913d8aaca798e8b27dc2f7ffc77bc4f461f7fb2d457f177dc8`
- `evaluate_gates.py`: `f90cab27e2bf6c0c1f8e6b1f0bf35879fe7e5a65f7f29955f380d12d041a75b6`
- `installed_client_evidence.json`: `eb148cee0252ec45b383c6ae504327c3a78051c955599a29db862be9843d3523`
- `job.sh`: `546773cd68e2fb15f87e8de198b57f98703ecac021d6ee22ecb2ebc10c50e936`
- `latent_core.py`: `2bab171ea597a6e08bdb80413e9b0ad5391cae22b878c9cdc2d3791dc97b81a2`
- `models.py`: `b0b68ab98c2b044c0689d7ebb5b9d92c036090d5ed9fab4df56e2ec372641422`
- `scheduler_preflight.py`: `1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446`
- `submit.py`: `dc71e26619daf0e25d4216759531989db96d6db3a54f19db6ec66dd2dcf0e128`
- `verify_allocation.py`: `7cdde7707386581cacfd687c1e4cb2d2989564e3aad4ff4f5170b608cf1d3f49`
