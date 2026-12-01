# Observable-aware compression primary-source review — ACCEPT with precision notes

UTC: 2026-10-20T16:21:13.595767+00:00

I read the two primary HTML versions directly. This review concerns only the latest observable-aware additions, not all historical rows in these evolving literature files. No model/data/code download or numerical workload occurred.

## Kim–Jeong–Oh,2609.18246v1

The notes correctly attribute coupled state/observable truncation. Section3 Eq1 penalizes contraction error plus Hilbert–Schmidt target-residual error; 'state/operator norm regularization' should mean that residual penalty, not raw operator weight decay. Section4 Eqs2–3 gives an exact decomposition and product-residual bound. The second-order rationale is conditional on small residuals, fixed length and a nonvanishing comparator first-order contribution; it is not a universal monotonic improvement theorem. Section5 uses nearest-neighbor circuit operations, a selected observable and equal bond dimensions. Equal bond dimensions do not establish equal computation: backward representations and optimization add work. These details support the local note's bounded interpretation. [Primary §§3–5](https://arxiv.org/html/2609.18246v1).

## White–Zaletel–Mong–Refael,1707.01506v2

SectionIII's truncation preserves trace and specified overlapping reduced operators, implying preservation of observables on up to three contiguous sites during truncation. This is stronger and more specific than merely favoring local observables in a loss. It is not preservation of arbitrary future predictions through subsequent dynamics. SectionIV explicitly says its reported positivity diagnostic does not imply positive semidefiniteness. The matrix/source note's refusal to transfer a PSD guarantee is therefore correct. The thermalizing-chain experiments do not supply a filtering benchmark or a learned-dynamics guarantee. [Primary §§III–IV](https://arxiv.org/html/1707.01506v2).

## Portfolio inference and next decision

Generic query-aware tensor approximation cannot be claimed as new. Neither prior rules out a useful adaptation to causal recurrent positive beliefs, a better cost/error tradeoff or a carefully supported integration finding. There is no need to require fundamentally new quantum mathematics. Conversely, a renamed loss or constructed hard regime alone does not establish a practical contribution.

For any later adaptation, freeze which future actions/queries are legitimately supplied at compression time, count backward-query construction and refinement work, and evaluate queries not optimized plus full-state/recurrence effects. A full-trajectory sweep in a circuit calculation does not automatically define a causal online filter. These are prospective fairness requirements, not a veto or a new experiment approval. Current J2b interpretation remains dependent on its independent audit. Next review: J2b terminal evidence, or a concrete adaptation package when justified.

## Local snapshot hashes

- `/home/euhid/qiwm_nibi/research_revision/literature/source_notes.md`: `a36b6ccbbdf64f05d95019c79d9f85e5d02075effea4c8176d9f1097a5679672`
- `/home/euhid/qiwm_nibi/research_revision/LITERATURE_MATRIX.md`: `d5f805c3ce241ab0098b5b96465bb2c0932aa25b3bb7dd24e1093f1ef8d7ce94`
