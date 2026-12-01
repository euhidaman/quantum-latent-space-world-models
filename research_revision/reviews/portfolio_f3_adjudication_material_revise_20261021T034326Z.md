# F3 complete-adjudication material review

UTC: 2026-10-21T03:43:26.000691+00:00

**Verdict: REVISE two narrow diagnostic protections before freezing.**

The original exact-basis/full-immediate-batch evaluator is preserved. The diff collects only failed model-array numerical comparisons; all other original invariants remain fail-fast. Final statusfailed and exit1 when scientific_validation_passed is false correctly prevents a diagnostic-completion label from masquerading as numerical acceptance. Independent diagnostic and producer terminal/allocation/hash bindings, including postwork rehash, are present.120s/1CPU/4GiB/90srunner is reasonable; no fitting, tolerance change or automatic retry.

Required before source acceptance:

1. Assert each replay array finite before computing/comparing its error. With collected failures, `NaN > tolerance` is false; it must never be interpreted as passing.
2. Persist and fsync per-array comparison/failure records and checkpoint completion progress during execution. A later fail-fast invariant or timeout otherwise discards the entire local numerical-failure list before work returns, repeating the earlier missing-diagnostic problem. No additional numerical checks or altered criteria are requested.

The complete report can support qualified saved-array aggregate interpretation while explicitly retaining failed cross-precision numerical validation. This does not authorize a new fitting experiment. Next gate: corrected source, then exact immutable package.

## Source hashes

- `PROTOCOL.md`: `886885cd9e7bb1b77941415e53a75af0d146885eaeacfe4f815b82d0e8e43962`
- `adjudicate.py`: `4c88c42ce61c35402f5ee8d44d74f06e65af7bbf33b962b92d35f2c87ae68890`
- `runtime.py`: `14812e497bba2f2bb872ba064ef26c87556815b1f3c48c7148b10b792e1ea63d`
- `build.py`: `0413c5c7a22ad9d87b112fb2926e76c769f26237f0ffa79bdc299ab05faa8f9b`
- `register.py`: `c9280630a11c77b1217480bf24e2d444214a3cc5b60a8de701189d1f61683f10`
