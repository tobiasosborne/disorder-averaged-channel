# dg-corners

## Verdict

REVIEW52 (referee gpt-6.2-astra, author gpt-6.2-sol, one round): verdict row 3, "CORRECT": "The incidence bound is <= sqrt5 J, sharp as a uniform bound. The comparison is a compression to one stretch, with equality of fields on the whole common half-plane." Statement 3 of section 6 is eligible; the proofs are steps 1 and 2 of section 2.

## Repairs

None.

## Gaps

None recorded. The comparison is local (one stretch, compressed to m <= j <= r-m) and does not replace the whole-diamond cut result of tt-diamond.

## Checked

The shell incidence counts and maximal Gram row sums were verified for r = 0,...,48 by the exact script of REVIEW48 (reproduced in the record of tt-diamond; REVIEW52 section 2 step 1 cites tt-diamond, proof step 2, as checked); REVIEW52's own script enumerates the two cut distances independently in Cartesian coordinates through radius 44; the author's checks through radius 320 passed.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
