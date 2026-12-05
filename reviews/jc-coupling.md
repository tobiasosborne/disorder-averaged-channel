# jc-coupling

## Verdict

REVIEW35 verdict table, item 2 (line 10): "**CORRECT**. The unweighted small-ball estimate and the entropy inequality hold. The marked-law conclusion is conditional on (4.3), which is open." Detailed verification: section 3 (lines 104-136), steps 1-4. Accepted statement 3 (REVIEW35 section 8, line 264): in any finite induced square-lattice graph with adjacent ports, 0 < h <= 1, |E| <= 2, the two-port deletion coupling g = h + B_1^T G_D B_2 obeys P(|g| <= ht) <= 100 t^{1/16} for all t > 0 under the original Gaussian law; for an absolutely continuous tilt mu, E_mu log^+(h/|g|) <= 16 D_loc + 16 log 7 + 3 E_mu log(1 + ||K||); "At fixed l >= 10^7, if both inequalities of (4.3) hold with A, B >= 0, 0 <= alpha < 1, n >= n_* >= n_0, b = 2, 3, and the exact capped uncut weight and row law of section 3, then R_I >= h e^{-(A+B+17/8) n^alpha}/(80 16^4 7^16) and the lattice rate exists." Line 128: "Both estimates are open."; line 136: "The small-ball inequality by itself supplies neither (4.3) hypothesis." 

## Repairs

None required to the unconditional parts. The node separates (a) small ball, (b) entropy inequality, (c) conditional implication, as the referee does; the two inequalities of (4.3) are labelled hypotheses, NOT PROVED, in the statement of (c). The referee's reference to "section 3" for the weight and the row law is to his own section 3 (lines 104-136, step 4 at lines 116-128), which treats the report's section 4 (Reading remark). The step "the lattice rate exists" is the referee's (REVIEW35 line 136 gives U(n) = (A + B + 17/8) n^alpha + log(80 16^4 7^16/h) and says it "meets (7.1)"; line 264: "and the lattice rate exists. This implication uses sr-resampling (1) and the summable-cost criterion below"). Step 9 of the node applies jc-criterion (a) with this U. In the node the report's constants A, B of (4.3) are written A, B in sans-serif and the set F_0 likewise (the letters A and F are reserved); this is a change of notation only.

## Gaps

- The two inequalities of (4.3) are not proved: a lower bound Z >= e^{-A n^alpha} int_I q_n^b for the capped normalised marked weight, and 16 D_loc + 3 E_mu log(1 + ||K||) <= B n^alpha. The conclusion of (c) is conditional.
- "A bound on the distribution of K under the original law gives no bound on its logarithmic moment under mu without another comparison" (line 136). Row selection based on an unintegrated endpoint potential would need a separate argument.

## Checked

- Constants: (1 + 2M/(1-t))^3 < 8 at t = 1/8 (2M < 4/5); 2[1 + 2 sqrt 2 M/(5/8)] < 6; 1 + 3 + 6^{3/8} + 144*6 < 900; sqrt(900*8) < 100; 1 + sqrt(8*4) < 7; Jensen int f log Y dnu <= int f log f dnu + log int Y dnu; the final constant 80 16^4 7^16 (line 134); that 80 = 2 x 40, with 40 from sr-resampling (4) and 2 from UV/(U+V) >= 1/2, is the arithmetic of the node and is not stated by the referee (lines 106-136).
- The determinant identity g/h = det(D + B_2 B_1^T/h)/det D is the one the referee's script checks on the 2x4 and 2x6 rectangles (line 142), an identity on small patches. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item J2.** Verdict: CORRECT (section J2). Statement change: no.

- Repair and where it landed: None required. A remark `Read by a referee` added; no wording corrected.
- Checked by the referee: The referee checked the determinant-moment bound of step 3 (grouping |E|+4h ≤ 6; 1+3+6^{3/8}+144·6 < 870 < 900 using 6^3 < 2^8; the two-pole bound 2[1+2√2 M/(5/8)] < 6), the constant 1/(80·16^4) from `sr-resampling` (1) with UV/(U+V) ≥ 1/2, the factor h·7^{-16}e^{-Bn^α} (16 log 7), and the hypotheses of `jc-criterion` (a) with C = A+B+17/8, c_0 = log(80·16^4·7^{16}/h) > 0, U(n) = Cn^α + c_0 ≥ 0, n ≥ n_* ≥ n_0, both multipliers, and 𝒟(k) → 0. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
