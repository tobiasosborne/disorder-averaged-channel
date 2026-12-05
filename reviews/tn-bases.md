# tn-bases

## Verdict

Verdict table row 4 (REVIEW43 line 10): "4 | CORRECT AFTER REPAIR | The squeezed estimate holds for the actual evolved state. An unrestricted normalized superposition of dwells admits no uniform finite-dimensional approximation. The grid bounds the true patch observable." Section 4 "Local bases and conserved-coordinate grid, §4 and §7" (lines 59 to 91): the single-dwell Poisson law, the dwell-family bounds (12) and the infinite dimension of the exact span (line 61); "Corrected coherent-sum statement" ⟨1⟩1 (lines 63 to 67); "Proof including interference" ⟨1⟩2 (lines 69 to 74); the sentence "An extension to arbitrary normalized finite sums of dwells with 0≤s≤S, S>0, is false." and its proof (line 76); (14) and the time-mixture loss (line 78); the bin cubature (13), the characteristic-function grid and the Gauss–Hermite alternative, and (16) (line 80). Accepted statement 4, first part (line 166). This node holds the first part; the second part (the grid at the benchmark) is tn-grid.

## Repairs

REPORT43 summary item 4 says that "a displaced and squeezed basis gives a linear upper bound even for a coherent sum of paths." The referee corrects this: the squeezed estimate is for the actual joint state U_H(t)Ω, with D_y(t) between 0 and S·I; the discarded squared norm is at most (sinh r + e^{-r}‖(D_y(t)−c)Ω‖)²/d_y, and with c = S/2, e^{2r} = sqrt(1+S²) it is at most (sqrt(1+S²)−1)/d_y; an arbitrary normalised finite sum of dwells with 0≤s≤S admits no uniform finite-dimensional approximation, because the span is dense in Gaussian L² (Fourier uniqueness; the transform is entire), so a normalised vector in the span has residual tending to one against any proposed finite-dimensional target. Applied in parts (f) and (g) of the node and in steps ⟨1⟩8, ⟨1⟩9, ⟨1⟩10; the node's remark "Repair" says what the report claimed and what was changed.

## Gaps

The statements (2) and (5) concern averaged probabilities, not vector norms of a discrete-register wavefunction; "(15) concerns projection at specified times"; the report notes that evolving indefinitely with a moving truncated Hamiltonian would require its residual or the explicit projection schedule. The spectra of the reduced one-site states are not measured here (the separate experiment of BRIEF44); (14) and the strong-disorder form of (14) (through z-threshold at R=j−1) are upper envelopes. The referee records that the Gauss–Hermite alternative and the (13) and (16) bounds "hold with the constants in §4" and that "the time tail, cube tail and rounding error are each at most α" (line 80), without a separate rederivation of each constant.

## Checked

Nothing was computed or rerun for this row. Line 61: Poisson coefficients, Chebyshev window, Vandermonde argument, mesh proof and Gram row sums (norm at most 1+2/(e²−1)). Lines 69 to 74: the identity U*a_{r,c}UΩ = sinh r a†Ω − i e^{-r}(D_y(t)−c)Ω, the optimal centre, the variance bound c(S−c), the choice e^{2r} = sqrt(1+4A²) and 2(sinh²r + e^{-2r}A²) = sqrt(1+4A²)−1. Line 76: the density and non-uniformity argument. Line 78: the half-plane factorial bound and the use of z-threshold at R=j−1.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN3 (part (a), steps 1, 4, 7): CORRECT AFTER REPAIR, with a change of the statement. (a): the Chebyshev bound 1 − 4/s² requires s > 0; at s = 0 the law is the unit mass at zero (g_0 = |0⟩). Statement (a) and step ⟨1⟩1 changed to the referee's wording. Step ⟨1⟩7: the sentence on the creation operator replaced by the referee's (a†_y U Ω = U a†_y Ω + i U D_y Ω, from a† = v − a and aΩ = 0); the strong-disorder deduction replaced by the referee's text distinguishing the plane (z-threshold (c) at R = j−1, d = j) from a finite induced patch (finite-graph spectral estimate of s-rate (a) and the walk counts of z-threshold step 8). The node now depends on s-rate (accepted).
- TN4 (the remark "Not refereed", compressed potential of the register): CORRECT (remark true for the bounded register, i.e. the clipped or midpoint version). The remark is reworded: heading and first sentence now say it was refereed in REVIEW_T6b (item TN4), with the referee's precise form (midpoint values r(v), tails assigned to the outermost midpoints, potential norm at most σV, state error σTV/m_v + 2√(2N e^{-V²/2}), commutator sum 8JσV). It stays a remark.
- TN5 (Reading (ii), zero-based number cutoff): CORRECT; no change. For s > 0 and 1 ≤ d ≤ s²/2, Pr(X < d) ≤ 4/s²; equality in the cutoff condition is no problem; for small s the bound can be vacuous.
