# cw-patch

## Verdict

REVIEW31 section 1, table row 1: "CORRECT. Both constants hold for every fixed D >= 3, log l >= 10^4(2D+1)^2, 2 <= d <= l^{1/(1000D)}. One retained set works for all 0 <= tau <= d." Details: section 3.1 (exclusions and the chart, steps 1-7), section 3.2 (plateau upper bound and retained rows, steps 1-5, with the common retained set at the end). Accepted statement 1 of section 8 gives the final wording.

## Repairs

None required. The referee supplies explicit arithmetic that the report states in a sentence: the logarithmic bookkeeping of (3) (REVIEW31 section 3.1: ratios 64e^{-180}, 64*10^4 e^{-190}, 320*10^4 e^{-200} at x = 10000), the induction on the divisors in the shears (-3l/2), the strip and mass arithmetic (section 3.2), and the version of the common retained set in the last paragraph of section 3.2 (strip estimate up to tau = 0 and tau = d; the comparison volume saturates by l-volume 1). The node follows these and marks them "the referee" (remark Referee's argument).

## Gaps

- "admissible energy" in the report's sentence on the image of the chart is read in the node as |E| <= K/4 (the transcriber's reading, remark Reading); the report does not define it.
- The far non-axial landings (cu-far) are used in cw-window, not here.
- The statement is for the cube patch; passage to the lattice is cw-window.
- The coefficient 2(D-1) of the span-k sea correction holds at unit sea detunings only (REVIEW31b section 4 step 1, disagreement 4); the node does not use it as a universal coefficient.

## Checked

REPORT31 section 9 item 2: the author's exact rational script on a 6x3x3 patch (54 sites, 4 segment coordinates, hopping 1/16, energy 0): CC^t/h^2 = diag(5,4,4,5), congruence, triangular slopes, endpoint rows, last-site solution, the two norm factors. Rerun by the referee (REVIEW31 section 7): "54 sites, 4 segment coordinates: all rational identities passed." The referee's integer check of B A_s^k B^t for D = 1..5: off-diagonal counts 0, 2, 4, 6, 8 at unit detuning, diagonal 2D-2 internal and 2D-1 at the ends. Deterministic checks of formulas at one field and energy; the uniform estimates are analytic.

## Second referee (REVIEW31b)

REVIEW31b section 1, table row 1: "CORRECT. One nearest axial landing in the radius-40d induced cube, with the printed upper bound and one retained set for all cuts, at the onset and distances of window (A)." Section 4 (steps 1-7) re-derives the incidences and the span argument, the deterministic sea bound, the endpoint integrals and conditional paths, the shears, slopes and weights, and why fixed energy suffices; section 7 steps 1-3 the onset arithmetic. Section 9: reran the author's script; added an exact rational check on a 6x3x3 patch (nonconstant Schur coefficient; constant detuning 1 and 2) and an interval verification of the onset comparisons at D = 3, 4, 10, 100, 10^6, 10^12 (70 decimal places), with the all-dimensional extension proved in section 7. It states the unit-detuning qualification on 2(D-1). Eligible statement: section 9, item 1. These are deterministic checks.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
