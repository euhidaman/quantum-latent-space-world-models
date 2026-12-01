# Offline reference Wall baseline

`offline_wall.py` verifies pinned source/approved weight hashes, reverses the official HF DINO conversion exactly, constructs the original encoder and official Wall wrapper, and confines checkpoint/hub callbacks to local assets. It does not alter upstream neural/rollout code. `check_wall.py` implements the fixed CPU/GPU gates in ../BASELINE_PROTOCOL.md and records failures as well as successful outputs.

## Current execution

CPU gate passed in job24567737. GPU gate job24567810 is already queued. **Do not submit a duplicate.** Immutable code/config copies, scheduler estimates, one-shot submission receipts and accounting are under ../runs/. Live budget is ../pilot_budget.json. No model/data download is needed.

Read ../BASELINE_REPORT.md for evidence and limitations. Inspect only this recorded job with `squeue -j 24567810` / `sacct -j 24567810`; after completion use ../scripts/reconcile_pilot.py, verify the unique scratch report and outputs, and archive compact evidence under its existing owned run directory without overwriting files. The GPU harness is finite; there is no watcher or retry loop.

## Reproducibility

The successful CPU run's `job.sh` records modules, project environment, nonsecret asset environment source, offline flags, thread limits and owned cache paths. Its outputs/report have SHA256-verified durable copies beside the code snapshot. The GPU job uses the same environment/config/seed and the CPU output as an oracle. Run scripts perform computation and must execute within a Slurm allocation, not on login nodes. Submission helpers enforce fixed approved accounts/partitions/resources, source snapshot integrity, concurrency, cumulative reservation and fresh test-only estimates. An absent accounting record is not zero usage.

The environment setup preserves all existing work. Python3.11 is a recorded deviation from the original declared Python3.10 range. The exact CPU test results validate this runtime only within the stated engineering scope. Source manifests identify licenses and per-file hashes; installed wheel hashes, versions and licenses are in the setup run.
