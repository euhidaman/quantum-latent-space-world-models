# J2c final dynamic-tree result — ACCEPT

UTC: 2026-10-20T16:48:30.680756+00:00

## Verified evidence

Rechecked13source bindings per immutable package, all49producer artifacts and the audit dependency artifact. Own allocation receipts bind exact manifests; terminal accounting shows24677941/24678300 COMPLETED0:0,approved CPU base,1CPU/8GiB/noGPU,23+50allocation seconds. Stage73CPU-seconds=.020277778CPU-hour,zero reservations. Global spent .408611111GPU-hour/1.873333333CPU-hour; remaining3.591388889GPU-hour/10.126666667CPU-hour, no reservations.

The independent audit passes48mask-cases/24underlying trajectories, seed/mask regeneration, own-prior tree and TT/PF replay, parent/table and Prim checks, independent16-tree Prufer fixture, forecasts/metrics/storage. Maximum replay3.4417e-15, metric discrepancy7.1693e-14; Prufer identity error4.8919e-16. This reviewer checked source/provenance/hashes and aggregated saved JSON; did not rerun numerical science.

## All-arm primary forecast KL cell means

| n,gap | Tree | Root2 | Root4 | Direct2 | Direct4 | Product | PF128 | PF512 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|8,0|.0004990|.0046747|.0002422|.0150828|.0003324|.0235752|.0454968|.0095235|
|8,8|.0002381|.0015671|.0000368|.0100295|.0001713|.0090884|.0227139|.0053174|
|12,0|.0001482|.0063742|.0001556|.0140856|.0011014|.0195893|.0588009|.0149652|
|12,8|.0000623|.0019903|.0000160|.0041411|.0001681|.0061861|.0280342|.0064875|

Tree beats root2 on every one of the48paired trajectory/mask comparisons and all12seed-block means. These are not48independent trajectories; masks share24trajectories. Root2-minus-tree seed means range.001402–.006484(n8,gap0),.000949–.002083(n8,gap8),.004054–.010453(n12,gap0),.001314–.002469(n12,gap8). Effects vary materially; no new significance threshold or generalization claim is inferred. Root4 wins three of four cell means against tree, with a small reversal at n12/gap0.

Tree does not recover the full posterior: mean posteriorTV ranges.0513–.0579, whereas root4 ranges.0134–.0320. Thus its excellent pairwise forecasts do not prove general predictive sufficiency. Root2TV ranges.0969–.1363. The comparison illustrates why both query risk and whole-state errors matter.

## Resources and interpretation

At n12, tree stores46FP64probabilities plus12int16parents =392bytes; root2stores88FP64coefficients=704bytes,root4stores296=2368bytes. Tree has23independent Bernoulli parameters plus discrete topology, not46free probabilities. At n8 the corresponding retained sizes are256,448,1344bytes. All implementations still expand dense beliefs (n12:32768bytes per belief) and retain diagnostic histories. No deployment-memory advantage is established.

Recorded complete24-step update times are about9.68ms(tree) versus5.99ms(root2) at n8, and53.1–53.3ms versus19.6–19.7ms at n12. Root4 update times are close to root2 here. Shared dense forecast time is about2.64ms(n8)/29.6ms(n12). These are instrumented single-run timings with unequal algorithms and no runtime uncertainty study, not universal speed claims. Tree fitting and its checks cost time; rank4 buys accuracy with more factor storage. No method dominates every measured resource/accuracy axis.

The stronger classical tree substantially explains the practical root2-retention result on this process. It weakens any claim that low-rank positive tensors are needed here, without establishing a universal negative result for positive factors. The topology/order and objective/geometry differences remain explicit. Root r implies a direct representation with ranks at most r²; direct4 is correctly retained as capacity context. Own-prior recurrence and positive-tree fitting use no oracle posterior. Fixed24steps, declared nonuniform prior/contact orientation and selected query family limit transfer to larger or natural tasks. This is known-dynamics compression, not learned visual world modeling.

## One next highest-value experiment

Proceed to a concrete adaptation question rather than another harder-task or ordering-control suite: same rank2 squared-TT representation and starting truncation, equal-work generic state/amplitude refinement versus query-aware refinement, retaining unrefined root and the competent tree as context. Use one fixed n8 complete-contact setting with new paired trajectories/seeds and frozen iteration/resource budgets; retain mask conditions if included prospectively. Evaluate queries/action sequences not used for refinement, plus full-state error and own-prior recurrence. Count backward-query construction and every optimization step.

Hypothesis: prediction-directed allocation of the same compression effort improves held-out forecasts enough to justify its cost relative to generic refinement. Classical alternatives are extra optimization and optimized-query overfitting, addressed by equal work and held-out queries. Failure to improve held-out risk, or gains erased by compute/other-query degradation, refutes this concrete recipe. Neither result is a quantum-advantage theorem. The observable-aware principle is established prior; useful causal positive-filter adaptation is the possible contribution.

I do not prioritize an additional adaptive-order control first: the ordering/topology difference is already disclosed, and no pure-positivity or phase attribution is being claimed. A single MI-order heuristic's failure would not settle ordering generally. If an adaptation succeeds, tensor-native implementation and learned/shared observation/action-model integration remain actual downstream dependencies; the present dense method cannot support a main-track efficiency claim by itself.

This recommendation is design only, not execution acceptance. Profile/freeze a small CPU-only package with an inclusive planning ceiling no larger than.20CPU-hour including audit if feasible; otherwise return with a justified cost before admission. No numerical run, asset download or extra optimizer sweep follows automatically. Next review: concrete protocol/source/package or interpretation correction; completed J2c needs no monitoring loop.

## Bound reports

- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_tree_control_produce_20261020T163316Z_ad1e3841/report.json`: `a1a9a7fb31b2485cc79f3e7e09f24886d8adf6d8ec620193c16d9b956d1d7b41`
- `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_tree_control_audit_20261020T163959Z_57d11003/report.json`: `57ebe837ac37794c96211c17727a7dc8c76abc59f9bec431569e421977c7a05d`
