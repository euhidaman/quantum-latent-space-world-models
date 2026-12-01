# F11 preliminary source review

UTC: 2026-10-20T14:36:12.383035+00:00

Verdict: **REVISE one builder source path before freezing; no other substantive wrapper issue found.** No executable acceptance, and F10 final audit acceptance is still required.

- `PROTOCOL.md` SHA256 `83e5584f20951622fc3ff8b83a25f63fb9a7cda629e28dc56603d0d29c03f4dd`
- `produce.py` SHA256 `d2115e8a57d576f2a026cdc8af7f852c11b3c6a5ba0adfb7216aeb15f9eab76f`
- `audit_em.py` SHA256 `cd94faeaa0df49ec3d25954a73967a215dbef02eadfdf246e4db0b89ac5358f2`
- `build.py` SHA256 `668a2518d62673375b01251a7f8f227ac52d46e39d994fe883b0bbc692d4e304`

The builder's F8 constant currently names portfolio_common_em_produce_20261020T133923Z_0f0e9613. The existing accepted source is **portfolio_classical_em_produce_20261020T133923Z_0f0e9613**. Fix the exact path before copying source dependencies or binding the historical report. Preserve unused drafts; do not fabricate the missing path or substitute a different run.

Inspected the referenced F8 em.py/checks.py and new wrappers. Expected-count code uses len(initial) and operator shape rather than hardcoding9. Wrappers correctly use classical8, (3,4,8,8) operators,8 initial probabilities and at most24 zero-total action/source columns. Saved F10 initial checkpoint model dictionaries reconstruct the same softmax instruments in the original classical model. No25-step state is used. All256 full-output training trajectories,500updates,45second runner, fixed final development scoring and explicit support-failure semantics remain intact.

The audit retains independent row-wise predictions, original Torch interface replay, four saved-state likelihood checks,501 scalar likelihood/posterior-error checks, all13artifact identities, exact seed/path/provenance, normalized nonnegative operators and seedwise/trajectory scores. The added descriptive F8 contrast is prospectively specified, not an acceptance screen; simultaneous n9→n8 and initialization changes preclude initialization-only attribution. The earlier501-state overstatement has been corrected.

This review performed source reading only. Final immutable snapshot review must verify copied helper hashes/transitive imports, corrected source path, exact F10 prerequisite report acceptance, registered protocol/cap, and empty unique output directory. One next step: wait for F10 final acceptance, then review that exact corrected package. No fit or submission is accepted by this preliminary note.
