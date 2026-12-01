# Independent feature-cache result review

UTC: 2026-10-20T02:25:28.878724+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: ACCEPT** feature preparation job24587768 and the exact saved cache as the prerequisite for the already approved StageC1 auxiliary pilot. This is not acceptance of a future training snapshot or a scientific/core result.

## Independently verified evidence

Queried only recorded job24587768 via supported StdEnv: sacct reported COMPLETED95s,exit0:0,euhid,rrg-lajoiepy_gpu,gpubase_bygpu_b1,AllocTRES cpu2,gres/gpu:h100=1,totalgpu1,mem16G,node1. The archived accounting receipt agrees. Ledger now charges0.0527777778 CPU core-hours and0.0263888889GPU-hours for this job; cumulative0.3455555556CPUh/0.0391666667GPUh, zero reservations, remaining11.6544444444CPUh/3.9608333333GPUh. The previously held job was released/executed once; no duplicate was required.

Read the passed runtime report and full episode-completion log. Independently rehashed all123 pinned source files/manifests, every immutable run-manifest entry and the136,923,579-byte cache (below250MiB). Cache SHA256 `5152a7fb9aa61e283824d62afc9fdeaca6df8030d694f0fb6ebd8a0d00d6e0b4`; report SHA256 `9ea6630ea35a212baf854e2b262aa95e28b00d2616853751d8952a09edbd157e`.

Performed a bounded one-thread CPU saved-tensor check (about10s; no inference, GPU, images, training or downloads):48rows match frozen episode/window order,36training/12validation, every saved tensor finite, exact target-state offsets and official-normalized proprio/action grouping, shared boundary feature equality, four action candidate variants and recorded-candidate host agreement within the predeclared5e-4 tolerance. Independently read the two hash-verified small states/actions members and recomputed all48 cross-split full-trajectory RMS pairs exactly. Minimum state RMS3.6096220 and minimum action RMS0.7368600; no pair triggers the fixed both-below1/.1 guard. These are duplicate-screen results, not evidence of independent scene layouts.

Builder's previously accepted verifier also passed; its exact full shape/context/goal checks complement the independently recomputed subset above. Runtime assertions report zero missing/unexpected encoder/predictor/proprio keys,223-key bit-exact conversion, image float32/range/shape checks for all16 payloads, unchanged host digest18950aa8a1aa83f822583e6f0450b38f4948c14ae4517bdd368a8a8d7d42633e,160 encodings/48rollouts plus candidates. Host forward/loading/freezing were not rerun independently; they are supported by inspected immutable runtime/source and the accepted baseline. Harness68.2167s,peakCUDA415719424bytes are observed implementation measurements, not a model speed benchmark.

## Allowed next step and limits

The common-input cache dependency is resolved. Review the exact executable training snapshot with this hash, passed feature/correctness gates, unchanged prospective protocol/config/data and full requested resources before submission; then fresh scheduler preflight/reservation and concurrency check apply. No new user budget approval is required within the existing scope. Do not rerun feature preparation unnecessarily.

The single prioritized hypothesis remains valid learnable same-input PSC/TT auxiliary action/filter/readout plumbing. Ordinary supervised coordinate/action prediction, transition class and residual capacity remain classical explanations for effects; leakage, invalid distributions or mismatched information falsify validity. The tiny same-layout validation is not an independent-scene scientific test. Frozen host transitions remain present: this does not establish a quantum-inspired latent-core replacement, calibrated uncertainty, planning success, advantage or scale-up.

Next review: exact training package before submission, then promptly on results/material state change; otherwise cadence checkpoint by **2026-10-20 02:55:28 UTC** if a job queues/runs. Parent coordinates session monitoring; no autonomous reviewer service.

## Other evidence SHA256

- `/home/euhid/qiwm_nibi/research_revision/runs/aux_features_20261019T164918Z_47d4347f/manifest.json`: `9f8f73dfd0d9858e2f0a6204e653868fdeb06a2bff892e64daf9d0079137482d`
- `/home/euhid/qiwm_nibi/research_revision/runs/aux_features_20261019T164918Z_47d4347f/feature_verification.json`: `c28e4c2e36232d65757a143b13025e3006b84106e34e5963e3dc8540518b61f6`
- `/home/euhid/qiwm_nibi/research_revision/runs/aux_features_20261019T164918Z_47d4347f/accounting_20261020T022359602915Z.json`: `0b1e938703cf34acb19c21bb4cff35981e8c130766e59e1afd4e176e50d4ea63`
- `/home/euhid/qiwm_nibi/research_revision/runs/aux_features_20261019T164918Z_47d4347f/slurm.out`: `4639783f4e2fa69901465c60c05ea67f984a38d4cd3e464aa1f1281e63bbf85b`
- `/home/euhid/qiwm_nibi/research_revision/pilot_budget.json`: `9302b18a94f4454469cc5a7b0e154a5d323aae56b7997088571d5eec722ed4cb`
- `/scratch/euhid/qiwm_nibi/runs/aux_features_20261019T164918Z_47d4347f/report.json`: `9ea6630ea35a212baf854e2b262aa95e28b00d2616853751d8952a09edbd157e`
