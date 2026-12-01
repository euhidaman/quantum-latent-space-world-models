# REVISE — two narrow J4 source deltas before freezing

UTC: 2026-10-21T04:49:22.947726+00:00. Reviewed hashes:

- PROTOCOL.md: `d14abda7fdf3714606bcb655bd2b31756a2df282479fbf440db4d06a6a9fd827`
- core.py: `09aedf7dec3dc53547bc5fbc7bdf3569ba9e2689a5e218412008bdb7e1949e63`
- process.py: `36bd8f8f2ec714719896368fc6c5362cc41eb47f07280253a81a244dcf31e3de`
- replay.py: `56a1565bea9aea398f49fb8f0a9b7b756afaca9bcdadcacb455432d4aaef4500`
- audit.py: `3f7d607f594065f331ff4a793c7c8ebfaf674f11aa1d1d6652f2f0993502f481`
- evaluate.py: `78615230f2980825c6b85ec095ebe7c48d37caadb4054800f14a1afc045e53fe`
- runtime.py: `14a079dddc301eecfe354da9a83d0a29928e873bc4e7c517aca0968be31f740f`
- build.py: `941b7cd5b8892ed1fa26c431ae83e3b22c4590535c48b27d9be9f591a03350f8`
- register.py: `8491ab2185597b3f3713986af77cc7841faf4cc00fc5baa2326d9dcc2d18f1b8`

Mathematical/source review finds the TT-SVD recurrence, independent contraction/projected-carry/spectral-tail audit, root2 double-core construction, tree factorization with zero rows, exhaustive spanning-weight check and saved-query reductions consistent with the accepted design. Paired J3 input/provenance paths and no-new-learner scope are preserved. Two correctable details remain:

1. Replace duplicated product/top32 timing entries with one joint control-preprocessing interval. The shared helper also computes discarded top8 and uniform, so neither duplicated entry is the isolated cost of the named arm. Use explicit unmeasured/null or omitted per-arm entries and audit the timing schema/label; do not imply an additive or per-arm comparison. No new timed experiment is needed.
2. Add the promised internal TT gauge-invariance fixture alongside global sign: apply a fixed well-conditioned invertible bond transform and its inverse to adjacent cores, then verify independent amplitude contraction and decoded probabilities unchanged. Do not demand orthonormality from the deliberately transformed cores; the production spectral audit still checks canonical left factors. This is a small correctness fixture, not a research arm.

Existing finite/schema, source/reference hash, quota/prewrite cap, logging and accounting guards are appropriate. Once these deltas are resolved, source acceptance can precede immutable evaluator review. No numerical workload executed by reviewer, no submission accepted and no new scientific comparison requested.
