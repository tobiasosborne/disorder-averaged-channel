# c-endpoint

## Verdict

Table row 1 (REVIEW6 line 3), ``§3.1--3, (2)--(6)'': ``Correct as written''. Reason given: ``The Schur complement and scalar spectral averaging give the positive-width and real-energy formulas.'' Detail in §1, lines 40 to 42 (sign of $-g$, $\operatorname{Im}\zeta=\eta D(r)$, the factor $\eta/\pi$, the Jacobian in (6), the equality after energy integration from REPORT2 (4), (10)). The numerical check of §3.7: table row, line 8, ``Correct as written''.

## Repairs

None required for the statement. The referee notes that the first printed ``cap'' in the supplied script's output is a distinct asymmetric upper bound (line 54); the node records this in the remark Check.

## Gaps

REPORT6 does not state in words which normalisation of the endpoint integral the number $0.000765333621872$ carries. The report's own check is a single fixed configuration. (Transcription audit: since the report says its equation (5), our (4), gave the same digits, the value is $I_\eta(E)$ of that display at $E=0.17$, $\eta=0.35$.) The referee did not test (3) or (4) on the lattice beyond the argument of line 42 (finite-rank Schur complement and square-summable columns).

## Checked

Line 54: the supplied $3\times3$ script, rerun on one pinned core with a 60-second timeout, returned $0.000765333621872$ for both integrals (direct quadrature over the two endpoints, and eq. (5) of the report with the depleted matrix and a Voigt density) and $0.00225687777908$ for the right side of the bound (7) (our c-resolution (1)). Total run time under two seconds with the independent script.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
