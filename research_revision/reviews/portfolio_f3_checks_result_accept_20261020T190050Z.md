# F3 correctness/profile result — ACCEPT

UTC: 2026-10-20T19:00:50.287831+00:00
Job24686619, checks manifest48f8fa215d3006a24446aafc9d5730829955c7e0632149e2ef24cf3a1f8482bc.
Report SHA256: d68ac013aa633d6bec5f0e4265c428617d83fe5405eb8d753aaa13942ca1d416

Reviewed report, phase log, allocation receipt, terminal sacct receipt and reconciled ledger. Independently rehashed all21 source bindings and all5 created artifacts, including data.npz. No inference or numerical workload rerun. Scheduler receipt shows euhid/Lajoie CPU/base, COMPLETED0:0,28allocated seconds,1CPU4GiB1node,0GPU; charged .007777778CPUh, reservation released. It agrees with the recorded job/manifest and exact allocation guard.

Recorded checks pass the prospective thresholds:256/512 grid meanTV7.89887e-10/max8.44052e-8, FP64 recurrence2.08167e-17, real/complex readout2.22045e-16, translation4.44089e-16, gradient relativeerrors<=8.32586e-9. Logged prefix and hidden-observation differences are exactly zero. Deterministic projection beats uniform in all4 TRAIN conditions. These are checks of the frozen fixture and implementation, not learned performance, memory necessity or exact continuous-process inference. Checks performed only disposable timing updates.

Independently recomputed the compact timing formula from reported components: complete producer CPU surrogate184.729339s and distinct audit surrogate86.528241s, both admitted. Runner13.1035s and allocation28s include observed import/setup overhead; peakRSS1,049,296KiB fits4GiB. The chosen prospective fit240s with210s guard is consistent with the frozen measured-rounding rule. CPU surrogate plus margin is a resource justification, not guaranteed H100 timing.

All sampled data/reference arrays remain subject to the later independent saved-result audit; hashes establish artifact identity, not an independent reviewer rerun of their numerical contents. No scientific C1/C2 result exists yet.

Next gate: separate exact fit package review; thereafter terminal fit and mandatory independent audit before interpretation.
