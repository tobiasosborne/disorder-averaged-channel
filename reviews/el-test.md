# el-test

## Verdict

REVIEW56 section 1, verdict row 3 (line 20): "CORRECT. Checked for all r >= 10^6 (including Lemma 12 steps 3-5 and r_{10000} > 2r), for narrow/clipped subrectangles, and for the convergence of the interval-arithmetic specification." Statement 3 of section 4 (lines 256 to 260) is the final wording of the node. REVIEW56b (line 38): the conditional implication of Corollary 19 is confirmed at phi = 0. Status in the node map: accepted.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required."

## Gaps

The report claims no list smaller than the one of display (24) and gives no computation: the finite test is a specification ("with no numerical execution needed for the original list"). REVIEW56 does not run it either. The node is for the one disorder w = 2309/1000.

## Checked

REVIEW56 Question 6, last bullet (line 186): for every r >= 10^6, lambda = 10^6/r <= 1, l' = ceil(8r/10^6) <= 9r/10^6, r_{10000} >= 3.91 r > 2r, Lemma 12 steps 3 to 5 give a multiplier < 10^{-5} so that 100 * 10^{-5} < 1/2 in Lemma 13, and Lemma 14 holds with (2 lambda)^{-1} <= r; for the original list, if C meets the rectangle then the longer side is >= 2r + 1 (even for narrow rectangles down to width 1), otherwise U = 0; the finite verification: E U^2 is Lipschitz in E with constant (n')^2 (E|v|/w = sqrt(2/pi)/w < 1), the tail cut at [-4096-k, 4096+k]^{n'} costs <= 2 (n')^2 e^{-k^2/18}, the density bounds are dominated uniformly for |E| <= 4096 by the integrable product of exp(-((|q_x| - 4097)_+)^2/18). Question 7 (line 209): Corollary 19 multiplier 2.38 x 10^{-6} < 10^{-5}. Analytic or exact; no program was run.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
