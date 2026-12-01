# Independent final StageC1 auxiliary-pilot review

UTC: 2026-10-20T02:38:07.579863+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: ACCEPT — the fixed StageC1 auxiliary engineering pilot is complete.** All four planned arm/seed runs and frozen engineering gates are supported by the recorded evidence. No additional experiment, tuning, replacement training or expenditure is authorized by this verdict. This is not complete Stage0, scientific StageD, or latent-core replacement.

## Execution, integrity and budget

Independently queried only recorded job24630416: COMPLETED,exit0:0,47 allocated seconds,euhid,rrg-lajoiepy_gpu,gpubase_bygpu_b1,2CPU,one fullH100,16GiB,node1. The archived receipt matches; all recorded pilot jobs are now accounted and reservations are zero. This run costs0.0261111111CPUh/0.0130555556GPUh. Cumulative spend, including the earlier failed cv2 attempt, is0.3716666667CPUh/0.0522222222GPUh; remaining11.6283333333CPUh/3.9477777778GPUh. Remaining balance is not permission to expand the completed pilot.

Independently verified every immutable training snapshot hash, all archived/scratch report/checkpoint hashes and the unchanged input cache hash. Report SHA256734a329f16cc6cde6e53d24845c269a41a6ac68cb07a8412a574fe5044168298. Four final checkpoints each862197bytes retain initial/final probabilities/residuals, model/optimizer/global RNG state and final step200. No failed arm or seed was dropped. Model-state serialization digests and31488real parameters per arm independently match.

Performed a bounded one-thread CPU saved-artifact audit (~7.2s, no model forward/training/GPU): all four initial/final probability/residual shapes, finite values and normalization pass; worst saved probability-sum error1.78814e-7, below fixed1e-5. Recomputed every saved initial/final observed-label NLL and feature MSE at the frozen tolerances and independently reconstructed all per-trajectory means and split means in analysis.json. Candidate terminal distributions normalize and recorded cost ranks are consistent. Independently checked finite reported final-gradient norms; no entire parameter tensor has zero norm. Runtime repeat/last-action-prefix, filtering likelihood, optimizer-loop gradients and host-freeze assertions were inspected in hashed code/logs and the passed report, not independently rerun. Cached host/input hashes are unchanged.

## Observed outcomes — descriptive only

| Seed | PSC validation NLL | TT validation NLL | PSC−TT NLL | PSC feature MSE | TT feature MSE | PSC/TT training seconds |
|---|---:|---:|---:|---:|---:|---:|
|17|1.864869|2.576445|−0.711576|0.01236146|0.01234389|10.6489 /4.1581|
|29|2.023756|2.522295|−0.498539|0.01243343|0.01228723|7.9271 /4.4363|

These means average three windows within each of four same-layout validation trajectories. PSC has lower mean bin NLL in both seeds, but it is **worse on trajectory772 in both seeds**: PSC−TT+0.009269/+0.651237. Per-trajectory NLL differences span[−1.434546,+0.009269] for17 and[−1.673944,+0.651237] for29. Neither aggregate ranking nor two initializations establishes independent-scene generalization or a statistical effect.

TT has lower mean feature MSE in both seeds. Both arms' feature MSE is below the untouched-host diagnostic0.01327119; a learned broadcast residual can explain that without better recurrent dynamics. PSC's lower categorical loss therefore does not transfer to a feature-error advantage over TT. TT's training was faster in this implementation; fixed PSC-first ordering, software warmup and shared-data memory prevent a controlled hardware frontier claim. Timed evaluation includes scoring/transfer work; candidate time excludes host inference.

All four augmented candidate rankings are[recorded,time-reversed,zero,negative]. A separately labeled **posthoc descriptive cache-only** calculation, independently recomputed here without model execution, gives the identical untouched-host feature-cost ranking: costs0.02047796,0.53633189,0.66849303,0.03794720 in stored candidate order. This example demonstrates no changed action selection and no closed-loop planning benefit. It is not a new endpoint or acceptance rule.

The builder's additional descriptive floor audit reports0/1152 saved initial/final observed-label probabilities at/below1e-8, minimum0.00382344. Thus floor clipping does not explain these saved evaluation scores. This does not cover every optimization step, all hypothetical outcomes, population calibration or global propriety of the floored objective. The frozen comparison and pass gates remain unchanged.

## What advances the core objective, and what does not

**Established:** the approved original host baseline works; exact common input/action alignment is cached; both tiny auxiliary families train with finite gradients, preserve normalized three-step predictions, expose a separate normalized evidence update and shared readout/candidate-score interface, and produce recoverable audited artifacts. This resolves genuine implementation dependencies for a future recurrent core.

