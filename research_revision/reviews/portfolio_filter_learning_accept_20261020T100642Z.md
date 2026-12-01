# F2 controlled learning package — ACCEPT training only

UTC:2026-10-20T10:06:42.836755+00:00

Exact run `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_filter_learning_train_20261020T100521Z_d83df861`; manifest `7001bfaece22488683bf30c800bf529e26e2ea93d49fe46f2803f399cccfdc15`, all18source hashes matched. Train source2182b6970b7f046adc94a689dd443cd8440016379df1b696d9de188ba67802ce; protocol4858f1f85dcd760666ce9ff361480abc4d38cb655534fb772cf60cdf5941eec5; config2ce79236582849714f76637e85bc5f7a2e232e7b6421e0fa4c0d835641a6bbde. Data528597bytes SHAbe382df757d25cb4d524709ae8ebaaba0839831c46dfd8584e9f1ea17ddcc254matched accepted F1data. Registry binds finalF1acceptance and both reports. Output inspectedempty.

ACCEPT one240second1H1002CPU8GiB request=.066666667GPU-hours/.133333333CPU-hours, within nested.10GPU/.25CPU and unchangedglobalcap. Planned60sCPUaudit adds.016666667CPU-hours; fullpairedretry cannot be assumed affordable. Freshpreflight, atomicreservation andonesubmission required.200srunner-loop cutoff preservespartialfailure.112.36s pointcomputeprojection is supported by F1; setup/evaluation/checkpointoverhead explainsmargin.

## Executable findings

Models/process unchanged from acceptedF1. Three seeds17/29/43; each has one500×32 batchindex tensor regenerated with seed+100000 and shared acrossfourarms. Freshmodelinitialization perkind/seed, Adam.003/clip1/float64,500fixedupdates; no developmentcheckpointselection. All labels used only in masked-history loss or permitted observed updates; oracle/hidden tensors are not passed into learnedinference. Futuremasked labels cannot change rollout history. Save12initial+12finalweights/predictions and3batchstreams; exclusiveoutdirectory preservespriorwork.

Primary oracleKL t4..23 and NLL/Brier calculations match protocol. Allhorizon arrays retained, initial/finaltwohistoryTV uses identicalneutralactions andonlyoutcome0difference. That diagnostic is an operational response, not worst-case contraction or matchedinitialgeometry. Rawparameter/state/decoder/initialmixing differences still preclude coherence attribution. A positive contrastvsClassical9 alone cannot suppress GRU8 or smallClassical4results. A correctlyspecifiedBayesoracle sets expectedproper-risk reference; finiteempiricaloutcomes alone cannot imply exceedingBayes.

## Dependent audit reserved gate

Currentaudit is a draft and is NOT acceptedforsubmission. Add exact12entries aswellas12uniquekeys; checkpointfilename↔kind/seed binding; independentaggregate/uniform/oracle checks and declaredvisible/missing/return/late/initialKLbins; initialseedstate reproduction; memorysum/timingmean verification. Fullsavedarrays permit these predeclared reductions without changingcriteria. Keep frozen1e-9CPUreplay, preservefailure ratherthanrelax. Auditrequires exactseparatepackage andterminalaccounting. Conditionaltrajectorybootstrap samples128wholetrajectories acrossfixed3seeds; not training-runpopulationuncertainty.

Highestnext experiment is this boundedcompetencecomparison, with allfamilies/failures retained. No visualtransfer, novelHQMM, quantumadvantage, protected-test or SOTAclaim follows automatically. Nextreview promptlyonresult/failure, otherwise within30minutesactive. Reviewerperformedhash/codeinspection,nojobs/modelcomputation.
