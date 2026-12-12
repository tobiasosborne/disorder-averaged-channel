# mk-escape

## Verdict

REVIEW58 section 2, "§6A (escape theorem) — correct" (lines 239 to 255); verdict table rows 2a and 2b, both "**CORRECT**" (lines 55 and 56). Statement A9 of section 6 (line 510): "Uses: A1, A3 (simplicity), A8. (reproduced: `83²π²/2 < 35000`, `2 + 8 + 4π² < 50`, `6561/50 < 132`)" (A1 is me-spectral, A3 me-moments, A8 mk-test); the node is `checked`.

## Repairs

None required (REVIEW58 section 3: "None is required.").

## Gaps

None stated by the referee. The statement is, as the report says, about `D_R(I)`, which counts the continuous part in `I` as escaped; it is not a lower bound on `Σ_{x∉B_R} Π_I(x,o)` alone if there is a mass defect. Full mass of the site plateau and a positive lower bound on a decay exponent are open (REVIEW58 section 7).

## Checked

Section 2 (§6A): "⟨1⟩1 (6.3): `1_I ≤ a Im G(mid + ia/2)`; `Im(D − Z)^{-1}` has determinant `det Y'/|det(D − Z)|²`; `Im z_eff ≥ det Y'/Y'_{11}`; the two integrals give `π²`; so `E det ≤ π² M² a²/λ²`. Re-derived; valid with complex hopping and infinite exterior. Numerical test of the double integral (`ref_algebra.py`): ratio to `π²` at most `0.78` in six random cases. ⟨1⟩2 Selection: two selected tiles are at index distance `≥ 5`, so the `M'` are disjoint; every eligible tile lies in some selected `H'`. Ineligible: `a_j(C') ≤ 2 l_j(C')`. Selected: `1 − β ≤ 2 l_j(N)`. Both re-derived, including the geometry ... Covariance of the labels by phase transport from the anchor. `𝓔_W ≤ 𝓛_W ≤ 2𝓛_R`. ⟨1⟩3 `a_j(S) ≤ 1 + Σ_{x≠y} det`; count `81² R⁴ b_λ |I_j|²/R² = 6561 b_λ R² |I_j|²`; the selection is dropped before (6.3) is used, so its dependence on the potentials is harmless. ⟨1⟩4 `2 + 8 + 4π² = 49.48 < 50`; `83·3 = 249 < 250`; `6561/50 < 132`; `c_0 = 1/(50·250²) = 1/3125000`. Mesh to zero: `𝓛_R → D_R(I)`. ⟨1⟩5 With eigenvector columns `W^*W = Q`; `𝒯(Q) ↑ 𝒯(P_I P_pp)`; `𝓔_W ≤ Σ_{x∉B_R} Π_I(x,o)` because the centre maximises the ball mass (transport argument re-derived); `83²π²/2 = 33995.9 < 35000`." The numerical test of the double integral is floating, a check of a formula.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
