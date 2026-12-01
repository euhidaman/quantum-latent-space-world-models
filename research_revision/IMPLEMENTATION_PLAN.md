# Implementation plan v0.1 — prospective

**Current authority and status:** [STATUS.md](STATUS.md) and [ACTIVE_CONSTRAINTS.md](ACTIVE_CONSTRAINTS.md) govern execution. The cumulative4 GPU-hour/12 CPU core-hour pilot and exact M1+D1/M2 assets are approved; official public JEPA-WM/dependency source has a narrow pinned HTTPS exception. Earlier research-only/no-GitHub/unapproved wording describes the initial proposal and does not revoke these approvals. Other assets, replacement training, expanded scientific studies and agents/loops remain outside this continuation. See [BASELINE_PROTOCOL.md](BASELINE_PROTOCOL.md) for the immediate milestone and [LATENT_CORE_REPLACEMENT.md](LATENT_CORE_REPLACEMENT.md) for the ultimate architecture.


No code or job is authorized by this document. The existing [two-slot implementation](../src/qiwm_nibi/models.py) is a dense numerical reference; the host interface and scalable path are new work. Implementation must conform to [M1–M6](MATHEMATICAL_SPEC.md) and the frozen [experiment protocol](EXPERIMENT_PROTOCOL.md), after independent review and user authorization of assets and the **whole** pilot budget.

## Module and ownership boundaries

| Module / interface | Input → output | Build and audit requirement |
|---|---|---|
| `trajectory_manifest` | immutable file list, trajectory/scene IDs, timestamps, split IDs, hashes, image/state/action/label schema | Validate action applied between `t` and `t+1`, camera and resolution, units, temporal gaps, missing data, object association and duplicates. Never infer split from frame filenames. |
| `host_adapter` | local checkpoint + config + RGB tensor → frozen patch features; action/history → host rollout | Reproduce official preprocessing and action convention. Versioned, offline-only loader; assert every expected key/shape and no network. Keep untouched host baseline. |
| `slot_targets` | approved state/annotation trajectory → persistent ordered modes and observable events | Define label bins, absent/occluded, ID permutation, action horizon and support on train split only. Record label map hash. Wall uses axis bins solely for engineering. |
| `shared_bridge` | identical feature/action/proprio history → initial latent parameters for each arm | Same information, history window, tuning budget and counted real parameters; log raw-feature probe if frozen features may discard evidence. |
| `belief_dynamics` | belief + action/context → normalized predicted belief | PSC local purification and constrained CPTP or normalized instrument per M2–M4; TT/mixture alternatives receive same inputs. Dense `N≤2` reference verifies contractions and channel constraints. |
| `observation_update` | predicted belief + current feature/evidence → posterior | Outcome definition and normalization explicit. Compare before/after evidence on a held-out fixture and log zero-likelihood handling. |
| `readout` | belief → joint mode distribution, event probability, optional host feature prediction | Valid normalized probabilities and separately priced learned feature head. An unconstrained neural head must not be described as a Born measurement. |
| `planner_adapter` | candidate action sequences + host feature cost + calibrated event cost → ranked actions | Same candidates, horizon, random stream, latency accounting and coefficient selection for all augmented arms. Keep original host planner as a separate reference. |
| `run_registry` | protocol/code/config/data/environment/seed and Slurm IDs → immutable run directory | Atomic create and lock; append job status, failure, resource use, hashes and checkpoints. Never overwrite a completed run. |

Trainable components for the proposed pilot are bridge, finite belief transition/observation update and readout; the host encoder/predictor stay frozen. A host fine-tune or core replacement changes the treatment and requires a new protocol. The existing code may supply invariant tests only; do not retrofit the old two-column CSV as trajectory data.

## Trajectory contract

Each immutable trajectory row needs `trajectory_id`, `scene_id` or related-scene family, ordered frame timestamps, RGB paths/checksums, action timestamps/vector units/frame, and observation availability. Scientific rows additionally need stable slot IDs or a declared permutation-invariant evaluation, local discrete mode labels with an audited mapping, future joint outcome at horizon `K`, event annotation, censoring/occlusion flags and whether each action was executed or merely proposed. Proprioception and camera calibration are optional fields only if the host requires them. Dataset license and provenance belong in the manifest. Splits are by independent trajectory **and** related scene/source, fixed before any training; frame overlap across splits is forbidden. Repeated futures under comparable observed histories/actions must be audited to justify an ambiguity claim.

