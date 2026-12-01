# D1: learned local quantum-inspired dynamics — prospective design

21 October2026. New dynamics question under updated user brief; no rerun or rescue of F3/J7/J9. Synthetic classical system mechanism/learning comparison, not a realistic visual benchmark, uncertainty model, planning or SOTA result. Same global4GPUh/12CPUh. Review before implementation/submission; no new assets.

## Hypothesis and alternatives

On a driven interacting oscillator chain, a learned local unitary circuit with adjacent entangling terms improves action-conditioned rollout error relative to its identical circuit with edge terms removed, while remaining competitive against classical norm-preserving and gated recurrent controls at measured costs. Failure alternatives: interaction terms are unnecessary at this horizon; objective/decoder/optimization dominates; a classical nonlinear or orthogonal core is more suitable. Full dense unitary interactions were already possible in earlier cores; novelty here is an untested locality/learning bias, not newly adding interaction capacity to that family.

## Classical process, information and splits

Four oscillator coordinates q and momenta p on an open chain. qdot=p; pdot=-omega^2*q-.1*q^3-.6*L*q+a, omega=(.8,1,1.2,1.4), open-chain graph Laplacian L. Deterministic classical force law, no quantum teacher. Sample initial q,p independently Uniform[-.5,.5]; actions independently Uniform[-.5,.5]^4, held for4steps.64steps, dt=.1,4RK4substeps perstep,FP64. New independent generator streams: TRAIN81001,512trajectories; calibration81002,64; development81003,128. No rejection or condition chosen from outcomes. Observation is all8physical coordinates at the current time, not image or latent simulator secrets. This explicitly avoids a false partial-observability premise. No protected confirmation split generated/accessed. All are exploratory development assets.

Learned world-model pipeline: normalized observed8vector -> common learned64-wideSiLU encoder ->32real latent scalars -> action-conditioned recurrent core -> common fixed39quadratic projective features -> common64-wideSiLU decoder -> normalized8vector prediction. Initialize once from each training window; no future observations/teacherforcing/residual physics shortcut in rollout. Normalization from TRAINstates only, allarms identical. H0decoder supervision tests shared representational competence; not a claim about DINO. Existing frozen DINO remains an approved future visual interface, unused here to isolate dynamics. V2centroid remains stronger on its task.

## Arms and equations

Represent32real scalars as psi inC^16, normalized at initialization. Quantum state is a four-qubit latent ray; physical oscillators are not quantum systems. Readout:12single-site Pauli means and27nearest-neighbor Pauli-product means, normalized by norm²; no calibrated probabilities. Decoder is shared architecture/initialization, separately trained perarm.

Q-edge: one step is ordered local X,Y,Z rotations at sites0..3 then ZZ rotations on edges01,12,23. Each gate exp(-i theta(a)P)=cos(theta)I-i sin(theta)P, theta=.2*tanh(w dot a+b),15independent coefficient vectors. This is an exact defined discrete circuit, not exact exp(-i sum thetaP) or a claimed physical Hamiltonian integrator. Action only, no state-dependent generator. Small nonzero seededinitialw,b (.01normal), same sharedlocalweights between pairedQarms.

Q-local: identical initial state/local gates/encoder/readout with noZZgates. Its encoded state need not be a product; this is an edge-generator ablation, not proof of absent statistical correlations or no functional coupling. Fewer parameters explicitly reported.

O-full: real32vector, action-conditioned full32x32skew matrix S with upper triangle .2*tanh(Wa+b), Cayley step (I-S/2)^-1(I+S/2)z. All496directions; stronger/larger than Q's75raw transition parameters. Same state bytes/encoder/projective readout/decoder, no claim parameter equality or equivalent inductive bias. Qexactrealification is separate correctness test, not a learned competitor.

GRU:32hidden,4action input, commonencoder/decoder/projective readout (normalize only for readout; recurrentnorm unrestricted). It may use latent radial information for recurrence; report norm/state degrees of freedom. This is a stronger generalclassicalcontrol; no norm constraint added to weaken it.

Additional prediction controls: persistence, constantvelocity (physicalp), and TRAINfitted linear discrete state-space ridge with actions, iterated causally. These use the same observed state/action; structuralfeatures/priors and parametercost disclosed. No oracle physics trajectory is counted as a learned competitor. Exactphysicalreference is a diagnostic only.

## Learning and evaluation

