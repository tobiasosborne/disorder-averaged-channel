# l-two

## Verdict
REVIEW5 table line 16, "§3.1–2, (8) and the large-a logarithm": "Correct as written. The common geodesic face gives the Bessel product, and b²K(b) tends to 1/π."
Table line 17, "§3.3–6, uniform distance-two law": "Correct as written. On the full patch the good rows have an integrable error in du/u, and the O(h²) bad diagonal weight is negligible in (2). The escape sum uses the §1.1 repair above."
Details in REVIEW5 §3 (lines 72 to 96).

## Repairs
None specific to this node. The escape sum for the equivalent of P̄_1 uses the repair of the last sentence of §1.1 (see `reviews/l-axial.md`); the node file refers to it through `l-axial` step ⟨1⟩1 in the proof of part (c).

## Gaps
Statement (c) is for a ≤ h^(-φ) with φ fixed (REVIEW5 line 96); the instantaneous equivalent is a relative little-o with the limits taken in the order Γ_h → ∞, then K → ∞ (line 96). The referee ran no patch simulation (line 88); the numerical check concerns only the coefficient (8).

## Checked
Direct tensor Gauss–Legendre quadrature of (8) (REVIEW5 lines 78 to 88): H(a) = 2.892289, 3.744058, 4.536690, 4.934264, 5.335126 at a = 16, 64, 256, 512, 1024; H(a) - log(a)/sqrt3 = 1.291534, 1.342926, 1.335181, 1.332566, 1.333239; [H(a) - H(a/2)]/log 2 = 0.397176, 0.606496, 0.577593, 0.573578, 0.578321 against the target 0.5773502692…; the two quadrature orders agree within 3.1e-7; run time under two seconds (`review5_scratch/check.py`, `review5_scratch/check.out`). Analytic: the factor 2π/(sqrt3 S²) from the matrix I + 11^T of determinant 3; the Jacobian 1 - s combining with b² = 4a² s(1-s) to give ds/s; the estimates of §3.3 to §3.6 reread (lines 90 to 96).

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
