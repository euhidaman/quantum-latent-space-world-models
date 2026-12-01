# J2a corrected source — bounded delta review

UTC: 2026-10-20T15:45:23.442120+00:00

**REVISE two small integrity issues before freezing.** Scientific design remains accepted. The prior major findings are addressed: independent vectorized transition, exact case grid and trajectory regeneration, particle RNG replay, finite-array/metadata checks, TT shape/canonicality and bounded independent SVD fixtures, source/provenance/terminal-accounting checks, mask/prefix/action fixtures, storage guard and retained partial failures. No numerical workload was run by this reviewer.

1. Producer particle arms report propagation_seconds=0 and compression_seconds=0 because neither accumulator is updated in the PF branch. Record the actual propagation/resampling timing, or label this split unavailable. A combined nonzero update time does not make the false zero components acceptable.
2. Complete the supporting schema/resource audit: exact forecast shape (12,2,n,4), exactly seven metric arms, and exactly one diagnostic for every (arm,t) in eight arms ×24 steps. Recompute cheap reported zeros/minimum, coefficients/factor bytes, dense posterior bytes, particle live/packed bytes and retained/artifact byte counts from saved arrays rather than merely accepting finite producer values. Require finite nonnegative timing metadata. This prevents broadcasting, duplicate diagnostic entries or extra/missing resource fields from silently passing a claimed exact audit.

These corrections do not change the process, arms, loss, ranks or decision rule. Source/protocol acceptance may follow after the corrected delta is inspected; immutable exact-package review is still required for submission. Existing numerical tolerances remain prospective and unchanged.

Reviewed current bindings:

- PROTOCOL_DRAFT.md: `6183ac1d51a6a9536579ae6bb2184501bf50af26c53c165c3277e6c303b3b9a0`
- produce.py: `d876458ec5fb2034b4c208fa83f8ce86dba8de66b8a021dd9c68b4c235458b92`
- audit.py: `8e080497daa6378f6ee89dbf1b877c445f1694368713c0d390a72c7db9e8e848`
- build.py: `77bc3dde40a81ca602ed2781f8b139b189ec0c1e71619ad0275643618e6d22f7`
