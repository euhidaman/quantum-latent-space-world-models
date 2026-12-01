# Independent metadata-result and auxiliary correctness submission review

UTC: 2026-10-19T16:43:22.094984+00:00
**Verdict: ACCEPT** metadata-audit result within its limited scope, and **ACCEPT** exact CPU-only correctness package below for submission through existing preflight/reservation checks. This is not a claim the seven tests have passed; execution is pending. No real-data training package is accepted here.

## Metadata result and prospective scope amendment

Job24586967 reports1920 episodes, one geometry [wall32,door30],1920 unique state/action hashes and ZIP image CRCs, finite raw states4.00004148..59.99997711. I checked row counts, geometry uniqueness and state/action hash uniqueness from the saved report. Four member hashes match the earlier baseline evidence. The recorded scheduler receipt reports COMPLETED,exit0:0,20s,1CPU,noGPU on approved account/partition; I inspected the receipt, not a separate live scheduler query. CPU cost0.0055555556 core-hours is reconciled. Remaining budget is11.7172222222 CPU core-hours/3.9872222222 GPU-hours, no reservations at review.

There cannot be an independent geometry split from this archive. A prospective **StageC1 within-layout engineering** amendment with12 training and4 validation whole trajectories, no final test and no cross-scene/generalization/statistical claim is a reasonable narrowing of the already approved small Wall engineering pilot. It needs no new user scientific decision provided these limits are explicit before feature extraction/model scores. It is not evidence of independent scene families. Freeze deterministic selection, whole-trajectory membership, duplicate and near-trajectory audit rule, bin/horizon definitions and all selected-episode exclusions from future untouched evaluation before training. Never relabel this as a StageD evaluation or independent-scenario estimate. Image CRCs alone do not prove semantic independence.

## Correctness package inspection

Run `aux_correctness_20261019T164149Z_fe7ca158`;1CPU/8GiB/180s (0.05 CPU core-hours),0GPU, approved rrg-lajoiepy_cpu/cpubase_bycore_b1. First tiny learned complex-gradient/reference suite makes the bounded three-minute allowance reasonable. All manifest hashes verified; job imports its isolated snapshot and performs no dataset read, host inference, new asset download or real-data training. The in-test single tiny SGD step is a correctness check, not a training campaign.

The seven tests inspect fixed bins/bounds; matched raw real parameter counts, nonzero finite gradients per parameter tensor and one descent step; LPS probabilities/unitaries against a16-state density oracle; TT stochastic dynamics and both-arm Bayes conditioning against dense formulas; global-phase invariance and one transition-weight finite difference; three-step normalization/last-action causality; in-memory state_dict identity; and candidate-cost formula. These are meaningful small tests of this new implementation. One finite-difference coordinate does not certify all gradients, state_dict identity does not validate optimizer/RNG continuation, and a matching candidate formula does not establish planning performance. Runtime results must be reviewed before integration.

## Architecture implications and required reporting

The code is a two-coordinate auxiliary filter. It retains a frozen host prediction and adds a shared broadcast feature residual; it is **not a latent-core replacement**. Mixed PSC cores have chi2/kappa2 and64 real initialization outputs; nonnegative TT has chi8 with64 outputs. Both share bridge/readout architectures and64 transition outputs. Raw real parameter counts can therefore match, but effective degrees of freedom, representational capacity and measured computation do not follow from equality.

PSC evolution uses two local action/context-conditioned unitary matrices, a special valid CPTP map. It preserves density eigenvalues before measurement and cannot create new cross-coordinate interaction; conditioning is a normalized product likelihood. TT composes two local stochastic matrices and can dissipate information. The differing transition classes, generator gauge/null directions and extra bridge/readout are classical explanations for any difference. Do not attribute a pilot difference to phase, mixedness, tensor-network efficiency, or a quantum advantage. The bounded16-outcome pair contraction is appropriate for this fixture, not a demonstrated scalable multi-slot learner.

No unresolved blocker in these CPU correctness checks. The full prospective StageC1 protocol, frozen data manifest, matching controls, host freeze/no-future-image gates, run configuration and cost still require independent review before training.

## One prioritized next hypothesis / cadence

Retain the existing hypothesis: both same-input PSC and TT auxiliary models can perform valid learnable action/observation/readout plumbing. Classical explanation: ordinary supervised coordinate prediction or residual bridge capacity. Falsifier: normalization/gradient failure, dense-oracle mismatch, action-causality failure or leaked/mismatched information. Smallest fair next comparison remains fixed-capacity/two-seed paired engineering, with cost measured and approved within the current envelope; replacement training remains unauthorized. This report approves only the0.05 CPU-core-hour correctness request, conditional ordinary budget reservation and scheduler preflight.

Next review: immediately on correctness results and before a frozen-data preparation or training submission; parent-triggered within30min during substantive queued/running changes. No autonomous wakes or repeated unchanged reviews.

## Exact SHA256 tuple

- `runs/aux_correctness_20261019T164149Z_fe7ca158/manifest.json`: `e328278ce2010564fbbe70fce840fbd3abfc2bdb3a5f2e21f81dba022d447650`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/job.sh`: `85633a73fa0dacd68246d833e9b8fe32ffbb3a215271530510aeb903c4f63ba0`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/protocol.md`: `dd7ab3bafe71828c1ac730bd164b77c02277fea7b3c91ac210003e7d22d03d80`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/test_auxiliary.py`: `5adbd4b687bf269043d5adb864145b63f4cbcc549407d98e27d78fd08a5b4963`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/snapshot/qiwm_nibi/__init__.py`: `37d5a7650f8321c14f0f40d67d30be18e596426837c73611f771118e3eb8b1da`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/snapshot/qiwm_nibi/auxiliary.py`: `f4da9c3a176558d33078bf5e095e27b90cb0c6efcc7e0900b4f34c243f1e154e`
- `runs/pilot_metadata_20261019T163414Z_aada80ff/data_audit.json`: `afdb2f65d8d7e4c49f2016a7b7314e3d5bc155af5ea5bf4a2bdc78dbe353c75c`
- `pilot_budget.json`: `6bc8973c4cf0b867fc4a310d3b0c468a14b5f77cfba3a8ccae648ccbf88a67bb`
- `runs/pilot_metadata_20261019T163414Z_aada80ff/accounting_20261019T164204288322Z.json`: `f27a91c13bf052ec5d85509405bbc7affd602ee1ebeb23bdba7b919644a50f52`
