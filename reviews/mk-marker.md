# mk-marker

## Verdict

REVIEW58 section 2, "§4A (the marker) — correct" (lines 187 to 198): "⟨1⟩1 Loop bound by Hölder; absolute convergence; continuity. ⟨1⟩2 Schatten-3 membership ... the pairing of the spectrum of `P − U_a P U_a^*` gives an integer; determinism by the zero–one argument. ⟨1⟩3 The triangle integral equals `2πi x∧y`: re-derived by Stokes and recomputed numerically ... ⟨1⟩4 Constancy along the coupling path and across a certified strip; additivity for orthogonal projections. Correct." Section 0 (line 13): "I found no error in REPORT58 and no step that needs repair." Statement A5 of section 6 (line 480) is the final wording; its "Uses: A1, A3" (A1 is me-spectral, A3 is me-moments). Section 3 (line 372): "None is required."

## Repairs

None required. REVIEW58 section 3 remark 4 (line 382): "A cut projection is `1_{(−∞,γ]}` or `1_{(−∞,γ)}`; the two agree almost surely (no atom at a fixed energy). The node should say which is meant." The node takes `1_{(-∞,γ)}` in part (e) and says the two agree almost surely.

## Gaps

None stated by the referee for this statement. The referee records (section 4 table) that the check of the sign and normalisation of (4.1) and of the triangle integral is floating or numerical, "a check of the formula". The use of the fractional-moment bound at a cut (part (e)) is stated in the node as a hypothesis, the bound proved in me-gap and me-certificate (A2, A4), as in A5 "at a cut where A2 or A4 holds along the coupling path from zero".

## Checked

Section 2 (§4A): the Schatten-3 summability `Σ_x (1+|x|_1)^{-3} = 1 + 4(ζ(2) − ζ(3)) ≈ 2.77 < 10`; the triangle integral recomputed numerically in three cases with relative error at most `2·10⁻³` at the grid used (a check of the formula); "Referee's check of the normalisation and sign of (4.1): the truncated real-space sum for the clean lowest band at `α = 1/3` gives `0.9233, 0.9944, 0.99955, 0.999973` at truncation radii `6, 9, 12, 16` (`ref_41.py`, floating), consistent with the lattice computation of the Bloch-bundle invariants `1, −2, 1`." Floating; nothing in the proof rests on it. Section 5 (line 409 ff.): the relative index of Avron–Seiler–Simon and the real-space triangle formula are classical ingredients reproved in place.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
