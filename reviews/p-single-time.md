# p-single-time

## Verdict

REVIEW15 verdict table, row 4 (line 10): "CORRECT. The scaling law is already accepted. The explicit per-input enclosure (12) is valid." Audit of §6 steps 1-3 in review §6 (lines 99-103). Accepted statement 4 (line 130): "On the lattice for fixed d ≥ 2, τ ∈ ℝ, Jt = h^{−τ} and h↓0, the normalized square escape is k_dV_d(τ) + O_{d,τ}(ℓ^{−1/8}) with normalization 4h^dℓ^{d−1} … V_2(τ) = max(0, min(1, τ)). The finite Gaussian-moment computation (12) has error padding 3·2^{−k}/(4h^dℓ^{d−1}) with the prescribed k in §6 step 3. Uses l-axial (a) and l-volume (a), (d) for the inherited law."

## Repairs

None required.

## Gaps

- The law (1) is the one already accepted in l-axial; the error constant is unspecified there. "The computation gives a certificate for each input and the rate assertion still uses l-axial" (review line 103).
- The inherited results (l-two (c), c-log, the nearest-neighbour coefficient, s-distance (2), the conjecture t-next (b)) are reused, not re-proved; they are listed in the remark Inherited results.

## Checked

- At d = 2, k_2 = 1/√3 = 2π∫ρ³ (review line 101; REPORT15 §8 item 3).
- k such that 4ehs/k ≤ 1/4 and es√(2/k) ≤ 1/4, so the norm error of Y_k is at most 2^{-k}; the squared-norm error is at most 2·2^{-k} + 2^{-2k} ≤ 3·2^{-k}; the excess of the right side of (2) over the actual normalized error is at most 6·2^{-k}/D ≤ 6h^{d+2}/D (review line 103). Analytic, not sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
