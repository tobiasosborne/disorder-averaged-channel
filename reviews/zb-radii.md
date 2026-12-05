# zb-radii

## Verdict

Verdict table row 3 (REVIEW42 line 9): "3. Sufficient sizes and integration | CORRECT | Score upper bounds, sufficient radii, and arithmetic operation count for the specified grid." Section 2 (lines 56, "Steps 4-5") and section 3 (lines 60 to 62, "section 3.3, steps 1-2"). Accepted statement 3 (line 143): "Under either input and disorder half-line in statement 1, all B_r, r >= 10^10, satisfy b_{11/12} <= 1/2 at every energy. For w at least 11.26, 12, 16, 21, respectively, r = 200000, 3000, 600, 300 suffices with s = 12/13. For an n-site restriction, s<p<1, chi = 1-s/p, 2a <= eps, the rational midpoint scheme at rational hopping encloses each moment with one-sided errors at most C_p^{s/p}[(2n e^{-L^2/2})^chi + (6Mn eps)^chi] + (2a/eps^2)^s + eps_arithmetic. It uses ceil(L/a)^n potential cells for an equal minimal partition, cubic matrix-arithmetic cost per cell, and up to 2^{|S|-1} depletions. Parameters and scalar errors can be chosen for any requested precision; the computable-real extension is given above."

## Repairs

None required (the verdict is CORRECT). The referee gives the cell count as ceil(L/a)^n for an equal minimal partition where the report writes O((1+L/a)^n); the node states the referee's count in the statement and records the report's in step <1>4. The extension to computable real hopping and exponents (line 62) is the referee's addition; the node records it in the remark Reading.

## Gaps

The enclosure scheme of part (c) was not executed by anyone; the referee checked the argument and the operation count only ("The cost stated is an arithmetic count per cell and a cell count per energy and depletion; the scalar interval precision contributes its own cost", line 62). No radius below the listed ones is certified. The radii at 11.110 and 11.135 rest on the walk inputs of `in-saw2` (one a preprint) through `zb-threshold`.

## Checked

Line 56: the signed tilted bounds give log b_s <= -169952 at r = 10^10 at both endpoints; the successive ratio nu_0(1+8/(8r+12)) < 1 makes the bound decrease for greater r; the four further log upper bounds from `z-walk` and `z-threshold` (a) are -26, -43, -62, -51, with s = 12/13 and the older signed weight at h <= 1/11.26 < 1/11.25. Line 107: the author's scalar output (including the block upper bounds) was reproduced byte for byte by rerunning constants.py (review42_scratch/constants.out). Interval arithmetic with directed rounding; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
