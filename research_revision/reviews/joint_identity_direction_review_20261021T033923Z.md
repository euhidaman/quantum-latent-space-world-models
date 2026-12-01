# Joint identity memory: independent design and literature review

UTC: 2026-10-21T03:39:23.336433+00:00

**Verdict: ACCEPT as a bounded prospective direction; no executable experiment is yet justified or accepted.** Source SHA256 `a235c2f0eacfbd11e919c68785c0fcfd9d9d882524b1733e98c520504e3b4b73`.

## Algebra and what it establishes

The even/odd three-assignment witness is correct. For each identity, each position occurs once in either three-element support, hence all one-object marginals agree. Identity displacements into disjoint intervals make the unordered future configuration an injective function of the original assignment. The two joint future laws therefore have disjoint support (TV1), while one-object marginals and summed occupancy intensities agree. A product-of-marginals memory cannot distinguish them.

**Important additional limitation:** this is not a witness against pairwise joint memories. With three distinct positions, any two identities' positions determine the remaining identity. The even/odd pair marginals already differ, so an appropriate structured pairwise representation can distinguish this example. K=3 explicit assignment hypotheses are exact, as the note correctly states. The witness neither requires tensor factors nor demonstrates their compression benefit. It should remain an algebraic motivation, not the benchmark distribution.

## Practical causal contract

Identity-addressed actions are plausible for independently commanded agents with visually ambiguous identity, but the command channel must not reveal current association through extra telemetry, unique actuation signatures before the forecast origin, or hidden simulator IDs in detector output. Passive traffic data does not provide this access. Define whether commands target persistent actuator IDs, currently detected positions or inferred tracks: these are different information structures. All methods must receive the same actual command metadata.

Past probing actions may quickly resolve assignment uncertainty. A useful task must establish ambiguity from ordinary bounded motion/occlusion histories, and quantify how long relevant uncertainty survives before and after actions. Do not impose parity-conditioned posteriors or select only histories favoring tensor compression. With continuous observation noise, replace literal equality of noisy detections by a defined posterior ambiguity criterion; disjoint noiseless supports are not an empirical noise-robust effect size. Joint proper scores should describe finite cells or a normalized density on unordered sets with an explicit permutation convention.

## Controls and prior work

Exact small-system enumeration, top-K multi-hypothesis filtering with discarded-mass accounting, particles over complete assignments with a competent proposal/resampling scheme, and matching/message-passing or assignment-factor models are essential. Independent per-track particle filters are insufficient. Store and charge topology, hypothesis histories, detector features, transition expansion and contraction workspace. For Gaussian conditional motion, a Rao–Blackwellized assignment control is a strong ordinary alternative.

The new source notes correctly limit existing overlap. Liang–Meyer2203.09948v3 §§III–IV already combines raw shape/motion features with probabilistic association messages and approximate marginal inference; it does not validate this proposed joint intervention query or its resource tradeoff. [Primary](https://arxiv.org/html/2203.09948v3). Zaech et al.2202.08837v1 §4Eqs6–8 and§5 formulate constrained assignment costs and classical solvers alongside quantum annealing; this is assignment optimization, not evidence for recurrent belief-compression advantage. [Primary](https://arxiv.org/html/2202.08837v1). These are relevant predecessors, not family-level vetoes; neither exhausts classical multi-hypothesis tracking prior.

## One priority next action

Complete one **reachable-ambiguity and resource contract** before selecting a numerical campaign: specify bounded identity-addressed dynamics, sensor/command information and a joint future score; derive an exact small reference and compare its reachable support/tail mass with a top-K/structured-assignment representation and the proposed tensor-native update costs. If few hypotheses remain sufficient across the intended gaps, this identifies the useful classical solution rather than an obligation to invent a harder task. If many hypotheses remain operationally relevant and a credible tensor update avoids dense enumeration, a narrowly costed adaptation experiment may be justified. No numerical cost or submission is approved here, and this independent direction does not block F3 diagnosis.
