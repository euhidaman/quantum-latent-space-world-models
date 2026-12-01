# J2b — contact-range diagnostic, independently accepted

Both jobs COMPLETED0:0: producer24674944 (46allocatedCPU seconds), audit24675648 (66seconds), total112CPU seconds=.031111111CPUh, zeroGPU. All144mask-cases/72underlying graph-specific trajectories verified; replay maximum3.1086e-15, metric discrepancy7.1054e-15. [Frozen protocol](PROTOCOL.md), [independent result review](../../reviews/portfolio_j2b_final_result_accept_20261020T162658Z.md).

## Primary forecast KL, nats

Twelve trajectories per cell; masks paired, three generator seeds/four episodes each. Each value averages all unordered pairs, forecast horizons1/4, and origins8..19. Negative roundoff near1e-17 is displayed as zero but preserved in raw reports.

| n | Graph | Gap | Root2 | Direct2 | Root4 | Direct4 | Product | PF512 |
|---|---|---|---|---|---|---|---|---|
|4|line|0|1.079834e-05|1.279466e-05|0 (roundoff)|0 (roundoff)|0.06062155|0.003821886|
|4|line|8|7.944378e-06|1.369584e-05|0 (roundoff)|0 (roundoff)|0.0413553|0.003114931|
|4|complete|0|0.0004754639|0.0009061031|0 (roundoff)|0 (roundoff)|0.05242079|0.003370387|
|4|complete|8|0.0007557922|0.0009009089|0 (roundoff)|0 (roundoff)|0.02459267|0.002002441|
|8|line|0|1.923538e-05|1.697813e-05|4.032258e-12|2.138879e-14|0.04274107|0.01037386|
|8|line|8|7.312864e-06|1.384468e-05|3.216996e-11|1.44437e-11|0.02100648|0.004411081|
|8|complete|0|0.005963022|0.01668097|9.673258e-05|0.0003912731|0.03199139|0.00953556|
|8|complete|8|0.001982963|0.009142438|2.222535e-05|7.34745e-05|0.01232359|0.004372516|
|12|line|0|8.578745e-07|1.5725e-06|3.758282e-13|0 (roundoff)|0.02874382|0.01336542|
|12|line|8|1.328278e-07|8.59501e-07|2.030245e-15|0 (roundoff)|0.01491394|0.005658956|
|12|complete|0|0.005106363|0.01813588|0.0002890501|0.001254107|0.01639796|0.01737882|
|12|complete|8|0.001640525|0.008838515|3.607375e-05|0.0001574449|0.007942173|0.006656343|

## Paired variation, complete graph

Root2 minus Direct2 primary KL; negative favors root. All trajectories retained; seed blocks are descriptive, not confidence bounds. Masks do not double the number of independent trajectories.

| n,gap | Mean difference | Seed means1801/3001/4401 | Trajectory wins(root/direct) |
|---|---|---|---|
|4,0|-0.0004306392|-0.0003199949/-0.000308194/-0.0006637289|9/3|
|4,8|-0.0001451167|-0.001049327/0.0006933423/-7.936557e-05|8/4|
|8,0|-0.01071795|-0.01052417/-0.008045481/-0.01358419|11/1|
|8,8|-0.007159476|-0.004473821/-0.007651143/-0.009353463|12/0|
|12,0|-0.01302951|-0.006171963/-0.01951574/-0.01340083|10/2|
|12,8|-0.00719799|-0.002085885/-0.01328201/-0.006226079|9/3|

## Interpretation and limits

Nonlocal contacts expose a useful approximation regime under this joint transition/sensor intervention. Root2 beats Direct2 cell means at all complete-contact conditions, but not every seed/trajectory. The recipes change both approximation geometry and positivity repair: square-root SVD versus signed probability SVD followed by clipping. This does not isolate an intrinsic family advantage. Whole-state TV remains substantial (n12/gap0 means .1480root2/.1684direct2); selected pair predictions are not sufficient statistics. At n4 rank4 is full rank, so exactness is expected.

Factor coefficients do not equal total memory. Both methods expand a2^n dense belief and forecast with the same known dynamics; no tensor-native scaling or end-to-end speed advantage is established. Fixed24steps alter per-variable exposure acrossn. Complete edges are uniformly selected but oriented i<j; prior/order fixed. No learning, natural visual task, planning, calibration, SOTA or quantum computational advantage was tested. F12 stays closed negative.

## Next decision

Prioritize a dynamic Chow–Liu correlation-tree control before adding optimization. It tests whether ordinary adaptive pairwise dependence accounts for the apparent root-recipe benefit. Each control must project its own causal belief, count topology/tables/workspace, and use fresh trajectories. Adaptive topology versus fixed TT ordering and unequal capacities are explicit differences; equal parameter counts are not asserted. A separately frozen, reviewed package is required. The reviewer's initial objective-refinement suggestion is preserved; its later addendum supports this stronger immediate classical check.

## Artifacts

- [Producer report](../../runs/portfolio_contact_range_produce_20261020T161214Z_6c5b3a56/report.json), including every trajectory, seed, secondary horizon/query metric, timing, state/storage diagnostic and output hash.
- [Audit report](../../runs/portfolio_contact_range_audit_20261020T161859Z_a851c5c1/report.json).
- All145producer outputs preserved under the matching `/scratch/euhid/qiwm_nibi/runs/portfolio_contact_range_produce_20261020T161214Z_6c5b3a56` directory.
