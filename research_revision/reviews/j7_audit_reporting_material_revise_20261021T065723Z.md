# REVISE — small reporting metadata/aggregation correction before audit freeze

The reporting diff leaves independent replay functions and primary reductions/bootstrap unchanged and reads each case only after audit_case. The narrowly hash-bound audit-only builder exception is appropriate; producer remains immutable. Numerical extraction keys for rounding.bound, omitted_mass and retained state bytes match the existing records.

Before freeze, preserve the full operation context rather than phase alone: history t and forecast origin/plan/h, plus stable input/post state identifiers. Keep readout origin/plan/h alongside its seconds, rather than an unlabeled flat list. Split descriptive timing summaries by action versus observed sensor and history versus forecast, with explicit event denominators; retain any pooled summary only as clearly pooled context. Separate the internal op.seconds timing from outer worktimes if both are reported; never add overlapping timers.

When filtering None values in stats, include missing/unavailable counts and case/arm failure counts, not only available count. Name history and forecast-state byte distributions separately and document repeated state-use weighting. These corrections support traceable diagnosis without changing numerical verification, fitting any model, rereading NPZ or changing the scientific criterion. All complete producer cases can still be summarized, but generic failure handling must not silently produce favorable complete-case results.

The prerequisite producer readiness remains ACCEPT in j7_producer_readiness_and_audit_summary_20261021T065647Z. This reporting REVISE is not a rejection of its execution or scientific result; full result acceptance still awaits audit. No job or computation was performed.

## Reviewed hashes

- `audit.py`: `c01b729eaacfa0d53080fa28cdf6272fd1255c50447e718a53065d364acee679`
- `build.py`: `87cf5a297741ed3998eaef0073e133b2947d5113ac9e6aef38e88c1b43971af4`
- `resource_plan.json`: `f95ff24c7bbdd71cbb72ed021aeea43aee7c8eeeca44484c46402db9c86bbfb8`
- `AUDIT_SUMMARY_PLAN.md`: `1793ca8916d7109aca8deae229a36f7c4ba25d6a425547ba973ee006299637c3`
