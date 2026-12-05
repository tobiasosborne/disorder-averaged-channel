# sr-strips

## Verdict

REVIEW28 summary table (line 16), item 8: "**CORRECT**. The same endpoints hold for every width and launch row at l >= 1024." Detailed verification: section 5, paragraphs "§7 ⟨1⟩1" (line 171-175) and "§7 ⟨1⟩2-3" (lines 177-194). Accepted statement 8 (REVIEW28 section 7, line 231-236): "For every l >= 1024, every finite width W >= 1, and every launch row, the plateau rate lies in [-log b_* - 20 varsigma/(m+2), -log b_* + 12 varsigma/l], m = floor(l/1024). The finite-distance plateau upper bound uses C_+ in section 5 of this review, and the strip Abel lower bound at zeta/2 uses the c_- there. The same interval contains r_-, r_+, r^A_0. Use the proof of r-upper and b-inputs (b), the certified comparison of q-confinement (b),(d), the proof of r-floor with the clipping argument of q-lattice (c) and the expansions in b-shell and b-walk, the fixed-width conclusions of q-abel and q-rate, and r-enclosure for the lattice."

## Repairs

None required as repairs; the referee spells out what the report states shortly (lines 171-194): that the conclusion of r-upper (c) lists finite squares and the lattice so that the clipped strip needs its proof (parts (a), (b) allow every finite induced graph); the contraction multipliers 1152 l^{-10} and 1152 l^{-21}; theta > 0 from l = 1024 on; the shell counts 4 R_0 d + 8 R_0^2 + 4 R_0 and 2d + 4 R_0 in the clipped rectangle with Manhattan distances preserved; the uniform Neumann, imaginary-height and cofactor bounds independent of the width and of the launch row (including an edge). The node follows the referee's version and marks the uniformity argument as the referee's.

## Gaps

- The width-uniform limits used are only static comparisons at fixed distance in the certified confinement range; the all-disorder strip confinement of q-confinement (a) is width-dependent and plays no role (line 175, 194).
- The qualitative fixed-width theorems of q-abel and q-rate are used without their width-dependent transfer constants (line 192).
- Monotonicity of r_W in W, the existence of the width limit and equality with r^A_0 are not settled here (see sr-width).

## Checked

- Contraction multipliers and theta > 0 (line 171); shell counts (line 177); |v_i| <= 3 l^{-8} from 4 h e^Delta/alpha_0 = 4 l^{-6} and 96 h^2 l^2 <= l^{-8}; endpoint cofactor error 3 l^{-4} + 98 h^2 l^8 <= varphi_*; gradient error 128 h^2 l^4 (1 + 4 l^{-6})/(1 - 4 l^{-6})^3 <= varphi_*; confinement factor 1 - 1/l; b_1 = 4 M h Delta e^{-5 l^{-16}} (1 - 1/l) (lines 179-181).
- The loss at most 12 varsigma/l: shell loss at most 647 l^{-3/2}, increment cost at most 8.5 varsigma/l, confinement at most 1.01/l, remaining costs at most 1/l; 647/sqrt(l) + 2.01 < 3.5 varsigma at 1024 and improving (line 192).
- The referee's exact rational script confirms count bounds on clipped shells for small deterministic geometries (REVIEW28 section 6, line 218). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item B4 (REVIEW_T3 lines 359 to 381; shared with `sr-window`). Verdict: "CORRECT". The use of `r-upper` (a), (b) at the reduced thresholds (l >= 10^7 with radius m at central energies; 1024 <= l < 10^7 by (b)), the multiplier bound 1152 l^{-10} and 1152 l^{-21}, the shell deletion and walk estimates, and the table of tests at the `r-floor` parameters. "The strip endpoint comparison used in sr-width retains C_+, c_-, B_- and the same range of l. No statement or constant changes." No replacement; a sentence was added to the remark Reading.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
