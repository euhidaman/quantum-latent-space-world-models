# Final report and prospective cost consistency review

UTC: 2026-10-20T03:52:30.425463+00:00

Verdict: **ACCEPT the completed-profile scientific interpretation and the later comparison as an unapproved costed proposal. Apply the two report wording corrections below before final delivery if still present.** No new run, spending or training package is accepted here. Execution milestone acceptance remains `core_profile_final_result_accept_20261020T034945Z.md`.

Read-buffer hashes of `CORE_PROFILE_REPORT.md` and `core_profile_v1/TRAINING_COMPARISON_PROPOSAL.md` are preserved in the companion JSON. This is a document/arithmetic review only, with no experiment or scheduler action.

## Result report

The reported architecture, action/causality checks, bounded13update count, CPU/GPU tolerance, parameter count, measured step/forward summaries, four-job accounting and retained failures agree with the accepted evidence. Scope is appropriately limited to host-free differentiable recurrent correctness/profiling, without trained prediction quality, calibration, generalization or quantum advantage. Initial memory control and residual gradient/capacity confounds are correctly distinguished.

Before delivery, replace any stale 'final independent review pending' wording with the034945ACCEPT reference. Label90.057MiB and96MiB as **maximum recorded training-step CUDA allocated and reserved peaks** respectively, not whole-program/process/device peaks. Later behavior/reload phases were not peak-profiled. The timed-step incremental values12.308/12.318MiB are distinct from maximum warmup-inclusive increments; allocator/order dependence remains explicit. These are wording corrections, not requests for another run or new measurement.

## Corrected prospective controls

The proposal resolves the previous actionable ambiguities: physical-zero uses pinned mean/std, time reversal operates on all15elementary2D actions without coordinate swapping before regrouping, static readout is identified as an ablation of a dynamically trained model, and reused validation data are disclosed. The initial528-coordinate purified phase-null prediction is labeled exact-arithmetic theory; nearzero gradient magnitudes and null combinations are not inferred from exactzero counts. No new arm or silent initialization change is introduced.

The next protocol still must freeze exact12/4episode/window manifests, sanitized full-data artifacts and source/cache hashes, seed-paired batch streams, initialization sharing, normalization, final-only checkpoint selection, gradient diagnostic definitions and per-horizon/per-trajectory aggregation. Specify the host-only contextual reference's precise matching rows/horizons/units, and keep it outside inference. Expanded sanitization from the four-window profile bundle to the complete existing comparison cache must be reviewed for leakage and included in resource accounting if it uses Slurm. Do not reuse a four-window artifact as if it contained the whole split.

## Cost arithmetic and practical limits

Three paired seeds x500updates x(12.852957+11.962697)ms = **37.223481seconds** at the measured batch2shape. Doubling to batch4 gives **74.446962seconds as a planning scenario**, not a measured scaling law or upper bound. Adding40seconds startup/data handling and30seconds evaluation/checkpoint/integrity allowance yields **144.446962seconds**, reasonably rounded to about145seconds. A four-minute request leaves about95.55seconds above that scenario. Those overheads and batch4performance are estimates; preserve actual measurements and incomplete outcomes if approved.

The proposed fixed request1H100/2CPU/16GiB/four minutes is **.0666666667GPUh/.1333333333CPUh**. Proposed separate campaign cap **.10GPUh/.20CPUh** is internally consistent with concurrency one/two associated CPUs and fits the current remaining global balance. It is a reasonable bounded request proposal given measured cost and explicit uncertainty; it is **not approved spending**. The cap is not enough for two full four-minute allocations: if the first consumes all requested time, only two minutes of equal-resource allowance remain, and a same-sized retry cannot proceed. Failed/diagnostic/preparation allocations must count, and uncompleted arms cannot be silently dropped or updates reduced to manufacture completion.

No previous profile-sub-budget remainder transfers automatically to this new training scope. User campaign approval, an updated nested budget entry, exact protocol/implementation review, meaningful interface checks, fresh scheduler preflight and full reservation remain necessary before execution. No additional profiling allocation is recommended just to sharpen this estimate.

## One next hypothesis and review boundary

The sole proposed next hypothesis is that recorded actions improve prediction beyond the same trained static readout on the existing within-layout engineering validation, with a paired orthogonal control. Classical recurrence, decoder learning, spatial bias and unequal optimization geometry remain explanations. Failure to improve on the static ablation or absent/inconsistent deterioration under the predeclared action interventions weakens the hypothesis. A consistent purified/control difference would characterize an inductive bias, not demonstrate a quantum mechanism.

The smallest proposed comparison remains two arms xthree paired seeds x500fixed updates with the specified diagnostics. Approval status: **NOT AUTHORIZED**. The current milestone is complete, no task jobs/reservations remain, and active-job review cadence is finished. Next substantive review is a separately authorized frozen training protocol/package or new material evidence; final clerical correction confirmation does not require another experiment.
