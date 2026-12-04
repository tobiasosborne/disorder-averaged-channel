# w-window

## Verdict

Claim A (REVIEW9 line 3): "Correct as written. The positive path bounds match at relative precision, and the spectral-projection estimate transfers the time test with uniform control up to the two ends of the time window." The detailed reading is in sections 1 to 4 (lines 12-65); the bookkeeping for (1) and the square is at lines 59-63 and the bridge and prefactor at line 65. Claim E (line 8, section 8, lines 104-108): the front-page theorem claims match the body within their stated ranges.

## Repairs

None required by the referee. The referee notes that some constants are loose.

## Gaps

The report does not define $f_d(T)$; the node uses the dictionary definition. The Brownian-bridge range law, the coefficient asymptotic of REPORT2 (14) and the volume identity are inputs from earlier reports and were not re-proved in REVIEW9 (they are cited, lines 14 and 65). The limit statements need $d\to\infty$ in the window (line 106). Nothing is claimed at fixed $h$ or outside $h\le h_*$, $d\le\ell^{1/1000}$.

## Checked

The error budget $5\ell^{-1/6}+2N\ell^{-1/12}+(N+1)\ell^{-2}+2h^{d+1}/U_d$ (line 61); after division by $\ell^{-1/20}$ the largest term is at most $2\cdot10^4\exp[-(1/12-.002-1/20)10000]$ (line 63); $2H-1\le\max_i(a_i+a_{i+1})\le2H$ for the bridge scaling and $f^{\rm step}_d(0)\sim\sqrt{3/(2\pi d)}$ giving $\sqrt{3\pi/8}/(\ell d^2)$ (line 65). The exact rational identity checks are those recorded for the congruence (see w-congruence).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
