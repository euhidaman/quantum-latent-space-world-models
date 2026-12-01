# F1: instrument correctness/profile passed, independently accepted

This is a new observation-conditioned density-filter implementation, not the old unitary visual predictor or the accepted auxiliary pilot. It uses a deliberately specified classical hidden-motion simulator and categorical outcomes. No visual encoder, Wall training, benchmarkSOTA or planning evaluation occurs here.

GPUjob24653688 COMPLETED27allocatedseconds,1H100/2CPU. CPUaudit24654045 COMPLETED23seconds/1CPU. Total.0075GPUh/.021388889CPUh, no failed executions/retries. Runner11.906s, audit1.228s. Immutable source/run/report/accounting paths are in pilot_budget.json and runs/portfolio_filter_{profile_20261020T095218Z_e5d57706,audit_20261020T100110Z_d4c7314b}.

Correctness: completeness4.44e-16,trace1.33e-15,min sampled densityeigenvalue.00556,real-blockmap/likelihood5.55e-17,classicalKrauslift1.39e-17,directionalgradienterror1.64e-11; maskedtargetinvariance andcausalprefixpassed. Independent8stateNumPyoracle agrees16stateTorch within6.67e-16. Allfour finalcheckpoints CPUreplay max4.44e-16; regeneratedsampleddata/seed/mask exact, all9tensorartifacts verified. This validates implemented finite fixtures, not arbitrary sequences or optimizer convergence.

| Arm | Raw real parameters | Intrinsic stateDOF / storedreals | Mean trainingstep |
|---|---:|---:|---:|
| HQMM3 |450|8/18|.025125s|
| Classical9 |981|8/9|.016168s|
| Classical4 |196|3/4|.017656s|
| GRU8 |476|8/8|.015956s|

HQMM is approximately1.55×Classical9 and1.57×GRU stepcost in this tinyFP64profile. Memory and all20step timings/arm are retained in producerreport.25fixedbatchupdates includingwarmup produced finite gradients and weightchanges; these traininglosses are engineeringchecks, not generalizationevidence. Checkpoints will not seedF2. Informationhistory is matched but initialization/decoder/geometry differ; equal stateDOF is insufficient fairness.

Next: finite paired-seed learning feasibility with exactoracleKL, strongclassicalcontrols and measuredinitialmemoryresponses, followed by outputaudit andindependentreview. AnyHQMMadvantage still needs a retention-matched mechanismtest. Standardvisualbenchmarkintegration and a novelcontribution remain missing.

Independent final acceptance: reviews/portfolio_filter_profile_result_accept_20261020T100455Z.json.
