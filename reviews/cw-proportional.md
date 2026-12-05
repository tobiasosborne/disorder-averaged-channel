# cw-proportional

## Verdict

REVIEW31 section 1, table row 3: "CORRECT AFTER REPAIR. The proof below explicitly charges large scalar increments in the exceptional small-product estimate and writes out the two-rank and time-error bounds. The stated onset, window, constants, plateau equivalent and limits all survive." Sections 5.3 (steps 1-4), 5.4 (repair and error accounting, steps 5-7), 5.5 (joint limit); section 6 table. Accepted statement 3 of section 8, second part ("Use the repair of section 5.4").

## Repairs

Two repairs, in order.
1. REVIEW31 section 5.4 step 5 ("explicit repair"): REPORT31 section 7 step 5 did not charge increments larger than 2l in the exceptional small-product estimate; the referee charges them (d exp(-e^{2l}/4)/I), uses the bare-majorant part of m-marks 5.1-5.4, and writes out the far-cut and block charges; steps 6 and 7 (two ranks, time errors) are written out by the referee.
2. REVIEW31b section 2 (second referee; verdict on REVIEW31 section 5.4: "Its large-increment charge, pair count, and two-rank argument are valid. The sentence identifying the qualifying indicator as run-local is false for that indicator. Replace it with the pointwise domination in section 2, step 4"): the sentence "the indicator then depends only on that run" (REVIEW31 section 5.4 step 5.2) is false for the original near-cut indicator; REVIEW31b step 4 dominates it by the run-local indicator (within 3000x of the maximum of its own run; terminal copy with margin 3000x + b_0 <= l), keeps the count constant 10^{70}(1+m)/(l sqrt d), and specifies in the pair count (clarification 2) competing midpoints near the least midpoint and competing vertices near the highest vertex.
The node's step 5 (sub-steps 1-5) is the second referee's text; steps 6 and 7 follow REVIEW31 section 5.4 and REVIEW31b section 2 steps 6 and 7. See the remark Repair in the node.

## Gaps

- The repair and several arguments are the referees' own, not the author's. The first referee's repair (REVIEW31 section 5.4) was read by the second referee, who judged its large-increment charge, pair count and two-rank argument valid and its sentence "the indicator then depends only on that run" false. The second referee's replacement (REVIEW31b section 2 step 4, the dominating run-local indicator, and the rest of section 2 steps 1-7 that the node follows) has been read by no third party.
- The regular cut "all internal heights below -500x" is transcribed as in the report; the node does not interpret the phrase (remark Reading).
- The planar soft and geometry nodes are used as bare statements on their own ranges (l^{.001} <= d <= l^{3/2}, x >= 10^{10}); l/100 is the planar physical range (REVIEW31b section 3, clarification 5).
- Not proved: any profile at fixed h as d -> infinity; the subleading term after subtracting the leading term; a larger c(D) (cw-open).

## Checked

Closed forms: (pi/2) sqrt(3/(2 pi)) = sqrt(3 pi/8); (Z/(2l))^d -> exp[c(D)(log 2 - gamma)/2] from Z = 2l + log 2 - gamma + O(h^4(1+l)) (b-soft (c)). The arithmetic of the exceptional bound (A_0, B_0 <= 10^{-3} at x_*, X <= 5, the bound 10^{230}/x^4) is the referee's (REVIEW31 section 5.4 step 6; REVIEW31b section 2 step 6 and section 7 step 7), analytic.

## Second referee (REVIEW31b)

REVIEW31b section 1, table row 3: "CORRECT AFTER REPAIR. The chart, overlap, both effective bounds in (2), and the joint limits at the printed onset and slope. Use the complete count and row argument in section 2 below." Section 2 steps 1-7 ("This completes the replacement for REPORT31 section 7 steps 5-7"), section 3 (audit of the planar steps and ranges), section 5 step 3, section 7 steps 5-7, section 8 steps 2-3, section 9 (eligible statement item 3). No statement of REVIEW31 section 8 is withdrawn or weakened. Checks: the interval verification of the onset comparisons at D = 3, 4, 10, 100, 10^6, 10^12 (70 decimal places; all-dimensional extension in section 7), deterministic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
