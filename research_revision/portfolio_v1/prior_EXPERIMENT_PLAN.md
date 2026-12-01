> PROGRAMME CLOSED: all three adaptive rounds and audits completed. No new submissions; see adaptive_feasibility_v1/PROGRAMME_REPORT.md and NEXT_STAGE_PROPOSAL.md. Earlier current-stage language below is historical.

> CURRENT EXECUTION: head and adaptive rounds1–2 are complete, with competence gates failed. The third/final round is diagnostic-only raw alignment/cache verification (adaptive_round3_v1/PROTOCOL.md), planned0GPU/.10CPUh within a .20CPUh cap. No new world-model training follows in this programme. STATUS.md and pilot_budget.json are current; earlier stage descriptions below are retained history.

> CURRENT AUTHORIZATION UPDATE: the adaptive programme now authorizes the head stage and up to three dependent decision rounds within existing global budget, subject to independent gates. Historical stop/permission wording below is superseded only within that scope. See ACTIVE_CONSTRAINTS.md.

# Experimental programme — 2026-10-20

## Authorized execution now

Only maintrack_diagnostic_v1: global4H100GPUh/12CPUcoreh, nested.50/1.50 inclusive of preparation/failures/retries. No reset. First planned requests CPU2min×1 and GPU6min×1H100×2CPU =.10GPUh/.233333CPUcoreh. Exact executable/protocol/config/manifests and independent gates in maintrack_diagnostic_v1/ and runs/maintrack_*.

Freeze13,000updates/14fits, seeds17/29, existing48rows. H0 reconstruction and future H1(5rawsteps)/H3(15rawsteps) separate. Tiny episode0 is intentionally overfit, not evaluated as generalization. Former validation4trajectories are development and permanently excluded from future untouched evaluation. No future-target/host inputs. All metrics/arms/failures retained. Fixed final checkpoints; no score rescue. Scientific failure is distinct from successful program execution.

See PROTOCOL.md for exact gate denominators, thresholds, loss, optimizer, seeds, resource plan and stop conditions. Independent result review precedes any decision. If competent predictive behaviour cannot be established, stop scaling even if global balance remains.

## Controlled mechanism track A — proposal only

Prerequisite: simple classical reference passes competence and alignment checks; then fix a shared spatial frontend/history/decoder and train-only model-selection procedure.
Arms: low-rank channel/instrument memory; normalized GRU or RSSM with the same observation/action information; constrained stochastic/nonnegative belief when categorical semantics apply; pure-unitary version only as the mechanism ablation. Exact realification is a software oracle, not an additional statistical arm. Nonnegative TT becomes relevant only for a multi-slot joint outcome claim.

Compare parameter count, effective state DOF, **all** persistent memory, bandwidth/step time, peak allocator and total process/device memory if measurable, training FLOPs/time and tuning allocations. Equal parameters alone are insufficient. Identity retention must match initially; any observation updates must use the same symbols/history in controls. Decoder changes are separate factors, shared by all compared mechanisms.

Mechanism setting: prospective occluded visual-control simulator with repeated hidden-state continuations from the same observed history and fixed actions. Define finite joint event outcomes before generation; retain frequencies/oracle probabilities where available. Proper log score requires normalized distribution and fixed support, not arbitrary floors. Train/development/test separated by generating scenario and trajectory, not correlated windows. Masked Wall with privileged instantaneousproprio is not automatically ambiguous; remove or equalize leaking proprio only in an explicitly approved new protocol.

## Published-method track B — proposal only

**Primary target:** goal-conditioned visual PushT under explicitly distinguished official JEPA-WM/DINO-WM planning protocols. It is recognized in these world-model comparisons; this is not a claim to lead all robotics.

**Precise primary metric candidate:** mean episode goal-success indicator returned by the pinned `PushTWrapper.eval_state` at JEPA-WM commit13cf1d9c7e476f53c17714d2e0f1dc239a883ce0: norm of first4 state-coordinate difference<20 and the wrapper's angular difference<π/9. The environment's95%coverage reward is a different metric. Preserve and audit its angle wrapping before freezing executable evaluation; do not silently “fix” it when comparing published numbers.

