# tt-diamond

## Verdict

Verdict table row 3 (REVIEW48 line 11): "3. Diamond | CORRECT | Both terms in the minimum are valid. The explicit product approximation satisfies the **uncapped** squared bound." Audit of §3.3 steps 1 and 2 (lines 50 to 57), of §3.4 step 1 (line 71) and statement 3 (line 138). Status checked.

## Repairs

None required. REVIEW48 line 57 fixes that only the Schmidt loss may be capped at one by normalisation; the distance bound is the uncapped A_r. The node states (a) uncapped and (b) with the cap.

## Gaps

The referee did not review: any lower bound on a rank. The statement is an upper bound on a tail. The node depends on tt-certificate (Gaussian-space representation, step 1 of its proof) and tt-patch (the compression and forced-Duhamel argument of its step 1, used for the entrance recursions); the referee names ft-certificate (a) with the domain argument of §3.1 and says the shell norm bounds and both entrance recursions "are proved here" (line 138). tn-dilation (occupation-product representation) is a comparison.

## Checked

Exact rational arithmetic, script exact.py (output exact.out): the factorial inequalities scanned for T = 4.7, 6, 8 with the first successes r = 30, 37, 48 and the other branch tested at every smaller radius; the ratio pairs (r-1, r) of 1024^2 times the uncapped squared bound (1.81937, 0.16728), (2.00220, 0.19967), (1.34051, 0.14293); the shell incidence counts and maximal Gram row sums verified for r = 0,...,48 ("shell incidence counts and Gram row maxima verified r=0,...,48"); β_r(1/2) printed exactly for r = 0,...,7: 1, 5/16, 25/576, 125/36864, 25/147456, 125/21233664, 625/4161798144, 3125/1065420324864. Not recomputed: the entrance recursions and the Duhamel and projection steps (audited analytically).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
