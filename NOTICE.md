# Third-party source notices

The root MIT license covers original project code and documentation by Euhid Aman.
It does not replace licenses for the source snapshots under
[`research_revision/sources/`](research_revision/sources/).

| Snapshot | Upstream | Pinned revision | License recorded in the snapshot |
| --- | --- | --- | --- |
| JEPA-WM | `facebookresearch/jepa-wms` | `13cf1d9c7e476f53c17714d2e0f1dc239a883ce0` | CC BY-NC 4.0, with per-file notices |
| DINOv2 | `facebookresearch/dinov2` | `7764ea0f912e53c92e82eb78a2a1631e92725fc8` | Apache 2.0 |
| Transformers conversion reference | `huggingface/transformers` | `41aef33758ae166291d72bc381477f2db84159cf` | Apache 2.0 |

These are selected upstream files, not complete checkouts. Their original license
texts, attribution, and source manifests are retained. JEPA-WM's
`THIRD-PARTY-LICENSES.md` further identifies its inherited components. The optional
baseline adapter uses these snapshots; the `qiwm_nibi` package and its synthetic
CPU tests do not import them.

Model weights, datasets, downloaded papers, and environment packages are not
included. References to external work are citations, not claims of project
authorship. The root license does not grant rights to external assets.
