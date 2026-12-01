# Round2 dependent audit — REVISE serialization identity check

UTC: 2026-10-20T07:57:54.092157+00:00

Exact manifest `b4e7f7575a507535b0a02205a129c4665ec8632b5d19c3a305dc5d0da7a9c5ff`; all15 source hashes matched. Fit24648710 COMPLETED0:0 in67allocatedseconds/2CPU, .037222222222CPUh, with16artifacts1,635,155,432bytes. Producer manifest/report/allocation receipt hashes match the proposed audit; .05CPUh audit reservation fits remaining .262777777778CPUh. No tensor/model computation performed by reviewer.

Blocking implementation defect: audit reconstructs duplicate groups with frame identities as Python tuples. The torch-saved renderer metadata preserves tuples, but the JSON producer report converts each identity to a list. The current exact comparison of `[v['frame_ids'] ...]` against both formats fails on the JSON report despite identical identities. Actual producer metadata contains2tiny and13full duplicate-state groups, so this is not a hypothetical empty-list issue.

Canonicalize frame IDs to the same representation on both sides (for example tuple for every2element identity), retaining exact group/order equality and the existing1e-10 numerical variance tolerance. Do not alter data, kernel, predictions, metrics or criteria. Freeze a new audit snapshot and obtain exact acceptance before submission.

All remaining reviewed package deltas are appropriate, including explicit FP64 independent replay versus FP32 saved-metric/drift verification only. Original fit results are still provisional pending successful audit. Next review: corrected exact audit package.
