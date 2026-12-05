# tn-time

## Verdict

Verdict table row 7 (REVIEW43 line 13): "7 | CORRECT | Uniform reconstruction on bounded time intervals, with explicit amplification of Abel input errors." Section 6 "Time reconstruction, §6" (lines 102 to 106): the normalised Gaussian convolution has c_t ≥ c_* = exp[−1/2−b(T+1/a)]/√(2π) "by the interval [t,t+1/a]. This proves uniformity including t=0"; the first absolute moment of k_a is √(2/π)/a; the Gaussian energy tail and ‖G‖ ≤ 1/b; the derivative bound and the maximal half-cell excursion; the squared-norm difference 2u_*+u_*²; Σ_j|w_j| ≤ K/(π c_*); the identity A_R((m+j+1)/t_0)/(m+j+1) = ∫_0^1 y^{m+j} P_R(−t_0 log y) dy, the beta density, mean 1/2, variance 1/[4(2m+3)]; the 16Jt_0/√(2m+3) and 4/(2m+3) terms; "For common input error e, its worst-case multiplier lies between 2^m C(2m,m) and ((2m+1)/(m+1)) 2^m C(2m,m) ... The smaller multiplier is already at least 8^m/(2m+1). This explicitly accounts for ill-conditioning." Accepted statement 7 (lines 174 to 182).

## Repairs

None required (verdict "CORRECT").

## Gaps

"Uniformity needs such error control over all the requested rates (m+j+1) log 2/t" (line 106). The five-bump four-data obstruction is confirmed ("proves the four-data obstruction on general smooth probability curves, with no inference about nonidentifiability within the specified Gaussian Hamiltonian family") but is not in the list of accepted statements; the node records it in a remark. The reconstruction error depends on explicit choices of a, K and the mesh (no rate of convergence is asserted beyond the explicit expressions).

## Checked

Nothing was computed or rerun. All constants were rederived analytically (lines 104 and 106).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN3 (clock lower bound, beta reconstruction, 8J commutator bound, step 8 binomial sums, m = 0): CORRECT; no change.
