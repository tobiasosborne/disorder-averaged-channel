# u-late

## Verdict

REVIEW16 summary table (line 10), item 2, "Fixed-h time exponent": **CORRECT AFTER REPAIR**. "Both printed scales and constants survive. The proof below supplies the details of the cyclic floor, the gap argument, the relative error bounds and their distance tests." Detailed verification: §2 (lines 76–148), paragraphs "§5, steps 1–2. Auxiliary absolute bounds" (lines 78–82), "§6, steps 1–3. Spectral gap and tilted power bounds" (lines 84–92, steps ⟨1⟩2–⟨1⟩4), "§6, steps 4–5. Gaps and entire spectral rows" (lines 94–100, steps ⟨1⟩5–⟨1⟩6), "§6.1, steps 1–3. Late time" (lines 102–126, steps ⟨1⟩7–⟨1⟩8 and the explicit onset). Accepted statement 2 (REVIEW16 §6, line 212): f_d(T)→1 uniformly for log(JT) ≥ log h + 30K_h√(d log(d+1)), K_h = 20√A; "the effective onsets are those in §2 of this review".

## Repairs

- The cyclic floor (16): the Markov-type bin argument, the rotation after a largest preterminal height, and the common-energy pairing before summation (lines 104–108). Applied: step ⟨1⟩2.
- The gap argument on the good set (line 96–98): the determinant-one frame, the deleted resolvent bound J_n, interlacing. Applied: step ⟨1⟩5.
- The relative error bounds (13), (14) and their distance tests (lines 110–126). Applied: steps ⟨1⟩6–⟨1⟩8 and the explicit conditions (i)–(iii) of statement (d).
- The one-sided propagation and moment arguments "are proved above in the chain setting" (REVIEW16 line 212). Applied: steps ⟨2⟩2 and ⟨2⟩3 of step ⟨1⟩3 of the node derive them; `s-rate` (b) and `l-propagation` are not cited.

## Gaps

- The report's remark that the loss of a logarithm in (15) is not removed (REPORT16 §10 item 2) is recorded as a scope remark.
- The eigenvector normalisations of (4) and the row identity of `g-marked` (a) are used with real normalised states for all h (REVIEW16 line 29).
- The explicit constants K_h, C_0, 𝒜, Δ, q, B_*, … are given as formulas; no numerical values were computed by the report or the referee (REPORT16 §9 item 4 gives the constructive enclosure method).
- Nothing unrefereed in this node.

## Checked

- The referee's `referee_exact.py`: the determinant-one frame product and absorption in rational arithmetic, the angular swap algebraically, and the cyclic cut for 1,111 exact integer increment lists in its stated test domain (REVIEW16 §5, line 194): identities or inequalities on deterministic inputs.
- The Bessel principal determinant, the log expansion, the cyclic bin bound, the volume conversions and the threshold arithmetic were checked analytically (line 194).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
