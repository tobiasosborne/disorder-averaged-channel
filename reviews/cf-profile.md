# cf-profile

## Verdict

REVIEW32 summary table (line 11), item 4, "Finite-distance fractions": **CORRECT as numerics**. "Reproduced a full energy-integrated coarse entry at 1000 and compared independent grids at 48 and 192." Detailed: "Statements eligible for `numerics`", item 4 (lines 72 to 101), and "Consistency with the record" (lines 111 to 117). Opening paragraph (line 3): "I found no numerical contradiction with ch-profile, ch-plateau or ch-crossing. The finite-distance fractions provide a trend and a test of the transfer code. They do not measure an asymptotic rate or uniquely resolve the limiting scale." Status: DETERMINISTIC FLOATING POINT WITHOUT CERTIFICATE; no theorem status is raised or lowered ("No change of theorem status is warranted").

## Repairs

None required.

## Gaps

- The shifts 3.404 and 7.041 "are in-sample fits" (line 113); at d = 48 they predict .42831 and .88900 against .29286 and .79300 computed. "The three distances do not establish its order."
- The benchmark fine sequence at ordinate 2.4, .9997753 → .9998498 → .9997723, "first moves away from F = .9995623".
- The sensitivity example (line 115): "the three central ordinates at 1000 do not distinguish a 1% upward scale change at the benchmark or ±0.2% at strong disorder after refitting one shift. This is a sensitivity example, not a confidence interval."
- Distance estimates 776/5654 and 498/3633 "come from the fitted model only" (line 113).
- "No bound on continuum error follows from agreeing implementations" (line 92). Cells, lead length, height and the energy window "all produce possible systematic errors" (line 76); the SVD threshold bounds the exact-arithmetic spectral-norm residual only (line 78).
- "These Abel values do not directly measure the first ordinary-time crossing in ch-crossing" (line 115).

- The baseline of the referee's cutoff diagnostic (.0693295143 at E = 0) is not the coarse table value .06862132; the referee says only that the diagnostic "uses coarse spacing with the SVD and grouped terminal switches", and neither source states why the two numbers differ.

## Checked

- Algorithm audit of scratch32/riccati32.py against (5) (sign, deposited slope and height; zero-width central gap; weights q(x)).
- Rerun of the production coarse benchmark at d = 1000 (all nine energy nodes): logs −227.545488106874 and −230.224640089372, ratio .06862132, identical to the archived coarse value and .003122 above the fine.
- Rerun of check32.py: relative changes 2.68·10⁻⁹ and 2.22·10⁻¹² or less; cutoff32.py archived and rerun values coincide (.0693295143 → .069338980).
- Independent implementation (review32_scratch/independent.py) at d = 48, 192: differences from the REPORT32 fine pair −.00094, −.00094 (d = 48) and −.00301, −.00328 (d = 192).
- Independent Bessel pressure (gamma_check.py): scales agree with the width inputs to about 2.2·10⁻¹¹ and 2.1·10⁻¹⁰.
- Both complete numerical tables and fit summaries regenerated from the archived raw logs.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5b (2026-12-05)

Item F5, verdict CORRECT (clarification only), `theory/large_t/REVIEW_T5b.md` section F5. The referee traced the
cutoff baseline .0693295143 (at E = 0) and the coarse table value .06862132 (energy-integrated) through
`scratch32/cutoff32.py`, `riccati32.py`, `analyze.py` and the retained per-energy logs: with the production
switches held fixed the single-energy ratio at E = 0 is .0693295143 too, and integration over the nine nodes
changes it by −.000708192729. The referee's clarification replaces two sentences of part (c) of the node,
which had stated both numbers and no cause. All numbers are deterministic floating point without certificate.
The referee read the node file and its sources; the clarification was copied into the node file by the owner
and the node file has not been refereed again.

