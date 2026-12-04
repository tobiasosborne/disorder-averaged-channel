# e-square

## Verdict

ACCEPT AFTER REPAIR (REVIEW_D3.md, table row e-square, line 5, and section e-square, lines 60-96). The table: "Both limit laws and the joint first correction hold. The transfer error and weighted reset limit need explicit control. The quoted evaluations of the limiting function are sampled." Line 62: parts (a) to (c) are the result and steps 1 to 6 of REPORT sec. 5, with m renamed d and F renamed Psi; the numerical evaluation of Psi in the source is itself sampled and must be labelled as such.

## Repairs

1. Words and deletion of dwells: c_{d,l}, average M_n, expected deleted time 2lt/(d+2l+1), norm change at most twice the deleted time times the largest column Hamiltonian norm. Applied (step <1>1, sub-steps <2>1, <2>2).
2. Transverse ring coupled to the infinite lattice on [-2d,2d]; discrepancy 2 sum_{j>=d}(2Jt)^j/j!; maximum of the potential O(sigma sqrt(log 2M)); mean comparison error; L^2 convergence; exp(-J^2 delta) M_d + o_{L^2}(1); squaring. Applied (step <1>1, sub-steps <2>3, <2>4).
3. Transfers: F_j, x_j, y_j, G_j; Taylor expansion with error bounds; exponential version e^{G_j}F_j with contraction bound; moments of Dirichlet dwells; cubic and quadratic error sums. Applied (step <1>2, sub-steps <2>1 to <2>4).
4. Bridge and reset limit: convergence to a Brownian bridge, D => sqrt(2 delta) B, law of large numbers for the weights, reset expansion, repeated indices, joint convergence, tail bound, Poisson normalisation. Applied (steps <1>3, <1>4).
5. Covariance 2 delta (diag l - l l^T), characteristic function exp[-delta(sum l_i chi_i^2 - (sum l_i chi_i)^2)], meaning of the formal D-dot*. Applied (step <1>5).
6. Square and small delta: absolute bound, corner error o(delta_d), Stirling; the one-reset coefficient -(2/3)J^2 sigma^2 delta^2; joint limit with l = 1, the all-forward probability, the reset phase error O(delta_d^(3/2)). Applied (step <1>6, sub-steps <2>1 to <2>6).
7. Numerical remark: "against the limits 0.74194, 0.31352, 0.03941" replaced by "against sampled estimates 0.74194(3), 0.31352(8), 0.03941(3) of the limits"; 0.94282 at delta = 0.008 labelled an evaluation of the formula. Applied (remark Check).
8. Dependencies: the proof uses the Gaussian column average and independent dwell schedules and does not rely on the bridge representation; the comparison with the KO field belongs in a remark. Applied: in-ko removed from the dependency list; comparison placed in a remark.

## Gaps

The referee does not derive the coefficient of the first finite-d correction at fixed delta > 0 (stated in the report as not derived). All four central estimates at delta = 0.4 lie above the predicted limit; these are comparisons of central values, not tests.

## Checked

Deterministic recomputation of Psi (expand the exponential in the variance, simplex moments, E chi^(2r) = J^(2r) binom(2r,r), Taylor degrees 15 and 16 as bounds, 18 Poisson resets with geometric tail): Psi = 0.9428242998, 0.7419445756, 0.3135755778, 0.03938733975 at delta = 0.008, 0.04, 0.15, 0.4 (J = 1, sigma = 2.309); the three sampled limit estimates are compatible. Also: e^(-(2+2.309^2) 0.4) = 0.05326, about 33 reported standard errors from 0.04076(38); linearisation 0.941348152 at delta = 0.008; the similarity-transform check 2a sinh(theta) = d. The output logs support the stated clean comparisons and the sampled one-sided, enlarged-buffer and small-delta values; these concern patches and selected schedules.

## Scope of this record

The referee read the node file and its source (the node file's statement and proof were compared with the report section); the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
