# Independent exact saved-tensor CPU audit package review

UTC: 2026-10-20T06:19:47.501377+00:00
Verdict: **ACCEPT** the exact CPU audit package below, contingent on the already required fresh eligibility/test-only preflight, empty own-job queue and durable dual-budget reservation. This authorizes no further fitting and does not yet accept final diagnostic evidence.

Package: `/home/euhid/qiwm_nibi/research_revision/runs/maintrack_audit_20261020T061855Z_1230f24c`
Manifest SHA-256: `3dd08d08d0c9917c538a2f512a3e909c72d2781906e9be4501c19d2e3d81c97c`
Independently verified all14 source hashes, target manifest and all19 target-source hashes, exact target report/gates hashes, own resolved home/scratch paths and empty unique output directory. Supporting verifier is the corrected accepted implementation (47872c3f022e615105c614857fb1257add2b69da9e1606bbb7f211657e46d42c); no source edits in this review. The job runs allocation validation before bounded saved-tensor audit, confines caches to project paths, sets offline flags/one CPU thread, has no training or inference, and saves its report exclusively. Model instantiation only validates saved state layout and ordered parameter digest. New builder/submit/helper paths remain pinned in the manifest.

Target GPU24643953 accounting receipt records COMPLETED,0:0,147allocation seconds,2CPUs,1fullH100,16GiB,one node,approved base account/partition. Allocation receipt independently binds the same run/manifest/resource request. Ledger charges0.040833333GPU-hour and0.081666667CPU-hour; cumulative global spent0.168611111GPU-hour/0.623055556CPU-hour and no reservations. Nested diagnostic spent0.040833333GPU-hour/0.092777778CPU-hour. These values are consistent with source receipts; they are not a fresh budget. The audit request120seconds,1CPU,8GiB,0GPUs reserves0.033333333CPU-hour, within remaining global11.376944444CPU-hour and nested1.407222222CPU-hour. Submit wrapper prevents duplicate run, requires accounted predecessors, checks queue twice, and uses the approved CPU account/base routing only.

Target report SHA: `d37f1feb77a4a31c1669578306f14bd284b8456901bebd3b4326a768b09cf10b`
Target gates SHA: `5231069178f0c5090485266d1b7fc19f95443050fda8faaa556153d2b3e55177`

The target run executed successfully but all four frozen scientific gates are false. Verification and archival are appropriate; no threshold changes, additional fits or scaling follow. Once audit terminates, reconcile its actual allocation and independently review its report/logs/artifact bindings, including decomposition and paired-control interpretation. Next review: prompt audit state/result change, otherwise30minutes from this timestamp while active. No reviewer polling/service launched.

## Exact package files

- `PROTOCOL.md`: `9cc7d5c370152216620213abd1c62790db12b6746d1bbce758212507391dfae3`
- `approved_routing.py`: `99a321a67ae7445b08e6f515058da40eb3107ec2807950b53bea4e278d8a0833`
- `budget_scopes.py`: `0f6bb9be33fc874792af77033d8786e00ba102042512cf12244f107c8cb9ecfb`
- `build_result_audit.py`: `b5463ab00968c4f5d8aed1e3a5e70a85aa459fb3800ff3d99d70fe9fd8b80ea0`
- `config.json`: `d69124c5c6efdb913d8aaca798e8b27dc2f7ffc77bc4f461f7fb2d457f177dc8`
- `evaluate_gates.py`: `f90cab27e2bf6c0c1f8e6b1f0bf35879fe7e5a65f7f29955f380d12d041a75b6`
- `installed_client_evidence.json`: `eb148cee0252ec45b383c6ae504327c3a78051c955599a29db862be9843d3523`
- `job.sh`: `c1dcb0dd0f9ec818bf0fa099183c674f34c5fd66b6e8b2634e3e57d052be43fc`
- `latent_core.py`: `2bab171ea597a6e08bdb80413e9b0ad5391cae22b878c9cdc2d3791dc97b81a2`
- `models.py`: `b0b68ab98c2b044c0689d7ebb5b9d92c036090d5ed9fab4df56e2ec372641422`
- `scheduler_preflight.py`: `1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446`
- `submit.py`: `dc71e26619daf0e25d4216759531989db96d6db3a54f19db6ec66dd2dcf0e128`
- `verify_allocation.py`: `7cdde7707386581cacfd687c1e4cb2d2989564e3aad4ff4f5170b608cf1d3f49`
- `verify_results.py`: `47872c3f022e615105c614857fb1257add2b69da9e1606bbb7f211657e46d42c`
