# M21 — Molecular coherent potential and cluster-resolved intensity

## 1. Method in one paragraph

I solved arithmetic molecular CPA on square tiles and evaluated its two-particle intensity using a finite-orbital random-matrix realization. Spatial hopping is the benchmark hopping in every orbital. Sites within a tile share an orbital eigenbasis, which retains their scalar disorder correlations in closed paths entirely inside the tile. Independent Haar bases on different tiles approach free independence in the large-orbital limit. Propagating the same realization in both amplitudes preserves the intensity covariance and total probability. The main comparison varies the tile size at fixed orbital count. A separate TMDCA calculation tests geometric and same-draw return proxies for a typical bath.

- F. Ducastelle, *Analytic properties of the coherent potential approximation and of its molecular generalizations* (1974). [Paper](https://doi.org/10.1088/0022-3719/7/10/007)
- P. Neu and R. Speicher, *Rigorous mean-field model for coherent-potential approximation: Anderson model with free random variables* (1995). [Paper](https://doi.org/10.1007/BF02179871)
- M. Jarrell and H. R. Krishnamurthy, *Systematic and causal corrections to the coherent potential approximation* (2001). [DCA paper](https://doi.org/10.1103/PhysRevB.63.125102)
- C. E. Ekuma, H. Terletska, K.-M. Tam, Z.-Y. Meng, J. Moreno and M. Jarrell, *Typical medium dynamical cluster approximation for the study of Anderson localization in three dimensions* (2014). [TMDCA paper](https://doi.org/10.1103/PhysRevB.89.081107)
- Y. Zhang, Y. F. Zhang, S. X. Yang, K.-M. Tam, N. S. Vidhyadhiraja and M. Jarrell, *Calculation of two-particle quantities in the typical medium dynamical cluster approximation* (2017). [Conductivity formalism](https://doi.org/10.1103/PhysRevB.95.144208)
- H. Terletska and collaborators, *Systematic quantum cluster typical medium method for the study of localization in strongly disordered electronic systems* (2018). [Review](https://doi.org/10.3390/app8122401)
- I. Charlesworth and B. Collins, *Matrix models for ε-free independence* (2020). [Haar-conjugated matrix construction](https://doi.org/10.1007/s00013-020-01569-7)

## 2. What is computed exactly and what is approximated

**Arithmetic medium.** For a tile of side `b`, `N_c=b²` and the Brillouin zone is that of the superlattice. With Bloch hopping matrix `h(k)`, I iterate `G_c=mean_k (zI−h(k)−Σ)⁻¹`, `A=Σ+G_c⁻¹`, and `Σ_new=A−(E_v[(A−diag(v))⁻¹])⁻¹`. Each lattice bond across a tile face carries the appropriate superlattice phase. Tile rotations and reflections restore the exact symmetry of the disorder average. Single-site disorder uses Gauss–Legendre quadrature. Larger tiles use a scrambled Sobol rule for independent uniform potentials. The causal complex-energy calculations use fixed positive η and include a joint momentum/order refinement at the band centre.

**Two-particle construction.** In each tile `B`, `V_x=U_B diag(v_x) U_Bᵀ`. Each site independently draws one value in every equal-probability stratum and independently permutes the orbital ranks. Each rank marginal is uniform, and the empirical within-tile joint moments approach those of iid scalar site potentials. Each `U_B` is Haar orthogonal and independent of the other tiles. The tile offset is uniform modulo its side. A fixed source orbital is equivalent in expectation to a normalized orbital trace because simultaneous conjugation by a common orthogonal matrix leaves the ensemble invariant. At finite `m` the clusters on different tiles are Haar-rotated finite matrices. In the large-`m` limit the tile algebras are free. Amalgamating over the spatial matrices makes the self-energy block-local, since the free cumulants of the random potential live inside one tile. For a block, `Σ` is the operator-valued R-transform of the tile potential evaluated at `G_c`. Its conditional resolvent equation is the arithmetic cluster equation above. The single-site limit is the free Anderson model of Neu and Speicher.

In this realization the two-resolvent intensity is the average of `tr_m[G(z₁)₀ₓG(z₂)ₓ₀]` with the two factors taken from the **same** Hamiltonian. This calculation includes the full vertex of the finite-orbital surrogate implicitly. It uses no explicit lattice Bethe–Salpeter inversion. Summing over `x` before averaging gives `tr_m[(G(z₁)₀₀−G(z₂)₀₀)/(z₂−z₁)]` by the resolvent identity. The spectral transform is evaluated directly by applying the Chebyshev–Bessel series for unitary propagation, then summing over all final orbitals in the box. This includes the same-sign resolvent sectors that enter a two-contour transform. Exact probability conservation holds at finite `m` and at every finite volume. The reported computations use open boundaries and finite sampling. The one-particle fixed point targets the large-`m` medium, while the time grid samples the finite-`m` version.

**Typical medium.** I used the local geometric factor times the sample mean ratio of momentum LDOS to local arithmetic LDOS in each DCA patch. A padded Hilbert transform of the tapered typical spectrum gives the real part. I update the diagonal bath from `ζ=ε̄+Δ+1/G_typ` and `Δ_new=ζ−ε̄−1/mean_patch(ζ−ε_k)⁻¹`. The finite-grid update projects the imaginary part of `ζ` to a small positive floor when needed. I Fourier transform the patch-averaged typical DOS once and square its modulus, with and without dividing by its mass. The same-draw diagnostic instead Fourier transforms the arithmetic **sample-resolved** local spectral density, squares each amplitude and then averages over samples and sites. It subtracts the broadened isolated-cluster spectral density before the transform, multiplies the difference by `exp(ηt)`, and restores the exact isolated-cluster amplitude. This checks what retaining spectral covariance changes inside the typical bath. The local typical-bath diagnostic assigns no spatial destination to escaped bath weight.

## 3. Error control

- **Exact limits and Taylor orders.** Clean dynamics is exact in the infinite computational domain. The `m=1` ensemble is the original scalar model. In the $W$ expansion all terms through order three agree with the scalar model. Odd orders vanish by site sign symmetry, and the quadratic contraction at one site is $W^2/12$ times the orbital identity. For the time Taylor series, write escape as a sum over measurement positions outside the box and concatenate the two paths into a closed walk. Its shortest hopping length is $2(R+1)$. At that length it goes straight out and retraces the same path. Potential words along this walk are nested, so integrating each innermost potential gives a scalar moment even with different tile bases. Other closed walks have at least $2R+4$ hops, and any disorder discrepancy needs at least four potential factors. Hence all time coefficients through degree $2R+7$ agree. In particular the leading escape term is $4t^{2(R+1)}/[(R+1)!]^2$. At $R=0$ the first differing word is the alternating product of two neighbouring potentials with four hops. The coefficient from the code's path enumeration is `-1/2520` per bond before the alternating moment. For the ideal molecular value, the coefficient of $W^4t^8/b$ in molecular escape minus scalar escape is `1/90720`. The factor $1/b$ is the chance a given nearest-neighbour bond crosses a tile.
- **Analytic model bias.** For normalized states the commutator generator trace-norm bounds are $8$ for unit hopping and $1$ for the normalized disorder per unit $W$. Mixed real-parameter derivatives are bounded by ordered Duhamel integrals and unitary isometry. Taylor expansion in disorder and hopping, using the matching orders above, gives the absolute infinite-volume model-bias bound `min(1, 2 (Wt)^4/4! × min(1,(8t)^(2R+4)/(2R+4)!))`. It applies at finite orbital count and in its limit, before sampling or floating-point error. For $W=1,R=0,t=0.25$ it gives 0.000217. At fixed time a second argument gives an $O(N_c^{-1/2})$ upper bound for uniformly shifted square tiles. Truncate hopping at the origin tile, whose finite dynamics reduces to scalar disorder after averaging the initial orbital. If the origin is $d$ hops from the tile exterior, the first $d-1$ hopping terms of the two evolutions agree, and the difference in the two evolved states is bounded by $2\sum_{j\ge d}(4t)^j/j!$ for each model. At most $4b$ sites have any given distance to a tile face. Averaging the summable distance tail over offsets gives the stated rate for fixed $t$, with a time-dependent constant.
- **Numerical error.** Each on-site matrix has spectral radius bounded by $W/2$, so the Chebyshev series uses scale $4+W/2$. The truncation target is $10^{-12}$ in wavefunction norm from the factorial or optimized Cauchy bound on the Bessel tail. This target assumes exact arithmetic. For volume, conjugating the propagator by $e^{\mu X}$ along a coordinate gives an operator norm bound $e^{2t\sinh\mu}$. Duhamel across the four faces of the open square yields the exact-arithmetic box bias bound $\min(1,8t\exp[2t\sinh\mu-\mu(2L+1-R)])$. The code optimizes positive $\mu$ when the exponent has an interior minimum. Paired domain checks are more sensitive at strong disorder. Sample SEs describe variability within the surrogate. They omit the change of model, the finite domain, and floating-point effects. The main results have blank endpoints and `bound_type=none`. Both the arithmetic estimates and the typical-medium proxy lack a complete numerical certificate against the original scalar model.

## 4. Results

### One-particle checks

| Check | Maximum absolute discrepancy |
| --- | --- |
| Clean Bessel escape, all radii | 5.385e-14 |
| Shared scalar Chebyshev on identical disorder | 2.973e-13 |
| Independent sparse matrix exponential, finite-orbital disorder | 6.284e-14 |
| Nested domain potentials | 0 |
| Replayed production samples after recurrence optimization | 5.107e-15 |
| Full-state mass in checked core realizations | 6.661e-14 |
| CPA band-centre DOS against M06 | 6.476e-06 |
| CPA band-centre imaginary self-energy against M06 | 1.76e-06 |
| DOS shift under momentum refinement, Nc=1 | 0.008803 |
| DOS shift under momentum and disorder refinement, Nc>1 | 0.001256 |

The band-centre DOS below uses `η=0.3` and the refined quadratures. The last column uses M06's band-centre transport inputs at its near-real-axis regulator. At weak disorder the cluster side is smaller than the CPA mean free path. At strong disorder a short mean free path still leaves room for interference extending across many tiles. The off-diagonal self-energy is the largest absolute off-diagonal tile entry.

| W | DOS Nc=1 | DOS Nc=4 | DOS Nc=9 | DOS Nc=16 | Max offdiag Nc=16 | M06 ℓ(0) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.193241 | 0.193285 | 0.193293 | 0.193301 | 0.0001836 | 16.793 |
| 2 | 0.176289 | 0.176436 | 0.176561 | 0.176596 | 0.001427 | 5.9166 |
| 4 | 0.142755 | 0.142971 | 0.143156 | 0.143195 | 0.005172 | 2.2271 |
| 8 | 0.0984807 | 0.0985367 | 0.0988225 | 0.0988682 | 0.01822 | 0.91254 |
| 16 | 0.0575674 | 0.0575173 | 0.0580413 | 0.0571488 | 0.0375 | 0.41202 |

### Escape probability

The core table covers 135 scalar benchmark cells at each of the four tile sizes and `m=8`. The extended calculation uses the largest tile at the two strongest disorders. The numbers after ± are reference sampling standard errors. At $W=8$ and extended times I propagated the scalar model with open boundaries. A paired domain enlargement shifted its mean by at most 3.172e-09 over the two extended times and three radii. Its quoted SE omits infinite-volume bias. M01's pointwise intervals are included in the comparison data. [comparison.csv](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M21_cluster_medium/comparison.csv)

| W | R | t | Nc=1 | Nc=4 | Nc=9 | Nc=16 | M06 CPA | Reference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 0.99313 | 0.99279 | 0.99355 | 0.99318 | 0.99306 | 0.9931 ± 2.7e-05 |
| 1 | 10 | 64 | 0.97135 | 0.97146 | 0.97105 | 0.97132 | 0.97179 | 0.9686 ± 9.3e-05 |
| 2 | 10 | 32 | 0.8365 | 0.83671 | 0.83389 | 0.83404 | 0.83924 | 0.81856 ± 0.00028 |
| 4 | 3 | 8 | 0.77713 | 0.7677 | 0.75892 | 0.75367 | 0.78303 | 0.7256 ± 0.00042 |
| 4 | 10 | 64 | 0.75934 | 0.75341 | 0.74563 | 0.74076 | 0.77342 | 0.65074 ± 0.00096 |
| 8 | 0 | 64 | 0.99689 | 0.99494 | 0.99393 | 0.99282 | 0.99849 | 0.93344 ± 0.0024 |
| 8 | 3 | 8 | 0.52514 | 0.47308 | 0.44249 | 0.41782 | 0.54988 | 0.34948 ± 0.00084 |
| 8 | 10 | 64 | 0.46716 | 0.40818 | 0.37177 | 0.33995 | 0.52546 | 0.13249 ± 0.0014 |
| 16 | 0 | 8 | 0.93714 | 0.88117 | 0.83648 | 0.78888 | 0.97293 | 0.67382 ± 0.0021 |
| 16 | 3 | 64 | 0.70317 | 0.54262 | 0.45803 | 0.3821 | 0.85469 | 0.13339 ± 0.0047 |
| 16 | 10 | 64 | 0.12595 | 0.045376 | 0.024758 | 0.014871 | 0.25684 | 0.0014496 ± 0.0002 |
| 8 | 10 | 128 | — | — | — | 0.54161 | — | 0.1815 ± 0.006 (scalar) |
| 8 | 10 | 256 | — | — | — | 0.70068 | — | 0.23061 ± 0.0072 (scalar) |
| 16 | 3 | 256 | — | — | — | 0.52813 | — | 0.12661 ± 0.0069 |
| 16 | 10 | 256 | — | — | — | 0.089421 | — | 0.00255 ± 0.0004 |

![Strong-disorder escape by tile size](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M21_cluster_medium/escape.png)

Mean absolute discrepancies use the reference sample mean. The core windows are t ≤ 1, 2 ≤ t ≤ 16, and t ≥ 32. The last columns measure how often the last cluster-size increment covers the discrepancy of the largest cluster and the Spearman rank correlation between those two quantities. For those two diagnostics I omitted reference means at or below $10^{-10}$, where numerical precision can dominate the comparison.

| Disorder | Time window | Cells | MAE Nc=1 | MAE Nc=4 | MAE Nc=9 | MAE Nc=16 | Last increment covers | Rank correlation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| weak | short | 18 | 3.973e-05 | 8.132e-05 | 0.0001672 | 4.311e-05 | 100.0% | 0.986 |
| weak | intermediate | 24 | 0.001791 | 0.001591 | 0.001369 | 0.001514 | 37.5% | 0.628 |
| weak | late | 12 | 0.004741 | 0.004842 | 0.00426 | 0.004341 | 0.0% | 0.587 |
| mid | short | 9 | 0.0004087 | 0.0003507 | 0.0009772 | 0.0002422 | 100.0% | 1 |
| mid | intermediate | 12 | 0.02063 | 0.0166 | 0.01411 | 0.01211 | 25.0% | 0.776 |
| mid | late | 6 | 0.05146 | 0.0484 | 0.04443 | 0.04218 | 0.0% | 0.943 |
| strong | short | 18 | 0.003155 | 0.001349 | 0.002766 | 0.0007289 | 50.0% | 0.951 |
| strong | intermediate | 24 | 0.09962 | 0.07013 | 0.05415 | 0.04086 | 26.1% | 0.938 |
| strong | late | 12 | 0.2496 | 0.1947 | 0.1663 | 0.1388 | 0.0% | 0.608 |

Across the resolved core cells the last increment covers 35.3% of the discrepancies. At $W=8,R=3,t=64$ it is 0.0157 against a discrepancy of 0.2571. It is smaller than the gap to the nearest point of M01's interval in 39 of the 119 resolved cells, using the reference intervals at their pointwise confidence. In the strong late regime the largest tile improves on the smallest at 100.0% of the cells. The residual late escape in the larger boxes is substantial. The infinite-time limit remains unresolved.

The orbital sweep holds tile size fixed and varies the approximation to the free limit. These runs use independent orbital ensembles at each `m`. M06 gives the large-orbital limit for the single-site case. The finite-orbital shifts matter even at the largest cluster. For example, increasing `m` from 8 to 16 at $W=16,R=3,t=32$ and `Nc=16` raises escape by 0.06494.

| W | R | Nc at t=32 | m=4 | m=8 | m=16 | M06 CPA (Nc=1) | M01 reference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 0 | 1 | 0.98896 ± 0.0013 | 0.99357 ± 0.00049 | 0.99605 ± 0.00023 | 0.99697 | 0.93045 |
| 8 | 0 | 16 | 0.97401 ± 0.006 | 0.9896 ± 0.00087 | 0.99333 ± 0.00044 | 0.99697 | 0.93045 |
| 8 | 3 | 1 | 0.79393 ± 0.0056 | 0.82732 ± 0.0022 | 0.84795 ± 0.0015 | 0.863 | 0.53743 |
| 8 | 3 | 16 | 0.70517 ± 0.01 | 0.75572 ± 0.0036 | 0.77889 ± 0.0034 | 0.863 | 0.53743 |
| 8 | 10 | 1 | 0.21118 ± 0.0032 | 0.24371 ± 0.0017 | 0.2613 ± 0.0014 | 0.28186 | 0.070727 |
| 8 | 10 | 16 | 0.13026 ± 0.0032 | 0.15178 ± 0.0018 | 0.16738 ± 0.002 | 0.28186 | 0.070727 |
| 16 | 0 | 1 | 0.93298 ± 0.0078 | 0.97031 ± 0.0034 | 0.98426 ± 0.0014 | 0.99351 | 0.69015 |
| 16 | 0 | 16 | 0.79066 ± 0.03 | 0.84809 ± 0.02 | 0.9216 ± 0.0067 | 0.99351 | 0.69015 |
| 16 | 3 | 1 | 0.41261 ± 0.014 | 0.58465 ± 0.0059 | 0.65646 ± 0.004 | 0.73017 | 0.11666 |
| 16 | 3 | 16 | 0.18642 ± 0.012 | 0.2781 ± 0.011 | 0.34304 ± 0.0078 | 0.73017 | 0.11666 |
| 16 | 10 | 1 | 0.013732 ± 0.00089 | 0.035343 ± 0.00075 | 0.050503 ± 0.00066 | 0.071253 | 0.00059106 |
| 16 | 10 | 16 | 0.0017682 ± 0.00018 | 0.0037301 ± 0.00024 | 0.0048726 ± 0.00022 | 0.071253 | 0.00059106 |

The domain checks use common realizations at both sizes. The reported maxima are over the three radii. This measures stability to the tested open-boundary enlargement.

| W | t | L | L enlarged | Pairs | Largest mean shift | Largest sample shift |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 64 | 82 | 103 | 12 | 2.263e-10 | 6.538e-10 |
| 2 | 64 | 72 | 93 | 12 | 9.73e-09 | 7.815e-07 |
| 4 | 64 | 58 | 77 | 12 | 3.867e-09 | 1.703e-07 |
| 8 | 64 | 46 | 68 | 12 | 6.698e-11 | 5.817e-10 |
| 8 | 256 | 78 | 99 | 6 | 8.024e-10 | 1.645e-09 |
| 16 | 64 | 38 | 54 | 12 | 1.566e-14 | 9.803e-14 |
| 16 | 256 | 60 | 79 | 6 | 1.762e-14 | 1.033e-13 |

### Typical-medium test

The table gives the geometric DOS mass, raw escape at $t=0$, normalized geometric escape, and same-draw arithmetic local escape. The bare coarse-grained cluster has its own effective hopping. The same-draw result tests covariance in that geometry and bath. Its largest initial-time defect was 0.0003589. The columns `residual` and `projected` report the bath fixed-point discrepancy and the number of active projected entries.

| W | Nc | Mass | Raw t=0 | Geom .25 | Same draw .25 | M01 .25 | Geom 8 | Same draw 8 | M01 8 | Residual | Projected |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 1 | 0.8356 | 0.3018 | 0.2618 | 0.1895 | 0.2213 | 1 | 0.9995 | 0.9833 | 2.3e-06 | 2 |
| 4 | 4 | 0.7195 | 0.4823 | 0.2869 | 0.2113 | 0.2213 | 1 | 0.9958 | 0.9833 | 2.2e-06 | 8 |
| 8 | 1 | 0.4255 | 0.819 | 0.284 | 0.09774 | 0.213 | 1 | 0.9635 | 0.9073 | 2.6e-06 | 2 |
| 8 | 4 | 0.2854 | 0.9185 | 0.4015 | 0.1875 | 0.213 | 1 | 0.8726 | 0.9073 | 2.2e-06 | 8 |
| 16 | 1 | 0.05611 | 0.9969 | 0.7323 | 0.01137 | 0.1853 | 1 | 0.4493 | 0.6738 | 2.6e-06 | 2 |
| 16 | 4 | 0.08097 | 0.9934 | 0.7685 | 0.156 | 0.1853 | 1 | 0.4712 | 0.6738 | 2e-06 | 8 |

At $W=16$ the finer grid with `η=0.04` gives the following stability check. Dividing by the geometric spectral mass fixes the initial amplitude by construction. The square of that single averaged amplitude still omits sample covariance. The strong-disorder gap persists in the cluster variant.

| Nc | Mass | Geom .25 | Same draw .25 | Same draw 8 | Residual | Projected |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.029 | 0.7238 | 0.005886 | 0.2717 | 2.8e-06 | 2 |
| 4 | 0.04321 | 0.7613 | 0.1547 | 0.4258 | 2e-06 | 8 |

For the four-site typical bath the same-draw return diagnostic gives escape 0.156 at the first core time and 0.4712 at $t=8$. Holding the corresponding cluster completely isolated gives 0.1533 and 0.3686. The bath is already weak at short time, and the isolated cluster retains too much weight at later times.

## 5. Complexity

With $N_k$ supercell momenta and $S$ disorder samples, one arithmetic CPA iteration costs $O((N_k+S)N_c^3)$ for dense inverses. The batch storage scales as $O((N_k+S)N_c^2)$. The largest-tile refined band-centre solve took 0.706 seconds for its slowest disorder. At fixed quadrature and iteration count, multiplying the tile side by two multiplies dense arithmetic by about $64$. Maintaining accuracy of the disorder average as its integration dimension grows can increase that factor.

| Nc | Coarse band centre median s | Coarse band centre max s | Medium propagation W=16 through t=64, s |
| --- | --- | --- | --- |
| 1 | 0.00235 | 0.00462 | 94.9 |
| 4 | 0.0121 | 0.0134 | 112 |
| 9 | 0.0242 | 0.0271 | 80.8 |
| 16 | 0.127 | 0.14 | 144 |

The finite-orbital recurrence uses $O(N_s K L^2m^2)$ work and $O(L^2m^2)$ potential storage for $N_s$ realizations and halfwidth $L$. The $m^2$ factor comes from each on-site matrix-vector product. Box accumulation adds $O(N_s K N_t (R_{max}+1)^2 m)$ for $N_t$ times. Choosing the degree $K$ uses $(4+W/2)t$ and a tolerance-dependent tail margin. For ballistic widths proportional to $t$, this gives about $t^3$ work at fixed sampling and orbitals. Under a diffusive width proportional to the square root of time it gives about $t^2$ work. Halving the sampling SE needs roughly four times the samples. The orbital and cluster biases have no calibrated tolerance law.

| W | Max t | L | Samples | K at Nc=16 | Min wall s | Max wall s |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 64 | 82 | 64 | 353 | 38.6 | 89.7 |
| 2 | 64 | 72 | 64 | 387 | 57.2 | 129 |
| 4 | 64 | 58 | 64 | 455 | 76.1 | 141 |
| 8 | 64 | 46 | 128 | 591 | 52.8 | 100 |
| 8 | 256 | 78 | 24 | 2174 | 91.3 | 91.3 |
| 16 | 64 | 38 | 128 | 858 | 80.8 | 144 |
| 16 | 256 | 60 | 24 | 3217 | 78.9 | 78.9 |

Core propagation took 29.2 minutes of summed serial wall time. Extended propagation took 2.84 minutes by the same accounting. At fixed sample and orbital counts, extrapolating the $W=1,N_c=16$ job from $t=64$ to $t=256$ takes about 10.3 minutes with diffusive domain growth and 41.2 minutes with ballistic growth. Both exceed the per-job limit. The typical solve costs $O(N_E S N_c^3+N_EN_cN_k)$ per iteration plus FFT Hilbert transforms. Its coarse runs took 3.74–37.7 seconds.

Run `./run.sh` from this directory. It sets single-thread limits and runs each calculation sequentially under niceness 19 with a per-process memory cap and timeout. Raw spectral, sample, and refinement data are in `data/`. Timing columns share the job time across all generated rows.

## 6. Trustable regime

The table gives the longest **tested prefix** of the core time grid where the largest tile agrees with the reference sample mean within $0.01$ absolute error at all three radii. Small escape probabilities can still have large relative errors. These thresholds describe the sampled benchmark cells.

| W | Last t in prefix | Max abs discrepancy t≤1 | Max core abs discrepancy |
| --- | --- | --- | --- |
| 1 | 64 | 8.704e-05 | 0.002766 |
| 2 | 8 | 0.0006119 | 0.01548 |
| 4 | 4 | 0.001925 | 0.09002 |
| 8 | 1 | 0.002074 | 0.2571 |
| 16 | 1 | 0.006573 | 0.2487 |

At later times changing the tile and orbital counts changes the retained mass. The typical DOS has a different normalization from an arithmetic spectral measure. Its normalized Fourier proxy supplies no trustable strong-disorder dynamical regime in this test. The short-time analytical statements apply to the model mean, while the reported numerical estimates provide no certified interval for the exact escape.

The analytic model-bias bound reaches the trivial value $1$ at the following first tested times, irrespective of orbital count. A numerical interval in the early regime would also require verified roundoff enclosures and concentration across independent realizations of the surrogate.

| W | First vacuous t, R=0 | R=3 | R=10 |
| --- | --- | --- | --- |
| 1 | 2 | 2 | 2 |
| 2 | 1 | 1 | 2 |
| 4 | 0.5 | 1 | 2 |
| 8 | 0.5 | 0.5 | 1 |
| 16 | 0.25 | 0.5 | 1 |

## 7. Strengths / weaknesses / failure modes

- Same-realization propagation retains the embedded two-particle covariance and gives an exact mass sum rule in the surrogate.
- The model reproduces the scalar short-time and weak-disorder coefficients and permits explicit checks against both clean dynamics and single-site CPA.
- Independent orbital rotations across tile boundaries alter repeated-path correlations. Increasing the tile side restores more of them, but the missing correlations accumulate over longer paths.
- Finite orbital count can spuriously move answers towards the scalar result. In particular the original scalar ensemble is recovered at a single orbital, while the coherent-potential limit needs infinitely many.
- Typical DOS mass and the return covariance are different quantities. Restoring unit mass of the geometric DOS cannot restore sample fluctuations.

## 8. Generalisation

The same unitary construction gives averaged density-channel observables for other finite sources and projectors. For other hopping graphs, the Bloch operator and tile geometry change. With long-range hopping, the moment locality and volume arguments require new bounds. Cluster mean fields for interacting systems would need a construction for the interacting channel and its two-particle vertex.

## 9. Open ideas

- **Speculation.** Larger tiles with a fixed orbital count could be paired against larger orbital counts at the same origin offsets to separate missed boundary recurrences from finite-orbital recurrences. A spatially resolved long-time return kernel may identify which shells account for the difference in box escape.
- **Speculation.** The short-time coefficient scales with the fraction of bonds crossing tile faces. A systematic embedding that retains overlapping tile path correlations could be tested against that coefficient before evaluating expensive late-time transport.
