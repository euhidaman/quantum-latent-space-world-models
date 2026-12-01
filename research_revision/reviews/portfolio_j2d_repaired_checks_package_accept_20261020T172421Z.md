# J2d revision2 correctness/profile exact package — ACCEPT

UTC: 2026-10-20T17:24:21.204903+00:00

Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_predictive_refinement_checks_repaired_20261020T172321Z_02c8e124`

Manifest SHA256: `0587422dfb006318cc9631cd74d5d0bc6ffe0ce24486c2b3a3d194b00e5b73e1`

This accepts one60-second/one-CPU/4-GiB repaired correctness/profile submission, not the later producer or any scientific result. All24 source hashes, prerequisite reports and original failure evidence hashes verified. Resolved owned scratch output is empty. Revised protocol matches the live frozen stage; checks_repaired is uniquely permitted,50CPU seconds remain charged, no active/reserved jobs were found, and the .20CPU-hour ceiling is unchanged.

## Revision inspection

Both numerical implementations compute the full per-case gradient norm before clipping/masking and permanently freeze local updates at<=1e-12. Producer Adam moments are cleared before step; independent explicit moments are cleared before their update is applied. Both assert preserved frozen parameter values and zero moments. Active/frozen masks are per case; global iteration counters advance identically, without a frozen case changing another case's bias correction or clipping. All33 objective evaluations and32 gradients remain computed. The original tolerances remain2e-6 for finite differences,1e-8 replay and1e-10 batch/solo retained density.

The original fixture now records complete initial gradient norms and signed minimum amplitudes. The prospective fixed .01-Gaussian core perturbation verifies nonstationarity for both objectives, finite differences and independent replay, and prevents a vacuous check in which all updates are frozen. Existing original-fixture batch/solo, repeat and refined causal/masked checks remain. Durable JSONL preserves intermediate diagnostics. The full n8/B24/32-step timing fixture measures the revised helpers and both replay/query paths; profile admission remains a distinct result and must be true before producer admission.

Later producer/auditor sources save and compare the32 norm values and first-freeze index for every case/projection. Their presence in this snapshot does not authorize running them; the shell executes only checks_repaired.py. This is a prospectively documented algorithm revision with gauge-dependent threshold, not retroactive validation of the failed algorithm or a convergence certificate.

## Cost and next gate

50seconds already spent +60seconds requested here +300seconds producer +300seconds audit =710CPU seconds, leaving10seconds of worst-case slack under720seconds. This arithmetic permits this check but does not guarantee its45-second runner guard or later workload estimates. Fresh eligibility/test-only/coordinator reservation are required. On any further failure, preserve it, diagnose and reassess cost; no automatic retry follows. On success, reconcile and independently review all checks/profile outputs, then review the exact producer snapshot.

No numerical workload was run by the reviewer. Next review promptly on result/failure, otherwise30minutes after submission if still active.

## Exact material hashes

- `PROTOCOL.md`: `5ceafaa09ca9ca83e9a54334e8b1e639c5c4bffab0de5f981605e9d4ceca585d`
- `checks.py`: `498fe46937f6ca5b4a8d26294eb4561f58fa7a1f9d08d60d363c77d43d643483`
- `checks_repaired.py`: `71f2f07599421d1ad0958b5389ba0ee8fa56fd456c3ca43d985f3579c8011dc0`
- `refine.py`: `398d494ded7add4af3fca6a064f6659131d344cc3a625889d5afde7f59534b50`
- `replay.py`: `59ed1b5e38055627081771f7af9f827a08ed8cf589525b8bfd4feed1740bd74e`
- `io_guard.py`: `ba3bce7d9b91c997cfb630b16117c964531612a19a77776889eeaa65a7bfde25`
- `job.sh`: `7b62004fbc857776c7b134c374bfb94a8edca4532f6fc2e27f15fc973488f2c4`
- `produce.py`: `b5a7d51aaf764a83ae65f1f272a2b7052c00117a1dbe1e6554b9179c7dee4ea7`
- `audit.py`: `02e5f8ffc7e5b1805a0e156c69ca0044f8c153d16976df16449b4ea93f2c9d50`
