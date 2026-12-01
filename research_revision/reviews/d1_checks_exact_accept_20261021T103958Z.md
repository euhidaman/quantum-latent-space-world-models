# ACCEPT — D1 packaging correction and exact CPU checks package

UTC: 2026-10-21T10:39:58.610188+00:00
Run: /home/euhid/qiwm_nibi/research_revision/runs/portfolio_local_dynamics_checks_20261021T103853Z_acfb7f79
Manifest SHA256: 3ca2a18557df0626bebcb8928c5d7fd520e4ae0491af507fb37b9ae7f1788302
Corrected SOURCE_MANIFEST.json SHA256: e94893a6eef963726f044c13549108843d7019d7f0cc82470c4df1e0dd20d42c
Protocol SHA256: 12f4e65e4a5b54ae83127854f32663a8cb8a798d56782c2862ebb67d172fdd6c

## Material delta

The preceding unsubmitted103812Z_9e2d85b9 snapshot contained profile.py on its Python path, creating a concrete collision with Python3.11cProfile imports. Do not submit that older package. The new snapshot renames the identical file to profile_dynamics.py and changes only the builder's profile-task entrypoint mapping. There is no profile.py in the new run. Scientific sources, numerical recipes, tolerances, runtime/audit formulas and controls otherwise match d1_material_accept_20261021T103759Z.md. This review accepts that narrow packaging delta and the new source-manifest binding; preserve the prior snapshot as unsubmitted and archive/update registry material-review provenance before submission.

## Exact checks

All25manifest-bound files rehash correctly. The16reviewed source/protocol/authorization entries match the corrected source manifest. Personal home/scratch paths resolve as declared, are owned by the current user, and the output directory is empty. Protocol and authorization hashes match the registered frozen portfolio_local_dynamics_v2 stage; its task list includes checks and this first correctness stage has no scientific-result prerequisite. Unchanged shared coordinator, routing, budget, preflight and allocation guards are included.

The wrapper uses the approved isolated environment, personal cache/temp paths, one-thread limits, offline flags, CUDA_VISIBLE_DEVICES empty, and allocation verification before dependency capture/checks.py. No model/data download or simulator asset is introduced. The standard allocator/accounting protections and fresh eligibility/test-only selection still apply at submission.

Request:180s,1CPU,4GiB,0GPU on rrg-lajoiepy_cpu/cpubase_bycore_b1. Requested cost.05CPUh fits the2.75CPUh/1.25GPUh stage and the unchanged global remaining9.640833333CPUh/3.568888889GPUh with protected closure. No current reservation is recorded. This is a bounded correctness/component-profile request, not an empirical runtime guarantee; failure is preserved and no automatic retry is accepted.

## Scope

Accept this exact CPU checks submission through the existing coordinator after the parent records the material delta and performs mandatory fresh preflight/reservation. Do not infer approval of a GPU profile or full20fit programme from this sidecar. Passed/accounted check results and measured admission require their own review; subsequent immutable packages remain separately gated. Reviewer performed only source/hash/metadata inspection and wrote reviews.