TrackB must reproduce each published standard configuration (same dataset revision, goals, simulator, history, action interval, evaluation episode budget and checkpoint-selection rule) before claiming numerical comparability. The inspected commit exposes PushT environment code but no PushT evaluation YAML in its tree; the executable configuration is still a **remaining reproducibility dependency**. The paper settings have now been resolved directly from AppendixF/Table10 and G.2 (see BENCHMARK_PROTOCOL_MATRIX.md), not guessed from Wall.

For an explicitly separate **controlled resource track**, prospective common planner: CEM horizon6 grouped actions,300candidates,30iterations,10elites; one executed group then replan, max100groupedsteps; same proposal seeds and visual/proprio goal cost; confirm feasible action interval/simulator before approval. These are proposed controlled settings, not asserted to be published PushT defaults. Any resulting number is labeled controlled-protocol performance until mapped to the standard protocol.

Comparison set at literature cutoff2026-10-20: DINO-WM; optimized JEPA-WM; V-JEPA2-AC/fixed implementation where compatible; LeWM and current ALeWM as efficiency competitors; PLDM for the closest reward-free end-to-end/navigation generalization comparison; persistence and competent simple recurrent predictor. Published-original configurations retain their pretraining/data/encoder costs. No crippled reward-free version of a reward-based agent is called its standard SOTA; PlaNet/Dreamer are appropriate controlled stochastic-model designs or separate reward-protocol comparisons, not interchangeable published scores.

**Absolute task SOTA definition:** higher primary success under the same standard benchmark/protocol and credible uncertainty against the strongest current reproducible competitors, with no hidden extra data/tuning/planning budget. Published, reproduced and locally measured values have separate columns. We have none of the required new PushT measurements.

**Efficiency/low-data definition (distinct claim):** same protocol and pretrainedencoder, fixed traintrajectory count and tuning budget, compare success versus measured end-to-end planner latency/memory/training cost Pareto frontier. Improvement at one constrained operating point is a scoped efficiency result, not general task SOTA.

**Second meaningful setting:** occlusion/history intervention on the same control family with disjoint layouts/object shapes, declared outcome distributions and common planner. This tests the proposed memory/filter mechanism, not a second convenient leaderboard. A visual OGBench manipulation task is a possible later external-validity benchmark, contingent on scope/data/cost approval; not part of this diagnostic.

## Statistical and selection contract

Use at least3trainingseeds for the next feasibility comparison and plan confirmatory seed/episode count from development paired variance and a prespecified practical effect; no promise that3seeds proves superiority. Freeze all tuning decisions and candidate budgets. Final tests are read once after model selection and reviewer acceptance. If test results motivate changes, retire them as development and obtain new protected evaluation rather than reusing them as confirmation.

Use trajectory/scenario-level paired effects, seed variation, and hierarchical/clustered uncertainty; correlated windows cannot increase independent n. Report conditional horizon profiles, failures, total tuning and evaluation compute. Planning claims need actual closed-loop success under fixed information/planner/search resources; feature MSE alone is insufficient.

## Next-stage authorization boundary

Current balance can support bounded diagnostics and small feasibility work only, not a credible multi-benchmark SOTA campaign. After diagnostic results, prepare one concrete next-stage request with fixed arms/seeds/updates, approved local data or separately specified asset request, measured step-cost extrapolation, uncertainty/failure reserve, stopcriteria and full allocation accounting. Do not infer training permission from this document or unused nested/global allowances. Quantified request belongs in NEXT_STAGE_PROPOSAL.md after the result gate.

### Protocol comparability refinement from independent review

[ALeWM v2 Appendix E.2](https://arxiv.org/html/2609.32921v2) uses a new episode-disjoint split and CEM with30elites, horizon/execution5blocks and50rawsteps. These differ from our proposed controlled planner. Active prefix count is not measured wall-clock efficiency. Keep its published numbers in a separate protocol column until a matched reproduction exists.

[PLDM v4 §3.3Eqs1–7](https://arxiv.org/html/2502.14819v4) is a reward-free action-conditioned latent predictor/ensemble with collapse prevention and MPPI planning. Include it in the navigation/generalization comparison; do not assert its navigation score is a published PushT baseline. Its ensemble-disagreement penalty is an especially relevant classical uncertainty/control alternative. This is an inclusion decision, not permission to download or train it.
