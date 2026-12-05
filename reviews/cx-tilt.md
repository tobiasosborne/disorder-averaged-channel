# cx-tilt

## Verdict

Verdict table row 1 of REVIEW37 (line 9): "1. Tilt and upper wall | **CORRECT** | Free leading spectral projection and the compact-coordinate asymptote of the specific positive solution of cf-boundary (5)." Section "First-correction components, §3.1" (lines 74 to 100): step 1 "Tilt" (line 76), steps 2-3 "Regularity and compact-coordinate asymptote" (lines 78 to 80), step 4 "Scalar intercept" (line 82). Accepted statement 3 (line 118).

## Repairs

None required (verdict CORRECT). The node follows the referee's wording: the sup norm is used in the outer part of the finite-part estimate ("Use the actual sup norm here", line 80); the projection derivative is a transform-coefficient assertion ("A killed density expansion with a uniform first-order remainder would be a further result", line 76); the sign of +k_E comes from the limiting increment -log L of the compact height (line 82).

## Gaps

- No killed density expansion with a uniform first-order remainder is claimed (REVIEW37 line 76).
- The norm ||g||_{C^{1/8}} of the error bound is not defined in the report; recorded in remark Reading (ii).
- Evenness of the pressure is proved on the disk |theta| < R_c of the isolated eigenvalue branch (remark Reading (i)), not on the whole real tilt line.
- The intercept (3) is a one-boundary intercept in the coordinate Y; it gives neither the lower boundary nor the physical two-boundary coefficient (see cx-open).

## Checked

The referee read the proof (lines 76 to 82). The closed-form normalisation (constant test: I_g = 0, intercept log 2) is an identity check of the report (section 4), recorded in cx-fits. No computation checks (1) to (3) of the node as inequalities.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- CX2: the reading ‖g‖_{C^{1/8}} = ‖g‖_∞ + [g]_{1/8} and the assembly of (2) are correct. CORRECT AFTER REPAIR: step ⟨1⟩4 sub-step 3 identified 𝒴_0 g/(4g) with 𝗄_E + δ_+(E), which is false by ½ log 2; replaced by the referee's text (centering the solution of the corrector equation). The statement, including the intercept (3), is unchanged. CX3 ((a), evenness on |ϑ| < R_c): CORRECT.
