# ko-walk

## Verdict

REVIEW40 verdict table, row 2 (line 8): "**CORRECT**. **(b)** Accept the finite static coefficient, the heat-memory tail and the subleading positive-Laplace-frequency logarithm in B. The all-order static power asymptotics of the two-hop walk are already accepted. The unrestricted microscopic diffusivity assertion and the proposed microscopic weak-localisation window are **NOT PROVED**." Detailed audit: §3 (lines 62 to 84): §4 ⟨1⟩1 (lines 64 to 70), ⟨1⟩2 (lines 72 to 76), ⟨1⟩3–4 (lines 78 to 80), ⟨1⟩5 (lines 82 to 84). Accepted statement B (§7, lines 181 to 201), dependencies `o-walk` (a), (c), (d), (f) and `x-pl-ko` (e).

## Repairs

None required in the mathematics. The node follows the referee's formulation of statement B: the gradient form is stated at zero external momentum on axis 1; the absolute error of the contrast expansion is |ε|³/[m_c²(1−|ε|/m_c)] for |ε|<m_c uniformly in z ≥ 0 (z = 0 a limit in positive frequency); the three error coefficients of K_c are those of REVIEW40 line 78.

## Gaps

- The theorem concerns the two-hop bond walk only. The unrestricted microscopic diffusivity assertion (existence of the diffusion tensor and an all-order inverse-rate expansion uniform in the Laplace frequency) and the weak-localisation window at σ/J = 2.309 are not proved (verdict row 2; REVIEW40 line 84: "require additional microscopic results").
- Equation (12) of the report (the memory density) is a coefficient of the walk's memory density; it gives no time-domain remainder for the full microscopic evolution (REPORT40 §4 ⟨1⟩5).
- Nothing is asserted about the sum over orders in ε at ε = 1.

## Checked

- REVIEW40 §3 (lines 70 to 80): re-derived the Schur complement form, the Jensen bound m_c ≥ (1+2q)^{−1}, ‖d_c‖ ≤ 1, the covariance spectral density A_c+2B_c cos k_1, ∫λ_1/λ = 1/2, the k_2 integral √(λ_1/(λ_1+4)), the primitive arcsin(u/√2) − u√(2−u²) giving 1/2−2/π, the plane heat moments j!/(4π v^{j+1}) and 1/(8πu²), and the three error coefficients of K_c; the proof of (13).
- REVIEW40 §3 (line 84): the clean free-flight second and fourth moments 2J²λ and 6J⁴(λ_1²+λ_2²+4λ_1λ_2), and the order κ^{−2} coefficient −J²λ_1² at k = (k_1,0).
- REVIEW40 §6 (lines 149 to 150): the author's script reproduced the static coefficient 6−8/π, the heat-tail amplitude 3/(2π); the referee reran it and independently checked the torus integral primitive and the plane heat moments. Identity checks on the infinite lattice; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
