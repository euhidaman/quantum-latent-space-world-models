# Independent final standalone-core correctness/profile result

UTC: 2026-10-20T03:49:45.995507+00:00

Verdict: **ACCEPT — the authorized standalone host-free core correctness/profile execution milestone is complete.** This is not acceptance of a trained predictive baseline, full training campaign, quantum advantage or expanded study. Final readable report/proposal should retain the limits below; no additional model run is needed to close this milestone.

Successful job24634366, run `runs/core_gpu_20261020T033643Z_a1976332`.
Report SHA256 `d8249b90d05f25604c65584c2292446bf887a7f67b7224a51c690b57a82f8fc5`.
Manifest SHA256 `b62467961f0068ee53ab6f3cb1d92b9768257c61322e9d69d16ad958e5b672c4`.

## Independent verification and observed runtime evidence

I independently verified all17immutable package hashes, report/postrun receipt agreement, scratch and archived copies of all4checkpoints, log/update counts, timing-summary arithmetic and ledger charges. A small CPU-only saved-tensor inspection (no model import/forward/backward/optimizer execution) independently checked72482real parameters per arm, report parameter digests, exact equal initial parameter tensors/zero action heads, empty initial optimizer state, final Adamstep13, RNG payload presence, final output shapes/finiteness and normalized nonnegative probabilities. That audit is `reviews/core_profile_saved_tensor_audit_20261020T034837Z.json`, hash-bound in the companion file.

The reviewed immutable runtime code supplies additional asserted evidence: nonzero CPU/GPU agreement, post-update action response, unchanged causal prefixes/repeatability and strict reload with bit-exact outputs. Those checks were executed by the Slurm job, not rerun independently by the reviewer. The earlier accepted CPU gate supplies density/PSD/trace/skew/gradient/memory oracles. Together these distinguish saved-artifact facts, checked runtime assertions and mathematical deductions.

The installed client correction worked on the actual GPU allocation: pinned scontrol reports25.11.9-0pre1, own-allocation query succeeds with empty stderr, configuration/plugin environment unchanged, and full owner/account/route/CPU/H100/memory/node/time/command checks pass before model execution. Terminal accounting records COMPLETED/0:0,39allocation seconds,1fullH100,2CPU,16GiB,1node on the approved base account/partition. Both prior failures are preserved; no failure is relabeled as model success.

## Correctness and profile findings

Exactly13updates per arm occurred:3warmup+10timed, shared alternating rows[0,1]/[2,3], alternating arm order, no missing arm. Exactly5timed forwards per arm were recorded; untimed correctness forwards are additional. The tensor-open record contains only sanitized CPU inputs/references and own checkpoint paths, consistent with inspected host-free code. No host predictor or encoder forward was run.

Nonzero CPU/GPU output max difference is **1.1920929e-7**, below the fixed5e-4absolute/relative comparison. After updates, purified/orthogonal decoded feature action effects are **.000441641/.000215262**, proprio effects **.000439454/.000222716**, probability effects **.00157302/.000815284**; all exceed1e-8. Probability-sum error is at most5.9604645e-8, under1e-5. These establish numerical/action/causal plumbing on the fixture, not usefulness of predicted futures.

Instrumented synchronized step medians are **12.853ms purified /11.963ms orthogonal**; ranges12.783–12.906ms/11.914–12.199ms over10timed steps. Forward medians **4.721ms/4.231ms** over5repetitions. The median step ratio is1.07442, descriptively slower for purified on this one job. No independent replicate, confidence interval or general hardware-performance conclusion follows. Timings include finite-gradient checks, clipping and Adam; frozen encoder and host costs are absent.

Maximum **recorded training-step CUDA allocated peak** is90.056640625MiB across the shared process; recorded step reserved allocator peak96MiB. These are not a measured whole-program peak or total deviceVRAM requirement: profiling resets peaks per update, and later behavior/reload phases are not peak-profiled. Both models and data remain resident. Max incremental peaks36.557MiB/12.596MiB are allocator/order dependent, with the purified first warmup including startup allocations; they do not establish isolated-model memory superiority. Parameter bytes289928each, buffers528384/2101248bytes, and derived recurrent payload512bytes/example are correctly distinguishable from activation/optimizer memory.

Initial hidden action-layer gradients are exactly zero in both arms, as predicted by zero final heads; final hidden-layer norms are positive. Initial transition-head exactzero counts are0. This **does not refute** the derived first-order phase-null directions: per-coordinate magnitudes/Jacobian ranks were not recorded, and floating-point nearzero is not exactzero. Global phase/gauge, initially invisible diagonal generators, differing reachable families and Adam/decoder optimization remain classical explanations. No extra retrospective diagnostic is required or authorized by this review.

Both arms' repeated-batch instrumented loss decreases from6.75827 to about6.2060 during the tiny profile. This is an observed training trace only; the last recorded loss precedes the final optimizer update, and there is no validation evaluation or evidence of a purified-family benefit. Latent16-cell normalization does not supply calibrated coordinate-event semantics, a likelihood or an HQMM observation filter.

## Budget and completion boundary

All4milestone allocations are accounted: CPU correctness27CPU-seconds, failed profile4GPU/8CPU-seconds, failed diagnostic1GPU/2CPU-seconds and completed profile39GPU/78CPU-seconds. Total **.0122222222GPUh/.0319444444CPUh**, including both failures, within the approved.25/.55sub-cap. Core remaining **0.2377777778GPUh/0.5180555556CPUh**; global remaining **3.9355555556GPUh/11.5963888889CPUh**; no reservations. Remaining balance does not authorize the next training comparison.

## One prospective next hypothesis

The useful next question is whether recorded actions improve within-layout validation prediction beyond the same trained static readout, with the matched-memory orthogonal control. Ordinary recurrent dynamics, decoder learning and unequal optimization geometry remain the explanations to test. Failure to beat static readout or inconsistent worsening under predeclared physical-zero/full15x2reverse interventions weakens this hypothesis. Any purified-family effect still needs those classical qualifications.

The existing prospective proposal is two arms x3paired seeds x500updates, no new data or arms. Batch2 median-step arithmetic gives about37.22seconds for3000updates; doubling for batch4 is a **74.45second scenario**, not a measurement or bound. Startup, evaluation, checkpointing and failure allowance need a concrete separately approved job/campaign request. No training submission is authorized by this result review.

Next review: final readable result report and measured cost proposal for consistency, or a genuinely new authorized material package/result. There are no active task jobs; periodic queued/running review cadence ends for this completed profile.
