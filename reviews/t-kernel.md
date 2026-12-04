# t-kernel

## Verdict
REVIEW11 row A, section 1 spectral and pinned-volume assertions (line 10): "Correct as written" ("The kernel communicates throughout its effective support and the pinned product has exactly d factors of 1/2"). Detailed in REVIEW11 section 6, lines 137-150.

## Repairs
None required.

## Gaps
The limit of lambda(tau) at infinity is not part of this node's proof; REVIEW11 line 146 attributes it to section 2 of the report (t-wall). The explicit free-terminal bounds (K^n 1)(0) <= ||psi||_2 lambda^(n-1) sqrt(Xi) and (K^n 1)(0) >= 2^(-n-1) V_(n+1)(tau) are the referee's (line 150); the report states only that the n-th root is lambda.

## Checked
Analytic re-derivation of positivity, simplicity, strict increase, dilation and the closed form for tau <= 1 (lines 139-146); the pinned product with d factors 1/2 and 2^(-d) V_d(tau) = <psi, K^(d-2) psi> including d = 2 (line 148); f_d(0) bounds by Chebyshev and unimodality (line 148); the overlap bound (line 150). Numerically, the eigenvalues were evaluated from the closed-form kernel (table, lines 120-133 of REVIEW11), for example 0.07957747 at tau = 0.25 and 0.31830989 at tau = 1, equal to tau/pi; no disorder samples.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
