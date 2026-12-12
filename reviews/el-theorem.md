# el-theorem

## Verdict

REVIEW56 section 1: verdict row 1 (line 18) "CORRECT. Every step of sections 1-10 (Lemmas 1-8, Corollary 9, Proposition 10, Corollary 11, Lemmas 12-16, Theorem 17) verified line by line; all constants, limits, measurability, independence, and changes of measure hold." Component row (line 39): "Lemma 16 & Theorem 17 (large-energy tails (32), finite boxes, and Z^2 limit (33)): CORRECT. Minor expository clarification on the induction in Lemma 16 Step 2; strong resolvent convergence and Fatou lower semicontinuity verified." Statement 1 of section 4 (lines 229 to 243) is the final wording of parts (b) and (c) of the node (Lemma 16, part (a), is worded from the report). REVIEW56b (final verdict table, line 36, and section 5 conclusion, line 202): Theorem 17 CORRECT at phi = 0, 2 <= sigma/J <= 3, "may enter the record as accepted with the wording, constants, and dependencies in Round 1". Status in the node map: accepted.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The expository clarification on the induction of Lemma 16 step 2 (component row, line 39) is not a required repair; it is recorded in the remark Check.

## Gaps

Statement 1 of REVIEW56 section 4 lists the dependencies as "dictionary only (self-contained; uses no earlier localisation nodes)"; the node cites oc-planar, oc-screening and el-central because the proof of the report uses Corollary 11 and display (24), display (9) and Lemma 15 with display (29); the difference is recorded in the node. In the report the shell bound and the pure point spectrum are proved in the paragraph "Additional check on the spatial interpretation" of section 11, which invokes a product-measure argument of "step 2 above" that is a step of the proof of Corollary 18 (el-window); the node places this argument in el-theorem and declares no dependency on el-window, which would make a cycle (see the node, remark Reading). REVIEW56 Question 2 (lines 64 to 77) says that the same argument proves the bound for every w = sigma/J > 0 on compact intervals, with constants depending on the interval; this is not part of the statement.

## Checked

REVIEW56 Question 5 items 6 and 7 (lines 163 to 169): Lemma 16 step 1 uniform 1/2-mass decoupling for |a| <= |E|/2 at |E| >= 4096 (I_tail/I_total <= (4/3) sqrt 2 * 100 e^{-4096^2/144} << 1/2); step 2 E|G^0_xy|^{1/2} <= (12/sqrt|E|) max_{j ~ x} E|G^0_jy|^{1/2} for x != y and <= 5 for x = y, made explicit by induction on n that E|G^0_xy|^{1/2} <= 5 (12/sqrt|E|)^n whenever |x-y|_1 >= n; step 3 comparison (30) for exponent 1/2 (max (6+|b|)^{1/2} rho_w(b) < 0.7 < 7.5) and the integral over |E| >= 4096 for |x-y|_1 >= 4 (verified numerically for all a' >= 4), total variation <= 1 for a' < 4. Theorem 17: (29) and (32) give E||mu_xy||_TV <= min(1, A_* e^{-k_* |x-y|_1}) <= 2 e^{-kappa |x-y|_1} via min(1,z) <= z^{log 2/log A_*}; extension of open squares by the outside diagonal gives ||H - H_n|| <= 4J <= 8J, strong resolvent convergence, vague convergence of mu^{(n)}_xy by Poisson-kernel convolution, measurability by a countable dense family, and Fatou for the Z^2 bound. Question 7 (line 209): Lemma 16 tail ratio 1.5 x 10^{-50597} < 3/8. All analytic or exact checks; nothing sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
