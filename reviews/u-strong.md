# u-strong

## Verdict

REVIEW16 summary table (line 13), item 4, "Strong-disorder window": **CORRECT AFTER REPAIR**. "The chain proof and constants are given below, including truncation and the full range of times needed for the first crossing." Detailed verification: §4 "Strong-disorder window, §8 steps 1–4" (lines 158–180, steps ⟨1⟩1–⟨1⟩4). Accepted statement 4 (REVIEW16 §6, line 216): for 0<h≤exp[−exp(10000)], 2≤d≤ℓ^{1/1000}, 0≤τ≤d the sum of absolute errors in (23) is at most ℓ^{-1/20}; the half-line plateau ~ √(3π/8)(4Mhℓ)^d/(ℓd²); escape in either direction is twice; the fraction tends to F(√3ξ/2) and log(JT_f)/(ℓ√d)→(2/√3)F^{-1}(f).

## Repairs

- Step ⟨1⟩1 (line 160): "a direct chain truncation which avoids importing the square-lattice conclusion of w-congruence (a)": h ≤ b ≤ 3ℓh, .99ℓ ≤ r ≤ ℓ, D_h ≤ 4h^{-2}, C'_h ≤ h^{-2}, static error h^{1.98(d+1)−2} < h^{d+1}, dynamic error 16h^{15.84(d+1)−d−2} < h^{d+1}, covering JT ≤ 1. Applied: step ⟨1⟩1 of the node.
- The exclusion estimate of w-congruence (b) on the chain (line 162). Applied: step ⟨1⟩2.
- The chain congruence version of w-congruence (c) (line 164). Applied: step ⟨1⟩3.
- The hypotheses of w-upper and w-retained, with the error budget 5ℓ^{-1/6}+2Nℓ^{-1/12}+(N+1)ℓ^{-2}+2h^{d+1}/U_d, and the uniformity for JT ≤ 1 (lines 166–178). Applied: step ⟨1⟩4.
- The constants of the limit and the strict monotonicity of F (line 180). Applied: step ⟨1⟩5. The referee notes that "The Brownian range formula is already proved by the heat-kernel argument in l-sqrt, so the input-only in-range row is unnecessary as a dependency" (line 204).

## Gaps

- The error combination of w-window and the crossing argument of w-crossing are "used with the chain estimates proved above" (REVIEW16 line 216); the node does not cite them.
- All limit statements take d→∞ inside the joint window, which forces h↓0 (line 180); no fixed-h statement.
- Nothing unrefereed in this node. The node depends on `w-congruence` (status checked) and the other accepted nodes listed in the head.

## Checked

- The referee checked the threshold arithmetic by hand in the text (line 162: with u = log ℓ ≥ 10000 the positive logarithms are at most 10⁶(e^{.002u}+u+1) < e^{.02u}/64, and the suppressions have logarithms at most −e^{.02u}/16; line 178: the second budget term after division by ℓ^{-1/20} is at most 2·10⁴e^{−(1/12−.002−1/20)10000}) and the prefactor √(3π/8)/(ℓd²) analytically (line 180).
- No sampled quantity.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
