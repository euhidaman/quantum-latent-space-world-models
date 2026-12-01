# F3c material source — REVISE narrowly before freeze

UTC: 2026-10-20T19:13:14.722731+00:00
No numerical workload or source modification by reviewer.

The producer's event construction, descending fractional-knapsack maximum, negative-weight minimum, selected interval and conservative TV/Pinsker reductions match the protocol. Shared event thresholds/extrema avoid per-belief vector duplication. The audit separately uses a partition-based dual optimum, direct Fourier coefficient/readout arithmetic and constructive clipped-box redistribution. Its slack rule preserves the required transfer directions: clipped-upper sites cannot receive extra mass, and clipped-lower sites cannot lose mass. Own TRAIN references/operators are used; no calibration/development arrays or learned outputs are materialized. Near-tie event optimality is correctly checked by attained violation rather than exact argmax identity. Grouped summaries preserve trajectory units and are descriptive.

Required controls before material acceptance:

1. Validate exact shapes/dtypes/finites of all five loaded source arrays before arithmetic: train_reference(256,25,256)FP64, train_condition(256)integer with exact conditions/counts, transition(3,256,256)FP64, emission(4,17,256)FP64 and train_queries(4,4,17,256)FP64. Check nonnegativity and appropriate unit sums. Repeat these checks independently in the auditor before regeneration subtraction. Its current Python max of computed errors can conceal a later NaN, and subtraction can broadcast. Also enforce exact integer dtype/shape for saved intervals/condition metadata, not just array_equal.
2. Use the actual runtime storage preflight with array bytes plus ZIP-container/summary allowance before np.savez. The existing49MiB array-only assertion and final50MiB actual guard do not bind all existing files and serialization overhead before writing. Keep the hard total cap, preserve partial failures and assert actual serialized size afterward.
3. Bind the target artifacts through the end of work: runtime.verify currently rehashes only the executing package/references, while target() verifies target files only before calculations. Recheck original bound target manifest/report/allocation/accounting and artifact hashes after work (without accepting a newly changed hash). Preserve named phase diagnostics and maxima before LP/box/replay assertions so any failure identifies its component without a blind rerun.

The projected witness should additionally be explicitly checked finite, normalized and inside the box in the audit, alongside the lower-bound inequalities, rather than relying solely on replay of saved producer quantities. This can be included in the source-schema/finite checks above.

No scientific criterion, degree, data or cost redesign is requested. The0GPU two120secondCPU-job plan remains proportionate for the intended vectorized producer and bounded independent audit; actual runtime remains unmeasured. No exact package or spending acceptance is issued by this review. Next gate: corrected source and then frozen producer package.

- `produce.py`: `6b5f4ec9b070340154b805f04f7c44ee816ea267286c782ab4b84806d919601d`
- `audit.py`: `77e5def10fc4945634805ccdcc2959bc11fdfdbd10c2b0ea63127b3ec5df733e`
- `runtime.py`: `a6f82e7f66c785959f7ff824a52b7570578809474d1b7b99d23ff2959a6e1dc9`
- `build.py`: `aa10b0b019f63a1b7b62172d753bf7b478691ef1ce90acf289472a70fdfb6f86`
- `register.py`: `be8cc1332cee624563c4c08ab028241eb434ec42ccbce247009d7eb05da16ca2`
- `process.py`: `1a3d7b36cdc06ebdf4c71142e51b9043d295a4baa4421dbe37d96142bd37570c`
- `PROTOCOL.md`: `7c6a2c3265f2c5098de3edb3115d179cd2c3221b205bbd97c8c7faa2f9c6458f`
