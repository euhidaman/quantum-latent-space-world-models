# Standalone core training comparison v1

Status: completed, verified and accounted; independent result ACCEPT:reviews/core_train_result_accept_20261020T042136Z.md. Job24637139 COMPLETED0:0,127seconds,1H100/2CPU/16GiB. Program77.755seconds. Fixed6runs×500updates, no failed/retried allocations in this stage. Prior profile failures remain counted globally.

## Frozen comparison and boundary

Unchanged purified16x4complex and classicalorthogonal32x4real cores;72482parameters each, matched identity initial transitions, equal per-seed trainable initialization and saved train-only batchstreams. Same approved frozenencoder cache, initialobservation/proprio and causalactions, shareddecoderarchitecture. Hostpredictor absent frominference.12train/4validation trajectories,3windows each,onegeometry;validation reused,not untouched. Initial/final-only checkpoints, no bestselection.

## Validation means over four trajectories

| Arm | Seed | Feature MSE | Proprio MSE | Static − recorded feature | Zero − recorded proprio | Reverse − recorded proprio | Training seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
|purified|17|1.881149292|0.606130645|-0.000508428|-0.022039376|+0.024885431|8.093|
|orthogonal|17|1.880556822|0.573081598|-0.000335455|-0.027951237|+0.048453767|5.917|
|orthogonal|29|1.868091166|0.596783664|-0.000193983|+0.039874967|+0.021094784|5.977|
|purified|29|1.868027240|0.588740982|-0.000207692|+0.045845162|+0.041553192|6.472|
|purified|43|1.905601680|0.531554775|-0.000303000|+0.016786693|+0.039400725|6.420|
|orthogonal|43|1.905470490|0.629736848|-0.000866175|-0.029287331|+0.018253423|5.964|

Metrics average patch/features or two normalizedproprio coordinates, then threehorizons/windows withintrajectory, then fourtrajectorymeans. Positive intervention-minus-recorded means increased error; these are factualtarget diagnostics,not truecounterfactual groundtruth.

## Paired trajectory differences: purified minus orthogonal

| Seed | Trajectory | Feature MSE difference | Proprio MSE difference |
|---|---:|---:|---:|
|17|1119|+0.000880718|+0.030201077|
|17|1232|+0.001457214|+0.024883926|
|17|772|+0.000060797|+0.028986394|
|17|858|-0.000028849|+0.048124790|
|29|1119|+0.000202417|-0.017708868|
|29|1232|+0.000284433|-0.002617523|
|29|772|-0.000616789|+0.060008824|
|29|858|-0.000125766|-0.071853161|
|43|1119|+0.000414252|+0.217794687|
|43|1232|-0.000227213|-0.256718986|
|43|772|-0.001181960|+0.054728210|
|43|858|+0.001519680|-0.408532202|

## Observations and interpretation

Acrossseed means: purified feature1.884926071,proprio0.575475467; orthogonal feature1.884706159,proprio0.599867370. Cached originalhost featureMSE0.013271192 on exactlysamevalidationrows/H3; pretrainedhost contextualreference only,not matched training/capacity.

OBSERVED: final validationfeatureMSE is muchlower than initialization (~6.6), but trainedstatic ablation has slightlylower featureerror in allsixruns. Reversal increases meanfeature/proprio errors in allsixruns. Physicalzero effects vary. Pairedpurified/control effects vary acrossseeds/trajectories. No consistent purified-familybenefit established.

INTERPRETATION: action sensitivity and some temporal-order dependence coexist with an overall reconstruction/prediction gap. The current staticablation is not independently trained; it cannot separate actioninformation from action-independent learned time evolution/decoder fitting. Parameterization, finite optimization and low featuremetric sensitivity remain explanations. Training loss reduction is not planning/generalization/calibration/quantum evidence. After independentreview, exactlyone matched action-blind recurrence follow-up was chosen; see core_blind_v1/PROTOCOL.md.

## Integrity, costs and artifacts

All17package hashes,13tensorartifact hashes, exact48row dataaudit, three500x4train-onlystreams, sixfinal500step runs, checkpoint/repeat/causal assertions, fullmetricsets and recomputedtrajectorymeans passed. See postrun_verification.json. Initial/final gradients and allpredictions/checkpoints are retained in the matching authorized scratchrun, compactJSON evidence in home run. No new downloads or model/data changes.

Stage spent 0.035277778GPUh/0.070555556CPUh; capremaining 0.064722222/0.129444444. Globalremaining 3.900277778GPUh/11.525833333CPUh,zeroreservations.

Detailed run: runs/core_train_20261020T040604Z_0ec03226.
Manifest SHA256:016796813d49966774dde457af1ce4f815f3897a0c076a75a78e2ece4cd2b665
Report SHA256:a688de62fee6c6dede4d2e65b736da1b872a8549b67bae81a8dcca074980e235
