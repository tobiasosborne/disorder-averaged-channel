# fc-hankel

## Verdict

REVIEW38 verdict row 8 (line 18), "**CORRECT**" ("Positive Laplace and Stieltjes representations refuted"); line 22: "The verdicts for items 5 and 8 concern the report's refutations." Section 4 step 3 (lines 111 to 125, "Precise Hankel obstructions"). Statement for the record 6 (line 214): "**Checked, moment obstructions.** At the benchmark, $P_{10}(\sqrt s/J)/(c_{22}s^{11})$ has neither a positive Laplace representation $\int e^{-sy}\,d\mu(y)$ nor a positive Stieltjes representation $\int(1+sy)^{-1}\,d\mu(y)$ with $y\in[0,\infty)$, even for $s>0$ sufficiently small. The unshifted $3\times3$ and $2\times2$ Hankel determinants in section 4 are negative, respectively. The proof uses the exact Taylor coefficients of entry 5. `ft-positivity` is a comparison for other kernels."

## Repairs

None required. The referee covers the conventional form $a+b/s+\int(s+r)^{-1}d\nu(r)$ in its own words (line 125); the node keeps this in a remark, outside the statement.

## Gaps

"Moment estimates with other kernels, signed measures, transformations or auxiliary positive functions remain outside these tests" (line 125). The analytic steps (differentiation under the integral, monotone convergence, mass one) were read. The coefficients used are the first five of entry 5, of which the referee computed all independently (degrees 22 to 30).

## Checked

Line 111 to 123: the leading $2\times2$ determinant 112328828293167337/7665840000000000000, $\det H$, the quadratic form of the polynomial $y^2-19y/20+6/29$ and $n_0n_2-n_1^2=-1043621529158593589/7665840000000000000<-0.136$ are printed with exact fractions; the independent script `independent_taylor.py` (output `independent-taylor.out`: "Laplace principal minors", "Laplace tested square", "Stieltjes determinant") gives the same fractions. Line 166 names the script: "`independent_taylor.py` (monomial coefficients and Hankel determinants)". Not recomputed: the analytic arguments.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
