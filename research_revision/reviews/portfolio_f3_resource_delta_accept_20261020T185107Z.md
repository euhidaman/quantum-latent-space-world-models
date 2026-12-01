# F3 resource and registration delta — ACCEPT

UTC: 2026-10-20T18:51:07.009086+00:00

This addendum supersedes only the builder/runtime hashes in the185041Z material source acceptance. No numerical execution or exact submission acceptance.

Fit wall time is now min(540,max(120,60 ceil((measured surrogate+30)/60))). The fit guard min(500,wall−30) remains at least the admitted surrogate when that surrogate<=500. This rounds a measured request to minutes with30seconds separation, preserves all9000updates and the original stage/global ceilings, and does not obtain priority by enlarging requests. CPU checks/audit180seconds remain unchanged. Exact post-profile package review must still inspect measured timing and realistic import/setup overhead; the expression alone is not a guarantee.

The registration helper uses the existing shared flock and atomic ledger save, archives prior ledger/registry, declares only checks/fit/audit, and registers .18GPUh/.50CPUh under existing authority. It does not reserve or submit. Its textual ACCEPT check is a bookkeeping convenience, not a security or independent-review gate; coordinator exact sidecars and frozen hash checks remain mandatory before every submission. No spending is authorized by this helper.

The rationale string's150/500/150 wording refers to maximum guards; actual fit guard may be lower as recorded in code/request. No scientific protocol or criterion changed.

Next gate: exact CPU checks package.

- `build.py`: `717fa7b86d29eb81115461ccee84790bf4400bba2465167fc19345aa0a6ed9ac`
- `runtime.py`: `ed26632493f57187c9a4c6a2600dc2ca9a4f30b92b7450cf806685b4af96bb6f`
- `register.py`: `4e74d324f84aaf036730bad676e1aca7f136f224abbc02c865214eafac8fb339`
- `PROTOCOL.md`: `b247a8c367e7d9ec69df3927ce7f945ef98ac447b6b0840e4282793beeb32ae5`