For Wall, the [card](https://huggingface.co/datasets/facebook/jepa-wms/blob/main/README.md) describes rendered RGB and 2D state/action but archive layout has not been inspected. The [listing](https://huggingface.co/datasets/facebook/jepa-wms/tree/main/wall) flags Pickle object imports; inspect archive structure without unpickling, then audit any required deserializer/code under a separate approval. Adapting it is contingent on separately approved access. A single point agent with wall/door does not supply the multi-object conditional futures needed for H1. The scientific data source and event semantics are unresolved; Stage D cannot be scheduled from this plan alone.

## Asset and environment preflight

Use the user's non-secret `/home/euhid/my_prompts/qiwm_research_env.sh` in **each execution shell and each job script** requiring model/data paths; do not copy, inspect or print the Hugging Face credential. Before any transfer, check `realpath`, ownership, scratch free space and file quota, persistent archive quota, and current cluster transfer policy. Keep code/reports in `/home/euhid/qiwm_nibi/research_revision/`, HF hub/datasets/Xet and Torch caches in the specified owned scratch subdirectories, and other approved payloads under `/scratch/euhid/qiwm_nibi/data/`. No shared software edits. Make a lockfile for Python/PyTorch/CUDA package versions and verify existing installed packages before proposing installation; no dependency install is part of this research phase. Audit upstream source/loader and pin code commit; no `torch.hub`, `from_pretrained`, `load_dataset`, network fallback or `trust_remote_code` in execution paths. Do not assume the 212 MB checkpoint contains the encoder.

Checkpoint inspection must be local-only after approval and integrity verification. Its manifest records repository/file/revision/SHA-256, code commit, license, all dependent asset hashes and preprocessing config. If a missing encoder file or gated dataset is discovered, stop and prepare a new exact approval request. Scratch is volatile: prepare a separate owned persistent archive path/quota and checksum-copy plan before large transfers; no destination is assumed approved merely because it is writable.

## Costed Stage A–C pilot request

These are **estimates/reservation ceilings, not measured runtime or an authorization**. One H100 is assumed for each GPU task; no task requests more than 04:00:00. Every array element counts. CPU amounts are **core-hours**, so a 2-core × 1-hour task costs 2 CPU core-hours. The request includes baseline, feature prep, evaluations and a bounded retry.

| Work package | Requested H100 GPU-hours | Requested CPU core-hours | Deliverable / gate |
|---|---:|---:|---|
| Preflight, manifests, dependency/loader audit | 0 | 2 | hashes, quota/ownership, data contract and no-network check |
| Stage A dense/scalable correctness and tiny gradients | 0 | 3 | invariant and reference agreement report |
| Stage B untouched host load, rollout and timing | 0.5 | 1 | baseline discrepancies and measured use; stop if assets incomplete |
| Stage C feature/label preparation | 0 | 3 | immutable train/val/test split and features; no leakage |
| Stage C paired PSC vs nonnegative TT integration/training | 2.0 | 1 | matched, failure-inclusive engineering runs |
| Stage C evaluation/planner and profiling | 0.5 | 0 | feature/joint/planner metrics and timing |
| Reserved bounded retry or continuation | 1.0 | 2 | one documented failed-job recovery, not extra tuning |
| **Whole pilot ceiling** | **4.0** | **12** | no work beyond ceiling without new user approval |

Before first submission, convert estimates into a numbered job plan with `--time`, GPUs, CPUs, array multiplicity, predicted and worst-case GPU-hours, dependency order and remaining approved total. A submission has at most 8 GPU-hours including arrays and each job at most four hours; the 4-hour **cumulative pilot** is tighter here. Continue a run only from a checkpoint containing model/optimizer/scheduler, RNG states, data sampler position, protocol/config and software hashes. Validate round-trip restart on a tiny fixture. A timeout or OOM is a failure, not evidence of success; no silent reduction of epochs, resolution, arms or seeds. If cost profiling exceeds this ceiling, stop and request a prospectively amended budget/protocol.

Stage D's **provisional** 24 H100 GPU-hours and 48 CPU core-hours in [RESEARCH_PLAN.md](RESEARCH_PLAN.md) are placeholders for later cost planning, not a submission or permission. They must be replaced after data audit and Stage C profiling, divided into ≤8 GPU-hour whole submissions with every job ≤4 hours, and authorized as a total programme before the builder runs them.

## Build order and checkpoints

1. Reviewer checks protocol, equations, source claims and asset/compute approvals before any experimental submission.
2. Builder pins source and dependencies, verifies assets, builds manifests and implements dense reference/invariant tests in short CPU jobs.
3. Builder runs untouched host, records exact deviations, and stops if baseline cannot load or its claimed recipe cannot be matched.
4. Builder adds the common bridge/targets and simplest classical TT joint arm first, then PSC, while reusing the same readout and planner settings.
5. Builder runs Stage C within the approved ceiling, logs all attempts and profiles actual resources. Reviewer rechecks after meaningful code or result changes.
6. Research lead drafts a new Stage D data/protocol/cost amendment only if an independent ambiguous task and fair comparison are feasible.

Login-node checks remain light (about a minute). Long builds/tests use short, costed CPU jobs only after the corresponding pilot authorization. No jobs or model-loading examples were run for this revision.
