# Round2 final readout evidence — ACCEPT negative result

UTC: 2026-10-20T08:07:08.468594+00:00

ACCEPT the completed fit/audit as validated evidence. All three new-pipeline scientific gates remain false. No quantum comparison, scale-up or generalization claim follows.

- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r2_fit_20261020T075154Z_fd7d2963/report.json` SHA256 `13eba2b1588c63f97658876743e79787a711b75f5c113c35eed96ff0fa42fa8e`.
- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r2_audit_20261020T075756Z_5691cc68/report.json` SHA256 `fca1d9ae773f6ca90c358dd2362ec3f68284fee35e55673e793e55ef36fdff72`.

All15source hashes in each manifest matched; home/scratch reports are byte-identical. Fit24648710 COMPLETED0:0 after67allocatedseconds/2CPU; audit24648911 COMPLETED0:0 after41seconds/1CPU, both16GiB approvedCPUbase, noGPU. Total175CPUcoreseconds=.048611111111CPUh inside .30cap. Global spent .300555555556GPUh/.982777777778CPUh; remaining3.699444444444GPUh/11.017222222222CPUh,zeroreservations. Saved scheduler receipts were inspected; reviewer launched no job or model computation.

## Verification

Fit produced16tensor artifacts totaling1,635,155,432bytes under the guarded3GiB cap. Audit rebuilt frame/transition incidence and Gaussian Gram using an independent distance expression, checked the regularized solve/source assets, replayed all12primaryFP64 evaluations plus oracle/persistence/action variants, and recomputed saved metrics. Maximum reported primary replay error9.1038288019e-13 is within frozen1e-8 tolerance. Saved metric/invariant checks passed. I inspected the implementation and recorded audit rather than executing another tensor replay, and independently recomputed all summary means from the producer's per-trajectory JSON; they match.

FP32 evidence is explicitly limited to verified saved metrics/drift, not independently replayed FP32 operator arithmetic. Round1's original failed CPU parity criterion remains a historical limitation; this successful FP64 renderer audit does not overwrite it.

## Scientific findings

The shared readout improves tiny H1/H3 visual MSE relative to each original head in all12arm/seed/horizon comparisons. Nevertheless recorded tinyH1/persistence ratios .11965/.11392/.12406 still fail .10, whileH3 .00998/.01336/.00876 passes. Proprio is unchanged.

On reused development, the readout worsens visualH1/H3 relative to every original head (12/12comparisons) and every causal arm/seed remains worse than feature persistence at those horizons. RecordedH1 ratios1.14044/1.50373/1.27234;H3 1.37760/1.18781/1.27615. Recorded proprio stays better than persistence. Thus tiny and development competence both fail.

Action information remains endpoint-dependent: recorded visualH1 is better than blind for allthree seeds, but recorded visualH3 is worse for allthree. Proprio favors recorded. The required joint endpoint/H1/H3 gate fails. Six forecasts share each fittedrenderer; three seeds are not independent renderer replicates, and four reused development trajectories are not a protected test.

The true-state diagnostic also fails development feature persistence: oracleH1/H2/H3 .409548/.756801/.687993 versus .291607/.608274/.643119. Therefore this renderer cannot be used to attribute all visual error to inaccurate predicted proprio. Oracle is not an upper bound; it diagnoses only this fixed model and observed inputs. No claim follows about all state-conditioned renderers.

Numerical kernel ranks6/9tiny and80/108full, conditions~4178/~8078 and solve residuals7.85e-15/1.88e-14 are compatible with regularized rank-deficient difference designs. They do not establish a quantum limitation or uniquely diagnose representation capacity. Audit verifies2tiny/13full duplicate-physical-state groups with nonzero feature variance (e.g.episode0frames25/30/35 variance .01658461). This exposes inconsistent visual targets conditional on the currently indexed state, but leaves hidden rendering variables, image/state timing, preprocessing/cache mistakes and other archive conventions unresolved. Do not infer an offset from lengths alone.

## One final-round priority

Freeze a bounded diagnostic-only raw-image/state/action alignment and cache-provenance check on the16already used episodes. It must retain all declared lag candidates, source-derived coordinate/resize rules, wall-mask/quantization limitations, independent action timing, and frame0 handling. No reindexing, retraining, newdata, protected tests or cache replacement is accepted here. The earlier pinned-source review supplies limitations; exact diagnostic protocol/cost/implementation and independent audit still need review. This is the last adaptive decision round. If alignment cannot be established, report that boundary rather than scaling.

Next review: exact final diagnostic package; no further Round2 fitting recommended.
