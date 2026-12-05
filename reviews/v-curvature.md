# v-curvature

## Verdict

REVIEW20 summary table item 5 (line 11): "Critical-transfer curvature and scale expansion" **CORRECT**: "Formula (19) at all h>0 and both errors in (20) for ℓ≥4." Item 6 (line 12), "Deterministic numerical checks": **CORRECT**, "Reproducible floating-point checks with uncertified discretization and truncation errors." Detailed verification: §4 ⟨1⟩3 (lines 120-122) and ⟨1⟩4 (lines 124-133); accepted statement 5 (REVIEW20 line 252): "As a deterministic numerical check at σ/J=2.309,6,12, the respective approximations to s_h are 1.308638, 2.291799, 3.054915. The numerical calculations carry no interval certification. Identification of s_h as the physical profile scale remains subject to (17)."

## Repairs

None required.

## Gaps

- The identification of s_h with the scale of the physical profile is subject to (17) and is not asserted (accepted statement 5; summary item 3 NOT PROVED).
- The numerical values of s_h carry no interval certification (REVIEW20 §5: "six displayed decimal places of s_h reproduced by the independent method and without an interval certificate").
- The three disorders σ/J = 2.309, 6, 12 have ℓ = 0.837, 1.792, 2.485, below the range ℓ ≥ 4 of (20).

## Checked

- REVIEW20 §5 "Independent checks" (`curvature.py`): differentiating the Bessel recurrence directly and solving the differentiated Schur eigenvector equation (three dense cutoffs, five tail truncations), floating point: 2MhΛ(0) = .804631247960, .532960662936, .353581815901; v_h = .428133269387, 1.313085236454, 2.333126374374; s_h = 1.308637871050, 2.291798626803, 3.054914973857 at σ/J = 2.309, 6, 12. The author's two methods (Bessel; angular kernel on even functions with 3,072 subintervals) agree to the displayed precision (REPORT20 §7: 1.308638/1.308638, 2.291799/2.291798, 3.054915/3.055182), the settings (N,L,Δt) = (6,2048,.005) and (9,16384,.0025) changed s_h by less than 4e-9. Floating point, no interval certificate.
- The referee also recomputed the reference-step variance at four values of ℓ (`check.py`). The inequalities (20) are analytic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
