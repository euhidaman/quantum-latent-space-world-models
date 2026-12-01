# F1 audit regeneration delta — REVISE one comparison

UTC:2026-10-20T10:01:08.116895+00:00

Run `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_filter_audit_20261020T100030Z_c664fb49`, manifest `9d03389263fd9a8be698d65eb6faa15628adb1b20453682443c43c7bb249ad20`, all15hashes verified. Audit f734eb234dc5b73908072480e029813c40e81e2b80f0ee842f6c0dd198775eb2. Exactarms/artifacts, seeds/shapes/ranges/mask regeneration, counts, positive gradients/times, initialscore and savedoutcome corrections are present;60sCPU rationale now correct.

Remaining issue: the regeneration loop applies torch.equal to every tensor, including saved floating-point oracle predictions computed on a different CPU node. This introduces an undeclared bit-exact arithmetic criterion before the protocol's1e-9oracle check. Preserve exact equality for sampled actions/outcomes/mask/hidden state; use the existing frozen1e-9oracle tolerance for regenerated oracle values. This is prospective criterion alignment, not relaxation after failure. Independent NumPy oracle1e-9comparison remains. No source model rerun or new scientific protocol needed. New immutable snapshot requested; previous one unsubmitted. No sidecar yet.
