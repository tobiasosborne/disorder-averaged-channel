# q-crossing

## Verdict

REVIEW21 verdict table (line 10), item 4, "Crossing and late convergence": **CORRECT**. "Equation (14), uniform late convergence in (36) and (44), and the diagonal schedule for (36). At fixed width log(JT_f) = O_{W,h,f}(√(d log(d+1)))." Detailed verification: "Smoothing, polynomial floor, and late crossing", paragraphs "§10 steps 4–5", "§10 step 6", "§11 steps 1–3", "§11 steps 4–6" (lines 107–125), and "§13 step 4 and ordered limits" (line 161); accepted statement 4 (line 181): "There is no additional random-products or chain theorem in the proof."

## Repairs

- None. The referee notes that the exponent in (25) is still 6H_* and the loss relative to Λ^d at the earlier choice has order d^{2/3}(1+log d)^{3/2} (line 101); the polynomial floor (38) at the exact base is the later refinement. The referee also supplies the Wegner-type counting bound (the expected trace of a spectral projection on an N-site box is ≤ MN|I|, line 26) used in the exterior discards.

## Gaps

- Depends on `q-rate` (the smoothing/tilting displays, the block constants, the zero-height-free parts) and `q-confinement` (the comparisons (5), (6) and the floor); both accepted.
- The side conditions on d, H, H₀, ϑ, δ, V_d are the report's "displayed size tests", collected by the transcriber in steps ⟨1⟩5 to ⟨1⟩8 (a `Reading.` remark); the intermediate bound (27) of REPORT21 §10 (exponent 5/6) is not stated, being replaced by (2) here.
- The diagonal width schedule has no rate; nothing reaches c(h) log d, a positive power or the linear width of `q-lattice` (line 161).
- The statement is at fixed W; constants and the power in (1) depend on W.

## Checked

- The referee recomputed the elementary exponent comparisons: 32768/128 = 256 (so ϑH/8 ≥ 256H₀), the gain e^{−16H} of √D_y against the cost e^{4H} of Z², and the polynomial powers 5, 7, 10 of A_d (line 123). Closed-form arithmetic; no sampled quantity enters.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
