# l-axial

## Verdict
REVIEW5 table line 5, claim "(1), one axial landing, instantaneous and Cesàro": "Correct as written. The marked diagonal measure with the true companion gap implements the time cut, and (2) halves the discarded-weight exponent."
REVIEW5 table line 6, claim "(1), escape from the square": "Correct with a repairable gap. Apply the finite-patch remainder estimate to all sites at Manhattan distance at least d+1, including the farther axial sites omitted in §1.1."
REVIEW5 table lines 7 to 12 (§1.1 replacement by a fixed square; §1.2 to 1.3 marked measure, (2) and cutoffs; §1.4 cavity inverse; §1.5 companion pencil (4) and mark count; §1.6 sinc and instantaneous oscillation; §1.6 neighbour crossovers): each "Correct as written". Details in REVIEW5 §1 (lines 26 to 54).

## Repairs
One repair (REVIEW5 line 28, also line 6): in the last sentence of §1.1 replace "nonaxial exterior sites" by "exterior sites other than the four at distance d"; the same sitewise estimate then gives O_L(h^{d+1}ℓ^d) for that finite sum. Applied in the node file `nodes/l-axial.tex`, proof step ⟨1⟩1 (last sentence), and recorded in the remark "Repair". Part (a) of the statement (escape from the square) depends on it.

## Gaps
The referee ran no patch simulation (REVIEW5 line 88). The report does not display the limit for d = 1 at τ > 0; it only says the proof applies with the separate good-set estimate, and the referee confirms that estimate (line 54). The result is an iterated limit (h ↓ 0 at fixed d, τ) with an additive error; nothing is claimed for growing d.

## Checked
Analytic rereading only, with no numbers recomputed. The referee verified: the boundary norm O_L(h^{L/2} ℓ^{(L-1)/2}) (sharper than the report's ℓ^{O(L)}); the change of variables in the marked measure (REVIEW5 line 30); the strip cost O(sqrt(log ℓ) ℓ^{-1/3}) (line 37); the exponent identity 1+q+S_i+S_j-2S_k-t_k = B_ki + S_j (lines 40 to 43); the sign and factor of z in (4) (line 46); |m| ≥ 2 on the real axis (line 48); the oscillatory bound O(ℓ^3 (S|g|)^{-1/2}) (line 50); the error O(M_h ℓ^{-1/8}) with M_h = h^d ℓ^{d-1} (line 52).

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
