# F9 independent audit submission review

UTC: 2026-10-20T14:13:51.316578+00:00

Verdict: **ACCEPT** for this exact dependent audit, subject to fresh scheduler eligibility/preflight and atomic budget reservation. This is not final scientific acceptance.

## Exact scope

- Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_objective_audit_20261020T140331Z_1146313e`
- Manifest SHA256: `42aa4d47f674335d5de214630a2523765c2f04830dc32c2426d4f83b8281b921`
- Audit source SHA256: `a9fcc9dd30365d00095fc284ad5bc95229b41d426a9adaa5a5046a2196762af6`
- Protocol SHA256: `0a838a704751d19c168de6786f37cfed5fd504e7d85d88f1b77fb05a9521c87e`
- One CPU, 8 GiB, 60 seconds; 0 GPU, 0.016666667 CPU-hours. Fits the existing F9 0.10 CPU-hour inclusive cap after producer job 24665392 used 131 CPU seconds. No fitting or new data.

## Evidence and gates

Directly inspected the executable audit and manifest; all 20 pinned source files, 12 references and four target receipt hashes match. The audit code is unchanged from the producer snapshot frozen before results. It binds the target manifest, allocation, terminal own-job CPU accounting and report, validates the exact 19 artifact identities/hashes, all six mode/seed combinations, original initial weights and 2,000 paired minibatches, optimizer recovery states, independent oracle and NumPy metric reductions. Final checkpoint replay, missing-label/prefix causality, memory probes, both training-history NLLs, parity decomposition and the prospective historical CPU/GPU flag are retained. Transitive helper imports are present; imported training modules have guarded entry points.

Producer job 24665392 is recorded COMPLETED/0:0 on the approved CPU route with one CPU, 8 GiB, no GPU and 131 allocated seconds. Its report `c09174192d46da6c32c32f584f9ad7a6897370608e5a9ba03586ee24c281ffd3` records all six fits complete and full-history KL worse in each paired seed. Those results remain provisional pending this independent audit. No learning rerun or threshold adjustment is accepted here.

## Limits and next action

This reviewer inspected code, hashes and receipts; no tensor inference or numerical workload was rerun. The scheduled audit performs saved-tensor verification. Accepting evidence of a negative result will not establish EM necessity, an isolated optimizer cause, or quantum benefit. Next review is due promptly on audit completion/failure, or 30 minutes after submission if it remains active. No additional experiment recommendation is made before the result gate.
