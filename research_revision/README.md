# Research archive

This directory preserves the source, protocols, reports, and numerical review
records from the QIWM research programme. Start with the public
[research summary](../docs/RESEARCH_STATUS.md) and
[architecture guide](../docs/ARCHITECTURE.md).

The latest recorded disposition is **23 October 2026**: D1 is closed with a
negative competitive result; D2 stopped at resource admission before scientific
fitting. No quantum advantage is established.

## Recommended reading

| Question | Document |
| --- | --- |
| What was the final state? | [STATUS.md](STATUS.md) |
| What did the programme find? | [RESULTS.md](RESULTS.md) |
| Which claims have supporting evidence? | [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md) |
| What happened in the learned-dynamics comparison? | [D1 report](portfolio_v2/local_dynamics/REPORT.md) |
| Why did the hidden-memory comparison stop? | [D2 report](portfolio_v2/multiscale_memory/REPORT.md) |
| What was the visual baseline? | [BASELINE_REPORT.md](BASELINE_REPORT.md) |
| What was the auxiliary-belief intervention? | [PILOT_REPORT.md](PILOT_REPORT.md) |
| How are the representations defined? | [MATHEMATICAL_SPEC.md](MATHEMATICAL_SPEC.md) |
| What was corrected in the interpretation? | [INTERPRETATION_CORRECTION.md](INTERPRETATION_CORRECTION.md) |

## Source layout

- `baseline/`: local adapter and checks for the pinned visual baseline.
- `pilot_v1/`: auxiliary-belief study.
- `core_*_v1/`, `maintrack_*_v1/`, `adaptive_*_v1/`: staged latent-core investigations.
- `portfolio_v1/`, `portfolio_v2/`: later mechanism studies and controls.
- `reviews/`: historical technical review records.
- `literature/`: source notes and bibliography, without downloaded papers.
- `sources/`: selected upstream snapshots with original licenses and hashes.
- `scripts/`: historical resource accounting and scheduler utilities.

## Execution and evidence limits

The default CPU suite lives in `../tests/`. This archive is not installed as part
of the reusable Python package. Historical launchers retain their original
absolute paths, scheduler accounts, asset receipts, and budget dependencies.
Read their source before adapting them; they are not quick-start commands.

Run outputs, checkpoints, environment directories, downloaded papers, duplicate
snapshots, and operational authorization records are omitted from this source
release. References to those artifacts remain historical identifiers, not
available downloads. Earlier proposals and handoffs describe their original
stage and are superseded by the final recorded findings where applicable.

See [release notes](../docs/RELEASE_NOTES.md) for publication edits and checks.
