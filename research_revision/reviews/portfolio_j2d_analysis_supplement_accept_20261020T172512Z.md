# J2d prospective uncertainty supplement — ACCEPT

UTC: 2026-10-20T17:25:12.075847+00:00

The source diff adds only the declared paired-trajectory descriptive summary and its output field. It leaves the primary difference, practical reduction threshold and all-three-seed criterion unchanged. No numerical results have been inspected for this proposed analysis.

The code first averages the two masks within each seed/episode trajectory, then resamples the12 paired differences as complete units. It does not resample individual masks, origins or horizons as independent. The declared10000 percentile-bootstrap resamples, RNG112099, sample SD(ddof=1), median and negative-difference fraction match ANALYSIS.md. With fixed algorithms and separately generated trajectories, this is a defensible exploratory process-conditional summary.

The interval is not a confidence statement about architecture/hyperparameter selection across the preceding adaptive programme, nor does it cover natural-data generalization or the reliability of the numerical repair. Twelve units and a percentile bootstrap may have poor small-sample coverage. Keeping all12 effects and three seed means visible is therefore important. The prospective document correctly avoids significance or training-selection claims; the acceptance criterion remains independent of whether the interval excludes zero.

No numerical workload was run. This source supplement must be included in the later immutable producer/auditor package; it neither changes the active checks package nor grants dependent submission. Gap-specific means can be reported from the already-specified per-case metrics without treating masks as new units. Next review remains checks result/profile followed by exact producer gate.

## Exact hashes

- `ANALYSIS.md`: `3f6c9372bc71dba2b8acf95eefc22a92196049f3b4307665c0d054eeb81a2de5`
- `audit.py`: `0930186c91fee4065c73177b48e26c740d265cf3764b1cbd5f7caf5bd6a0360c`