**Not established:** a trained quantum-inspired latent-core replacement, meaningful multi-future uncertainty, phase/mixedness advantage, generalization, calibration, simulation/planning success, asymptotic efficiency or superiority. The frozen host transition is still the predictor, raw position supplies privileged coordinate information, all data share one layout, and the TT's4x4 static distribution is not rank-bottlenecked at bond8.

Classical mechanisms remain plausible. PSC begins near identity through exp(0.05*(G−G†)); TT composes two dense softmax stochastic matrices, generally with stronger initial mixing. That differs in memory retention and optimization, even when raw initial weights and parameter totals match. Local PSC unitaries preserve spectrum while TT transitions can dissipate. Final PSC gradients have264 exactly-zero entries (256 transition weight+8bias), consistent with real generator diagonal directions annihilated by G−G†; TT has0 coordinatewise zeros. This is not an estimate of effective dimension or proof of mechanism. No dephasing/real/memory-matched control was run, so attribution to coherence is unsupported.

## One prioritized prospective next hypothesis — not executed/approved

**Hypothesis:** a standalone action-conditioned purified core can maintain a finite, trainable H3 feature/proprio rollout after completely removing the host transition, with performance interpreted against a classical core whose initial memory retention and decoder/information are matched.

**Classical explanation/falsifier:** current bin-NLL differences may be memory-preserving initialization or generic bridge/readout optimization. A memory-matched nonnegative-TT or recurrent classical control closing a later gap would defeat a quantum-mechanism interpretation; any inference dependency on host predictions, failed invariants or future-observation leakage would fail the replacement engineering claim itself.

**Smallest fair preparation/comparison:** first implement/test the host-free graph and shared decoder, with the same frozen encoder/history/actions; paired purified and memory-matched classical cores at one fixed capacity before any broad sweep. Do not reuse this pilot's four validation trajectories as an untouched scientific test. A scientific claim would additionally need a credible recurrent control, ambiguity/data audit and its own precision design.

**Cost and approval status:** proposed first correctness/profile ceiling only:1CPU×3min=0.05CPUh plus1H100+2CPU×15min=0.25GPUh/0.5CPUh; total0.25GPUh/0.55CPUh, including that profile allowance. This is a proposed resource cap, not measured replacement training throughput or a complete-study estimate. Actual training cost remains unknown until the new graph/compression/decoder is profiled. It is outside this completed auxiliary pilot and needs a separately concrete user approval before submission; no balance spending or launch follows from this review.

## Handoff

Finalize concise STATUS/findings/result report with this bounded completion, all negative/mixed findings, exact remaining budget and no active recorded jobs. Preserve source/result/protocol versions. No further reviewer cadence is needed with no queued/running job; next review is on a materially new authorized package/result. Monitoring ends with this session unless a real session remains active; no background service exists.

## Evidence SHA256

- `runs/aux_train_20261020T022537Z_5588e83b/manifest.json`: `17ec607ec76d8ae5aef53f2f58d7e9ed7beedb09309ac58e92c186f9a5002beb`
- `runs/aux_train_20261020T022537Z_5588e83b/artifacts/report.json`: `734a329f16cc6cde6e53d24845c269a41a6ac68cb07a8412a574fe5044168298`
- `runs/aux_train_20261020T022537Z_5588e83b/artifact_archive.json`: `c389b13aa56f911d07aac05bfbf85d4bd55ea4a3bfdfbaa16e90128bc5e53278`
- `runs/aux_train_20261020T022537Z_5588e83b/postrun_verification.json`: `60a8f94f19b69d3c4ea28da84ffb2a7e129089c0a1bcb370b8809ca0c36f4d07`
- `runs/aux_train_20261020T022537Z_5588e83b/analysis.json`: `1ccc22b1d44245ffc4a7e2db855422be2e2836dfa6a7b4e1adab0049382cf5a8`
- `runs/aux_train_20261020T022537Z_5588e83b/accounting_20261020T023337996715Z.json`: `5fe40fe09c14f717818a908bacb988fabb013e56d3b2953ed413c84603bb2dd8`
- `runs/aux_train_20261020T022537Z_5588e83b/slurm.out`: `bde3e81165ecbb12ace6d1a1d59a386190fe721671a1c94c5fbdc15fa6d1a243`
- `runs/aux_train_20261020T022537Z_5588e83b/descriptive_floor_audit.json`: `04c9e1a46001125c1c16f2547cd5aff8b6616a1f5473b48ddf800f3891b10a80`
- `runs/aux_train_20261020T022537Z_5588e83b/descriptive_host_candidate_audit.json`: `1783646a980e5abd297fe7060715c48daf61abc605915e5af899329cd52fa330`
- `pilot_budget.json`: `bea5baf93237311ee7130010d44fb7d52f1d7ff674b61f71aca49e2e873432af`
