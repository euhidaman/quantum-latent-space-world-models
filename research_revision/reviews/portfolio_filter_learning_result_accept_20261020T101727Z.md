# F2 learning results — ACCEPT evidence, competence gate FAILED

UTC:2026-10-20T10:17:27.420904+00:00

Producer `6b81f894d407b203f236f6925ef35edb197b1d704fa3817ec776de8271ef02fa`, audit `4bc00699fd6cfea9344feed453f8ad2d75bdc7bcf3d5353b05a64fcdd439fd7d` bound in sidecar. Both reports equal scratch originals; all18source hashes perpackage and all28producerartifact hashes matched. Scheduled audit verified12distinctfits×500updates,pairedbatchstreams,initialseedidentity,checkpoints,allprimary/secondaryarrays and controls. CPU/GPUmaxprediction2.67564e-14,independentmetricmax4.44090e-16,belowfrozen1e-9. Sharedmodelreplay is integrity, not independentimplementation. Reviewerperformedhash/JSONinspection,no modelruns.

Observed primaryoracleKL HQMM3=.199817/.215446/.231754;Classical9=.551961/.523938/.526926;Classical4=.509696/.546286/.533976;GRU8=.233846/.236191/.238817,uniform=.808655. BothdeclaredclassicalcompetencegatesFALSE (medianKL must≤.1). Preserve this failure. HQMMminusClassical9 mean−.318602,seedSD.029801;HQMMminusGRU8 mean−.020612,seedSD.013483,pairedseedmeans−.034029/−.020745/−.007063. These are observed configuration contrasts,not a coherent-mechanism attribution. Conditionaltrajectorybootstrap excludes training-runpopulation uncertainty; reuse ofdevelopment is exploratory.

InitialtwohistoryTVsum HQMM=.0748–.1300 vsClassical9=.0000221–.000365;finalHQMM≈17.97–20.39,GRU≈18.93–19.97,Classical9≈1.69–2.06. Thusdifferentinitial/learnedmemory is measured,not controlled. Thisprobe is oneoperationalhistorypair,not generalcontraction or fullstatecapacity. HQMMsteps≈.0263–.0269s versusGRU≈.0152–.0153s. LowerKLdoesnotestablish resource dominance. GeneralizedHMM learningfailure doesnotdemonstrate HMMrepresentationinadequacy, especiallywithknown8stateoracle.

Job24654197COMPLETED/0:0,137s1H1002CPU8GiB; audit24654475COMPLETED/0:0,31s1CPU8GiB. F2cost.038055555556GPUh/305CPU-seconds=.084722222222CPUh. Globalspent.346111111111GPU/1.103611111111CPU,remaining3.653888888889GPU/10.896388888889CPU,noreservations/unaccountedjobs. F2complete; no inference of visualtransfer, protectedgeneralization, quantumadvantage or main-trackreadiness.

## One next hypothesis: ordinary parity memory explains much of the learned contrast

The specifiedclassical dynamics obey x' mod2=(x+a−1+odd)mod2: actionindex1togglesparity;indices0/2preserve. This derivation is independent of scores. Highestpriority nextdiagnostic is the proposedparity-onlyclassicalpredictor plus exactKLchain-rule decomposition of allsavedpredictions, before furtherquantumscale-up. For oracleq,modelp and group z=y mod2:

D(q||p)=D(q_z||p_z)+sum_z q_z D(q(y|z)||p(y|z)).

Use groups{0,2},{1,3},strictlypositiveprobabilities,frozenalltrajectory/horizonreductions,verifychainidentity numerically,and reportboth components for everyfamily/seed. This directly distinguishes paritymarginal error from conditionalwithin-parity prediction. A parityfilter is exact for itscoarsenedparityobservation model,not necessarilythefullBayespredictor given the completefour-symbolhistory. Similaroutputscores/TVdo not identifyinternalmechanism. KeepF2gatesunchanged.

F3draft's2parametercorrect-topologyclassicalfit is legitimate only as a separately labeled privileged-structurelearnability sanitycheck; nohiddenstate/oracletrainingtargets, fixedtrainonlyobjective, no devselection. It cannot replace matchedgenericcontrols or diagnosewhyClassical9optimizationfailed. If includedwiththeparityquestion,freezeitsseparate role,cost,steps and conditionalinterpretation; successdoesnotprovelearnedHQMM/GRUvelocityinference. Proposed0GPU/.15CPUinclusive programme requires exactdesign/code/auditreview,not blanketacceptancehere. No newdownloadneeded. Reviewerdoesnotrequestadditionalbudgetalreadyinsideportfolio.
