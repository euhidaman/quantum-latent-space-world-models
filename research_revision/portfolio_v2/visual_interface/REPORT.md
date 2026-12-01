# V2 shared visual interface — completed and independently accepted

20October2026. Engineering/classical interface evidence only. Independent saved-output audit24685061 passed. Final interpretation independently accepted in reviews/portfolio_v2_final_result_accept_20261020T183736Z.md.

## Fixed task and causal contract
New84free-motion trajectories from four pinned officialDotWall methods;756images,48train/12calibration/24developmenttrajectories. Frozen approvedDINOv2small, exact declared preprocessing; shared supervised scalar physicsgain. Rollout receives image0 and actions only. No hostpredictor, futureobservations, originalD1 relabeling, protectedtests ornewassets.

## Observed scores reproduced by the independent audit

|Observation|InitialdevRMSE,pixels|95%descriptive trajectorybootstrap|H8predictionRMSE|H8ownpersistenceRMSE|
|---|---:|---|---:|---:|
|centroid|0.002613318|[0.001990652320368823, 0.0032149920849253617]|0.002613318|2.781718786|
|spatial|0.483297797|[0.32566944090791433, 0.6358581369724396]|0.483297797|2.866300707|
|pooled|0.957381394|[0.765163832687694, 1.13118205640188]|0.957381394|2.971490785|

SpatialseedblockinitialRMSEs: {'33041': 0.4926620123342435, '33043': 0.6311995515253161, '33047': 0.24413428659970218}. Allpredeclaredspatialgates pass in producer. This is not a superioritytest againstcentroid: the centroid is substantiallybetter on this renderer. Spatialprobe retains98304features versuspooled384, with2359320 versus9240fittedparameterbytes; equalcapacity is not claimed.

Train/calibration/development allframeRMSE: spatial .031252/1.289849/.576308; pooled .188823/1.016862/.948770. The small calibration sample has larger spatialerror than development; no Gaussian/calibrated sensorlikelihood or distributionwide guarantee follows. No probe selection/refitting used these results.

Predicteddisplacement is essentiallyexact because this simplifiedtask shares a correctly calibrated linear actiongain; futureerror equals initialperceptionerror. It is not evidence of learned complexdynamics, hiddenstateprediction, uncertainty orplanning. Historicalstandalonecores still losepersistence; thisnewpipeline doesnot retroactivelypass them.

## Integrity and measured resources
Producer24684711 COMPLETED0:0,39allocatedseconds,1H100/2CPU/16GiB. Encoder756frames2.4956s, spatialfit3.0646s,pooledfit.05333s,CUDApeak1141790720bytes. Fullrunner16.4395s excludesimports/shell. Artifact309346580bytes; allfrozencheckpoint/sourcehashes before/aftermatch. FourCPU/GPUspotchecksmaxabs.000293732 within5e-4tolerance. Ridge ranks431/383,regularizedcondition136217.58/113028.56,relative residual4.38e-15/5.73e-14. Independent audit reproduced the probe coefficients/output to maximum3.42e-12, renderer exactly, all reported metrics and frozen acceptance gates. Four CPU encoder spots remained within the original tolerance.

Failure24684459:60sCPUtimeout,noresult; correctedinstrumentedchecks24684573:94sCPU,alloriginalchecks/profilepassed. Bothretained/charged. Producer39GPU seconds/78CPU seconds. Audit24685061 COMPLETED0:0 in35CPU seconds. Full stage39GPU/267CPU seconds, including the failed check.

## Artifacts
- Producer: [portfolio_visual_interface_produce_20261020T182238Z_7ee24eee](../../runs/portfolio_visual_interface_produce_20261020T182238Z_7ee24eee/report.json), SHA256`4a093267149871795707a540c036e5df91d0e90cac7896a7927426d990aeac52`.
- Scratch: `/scratch/euhid/qiwm_nibi/runs/portfolio_visual_interface_produce_20261020T182238Z_7ee24eee/visual_interface.npz`, SHA256`a058c3d1546b78296258184ae940b2c9bcd1206f7f2da2f0d349b3b4cd5e9753`.
- Audit: runs/portfolio_visual_interface_audit_20261020T182748Z_24d6291c, job24685061, report SHA256`8c662c425d7445ebc6b20b40f879e93c5646a21b1be87a361f03131321fd1f5e`; all gates passed.
- Protocol12b9b687b2cd06d2ac4a3a3c4d81d47983920e3f9fcf808805415f05f3863a1d; resource-only audit180saddendum reviewed.

## Narrow implication
The audit passed; freeze this sharedobservationinterface on itsdeclared support. A new ambiguous/occluded visualtask needs itsowncommonlikelihoodmodel, taskcontract andreview; it cannot assume the centroidorDINO residuals constitute calibrateduncertainty. V2alone doesnot justify quantumtraining.
