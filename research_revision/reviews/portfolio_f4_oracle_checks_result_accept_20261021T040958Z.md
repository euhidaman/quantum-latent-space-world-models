# ACCEPT — F4 correctness/profile result only

UTC: 2026-10-21T04:09:58.057125+00:00. Independent bounded reviewer; no numerical workload rerun.

Job24720896 report SHA256 `ef5075fe4942f97d2547b509d0796206eaed2aac5ac0ae44c55f2840ab6797c2`; manifest `7252f2390840df72112c73687fbea489f7e7509a0812f67eb9eaf08fc4a7c77b`. Rehashed all20 immutable source bindings and all11 reported output files, including eight actual profile checkpoints. Read source assertions, report, stdout, allocation check, terminal accounting and current ledger. All hashes match. Runtime allocation and terminal receipt bind euhid, approved CPU account/base partition, one CPU,4GiB, zero GPU, COMPLETED0:0,61 allocated seconds. Ledger charges61/3600=.0169444444CPUh, releases reservation; nested .20CPUh remains .1830555556CPUh.

Observed report: four finite-difference checks pass (largest absolute discrepancy below7e-10), independent NumPy/Torch metrics, tie/shared selection and batched/solo Adam checks passed in the recorded execution. Actual100-step four-arm profile outputs passed the shared independent audit, eight checkpoints. These are runtime assertions supported by archived outputs; I have not independently rerun tensor arithmetic. Profile uses fixed TRAIN rows, not development score selection.

Four100-step times2.05558/1.99679/2.17233/1.48256s, complete postprocessing1.15296s and independent profile audit1.22961s give the frozen whole-minute fit request240s and audit upper14.7553s<=80. Runner36.5433s and peak855116KiB fit the120s/4GiB allocation. The projected fit and audit remain uncertain estimates, not completed full-run evidence. Requested240+120 future CPU seconds plus61 spent =421 seconds, within720-second stage ceiling.

Accept the passed correctness/profile report as the prerequisite for preparing the exact fit package. This does not accept an unseen fit package, any full optimization result, or a passed F3 numerical gate. Existing F3 failed-qualified disposition is preserved. Next action: review the exact240s CPU fit package; no additional hypothesis or scope change.

Next review: new exact package or actual state/result change; no active job shown in this gate's accounted record.
