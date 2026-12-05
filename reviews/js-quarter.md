# js-quarter

## Verdict

REVIEW36 verdict table, item 7 (line 13): "**CORRECT** refutation. The detuned rectangle gives a uniform band bound strictly below r_-." Detailed verification: section 5 "The quarter-moment rate" (lines 99-108), step 1 "A finite-domain lower bound" (101) and step 2 "Limit and separation" (103-108). Accepted statement 7 (REVIEW36 section 9, lines 234-239): sup_I gamma <= ell/4 + 16 + log(2 pi) + (log 2)/4 < ell/4 + 19 < theta <= r_-; the reverse comparison r_+ <= min_I gamma is false.

## Repairs

None required. The node writes the chain through theta as in the accepted statement (the report writes sup_I gamma < r_-).

## Gaps

- The statement is an obstruction to reversing the particular one-sided comparison r_- >= min_I gamma of sr-quarter; it does not compare the strip event's probability with the plane plateau, and it is not a statement about the lattice rate itself.
- The bound is uniform over I at the exponent 1/4 only (line 163).

## Checked

- log(2 pi) < 2 by 2 pi < 44/7 < e^2; log 2 < 1; theta > ell/2 > ell/4 + 19 for ell >= 10^7 (lines 106-108). The two-row rectangle of n + 1 columns is a two-dimensional domain; the probability bound rho(4)^{2(n+1)} and the entry bound h^n/2^{n+1} are exact. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
