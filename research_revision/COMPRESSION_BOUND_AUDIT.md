# Prospective replacement compression audit — 2026-10-19

Design analysis only; no replacement run or change to StageC1. The current
auxiliary pilot performs no truncation. This concerns a missing prerequisite
for the proposed interacting latent core in LATENT_CORE_REPLACEMENT.md.

## Primary source check and unresolved version issue

Werner etal [arXiv:1412.5746v2](https://arxiv.org/pdf/1412.5746v2), AppendixD,
Definition5/Lemma6/Eqs55–56, uses mixed canonical form when translating local
discarded singular values into a normalized purification error. Its physical
evolution certificate additionally assumes specified Lindblad/Trotter dynamics.
Our learned recurrence does not inherit that physical simulation certificate.

The v2 AppendixA Eq20 prints a sqrt(2) coefficient relating trace and
purification Frobenius errors. The rendered page was checked, not just OCR.
That coefficient fails the elementary example below with the paper's Eq12/13
norm conventions. This is a version-specific discrepancy, pending independent
review; no assertion is made about corrections in the published article.
The earlier university PDF URL returned403; no access workaround attempted.
Local v2 PDF hash and source are in literature/papers/*.receipt.json.

## DERIVED counterexample and conservative substitute

Take normalized two-dimensional column factors X=(1,0)^T and
Y=(1/2,sqrt(3)/2)^T (pad a zero second column if square factors are required).
Then ||X-Y||_F=1. The difference XX†-YY† is
[[3/4,-sqrt(3)/4],[-sqrt(3)/4,-3/4]], with eigenvalues±sqrt(3)/2.
Its trace norm is sqrt(3)>sqrt(2). Thus the printed Eq20 does not hold for
these factors. This is exact algebra, not a new measured experiment.

For normalized arbitrary factors, a safe independent bound follows from
XX†-YY†=(X-Y)X†+Y(X-Y)† and the Schatten Hölder inequality:

||XX†-YY†||_1 <= (||X||_F+||Y||_F)||X-Y||_F = 2||X-Y||_F.

If a normalized factor has an orthogonal SVD truncation with discarded squared
norm delta² and the retained factor is renormalized, its overlap with the
original is sqrt(1-delta²). Therefore epsilon=||X-Y||_F=
sqrt(2-2sqrt(1-delta²)), provided delta<1. This identity requires the global
purification norm or a canonical/isometric environment; an arbitrary local
core's discarded fraction is not that global delta².

For any event operator0<=E<=I and equal-trace density matrices, the event
probability error is bounded by half their trace norm, hence <=min(1,epsilon).
This applies to a declared measurement, not arbitrary neural feature error.
For fixed identical external-input CPTP steps, trace errors contract between
compressions and per-step trace error bounds can be summed. Selective Bayesian
conditioning is normalized/nonlinear and can amplify errors for rare evidence;
that sum is not a filtering guarantee. State-dependent maps are another gap.

## Implementation requirement, not new experimental authority

Before replacement compression claims: establish canonical environments or a
global-factor error estimate, record normalized error bounds and actual tiny
dense event errors, test gauge changes, and separately study rare-evidence
conditioning. Existing local SVD diagnostics remain explicitly uncalibrated.
No policy/budget/data approval changes follow from this note. The single
current experimental priority remains the approved auxiliary integration gate.
