# ACCEPT — exact D2 complete-workload GPU profile package

UTC: 2026-10-23T09:34:54.581288+00:00. Sole reviewer `/root/d2_reviewer`.

Run `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d`; manifest SHA256 `400804e371aee751e0488ca18f319a5f578fa05b54be908050dbed94a4a1404a`.

Accept this profile package for the existing coordinator's mandatory fresh preflight, full reservation and single submission. This does not admit the full fit or audit allocation and does not presume profiling will complete or its resource gate will pass.

## Prerequisites and integrity

The accepted checks report is passed with correctness and task-information admission true, job24851291 accounted COMPLETED0:0. Its result acceptance has been recorded in the frozen D2 milestone. This package pins the exact checks manifest/report/allocation/accounting and carries the accepted report in gate_reports; every binding rehashes correctly. No missing or static-only numerical prerequisite is substituted.

All29 manifest-listed files and all19 complete source-manifest entries match. Frozen protocol remains09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d and complete source manifest677eca36f88dbd0dffcf696ba27487b1008bd0dbfebe348e1e4f262fa17c4bcf. The complete-material acceptance is reused, with no source delta or repeated scientific audit. All24 Python modules parse without execution. The six executing coordinator guards equal the reviewed snapshot. The three installed GPU allocation-verifier software hashes match their pinned evidence, including the supported scontrol client and libraries.

Owned home/scratch paths resolve inside authorized roots. Scratch output is empty; no submission/preflight/report exists for this profile yet. The wrapper uses the existing approved environment, local caches, offline flags and allocation verification before dependency capture and profile_study.py. No new asset/download or environment change is introduced.

## Workload and admission logic inspected

All four arm workers execute sequentially within the one allocation. Each uses fixed seed92101, two warm-up updates plus five measured real batch32 training updates with backward/Adam, actual sampling/transfers/logging, full512-trajectory CAL and64-step ID-like/GAP-like query timings, checkpoint serialization and validation, fixed-history probes, full-context latency and resource instrumentation. Profile prediction fixtures use CAL and a copied CAL dt2 variant, not held-out comparative development predictions. Seven debug updates are an architecture-cost proxy and cannot be used as a scientific comparison or select a favorable training recipe.

The estimator retains26000updates,57CAL/checkpoint passes, three ID plus three GAP passes and fixed initialization/probe/serialization/reduction work per arm. It separately includes dataset/reference/Markov work, bootstrap, metadata, output hashing and storage. Audit projection retains five final CAL and six final development replays per arm, all228checkpoint validation workloads, independent reference/reduction/bootstrap paths and durable-event/hash costs. There is no shortened comb, context, training count or batch. Requested fit and audit times are separately rounded up after the frozen2x+180s/2x+60s margins, bounded by7200s and1200s. Both scoped/global budget room plus closure and1GiB storage are checked with the current profile reservation still charged conservatively.

Whole-process isolated-worker RSS and CUDA allocated/reserved peaks remain distinct from parameters, optimizer tensors, named caches, shared Gamma and saved autograd storage. Peak measurements and seven-update proxies have their stated attribution limits. No practical advantage follows from these profiles alone.

## Exact resource scope

Request is one H100, two CPUs,16GiB,300seconds via rrg-lajoiepy_gpu/gpubase_bygpu_b1 (matching automatic backfill permitted). Full reservation is0.083333333333GPUh/0.166666666667CPU coreh. Current reconciled remaining3.568888889GPUh/9.331666667CPU coreh and D2remaining2.5GPUh/5.991666667CPU coreh admit this request with zero current reservations and protected global closure0.02/0.10. Coordinator still must obtain current eligibility and actual-resource test-only evidence, enforce concurrency and reserve before submission. This review is no permission to bypass an ambiguous submission or failed preflight.

After terminal accounting and collection, require independent profile-result review. A successful process with resource_admission.accepted=false does not admit a fit. Preserve the exact boundary and all profile artifacts; do not shorten training or relax criteria to fit. If admission passes, a new exact fit-package review remains necessary. D1 stays closed. No scheduler query, submission, model/numerical run, ledger/source/output edit or download was performed by this reviewer.
