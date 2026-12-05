# cg-numerics

## Verdict

NUMERICS (sampled and floating point), reproduced in the parts named under Checked; not refereed as mathematics. REVIEW50 verdict table rows 4 to 6 (lines 10 to 12): row 4 "CORRECT AFTER REPAIR | The integer triples are empirical threshold crossings. Specify the sample uncertainty, distinguish paired from unpaired ranks, and label the error on a relative volume change as specified in section H."; row 5 "CORRECT | Four floating-point comparisons on the specified nine-site open square, conditional on training. A code and finite-system check only."; row 6 "CORRECT AFTER REPAIR | The two counts concern stated list prescriptions. Enforce the exact uniform zero, distinguish the tabulated horizon from a maximal time, and confine the propagation observation to the small test. No new collective-basis certificate." Sections H (lines 113 to 129) and I (lines 131 to 138), J (line 142). "The finite-volume ranks and tiny residual check may be archived as numerics with the qualifications in H and I. The conditional counts may be archived as model estimates." (section J, line 144).

## Repairs

Item 4 (H.2, line 116): replacement wording, applied in cg-numerics B. H.4 (line 127): the paired error column is relabelled "paired difference +- paired-difference SE, both in percent of the observed 25-square mean", with the ratio errors; applied in B. H.5 (line 128): absolute difference of raw traces divided by (sigma t)^2, -0.00044423 +- 0.00008284; the unmet volume demand; applied in B and Scope. Item 6 (I.6, line 138): replacement wording, applied in F. I.1 to I.3 (lines 133 to 135): the counting rules as model calculations on point estimates, the exact-zero repair (the 625-th squeezed occupation 4.55e-17, score weight 753 dropped; corrected integer list sizes 24587225297604100715569991836073 and 355441240155088529222899334183161090), applied in D. I.5 (line 137): the nine-site residual experiment as a check of code on a small system; applied in E. I.4 (line 136): the REPORT38 comparison with the corrected remark that the two papers' counts are different list prescriptions; applied in the remark Comparison.

## Gaps

Not covered by any check: the full 2000-field ensemble was not redrawn by the referee; no certified plane rank at Jt=4.7 ("Neither these data nor the deterministic bound at radius 12 give a certified plane rank there", H.3); volume convergence of the late (Jt 16 to 64) spectra (open); absolute tails at 1e-4 and 1e-6; the identification of the geometric model with the state ("The probability law assumption and sample error have not been turned into enclosures"); no lower bound of the model size on the actual walk; no trend with lattice size or horizon from the 3x3 check. No new enclosure is computed.

## Checked

Section J (line 142) and review50_scratch: the referee re-generated the 200 matched fields on the 25-square at Jt=4.7 and 64 (matched.py; squeezed trace 17.19094129 vs 17.19093791 on the coupled 33-square at 4.7); a seed replay at all times and volumes reproduced six saved field diagnostics; both spectrum reductions were replayed from the saved per-batch summaries; the paired and third-volume reductions, geometric counts (integer coefficients for keys, extended floating precision for model masses; audit.py, audit.log), plots, finite-difference and hierarchy checks and the complete small residual experiment were replayed; twenty regenerated CSVs matched their sources byte for byte (compare.log). The three stability fractions of H.3 reproduce on the saved sample. The ratios and relative changes of the 3x3 experiment were recomputed (-0.960%, -3.234%, +5.867%, -3.877%; ratios 9, 9, 9.011, 8.996). Sampled and floating point throughout.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
