# rp-columns

## Verdict

Section 5.1 (REVIEW49 lines 130 to 141), steps 1 to 3, and statement 5 of section 7 (line 178): "Exact-arithmetic shifted-column batching and grid bounds. Retaining all marks (including the source) and the region endpoints described in §5.1 gives the exact Schur-reduced marked resolvent and permits caching disjoint region corrections at a fixed energy and complement. For a self-adjoint ||H|| ≤ a, height b > 0, the degree-K shifted-column Chebyshev series has entry error at most e_K = ... . The cosine-quadrature and 40-term nearest-bin calculation adds up to the entry bound (2+2K)e_K + (1+2K)4^{-40}/[b(1-1/4)], with K+1 nodes and bin spacing at most b/2. At the report's R = 1 grid, an entry bound e gives observable error at most (32/π)(19e + 9be^2)." Verdict row 4 (line 10, CORRECT AFTER REPAIR) concerns the numerical comparisons, which are in `rp-numerics`. Status accepted.

## Repairs

None required for the bounds. The referee's statement 5 says the polynomial and bin tail arguments are self-contained. The ceiling "for b = 0.3 gives e_K ≤ 1e-13" and the rounding of K+1 to an FFT-friendly length "preserves e_K ≤ 1e-21" (lines 139, 141) are implementation parameter choices, recorded in a remark.

## Gaps

Not claimed: any rounding-error bound; the floating-point comparisons (recorded in `rp-numerics`); the identification of the grid observable with the midpoint rule for the escape (line 122, a remark). The referee names mm-spatial (a) "for the Schur precedent, with the elimination proved here" and fm-tree (g) "for the Ward/Abel readout"; the node proves the elimination itself and states the observable by its formula, so both are comparisons in remarks and the node has no dependency.

## Checked

Floating point only (lines 132, 141, 168): the archived nine-level feature check comparing banded and Schur implementations at b = 0.3 for cap 4 on 32^2, and the full and partial grid comparisons with the spectral sums at all three heights; "The larger-square accelerators are checked on their saved test fields." The bounds themselves were audited analytically and not recomputed.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
