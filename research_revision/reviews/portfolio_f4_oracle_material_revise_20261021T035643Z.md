# F4 coefficient diagnostic: material source review

UTC: 2026-10-21T03:56:43.835814+00:00

**Verdict: REVISE before freezing the correctness/profile package.** No numerical execution was performed by the reviewer.

## Sound implementation elements

Selection uses only the declared TRAIN reference/condition/unit arrays and query operators. Three starts share fixed noise coordinates across degrees; parameters are independent rows and gradients use summed composite objectives. Exactly1000Adam updates are followed by finalstep evaluation, without intermediate selection. Both query sets are scored, but start selection uses only the four-query compositeobjective. Learned anchors are existing weights, evaluated with disclosed ideal-versus-rounded basis; K3 zero-padding is checked without becoming another optimization start. Copied process/models preserve the mathematical family and F3 failed-qualified closure is bound separately from a passed diagnostic prerequisite.

## Required corrections

1. **Make audit schema complete.** Declare the exact output-array keys, shapes, dtypes and finiteness, including metadata, all11×3×64 coefficient/curve tensors, final/projection/anchor densities and both query forecasts. Check positivity/unit mass explicitly before arithmetic. Enforce exact44checkpoint filenames/artifact membership, not only the44names visited; assert exact four arms and report counts/steps/starts/dtype. Independently derive the64input IDs/origins/conditions rather than relying solely on the same `core.load` selection as producer. Verify checkpoint scalar shapes/dtypes as well as equality to aggregate arrays.
2. **Profile complete required work.** `checks.py` measures four100step optimizations but replaces all omitted work by a constant5s. This does not measure the six learned-anchor forwards, allzero-padding witnesses, final summary/query readouts, actual final-array serialization, or independent audit's132checkpoint readouts. Measure representative complete fit postprocessing and independent-audit work (or explicit measured scaling of those exact routines), including hash/IO/startup margins. Add a separate audit admission bound for120s/80srunner. Keep source/metrics frozen; stop if the fixed plan is unaffordable rather than shortening it.
3. **Enforce storage before intermediate writes.** `optimize(save=True)` writes checkpoints before any storage guard, as does checks' selection.npz. Apply the100MiB cumulative prewrite/actual-size guard to each output, with serialization allowance and no overwrite. The final outputs.npz check alone is insufficient.
4. **Finish checks' external integrity audit.** Rehash the bound anchor/data at checks completion, as fit/audit already do. Validate selected q/query shape,dtype,finiteness,nonnegativity and normalization before Torch work. Pinned prior provenance does not replace safe array checks in a new numerical path.
5. **Exercise fixed selection and row independence in correctness.** The stated deterministic selection check is not present: add a small equal-objective tie fixture verifying projection-first order and same chosen start for all metrics, and a tiny fixed batched-versus-solo update comparison for the sum-gradient independent-row contract. Include the embedding witness in correctness before expensive fitting. These are bounded allocated interface checks, not extra research arms.

The180/120 resource logic from prior stages does not authorize extra resources here; the planned90sprofile/at-most300sfit/120saudit and0.20CPUh cap remain the constraints. If complete admission work itself exceeds its guard, preserve failure and reconsider the cost explicitly. No optimizer trajectory replay is required of the final audit, but it must validate the full saved-output contract.

Next gate: corrected source, then exact immutable profile package; no fitting or data downloads approved by this review.

## Source hashes read

- `PROTOCOL.md`: `94506ac23f9b32154e37991a01b2c85d0c1179d337ef0630346f3ee6216c86b0`
- `core.py`: `cc7329969c9af0b411af9dcbe197661f8870c62e533c55039d780c8d4a25c6dd`
- `checks.py`: `5ccc21521219d5c6238878da364b4177760ba3ab8f514572d3e93a969e8c64d2`
- `fit.py`: `3d9772fb6e8f1d177c3c12134156ff3be4e85bfc7bd524167c17cb40dd262fb1`
- `audit.py`: `4d603973551195f12c094da0c72bc9290ede473ad6b89333707d948b08e4ee29`
- `runtime.py`: `f155a2e5201b47c8f50a7d9658ef059fe36e5a5a01de5b3310dcb580c73d7df0`
- `build.py`: `3b4b38f1dd59d91011219686b1b662481dec53270338e4ae81981cb409717e0a`
- `register.py`: `e2a3115efb5a2346b6be42531574b33375ad89408ef74cd4903f98c3a3d03bb6`
- `models.py`: `0300a201ff70bb434508c6550e5bb4c11aafedb395cf6320caf25d1cee6ba6b7`
- `process.py`: `1a3d7b36cdc06ebdf4c71142e51b9043d295a4baa4421dbe37d96142bd37570c`
