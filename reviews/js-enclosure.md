# js-enclosure

## Verdict

REVIEW36 verdict table, item 1 (line 7): "**CORRECT**. The new central-energy contraction is at most 4/9. The unrounded Abel floor gives the proposed right endpoint." Detailed verification: section 1 "Finite-distance estimate" (lines 16-60), steps 1-6: clipped blocks and bad moment (lines 20-32), terminal integral (34), pairing and first-cut cost (36-44), second cut and weight (46-47), induction (49-58), energy and volume (60); section 2 step 1 "Abel endpoint" (line 64). Accepted statement 1 (REVIEW36 section 9, lines 178-187): for ell = log(1/h) >= 10^7, Q_d <= C(1+sqrt d)e^{-theta d} at every integer d >= 1 in finite open squares and on the plane, and theta <= r_- <= r_+ <= r^A_0 <= theta_+, theta_+ - theta < 50 L/ell.

## Repairs

None required to the claim. The referee's wording differs from the report's in the following points, all applied in the node: (i) the constants H_*, C and B are stated explicitly in the statement (REVIEW36 section 9 item 1), with B identified as the constant of sr-window (a); (ii) the quantifier over finite graphs: the bound holds in finite open squares and on the plane, the passage to the plane using b-inputs (c) with cutoff 4h + sqrt(R_box) (REVIEW36 lines 60); (iii) the Abel floor at the right endpoint (3) and theta > ell/2 are recorded as parts (c) and (a) of the statement because they are proof steps the referee checked (lines 46-47 and 64) and later nodes use them. The numbered steps of the node are those of REPORT36 section 3 steps 1-6 and section 4 step 1 (as step 7).

## Gaps

- The proofs of earlier nodes are used as stated: the "wide-radius switch" of jc-enclosure (whose scope includes deterministic clipping, line 26), the log chart, pairing, resolvent identities and scalar-mean proof of b-upper (verified at the new parameters, line 158; the much higher disorder threshold of its original contraction is irrelevant to those steps), b-inputs (a)-(c), sr-window (a), r-floor (1), (2) and step 4, a-abel-rate (d), a-width (a), (d).
- Rate existence is not claimed: theta <= r_- <= r_+ only; r_- = r_+ is not proved here, and the equality with the zero-width Abel rate is open (line 163).
- The range is the submitted one, ell >= 10^7.

## Checked

- Arithmetic: sinh x / x <= e^{x^2/6} from (2k+1)! >= 6^k k!; D/ell <= 1.000002; 2.002 e^{26/40} < 3.9; 4(2m+1)^2 e^{-ell/400} < 0.4; theta > ell/2; 2 delta + 4/sqrt(pi) < 2.4; 24/sqrt(ell) < 0.008 and pi < 22/7 for 2.4 h^{2s}/b_*^2 < ell^{-2}; delta^{-2} = ell^3/144; (b_* e^theta)^{m+2} = ell^{-41/40}; 64/144 = 4/9; 13/(40 x 3000) - 0.99/300 < -1/400; loss times ell <= 8.01 L + 647/3000 + 1.01 + 1 < 9L for L > 16 (lines 22-58, 64).
- The author's script theory/large_t/scratch36/check.py and the referee's theory/large_t/review36_scratch/check.py (REVIEW36 section 8, lines 165-174): rational inequalities, finite cut geometry, a two-cut identity by exact rational inversion on a clipped two-dimensional patch. Constants and finite identities only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
