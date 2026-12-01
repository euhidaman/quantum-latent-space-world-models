# Action information and squared-error diagnosis

2026-10-20. DERIVATION, not a new empirical finding or altered acceptance rule.

Let X be exactly the permitted observed history (including initial visual/proprio information), A the future action sequence, and Y the future frozen visual target. Assume finite second moments under a fixed evaluation distribution. The unrestricted squared-error Bayes predictors are m(X,A)=E[Y|X,A] and b(X)=E[Y|X]. Orthogonal projection in L2 gives

R_blind* - R_action* = E[||m(X,A)-b(X)||²] >= 0.

For mean-per-feature MSE divide both sides by the same target dimension. To derive, expand Y-b=(Y-m)+(m-b); the cross term vanishes after conditioning on X,A, and E[m|X]=b. This is an integrated statement under a fixed distribution, with unrestricted conditional-mean functions and population risk. It is not a theorem that any finite fitted action model must outperform any blind fitted model. Restricted classes, finite data, shared multitask losses, optimizer choices, capacity, distribution shift, and model selection can reverse the observed ordering.

An empirical matched-blind advantage therefore neither establishes action irrelevance nor supports a unitary/coherent mechanism. It motivates separating function approximation/estimation from action relevance. If A is nearly determined by X in recorded trajectories, observational comparisons also cannot identify arbitrary counterfactual effects; simulator intervention or adequate action coverage would be needed. Conditioning on future targets would invalidate the inference comparison, and is not permitted.

Persistence is a different predictor Yhat=X_visual. Its risk measures observed feature drift, including irrelevant appearance changes. Good proprio prediction does not prove good visual dynamics. Equal averaging over256patches and384channels weights the chosen representation, not explicitly controllable physical outcomes. A diagnostic of patch/horizon drift can expose metric concentration but cannot retroactively redefine success or introduce a planning claim.

Current empirical context: the earlier500-update classical run has lower blind visual MSE but better recorded-action proprio MSE. Round1 asks only whether fixed additional optimization repairs this at unchanged model/data/objective. Its criteria remain frozen. This note does not authorize extra experiments or select a later branch before audited results.

Independent reviewer clarification: equality of these Bayes MSE risks means the conditional means agree almost surely. It does not imply Y is conditionally independent of A given X, or that conditional mutual information vanishes: actions may affect conditional variance or higher moments while preserving the mean. Thus squared-error prediction alone cannot certify the full absence/presence of distributional action information. This is a limitation of the endpoint, not a reason to change it after results.
