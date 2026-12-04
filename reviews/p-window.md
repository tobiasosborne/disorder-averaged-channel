# p-window

## Verdict

REVIEW15 verdict table, row 3 (line 9): "CORRECT. The O_{h,m}(log² s/s) window estimate extends to noncentered boxes. The positive return kernel gives the literal absolute-weight bound in the certified range." Audit of §4 steps 1-5 in review §4 (lines 71-81). Accepted statement 3 (line 129): window error at most min(1, H_m[1+log(2s)]²/s) for s = σT ≥ 1; at 0 < r ≤ 1 the expected absolute off-diagonal pair weight in 0 < |g| ≤ r on any finite patch is at most mD_0 r[1+log(2/r)]²; the lattice gap measure has the same total-variation bound there; the finite-patch physical-gap version has α = 1/2, C_B = 16mD_0√h on 0 < δ < J; the L^p bound with n_0, β, B_0, q, p.

## Repairs

None required for this result (row 3 is "CORRECT"). The node uses the repaired positive-measure transfer of p-gap-measure (review §3) for the lattice form of (3) (review line 81: "Its lattice form follows from the transferred positive-measure estimate in §3 of this review").

## Gaps

- The strong-disorder range σ/J ≥ 11.85 is the one in h-certificate (review line 121).
- "This is an integral regularity estimate, and (5) controls integrated mass near zero" (line 81): no pointwise bound on the density. The benchmark f-target stays open (line 121).

## Checked

- Independent high-precision evaluation of ν(1/11.85) = 0.99988616785039920452… (review line 119); the bound on this endpoint and its validity throughout the interval come from the checked h-certificate.
- The dyadic factor Σ_{j≥0}(j+1)²/2^j = 12 and the logarithmic primitive checked exactly by the referee's script (line 118).
- sin w/w ≥ 1 − w²/6 ≥ 23/24 for |w| ≤ 1/2, so the kernel exceeds 1/2; D_0 = 2 + 4H_1 as printed (line 77). Maximum 16exp[−(3−log 2)/2] < 16 (line 79).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
