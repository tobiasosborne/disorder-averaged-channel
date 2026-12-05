# cg-volume

## Verdict

CORRECT, with a radius-zero repair. REVIEW50 verdict table, row 3 (line 9): "A radius-zero proof detail in the ancillary section 3.6 estimate is repaired below." Section F (lines 89 to 96), Record F (line 91) and steps 1 to 4 (lines 93 to 96). Eligible as accepted (section J, line 144): "F with its radius-zero repair". Earlier dependency: A for centering and the derivative representation (sp-frame (b)) (line 91); "The spatial forcing estimate is independent of the certificate."

## Repairs

Step 2 (line 94), "Degenerate-square repair": at r=0 the column of the cut hopping block has four entries and norm 2J; use ||Psi_0(s)||=1, ||Z_0(s)||_HS<=s directly; both forcing terms are bounded by the envelopes 2 sqrt2 J e^{c_a s} and 2 sqrt2 J s e^{c_a s}, "Thus the stated constants include r=0." Applied in cg-volume (b), step 2 and the remark Repair. Step 4 gives the three evaluations as printed in cg-volume (c); they are tighter than the report's printed bounds (4.4e-9, 2.7e-5, 3e-8), which remain valid.

## Gaps

The estimate is deterministic and for the wave, the derivative arrays and the normalised Gram matrices in trace norm; it says nothing about eigenvalues or ranks. "This sufficient size does not establish accuracy on the sampled smaller squares" (step 4).

## Checked

Step 4 (line 96): L_12(1, log 12) = 3.98617e-9 to upward rounding, L_12(2, log 6) < 2.598e-5, 6(2.309*64)^2 L_180(64,1) < 2.259e-8, monotonicity in t; 8*361^4 bytes about 136 GB. Review50_scratch/exact.log prints, in floating point, 3.986161821104636e-09, 2.5976367892807526e-05 and 2.258548738159331e-08 (6(sigma t)^2 L at r=180). The closed form is not sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
