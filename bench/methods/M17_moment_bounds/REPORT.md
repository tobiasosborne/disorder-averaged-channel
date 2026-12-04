# M17_moment_bounds | Positivity bounds from exact moments

## 1. Method in one paragraph

For a particle initially at the origin, the disorder-averaged return probability is the cosine transform of a positive symmetric energy-gap measure. I combine exact moments of that measure with support constraints to compute the smallest and largest possible cosine integral. Principal quadratures give both extremizers at short times. At later times a linear program proposes dual polynomials and atomic primal measures, and exact rational or Arb arithmetic checks them on the continuous support. I add sampled Fourier nonnegativity and Jensen bounds from an independently computed density of states (DOS), and bound the zero-gap mass. For a larger box I compute exact mixed moments by propagating in the product Legendre basis and use a positive semidefinite contraction to bound the observable. [R. G. Gordon, *Error Bounds in Equilibrium Statistical Mechanics* (1968)](https://scixplorer.org/abs/1968JMP.....9..655G/abstract), [S. Karlin and W. J. Studden, *Tchebycheff Systems: With Applications in Analysis and Statistics* (1966)](https://books.google.com/books/about/Tchebycheff_Systems.html?id=HfhQAAAAMAAJ), [J. C. Wheeler, *Time-correlation functions and spectral densities from modified moments* (1974)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.9.825)

## 2. What is computed exactly and what is approximated

Put $B=8+W$, $a=B/2$, and $y=(\omega/B)^2$. For the return problem the $k$th moment of $y$ comes from the coefficient of $t^{2k}$ in the exact M04 escape series, multiplied by $(-1)^{k+1}(2k)!/B^{2k}$. This gives the entire truncated moment vector as rationals. Support in $[0,1]$ in $y$ follows from the operator norm bound. The objective is $\int\cos(Bt\sqrt y)\,d\mu_y$. The principal representations solve the truncated moment problem whenever its next derivative has fixed sign. Elsewhere I optimize in the Chebyshev basis $T_k(2y-1)$, with continuous-support verification. Auxiliary constraints use a finite set of Fourier frequencies, plus target clipping. Jensen uses even moments of the averaged spectral measure at the origin. Its evenness is exact by disorder sign reversal and the sublattice gauge. [M04 coefficient source](../../methods/M04_time_series/taylor.json)

For the box, $X=H/a$ and $Q_R$ is the outside projector. I compute $G_{jk}=\mathbb E\langle0|X^j Q_R X^k|0\rangle$ and the complementary Gram matrix. The sum is the DOS Gram matrix, and its diagonal gives the exact even DOS moments. In the product basis of ordinary Legendre polynomials, each onsite multiplication has rational raising and lowering coefficients. The coefficient for a representative stores its orbit size times its per-site coefficient. Grouping transitions by square-lattice symmetry preserves the sum, while forming inner products contributes the reciprocal orbit size and the Legendre squared norms. The positive-hopping gauge gives identical projection inner products. Powers are local, so the recurrence computes the infinite-volume moments exactly.

## 3. Error control

**Scalar moment problem.** A degree-$n$ polynomial majorant or minorant integrates exactly against the moment data. For fixed sign of $\partial_y^{n+1}\cos(z\sqrt y)$, with $z=Bt$, the Hermite interpolation remainder gives majorants and minorants from the two principal rules. The rules are Gaussian and Lobatto for odd $n$, and the two Radau rules for even $n$. I compute the node polynomials over the rationals, use Arb root and weight enclosures, check positive weights, and use orthogonality and polynomial division for exactness of their moments. The derivative sign follows from the alternating series for $(-1)^{n+1}\partial_y^{n+1}\cos(z\sqrt y)$ after removing its positive prefactor. The code checks a rational Bernstein lower bound on $0\le z^2 y\le z^2$. The same argument for its time derivative certifies initial monotonicity of the width.

The discrete LP proposes coefficients for a dual of the form $p(y)-\sum_j\lambda_j g_j(y)$ for maximizing either sign of the objective, with $\lambda_j\ge0$ and $\int g_j\,d\mu_y\ge b_j$. The checked inequality gives the upper bound $\int p\,d\mu_y-\sum_j\lambda_j b_j$ after adding the certified uniform residual allowance. In the short-time LP I subtract the exactly integrated Chebyshev head, enclose the remaining Bessel tail by its factorial bound, and bound a rational representative of the residual polynomial at the endpoints and all real critical points. I add the sum of coefficient radii in the Chebyshev basis. For direct trigonometric objectives I use Arb quadratic Taylor bounds on a partition of $\theta\in[0,\pi/2]$, where $y=\cos^2\theta$. A global third derivative bound controls the remainder. The LP solver's objectives and floating-point feasibility tolerances play no role in the validity of the exterior interval. A separate ball solve on the atomic support verifies positive weights solving the exact moment equations and provides a feasible inner objective value. At some late times I can check the moments directly on the two exact sets $\{\omega\colon\cos(t\omega)=\pm1\}$.

For the first crossing of a width target I use the initial monotonicity proof, then certify continuous time panels if needed. On each panel, an admissible difference of two cosine expectations has $|F''|\le16$ from the exact second gap moment. I also bound this derivative by applying the principal-rule Hermite remainder to $y\cos(Bt\sqrt y)$ and using the gap between the two next-moment extrema. Linear interpolation with the smaller curvature bound certifies the entire panel. A checked primal pair above target supplies the right endpoint of each crossing bracket.

**Further constraints.** The Fourier transform of an average of autocorrelations lies in $[0,1]$ for all real times. The upper endpoint follows already from a unit positive measure. I impose nonnegativity at the target, at sampled fixed times, and at its half and double in the sampled test. Jensen gives $P_{\rm ret}(t)\ge |\widehat N(t)|^2$ for the averaged DOS $N$. I use the distance from zero to a certified interval for $\widehat N$ and can impose the analogous floor at auxiliary times. This is a finite outer relaxation of the all-time restrictions.

For the zero-gap atom, the upper bound is the Christoffel minimum $\min_{p(0)=1}\int(1-y)p(y)^2\,d\mu_y$ with $\deg p\le\lfloor n/2\rfloor$ at the odd order used here. Every integrand is nonnegative and equals one at the atom, and the Lobatto rule attains the bound. The lower bound from these moments is zero, witnessed by the Gaussian rule. M11 gives an escape floor, hence an atom **upper** bound, at the benchmark disorder values. Its quantitative localization ceiling gives no positive atom lower bound on this grid. A pure point local spectral measure gives a strictly positive atom qualitatively. The atom determines the dephased or Cesàro value by the spectral theorem. A hypothesis about an exact atom can be tested by subtracting it from the zeroth moment. The residual still uses the continuous support including zero for an outer bound. [M11 localization and spectral bounds](../../methods/M11_rigorous_bounds/REPORT.md)

The Wegner bound $dN/dE\le 1/W$ applies to the DOS and yields $d\operatorname{Law}(|E|/a)/dx\le 2a/W$. I include it via an LP dual that bounds the residual integral by the cap times the integral of its positive part. Arb upper chords with a second derivative allowance enclose that integral. For a counterexample to a gap density bound from marginal spectral averaging, take $\nu_U=(\delta_U+\delta_{U+c})/2$ with $U+c/2$ uniform on $[-W/2,W/2]$. Taking $c=4$ even matches the sample spectral variance and fits the spectral support. The averaged DOS obeys the cap, while the averaged gap law has atoms at $0,\pm c$. This counterexample addresses the implication from spectral averaging alone. An Anderson-specific two-energy result would be needed to control the off-diagonal gap measure. An integrable off-diagonal density would give convergence to the dephased value by the Riemann–Lebesgue lemma. A rate would require further information.

**Box SDP.** Let $Jf$ denote the random vector $f(X)\delta_0$, an isometry from $L^2(N)$ into the averaged Hilbert space, and $K=J^*Q_RJ$. For $f(x)=e^{-iatx}$ the continuous operator SDP minimizes or maximizes $\langle f,Kf\rangle$ subject to $0\preceq K\preceq I$ and $\langle x^j,Kx^k\rangle=G_{jk}$. On an energy grid, the formal analogue is $0\preceq M\preceq\operatorname{diag}(d)$ with DOS weights $d$ and $V^*MV=G$ for the monomial matrix $V$. I use an analytic continuous relaxation on the two-vector span of $p,f$ for several polynomials $p$. With $A=\|p\|^2$, $q=\langle p,Kp\rangle$, $u=\langle f,Kf\rangle$, and $\|f-p\|\le e$, the PSD constraints for both $K$ and $I-K$ imply
$$
\sqrt{qu}+\sqrt{(A-q)(1-u)}\;\ge\;(1+A-e^2)/2.
$$
This is the solution condition for the two compressed PSD blocks with unknown cross terms. I solve this condition for $u$ with ball arithmetic and intersect the resulting intervals. I compute $e$ from an absolute Bessel tail for Chebyshev propagation, or from the divided-difference interpolation remainder at the zeros of a monic DOS orthogonal polynomial. The latter uses its averaged squared norm, enclosed by the principal next-moment bound when needed. This calculation relaxes the full SDP.

All exterior endpoints in results.csv are outward decimals. Display tables shorten those endpoints. Reference sampling error and wall-clock measurements are diagnostics.

## 4. Results

The independent free-lattice Bessel result lies inside all 12 tested intervals for the return and box variants. At each disorder strength, the exact mixed Gram reproduces the separate M04 escape coefficients through total order 18. The free DOS moments also match the closed-walk count through order 28. Monte Carlo comparisons below give the production mean and one standard error. [Production reference](../../reference/reference.csv) · [Validation and per-cell diagnostics](diagnostics.json)

### Return probability at finite time

The intervals below are for escape. The raw scalar moment interval can extend past the physical range.

| W | t | Raw moments | With Fourier and Jensen | Reference mean ± SE |
|---|---|---|---|---|
| 1 | 1 | [0.9930539, 0.9930539] | [0.9930539, 0.9930539] | 0.99309638 ± 2.7e-05 |
| 1 | 2 | [0.9736678, 0.9746045] | [0.9736798, 0.9743717] | 0.97426753 ± 2.6e-05 |
| 1 | 4 | [0.06089492, 1.966837] | [0.06304446, 0.9997477] | 0.99777355 ± 1.9e-05 |
| 2 | 1 | [0.980409, 0.980409] | [0.980409, 0.980409] | 0.98028138 ± 0.0001 |
| 2 | 2 | [0.9703677, 0.9719868] | [0.9703858, 0.9716461] | 0.97158851 ± 8.4e-05 |
| 2 | 4 | [0.04217419, 1.983219] | [0.04217419, 0.9998945] | 0.99357092 ± 5.8e-05 |
| 4 | 1 | [0.9378942, 0.9378942] | [0.9378942, 0.9378942] | 0.93745319 ± 0.00033 |
| 4 | 2 | [0.9503257, 0.9578091] | [0.9503257, 0.9565064] | 0.95581866 ± 0.00021 |
| 4 | 4 | [0.007819169, 1.976582] | [0.007819169, 0.9997169] | 0.97430702 ± 0.00023 |
| 8 | 1 | [0.8321058, 0.8321065] | [0.8321058, 0.8321065] | 0.83200439 ± 0.00073 |
| 8 | 2 | [0.7397519, 0.9373743] | [0.7399241, 0.9201588] | 0.86609196 ± 0.00068 |
| 8 | 4 | [0.0004829198, 1.974422] | [0.0006320766, 1] | 0.88362203 ± 0.00095 |
| 16 | 1 | [0.6324864, 0.6344283] | [0.6324864, 0.6344283] | 0.63491316 ± 0.0013 |
| 16 | 2 | [0.02560441, 1.584467] | [0.02560441, 0.9990929] | 0.64800845 ± 0.0014 |
| 16 | 4 | [0, 1.999998] | [0, 1] | 0.64257953 ± 0.0021 |

Atomic witnesses checked for 31 of 31 LP cells. In those cells the outer-to-witness endpoint gap was at most 0.00445, at $W=8,t=4$. The exact level-set test returned both extrema in 10 more cells. The narrowest combined interval on the grid from $t=8$ onward has width 0.999159. [Certified endpoint table](results.csv)

### First crossing of an absolute width target

These brackets use the sharp moment-only problem before physical clipping. M04 columns show its published analytic lower endpoints at the matching target.

| W | Width 1e-6 | Width 1e-3 | Width 1e-2 | M04 Taylor 1e-6 / 1e-3 | M04 Chebyshev 1e-6 / 1e-3 | Plain cosine Taylor 1e-2 |
|---|---|---|---|---|---|---|
| 1 | $1.4281–1.4287$ | $2.0067–2.0072$ | $2.2801–2.2806$ | 0.8878 / 1.1839 | 1.1542 / 1.5370 | 1.3031 |
| 2 | $1.3855–1.3860$ | $1.9484–1.9489$ | $2.2156–2.2161$ | 0.8671 / 1.1563 | 1.0388 / 1.3833 | 1.2727 |
| 4 | $1.2684–1.2689$ | $1.7871–1.7876$ | $2.0340–2.0345$ | 0.8067 / 1.0758 | 0.8657 / 1.1528 | 1.1841 |
| 8 | $1.0142–1.0147$ | $1.4333–1.4338$ | $1.6341–1.6346$ | 0.6573 / 0.8766 | 0.6493 / 0.8646 | 0.9648 |
| 16 | $0.6783–0.6788$ | $0.9631–0.9637$ | $1.1021–1.1032$ | 0.4498 / 0.5999 | 0.4328 / 0.5764 | 0.6429 |

The certified prefix extends 1.51–1.70 times as far as the plain Taylor window and 1.24–1.67 times as far as M04's moment-Chebyshev window at these targets. The last column uses the one-sided cosine Taylor remainder based on the last known gap moment. [First crossing brackets for every tested moment order](windows.csv)

### What additional constraints buy

| W | t | Positive gap measure | Physical clipping | Auxiliary Fourier | Jensen | Jensen + target Wegner DOS cap |
|---|---|---|---|---|---|---|
| 1 | 2 | 0.000936698 | 0.000936698 | 0.000692411 | 0.000691903 | 0.000691903 |
| 1 | 4 | 1.90594 | 0.939105 | 0.936956 | 0.936703 | 0.936703 |
| 1 | 8 | 1.99896 | 0.999374 | 0.999159 | 0.999159 | 0.999159 |
| 4 | 2 | 0.00748347 | 0.00748347 | 0.0061835 | 0.00618074 | 0.00618074 |
| 4 | 4 | 1.96876 | 0.992181 | 0.992181 | 0.991898 | 0.991898 |
| 4 | 8 | 1.99995 | 1 | 1 | 1 | 1 |
| 16 | 2 | 1.55886 | 0.974396 | 0.974396 | 0.973489 | 0.973489 |
| 16 | 4 | 2 | 1 | 1 | 1 | 1 |
| 16 | 8 | 2 | 1 | 1 | 1 | 1 |

Widths are shown. The largest extra reduction beyond target clipping from the tested Fourier frequencies is 0.0173877 at $W=8,t=2$. The largest reduction from adding Jensen is 0.000907058 at $W=16,t=2$. The DOS cap yields no further tightening of the escape interval in the tested cells.

The largest DOS interval reduction from the density cap is 1.16709 at $W=16,t=8$, where the amplitude enclosure changes from [-0.9987187, 0.9976624] to [-0.4018969, 0.4273942]. A DOS enclosure containing zero supplies a zero Jensen floor.

The atom table compares the rigorous dephased escape floor with M11 and shows an explicit conditional experiment using 90% of the sharp maximum as an exactly known atom. The conditional columns describe that hypothetical model.

| W | Max zero-gap atom | Dephased escape floor | M11 floor | Hypothetical atom | Conditional escape at t=4 | Conditional late ceiling |
|---|---|---|---|---|---|---|
| 1 | 0.247396 | 0.752604 | 0.377953 | 0.222656 | [0.060895, 0.8543056] | 1 |
| 2 | 0.259536 | 0.740464 | 0.369231 | 0.233582 | [0.06151763, 0.9878292] | 1 |
| 4 | 0.30016 | 0.69984 | 0.338028 | 0.270144 | [0.105984, 1] | 1 |
| 8 | 0.419634 | 0.580366 | 0.252632 | 0.377671 | [0.1698152, 1] | 1 |
| 16 | 0.62936 | 0.37064 | 0.125654 | 0.566424 | [0, 0.867152] | 0.867152 |

### Mixed-moment SDP at R = 3

| W | t | SDP interval | Width | Locality-only ceiling | Reference mean ± SE |
|---|---|---|---|---|---|
| 1 | 0.5 | [2.471752e-05, 2.471752e-05] | 3.9839e-14 | 2.71267e-05 | 2.4717742e-05 ± 1e-10 |
| 1 | 1 | [0.004768578, 0.004768596] | 1.80895e-08 | 0.00694444 | 0.0047687184 ± 6.5e-08 |
| 1 | 2 | [0.3412809, 0.3453664] | 0.0040855 | 1 | 0.34332904 ± 1.4e-05 |
| 1 | 4 | [0, 1] | 1 | 1 | 0.85982593 ± 8.2e-05 |
| 1 | 8 | [0, 1] | 1 | 1 | 0.96160112 ± 5.3e-05 |
| 4 | 0.5 | [2.371607e-05, 2.371607e-05] | 5.46792e-13 | 2.71267e-05 | 2.3715294e-05 ± 1.6e-09 |
| 4 | 1 | [0.004058289, 0.004058523] | 2.33911e-07 | 0.00694444 | 0.004057894 ± 8.8e-07 |
| 4 | 2 | [0.1767686, 0.224996] | 0.0482274 | 1 | 0.20025745 ± 0.00012 |
| 4 | 4 | [0, 1] | 1 | 1 | 0.56250485 ± 0.00051 |
| 4 | 8 | [0, 1] | 1 | 1 | 0.7256028 ± 0.00042 |
| 16 | 0.5 | [1.28749e-05, 1.289208e-05] | 1.71795e-08 | 2.71267e-05 | 1.2871805e-05 ± 1.3e-08 |
| 16 | 1 | [0, 0.004245846] | 0.00424585 | 0.00694444 | 0.00067457353 ± 1.8e-06 |
| 16 | 2 | [0, 1] | 1 | 1 | 0.0096470412 ± 5e-05 |
| 16 | 4 | [0, 1] | 1 | 1 | 0.033871609 ± 0.00034 |
| 16 | 8 | [0, 1] | 1 | 1 | 0.063333131 ± 0.00056 |

The production confidence intervals overlap the certificates in 48/48 available return cells and 48/48 available box cells. Short-time relative accuracy is governed by the escaped mass and the state error after projection. As the state remainder grows, the two PSD blocks allow the full range of probabilities.

At $W=1,t=2$, M09's smallest certified width in its results table is 0.0008909 for return and 0.002778 for the box. M17 gives 0.0006919 and 0.004085 respectively. At $W=1,t=1$ the sharp return width is 3.63e-10, compared with 3.164e-08 for M04's moment-Chebyshev enclosure. [M09 results](../../methods/M09_augmented_pc/results.csv) · [M04 results](../../methods/M04_time_series/results.csv)

## 5. Complexity

The continuous-support LP uses $n+1$ equality rows with added Fourier rows when specified. Its numerical grid grows linearly with the largest sampled time-bandwidth product. At short times the exact support polynomial or principal rule removes dependence on grid spacing for the certificate. For the trigonometric dual the adaptive verification cost also depends on residual curvature and required tightness. The two principal rules use dense polynomial and weight solves of size proportional to $n$.

| Evaluation | Median wall seconds | Max wall seconds |
|---|---|---|
| Principal pair | 0.000128 | 0.000376 |
| Scalar LP with verification | 1.92 | 9.44 |
| Mixed-moment PSD evaluation | 0.0186 | 9.13 |

The per-cell timings exclude shared moment and DOS setup. The full Python grid sweep, including independent validation, conditional atoms, and the density-cap LPs, took 359.5 wall seconds. [Reproduction script](run.sh)

| Mixed degree | Orbit states in layer | Cumulative single-thread wall seconds, W=4 |
|---|---|---|
| 11 | 82,382 | 0.3008 |
| 12 | 250,023 | 1.206 |
| 13 | 759,268 | 3.315 |
| 14 | 2,305,764 | 16.01 |

Each power extends the reachable Legendre and coordinate graph by one edge. The implementation stores the successive layers and accumulates the same-state products in integer buckets by their known norm denominators. With $S_k$ states at layer $k$, the Gram work is roughly $\sum_k kS_k$ hash lookups and products of integers whose bit lengths grow with the order. The physical radius changes the bin for each state at negligible marginal cost. Growing order to attain fixed error at larger $at$ eventually drives exponential state growth.

The table below gives the measured width-$10^{-3}$ windows as moments are added. The slope comes from an unweighted linear fit using the last four tested orders.

| W | n=2 | n=4 | n=6 | n=8 | n=11 | Time gain per moment | Bandwidth × gain |
|---|---|---|---|---|---|---|---|
| 1 | 0.2200 | 0.5684 | 0.9586 | 1.3692 | 2.0069 | 0.2059 | 1.853 |
| 2 | 0.2100 | 0.5480 | 0.9282 | 1.3287 | 1.9486 | 0.2005 | 2.005 |
| 4 | 0.1921 | 0.5061 | 0.8576 | 1.2242 | 1.7874 | 0.1833 | 2.200 |
| 8 | 0.1632 | 0.4203 | 0.7025 | 0.9927 | 1.4336 | 0.1449 | 2.318 |
| 16 | 0.1244 | 0.2984 | 0.4842 | 0.6745 | 0.9634 | 0.0951 | 2.282 |

The near-linear slopes apply to the measured orders and tolerances. The number of required moments grows with the time-bandwidth product. For fixed time the certified Chebyshev tail gives a sufficient degree scaling $O(Bt+\log(1/\varepsilon))$, while narrow effective spectral weight can improve the constants. M04's path counts grow roughly as $\binom{h}{h/2}^{2}$ at hop order $h$. Keeping its last measured throughput and its free and two-stay contractions gives the following cost for successive extra gap moments. The estimates exclude coefficient integration. [M04 enumeration timings](../../methods/M04_time_series/walk_times.csv)

| n | Total moment degree | Highest enumerated hop order | Estimated enumeration hours |
|---|---|---|---|
| 12 | 24 | 20 | 0.812 |
| 13 | 26 | 22 | 11.8 |
| 14 | 28 | 24 | 174 |

At $W=1$, extending the fitted width-$10^{-3}$ frontier to $t=4$ would put the moment count near $n=21$. The same path-enumeration extrapolation gives roughly 3e+10 hours. Both extrapolations extend well beyond the measured orders. Compact support and the Chebyshev tail still make a certificate possible at any fixed finite time if sufficiently many moments can be obtained.

## 6. Trustable regime

For the return calculation, the width-$10^{-6}$ guaranteed prefix reaches $t=1.4281$ at $W=1$ and $t=0.6783$ at $W=16$. At the core grid time $t=2$, the interval meets width $10^{-3}$ for $W=1$. For the box SDP, the core-grid width-$10^{-3}$ frontiers are $W=1$ through $t=1$, $W=2$ through $t=1$, $W=4$ through $t=1$, $W=8$ through $t=1$, $W=16$ through $t=0.5$. The zero-gap certificate remains valid for the dephased observable. It gives no rate of approach.

## 7. Strengths / weaknesses / failure modes

- Exact disorder averaging enters all moment data. The bounds have no sampling uncertainty or finite-volume cutoff.
- The principal representation attains both extrema in its sign window. The LP separates numerical optimization from the certificate and tests sharpness with exact-moment primal witnesses.
- The raw moment-only long-time failure is an information limit. In the worst case the alternating cosine extrema also force the degree of any uniformly accurate polynomial envelope to grow linearly in the time-bandwidth product. Both principal rules together have enough distinct nodes with positive weights to perturb the support while retaining the moments. At large (t), the sets where (cos(omega t)=+1) and (-1) are each dense to (O(1/t)) on the support. Move the nodes to either level set and adjust a full-rank Vandermonde block of weights continuously. There is a time beyond which both exact extremizers exist for the same truncated interior moment vector. This argument applies to the moment-and-support problem. The computations with auxiliary Fourier and Jensen inequalities test a finite relaxation of the full autocorrelation structure.
- An exact hypothetical atom would fix the dephased escape. For finite time, the residual can still oscillate, and its moment-only interval can reach the entire range allowed by the fixed atom. The Wegner marginal cap supplies no regularity or decay rate for that residual.
- The mixed matrix includes spatial information that the scalar measure discards. The PSD compression loses accuracy once polynomial state approximation degrades. Exact moment acquisition becomes the expensive step as the requested time increases.

## 8. Generalisation

The scalar scheme applies to averaged survival probabilities with a positive energy-gap measure and a known compact support. Other initial pure states change the required moments. For a general final projector, positivity belongs to the two-energy kernel rather than a scalar gap law, and the operator SDP still applies. Other finite-degree lattices alter the spectral norm and the growth of the exact graph. In interacting systems with finite volume and bounded local terms the formulas remain valid. Moment evaluation and the many-body bandwidth can become much larger, and infinite-volume versions need local spectral control appropriate to the observable.

## 9. Open ideas

- **Speculation.** An exact recursion for low-rank two-copy moments, with better treatment of the visited-site pattern, could increase the useful order at lower cost than direct path enumeration.
- **Speculation.** An SDP on several polynomial test vectors and the target phase could retain mixed-moment information discarded by the two-vector compression. Spectral regularity of off-diagonal gaps would complement it if an independent theorem supplied quantitative constants.
- **Speculation.** Feasible autocorrelation witnesses that match joint DOS and gap moments and saturate the late-time extrema would determine whether the finite-sample outer relaxation misses useful full-structure constraints.
