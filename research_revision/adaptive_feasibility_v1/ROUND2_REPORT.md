# Round2: readout and coverage diagnosis — verified negative result

Jobs24648710 (fit,67s×2CPU) and24648911 (audit,41s×1CPU),0GPU/.048611111CPUh. Independent result ACCEPT: ../reviews/adaptive_round2_final_result_accept_20261020T080708Z.md. Exact packages and hashes are in their run manifests and reviewer sidecar.

Fixed train-only anchored Gaussian readout substantially improved tiny-subset feature fit on frozen recurrent proprio forecasts. Tiny recorded H1 MSE by seeds17/29/43: .0226152/.0215325/.0234486; persistence .1890161. Ratios .11965/.11392/.12406 still fail historical .10 threshold. H3 .0034119/.0045666/.0029953 versus .3419316 persistence. This does not repair all tiny gates.

Development recorded H1 .3325611/.4384980/.3710247 versus .2916072 persistence; H3 .8859582/.7639055/.8207142 versus .6431188. All12 seed-by-arm-by-endpoint aggregate H1/H3 recorded/blind readout comparisons worsen versus their saved recurrent visual heads. True-future-state oracle development MSE .4095483/.7568014/.6879933 at H1/H2/H3 also exceeds persistence. No extrapolated conclusion about all possible decoders: this is one fixed kernel/bandwidth/ridge and sparse training coverage.

All three scientific gates fail. All12 independent FP64 replays agree within9.11e-13; saved metrics/source hashes verified and proprio unchanged. FP32 saved-metric/drift verification is not an independent FP32 operator replay. Full renderer108×98304 FP64 coefficients =84,934,656bytes, not capacity/resource matched to recurrent head. Peak fit RSS1,932,952KiB; fit runner29.106s; sixteen artifacts1,635,155,432bytes. Audit RSS2,180,896KiB, runner18.363s. Correlated windows are grouped by trajectory; development has only four trajectory-level evaluation units; independence across trajectories is not established and is reused.

Repeated exact recorded positions have different cached features (13 full-training groups; e.g. episode0 frames25/30/35 variance .01658461). Cause unresolved: raw timing, hidden rendering variables, preprocessing/cache. Finalround will inspect raw timing/cache integrity without retraining. No quantum mechanism tested or supported. No competence, planning, uncertainty, or SOTA claim.

## Paired effect variation

Derived directly from the audited per-trajectory metrics: round2_development_effects.csv/.json retains all72 arm×seed×trajectory×horizon rows. Positive means refit worse. Recorded H1 refit-minus-saved mean+.06746, descriptive SD across four seed-averaged trajectory effects.13200; H3+.25303, SD.33986. Across-seed mean-effect SDs.05591/.05992. H1 is not worse on every trajectory; aggregate worsening must not be represented as uniform failure across all samples. Reused development n=4 is insufficient for a broad generalization claim; these SDs are not confidence intervals.
