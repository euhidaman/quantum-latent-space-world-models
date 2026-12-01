# Main-track failure diagnostic v1 — prospective

This is ONE bounded diagnostic programme, not a paper-scale campaign or renewed old pilot.
Prior result: both learned cores lose persistence. No quantum-mechanism benefit established.
Goal: locate shared reconstruction/optimization confounds and establish a competent action-conditioned reference before further core development.

## Frozen hypotheses and ladder

A. Audit all six existing recorded-action checkpoints: H0 decode(initial_state) against initial targets, and H1/H2/H3 future metrics. For each feature/proprio tensor decompose total error as reconstruction error plus displacement error plus their cross term:
e0=decode(s0)-z0, ed=(prediction-decode(s0))-(target-z0), E||e0+ed||²=E||e0||²+E||ed||²+2E<e0,ed>.
Neither term by itself establishes causal dominance. Inspect existing hashes and saved predictions; no refitting.

B. H0 reconstruction only: original orthogonal shared bridge/readout/decoder, transition bypassed, episode0 starts0/15/30, seeds17/29, exactly2000 Adam updates(.001), batch3, featureMSE+.1proprioMSE, clip1. Gate: each endpoint MSE <=.01 times its own initial-target mean square (positive floor1e-12), both seeds. This is a numerical feasibility threshold, not a capacity theorem. Failure after finite training is inconclusive about representability.

C. Classical competence ladder, same PatchGRU32 weights/inputs/history/heads/optimizer:
absolute output; initial-feature/proprio residual output; same residual with internally constant normalized physical-zero actions in training AND evaluation.
All heads initially zero, so absolute starts at zero and residual at persistence. These changes isolate output skip parameterization and action access separately. They do not isolate spatial preservation against the old core. Every arm encodes all256 patches into256x32 recurrent state values; residual arms additionally use the immutable256x384 initial features and2 proprio values in output. Absolute arm uses initial features through its initial hidden state only; merely retaining an unused initial tensor is not functional memory matching. Report parameters and actual state bytes. This reference is NOT memory-matched to the128-real-scalar old cores.

Tiny fit: same episode0 three windows, seeds17/29,1000 updates per arm, B3. No evaluation-driven early stop or hyperparameter change. Gate for each recorded residual seed: at BOTH H1 and H3, feature and proprio MSE <=.1 times corresponding nonzero persistence MSE. Absolute and blind are controls, not selected out if worse.

Development fit: fresh initialization, all36 training windows from12 trajectories, same3 arms/seeds,500 updates,B3, fixed train-only shuffled streams (seed20000+seed), loss/optimizer above. Fixed final checkpoint evaluated on12 previously reused validation windows from4 trajectories; relabel these DEVELOPMENT, not untouched test.
Gate: recorded residual beats persistence by >=10% mean feature MSE at BOTH H1 and H3, proprio no worse at BOTH horizons, for both seeds. Action-information support requires lower feature AND proprio trajectory-mean MSE than trained blind at BOTH H1 and H3 for both seeds. These are engineering gates, not significance tests. Report all per-trajectory paired effects and raw values; four trajectories are four independent evaluation units at most, not24.

No new purified fit: fixing a shared reference does not establish the quantum-inspired mechanism. If competence fails, stop scaling and report the most supported failure boundary. If it passes, next core/benchmark training still needs separately costed user approval.

Frozen supporting evaluator: evaluate_gates.py distinguishes execution success from allfour numerical gates. A zero future persistence denominator yields an undefined ratio and fails the affected gate; report it, never substitute a favorable denominator. Means weight trajectories equally (threewindows each in this frozen manifest). Paired effects retain allfour development trajectories. Old fresh future metrics must agree with accepted original per-trajectory/per-horizon metrics at atol3e-6,rtol1e-5; this is a saved-evidence parity check, not a new scientific threshold.
Memory accounting separates256x32 evolving GRU values,2fixed initialproprio recurrent inputs, and the98306-value output skip in residual arms (proprio storage overlaps; do not double-count it in unique bytes). Fixed positions1024scalars are shared constants. The absolute arm uses the initial image through h0 only.

## Alignment / numerical validity

Only frozen approved cache48rows and selected original states/actions, no new assets or unseen trajectories' outcomes. Verify cache/member/source hashes, all starts/splits, target offsets5/10/15, exact five consecutive2D action grouping, published normalization, adjacent cached feature identity, whitelist/poison boundary.
H1=5 raw actions/frames; H3=15. No future observation or host predictor input.
Exact SAME complex operator realified as [[ReU,-ImU],[ImU,ReU]], forward/readout/gradient agreement float64 <=1e-9 (forward1e-10); generic SO32 comparator is not this oracle.
CPU nonzero-head causal-prefix/blind-action/finite-gradient/paired-init checks precede GPU. GPU deterministic, TF32off; fixed final repeat/prefix/strict reload, nonfinite checks, full loss curves. Fixed post-fit physical-zero and reversed15-elementary-action sensitivity is descriptive against factual targets, NOT a counterfactual accuracy test.
H0 identity/persistence reconstructs its input with zero error; H0 gate uses target energy, not a zero persistence denominator.

## Iterations, resources and stopping

One CPU correctness job:1CPU,8GiB,2min (0GPUh/.033334CPUcoreh).
One GPU job:1fullH100,2CPUs,16GiB,6min (.10GPUh/.20CPUcoreh).
13000 optimizer updates total:2x2000 H0,6x1000 tiny,6x500 development.
Runtime projection: previous3000 dense-core updates plus audit/saving took~78programseconds; patchGRU per-patch work differs. Budget roughly260s execution plus100s import/audit/saving uncertainty; six minutes is a fixed upper bound, not a throughput observation.
All allocations/failures charged to maintrack_diagnostic_v1 cap.50GPUh/1.50CPUcoreh within original4/12. No automatic retry. At mostone diagnosed correctness retry after independent acceptance and fresh full reservation; no retry to improve scores.
One active job, approved accounts/base partitions with approved automatic matching backfill; scheduler eligibility/test-only and durable reservation before each single submission. Timeouts/failures preserved. No new test/model/data downloads.
Quota checked2026-10-20: own scratch4093MiB/1024GiB and181/1000Kfiles. Expected new tensor artifacts<2GiB. Code/compactJSONhome; large tensors scratch. Preserve originals.
