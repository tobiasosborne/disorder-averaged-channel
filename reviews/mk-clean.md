# mk-clean

## Verdict

REVIEW58 section 2, "§4B (clean gaps, markers, flux comparison) — correct" (lines 199 to 215). Verdict table rows 4a (CORRECT), 4b ("**CORRECT** given the published input"), 4c (CORRECT), 4e ("**CORRECT** (the marker of any decaying real projection vanishes there)") (lines 64 to 68). Statement A6 of section 6 (line 488) is the final wording; "Uses: A2, A3, A5; input for (iv, existence): Ten Martini" (A2 is me-gap, A3 me-moments, A5 mk-marker; the Ten Martini theorem is in-tenmartini). Section 2 closes the §4B audit with: "The report states correctly that no threshold uniform over irrational fluxes follows."

## Repairs

None required (REVIEW58 section 3: "None is required."). Remark 4 of section 3 (cut projection with open or closed half-line) is applied in the statement of (vi): the cut projection is `1_{(−∞,γ)}`.

## Gaps

The Ten Martini theorem is a published input, not proved here (verdict row 4b: "correct given the published input"). The referee read the frame construction of ⟨1⟩2 ("Read; the frame construction is the standard one") and checked the congruence only by a floating lattice computation. No threshold of disorder uniform over irrational fluxes is given (section 7: "A disorder threshold uniform over irrational fluxes", `open`: "A6 gives a threshold for each gap, not uniformly").

## Checked

Section 2 (§4B): ⟨1⟩1 "Form of the characteristic determinant; simplicity of fibre eigenvalues at a nonreal wrap phase (real determinant-one transfer); if no internal gap existed, `(E² − b²)p_q'² = q²(p_q² − 16)`, hence `p_q(b cos θ) = 4 cos qθ`, `b = 2·2^{1/q}`, mean square of the roots `b²/2 = 2·4^{1/q}`; but the normalised second trace moment of every fibre is `4` for `q ≥ 3`; so `q = 2`, contradiction. Re-derived." ⟨1⟩2 "The congruence. Read; the frame construction is the standard one. Independent check (`ref_clean.py`, lattice computation of the invariants, a check of the formula): `p·𝔠 ≡ m (mod q)` holds for every open gap at `1/3, 1/4, 1/5, 2/5, 1/7, 3/7, 1/6, 1/8` (the central gap for even `q` is closed and is not a case of the statement)." ⟨1⟩3 "(4.2): partition by squares, commutator sum `≤ 32/n`, gauge alignment cost `2n|φ − φ'|`. Re-derived. ⟨2⟩1: constancy of the marker as the flux varies at a cut of uniform positive distance." Ten Martini: "used only for the existence of an internal gap at irrational flux, and exactly in its published form (Cantor spectrum for every irrational frequency and nonzero coupling; abstract of arXiv:math/0503363 fetched and compared). The fibres are almost Mathieu operators at coupling one." Section 4: `ref_clean.py` is FLOATING, formula checks (the `p(K_0)` identity, determinant, lattice invariants and the congruence at eight fluxes).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
