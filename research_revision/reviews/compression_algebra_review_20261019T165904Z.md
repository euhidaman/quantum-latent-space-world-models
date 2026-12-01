# Independent prospective compression algebra review

UTC: 2026-10-19T16:59:04.007814+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: ACCEPT** the narrow version-specific discrepancy and independently derived conservative bounds in COMPRESSION_BOUND_AUDIT.md. This is design/mathematics review only: no StageC1 rule changes, implementation acceptance, new scientific result, training authorization or new experiment.

## Source verification

I inspected the rendered page6 and local PDF of [Werner etal, arXiv:1412.5746v2](https://arxiv.org/pdf/1412.5746v2), independently opened the same public version, and verified the local PDF SHA256 against its receipt. AppendixA Eq12 defines full trace norm, Eq13 Frobenius norm, and Eq20 prints a sqrt(2) multiplier for arbitrary normalized factors rho=XX† and sigma=YY†. AppendixD Definition5/Lemma6 Eqs55–56 explicitly require mixed canonical form to interpret local discarded weight globally. These findings concern the pinned v2 text only. I did not inspect a corrected published version; no claim about that version is justified.

## Independently verified algebra

For X=(1,0)^T and Y=(1/2,sqrt(3)/2)^T, both Frobenius norms are1 and their squared difference is(1/2)^2+(sqrt(3)/2)^2=1. The density difference has trace0 and determinant−3/4, hence eigenvalues±sqrt(3)/2 and trace norm sqrt(3). This exceeds the printed sqrt(2) bound. Appending zero columns gives square factors without changing any norm or density, so a square-matrix interpretation does not remove the counterexample. Arbitrary factors are allowed; no restriction to the unique positive square root is stated.

The printed Eq23 proof's final inequality also fails at normalized real overlap c=1/2: its preceding term is4(1−c²)=3, whereas2||X−Y||²=4(1−c)=2. Thus this is not merely an OCR or convention discrepancy.

Independently, XX†−YY†=(X−Y)X†+Y(X−Y)†. Triangle and Schatten Hölder give trace norm≤(||X||F+||Y||F)||X−Y||F=2epsilon. The coefficient2 is a valid universal bound, and cannot be improved uniformly for arbitrary factors: X=(1,0),Y=(cos(theta),sin(theta)) yields ratio2cos(theta/2), approaching2 as theta→0. This does not invoke the questionable source constant.

For an orthogonal global-factor projection with discarded squared norm delta²<1, the retained normalized factor has overlap sqrt(1−delta²). Expanding its squared distance gives epsilon²=2−2sqrt(1−delta²). Equal-trace Hermitian differences imply |tr(E(rho−sigma))|≤||rho−sigma||1/2 for0≤E≤I, yielding the stated conservative event error≤min(1,epsilon). This is an event-probability bound, not a feature-regression error bound. A local uncanonical core norm is not automatically the global discarded weight. Repeated bounds require identical fixed-input CPTP maps between compressions; selective normalized conditioning and state-dependent generators break that simple contraction argument.

## Implications and non-expansion

The note correctly prevents copying an unsupported constant into a future replacement certificate. Canonical/global-factor error control, numerical finite-dimensional references and conditioning sensitivity remain future implementation prerequisites. The current auxiliary pilot has no truncation, so its accepted protocol is unaffected. Initial-prediction retention is now present in the current training runner (initial_p/initial_res); the future immutable package must still be reviewed with its validated cache and all hashes.

The single prioritized experimental hypothesis remains valid matched-input PSC/TT auxiliary plumbing. Classical alternatives remain ordinary supervised action/position prediction and bridge capacity; leakage, invariant failure or input mismatch falsifies validity. The smallest paired pilot and its already approved budget remain unchanged; this algebra review adds no compute request. It establishes neither a core replacement nor phase/compression advantage.

Next review: feature-job result/material state change, then exact training snapshot before submission. The parent's queued-job review deadline remains17:19:57UTC unless triggered earlier. No autonomous wake/background monitor is created.

## Exact SHA256 tuple

- `COMPRESSION_BOUND_AUDIT.md`: `715b30abfa59f9be7003e14a6c1dac4ca9da63285a0af27a0c6d52241b089079`
- `literature/papers/werner_1412.5746v2.pdf`: `a5930d27f28e322d4216384c9ff28e8db7a865fa951a6b33ad5a621fa66a2f2f`
- `literature/papers/werner_page6.png`: `fc251bb20f88a45e5e2a25deb49bfd92355f8f7afc0b6ff0554de55927915f07`
- `literature/papers/werner_1412.5746v2.receipt.json`: `33a093fb93534cec8d0e2acf9462b2c8999408f09176ff8f4b051b8cd58393bd`
- `pilot_v1/train_auxiliary.py`: `106499487cca447f9c51c38e2a942d9d83c1aabfcc9fffbe1625270a0d741d19`