FP32 training, noTF32/autocast. Adam lr in{.001,.003}, no weightdecay, gradclip1; batch32, horizon8, randomTRAINtrajectory/startuniform0..56, noheldoutaccess. Loss = H0mean squarednormalizederror + meanh1..8 normalizedMSE. Eacharm: two1024updatecalibration runs on seed81101 with identicalstreams; choose lower final calibrationh1..16meanMSE (tie lowerlr); noDEVused. Then three pairedfinalseeds81901/81902/81903,4096updates each with chosenlr, sameinitialencoder/readout and sampledwindows acrossarms. Fixedlastcheckpoint, noDEVselection. Training opportunity sameupdates, reportactualtime. Save every256updates train/calcurve,parameters,optimizer,RNG. Runtimeprofile uses distinctdata/modelseed, cannotselect scientificsettings.

DEV evaluation each128trajectory fromtime0, horizons0,1,4,8,16,32, everypredictedstep saved. Primary mean normalizedMSE overh1..32 andtrajectories, reportperseed/pertrajectory/horizon; q/pnativeerrorssecondary. H0reconstruction and initialversus rollout deterioration separately. Mean ratioQedge/Qlocal andQedge/bestclassical(O/GRU) reported; bestclassical chosenbycalibration beforeDEV. Descriptive pairedtrajectorybootstrap10000drawsseed82901, averagepairedtrainingseeds beforetrajectoryresampling; three seedcontrasts separately, notpretend384independentunits.

Prospective useful-mechanism criterion: Q-edge improvesQ-localprimary by>=10%in each3seeds AND meanprimary no worsethan1.10xcal-selected classical AND both classical/Qedge betterthanpersistence by>=25%inall3seeds. These are feasibility decision margins, notSOTA. Strong classicallinear/constantvelocity scores alwaysvisible; failureagainst them weakenspracticalclaim. H0 normalizedMSE<=.02 requiredforinterpretingdynamics alone; otherwisefailureconfoundedbybridge/readout. Optimization flag ifcalibration improves>10%betweenupdate3072and4096: no familyrejection orautomaticextension; inspectcurves. No posthoc relaxedcriterion.

Actioncheck uses separately generatedzero-action continuations fromidenticalDEVinitialstates (samephysics), notreversedactionsagainstfactualtargets. Comparepredictedversustrue interventiondisplacement, andzero-actionmatchedforecast. No planner run/controlbenefitclaim.

## Correctness and audit

Beforefit: independentSciPyDOP853 reference8fixed trajectories versusRK4 maxerror<=5e-6; independent RK4actionalignment; causalprefix/futureobservationexclusion; state/gate norms<=1e-10 FP64; exactcomplex-to-real forward<=1e-10 and gradient<=1e-8; independentNumPydensePauli circuit/readout; nonzeroedgegradients; globalphaseinvariance; order-sensitiveactioncompositionfixture. Oorthogonality1e-10; finiteGRUgradients. Recorddegreeso freedom, parametercounts, activesharedcaches/state/peakmemory.

Independent saved-output audit rehashesalloutputs, regeneratesdata/splits, replaysallselectedfinalandcalibrationcheckpoints withindependentNumPyprediction formulas, recomputesallmetrics/decisions. FP32savedversusFP64reference predictiontol1e-4+1e-4*abs(reference), metric3e-5+1e-4*abs(reference). Frozenbeforeoutputs; failurepreserved, no thresholdsearch. Doesnotclaim independentoptimizertrajectory reproduction. H0andallfailurespreserved. Noquantumnaturalgradient/dissipation/tensortruncation included inthisfirstcomparison.

## Cost and stopping

Inclusive stagecap1.25H100GPUh/2.75CPUcoreh fromremaining3.568888889/9.640833333, protectglobalclosure.02/.10. Proposed CPUchecks180s1CPU4GiB; GPUprofile180s1GPU2CPU16GiB; scientificfit bounded<=3600s1GPU2CPU16GiB; independentCPUaudit<=600s1CPU8GiB. Allfailures/preparationcharged; noautomaticretry. Profile32trainingstepsperarm plusfullDEVtiming/serialization, admitfullfixedprogramme onlyifconservative2xmeasuredextrapolation+120s overhead fits3600s andstage/globalbudget; otherwise revisecost prospectively ordecline, never silentlyshorten scientifictraining. Recordtimeguardrequest-30s; preservepartialcheckpoints onfailure. Estimateoutput<=500MiB, quota beforewrite. Fresheligibility/test-only, fullatomicreservation, exactreview andsubmitsingleeachjob. Profilemaycheckindependentarms together; concurrencyceilingsunchanged.

If outcome supports coupling butnotclassicalcompetitiveness, it is within-familymechanism evidence only. If inadequateH0/optimization, classifythatpipelineconfoundwithoutretiringfamily. Nextdirections (controlleddissipation/retainedmemory;geometry-awarelearning) requireseparateconcreteprotocols, notautomaticcombination orspending.
