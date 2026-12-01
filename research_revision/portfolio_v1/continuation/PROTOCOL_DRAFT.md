# F4 candidate: classical optimization-duration diagnostic

Decision proposal following auditedF3. No executableauthority until frozen and independently accepted. Question: were500updates insufficient for the existing genericclassical filters to resolve within-parity dynamics? Alternatives: optimizergeometry, initialforgetfulness or representation remain if extraupdatesfail; failure does not prove inherentclassicalinadequacy.

Change only optimizationduration: Classical9 andGRU8, pairedseeds17/29/43,2000totalupdates, sameF2model/initialseed/Adam.003/clip1/batch32/FP64/objective/train256/dev128. Reconstructfirst500updates because optimizerstateswerenotsaved; verify allinitialweights/500losses/finalweights/outputs againstF2 before continuing. No devselection/earlystopping; evaluatefinal2000checkpoint. Samegeneratorseed+100000 creates2000batchrows and must matchsavedfirst500exactly. Saveoptimizer/RNGstates now. Newclassicaltuningcost disclosed; comparison against F2HQMM is competence/context, not a matchednewquantumtest.

PrimaryoracleKLt4..23; existingcompetencecriterionmedian≤.1 and≥25%uniformimprovement, eachseedimproves. Record eachseed, wholetrajectorydifferences, parity/withincomponents,NLL/Brier,loss/gradient,timings/memory, initial/finalmemoryprobe. Prospectiveoptimizationexplanation: eachseed improves primaryKL by≥.01 versusitsF2model. This doesnotretroactivelypassF2 orreplacecompetence. Allresultsreportedregardless.

Beforefittingchecknormalization,maskedlabelinvariance,prefixcausality and gradientfinite; reconstructionat500mustmatchparameters/predictions/lossesat1e-10. Stopnonfinite/deadline260s; noautomaticretry. ScheduledCPUaudit recomputes predictions/metrics fromsavedweights at1e-9 andvalidates6uniquecompletearms,2000updates,batchprefix,500replay,optimizerstate/artifacthashes. Additionalmodeldata forbidden.

Cost300s1H1002CPU8GiBproducer+60s1CPU8GiBaudit=.083333333GPUh/.183333333CPUh. Inclusivecap.12GPUh/.30CPUh, allfailures/retriesincluded. F2measuredclassicalsteps~16ms predicts192sfor12000updates; remainingtimeincludesIO/checks/eval. Closureallowanceretained.
