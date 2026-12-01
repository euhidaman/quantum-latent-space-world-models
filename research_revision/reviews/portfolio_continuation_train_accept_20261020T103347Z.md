# F4 exact continuation producer review

UTC: 2026-10-20T10:33:47.181449+00:00
Verdict: **ACCEPT** this exact producer package for one submission, subject to fresh coordinator reservation and scheduler preflight.

Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_continuation_train_20261020T103302Z_debada98`
Manifest SHA256: `cfa537a7e27821cc1ca882ea226abc8c0dd8ecb702477678c22ec68e8992cb74`
All19 manifest source hashes verified. Earlier snapshots remain unsubmitted historical preparation.

## Exact scope and fixes

Two classical models (C9, GRU8), seeds17/29/43,2000 updates each; first500 are deterministic replay of F2 rather than restoration of an unavailable saved optimizer. The existing data/model/objective/Adam.003/clip1/batch32/FP64 are unchanged. Initial weights and batch prefix bind historical artifacts, and parameters/predictions/losses at500 must agree within1e-10 before continuation. Initial/replay500/final states, recreated optimizer and RNG, six complete loss histories and paired streams are preserved. No new HQMM fit, model or dataset download.

Reviewed producer `ccc68512c2314de2ae533d5d039097e13c8628aeb15c3031164b4bd6c0004348`, audit `bb957b4844dffc5d23298f7472920cd16c546f936389065ce122cae6fcb9df7f`, protocol `7d8f08c092f2199157eaa8438f5954f7137da42b3086ce5e4b3ecfc4b7787b97`. The four draft audit corrections are implemented: allocation job/manifest binding, historical initial/batch binding, finite optimizer state/count/step/hyperparameters and scalar reductions, independently replayed final masked/prefix invariance. Added unchanged profile_filter.py resolves audit.py's import dependency; it does not execute profile work on import. The frozen model/process and accepted coordinator/portfolio/routing/allocation helpers are unchanged. All score decisions remain prospective; duration_improvement_screen is not proof of a unique cause.

## Resources, integrity and limitations

Fixed request300s, one fullH100, two CPUs,8GiB:0.083333333GPUh/0.166666667CPUh reservation. The separate planned60s oneCPU audit yields0.183333333CPUh combined. Inclusive stagecap0.12GPUh/0.30CPUh and original global4GPUh/12CPUh remain enforced; no active ledger jobs when inspected. Runner limit260s, finite checks and no automatic retry. Measured~16ms/update supports~192s fitting plus initialization/checks/I/O. Configuration sets cuBLAS deterministic workspace before Python, local caches and offline flags, and unchanged actual-allocation guards run first.

This is an optimization-duration intervention for classical competence. The comparison with prior500-update HQMM has unequal optimization budget and does not isolate a quantum mechanism. Original competence thresholds and prior failures remain. Acceptance covers source inspection and hash/protocol/resource consistency; numerical/runtime success is not yet observed. The dependent audit needs a separate exact package bound to the completed producer/accounting before submission. No model execution, job or budget mutation was performed by this reviewer.

Next review: state/failure/result change or within30min of submission if still active; exact dependent audit gate after accounted producer completion. No additional hypothesis beyond the accepted duration diagnostic.
