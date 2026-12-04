# M02_ed — Finite-volume exact diagonalization

## 1. Method in one paragraph

For each uniform disorder draw I computed the complete spectrum on a square with either Dirichlet or periodic boundary conditions. A single eigendecomposition gives the escape probabilities at all requested times and the finite-volume diagonal ensemble. The calculations share the same central disorder across sizes and boundary conditions, which reduces noise in finite-size comparisons. I also computed deterministic averages on small diamonds and tested how much of the initial state partial eigensolvers capture. Canonical references are P. W. Anderson, *Absence of Diffusion in Certain Random Lattices* (1958), E. H. Lieb and D. W. Robinson, *The Finite Group Velocity of Quantum Spin Systems* (1972), W. Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables* (1963), A. MacKinnon and B. Kramer, *One-Parameter Scaling of Localization Length and Conductance in Disordered Systems* (1981), and N. F. Mott, *Conduction in Non-Crystalline Systems I. Localized Electronic States in Disordered Systems* (1968). [Anderson](https://doi.org/10.1103/PhysRev.109.1492) · [Lieb and Robinson](https://doi.org/10.1007/BF01645779) · [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830) · [MacKinnon and Kramer](https://doi.org/10.1103/PhysRevLett.47.1546) · [Mott](https://doi.org/10.1080/14786436808223200)

## 2. What is computed exactly and what is approximated

Normalize the eigenvectors and let $a_j=u_j(0)$. The finite-domain amplitude is $\sum_j e^{-itE_j}a_j u_j$. Escape is evaluated by summing squared amplitudes outside the observation box, which avoids subtracting two nearly equal numbers when escape is small. The finite-domain plateau is $\sum_j |a_j|^2\sum_{|x|_\infty>R}|u_j(x)|^2$. This formula gives the infinite-time **Cesàro** average on the finite box for almost surely simple eigenvalues under continuous uniform disorder. An individual finite-box trajectory can keep oscillating. The Monte Carlo approximations arise from finite volume, finite sample size, use of a pseudorandom realization of the disorder law, and floating-point arithmetic.

For the deterministic calculation I used induced Dirichlet diamonds of Manhattan radius one and two, with $R=0$. I enumerated all variance-matched Bernoulli configurations and applied tensor Gauss–Legendre rules of order $q=2,3,4$ for the uniform law. Each tensor rule on $N$ sites uses $q^N$ nodes. The estimates use ED at the nodes. An independent Arb calculation encloses each node's finite-domain result and supplies the intervals after adding the boundary and quadrature errors.

## 3. Error control

**Finite time.** Write $P_R$ for the projection onto the observation box and use $L$ for the domain half-width. Two exact-arithmetic bounds apply to the norm of the difference of the two propagated states after projection onto $P_R$.

1. The minimum number of hops on a path from the initial site to the observation box that leaves a Dirichlet square is $k_D=2L+2-R$. A path that uses a periodic wrap requires at least $k_P=2L+1-R$ hops. All projected polynomial moments of degree below the respective threshold are identical to the infinite-lattice moments. Set $z=(4+W/2)t$. The Chebyshev expansion and the Fourier contour bound $|J_m(z)|\le e^{z\sinh\mu-m\mu}$ give a difference bound $4e^{z\sinh\mu-k\mu}/(1-e^{-\mu})$ for every $\mu>0$. The factor four includes both tails.
2. A sharper estimate for much of the grid uses hopping in one coordinate at a time. Conjugate the propagator by $e^{\mu f}$, where $f$ changes by at most one per hop along one coordinate and is constant on hops along the other. The diagonal potential commutes with the weight. The norm of the anti-Hermitian part of the conjugated Hamiltonian is bounded by $2\sinh\mu$ using row and column sums. Thus its propagator norm is bounded by $e^{2t\sinh\mu}$. Between coordinate strips at distance $d$, use $f$ equal to the distance to the source strip truncated at $d$. This gives the additional factor $e^{-\mu d}$ for the projected propagator. For the Dirichlet-to-infinite difference, Duhamel splits at a missing bond. The two distances are $L+1$ from the origin to the outside edge and $L-R$ from the inside edge to the observation box. Summing the four oriented sides gives $b_D=4t e^{2t\sinh\mu-(2L+1-R)\mu}$. Comparing periodic to Dirichlet gives another $4t e^{2t\sinh\mu-(2L-R)\mu}$, because both strip distances are measured from inside the square. For the torus propagator in this comparison use coordinate distance on the cycle. The sum bounds the periodic-to-infinite difference. The implementation uses the smaller applicable estimate and evaluates its expressions with Arb.

If $b$ bounds the projected amplitude difference for each coupled disorder draw, then the absolute probability bias is at most $\min(1,2b)$. The reported intervals use Minkowski in disorder $L^2$ to enlarge the confidence interval on $\sqrt{\mathbb E[P_{\rm in}^{(L)}]}$ by $b$ before squaring. Rows have pointwise 95% confidence under the usual independent random-bit model for sampling. For a known escape cap $C$, normalize by $C$ and apply the bounded-variable Chernoff bound. Convexity bounds the moment generating function by that of a Bernoulli variable of the same mean. The two sides of the interval follow by inverting $nD(p\Vert q)>\log(40)$ outside the sample mean interval, where $D$ is Bernoulli relative entropy. I first enlarge the sample mean by the numerical allowance, and use Arb bisection with endpoints on the exterior sides. The cap comes from summing the four exponential-weight estimates for squared amplitudes outside the box and taking the smaller of this estimate and one. The intervals have no simultaneous coverage guarantee.

The finite-time numerical allowance uses the approximate spectral expansion as an approximate Schrödinger solution. Put $c=U^Te_0$ and $D=\operatorname{diag}(E)$. Unitarity gives a solution error bounded by $\|Uc-e_0\|+t\|HU-UD\|_F\|c\|$. The implementation measures these residuals, inflates them for binary64 roundoff, and covers the continuous-uniform coupling by $10^{-13}t$. The residual uses at most four neighbour terms per entry together with the diagonal and eigenvalue terms. Dot products and sums use the standard binary64 $\gamma_m=mu/(1-mu)$ bound, with $u=2^{-53}$, and the code uses conservative norm caps and margin factors. The phases use dyadic reduction to magnitude at most $1/2$, a degree-18 Taylor evaluation, and repeated squaring. Each complex Horner operation has local absolute error at most $24u$ and a contraction factor at most $1/2$. Allowing $128u$ at the base and $8u$ per squaring covers the $2.5\times10^{-9}$ phase margin after 17 squarings. The degree-18 Taylor remainder at magnitude $1/2$ is below $2\times10^{-23}$. Bounds assume standard binary64 arithmetic for the BLAS operations and normal handling of underflow. Output interval endpoints are rounded outwards.

**Infinite time.** The plateau rows have no interval for the exact infinite-lattice quantity. Numerical standard errors describe finite-volume sampling only. The spectral ODE residual controls finite-time evolution and grows with time. Quantitative convergence of the plateaux would require bounds uniform in the relevant energies that also control spectral correlations under removing or wrapping the boundary. An eigenfunction-correlator or fractional-moment estimate with explicit constants is one possible starting point. Empirical differences between boxes and boundary conditions can miss a bias shared by the boxes. [Aizenman and Molchanov, *Localization at Large Disorder and at Extreme Energies* (1993)](https://doi.org/10.1007/BF02099760)

**Tiny-system deterministic error.** In the interaction picture for the diagonal, each hopping path has integrand of modulus one. For a return walk of length $2m$ the infinite grid has $\binom{2m}{m}^2$ possibilities. On the finite diamond, integer adjacency recurrence gives the exact remaining count. The diamond of radius one has $4^m$ such paths. Multiply the omitted counts by $t^{2m}/(2m)!$ through $m=14$ and bound the remaining even terms by a geometric tail on the four-neighbour path count. Doubling the amplitude bound controls the escape probability difference. In the uniform rule, write the density-matrix dynamics with generator $[H,\cdot]$. For a single varied on-site value $v$, the derivative generator $[|x\rangle\langle x|,\cdot]$ has Hilbert–Schmidt operator norm one. The differentiated Duhamel expansion bounds the $k$-th derivative of the return probability in $v$ by $t^k$, since the initial density matrix and return projector both have Hilbert–Schmidt norm one. The one-coordinate Gauss error for the uniform probability measure is bounded by
$$
  \frac{(Wt/2)^{2q}}{(2q)!}\frac{(2^q/\binom{2q}{q})^2}{2q+1}.
$$
Tensor telescoping multiplies this bound by the site count because all other exact and quadrature measures have positive weights summing to one. The Taylor propagation at each node uses complex balls through order 48 and encloses its remainder by $[t\|H\|]^{49}/49!$ using Hermitian unitarity. The Bernoulli sum has zero disorder integration error. [NIST DLMF, Gauss quadrature](https://dlmf.nist.gov/3.5#v)

## 4. Results

**Validation.** Against the $W=0$ infinite-lattice Bessel formula, the maximum absolute discrepancies through $t=4$ on the $L=16$ Dirichlet box were $1.45\times10^{-12}$, $5.87\times10^{-13}$, and $8.48\times10^{-11}$ for $R=0,3,10$, respectively. Eight matched $W=4$ draws agreed with independently computed local Chebyshev propagation within $1.19\times10^{-12}$ for $R=0,3$ and $t\le2$. Four further $W=4$ diagonal ensembles agreed with the shared ED reference to $1.11\times10^{-16}$. The banded and dense full-spectrum pilots also agree on the reported finite-box probabilities to within $3.2\times10^{-12}$, including the points through $t=4096$ in the diagnostic grid.

**Finite times.** The CSV covers all 11 requested finite times and all in-domain radii for each of the 40 size, boundary and disorder groups. Standard errors in parentheses below describe sampling. The 95% intervals in the CSV also include the locality and numerical allowances.

| $W$ | $R$ | $t$ | $L$ | Dirichlet ED (SE) | Periodic ED | M01 reference (SE) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 4 | 8 | 0.997894 (0.000113) | 0.997894 | 0.997774 (0.000019) |
| 1 | 0 | 16 | 24 | 0.999541 (0.000165) | 0.999541 | 0.999306 (0.000010) |
| 2 | 3 | 8 | 12 | 0.902775 (0.001536) | 0.902800 | 0.902400 (0.000146) |
| 16 | 0 | 4 | 8 | 0.638449 (0.008392) | 0.638449 | 0.642580 (0.002065) |
| 1 | 10 | 64 | 24 | 0.809549 (0.003843) | 0.810754 | 0.968598 (0.000093) |
| 2 | 10 | 64 | 24 | 0.795757 (0.003069) | 0.798107 | 0.897129 (0.000307) |
| 4 | 10 | 64 | 12 | 0.254126 (0.002205) | 0.263955 | 0.650740 (0.000962) |
| 4 | 10 | 64 | 24 | 0.648951 (0.004834) | 0.653546 | 0.650740 (0.000962) |
| 8 | 10 | 64 | 24 | 0.145892 (0.009041) | 0.145885 | 0.132493 (0.001388) |
| 16 | 10 | 64 | 24 | 0.002652 (0.000993) | 0.002652 | 0.001450 (0.000196) |

The two boundaries give nearly identical values for $W=1,\ R=10,\ t=64$, yet their estimates miss the reference by about 0.16. Both boxes constrain the transport on a similar length scale. For $W=4$, the estimate improves sharply between $L=12$ and $L=24$ at the same $R,t$. This agreement with M01 at $L=24$ is empirical. In the late-time examples the deterministic bound allows order-one volume errors. [M01 reference values](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/reference/reference.csv)

The table gives the largest sampled time with the certified **volume bias** at most $0.01$, separately from the sampling uncertainty. The thresholds are identical across the five $W$ values. Each entry gives the Dirichlet and periodic thresholds in that order. The note field in the CSV records the actual bound for every finite-time cell.

| Domain half-width $L$ | $R=0$ | $R=3$ | $R=10$ |
|---:|---:|---:|---:|
| 8 | 4 / 2 | 2 / 2 | outside the domain |
| 12 | 4 / 4 | 4 / 4 | 2 / 2 |
| 16 | 8 / 8 | 8 / 8 | 4 / 4 |
| 24 | 16 / 16 | 8 / 8 | 8 / 8 |

**Finite-volume diagonal ensembles.** $P_{24}$ is the Dirichlet estimate at $L=24$. The two difference columns use the same draws as the indicated $L=24$ estimate, including the same disorder for both boundary conditions. Uncertainties are one standard error. The $L=24$ ensembles have 8 draws for $W=1,2,4$ and 24 draws for $W=8,16$.

| $W$ | $R$ | $P_{24}$ | $P_{16}-P_{24}$, Dirichlet | Periodic minus Dirichlet, $L=24$ |
|---:|---:|---:|---:|---:|
| 1 | 10 | 0.80442 ± 0.00048 | −0.22243 ± 0.00077 | +0.00141 ± 0.00043 |
| 2 | 10 | 0.79299 ± 0.00141 | −0.21948 ± 0.00165 | +0.00174 ± 0.00120 |
| 4 | 10 | 0.72239 ± 0.00565 | −0.21055 ± 0.00491 | +0.01035 ± 0.00460 |
| 8 | 0 | 0.94648 ± 0.00758 | −0.00307 ± 0.00216 | +0.00178 ± 0.00154 |
| 8 | 3 | 0.66379 ± 0.01848 | −0.03068 ± 0.00761 | +0.00477 ± 0.00485 |
| 8 | 10 | 0.30371 ± 0.01206 | −0.08653 ± 0.00943 | +0.01052 ± 0.00683 |
| 16 | 0 | 0.72200 ± 0.03536 | −0.00046 ± 0.00030 | +0.00018 ± 0.00017 |
| 16 | 3 | 0.14710 ± 0.02103 | −0.00225 ± 0.00136 | +0.00095 ± 0.00081 |
| 16 | 10 | 0.00799 ± 0.00252 | −0.00307 ± 0.00190 | +0.00079 ± 0.00082 |

For $R=10$ the Dirichlet means at $L=12,16,24$ are $0.287,0.582,0.804$ at $W=1$, $0.282,0.570,0.793$ at $W=2$, and $0.249,0.507,0.722$ at $W=4$. The drift is large relative to sampling and persists across sizes. The $W=8$ drift also remains large for $R=3,10$. Even at $R=0$ the matched $L=12$ mean is $0.0140\pm0.0027$ below $L=24$. At $W=16$ the matched $R=0,3$ shifts between the two largest boxes are small relative to the sampling error in the reported means. The $R=10$ residual shift is small in absolute units but large relative to the plateau itself.

These trends are consistent with a much shorter localization length at $W=16$ than at weak disorder. As a radial diagnostic, the escape-plateau ratio between $R=3$ and $R=10$ at $L=24$ is about 18 at $W=16$ and 2.2 at $W=8$. The corresponding probability decay lengths $7/\log(P_{24}(3)/P_{24}(10))$ are about 2.4 and 8.9 lattice units. These are finite-box, energy-averaged radial diagnostics. Extracting a localization length for eigenfunctions would require a controlled fit with more radii and larger boxes.

**Approach to the diagonal ensemble.** The table reports the paired mean $P_{\rm esc}(t)-P_{\rm esc}^{\rm diag}$ and its sampling SE on the Dirichlet box. Subtracting the same draw's diagonal value removes fluctuations common to the time-dependent and diagonal estimates.

| $W,L,R$ | $t=16$ | $t=64$ | $t=128$ | $t=256$ | $t=1024$ |
|---|---:|---:|---:|---:|---:|
| 8, 8, 0 | −0.0089 ± 0.0024 | +0.0033 ± 0.0020 | +0.0019 ± 0.0021 | +0.0014 ± 0.0021 | −0.0013 ± 0.0022 |
| 16, 8, 0 | −0.0139 ± 0.0056 | +0.0069 ± 0.0053 | −0.0001 ± 0.0053 | +0.0007 ± 0.0052 | +0.0111 ± 0.0053 |
| 8, 24, 10 | −0.2756 ± 0.0109 | −0.1578 ± 0.0101 | −0.0801 ± 0.0102 | −0.0387 ± 0.0079 | −0.0012 ± 0.0063 |
| 16, 24, 10 | −0.00772 ± 0.00248 | −0.00534 ± 0.00211 | −0.00331 ± 0.00216 | −0.00419 ± 0.00185 | −0.00255 ± 0.00182 |

The $R=0,\ L=8$ curves settle into a few $10^{-3}$ of sampling noise by $t$ of order 64–128, with occasional larger deviations. For $W=8,\ L=24,\ R=10$, the deficit halves approximately at each doubling from 64 to 256, giving an effective finite-box decay near $t^{-1}$ over those points. Its plateau moves by 0.087 between $L=16$ and $L=24$, so this fit has no controlled infinite-volume interpretation. The $W=16,\ R=10$ data show an absolute residual of a few $10^{-3}$ for hundreds of time units. The grid through $t=4096$ gives insufficient evidence to resolve a power law or logarithmic correction in the infinite system.

For $R=0$ the off-diagonal terms have weights $2|a_j|^2|a_k|^2$ multiplying $-\cos(t(E_j-E_k))$ for $j<k$. The averaged weighted mass $G(\omega)$ of the gaps below $1/32,1/256,1/2048$ was $0.01654,0.000631,0.0000150$ at $W=8,L=8$ and $0.01847,0.00253,0.000282$ at $W=16,L=8$. At $W=8,L=24$ the corresponding masses were $0.0450,0.00718,0.000879$, with SEs $0.0106,0.00169,0.000481$. Small gaps with appreciable central overlap are the slow degrees of freedom in the return signal. Nearly degenerate localized pairs can contribute in this way. The substantial box dependence and uncertainty at the smallest gap leave the resonance mechanism and the asymptotic rate unresolved. [Mott (1968)](https://doi.org/10.1080/14786436808223200)

**Deterministic averaging.** Here all intervals are for the infinite lattice and all $R=0$. The 13-site rule enumerated 8,192 configurations and evaluated 618 representatives. Rotation, reflection and simultaneous sign reversal preserve the return probability. For the last symmetry, conjugating by the sublattice sign operator maps $H(v)$ to $-H(-v)$. Both tensor weights are equal in the two-point rule.

| Distribution | $W$ | $t$ | Domain and rule | Finite-domain estimate | Rigorous infinite-volume interval | M01 reference estimate |
|---|---:|---:|---|---:|---|---:|
| Uniform | 16 | 0.25 | 5 sites, GL4 | 0.188774 | [0.181847, 0.195700] | 0.185401 |
| Uniform | 1 | 0.5 | 13 sites, GL2 | 0.653538 | [0.649646, 0.657431] | 0.655258 |
| Uniform | 2 | 0.5 | 13 sites, GL2 | 0.647906 | [0.641192, 0.654619] | 0.649586 |
| Bernoulli | 8 | 0.5 | 13 sites, exhaustive | 0.553785 | [0.550081, 0.557489] | — |

For $W=16,\ t=0.25$ the five-site quadrature allowance falls from $0.2963$ to $0.01016$ to $0.0001843$ as the order goes from two to three to four. The boundary allowance is $0.006742$ at that time, $0.11968$ at $t=0.5$, and gives a vacuous bound at $t=1$. Adding the second shell lowers the boundary allowance at $t=0.5$ to $0.003704$. The uniform $W=2$ row spends another $0.003010$ on quadrature. Its certified precision is already worse than the uniform $W=1$ row.

**Partial diagonalization.** I used ARPACK's implicitly restarted Lanczos solver for 32 states at each band edge and shift-invert at zero on one $49\times49$ Dirichlet realization per $W$. The table shows the captured fraction of the *squared* initial-state norm. The best-overlap columns select states from the full solution and serve as an upper benchmark for a selection of that size.

| $W$ | Bottom 32 | Zero shift 32 | Top 32 | Largest overlaps 32 | Largest overlaps 128 |
|---|---:|---:|---:|---:|---:|
| 1 | 0.00582 | 0.00870 | 0.0286 | 0.104 | 0.289 |
| 2 | 0.0167 | 0.0146 | 0.00958 | 0.134 | 0.341 |
| 4 | 0.000134 | 0.0111 | 0.0144 | 0.242 | 0.471 |
| 8 | 0.00967 | 0.00312 | $2.69\times10^{-6}$ | 0.751 | 0.945 |
| 16 | $4.07\times10^{-5}$ | $6.23\times10^{-6}$ | $1.12\times10^{-8}$ | 0.990 | 0.99988 |

The 32-state ARPACK calls took $0.14$–$1.71$ s. The truncated return amplitude preserves the original spectral weights. The maximum absolute error of the truncated spectral estimate for $R=0$ on the requested finite-time grid was $0.775$–$0.803$. The missing state norm equals the square root of the omitted squared mass and is independent of time for an exact spectral truncation. At $W=16$, selecting the best 128 overlaps retrospectively gave a maximum error of $7.35\times10^{-5}$. This suggests potential for selection by spatial overlap in strong localization. A narrow energy window can miss almost every eigenvector that matters for that calculation.

## 5. Complexity

Let $N=(2L+1)^2$, $m$ be the number of requested times and $n$ the number of disorder draws. Dense eigensolution costs $O(nN^3)$ work and $O(N^2)$ memory. The spectral probability calculation adds $O(nmN^2)$ time and the finite-time residual costs $O(nN^2)$. The full grid of observation radii shares these steps. As $R$ grows, the observation box occupies more of the domain and less margin is available for a fixed $L$. The hopping-based bias bound has no explicit $W$ dependence. Actual finite-size error can depend strongly on $W$ through localization.

| Target or method | Dominant cost | What sets the limit |
|---|---|---|
| One draw, complete spectrum | $O(L^6)$ time and $O(L^4)$ memory | Eigenvectors are dense even for a sparse Hamiltonian |
| Finite-time bias $\varepsilon$ | Choose $L=O(t+R+\log(1/\varepsilon))$ as a sufficient scaling | Ballistic locality bound, before the sampling cost |
| Statistical half-width $\varepsilon$ | $n\ge \log(40)/(2\varepsilon^2)$ is sufficient with the unit-range Hoeffding bound | About 18,445 draws for $0.01$, with a separate budget needed for boundary bias |
| Finite-volume diagonal ensemble | Same eigensolve as a single time point | Quantitative volume convergence is unknown here |
| Deterministic averaging on a diamond of radius $d$ | $2^N$ Bernoulli evaluations or $q^N$ uniform evaluations, where $N=1+2d(d+1)$ | The first omitted closed walk has length $2(d+1)$. Increasing $q$ on the same diamond leaves this error unchanged |
| Partial Lanczos and shift-invert | Determined by spectral selection, sparse matvec or factorization cost, and iteration count | Low-energy, high-energy, and center windows leave out much of the initial state |

The Gauss integration error decreases at least factorially in $2q$ at fixed $Wt$, while the useful $q$ grows with $Wt$. Increasing the diamond radius from two to three raises a two-point tensor rule from 8,192 to 33,554,432 nodes. Even a factor-16 symmetry reduction leaves over two million evaluations on the larger diamond. With more sites the cost of the certified node calculation also increases. The short-time power controlling the volume error is independent of the order of the disorder rule.

The single-draw pilot used one $W=8$ realization per size and boundary. CPU times include propagation and the numerical residual. Dense ED was faster on the largest boxes. The complete production used 6,112 draws across 40 groups. Group wall times sum to 32.4 minutes. The recorded CPU total is at most 29.1 minutes for those groups, counting the wall time as a conservative CPU estimate for the first group. With pilots, validation, partial solves and quadrature the calculation used about 0.6 CPU-hour. Observed peak resident memory was about 308 MiB. The runner caps address space and stops each invocation within 10 minutes.

| $L$ | Sites | Dirichlet dense CPU s | Dirichlet banded CPU s | Periodic dense CPU s | Periodic banded CPU s |
|---:|---:|---:|---:|---:|---:|
| 8 | 289 | 0.035 | 0.034 | 0.032 | 0.041 |
| 12 | 625 | 0.185 | 0.246 | 0.188 | 0.525 |
| 16 | 1,089 | 1.581 | 2.544 | 1.398 | 2.628 |
| 24 | 2,401 | 8.473 | 18.699 | 13.377 | 19.150 |

The $\varepsilon=0.01$ Dirichlet probability bias target at $W=16,\ R=10$ would require the following boxes with the implemented bound. The central column is the memory of one dense binary64 matrix, before the eigensolver workspace. Runtime uses the cubic extrapolation from 10 CPU seconds per $N=2401$ draw.

| $t$ | Required $L$ | Sites | One dense matrix | CPU time per draw |
|---:|---:|---:|---:|---:|
| 64 | 82 | 27,225 | 5.93 GB | 4.0 h |
| 128 | 150 | 90,601 | 65.7 GB | 149 h |
| 256 | 283 | 321,489 | 827 GB | 6,670 h |

These are sufficient-size and cost extrapolations for this implementation. Localization can make the actual bias smaller.

To reproduce the validation and timing, run **./run.sh validate** and **./run.sh pilot**. Run **./run_all.sh** in this directory for the numerical results. The production script uses one bounded, single-threaded Python invocation at a time. **M02_RESUME=1 ./run_all.sh** preserves completed sample groups. The archived per-draw arrays support recomputing the CSVs with **./run.sh summarize**. The wall time field for an ED row is the time to produce its shared draw group, including all times and radii. Count it once when comparing the cost of a full curve. Tiny-system times are per quadrature row and include validation.

## 6. Trustable regime

- **Volume bias alone.** At $L=24$, both boundaries certify absolute bias below $0.01$ through $t=16$ for $R=0$ and through $t=8$ for $R=3,10$, over the full disorder grid. The respective $R=0,t=16$ bounds are $0.00144$ and $0.00529$.
- **Combined finite-time uncertainty.** The tightest reach depends strongly on the observable's range and the number of draws. The last requested time with any ED sampling interval contained within $0.01$ of its estimate is $t=2$. This is a small-probability regime at $R=10$ where the analytic escape cap is $3.53\times10^{-7}$. At a tolerance of $0.05$, the last time is $t=4$. For example $W=8,R=0,L=8$ Dirichlet gives $0.88229$ with pointwise 95% interval $[0.84591,0.91322]$. At a tolerance of $0.10$, the last time is $t=8$. The $W=1,R=0,L=12$ Dirichlet estimate $0.99835$ has pointwise 95% interval $[0.92376,1]$.
- **Deterministic finite time.** On $R=0$ the largest time with a proved absolute error below $0.01$ in the tiny calculations is $t=0.5$, for the listed 13-site cells. At $W=16$ uniform disorder, the five-site order-four result reaches that precision at $t=0.25$.
- **Long time.** $W=16$ gives empirically stable plateaux at $R=0,3$ within the several-percent sampling resolution, while $R=10$ supports an absolute scale of a few $10^{-3}$ to $10^{-2}$ with appreciable size and sampling uncertainty. At $W=8$ the $R=0$ plateau is usable as a tentative percent-scale estimate. The $R=3,10$ plateaux keep moving substantially. At $W=1,2,4$ the extended-box plateaux have large size drift, and the small apparent $R=0$ deficits remain volume dependent. Each plateau row describes its finite box and has empty infinite-lattice bounds.

## 7. Strengths / weaknesses / failure modes

- A full spectrum gives finite-time probabilities and the diagonal ensemble from the same disorder draws, even for observation regions with very small escape probabilities.
- Projected locality bounds control the finite-time volume bias even at weak disorder. Paired diagnostics help distinguish boundary effects from sampling variation after those bounds become large.
- Dense ED rapidly exhausts time and memory as the necessary box size grows. The direct sampling budget gives much looser formal confidence intervals than the numerical standard errors.
- Finite-volume spectra produce late coherent fluctuations and finite-size return effects. Small or accidentally similar changes between boxes cannot rule out a common bias.
- The deterministic integration becomes limited first by the retained spatial domain, then by the exponential cost in the number of random sites.

## 8. Generalisation

A complete eigensystem can reconstruct any finite-domain observable of the disorder-averaged channel and can handle different initial states by changing the overlaps. Its diagonal ensemble must group degenerate eigenvalues via spectral projections when the disorder law permits degeneracies. Finite-time locality extends to other finite-range lattices with modified hopping and graph-distance estimates. Many-body Hilbert-space dimensions typically grow exponentially in site count, making full spectra practical only at small sizes. In that case the locality argument needs to be formulated for local observables on the lattice of physical sites.

## 9. Open ideas

As a prospective calculation, use a smooth time window around each late time and estimate the corresponding weighted spectral gap distribution with larger samples on the smallest size that passes a separate boundary study. At $R=0$ the weights are nonnegative, so the positive Fejér filter gives a direct link between the averaged time signal and mass near zero gap. Energy-resolved localization estimates could identify which states contribute most to the remaining size drift. For deterministic short-time work, anisotropic quadrature could use lower order for sites whose potentials enter only higher-order hopping paths.
