# r-enclosure

## Verdict

REVIEW22 summary table (line 7), item 1: "**CORRECT**. (1)-(3), (6) and (7) hold at their stated ranges and constants. The sufficient tolerance 20492 x/l applies throughout 0 < h <= 20/237 at the same width." Detailed verification: section 3 "Steps 3-4" (lines 81-83). Accepted statement 2, second and third paragraphs (REVIEW22 section 7, lines 176-191), the enclosure for l >= 1024 and the comparison P_d <= e^{eps d} A_d(eta) for every eps > E' and d >= d_0 on the three ranges, "The simple sufficient tolerance is eps > 20492 x/l on all three ranges." Closing paragraph (line 213): the annealed joining estimate, REPORT19 (17) and the hypothesis (11) of REPORT22 remain open; the arguments establish neither a single plateau rate at a fixed lattice disorder nor a strict gap there.

## Repairs

None required. The referee's ranges and constants are written into the node: E' = 20x/(m+2) + 12x/l and B = C_+/c_- at l >= 1024; q_* = 8 e l h, theta', C'_+, E' = 1 + log(q_*/b_*), B = C'_+/c_- at 128 <= l < 1024; q_v, K_v, c_v, E' = 2 log K_zeta, B = c_zeta^{-1} at log(237/20) <= l < 128; d_0 as in (2) (statement 2, lines 181-191).

## Gaps

- The comparison is for eps > E' only and at the single width zeta/2; (*) for every eps at a fixed h is not proved (a conjecture, `r-conjecture`).
- No single plateau rate at a fixed lattice disorder and no strict gap is established (closing paragraph of REVIEW22 section 7; it is repeated in the node as a remark).
- The moderate-l comparison is a sufficient tolerance at the prescribed width; `y-certified` can still give a smaller tolerance with a width chosen for that purpose (REVIEW22 section 6).

## Checked

- (1)-(3) of the enclosure at l >= 1024; E_22 < 20492 x/l from m + 2 > l/1024 (line 83).
- Range 128 <= l < 1024: the sum q_*^d/(1 - q_*), E' = 1 + log(q_*/b_*) < 1 + log 14; range log(237/20) <= l < 128: K_zeta <= q_zeta + 1 <= 4/h, E' < 2 l + 4; x/l increases up to e and decreases afterwards, its minimum on [log(237/20), 128] is at 128 (direct comparison at both endpoints); the tolerance exceeds 2 . 128 + 4 there and 1 + log 14 on [128, 1024] by the value at 1024 (line 81).
- (7): log^+(2B) <= gamma d/2 and sqrt d <= gamma d/2, with 1 + sqrt d <= 2 e^{sqrt d}, including the integer threshold (line 83).
- Order of the improvement over `y-comparison` (REVIEW22 section 6): the new m exceeds floor(l/(1000 x)) strictly on the common range; the new width is asymptotic to 20492 x/l (the old one to 20000 x^2/l).
- The rational scripts of the author and the referee passed. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
