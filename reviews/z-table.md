# z-table

## Verdict

Verdict table row 3 (REVIEW14 line 9): "3. Plateau and instantaneous table | CORRECT AFTER REPAIR | All the printed endpoints. Specify the strictly contracting band test and the finite selection used in the proof." The table is printed in section 4 (lines 71 to 77) with the paragraph after it (line 79). Accepted statement 3 (line 162): "For $R=10$, the closed numerical escape and return intervals and upper bounds on $\sup_t P_{10}(t)$ in section 4 of this review hold for the five exact disorder ratios. Each lower endpoint is rounded down and each upper endpoint rounded up. Escape floor uses `s-series` and the spectral averaging of `s-remainder`. The lower return, escape cap and instantaneous cap use `h-bands` and the energy-restricted limit of `s-energy`, with `s-series` for passage from retention to the escape plateau. The upper return uses `h-return-upper`."

## Repairs

The finite selection and the strictly contracting row (see `reviews/z-retention.md`, Repairs). The digits of the node's table are those of the referee's table (lines 73 to 77), which agree with the report's table of summary item 3.

## Gaps

The plateaux are limits of Cesàro means on the infinite lattice (line 63: "no interchange of Cesàro and volume limits for central energies"); the referee reports the supremum as $\sup_t\mathbb E[\|\chi_{B_{10}^c}e^{-itH}\delta_o\|^2]$ (line 63). The table intervals are wide; no claim of closeness to the true values.

## Checked

Line 79: "The escape floors are downward interval endpoints from (3)--(4). The scalar/near-matrix return floors are downward endpoints at scale $10^{12}$. The return caps are exact ceilings at scale $10^8$. The upper escape plateau and all-time endpoints subtract downward-rounded retention endpoints from one, in exact rational arithmetic." Line 148: `audit14.py` "Exact rational comparisons of recorded digits"; "Passes for the saved inputs and when supplied with fresh proof logs." The component computations are those of `z-floor`, `z-retention`, `z-return-upper`. The referee's sentence on floating point (REVIEW14 line 154): "Binary-floating objectives, fit convergence information and numerical rankings can be reported as numerical diagnostics only. A failed trial is a search outcome. No endpoint in the accepted tables relies on these diagnostics." Its scope is the endpoints of the accepted tables; the optional searches (`matrix14.py` scan, `return14.py` SciPy fit, `corrector14.py` fit, `barrier_fit.py`) and the float ranking of `boole14.py` are floating-point procedures (REVIEW14 lines 138 to 147) that select witnesses or rows and are not part of the checks that produce the endpoints.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
