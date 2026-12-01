# ACCEPT — corrected J7 material implementation for freezing

UTC: 2026-10-21T06:28:14.286088+00:00

- audit.py: `d77891123b6cc539f70f227303b415a5e6104ffe8994655aa30c9bf3eb3ff33e`
- audit_case.py: `78428fc056affdcaf75437d5911354f10fc0e3af5888d5daab11dd72d7015714`
- build.py: `af4eea452fce827b083fb761fbb5451c24cb4afce867eef194a7fe733cdbbbc3`
- data.py: `7e24575d3e6616661ce8019dfc9c2ac8acff6a63f6a8e65632119737cce4d61f`
- diagnostics.py: `84ccb700d28c73f9b686e7436c63627ccc554b48dc3a2a80c3eff8ac0ded7ff7`
- evaluate.py: `8458922d19039cbe1deab0db4da12e4488788be1241c7183780ca500aae65c24`
- exact_reduction.py: `1456d2a4da7f3d472af5cd3013a157764e2b7b4cf48f76c69c83f1314d81c1df`
- experiment.py: `3cad054f7cbe675e4999ad8f7506e9a4556879264e6eef2127b0afc6c572991b`
- j3_reference.py: `36bd8f8f2ec714719896368fc6c5362cc41eb47f07280253a81a244dcf31e3de`
- mixture.py: `34cba44f34b03c9d5fd33309759054b1cd1d8ba26e438733e024bfec8af7b2b5`
- profile.py: `f788380be7ed4d6b86734cfc36ef18bc9cec2e3594cffea5601fb69a2fdcf8dc`
- records.py: `c95be75ed3438b357fba8e1001ecfdd011201fb89cc8203e85fd781e02e61d12`
- register.py: `60c48f1473d8d0b308ab6970ee69378559463084252305f927cc3ddd0b8c59f0`
- runtime.py: `7428e0bd4835cffdd19f8bb57832f0dc3d3643ced7f8a181ffd3aa380ba6d2df`
- tensor.py: `cc5a98144a50caefa2dad6a531f814a432eae7d3e01578788e41d727415889dd`
- tensor_inference.py: `de70a559ce509bd19955f967d060da5b46d436eac0c9ecc2c608dc8e39fe5c0d`
- verify.py: `7961c1f78e6e577824e23980e9e29323a1e2f57a5b6842098b9e01624497e660`
- PROTOCOL.md: `68084c85ecd9dfc776f07ece93f5e71bb774c797a17db93618ef4f6f7e67f8bb`

Material findings061917Z are resolved for these stable hashes. Reviewed all changes and parsed Python syntax without importing numerical modules or executing research code. This is acceptance to register/freeze the profile package, not a submission or result gate.

Audit now binds loaded n/seed/condition to the exact expected192 identity sequence; aggregate helpers enforce the sequence. J3 schemas match the accepted generator's array shapes and dtypes. Trace/state schemas, contiguous identities and actual used-key sets reject unused/missing arrays; independent auxiliary Gram/shape/skip/byte checks, rank/capacity checks and operation/readout work-count ledgers are included. Selected singular subspace checks still permit legitimate tied-basis differences while requiring spectral optimality and reconstruction. Independent sensor/action probability paths remain separate from producer updates.

Resource admission measures natural and structural fixture write/hash/reload, uses conservative byte-plus-member scaling, includes target rehash and full-size aggregation/serialization timing, and separately extrapolates producer and auditor costs. Structural maxima and all five arms remain fixed. The duplicated compact metadata used to time summary code is explicitly non-scientific and never an experimental result or data-selection rule. No complete comparison is admitted from an incomplete profile.

The512MiB bound is now correctly a retained numeric trace limit, not a total-workspace claim. Archive-size checks precede loading; process address space is restricted to3GiB under4GiB allocation, including simultaneous copies and opaque allocations, with processRSS reported separately. RLIMIT_AS is a hard virtual-address-space limit rather than an estimate of resident usage; a resulting allocation/import failure must be preserved as admission failure. Current output limits and1GiB projected full-output gate remain fixed.

Failure-context hooks cover case/arm/operation/phase/site, finite/shape/error/tolerance values and traceback locals, with flush/fsync before process exit. General exception handling can replace the first failure_context file with a bounded traceback description; assertion messages preserve comparison values. This is materially more diagnostic than an unlabeled aggregate assertion, and does not change numerical tolerances. Runtime timeout/report behavior and no automatic retries remain.

The profile120s oneCPU4GiB/80s runner request is accepted as the proposed next package for exact review only. It may fail to complete or reject admission; do not reinterpret that as permission to drop cases, expand caps, or request900s automatically. Full evaluation/audit requests must follow the measured gate, exact-source binding and separate reviews. The0GPU/.60CPUh proposed inclusive milestone remains inside the cumulative global authority; no resources have been reserved by reviewer.

No additional scientific arms, optimization, rank search, input data or family-level conclusions are introduced. J6 exactness enables this bounded recurrent question but establishes no practical/quantum advantage. Preserve support-failure semantics and exact classical comparison. Freeze these files and obtain exact immutable profile-package acceptance before the parent's fresh preflight/reservation/submission.
