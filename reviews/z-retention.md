# z-retention

## Verdict

Verdict table rows 3 and 4 (REVIEW14 lines 9 and 10), both "CORRECT AFTER REPAIR": "Specify the strictly contracting band test and the finite selection used in the proof." and "Correct the description of which band inputs and trial choices are certified." Section 4 paragraphs "5.1--5.2" (line 57), "5.3--5.4" (line 59), "5.5--5.6" (lines 61, 63), "5.7 and selection repair" (lines 65, 67), "5.8" (line 69) and the table (lines 71 to 79). Accepted statement 3 (line 162): "The lower return, escape cap and instantaneous cap use `h-bands` and the energy-restricted limit of `s-energy`, with `s-series` for passage from retention to the escape plateau. The upper return uses `h-return-upper`. The report's signed second-moment, scalar and matrix excursion, and frozen trial formulas are accepted with the finite selection correction stated in section 4."

## Repairs

(1) Line 67: "Record the finite selection as follows. At each candidate grid left endpoint, select **one** certified available row by its numerical $\mathcal Q$ ranking and use it only if $\mathcal Q<1$ by interval comparison. Any choice satisfying these tests validates the slice. The Float conversion in the ranking is neither a lower nor an upper bound and the proof needs no claim of maximization over all moment rows. The old row $(e,s,k)=(3.46,7/8,1.925)$ is used conservatively on the grid starting at $3.50$. The other imported refined rows are $(2.54,5/6,1.263)$ and $(2.10,4/5,.956)$, with larger-disorder reuse by monotonicity of $\mathcal Q$ in $h$." Applied in the statement (f), step $\langle2\rangle2$ of step $\langle1\rangle7$ and the remark "Repair.". (2) Line 69 and line 67: "The matrix witness is a frozen disjoint list, whose slice parameters, source bounds and strict domain inequalities are verified, without any optimality claim" and "The benchmark return uses the matrix witness, while all four other return floors and all retention bounds use the scalar calculation." Applied in the statement (f) and step $\langle2\rangle4$ of step $\langle1\rangle8$. (3) Line 63: the reported supremum is $\sup_t\mathbb E[\|\chi_{B_{10}^c}e^{-itH}\delta_o\|^2]$ (supremum after the average): applied in the statement.

## Gaps

The row $(3.46,7/8,1.925)$ is described by the referee by reference to "the accepted `h-bands` record and the exact values in the earlier REPORT4 refined certificate" (line 67), and the rows $(2.54,5/6,1.263)$, $(2.10,4/5,.956)$ likewise ("imported refined rows"); they are not re-derived here. The numerical $\mathcal Q$ ranking and the float conversion are diagnostics, not bounds. The scalar and matrix optimisations are not claimed to maximize.

## Checked

Line 136: `bands14.py`, "All 84 rows and the JSON bytes match." Line 137: `boole14.py`, "All 15 lower endpoint integers match both saved versions." Line 138: `matrix14.py`, "Frozen selections and all five lower endpoints reproduced." Line 148: `audit14.py` passes. Line 152: "The independent slice-domain audit distinguishes every used scalar $G$ test from zero and checks strict contraction by the exact inequality $k^m>4^mh^{m-1}$, in addition to the interval check." Line 79: the escape floors and return floors are downward endpoints at scale $10^{12}$; "The upper escape plateau and all-time endpoints subtract downward-rounded retention endpoints from one, in exact rational arithmetic." Line 69: the first benchmark witness cell and its quoted parameters "agree with the JSON". Exact rationals and interval arithmetic with directed rounding; floating-point ranking is a diagnostic only. Times 104.34 s (rows), 625.38 s (slices), 36.91 s (matrix) (line 150).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
