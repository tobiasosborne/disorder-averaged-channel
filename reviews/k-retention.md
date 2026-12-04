# k-retention

## Verdict

REVIEW8 table: line 23 (row "F2.1–3, variational formula, Cesàro-state convergence, and slope bounds"): "Correct as written" ("The spectral variational principle and Hilbert–Schmidt mean ergodic theorem apply, with active optimizing projections obeying one common slope bound."); line 24 (row "F2.4, return cap for shape-free retention and both decimals"): "Correct as written" ("Hilbert–Schmidt Jensen bounds the purity by the return probability average, and the reviewed return cap gives the stated upward roundings."). Detailed review: REVIEW8 §6, lines 154 to 160.

## Repairs

None required.

## Gaps

The diagonal Pi_xo alone does not fix the spectrum of B_*; continuous root mass can be lost in the Hilbert–Schmidt limit, and the limit observable includes any lost mass (lines 154 to 156). The derivative bounds control short-time change only. The shape-free upper bound on retention gives a lower bound, never an upper bound, on escape from a prescribed box (line 158). The return cap 0.490328 is reused from REPORT4 §6 and REVIEW4 §5 (line 160). At m = 441 the bound caps at one.

## Checked

Line 154: the maximum is the sum of the m largest eigenvalues and the hockey-stick expression attains it between the m-th and (m+1)-st eigenvalue. Lines 156 to 158: strongly continuous unitary conjugation group, invariant projection, sqrt(m) Lipschitz bound, optimizer of rank at most 1/gamma, centering by k I and E||(D - k I) psi||^2 = k(1-k), local Lipschitz continuity and active slopes. Line 160: purity bounded by the triangular return average; the square roots are 0.7002342465... and 0.9902807683..., below 0.70024 and 0.99029. Analytic only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
