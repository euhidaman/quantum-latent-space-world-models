# Independent metadata-audit submission review

UTC: 2026-10-19T16:35:04.913150+00:00
**Verdict: ACCEPT** for this exact metadata-only CPU package, subject to the usual fresh eligibility/test-only preflight, budget reservation and concurrency check. This does not accept auxiliary.py, any training package, a selected split, or a replacement model.

Run: `pilot_metadata_20261019T163414Z_aada80ff`. Requested1CPU,8GiB,120s =0.0333333333 CPU core-hours,0GPU; approved rrg-lajoiepy_cpu/cpubase_bycore_b1. Current reconciled remaining11.7227777778 CPU core-hours and3.9872222222 GPU-hours covers the request. Prior13s bounded audit supports the two-minute allowance. I verified every manifest hash and resolved owner/path; submission helper checks fixed requirements, hashes and `--chdir` before submission.

## Evidence and limitations

Inspected all code/protocol/job files: only four already-approved archive tensor members (states/actions/wall/door), each below32MiB, are deserialized on CPU with `weights_only=True`; finite values and constant per-trajectory geometry are checked. Image payloads are not read: ZIP metadata supplies names, expanded sizes and CRC. No inference, optimizer, scores or download path exists. Writes are the unique run output and declared logs/receipts under project paths. Source environment initialization follows the supported project environment. The archive hash field is provenance from the verified download receipt plus current ownership/size checks; it is **not a fresh full-archive rehash**. CRC uniqueness is only an audit signal, not a cryptographic or semantic near-duplicate guarantee. The report currently does not emit full tensor shapes despite the protocol phrase “report finite shapes”; explicitly document actual dimensions when freezing the subsequent data manifest. This omission does not block a bounded exploratory metadata audit.

## Relation to the core objective / next gate

This establishes available data geometry and split prerequisites. It contains no learned quantum-inspired core and cannot establish its benefits. Before training, freeze scene-family grouping and near-scene rule, exact episodes/windows/targets and approved member hashes, then review the complete code/protocol/config tuple. Raw metadata exploration before fixed model scores is permitted; it must not become a hidden model-selection pass on test outcomes.

One prioritized next hypothesis remains the previous engineering hypothesis: both matched PSC and TT auxiliary filters can execute valid learned action/observation/readout plumbing. Ordinary supervised prediction and additional bridge capacity are classical explanations for any gains; invariant failure, input mismatch or future-label leakage falsifies validity. Smallest fair comparison is the proposed one-capacity/two-seed paired pilot; exact training cost remains to be reviewed within existing approval. No new hypothesis or training authorization is introduced by this metadata check.

Next review: promptly after this audit's result/accounting, and before any materially new data/code/protocol submission. Parent coordinates bounded reviews within30min of queued/running substantive state changes; no autonomous waking or background service exists.

## Exact SHA256 tuple

- `manifest.json`: `a0464e6f351e5793f91cfa9b99012d763511ebd81047a4a5d825d36e7373848a`
- `audit_data.py`: `b67fa3087ff8bbca2a30e4055b1329a7edd11c408ef8f40007df45f5f75b7cea`
- `job.sh`: `0c4be6ade04af834aef0039cf438ad0c20e207724d3d61e87c426f35b172a49a`
- `protocol.md`: `11b44cf613c42c4ec058289f2e2504673f6fefb826667d4161e472e660add4ee`
