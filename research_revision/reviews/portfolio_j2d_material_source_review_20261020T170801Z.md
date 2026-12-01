# J2d complete material source — REVISE

UTC: 2026-10-20T17:08:01.752056+00:00

Scope: prospective producer/auditor source inspection. The earlier checks-only exact ACCEPT remains valid. No numerical workload was executed by this reviewer.

## Required narrow corrections before freezing

1. Enforce an independent complete saved-array schema, especially fixed rank-2/rank-4 core dimensions, floating/integer/boolean dtypes and integer selected-step bounds 0..32. Current array_shapes comparison is a comparison with producer-declared metadata, and verify_svd derives its accepted rank from saved cores. Explicitly bind the declared representation instead of accepting any saved optimal subspace rank. Check the initial/best core and tree schemas as well as masks, actions, probes and curves.
2. Report and independently recompute native storage for every arm: root2 and both refined arms, root4, tree probabilities plus topology, and dense oracle. Keep native state distinct from the dense implementation/workspace, optimizer/transient buffers and retained artifact bytes. The current producer reports only one rank-2 count and dense posterior bytes; that is insufficient for the protocol's resource-context comparison.

## Accepted aspects / remaining gates

The own-prior recurrence is explicit for all six arms. Oracle posteriors are not inputs to the compressors. Independent probes depend only on fixed case/time seeds, while actual future actions are used only by final forecasting. The masks are paired on regenerated trajectories, and the primary reduction averages masks within 12 trajectories before three seed-block means. The useful-adaptation threshold is implemented in the stated direction, with all three seed differences negative.

The auditor reconstructs action/state/sensor streams, uses separate forward transition/query contractions and explicit Adam, verifies initial SVD subspaces without requiring gauge equality, and replays from the exact saved initial gauge. Best candidate selection is checked against all 33 saved losses; candidate density and objective are compared to the independent replay. Gauge-sensitive optimizer paths are therefore treated correctly. It also rebuilds tree projections and evaluation forecasts independently. Source, allocation, accounting and output hashes bind the dependent target; the builder additionally binds the four profiled numerical helpers to the passed check snapshot.

The measured checks workload is still pending. The later exact producer admission must require passed profile admission and verify complete producer/audit workload against it. In particular, independent per-case SVD verification, tree checks and final metric aggregation are additional wrapper work represented only by the timing margin/reference allowances; runtime estimates are not guarantees. Any failure must remain recorded without automatic scope/time expansion.

This is an algorithm-adaptation test, not dynamics learning or a quantum advantage test. No new experimental hypothesis is proposed by this source review. Next review: corrected source and then exact dependent package, after the check result is verified and accounted.

## Exact inspected hashes

- `PROTOCOL.md`: `c1db190a079f3e0dbc043af0589ca05e771578effae93b6d9a1f2cca0a5514b8`
- `produce.py`: `f59d76cf5e661e3a80069410e44ee61fba903bc9c94a2bc07ef3ac0a247d3e8d`
- `audit.py`: `87f03cb7e935e00e50bb06987fd2b80ba4c1064545de4b34d9be7f263788478d`
- `build.py`: `21d77a3380db73eb5a9b745612e411477f58e5beaf11633321a6b134614ddd66`
- `io_guard.py`: `2baa33e1a54c8505ce397cf606f747a054a7ea658a111ec66372b1f04abbaba0`
