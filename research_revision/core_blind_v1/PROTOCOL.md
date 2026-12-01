# One follow-up: trained action-blind recurrence v1

Frozen after independent firstresult ACCEPT reviews/core_train_result_accept_20261020T042136Z.md and before any follow-up results. User2026-10-20 authorizes exactlyone result-justified follow-up inside original4GPUh/12CPUh. Chosen nestedcap core_blind_v1=.10H100GPUh/.20CPUcoreh, preparation/failures/retries included. Stop after this experiment and final review; no further automaticexperiment.

## Evidence motivating one hypothesis

Firstcomparison job24637139: six500step runs pass; static-readout featureMSE lower thanrecordedall6, physicalzero mixed, reversal mean errors worseall6; purified/control effects vary byseed/trajectory. Static removes recurrence entirely; test-time action replacement may shift distribution. The most important unresolvedconfound is learned action-independent evolution/decoderpriors versus actual recordedactioninformation.

HYPOTHESIS: recordedaction content improves fixed-H3 prediction beyond a comparablytrained autonomous recurrent clock. Predictedobservation: blind-minus-recorded error positive across pairedseeds/trajectories on fixed feature/proprio endpoints. No aggregate pvalue/threshold or metricselection. Failure to consistentlyimprove, or endpoint/trajectory disagreement, weakens usefulactioncontent; preserve everynegative/mixedresult. Positive effects do not prove physicalcausality, planning, quantumadvantage, calibration or generalization.

## Single intervention and classical controls

Use unchangedaccepted latent_core.py for bothpurified andclassicalorthogonal families, same72482realparams, initialobservation/proprio, identity initialmemory, H3history, bridge/decoder, Adam.001/wd0/clip1, lossfeatureMSE+.1proprioMSE, exact3seeds17/29/43,500updates/B4 and prior500x4trainstreams. The onlyscientificchange: blind_core.py overrides rollout to replace suppliedactions at EVERY transition with the same normalized physicalzero vector during BOTH fitting and evaluation. No actioncontent reaches transitionMLP; autonomous dynamics still advances3times. Preserve parameterdigests against prior samearm/seed, no extraarm or broaderhyperparameters. The pairedaction-conditioned controls are the completedfirstmodels; do NOT rerun them.

Physicalzero raw(0,0), actionmean(-.005564616061747074,.013197818771004677),std(.752332866191864,.7466897964477539), verified exactagainstcachemetadata. Override insideactualmodelrollout covers loss, gradients, all inference and restoration. Test nonzerooperatorfixture: blind suppliedrecorded/changed actions identical and equal originalcore suppliedphysicalzero. Finalrecorded/physicalzero/reversed predictions must be bitexactidentical; changedlastactiondelta must0. Static ablation remains a separate no-transition context. Raw parameter equality does not equate effective functionalcapacity after actionblinding; this experiment tests actioninformation, not a phase-specificmechanism.

## Data, preprocessing and frozen evaluation

Same approvedfeaturecache and exact data_manifest.json asfirstcomparison:12train/4validationtrajectories,3windowsstarts0/15/30,targets5/10/15,onegeometry,48total. Reusedvalidation, no newuntouched evaluation. Fullsanitizer/hash/poison/shape/split checks retained. Futurefeatures/proprio targets remain separatefrominference. Savedhostfeaturecontext neverenterscore. Pinnednormalization unchanged. Assert all savedbatchstreams equaloriginal, initialparameters matchsamearm/seed; no validationfitting.

Retain all firstprotocol fixedmetricgroups: initial/final recorded-supplied inputs across48rows; finalphysicalzero/reversed/static over12validationrows. Inblindmodel suppliedrecordedactions are discarded. Save initial/finalfullcheckpoints,predictions,RNG,optimizer,preclipgradientcoordinates and allsteps; strict500Adamsteps, fixedfinalonly, no bestselection. FeatureMSE averages256x384elements andproprioMSE2normalizedcoords; save eachwindow/horizon, average3windowswithintrajectory then3horizons, then4validationtrajectories. Report EACHseed/trajectory and pairedblind-minus-firstrecorded differences forBOTHendpoints, plus acrossseedmeans/ranges. Do notcountwindows as independentunits.

Prospective additional no-fit CONTEXT: repeat initialfrozenfeatures andinitialnormalizedproprio acrossH3 for all48rows; savepredictions/metrics. This inputpersistence baseline usesno futurelabels and no modeltraining. It measures overallprediction/reconstruction gap; cannotattributegap specificallyto pooling,latentstate,decoder oroptimization. Not an extra trainingexperiment and not substitute forprimarypairedcomparison.

## Checks, stopping, recoverability and cost

Allpriorinterfacechecks plus blindingfixture beforetraining insideallocation. Nonfinite/hash/split/shape/stream/init/gradient/bitexact/checkpointfailure stopsentirejob andpreservesfailure/partialartifacts. Exactly6x500updates, no scorestop, no silentpartialsuccess. No automaticretry; diagnose/review/account any failure and requirewhole nextrequestfit bothcaps.

Preserve unique scratch originals. Save compact recovery checkpoints (model/optimizer/RNG/grad/config withoutlargepredictions) for all12own and12prior initial/final checkpoints; priorreads pinnedbyfirstreporthash/filehashes, originalsunchanged. Recoverymetadata listsomittedpredictionfields andsource/destinationhashes; fullpredictions remainoriginalscratch. Compactmodelrecovery copies plusJSON canbe archivedhomewithin512MiBcompactarchive budget; allpreparation countedinsideallocation. No externalupload ornewdownload.

Request1H100/2CPU/16GiB/4minutes (.066666667GPUh/.133333333CPUh), supportedbyfirst127allocatedseconds including77.755programseconds. Sameworkload plusboundedpersistence/integrity/recoverywork;4min retainsrealisticoverheadmargin,notprioritymanipulation. Cap.10/.20 cannotfundtwofull4minallocations. Latestquota mustbe checkedbeforewrite. Approvedrrg-lajoiepy_gpu/gpubase_bygpu_b1 withmatchingautomaticgpubackfill; exacteligibility/test-only, independentpackageACCEPT, fullnested/globalreservation andsubmitonce. Noalternateaccount/directbackfill/duplicates/cancel-resubmit. Finalresultreview andbudgetreconciliation thenSTOP.
