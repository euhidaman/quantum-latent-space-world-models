# Current disposition —21October2026, after J9

The finite hidden-heading/identity reference is completed, independently audited and closed with negative frozen regime selection: joint information matters, classical K32 already meets the selected accuracy need. No tensor comparison or practical visual claim. Current research decision is research_revision/portfolio_v2/observation/POST_J9_DECISION.md; STATUS.md and pilot_budget.json give current jobs/budget. No jobs or reservations. Dated prospective entries below are preserved historical reasoning, not pending instructions or authorization barriers.

--- Historical contract / design follows ---

# Dynamic joint belief integration: next design decision

21 October 2026. Prospective only; no executable protocol or compute reservation. Independent of F3/F4-oracle outcomes. This note makes the integration dependency concrete without claiming a new benchmark or method result.

## Candidate causal system

Several identical-looking radio-addressable actuators move in a bounded 2D scene. IDs are visible at initialization only; subsequent camera detections are unordered. Commands are known bounded accelerations indexed by persistent radio ID, with no position/velocity telemetry. Process noise and crossing behind an occluder can produce identity/motion ambiguity. A classical motion/association-hypothesis filter supplies a strong control. A finite Gaussian/Kalman implementation is exact only where both the dynamics and conditional likelihood preserve Gaussian closure; state-dependent detection or missed-detection probabilities can break that closure even with fixed external occlusion. Arbitrary single-object density closure in GLMB is not finite Gaussian closure; use it before proposing a learned neural replacement. Generated images and simulator states are local controlled data, not external datasets or natural-video evidence.

Observation history consists of images, camera/occluder geometry and command logs. A common detector yields unordered positions and a stated likelihood; ground-truth identity labels are not inference inputs. Clean marker images should first use connected components/centroids because V2 showed this frontend stronger than frozen DINO. DINO becomes justified only if appearance/clutter creates a measured frontend dependency; this is not assumed from availability of a pretrained model.

Hidden variables are identity-to-detection association, velocity and positions during occlusion. Candidate output is a normalized joint distribution over future detected occupancy cells under a common bounded command sequence; fixed cell ordering and multi-object occupancy counts avoid pretending unordered-set density normalization is trivial. Joint prediction must be scored in addition to per-object means. No planner or control-success claim follows from likelihood scores.

## What would change

Shared perception, commands, physical process/sensor assumptions and query readout remain fixed. The proposed change would approximate the joint recurrent belief by amplitude/purified factors, instead of a mixture of assignment-conditioned Gaussian motion states or particles over complete histories. Its possible benefit is preservation of prediction-relevant correlations under limited stored state and update work, not complex arithmetic alone. Normalizing a tensor does not establish calibration.

Before any fit, compare exact small-system reference inference, a competent bounded-hypothesis approximation with omitted mass accounting, and candidate tensor-native update/compression costs. Expanded joint densities cannot support a claimed compact implementation. The static weighted-assignment derivation already shows a compact classical alternative; the dynamic case must actually leave that family in a prediction-relevant way.

## Unresolved dependencies and stop condition

Exact association-history enumeration grows rapidly even at modest object count and gaps. Approximate reference particles need a convergence/error assessment; increasing particles until a favorable result appears is not an acceptable reference protocol. Visibility-dependent missingness makes the posterior non-Gaussian, so simple Kalman updates cannot silently serve as an exact oracle. Occluder geometry and detector noise must enter the common likelihood. A concrete reference with a justified numerical tolerance is therefore the next dependency, not training an amplitude network.

Also determine whether identity-addressed actions quickly resolve ambiguity, and whether joint outcomes require more than a few association hypotheses. If a small exact/top-K classical filter already meets accuracy and cost needs, close this particular regime without manufacturing harder observations. If many histories remain consequential, a small rank/state-size approximation comparison may be useful. Full tensor training or natural benchmark expansion is not yet justified by this note.

Two feasible design choices remain for the next investigation: (i) a tiny finite-state physical process with exact reference, explicitly limited as a mechanism/interface test, or (ii) continuous motion with independently converged reference inference and higher verification cost. Choose by measured feasibility and causal realism, not by which makes classical filtering fail. No pending user approval is needed for routine design; no new download is requested.

## Independent classical-control refinement —21October2026

The targeted literature note in ../../literature/source_notes.md now verifies a stronger control: labeled association-hypothesis filtering with explicit hypothesis truncation. It is not enough to compare only independent object means or an arbitrary tiny recurrent net. A fixed occluder can be modeled in a per-object missed-detection law. Mutual object occlusion, merged blobs or unknown detector dependence violate that convenient factorization and require a revised common likelihood and reference; a standard Kalman/GLMB name does not make it exact.

**Prospective integration choice:** first distinguish a sensor with fixed external occlusion and resolvable point detections from one with merged observations. Do not choose the second merely to disadvantage the classical filter. Measure whether the former creates predictive association uncertainty that a competent bounded-hypothesis filter actually loses; if not, no tensor integration run is warranted. An encoder becomes relevant only for an independently measured perception need. This decision is independent of J7's scalar-cell metrics and does not authorize a new job or additional asset.
