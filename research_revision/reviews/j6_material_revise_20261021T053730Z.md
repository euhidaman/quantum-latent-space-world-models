# REVISE — J6 explicit resource evidence and metadata

UTC: 2026-10-21T05:37:30.675934+00:00

- PROTOCOL.md: `7778e25ec01ada1bfe55fd4b406ff416bc6e5630ee9c9cce0613ab20e6836ddf`
- reduction.py: `4f665f1695abe5f0bf268a126ad983582fcaa66ea0bd4f0649688c83e6eb4b8d`
- inference.py: `b897a11f8ae0da0bda48a2e2fc85e89b2a27104e2d30d7080918dda3807313c0`
- reference.py: `c5fd3999c305437c12e2e4fe8f5fb8325fe19d0f1a96f638f399bd840c865133`
- independent.py: `47837de03bfc64750892aaf86f12d9c31d4042870251af53db4ade7b8691d1ee`
- evaluate.py: `808bb3f42906ddc8c260b10607bfcad929308c7a6713c4be5cb9dce8305712db`
- audit.py: `2a7ef1e3ce1dba561f0f2d026cee7c865e67d42279ef80ef51b494b640e30612`
- runtime.py: `3b053cce22b6ae31a3fc2d9f45503bc13df8065538a3ec2921712f8f73a39f6c`
- build.py: `95106ed22c679d70dadc30ddfaf0b880067b97a1af2ba1541f6bf9a4acc712c6`
- register.py: `825fad6fd18c1dddd85d9f5c86cc52e51886c9bb729893971f2691be2ec956c7`

Two narrow implementation gaps remain before freezing; no new scientific arm or numerical workload requested.

1. The accepted design promises explicit SVD/contraction temporary sizes and pre-allocation guards. reduction.py records shape/error/seconds only. Save and audit the calculated/actual sizes of each SVD input/output and diagnostic Gram allocation, with pre-allocation bounds; expose the largest explicitly tracked array separately from retained state and processRSS. Account for thinU,S,Vh and output buffers; do not represent an individual-array maximum as summed peak workspace or library allocation measurement. The current reduction timer ends before Gram verification; label this scope and keep whole-run/allocation authoritative.
2. build.py created_files is inherited J5 metadata listing sensor_checks.json, whereas J6 writes extras.json and timings.json. Correct that output declaration before exact package review.

The numerical construction appears consistent: physical-label flattening, thin-SVD factors, fixed skip, retained zeros, and post auxiliary min(k,LR). The independent auditor verifies local Grams without relying on SVD vectors, reconstructs PRE by independent action/count loops from preceding POST, enforces exact initial controls, and compares dense/reference observables. Supplemental rank-deficient/gauged/full-density/fresh-action fixtures and cyclic1080 raw timings match the design. inference.py is byte-identical to accepted J5 core b897a11f... . The1e-10 threshold, finite/shape checks, target rehash, scoped registration,120s1CPU4GiB request and no-lossy-fit boundaries remain appropriate.

No algebraic defect identified by inspection; this is not runtime evidence. Once resource diagnostics/timing scope and output metadata are corrected, provide stable sources for material acceptance then exact package gate. No further research direction selected.
