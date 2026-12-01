# One follow-up: trained action-blind recurrence

Status: completed, verified and accounted; independent final result **ACCEPT**: reviews/core_blind_final_result_accept_20261020T044612Z.md. This is the one authorized follow-up; no further experiment will start.

## Hypothesis and fixed comparison

Does recorded action content improve prediction beyond learned autonomous recurrent dynamics? Firstresults showed staticfeatureablation slightlybetterall6 and mixedactioninterventions, motivatingthiscontrol afterindependentreview. Bothcorefamilies,pairedseeds17/29/43,500updates,B4,exactinitialdigests/batchstreams/data/decoder/loss/optimizer matched. Internalrollout suppliesnormalizedphysicalzero throughouttraining/evaluation; recurrentstate stilladvancesH3. Previouslytrainedrecordedmodels were not rerun. Same12train/4reusedvalidationtrajectories,onegeometry,no untouchedtest.

## Validation means and paired effects

|Family|Seed|Recorded feature|Blind feature|Blind−recorded feature|Recorded proprio|Blind proprio|Blind−recorded proprio|
|---|---:|---:|---:|---:|---:|---:|---:|
|purified|17|1.881149292|1.885143459|0.003994167|0.606130645|0.658368494|0.052237850|
|purified|29|1.868027240|1.871636391|0.003609151|0.588740982|0.750446316|0.161705334|
|purified|43|1.905601680|1.908772677|0.003170997|0.531554775|0.614974506|0.083419731|
|orthogonal|17|1.880556822|1.885681987|0.005125165|0.573081598|0.584730329|0.011648731|
|orthogonal|29|1.868091166|1.872050256|0.003959090|0.596783664|0.862506355|0.265722691|
|orthogonal|43|1.905470490|1.907238543|0.001768053|0.629736848|0.728917439|0.099180591|

Positive blind-minus-recorded favors recordedactioninputs; negative favors trainedblindcontrol. All24pairedseed/trajectory values are in paired_trajectories.csv; no windowindependence/significanceclaim. Bothfixedendpoints retained, no scoreselection.

Prospectivelydeclared no-fit inputpersistence: featureMSE0.514333457,proprioMSE0.080005150. It repeatsinitialfeatures/proprio; no labels enter predictions. This measuresoverallpredictiongap without locatinga specificmodule oroptimizationcause.

## Integrity and operational evidence

Job24638033; all6models×500updates completed.38tensorartifacts verified, including24compactrecoverycheckpoints pluspersistencepredictions. Allsuppliedrecorded/physicalzero/reversed outputs exactlyequal forblindedmodels; nonzerooperatorinterfacefixture passedbeforetraining. Initialweightsandbatchstreams matchrecordedcomparison. Strictreload/repeat/causalchecks passed. Hostoutputsremaincontextonly; no newdownloads. Originalcheckpoints/predictionspreservedinscratch; compactrecoveriesandJSONhome.

Programelapsed73.660s. MaximumrecordedtrainingallocatedGPUpeak177.342MiB, notwholeprogram/deviceVRAM. Per-run trainingtimesinpaired_means.csv. Runtimeversions/fullhashes/configs/protocol/streams inrunartifacts.

## Accounting and stop boundary
core_train_v1: spent0.035277778GPUh/0.070555556CPUh, remainingnestedallowance0.064722222/0.129444444.
core_blind_v1: spent0.028055556GPUh/0.056111111CPUh, remainingnestedallowance0.071944444/0.143888889.

Globalspent0.127777778GPUh/0.530277778CPUh; remaining3.872222222/11.469722222. No additionalbudget or experimentauthorized byunusedbalance. Finalindependentreviewcompleted;executionSTOPPED.

## Detailed artifacts

/home/euhid/qiwm_nibi/research_revision/runs/core_blind_20261020T042354Z_b498632c
ManifestSHA256:296930c83b81471052fdf1efd0974c348d3b836f87a9d0c6cd1831e6dffbdc37
ReportSHA256:dd24358c67d2cf69dfed939a00894681822f8b9cc23bebd090b27e6c473237b2

## Observations versus interpretation

OBSERVED: recorded-action counterparts have lower meanfeature andproprioerror than trainedblindmodels for allsixpairs. Featuredifferences favorrecorded in24/24seed×trajectorypairs; proprio in18/24, notuniform. Featurebenefit is small(.001768–.005125meanMSE); proprio meanbenefit.011649–.265723. The24pairs are not24independent scenarios: threefits reusefourtrajectories.

INTERPRETATION: underthisfixedtrainingprocedure, actualactioninformation contributes predictivebenefit beyond trainedautonomousrecurrence. This doesnotestablishphysicalcounterfactualcausality or phase-specificbenefit, and doesnoterase firststage staticfeatureablation finding. Trainingwithactions may alterbridge/decoderoptimization evenwhenremovingtransitions aftertraining mildlyimprovesfeatureerror.

NEGATIVE RESULT: no-fit persistence is substantiallybetter than BOTH learnedfamilies on BOTHendpoints (feature.514333,proprio.080005 versusrecorded~1.885/~.575–.600). The currentcores therefore do notestablish usefulprediction beyond thischeapreference. Theoverallgap couldreflect pooling/state/readoutinformation,decoder capacity orfiniteoptimization; thisexperimentdoesnotlocateauniquecause. No automaticlongertraining/sweep isjustified orauthorized.

Exactlyone followup completed; no thirdexperiment. FinalindependentreviewACCEPT044612UTC.
