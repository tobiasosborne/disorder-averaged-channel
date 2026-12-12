# mt-gaplaw

## Verdict

REVIEW58 section 2, "§8A (gap law on the magnetic plane) — correct": "This is the longest argument that is not computer-assisted. I went through every step." Verdict table row 3a: CORRECT. Statement A13 of section 6, "Uses: A1". The referee adds: "The report reproves on the magnetic plane what the accepted nodes `p-gap-measure`, `p-pointwise` and `cu-pointwise` give without field; it does not use them as premises (their proofs use real signs, which the report replaces by the witness argument). I checked that no step silently imports them." Section 0: no error, no repair.

## Repairs

None required (section 3). Remark 1 of section 3: "8A ⟨2⟩1: the length `32 m⁴ h² n^{-10}` may be kept; `32 m³ h² n^{-10}` is what the argument gives." The node keeps the report's constant and records the remark.

## Gaps

None stated beyond the scope of the proof (plane at every flux and positive disorder, complex phases, no rate). The report does not transfer a real sign argument to arbitrary graphs with complex phases.

## Checked

Section 2 (§8A): (8.2) spectral averaging in the root energy; Boole's equality for the level sets of a transform with positive residues; determinant bound `n^{11m}`; the coefficient of the product off a shortest path has modulus `h^{|i-a|_1}` (re-derived: after deleting the other rows and columns the replaced-column determinant is triangular); `E|p|^{-1/2} ≤ 20^m |c'|^{-1/2}` (one-variable constants re-derived: `≤ 2`, `2√2`, `√2 + 3.12`). Witness: costs of the cuts `(2 + 8h² + 4·10⁶)/n²`, start bounds `< 2/n`; row count `1284 − 2·320 = 644` rows survive to column 321, at least `322 ≥ W'/4` nonadjacent tested rows; net: `8W'+2` real parameters, `n^{(b_p+10004)(8W'+2)}` points; propagation error `≤ n^{-b_p-5000}`; the `v²`-coefficient `−2(E|r|² − E'|r'|²)/h⁴` (re-derived); exponent `(b_p+10004)·10274 − .32 b_p·51360 = −6161.2·10¹² + 1.03·10⁸ < −1`. Jacobian `m_j(a) m_l(a) (|r_i'|² − |r_i|²)`, multiplicity at most two, `D(n) = 4·10⁶ M² n^{b_p+1}`. Passage to the plane, absolute continuity, mixed products by (8.2) rooted at the other site, domination `|E(ω_xo ⊗ ω̄_xo)| ≤ (𝓡_x + 𝓡_o)/2`, evenness in time from `K(−v) = −S K(v) S`, (8.3) by translation in `L¹`. Analytic re-derivation; no program.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
