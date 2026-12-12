# el-obstructions

## Verdict

REVIEW56 section 1, component table (line 42): "Obstructions O1 & O2 (section 12): CORRECT. Both proofs are complete and elementary." Statement 4 of section 4 (lines 262 to 266) is the final wording of the node. Status in the node map: accepted.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required."

## Gaps

The report's closing paragraph of section 12, "Relation to the previous obstructions" (a comparison with z-obstruction, zb-obstruction and zb-fits), is not transcribed (the node map excludes it as a check); REVIEW56 does not comment on it. The report's bound exp(-(L - 4096)^2/18) in O2 states no range of L.

## Checked

No numerical check. REVIEW56 verifies the proofs as elementary (O1: Fourier moments of z/(1 - bz) and the polynomial tails of a Cauchy density against a density bounded by the Gaussian density divided by the probability of the selection; O2: the union bound over at most (2l+1)^2 centres with sum_{j >= n} 2^{-L_j^3} <= 2 * 2^{-L_n^3}, the Gaussian exponential moment with w <= 3, and r_* >= L_0^{100} giving kappa < 1/(32 L_0^{100})). REVIEW56 Question 7 (line 209) lists no separate numerical check for these.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
