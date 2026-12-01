# ACCEPT — finite categorical likelihood/reference mathematics; design prerequisites remain

UTC 20261021T070429Z. Reviewed `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/observation/COMMON_LIKELIHOOD_CONTRACT.md` SHA256 `6caea8e78df423119b6c0f795d1ea53399a50354b234ade57e68af4c2bdc734b`. Mathematical/interface review only; no executable or experiment accepted.

## Valid statements

The coefficient of z^y in the product of individual miss/detect generating factors is exactly the unordered count likelihood, provided detections are conditionally independent given the joint state and detections have the declared noiseless cell location. Evaluating the generating polynomial at all z=1 verifies total observation mass one. For coincident objects, multiplicity is retained automatically; no independent labeled-observation product may replace the coefficient. Frame absence gives likelihood one only when the frame-availability mechanism is exogenous/ignorable. An observed zero-count image gives the stated product of missed-detection factors.

Independent per-object categorical dynamics preserve product factors within each mixture component. Conditioning on a particular detection assignment multiplies each object's factor by either d(position) times the appropriate cell indicator or 1-d(position). Summing these product branches gives exact finite categorical mixture closure before pruning. This avoids the Gaussian-closure problem of state-dependent visibility. It does not promise a small number of hypotheses or cheap exact inference. Dense state count grows as (number_of_cells × number_of_headings)^n; retained hypotheses and their per-object categorical arrays must both enter memory/cost.

## Required specifications before an implementation protocol

1. Define the initial heading distribution and any initial correlations, transition timing, turn/noise/translation rule and normalized transition probabilities. Initial ID/position observation must not silently reveal heading through renderer metadata or array ordering. Specify zero-evidence handling and do not quietly smooth an impossible observation.
2. Enumerate object-to-cell-or-miss assignments once each. Repeated counts must not multiply the same assignment by permutations of indistinguishable detections; a labeled measurement-index implementation needs an explicit combinatorial conversion to the count-vector convention. Include a two-coincident-object fixture to catch double counting.
3. Freeze whether future occupancy means physical occupancy or future detected counts, and define the identity-sensitive displacement event and common future command timing. Ground-truth labels may score a declared target but must never become inference inputs. Include histories with equal present occupancy but differing future predictions, rather than using identity entropy as a proxy.
4. Specify an invertible count renderer/parser including dynamic range and no saturation at maximum multiplicity. If the renderer produces the detection process before drawing, its occluder display must not introduce a second unmodeled visibility process. Raster nuisance or merged detections would require a revised common likelihood, not an informal visual claim.
5. Freeze grid/headings/object count, independent trajectories, query horizons, memory caps, practical ambiguity criterion and cost/profile bounds before outcomes. Count hypothesis weights, factor tables, labels and retained history as appropriate; report local omitted mass without claiming it bounds accumulated conditioned filtering error. Preserve reference-error tolerances and independent dense/hypothesis agreement.

## Decision value

The contract usefully resolves a specific causal/reference ambiguity. The image path is explicitly an interface test and adds no perception evidence. A bounded reference/competence gate could later determine whether joint predictive memory is actually needed at a stated practical budget, but this note alone supplies neither that evidence nor a distinct tensor mechanism. Do not add a learner, a particle comparator or another compression sweep by default. The single next design action is to freeze the missing finite task/query and resource specifications with a strong categorical hypothesis control. This work can proceed independently of J7; numerical selection should still be explicit and separately reviewed.

No numerical computation, job, download or source/output/ledger modification was performed.
