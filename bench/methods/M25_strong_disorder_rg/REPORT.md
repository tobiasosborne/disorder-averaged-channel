# M25 strong-disorder diagonalisation and rooted rectangle expansion

## 1. Method in one paragraph

I diagonalize bare resonant components on a Dirichlet square and sweep exact two-label Jacobi rotations over successively longer distances. The small-angle rotations resum powers of hopping over detuning, while the component diagonalizations and large-angle rotations handle small denominators. An independently computed Schrödinger defect gives per-sample probability intervals, which are transferred to the continuous-disorder infinite-lattice mean at finite times. I also sum connected site weights grouped by the sides of their bounding rectangle. A difference of four exact rectangle calculations evaluates each truncation without enumerating its site clusters. The two calculations target uniform disorder and the central initial state.

- J. Z. Imbrie, *Multi-Scale Jacobi Method for Anderson Localization* (2016). [Communications in Mathematical Physics](https://doi.org/10.1007/s00220-015-2522-6)
- M. Rigol, T. Bryant and R. R. P. Singh, *Numerical Linked-Cluster Approach to Quantum Lattice Models* (2006). [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.97.187202)
- A. B. Kallin, K. Hyatt, R. R. P. Singh and R. G. Melko, *Entanglement at a Two-Dimensional Quantum Critical Point: A Numerical Linked-Cluster Expansion Study* (2013). [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.110.135702)
- A. Maurer and M. Pontil, *Empirical Bernstein Bounds and Sample Variance Penalization* (2009). [Paper](https://arxiv.org/abs/0907.3740)

## 2. What is computed exactly and what is approximated

**Rotations.** The initial resonant graph has a nearest-neighbour edge when the bare detuning is at most twice the hopping. I use dense symmetric diagonalization on each connected component with at most 16 labels and assign its eigenvectors to the original site labels in energy order. Larger components are left for the pair sweeps. After the block change of basis, a sweep sorts eligible label pairs by the magnitude of the transformed hopping at the start of the sweep and visits each pair once. The pair eigensolve uses the small-angle branch, with first-order angle proportional to hopping divided by detuning. It removes the selected coupling at the moment of rotation and regenerates other couplings. Separate runs restrict the Manhattan distance between labels to 1, 2, 4. The sweep count is the iteration order of this calculation. A product of restricted rotations can spread an eigenvector over greater distances than the individual rotations. The final unrestricted sweeps, called *polish* in the CSV, start from the last stage at the largest restricted range. They measure what would be gained by removing the range restriction. Exact dense diagonalization of the same sample and box is used as an independent control. Repeated hops on a single near-resonant bond motivate the exact local rotations, since increasing the hopping order alone need not increase the power of $1/W$. [M04 report](../M04_time_series/REPORT.md)

For each stored real matrix $U$ and diagonal $D$, I compute the finite-time approximation $Ue^{-itD}c$ with $c=U^Te_0$. The finite-square Cesàro approximation is $\sum_j c_j^2\sum_{x\notin\Lambda_R}U_{xj}^2$. The finite-time certifier uses the stored matrices and the original sparse Hamiltonian. For the Cesàro calculation, simple eigenvalues are almost sure under continuous onsite disorder in finite volume. I report the finite-volume values and compare their drift with other volumes.

**Rooted rectangular truncation.** Define $F_{ab}$ to be the expectation of the *sum* of escapes from every root of an $a$ by $b$ rectangle, with $\Lambda_R$ centred at the corresponding root. For any finite site set, Möbius inversion of this root sum gives connected site weights, since the root sum is additive over disconnected components. Group these weights by the sides $i,j$ of their translated bounding rectangles into coefficients $B_{ij}$. Each coefficient has $(a-i+1)(b-j+1)$ embeddings in $F_{ab}$ when both sides fit. Thus the mixed difference $S_m=F_{mm}-F_{m-1,m}-F_{m,m-1}+F_{m-1,m-1}$ sums every rooted connected weight with bounding sides at most $m$. Order $m$ includes clusters with up to $m^2$ sites. The four rectangles within one draw share one disorder tile, and different orders use independent streams. A single rectangle eigensolve evaluates every root, time and observation radius. The series truncation omits the weights that span longer sides. I apply binomial Euler averaging of the last five partial sums and the three-point Shanks transform to extrapolate the rectangle sequence.

## 3. Error control

**Finite time.** Write $A=H_LU-UD$, $r_F\ge\|A\|_F$ and $\eta\ge\|U^TU-I\|_F$. The Gram defect also bounds $\|UU^Te_0-e_0\|$. The inhomogeneous Schrödinger equation bounds the wavefunction error on the square by $\eta+t r_F(1+\eta)$ before evaluation roundoff and disorder discretization. In the actual calculation I also use $b=|A||c|$, which gives a pointwise upper bound on the magnitude of the defect vector at all times. Its Euclidean norm can replace $r_F(1+\eta)$ when smaller.

I enclose the infinite-lattice retention amplitude by two comparisons. For a coordinate half-plane at distance $d$, the transition norm is at most $s^d/d!$. Iterating Duhamel across the intervening parallel cuts proves this bound, since the hopping across each individual cut is a partial isometry. In the first comparison, a path through a missing bond requires crossing from the origin to coordinate $L+1$ and returning from coordinate $L$ to the retained strip. The Duhamel convolution of the two one-coordinate bounds gives $\min(2,4t^{2L+2-R}/(2L+2-R)!)$ for the amplitude error. In the second comparison I extend $Ue^{-itD}c$ by zero and bound its residual directly on the infinite lattice. The part inside the square is bounded by $b$. For the shell at distance $d$ from the observation box, split into at most four disjoint pieces by an observation face at that distance. The sum of their norms is at most twice the shell norm, and each Duhamel time integral is bounded by $\min(t,t^{d+1}/(d+1)!)$. The sources across the four exterior sides are bounded by the side norms of $|U||c|$ and have $d=L+1-R$. I take the smaller retention amplitude error, convert it into a probability interval using the triangle inequality, and intersect with the interval from the finite-square outside amplitude plus the volume probability allowance. The escape probability also has the deterministic cap $\min(1,4[t^{R+1}/(R+1)!]^2)$ from the four exterior half-planes.

**Numerical and sampling allowances.** Onsite midpoint draws use 48 random bits and the reported disorder values are powers of two. The midpoint coupling changes the Hamiltonian by at most $W2^{-49}$ in operator norm. A unitary comparison charges $tW2^{-49}$ in the wavefunction norm. The certifier checks the sizes of the rotation and energy entries and validates the residual independently of the eigensolver or Jacobi update. Each sparse residual entry has at most four neighbour terms and two products. Its rounding error is below $2^{-38}$ per entry on the checked range. For the Gram products each column norm is below two, verified first with the crude entrywise dot-product bound, so the Frobenius rounding allowance $2^{-46}n^2$ covers the resulting dot-product errors. For the absolute matrix-vector profiles, $2^{-35}n$ per row covers residual rounding and the binary64 dot-product error at the largest checked site count $n$. The residual and profile norms inflate the sum-of-squares evaluation by $1+2^{-28}$.

Phases are evaluated by a degree-18 Taylor polynomial at the dyadically scaled argument of magnitude at most one half, followed by 11 squarings. The Taylor tail is at most $e^{1/2}(1/2)^{19}/19!$. At each Horner step the propagated arithmetic error contracts by at least a factor of two, with local error below $2^{-49}$. The starting phase error before squaring is bounded by $2^{-46}$. At phase error $e$, one squaring increases it to at most $(2+e)e+2^{-48}$ on the near-unit-modulus range used here. The net phase allowance in the vector norm is $2^{-25}$, including multiplication by $\|U\|\|c\|$. The extra $2^{-42}n^2$ covers phase-weighted products and projected norm evaluation. Strip bounds and caps are evaluated as rationals and rounded upward. Final probability arithmetic has an additional $2^{-36}$ allowance. These allowances assume standard binary64 rounding in the NumPy and BLAS operations.

Each sample contributes a lower and an upper endpoint for its infinite-lattice probability, saved in the Jacobi NPZ files. I apply a one-sided empirical Bernstein inequality to each endpoint sample, with $\delta=0.025$ per side and the analytical cap as its range. The endpoint variance uses a rounding allowance and the logarithm is bounded upward by $3.69>\log(40)$. The resulting interval is pointwise 95% under the IID random-bit model for the sampler. A clipped-by-cap interval can be useful even when the rotation contributes little. Coverage applies to each reported number individually.

**Dephasing and clusters.** The time-dependent residual bound covers finite times. For a finite square, a gap diagnostic compares the minimum separation of the approximate eigenvalues with the residual plus the correction for the polar factor of $U$. If $g>2\rho$, where $g$ is the minimum approximate gap and $\rho$ bounds the defect in that orthogonal basis, Weyl's inequality pairs the eigenvalues uniquely and the eigenvector equation controls the sine of the angle by $\rho/(g-\rho)$. I use the resulting scale $6(\eta+\sqrt{2n}\rho/(g-\rho))$, capped at one, as a diagnostic of sensitivity of the finite-square observable. I also measure the errors directly against paired dense diagonalization. Spectral changes with square size remain uncontrolled. For the NLCE I report per-order Monte Carlo standard errors, the jump between independent orders, and the denominator signal-to-noise ratio for Shanks. A rigorous mean interval would require outward enclosures for each numerical finite-rectangle propagation and a concentration bound for the signed paired difference, in addition to the deterministic omitted-span estimate. The trivial signed range grows as the rectangle area and makes the concentration interval wide at later times. The linked-cluster rows leave the interval cells empty.

## 4. Results

**Independent validation.** Across matched disorder draws and short times, the largest polished discrepancy from the shared exact-locality Chebyshev implementation was 1.18e-09, with largest positive interval violation 0. The analytic dimer and clean return checks differed by 4.05e-15 and 2.22e-16, respectively. The independently integrated bond average and its sampled rectangle implementation agreed within 0.67 sampling SE across the time grid. The order-two face deletion agreed with explicit subset Möbius inversion within 3.053e-14. The phase check against complex exponentials differed by 2.82e-13. The maximum difference between polished Jacobi and paired dense diagonalization in the long-square production cells, including their Cesàro values, was 4.42e-11. [Validation data](validation.csv)

**Resonance and residual diagnostics.** A bare resonant bond has probability $4/W-4/W^2$ on the tested grid. “Omitted resonance near root” means an excluded label pair after the last restricted sweep with $|B_{ij}|>10^{-4}$, $|D_i-D_j| ≤ 2|B_{ij}|$ and at least one of the two squared root overlaps at or above 0.01. The size-cap statistics use the bare components. Paired errors below measure whether those structural events defeat the observable on the same Hamiltonian. [Full diagnostics](resonance_diagnostics.csv)

| W | L | Draws | Bare bond law | Observed bonds | Root in block | Root exceeds cap | Any block exceeds cap | Median max size | Omitted resonance near root |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 4 | 4096 | 75.0% | 75.0% | 98.7% | 98.4% | 100.0% | 79 | 100.0% |
| 4 | 8 | 96 | 75.0% | 74.6% | 100.0% | 100.0% | 100.0% | 281 | 100.0% |
| 8 | 4 | 4096 | 43.8% | 43.9% | 89.4% | 50.3% | 81.3% | 24 | 99.7% |
| 8 | 8 | 96 | 43.8% | 44.1% | 94.8% | 65.6% | 100.0% | 58.5 | 100.0% |
| 16 | 4 | 4096 | 23.4% | 23.5% | 65.0% | 0.4% | 0.8% | 7 | 64.2% |
| 16 | 8 | 96 | 23.4% | 23.6% | 65.6% | 0.0% | 3.1% | 11 | 81.2% |

Median global Frobenius residuals at successive range and sweep settings are below. The root-weighted column is the upper bound on the magnitude of the instantaneous residual after multiplying by the initial coefficients and taking the entrywise absolute majorant. The edge source is the corresponding sum of side norms of the approximate wavefunction after polish.

| W | L | Blocks | d=1, s=6 | d=2, s=6 | d=4, s=1 | d=4, s=3 | d=4, s=6 | d=4 s=6 p95 | Root-weighted d=4 s=6 | Polished edge source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 4 | 16.97 | 9.96 | 6.997 | 7.218 | 4.523 | 4.455 | 3.572e-10 | 4.799 | 2.433 | 6.503 |
| 4 | 8 | 32.95 | 19.7 | 14.3 | 14.45 | 10.03 | 9.894 | 1.066e-09 | 10.31 | 3.627 | 7.744 |
| 8 | 4 | 14.63 | 10.43 | 7.534 | 5.323 | 3.775 | 3.757 | 2.96e-10 | 5.227 | 1.512 | 3.673 |
| 8 | 8 | 29.9 | 20.39 | 14.58 | 11.07 | 8.054 | 8.003 | 1.055e-09 | 9.457 | 1.894 | 3.047 |
| 16 | 4 | 14.76 | 10.49 | 6.779 | 2.865 | 2.328 | 2.324 | 2.963e-10 | 4.038 | 0.5416 | 0.9901 |
| 16 | 8 | 28.67 | 20.94 | 14.18 | 6.727 | 5.677 | 5.652 | 1.055e-09 | 7.134 | 0.7049 | 0.2737 |

The stratified example below uses the larger square, $R=0,t=4$, and the largest restricted range. It compares the paired absolute errors in samples with and without a size-cap violation at the root and with and without an omitted resonance near the root. The event counts matter when interpreting the conditional means.

| W | Root cap failures | Omitted resonances | All MAE | Cap fail MAE | No cap fail MAE | Omitted resonance MAE | No omitted resonance MAE |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 96 | 96 | 0.05066 | 0.05066 | — | 0.05066 | — |
| 8 | 63 | 96 | 0.0434 | 0.03941 | 0.05102 | 0.0434 | — |
| 16 | 0 | 78 | 0.03362 | — | 0.03362 | 0.03703 | 0.01884 |

As a matched sensitivity check, I also assign the exact block eigenvectors to the site labels by maximizing the summed squared overlaps. This changes which pairs fit the same label-distance cutoff. Both calculations below use the same larger square, sample draws, range and sweep count. The paired MAEs are at $t=4$.

| W | Energy order median residual | Overlap median residual | Energy order omitted resonance | Overlap omitted resonance | Energy order R=0 MAE | Overlap R=0 MAE | Energy order R=3 MAE | Overlap R=3 MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 9.894 | 9.894 | 100.0% | 100.0% | 0.05066 | 0.04685 | 0.1945 | 0.1949 |
| 8 | 8.003 | 7.068 | 100.0% | 100.0% | 0.0434 | 0.04464 | 0.07085 | 0.06045 |
| 16 | 5.652 | 3.999 | 81.2% | 76.0% | 0.03362 | 0.01802 | 0.01419 | 0.01173 |


**Finite time.** “Restricted” means the largest permitted range and last sweep. The paired bias is the mean difference from dense diagonalization on the same larger square, and MAE is the mean absolute paired difference. M01 is the independent infinite-lattice reference. Sample widths are deterministic intervals on the infinite-lattice probability before the sampling confidence allowance. [Reference comparisons](comparisons.csv), [paired diagnostics](jacobi_diagnostics.csv)

| W | R | t | Restricted | Polished | M01 | Paired bias | Paired MAE | Paired error > 0.01 | Sample width restricted | Sample width polished |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0 | 1 | 0.9062 | 0.9299 | 0.9375 | -0.02366 | 0.0276 | 65.6% | 1 | 4.964e-08 |
| 4 | 0 | 4 | 0.9293 | 0.9731 | 0.9743 | -0.04379 | 0.05066 | 83.3% | 1 | 2.527e-05 |
| 4 | 0 | 16 | 0.9399 | 0.9858 | 0.989 | -0.04594 | 0.05129 | 78.1% | 1 | 1 |
| 4 | 0 | 64 | 0.9194 | 0.9844 | 0.9948 | -0.06502 | 0.06782 | 84.4% | 1 | 1 |
| 4 | 3 | 1 | 0.08622 | 0.004048 | 0.004058 | 0.08217 | 0.08217 | 100.0% | 0.006944 | 1.305e-08 |
| 4 | 3 | 4 | 0.3717 | 0.5662 | 0.5625 | -0.1945 | 0.1945 | 100.0% | 1 | 0.008629 |
| 4 | 3 | 16 | 0.4089 | 0.7571 | 0.825 | -0.3482 | 0.3482 | 100.0% | 1 | 1 |
| 4 | 3 | 64 | 0.3863 | 0.7675 | 0.9227 | -0.3812 | 0.3812 | 100.0% | 1 | 1 |
| 8 | 0 | 1 | 0.8389 | 0.8531 | 0.832 | -0.0142 | 0.02138 | 66.7% | 0.997 | 7.333e-08 |
| 8 | 0 | 4 | 0.8493 | 0.879 | 0.8836 | -0.02964 | 0.0434 | 80.2% | 1 | 5.415e-05 |
| 8 | 0 | 16 | 0.8707 | 0.9123 | 0.9202 | -0.04165 | 0.07851 | 82.3% | 1 | 1 |
| 8 | 0 | 64 | 0.8582 | 0.9317 | 0.9334 | -0.07353 | 0.1056 | 86.5% | 1 | 1 |
| 8 | 3 | 1 | 0.03182 | 0.00253 | 0.002524 | 0.02929 | 0.02929 | 97.9% | 0.006944 | 1.029e-08 |
| 8 | 3 | 4 | 0.1528 | 0.2225 | 0.2157 | -0.06975 | 0.07085 | 90.6% | 1 | 0.01157 |
| 8 | 3 | 16 | 0.1975 | 0.4556 | 0.4595 | -0.2581 | 0.2585 | 100.0% | 1 | 1 |
| 8 | 3 | 64 | 0.188 | 0.5382 | 0.5914 | -0.3502 | 0.3502 | 100.0% | 1 | 1 |
| 16 | 0 | 1 | 0.6517 | 0.6589 | 0.6349 | -0.007185 | 0.01467 | 40.6% | 0.7654 | 9.771e-08 |
| 16 | 0 | 4 | 0.6156 | 0.6356 | 0.6426 | -0.02005 | 0.03362 | 64.6% | 1 | 9.7e-05 |
| 16 | 0 | 16 | 0.6668 | 0.7087 | 0.6762 | -0.04186 | 0.08449 | 90.6% | 1 | 1 |
| 16 | 0 | 64 | 0.647 | 0.6901 | 0.6998 | -0.04304 | 0.1647 | 96.9% | 1 | 1 |
| 16 | 3 | 1 | 0.004326 | 0.0007021 | 0.0006746 | 0.003624 | 0.003624 | 3.1% | 0.006944 | 5.285e-09 |
| 16 | 3 | 4 | 0.02359 | 0.03355 | 0.03387 | -0.009954 | 0.01419 | 44.8% | 0.9999 | 0.0127 |
| 16 | 3 | 16 | 0.04766 | 0.1022 | 0.08946 | -0.05451 | 0.05892 | 82.3% | 1 | 1 |
| 16 | 3 | 64 | 0.04268 | 0.1097 | 0.1334 | -0.06704 | 0.07068 | 94.8% | 1 | 1 |

Examples on the smaller square show the effect of the sampling allowance and of the analytical escape cap. The observed bracket averages the lower and upper sample endpoints before the confidence allowance. The sample-width column gives the fraction of disorder draws with certificate width at most 0.02.

| W | R | t | Stage | Estimate | Observed bracket | 95% lower | 95% upper | Analytic cap | Sample width ≤ 0.02 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0 | 0.5 | d4_s6 | 0.5615 | [0.0007109, 0.9603] | 0 | 0.9633 | 1 | 0.0% |
| 4 | 0 | 0.5 | polish | 0.6276 | [0.6276, 0.6276] | 0.6246 | 0.6307 | 1 | 100.0% |
| 4 | 3 | 1 | d4_s6 | 0.04831 | [0, 0.006944] | 0 | 0.006944 | 0.006944 | 100.0% |
| 4 | 3 | 1 | polish | 0.004155 | [0.002571, 0.005739] | 0.002549 | 0.00576 | 0.006944 | 100.0% |
| 8 | 0 | 0.5 | d4_s6 | 0.5181 | [0.07727, 0.8418] | 0.07125 | 0.8472 | 1 | 0.0% |
| 8 | 0 | 0.5 | polish | 0.5562 | [0.5562, 0.5562] | 0.5512 | 0.5612 | 1 | 100.0% |
| 8 | 3 | 1 | d4_s6 | 0.01968 | [0, 0.006944] | 0 | 0.006944 | 0.006944 | 100.0% |
| 8 | 3 | 1 | polish | 0.002574 | [0.0009881, 0.004158] | 0.0009571 | 0.004189 | 0.006944 | 100.0% |
| 16 | 0 | 0.5 | d4_s6 | 0.404 | [0.225, 0.5642] | 0.2169 | 0.5733 | 1 | 0.0% |
| 16 | 0 | 0.5 | polish | 0.4136 | [0.4136, 0.4136] | 0.4063 | 0.421 | 1 | 100.0% |
| 16 | 3 | 1 | d4_s6 | 0.003112 | [0, 0.006944] | 0 | 0.006944 | 0.006944 | 100.0% |
| 16 | 3 | 1 | polish | 0.0006868 | [2.044e-06, 0.002273] | 0 | 0.002302 | 0.006944 | 100.0% |

**Dephased estimates.** The paired MAE measures the error from the approximate eigenvectors in the stated volume. The table gives independent disorder means for different radii and for the published methods. M14 uses its final nested Dirichlet squares, and M02 uses its largest Dirichlet result where available. The ± values give one Monte Carlo SE. The radius drift of the polished estimates and the independent reference differences indicate the separate spatial uncertainty.

| W | R | L | Restricted | Paired MAE | Polished ± SE | M14 ± SE | M02 ± SE |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0 | 4 | 0.931 | 0.02381 | 0.9542 ± 0.00019 | — | 0.9965 ± 0.00032 |
| 4 | 0 | 8 | 0.9298 | 0.051 | 0.9808 ± 0.00071 | — | 0.9965 ± 0.00032 |
| 4 | 3 | 4 | 0.2747 | 0.06929 | 0.3436 ± 0.00039 | — | 0.9447 ± 0.0022 |
| 4 | 3 | 8 | 0.387 | 0.3629 | 0.7499 ± 0.0024 | — | 0.9447 ± 0.0022 |
| 8 | 0 | 4 | 0.8394 | 0.05177 | 0.8887 ± 0.00092 | 0.9399 ± 0.0036 | 0.9465 ± 0.0076 |
| 8 | 0 | 8 | 0.8485 | 0.08059 | 0.9291 ± 0.0048 | 0.9399 ± 0.0036 | 0.9465 ± 0.0076 |
| 8 | 3 | 4 | 0.1514 | 0.08711 | 0.2366 ± 0.00091 | 0.6178 ± 0.0089 | 0.6638 ± 0.018 |
| 8 | 3 | 8 | 0.1881 | 0.339 | 0.5271 ± 0.0086 | 0.6178 ± 0.0089 | 0.6638 ± 0.018 |
| 16 | 0 | 4 | 0.6408 | 0.03827 | 0.6741 ± 0.0027 | 0.6946 ± 0.0041 | 0.722 ± 0.035 |
| 16 | 0 | 8 | 0.6485 | 0.0539 | 0.6987 ± 0.017 | 0.6946 ± 0.0041 | 0.722 ± 0.035 |
| 16 | 3 | 4 | 0.04059 | 0.0349 | 0.07186 ± 0.00096 | 0.144 ± 0.0063 | 0.1471 ± 0.021 |
| 16 | 3 | 8 | 0.04172 | 0.09344 | 0.1345 ± 0.009 | 0.144 ± 0.0063 | 0.1471 ± 0.021 |

On the larger squares, the finite-square gap diagnostic after polish gave an error scale below 0.01 in 97.9% at W=4, 87.5% at W=8, 39.6% at W=16 of the samples. This concerns individual spectra on those squares. The paired dephasing MAEs of the restricted method are reported separately because the residual-to-gap diagnostic becomes vacuous when the omitted couplings exceed the gap.

**Rooted rectangular NLCE.** Selected raw orders are shown here. Each reference row uses the M01 finite-time estimates and M14's final nested-square Cesàro estimate. The full sequence and sampling errors are in the diagnostics. [Cluster diagnostics](cluster_diagnostics.csv) Vertical bars in the convergence figure denote one sampling SE, and dotted lines show the M01 means. [Convergence figure](convergence.png)

| W | R | m | t=1 | t=4 | t=16 | t=64 | Cesàro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 0 | 4 | 0.8209 | 0.9212 | 0.9945 | 0.922 | 0.9297 |
| 8 | 0 | 8 | 0.8318 | 0.8901 | 0.9112 | 0.9212 | 0.9407 |
| 8 | 0 | 12 | 0.8302 | 0.8833 | 0.8878 | 1.077 | 0.9605 |
| 8 | 0 | 16 | 0.8427 | 0.873 | 0.8222 | 0.738 | 0.9526 |
| 8 | 0 | 20 | 0.8153 | 0.9205 | 1.017 | 1.139 | 0.898 |
| 8 | 0 | 22 | 0.7949 | 0.8747 | 1.008 | 0.8833 | 0.8763 |
| 8 | 0 | Reference | 0.832 | 0.8836 | 0.9202 | 0.9334 | 0.9399 |
| 8 | 3 | 4 | 0 | 0 | 0 | 0 | 0 |
| 8 | 3 | 8 | 0.002537 | 0.2169 | 0.473 | 0.5988 | 0.5822 |
| 8 | 3 | 12 | 0.002521 | 0.2143 | 0.4404 | 0.7275 | 0.7321 |
| 8 | 3 | 16 | 0.002564 | 0.1963 | 0.446 | 0.4072 | 0.7192 |
| 8 | 3 | 20 | 0.002448 | 0.2143 | 0.4877 | 0.9019 | 0.422 |
| 8 | 3 | 22 | 0.002559 | 0.2321 | 0.5039 | 0.5045 | 0.5259 |
| 8 | 3 | Reference | 0.002524 | 0.2157 | 0.4595 | 0.5914 | 0.6178 |
| 16 | 0 | 4 | 0.6237 | 0.6594 | 0.6227 | 0.6859 | 0.6626 |
| 16 | 0 | 8 | 0.632 | 0.6349 | 0.6935 | 0.6839 | 0.6968 |
| 16 | 0 | 12 | 0.6508 | 0.6599 | 0.6998 | 0.6388 | 0.6816 |
| 16 | 0 | 16 | 0.6418 | 0.6712 | 0.6323 | 0.7579 | 0.6683 |
| 16 | 0 | 20 | 0.6277 | 0.6669 | 0.6626 | 0.7756 | 0.708 |
| 16 | 0 | 22 | 0.5632 | 0.5654 | 0.6716 | 0.6628 | 0.6897 |
| 16 | 0 | Reference | 0.6349 | 0.6426 | 0.6762 | 0.6998 | 0.6946 |
| 16 | 3 | 4 | 0 | 0 | 0 | 0 | 0 |
| 16 | 3 | 8 | 0.0006724 | 0.03408 | 0.08776 | 0.1246 | 0.1422 |
| 16 | 3 | 12 | 0.0006649 | 0.03532 | 0.08623 | 0.09568 | 0.1356 |
| 16 | 3 | 16 | 0.0006559 | 0.03115 | 0.08747 | 0.09577 | 0.1289 |
| 16 | 3 | 20 | 0.0006081 | 0.03096 | 0.06145 | 0.1684 | 0.2235 |
| 16 | 3 | 22 | 0.0006437 | 0.03277 | 0.0774 | 0.05513 | 0.2331 |
| 16 | 3 | Reference | 0.0006746 | 0.03387 | 0.08946 | 0.1334 | 0.144 |
 
The deterministic truncation bound below applies to the exact expected rectangle difference before disorder-sampling and numerical errors. A pair of hopping paths with a common endpoint forms a rooted closed walk of total length $h$. A walk is omitted only if at least one coordinate spans $m$ or more bonds. The Dyson integration over the two ordered paths gives total absolute weight at most $(2t)^h/h!$ after summing possible splits of the walk. I count the closed walks inside the span cutoff using a mixed difference of rectangle adjacency traces. The same embedding identity as for the rectangle series applies. The code counts through its finite cutoff using integers, bounds the remaining factorial tail and rounds the bound upward. This estimate is independent of disorder and observation radius. The dyadic disorder coupling contributes at most $2tW2^{-49}(2m-1)^2$ to the expected mixed difference, by summing the perturbation bound over the four rectangles and their roots. The remaining numerical and sampling errors of the reported NLCE means are treated empirically. [Tail calculation](cluster_tail.py)

| Order | t=1 bias bound | t=4 bias bound | t=16 bias bound | t=64 bias bound |
| --- | --- | --- | --- | --- |
| 4 | 1.677 | vacuous | vacuous | vacuous |
| 8 | 1.411e-06 | vacuous | vacuous | vacuous |
| 12 | 1.709e-14 | 3.433e+06 | vacuous | vacuous |
| 16 | 1.327e-23 | 107.5 | vacuous | vacuous |
| 20 | 1.34e-33 | 0.0005199 | vacuous | vacuous |
| 22 | 7.179e-39 | 6.338e-07 | vacuous | vacuous |

At the largest order, $m=22$ with 484 sites, “jump” is the last change between independent order means. Shanks is shown if the absolute curvature of its three inputs exceeds three sampling SE. Its delta-method error is in the cluster diagnostics. Euler uses a fixed linear average and its uncertainty here is sampling SE.

| W | R | t | Raw ± SE | Jump | Jump SE | Euler ± SE | Shanks | Curvature / SE | Reference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 0 | 1 | 0.7949 ± 0.026 | -0.0383 | 0.036 | 0.8207 ± 0.014 | — | 0.91 | 0.832 |
| 8 | 0 | 4 | 0.8747 ± 0.04 | 0.03121 | 0.059 | 0.8872 ± 0.022 | — | 1 | 0.8836 |
| 8 | 0 | 16 | 1.008 ± 0.072 | 0.03775 | 0.098 | 0.952 ± 0.037 | — | 0.5 | 0.9202 |
| 8 | 0 | 64 | 0.8833 ± 0.11 | 0.007567 | 0.15 | 1.035 ± 0.053 | — | 1.1 | 0.9334 |
| 8 | 0 | inf | 0.8763 ± 0.045 | -0.1196 | 0.061 | 0.9587 ± 0.022 | — | 2.1 | 0.9399 |
| 8 | 3 | 1 | 0.002559 ± 4e-05 | 6.704e-05 | 5.9e-05 | 0.002477 ± 2.1e-05 | — | 0.23 | 0.002524 |
| 8 | 3 | 4 | 0.2321 ± 0.015 | 0.0373 | 0.021 | 0.2086 ± 0.0079 | — | 1.5 | 0.2157 |
| 8 | 3 | 16 | 0.5039 ± 0.061 | 0.128 | 0.085 | 0.4604 ± 0.033 | — | 1.6 | 0.4595 |
| 8 | 3 | 64 | 0.5045 ± 0.14 | -0.2306 | 0.21 | 0.7948 ± 0.076 | — | 0.18 | 0.5914 |
| 8 | 3 | inf | 0.5259 ± 0.18 | -0.2491 | 0.25 | 0.6875 ± 0.087 | — | 1.4 | 0.6178 |
| 16 | 0 | 1 | 0.5632 ± 0.032 | -0.04111 | 0.045 | 0.6088 ± 0.017 | — | 0.23 | 0.6349 |
| 16 | 0 | 4 | 0.5654 ± 0.044 | -0.09294 | 0.064 | 0.6525 ± 0.024 | — | 0.75 | 0.6426 |
| 16 | 0 | 16 | 0.6716 ± 0.069 | 0.09312 | 0.098 | 0.6639 ± 0.036 | — | 1 | 0.6762 |
| 16 | 0 | 64 | 0.6628 ± 0.11 | 0.02698 | 0.15 | 0.6625 ± 0.054 | — | 0.67 | 0.6998 |
| 16 | 0 | inf | 0.6897 ± 0.043 | -0.01329 | 0.06 | 0.6822 ± 0.021 | — | 0.081 | 0.6946 |
| 16 | 3 | 1 | 0.0006437 ± 3.4e-05 | -2.55e-05 | 4.8e-05 | 0.000626 ± 1.7e-05 | — | 1 | 0.0006746 |
| 16 | 3 | 4 | 0.03277 ± 0.0046 | 0.003344 | 0.0064 | 0.02884 ± 0.0024 | — | 0.44 | 0.03387 |
| 16 | 3 | 16 | 0.0774 ± 0.019 | -0.01196 | 0.028 | 0.06278 ± 0.011 | — | 0.78 | 0.08946 |
| 16 | 3 | 64 | 0.05513 ± 0.055 | -0.04245 | 0.074 | 0.09679 ± 0.028 | — | 0.22 | 0.1334 |
| 16 | 3 | inf | 0.2331 ± 0.062 | 0.08715 | 0.087 | 0.1404 ± 0.033 | — | 1.1 | 0.144 |

For the largest orders I also use a paired control variate. The smaller mixed difference is taken at the same corner of the larger disorder tile and has order 8. The estimator adds the independently sampled mean at the smaller order to the paired correction. Its expectation is the same as the raw order-$m$ mean. Each mixed difference cancels path pairs unless they touch both deleted faces. The paired correction further cancels all remaining path pairs entirely inside that corner square. The sampling SE combines the baseline and correction variances from their independent sample sets.

| W | R | t | Raw SE | Paired correction | Paired SE | Corner-control mean ± SE | SE reduction factor |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 0 | 1 | 0.0263 | -2.383e-11 | 4.81e-11 | 0.8318 ± 0.00464 | 5.67 |
| 8 | 0 | 4 | 0.04 | 0.0008646 | 0.000309 | 0.891 ± 0.00721 | 5.55 |
| 8 | 0 | 16 | 0.0719 | 0.02979 | 0.0377 | 0.941 ± 0.0399 | 1.8 |
| 8 | 0 | 64 | 0.107 | 0.03564 | 0.133 | 0.9568 ± 0.135 | 0.794 |
| 8 | 0 | inf | 0.0448 | -0.06271 | 0.0452 | 0.878 ± 0.0456 | 0.982 |
| 8 | 3 | 1 | 4.03e-05 | 2.118e-09 | 5.94e-11 | 0.002537 ± 7.26e-06 | 5.56 |
| 8 | 3 | 4 | 0.0148 | 0.0005294 | 0.000374 | 0.2174 ± 0.00267 | 5.53 |
| 8 | 3 | 16 | 0.0612 | -0.00407 | 0.0441 | 0.469 ± 0.0458 | 1.34 |
| 8 | 3 | 64 | 0.145 | -0.2333 | 0.184 | 0.3655 ± 0.186 | 0.777 |
| 8 | 3 | inf | 0.184 | -0.1885 | 0.194 | 0.3937 ± 0.194 | 0.947 |
| 16 | 0 | 1 | 0.0316 | -4.672e-12 | 2.39e-11 | 0.632 ± 0.00573 | 5.51 |
| 16 | 0 | 4 | 0.0438 | -1.823e-05 | 2.13e-05 | 0.6349 ± 0.00788 | 5.56 |
| 16 | 0 | 16 | 0.0692 | -0.0005933 | 0.00721 | 0.6929 ± 0.0142 | 4.88 |
| 16 | 0 | 64 | 0.11 | -0.08977 | 0.0494 | 0.5941 ± 0.0525 | 2.1 |
| 16 | 0 | inf | 0.0431 | 0.01906 | 0.0273 | 0.7158 ± 0.0281 | 1.53 |
| 16 | 3 | 1 | 3.37e-05 | 1.435e-10 | 3.12e-11 | 0.0006724 ± 6.33e-06 | 5.33 |
| 16 | 3 | 4 | 0.0046 | -3.859e-05 | 4.25e-05 | 0.03404 ± 0.000945 | 4.87 |
| 16 | 3 | 16 | 0.0187 | -0.001345 | 0.00484 | 0.08641 ± 0.00606 | 3.09 |
| 16 | 3 | 64 | 0.055 | -0.1187 | 0.0451 | 0.005976 ± 0.0459 | 1.2 |
| 16 | 3 | inf | 0.0616 | 0.0564 | 0.0609 | 0.1986 ± 0.0614 | 1 |

At $W=8,R=3,t=4$, the paired control gives 0.2174 ± 0.00267 and the raw sampling SE is 0.0148. At $t=64$ the paired control SE is 0.186, reflecting a much noisier large-minus-small correction. At the final order, 0 Shanks cells pass the curvature test. Euler averaging lowers the sampling SE but the late-time shifts of the means can still exceed the target tolerance.

At $W=8,R=0,t=4$, the final rectangular estimate is 0.8747 against M14's four-site result of 3.673. The corresponding dephased estimates are 0.8763 and 1.039. The larger rectangles include multi-site processes that the four-site sum omits. For the larger observation box at infinite time, the final raw rectangle means are 0.5259 ± 0.18 at $W=8$ and 0.2331 ± 0.062 at $W=16$. The corresponding M14 values are 0.6178 and 0.144. The raw-to-Euler changes are 0.1615 and -0.09272. Order-to-order changes on the scale of their SE cannot establish convergence. [M14 results](../M14_strong_disorder/results.csv)

The files `jacobi_W_L.npz` store `lo`, `hi` and `estimate` indexed by stage, draw, observation radius and time. The axes `stages`, `radii` and `times` are included. The dephased endpoint slots are empty by convention and represented by NaN in the arrays. The same files contain paired dense observations and diagnostics. The CSV interval columns contain only bounds for the benchmark mean. [Results](results.csv)

## 5. Complexity

For $n=(2L+1)^2$ sites the implementation stores dense $n$ by $n$ matrices. One range-$d$ sweep has $O(nd^2)$ candidates before sorting. Updating the two rows and columns per rotation costs $O(n)$, so the rotation work is $O(n^2d^2)$ per sweep. With no range limit a sweep is cubic in $n$. The residual measurement also forms a dense Gram matrix and is cubic with the current implementation. Block diagonalization sums the cubed component sizes. $W$ changes the resonant geometry and measured errors even at fixed numerical cost parameters. Each time adds two matrix-vector products, and the certifier may require enlarging the domain as $t$ or $R$ grows. The Chebyshev and paired dense checks are independent of the rotation accuracy.

Each rectangle ladder order takes four dense eigensolves of size at most $m^2$, costing $O(m^6)$, and each additional time costs $O(m^6)$ to form all-root probabilities. The observation radius changes the mask, while the actual required order depends on the spreading length at the target time and disorder. Storage is $O(m^4)$. Timing means below include the accompanying certificate or observable evaluation.

| Calculation | Radius or order | Total draws across W | CPU s/draw | Wall s/draw |
| --- | --- | --- | --- | --- |
| jacobi | 4 | 12288 | 0.0651 | 0.0728 |
| jacobi | 8 | 288 | 1.73 | 1.91 |
| overlap | 8 | 288 | 0.0449 | 0.0449 |
| cluster | 8 | 16384 | 0.00379 | 0.00379 |
| cluster | 12 | 1536 | 0.0427 | 0.0429 |
| cluster | 16 | 768 | 0.133 | 0.133 |
| cluster | 22 | 512 | 0.502 | 0.502 |

The production batches represented in the timing file used 2918.0 CPU seconds and 3067.6 wall seconds. Cubic eigensolver scaling from the last rectangle order predicts about 0.85 and 4.75 CPU seconds per coupled draw at orders 24 and 32. For the last $W=8,R=3$ Cesàro rectangle cell, extrapolating the measured sampling variance gives about 86,780 draws for SE 0.01, or 43568.4 CPU seconds at this order. This calculation addresses sampling only. Reducing the SE by a factor of two requires four times as many draws at fixed variance. The same cost extrapolation gives no bound on cluster bias.

Run `./run.sh` to regenerate the validation, production draws, diagnostics and report. Runs use one compute thread, a wall-time limit for each batch, and a virtual-memory cap. The stage commands are also individually runnable. [Timing data](timings.csv)

## 6. Trustable regime

The paired columns test 0.01 mean absolute error against ED on the larger square, so they only test diagonalization at fixed volume. The M01 column uses discrepancies of independent sample means to the reference and includes their sampling noise. The certified columns give the last tested time for which a reported pointwise interval stays within 0.01 of its own estimate. For the restricted method this includes either label assignment and either sampled square. “Nontrivial” means at least one endpoint improves on $[0,1]$. Small escape caps can generate nontrivial intervals while the residual contribution remains too large to resolve the signal.

| W | R | Energy-order paired MAE ≤ 0.01 at t | Overlap paired MAE ≤ 0.01 at t | Energy-order mean within 0.01 of M01 at t | Restricted certified 0.01 | Restricted nontrivial | Polished certified 0.01 | Polished nontrivial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0 | — | — | — | — | 0.5 | 2 | 4 |
| 4 | 3 | 0.25 | 0.25 | 0.25 | 0.25 | 1 | 1 | 4 |
| 8 | 0 | — | — | 1,2 | — | 0.5 | 2 | 4 |
| 8 | 3 | 0.25 | 0.25 | 0.25 | 0.5 | 1 | 1 | 4 |
| 16 | 0 | — | 0.25,0.5,1 | 0.25,0.5,16 | — | 2 | 0.5 | 4 |
| 16 | 3 | 0.25,0.5,1,2 | 0.25,0.5,1,2 | 0.25,0.5,1,2 | 1 | 2 | 1 | 4 |

The finite-time guarantee covers the stated confidence interval only. The method controls the defect after unrestricted polish without a small denominator expansion. At fixed range, regenerating off-diagonal terms and omitted couplings can defeat the approximation even after extra sweeps. For the dephased mean, the paired values determine which errors come from diagonalization on one volume. The comparison across volumes gives an empirical spatial check.

For the largest rectangular order, the observed agreement at absolute tolerance 0.01 is as follows. A listed late-time cell can have a combined sampling SE comparable to the tolerance. The stronger evidence for extending the useful cluster regime below $W=32$ comes from cells where successive orders agree at that scale and the available reference is precise. The resummations do not furnish a certified interval.

| W | R | Comparisons | Raw discrepancy ≤ 0.01 at t | Euler discrepancy ≤ 0.01 at t | Corner-control discrepancy ≤ 0.01 at t |
| --- | --- | --- | --- | --- | --- |
| 8 | 0 | 5 | 4 | 4 | 1, 4 |
| 8 | 3 | 5 | 1 | 1, 4, 16 | 1, 4, 16 |
| 16 | 0 | 5 | 16, inf | 4 | 1, 4 |
| 16 | 3 | 5 | 1, 4 | 1, 4, inf | 1, 4, 16 |

## 7. Strengths / weaknesses / failure modes

- Exact component and pair rotations remove the resonant denominator singularity at the targeted scale. The independently recomputed defect exposes couplings missed or regenerated by those rotations.
- Root weighting and strip propagation make a sample certificate sensitive to the measured observable. The certificate accounts for the continuous-disorder coupling, volume comparison, numerical error and sampling through separate estimates.
- Global off-diagonal residuals can grow with the number of weak or resonant couplings far from the origin. A range limit can leave significant residual even where the bare resonant blocks fit inside the cap.
- The label-distance cutoff depends on how block modes are assigned to the original sites. Energy ordering is a modelling choice in the restricted method.
- The effective Hamiltonian from the transformed diagonal can have long-range matrix elements. Its early escape through a larger box can then start at a lower power of time than the nearest-neighbour hopping law.
- Removing the range limit greatly lowers the residual at the cost of a dense diagonalization algorithm. At practical box sizes the finite-time certificate can then be limited by its spatial estimate or its sampling interval.
- Grouping site weights by bounding rectangle circumvents animal enumeration. At late time, the mixed difference still subtracts extensive noisy quantities and misses rectangles longer than the cutoff. Shanks can amplify uncertainty when the curvature is unresolved.
- The infinite-time gap involves the whole finite square and shrinks as the square grows. An accurate diagonalization can coexist with appreciable change in the dephased observable under a boundary move.

## 8. Generalisation

The spectral defect comparison extends to bounded observables, mixed initial states handled by ensembles, and other finite-degree lattices. The propagation estimate needs the geometry of the observed support and the corresponding cut hopping norms. Rectangle grouping applies to translationally invariant disorder averages on rectangular lattices with additive root sums on disconnected clusters. A different lattice needs another family of bounding regions and embedding counts. For interacting systems the pair and block steps would act in a much larger basis. Observable-specific locality and the cost of diagonalizing resonant blocks would dictate feasibility.

## 9. Open ideas

- **Speculation.** An energy-window gap test weighted by root overlap could replace the minimum full-square gap in the dephasing diagnostic. Control under changing the boundary would still need explicit spatial information.
- **Speculation.** Correlating adjacent rectangle orders, in addition to the face terms within an order, could reduce uncertainty in the curvature used by Shanks. This can be tested using a shared larger disorder tile and paired order increments.
- **Speculation.** Prioritize long-range rotations by their contribution to the projected Duhamel defect, and compare the resulting bounds at a fixed rotation budget.
