# V2 material source and prepared checks — REVISE before freeze

UTC: 2026-10-20T18:10:44.787473+00:00

Inspected prepared run `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_visual_interface_checks_20261020T180455Z_e7f0aae6`; manifest SHA256 `805f4f6dcb525a1085b4d905eb2a77b3e122d50064e9097b36ccc3433f4f0e83`. Its21 source hashes match. No numerical work was run by this reviewer.

## Accepted design and implementation aspects

The FP64 state/action/label/gain convention resolves the earlier precision concern. Four original methods are extracted unchanged from the pinned DotWall class without executing environment constructors or import-time environment code. The fixed support avoids walls and preserves image0..8/action0..7 alignment. An independent NumPy renderer/generator checks the declared convention; this remains a new free-motion diagnostic, not D1 repair.

The encoder path uses the approved local checkpoint, strict original-DINO loading and bit-exact conversion, with pretrained=False and network denial. Frozen encoder values are checked by state digest; no host predictor is imported by the selected loading path. Preprocessing and patch shape match the stated contract. Training-only centering/scaling and fixed ridge parameters are used, and whole trajectories define splits. Spatial and pooled probes differ in information/capacity, explicitly acknowledged. Their rollout function accepts only inferred initial position, actions and common fitted gain; future development images and position labels do not enter it. Independent physics/centroid/linear-algebra/metric replay is conceptually adequate, with four same-implementation encoder spot checks correctly labeled as such.

The experiment answers common-observation competence only. It does not test uncertainty, learning a complex dynamics model, quantum benefit or real-world planning. A failed fixed probe would not refute the encoder/family; a pass would not justify automatic quantum-core training.

## Required corrections

1. Protocol execution wording says one CPU image, but checks.py performs four reference encodes plus one repeated frame. Declare the actual five forward passes before freezing; keep cost/profile descriptions consistent. The builder binds protocol bytes to subsequent packages.
2. GPU producer enables deterministic algorithms but the wrapper lacks CUBLAS_WORKSPACE_CONFIG. Export the established :4096:8 setting before Python and assert it at GPU startup. This avoids the previously observed deterministic-cuBLAS failure. It is a routine environment correction, not a scientific change.
3. Strengthen the dependent saved-output audit's exact schema: explicit shapes/dtypes for IDs, probe means/scales/intercepts/weights/dual coefficients/ridge scalars and every observed/rollout array. np.allclose alone permits broadcasting. Independently check reported fit residual/condition/rank with an explicitly justified numerical convention and parameter/storage byte counts; currently the fits diagnostic fields are not validated. Preserve finite/positive scale and ridge checks.
4. Bind target allocation job_id to the ledger/report and parse the terminal accounting receipt's own user, approved account/route, actual CPU/GPU resources and exit status. Existing source/hash/ledger checks are useful but should not substitute for the explicit target receipt checks already used in this project.

For the later producer, recheck pinned external source/checkpoint integrity after execution as promised by the protocol, and enforce the declared output-size bound before writing large assets. The numerical dimensions make the proposed output modest, but the resource record should measure actual bytes rather than rely on a prose estimate.

## Resource and validation limits

The checks-only request is60seconds/one CPU/4GiB with45-second runner guard. It generates the declared images, runs small linear-algebra checks, loads the encoder and profiles four-frame inference plus a64row Gram product. The projected full audit includes a quadratic Gram-size extrapolation and margin; it is a preliminary estimate, not measured complete solve/prediction/render/I/O cost. Require observed admission and later realistic workload review before the240-second GPU producer and120-second CPU audit. No permission for a new download is inferred.

No current-source or prepared package may be submitted on this REVISE verdict. Keep the old snapshot unsubmitted and freeze the corrections in a new exact checks package. The current awaiting_review registry state is an appropriate submission block. Next review: corrected snapshot; no further J2d fitting is needed.

## Exact inspected implementation hashes

- `PROTOCOL.md`: `b8729c1518d545cf447d2f42f8eaaadd5a5fd619d87b07f3e142594c8e1d0d6c`
- `core.py`: `65c7e67216e2b167475a250f545ce7d35a4adb3dfe8b2ba677e072b2547b1450`
- `runtime.py`: `a6edffb257fb24eaa6c38091f1d074253c331b2219845336e0296d069e1d8fd5`
- `checks.py`: `703f792bc9d80bbda6e7298c119086db565815195d2ca75644d43ba0543049ce`
- `audit_math.py`: `639d6688af74c5fdc1f523d20c535f39aeb94e4194af896fa9b230fa80c3e8a0`
- `produce.py`: `f4424096071392b1ac96f2c394ade586961f9d4b5427efb2f95cdc8692fdd1dd`
- `audit.py`: `5f3ff523ecbd777d302bac1a0eea9d434c132afe706da39cbc06d477a5901b81`
- `build.py`: `58e9674f9840a9e02cb4ef3eac33a78a5451872d20adbbffcdb2f01d42207cc8`
- `offline_wall.py`: `f43afe9329e533b5696e23b0c1ebaa61e05937411c669a0db78427c58870aeba`
- `official_wall_source.py`: `b7e1ae48a5d3c63497605d4dd7ed63f1f19dcbdbb44574d227b9e268a39ba463`
