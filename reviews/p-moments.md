# p-moments

## Verdict

REVIEW15 verdict table, row 5 (line 11): "NOT PROVED. The scalar implication (13) ⇒ (14) and the moment prescription (15) are CORRECT. The hypothesis (13) for the lattice and its coefficient c remain missing." Audit of §7 steps 1-4 in review §7 (lines 105-113). Accepted statement 5 (line 131): "For every h > 0 and fixed finite R, (15) determines the signed escape gap measure among finite signed measures with all exponential absolute moments. If its real even off-zero density is c e^{−|g|}log(1/|g|) + w(g) with w ∈ W^{1,1}(ℝ), the single-time correction is πc/(σt) + o(1/t), and the ordinary-window correction is [πc log(σT) + π(cγ_E + w(0)) + o(1)]/(σT). The dependencies are accepted statement 1 and the polynomial norm estimate of §6 step 3. The condition and the coefficient are hypotheses of this entry."

## Repairs

None required for the scalar implication and the moment prescription.

## Gaps

- The hypothesis (13) for the lattice, the coefficient c, and any sharp lattice equivalent are not proved (verdict row 5); they are recorded in p-open.
- "The condition includes control of the density at nonzero frequencies. A small-gap exponent alone does not determine (14)" (report, §7 statement).

## Checked

- Referee's exact script (review_scratch/check_exact.py, review line 118): the Boole coefficient identity on three distinct poles; the escape gap moments at R = 0 of orders two and four on a radius-two diamond: −8h² and −16h² − 168h⁴. Identities, no disorder sampling.
- Step 2: the integral 2(γ_E + L_s)a_s by differentiation and zero initial value (review line 109). Step 3: primitive bounded by 4 uniformly, limit π/2, error at most 2∫|w'|min(6, 2/(sy))dy (line 111).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
