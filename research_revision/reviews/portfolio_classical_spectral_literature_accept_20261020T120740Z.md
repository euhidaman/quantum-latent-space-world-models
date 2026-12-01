# Classical spectral alternatives — ACCEPT with scope clarification

UTC: 2026-10-20T12:07:40.639216+00:00

Scope: substantive12:06UTC additions only, not endorsement of every historical status sentence in these evolving documents.

- `literature/source_notes.md`: `3fc6c46898e5bb4b14e8ae9e359db4976ba705e1b2f187c5c7f76f64e4b0d07f`
- `literature/bibliography.md`: `215159e99e6008dcef2c42dfa9a6cfd8c0093232eef0ab6b6e2b63eab016c7ed`
- `literature/claim_ledger.md`: `6d085bad37dd89822e49b7e1d56022379ebc846e3b88ec2f1c6f732cd6dba312`
- `LITERATURE_MATRIX.md`: `5e307ef486eca6899f6674ac2eb600682e021d5e4d535f6ccc1acda758d49bbd`

## Independent primary-source check

Hsu–Kakade–Zhang v6 Condition1 requires positive initial probabilities and full-column-rank emission/transition matrices. Lemma2 establishes the observable subspace under these assumptions; Theorem6 depends on nonzero singular values. The paragraph immediately after Condition1 explicitly permits multiple-symbol statistics, while stated results use single symbols. Thus our4-by8 emission matrix cannot satisfy that single-symbol condition, but this is not a spectral-learning impossibility. Block statistics need adequate rank, conditioning, action-intervention semantics and sampling assumptions;256 masked controlled trajectories do not automatically meet the theorem. [Primary v6, §2.3/§3.1/Theorem6](https://arxiv.org/pdf/0811.4413v6).

Jiang–Kulesza–Singh Eq4 describes spectral PSR construction; Eq6 rectifies whole-sequence scores by absolute value and normalizes over sequences. Contrastive-divergence refinement and ring examples support the classical learning alternative. This objective is not our normalized masked marginal score. Their ring example's four allowed observations per state must not be confused with our globally four-symbol alphabet. [Final AAAI paper, Eqs4/6 and Figure1](https://ojs.aaai.org/index.php/AAAI/article/view/10270/10129).

Hefny et al. §3 explicitly uses intervention by future actions, predictive extension and conditioning; §6 specifies10 seeds, selected dimensions10/20/30, and additional initialization trajectories. The stated classical overlap and the need to count data/tuning/window resources are supported. Its RL outcomes do not establish performance on our categorical task. [Final ICML paper, §3 footnote2 and §6](https://proceedings.mlr.press/v80/hefny18a/hefny18a.pdf).

## Interpretation

The new entries correctly distinguish source-supported constructions, the elementary rank deduction, and unverified local effectiveness. Generic normalized predictive memory, action-conditioned belief updates, and spectral-plus-gradient learning are established classical mechanisms; none supplies a new quantum novelty claim here.

The statement about a new family/objective applies to adopting these PSR algorithms directly. It is not a theorem that all spectral initialization must change the model family: a separately justified recovery/projection into positive C9 parameters could preserve its subsequent architecture and score. The source notes already allow such a justified positive projection. Its estimation data, structural assumptions and numerical treatment would need to be recorded; it is not the same intervention as data-independent retention initialization.

No correction is required for acceptance of the current qualified additions. No empirical PSR failure/success, exhaustive-baseline coverage or faithful reproduction is implied. This review read the primary texts and existing project notes only; no model, dataset, numerical workload or external upload occurred.

Next action remains the already queued F4 duration result and audit. Do not select a spectral sweep or assume a new initialization experiment solely from this literature review. Any later single-factor retention diagnosis remains conditional on that evidence and its own frozen package. No extra hypothesis or execution acceptance is issued. F4 periodic review remains12:27:06UTC or earlier state/result change; no redundant scheduler query was made here.
