# h-bands

## Verdict

Verdict table (REVIEW4 lines 10 and 11): ``§4 steps 1--3, tail criterion and exterior population: Correct as written. The positive mixture transfers the scalar test to complex shifts, and the one-coordinate walk sum gives (7)'' (line 10); ``§4 step 4, certified edges including 3.46: Correct as written. The signed quadrature and both tails give positive residuals with $Q<1$'' (line 11). Section 3 of the referee text (lines 65 to 71).

## Repairs

None required.

## Gaps

The referee proves the representation by the beta integral (``This proves the claimed representation for $b>0$, and the real shift is the case handled directly by the scalar test'', line 67) and applies REPORT2 (17) ``with the new constants'' by comparison with REVIEW2 \S6 (line 67); the finite-volume comparison, positive-height limit and band purity proofs are those of REPORT2 \S7 and are not re-proved. The report does not list the exponent $s$ and multiplier for the first and further edges of the table, only for the second band; the referee does not supply them. The central band at the benchmark is not covered (the report, line 228: at $2.309$ the spatial series for $\abs E<3.46\sigma$ ``still lacks a small remainder'').

## Checked

The referee reran the band computations (\texttt{review4\_scratch/bands.out}, \texttt{band\_edges.out}) and an interval-arithmetic audit (\texttt{audit\_bands.out}), line 71: all multiplier sign comparisons in the actual cells were determinate; the upper-primitive shortcut adding three integer units covers the upper endpoint of every scaled primitive; the dot-product bound was checked by Python integer summation. The $3.46$ edge gives residual lower bounds $.0413191$ and $.6623316$ and $Q\le.9991561$; the benchmark population band at $4$ has $Q\le.8548335$. The coefficient $4$ in $\abs v^s\rho_{\sqrt2}\le4\rho_2$ is conservative (maximum of $\sqrt2\abs v^se^{-v^2/8}$ is $\sqrt2(4s/e)^{s/2}$). Exact integer sums; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
