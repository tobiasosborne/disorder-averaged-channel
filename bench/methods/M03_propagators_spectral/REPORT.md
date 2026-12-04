# M03 · Propagators and spectral methods for Anderson escape

## 1. Method in one paragraph

I propagated a particle initially at the origin for the same 50 uniform-disorder realizations at each benchmark cell. Chebyshev propagation with exact projected polynomial locality provided matched infinite-lattice reference values. I compared short-iterative Lanczos, second- and fourth-order splitting with exact Dirichlet hopping, Cayley propagation, RK4, and Taylor-12 on smaller matched domains. I also computed diagonal and off-diagonal spectral measures with Jackson KPM, compared hard-wall and constant-tail Haydock recursion for return, and Fourier transformed resolvents from sparse shifted solves to compute the retarded–advanced product. The core comparison is the maximum absolute error in escape probability on the matched samples.

- H. Tal-Ezer and R. Kosloff, *An accurate and efficient scheme for propagating the time dependent Schrödinger equation* (1984). [DOI](https://doi.org/10.1063/1.448136)
- T. J. Park and J. C. Light, *Unitary quantum time evolution by iterative Lanczos reduction* (1986). [DOI](https://doi.org/10.1063/1.451548)
- Y. Saad, *Analysis of Some Krylov Subspace Approximations to the Matrix Exponential Operator* (1992). [DOI](https://doi.org/10.1137/0729014)
- M. Hochbruck and C. Lubich, *On Krylov Subspace Approximations to the Matrix Exponential Operator* (1997). [DOI](https://doi.org/10.1137/S0036142995280572)
- T. Jawecki, W. Auzinger and O. Koch, *Computable upper error bounds for Krylov approximations to matrix exponentials and associated φ-functions* (2020). [Preprint](https://arxiv.org/abs/1809.03369)
- A. M. Childs, Y. Su, M. C. Tran, N. Wiebe and S. Zhu, *Theory of Trotter Error with Commutator Scaling* (2021). [DOI](https://doi.org/10.1103/PhysRevX.11.011020)
- H. Yoshida, *Construction of higher order symplectic integrators* (1990). [DOI](https://doi.org/10.1016/0375-9601(90)90092-3)
- A. Weiße, G. Wellein, A. Alvermann and H. Fehske, *The kernel polynomial method* (2006). [DOI](https://doi.org/10.1103/RevModPhys.78.275)
- R. Haydock, V. Heine and M. J. Kelly, *Electronic structure based on the local atomic environment for tight-binding bands* (1972). [DOI](https://doi.org/10.1088/0022-3719/5/20/004)

## 2. What is computed exactly and what is approximated

- Write \(H=T+V\), \(a=4+W/2\), \(z=at\), and \(Q\) for the observation box projector. The large Chebyshev run computes \(Q T_k(H/a)\delta_0\) on a square of half-width \(L\). A path that hits the exterior and ends in the box requires at least \(2(L+1)-R\) nearest-neighbour hops. Moments below that degree equal their infinite-lattice values. The finite Bessel expansion omits its tail. All solvers use the same central potential values and form probabilities per realization before averaging.
- Time-domain variants approximate the exponential of the finite Dirichlet Hamiltonian. Lanczos restarts after each step of length \(h=1\). Splitting uses the type-I discrete sine transform, the odd-FFT diagonalization of the Dirichlet hopping. Fourth order uses Yoshida's symmetric triple jump. Cayley factors the shifted matrix once per sample and step size. RK4 is Taylor-4 for this autonomous linear equation.
- Jackson KPM represents the projected spectral measure in \(\theta=\arccos(E/a)\). Each coefficient of its cosine series is multiplied by \(g_k\). I integrate this density against \(e^{-iz\cos\theta}\) analytically using its Bessel expansion. The \(R>0\) computation uses all the off-diagonal box moments. A cosine-transform reconstruction and direct integration check the central component.
- Hard-wall Haydock truncates the Jacobi chain at length \(m\). Its spectral measure is the \(e_1\) measure of that tridiagonal matrix, transformed directly at its Ritz poles. The terminator replaces the rest of the chain with a zero-diagonal, constant-link tail \(b=a/2\), joined by the computed \(\beta_m\). I evaluate the continued fraction at \(E+i\eta\) and transform its broadened spectral density on a finite grid.
- Direct sparse LU yields the Green column \(G^R_{x0}(E+i\eta)\) at each energy. For \(t>0\), \(I_R=(i/2\pi)\int e^{-iEt}G^R(E+i\eta)dE=e^{-\eta t}U(t)\). The product \(I_R(x)\overline{I_R(x)}\) equals the \(E,\omega\) transform of \(G^R_{x0}(E+\omega/2)G^A_{0x}(E-\omega/2)\) with measure \(dE\,d\omega/(2\pi)^2\). The change of variables has unit Jacobian. Factoring the integral gives one shifted solve per energy and avoids the quadratic grid. I also transform \(-\operatorname{Im}G^R/\pi\), the Lorentzian spectral discontinuity, which gives the same positive-time amplitude in the continuous transform. For the real symmetric Hamiltonian the entrywise imaginary part is valid off diagonal. I divide by \(e^{-\eta t}\) before squaring in the corrected variants.

## 3. Error control

Every state norm error \(e\) gives a projected escape-probability error of at most \((1+\|Q\widetilde\psi\|)e\). Two exact projected unitary evolutions each have norm at most one, so twice their amplitude difference bounds the probability difference. [Diagnostics](diagnostics.csv) gives worst matched-sample errors, finite-domain analytic ceilings, and the sum of those ceilings and the analytic boundary allowance. Small-domain bounds are clipped when the exact probability range provides a tighter bound. An unstable raw estimate can lie outside \([0,1]\).

**Chebyshev.** The generating function of \(J_k\) on the radius-\(e^s\) contour gives \(|J_k(z)|\le e^{z\sinh(s)-ks}\) for any \(s>0\). Summing the resulting geometric tail gives
\[
B_K(z)=\frac{2e^{z\sinh(s)-(K+1)s}}{1-e^{-s}},
\qquad s=\operatorname{acosh}((K+1)/z),\quad K+1>z.
\]
I choose the first \(K\) with \(B_K\le 10^{-12}\), which improves on the shared factorial-tail work count at large \(z\). The cropped-domain box-amplitude boundary bound is \(2B_{2L+1-R}(z)\), capped by 2. The two tails are for the finite-box and infinite-lattice expansions.

The reference uses Arb enclosures at precision max(128, 2at+128) bits for \(J_k\) and the tail. For the binary64 stencil let \(u=2^{-53}\). A row of the absolute-value majorant has sum at most \(a\), so the majorant has induced 2-norm at most \(a\). Assuming the two earlier Chebyshev vectors each have norm at most 2, the nodewise forward error of one multiply, up to four stencil subtractions, scaling and the recurrence subtraction has vector norm below \(128u\) by the standard \(\gamma_n=nu/(1-nu)\) model. Subnormal additions contribute less than \(10^{-250}\) at these domain sizes. Each local residual is propagated by a Chebyshev polynomial of the second kind, with \(\|U_j(H/a)\|\le j+1\). Thus the error through degree \(k\) is at most \(128u\,k(k+1)/2\) plus the subnormal allowance, which verifies the induction assumption through the largest measured degree. I weight these bounds by the Arb-checked coefficients and include allowances for the box dot product and final scalar probability. Coupling each 53-bit uniform draw to a continuous uniform point in its bin and rounding \(v\) perturbs the diagonal by at most \(4Wu\) in operator norm. The resulting amplitude error \(4Wtu\) is covered by the final probability allowance. The CSV's locality-certified Chebyshev rows combine these deterministic allowances with pointwise two-sided 95% Hoeffding intervals under the usual iid model of the pseudorandom draws. The 95% level is per row. The interval width is dominated by sampling at this sample count.

**Time stepping.** The following bounds hold in exact arithmetic on the Dirichlet domain. The reference implements a floating-point allowance. For the other methods, the diagnostics contain ideal-arithmetic bounds alongside actual paired errors.

- Lanczos matches polynomials through degree \(m-1\), giving the state a priori bound \(2B_{m-1}(ah)\) per step. The Hermitian Lanczos defect has norm \(\beta_m |[e^{-i\tau T_m}]_{m1}|\). The exponential divided difference bounds the last matrix entry by \(\tau^{m-1}\prod_{j<m}\beta_j/(m-1)!\). Its integral yields the computable a posteriori theorem \(h^m\prod_{j=1}^m\beta_j/m!\). The instantaneous defect times the step length can serve as an indicator and can vanish at an oscillatory zero. I use the integrated upper bound and the polynomial a priori bound. Floating-point loss of orthogonality and errors in the Lanczos relation would have to be bounded to certify the implemented restarts.
- With \(V/2,T,V/2\), Strang's one-step bound is \(h^3(\|[V,[V,T]]\|/24+\|[T,[V,T]]\|/12)\). The hopping majorant gives \(\|[V,T]\|\le4W\), \(\|[V,[V,T]]\|\le4W^2\), and \(\|[T,[V,T]]\|\le32W\). For the fourth-order triple jump I expand \(\dot S S^{-1}=\sum_j(\prod_{i<j}\operatorname{Ad}_{e^{hA_i}})A_j\), using Taylor expansions of the conjugations from right to left. Derivatives through degree 3 in the defect cancel by fourth-order accuracy. The remainders give a sum over ordered quadruples of nested adjoints weighted by reciprocal multiplicity factorials. I use the commutator bounds above for the inner pair and \(2\|A_i\|\) at each remaining level, then integrate \(h^4\) to \(h^5/5\). Both unitary products accumulate at most the sum of step errors. A checkerboard alternative uses four disjoint-bond hopping matchings on this lattice. Each matching layer extends support by at most one lattice edge, giving that circuit a strict light cone. The chosen sine-transform variants use exact hopping on the finite box, with instantaneous tails.
- Cayley has scalar phase \(-2\arctan(h\lambda/2)\), so the global state bound is \(n(ah-2\arctan(ah/2))\), capped at 2. Since \(\|(I+ihH/2)^{-1}\|\le1\), certified linear residuals could also be summed.
- The Taylor-\(p\) local remainder is bounded by \(r=(ah)^{p+1}/(p+1)!\) by the integral remainder on the imaginary axis. The global bound is \((1+r)^n-1\). For RK4 and \(ah\le 2\sqrt2\), absolute stability along the entire relevant imaginary interval gives the tighter \(nr\). A unitary scheme can still have large phase errors.

**Spectral transforms.**

- Jackson damps angular Fourier modes, so the resulting time amplitude is \(\sum_k g_k c_k(t)Q T_k(H/a)\delta_0\), with \(c_k=(2-\delta_{k0})(-i)^kJ_k(at)\) and \(g_k=0\) past the cutoff. The amplitude error is at most \(\sum_{k\le K}|1-g_k||c_k|+B_K\). A second bound views the positive Jackson kernel as a symmetric angle shift of \(\theta\). Its first cosine moment is \(g_1=\cos(\pi/(K+1))\). The shift of the scaled energy has absolute mean displacement at most \(1-g_1\) and second moment at most \(2(1-g_1)\). A scalar Taylor bound gives \((z+z^2)(1-g_1)\). The code takes the minimum. The window acts on angular modes before spectral integration. A scalar multiplier in time does apply to Lorentzian broadening.
- Both Haydock closures reproduce the first \(2m-1\) polynomial moments in exact arithmetic. A path from Jacobi site 1 to its modeled tail and back needs \(2m\) hops. The hard-wall truncation's spectrum lies in \([-a,a]\), so its amplitude error bound is \(2B_{2m-1}(at)\) before the spatial term. The augmented chain for the constant terminator has radius at most \(A=a+\beta_m\) by the norm of the join. The analogous bound uses \(At\) and must be augmented by energy quadrature. Where the common moments fail to resolve \(t\), the assumed tail profile is uncontrolled. The computed long recursions lack a floating-point orthogonality certificate.
- The finite-domain Lorentzian multiplier is exactly \(e^{-\eta t}\) for each amplitude, and raw probability inside the box is suppressed by \(e^{-2\eta t}\). For a grid spacing \(\Delta E\), the Poisson aliases have period \(T=2\pi/\Delta E\). On the density route I subtract the centered Lorentzian times \(I\) and add its known transform. For \(t<T\) the sum of omitted time aliases is bounded in amplitude by \(2(e^{-\eta(T-t)}+e^{-\eta(T+t)})/(1-e^{-\eta T})\) before dewindowing. The omitted energy grid at cutoff \(E_{\max}>a\) has norm at most \(2\eta a/[\pi(E_{\max}-a)^2]\), using the derivative of the Lorentzian in its center and a monotone integral bound. Both terms must be multiplied by \(e^{\eta t}\) for the corrected route. The direct retarded transform subtracts \(I/(E+i\eta)\) and \(H/(E+i\eta)^2\) to obtain the integrable resolvent remainder. Its energy truncation bound before dewindowing is \(a^2/[2\pi(E_{\max}-a)^2]\). Causality eliminates earlier aliases for \(0<t<T\). Later aliases are bounded by summing \(e^{-\eta(t+nT)}(2+a(t+nT))\) for \(n\ge1\). Certifying sparse-solve rounding would require bounding \(r=(E+i\eta-H)\widehat G-\delta_0\) at each energy and charging \(\|r\|/\eta\) in the quadrature. A spatial locality bound is still needed for the infinite lattice.

## 4. Results

**Independent checks.** For \(W=0,\ R=3\) and \(t=0.25,1,4\), the maximum probability difference from the exact free-walk Bessel formula was \(1.1\times10^{-15}\). The difference from the shared Chebyshev implementation was \(6.5\times10^{-13}\). Against dense matrix exponentiation on a disordered \(5\times5\) square, the Chebyshev state error was \(2.6\times10^{-14}\), and the Lanczos, split, and Cayley state errors were below their ideal-arithmetic bounds. The fused Chebyshev stencil matched the NumPy recurrence on that finite square through degree 20. The density and direct retarded transforms agreed with the single-pole analytic amplitude to \(7.1\times10^{-7}\) and \(1.3\times10^{-6}\) respectively for the test grid. The full-box checks and the matched spectral reconstructions are recorded under [runs](runs/).

**References and work.** Each finite-domain variant is compared sample by sample to a Chebyshev calculation on the same small domain, and to a locality-controlled Chebyshev calculation on the same disorder field in the large domain. The separate M01 reference uses independent samples and variable sample counts. Differences between those means include sampling variation. [M01 reference](../../reference/reference.csv)

| W | R | t | Locality Chebyshev | Sample SE | M01 reference | M01 N | Numerical allowance per sample |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 16 | 0.945280 | 0.00179 | 0.947432 | 1024 | 1.94e-9 |
| 4 | 3 | 4 | 0.551848 | 0.00842 | 0.562593 | 2048 | 1.37e-10 |
| 8 | 3 | 64 | 0.558418 | 0.0161 | 0.593041 | 256 | 1.76e-7 |
| 16 | 0 | 4 | 0.644049 | 0.0334 | 0.660461 | 1024 | 6.01e-10 |
| 16 | 0 | 16 | 0.666523 | 0.0318 | 0.673520 | 512 | 1.59e-8 |
| 16 | 0 | 64 | 0.697946 | 0.0329 | 0.652877 | 64 | 4.78e-7 |

The largest difference in units of combined sampling error was at \(W=8,\ R=3,\ t=64\). The difference of 0.0346 is about twice the combined standard error. The solver's per-sample numerical allowance there is \(1.76\times10^{-7}\). These independent means have different sample counts, while the paired comparisons below use identical realizations.

**Time stepping and Jackson KPM.** The table shows the largest paired absolute probability error among 50 samples, work per realization, and measured seconds per realization. The local error uses the same Dirichlet box. The first row isolates the effect of replacing the large domain by the small one. H counts Hamiltonian applications, DST counts 2D sine transforms, and Cayley counts solve calls after one LU factorization. The smaller domains have half-widths 29, 29, and 23 respectively.

| Solver | (2, 3, 16) error / work / s | (8, 3, 64) error / work / s | (16, 0, 64) error / work / s |
|---|---:|---:|---:|
| Cropped Chebyshev, domain error (H) | 3.79e-12 / 122 / 0.00898 | 0.0000510 / 591 / 0.0868 | 3.84e-8 / 858 / 0.0762 |
| Lanczos m=12, h=1 (H) | 0.00000917 / 192 / 0.0488 | 0.00308 / 768 / 0.423 | 0.167 / 768 / 0.211 |
| Lanczos m=24, h=1 (H) | 1.22e-15 / 384 / 0.0954 | 6.46e-13 / 1536 / 0.691 | 5.40e-9 / 1536 / 0.395 |
| Lanczos m=32, h=1 (H) | 2.11e-15 / 512 / 0.118 | 9.95e-14 / 2048 / 0.869 | 1.35e-13 / 2048 / 0.554 |
| Split 2, h=0.125 (DST) | 0.000354 / 256 / 0.0544 | 0.0309 / 1024 / 0.440 | 0.251 / 1024 / 0.227 |
| Split 4, h=0.125 (DST) | 0.0000477 / 768 / 0.152 | 0.0112 / 3072 / 1.33 | 0.254 / 3072 / 0.698 |
| Cayley, h=0.125 (solve) | 0.00513 / 128 / 0.181 | 0.0637 / 512 / 1.39 | 0.641 / 512 / 0.618 |
| RK4, h=0.125 (H) | 0.00144 / 512 / 0.0513 | 0.231 / 2048 / 0.426 | 0.893 / 2048 / 0.271 |
| Taylor-12, h=0.125 (H) | 1.51e-13 / 1536 / 0.155 | 9.46e-10 / 6144 / 1.28 | 3.74e-7 / 6144 / 0.787 |
| Jackson KPM, larger degree (H) | 0.0622 / 160 / 0.0126 | 0.569 / 1024 / 0.164 | 0.698 / 1536 / 0.150 |

The large-domain Chebyshev runs took 0.023–5.05 seconds per realization across these cells, with 1.01 seconds at \(W=8,\ t=64\). On the cropped domain Chebyshev had the lowest cost at high accuracy. The conservative analytic boundary allowance remained vacuous for these three crops even though paired differences were small. At \(W=4,\ R=3,\ t=4\), a crop of half-width 25 had an analytic probability allowance of \(1.2\times10^{-9}\) before its floating-point allowance and a paired difference of \(8.9\times10^{-16}\).

At \(W=8,\ t=64\), the Lanczos \(m=24\) defect gave a worst ideal-arithmetic probability bound of \(2.2\times10^{-11}\), compared with \(1.8\times10^{-6}\) from the polynomial a priori bound. At \(W=16,\ t=64\) the corresponding bounds were \(1.9\times10^{-7}\) and \(1.4\times10^{-2}\). At \(m=32\) the measured local discrepancy can exceed the tiny defect bound. At \(W=8\) it was \(9.9\times10^{-14}\) versus a bound of \(2.2\times10^{-19}\). This is the numerical floor of the comparison. The theorem covers the ideal recurrence, whereas the computed propagator and its reference both involve floating-point arithmetic.

Order 4 improved on order 2 at \(W=2\) and \(W=8\) for the finer step, while both had errors near 0.25 at \(W=16\). The commutator ceilings for them reached the full probability range. At \(W=16,\ t=64\), Cayley's worst error increased from 0.55 to 0.64 when halving the step, despite a reduction in the worst-case phase bound. The tested steps still accumulate large phases. RK4 reached an error of 0.89 even at \(ah=1.5\), inside its absolute-stability interval. In contrast, Taylor-12 reached \(3.7\times10^{-7}\) on the same domain and step, with an ideal-arithmetic bound of \(3.1\times10^{-5}\).

The explicit angular-density reconstruction and the analytic Jackson transform agreed in central amplitude to at most \(5.5\times10^{-14}\). The smoothing itself was severe. At \(W=16,\ t=64\), degree 384 produced mean escape effectively equal to 1, degree 1536 gave 0.937283, and the reference was 0.697946.

**Haydock return at \(W=16,\ R=0\).** All return errors below use the same half-width-23 Dirichlet box. The constant-tail rows use 2,881 energy nodes with \(\eta=0.04\) and \(\Delta E=0.025\). Seconds are amortized over the three times.

| Closure | H applications | Maximum error at t=4 | t=16 | t=64 | Seconds per time |
|---|---:|---:|---:|---:|---:|
| Hard wall, m=32 | 32 | 2.26e-13 | 0.250 | 0.461 | 0.00255 |
| Constant tail, m=32 | 32 | 0.000233 | 0.203 | 0.517 | 0.00420 |
| Hard wall, m=128 | 128 | 6.44e-15 | 3.33e-14 | 0.116 | 0.0106 |
| Constant tail, m=128 | 128 | 0.000233 | 0.000414 | 0.0643 | 0.0145 |
| Hard wall, m=430 | 430 | 6.22e-15 | 3.72e-14 | 1.80e-13 | 0.0473 |

A short hard-wall chain matched return through \(t=4\), but length 32 missed some responses by 0.25 at \(t=16\). Length 128 was accurate on the cropped domain at \(t=16\) and missed some responses by 0.116 at \(t=64\). The constant tail at \(m=128\) reduced the worst \(t=64\) error to 0.0643, with no small truncation bound. Its mean at \(t=64\) looked close to the reference even though individual errors were large. Length 430 met the projected moment criterion at \(t=64\) and agreed with same-domain Chebyshev to \(1.8\times10^{-13}\). Its ideal-arithmetic probability bound was \(2.2\times10^{-12}\) on that domain. The paired boundary difference was \(3.8\times10^{-8}\), and the analytic boundary bound on this crop was vacuous.

**Sparse Green functions.** The \(W=16,\ R=0,\ t=64\) errors below are maxima over the same 50 samples on side 13. RA denotes the direct retarded–advanced transform. The density transform estimates the same continuous-time amplitude through the Lorentzian spectral discontinuity.

| η | ΔE | Cutoff | Shifted solves | Raw density error | Corrected density error | Corrected RA error | Seconds per time |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.06 | 0.2 | 24 | 241 | 4.20 | 1.01e+4 | 5.04e+6 | 0.0373 |
| 0.06 | 0.05 | 24 | 961 | 0.914 | 6.69 | 1.73 | 0.149 |
| 0.06 | 0.025 | 18 | 1441 | 0.915 | 0.00156 | 0.00519 | 0.223 |
| 0.06 | 0.025 | 24 | 1921 | 0.915 | 0.00157 | 0.00175 | 0.297 |
| 0.02 | 0.025 | 24 | 1921 | 0.842 | 0.261 | 271 | 0.294 |
| 0.2 | 0.05 | 24 | 961 | 0.916 | 14.7 | 46.1 | 0.139 |

At \(\eta=0.06\) the fine grid reduced the corrected density error to \(1.6\times10^{-3}\) and the corrected RA error to \(1.8\times10^{-3}\) on the tiny grid. The raw density error was 0.915, consistent with the raw inside probability being suppressed by \(e^{-7.68}\). The loss from the side-13 boundary alone reached 0.218 at \(t=64\), up from \(1.7\times10^{-4}\) at \(t=4\) and 0.057 at \(t=16\). The finest grid therefore resolves finite-domain dynamics much more accurately than that domain resolves the lattice. Raising the cutoff from 18 to 24 improved the RA result but barely changed the worst density error because aliases and dewindowing still contribute. At \(\Delta E=0.05\), the alias period is 125.7, just below \(2t=128\), where the negative-time density image after correction is strongly amplified. At \(\Delta E=0.2\), the grid period is shorter than \(t\), and the aliased probability can be far outside the physical range. Reducing \(\eta\) at fixed spacing increased aliasing. Increasing \(\eta\) to 0.2 produced much larger dewindowing errors. The analytic tail subtractions improve energy decay of the direct RA integrand, but the subtraction involving \(H\) contributes a term proportional to time in later causal aliases.

The off-diagonal \(W=4,\ R=3,\ t=4\) calculation on side 15 at \(\eta=0.06,\ \Delta E=0.025,\ E_{\max}=12\) used 961 shifted solves in 1.07 seconds per realization. The local density-route error was \(2.7\times10^{-5}\), versus \(3.0\times10^{-4}\) for direct RA. The density-route ideal-arithmetic bound was 0.0146. Boundary effects alone reached \(9.3\times10^{-4}\). Direct Chebyshev on the locality-controlled domain took 53 stencil applications and 0.0078 seconds per realization. Thus for this time-only target, energy integration cost over 100 times as much and attained lower accuracy even on its smaller spatial grid.

[Error versus computation time on the matched Dirichlet boxes](error_vs_cost.png).

## 5. Complexity

Let \(D=(2L+1)^2\) be the number of sites and \(n=t/h\). Each time-domain stencil application costs \(O(D)\). On a fixed grid, the Chebyshev transform needs \(K\) applications shared across all requested times and \(O(K(2R+1)^2)\) storage for projected moments. Near the Bessel transition, \(K-z\) scales as \(z^{1/3}\log^{2/3}(z/\epsilon)\) up to constants, obtained by expanding the contour exponent for \(K+1\) close to \(z\). Using locality to choose \(L=O(K+R)\) gives \(O(K(K+R)^2)\) stencil work and \(O((K+R)^2+K(2R+1)^2)\) storage. Repeated realizations scale the work linearly.

| Solver | Work at fixed domain | Dependence on a target state error \(\epsilon\) |
|---|---|---|
| Chebyshev | \(K\) stencil applications | Bessel tail controls \(K\) |
| Lanczos | \(nm\) applications, \(O(mD)\) workspace, small tridiagonal spectrum per step | Choose \(h,m\) by the defect bound or the polynomial bound |
| Split order \(p\) | \(2n\) or \(6n\) sine transforms, each \(O(D\log D)\) | A bound \(C_p t h^p\) implies \(n\ge t(C_p t/\epsilon)^{1/p}\) |
| Cayley | One sparse factorization, \(n\) triangular solves | At small \(h\) the bound is \(ta^3 h^2/12\) |
| RK4 / Taylor | \(pn\) applications | Enforce imaginary-axis stability for RK4. Refine \(h\) until the \(O(ta^{p+1}h^p/(p+1)!)\) bound is small |
| Jackson KPM | \(K\) applications, or reuse the propagation moments | The angular bound gives \(K=O(at/\sqrt{\epsilon})\) for large \(at\) |
| Haydock, hard wall | \(m\) applications, three lattice vectors, dense tridiagonal eigensystem | The moment-match criterion uses \(2m-1\) in place of \(K\) |
| Haydock, constant tail | \(m\) applications and \(O(mN_E)\) continued-fraction operations | The augmented spectrum increases the moment requirement. Energy quadrature adds the costs below |
| Sparse Green | \(N_E\) shifted factorizations and one backsolve for each, reused over sites and times | One energy grid must resolve both \(\eta\) and \(1/t\), and the cutoff must control the tails |

For the density route and target amplitude error \(\epsilon\), the corrected alias bound at \(T>2t\) suggests \(T\gtrsim 2t+\eta^{-1}\log(C/\epsilon)\) where \(C\) is a constant of order one. Its cutoff term calls for \(E_{\max}-a\gtrsim (2\eta a e^{\eta t}/(\pi\epsilon))^{1/2}\). Then \(N_E\simeq 2E_{\max}/\Delta E\) with \(\Delta E=2\pi/T\). Smaller \(\eta\) reduces raw damping but tightens the alias constraint. Larger \(\eta\) amplifies absolute quadrature errors after dewindowing. The direct retarded remainder has a larger cutoff bound. Typical 2D nested-dissection factorization costs \(O(D^{3/2})\) time and \(O(D\log D)\) memory per shift. The implementation uses SuperLU's default ordering and this scaling is an extrapolation, not a measured guarantee for it.

For \(W=16,\ t=64,\ \eta=1/t,\ \epsilon=10^{-6}\), the density bound alone suggests \(E_{\max}\) about 580 and \(\Delta E\) about \(0.006\), or about \(2\times10^5\) shifted solves even on the tiny grid. Certifying infinite-lattice boundary effects would require much larger domains as well. This is a conservative cost estimate for this quadrature and these analytic bounds.

The single-sample locality sweep used the same reference recurrence as the time comparisons. The first entry uses the NumPy stencil. The larger entries use a fused C loop that skips sites outside the current polynomial's support. These are elapsed times on the shared machine, so the slope also reflects memory and scheduling.

| \(at\) | Degree | Side | Measured seconds |
|---:|---:|---:|---:|
|80|122|125|0.044|
|160|213|217|0.036|
|320|387|391|0.193|
|640|725|729|3.982|

Extrapolating the last timing by degree times site count gives these approximate times for 50 reference realizations, without the other propagators. The longest estimates cross the workstation budget, and memory bandwidth and concurrent load can shift the figures substantially.

| \(W\) | \(R\) | \(t\) | Degree | Side | Extrapolated wall time for 50 |
|---:|---:|---:|---:|---:|
|8|3|128|1124|1127|12 min|
|8|3|256|2174|2177|89 min|
|16|0|128|1650|1651|39 min|
|16|0|256|3217|3217|4.8 h|

## 6. Trustable regime

For the measured \(W=2,4,8,16\) cells, including \(t=64\) at \(W=8,16\), locality-controlled Chebyshev gives a deterministic per-sample numerical allowance of at most \(4.8\times10^{-7}\) in probability. Its 95% pointwise Hoeffding half-width at 50 samples is 0.192 before clipping and adding the numerical allowance.

On the cropped domains, \(m=24,\ h=1\) Lanczos agreed to \(5.4\times10^{-9}\) or better at all three representative cells and its finite-domain ideal-arithmetic bound was at most \(1.9\times10^{-7}\). At the short \(W=4,\ t=4\) cell the analytic volume bound was also small. At long times the inferred spatial accuracy of the cropped methods is empirical. For diagonal return at \(W=16\), hard-wall Haydock achieved \(3.4\times10^{-14}\) paired error through \(t=16\) at \(m=128\), and \(1.9\times10^{-13}\) at \(t=64\) at \(m=430\). The polynomial moment bound controls the ideal finite chain. The constant-tail closure and Jackson smoothing showed large \(t=64\) errors at the tested truncations.

For computing these time-dependent box probabilities, the ranking is locality-controlled Chebyshev for a lattice certificate, then short-iterative Lanczos when the volume is independently validated. For a single diagonal return, hard-wall recursion also merits consideration because it amortizes the spectral representation across times and needs only three lattice vectors. Taylor-12 is a simple finite-domain alternative when extra stencil passes are affordable. At the long-time settings tested, splitting and Cayley retained unitarity but had large worst-sample errors, and RK4 had large damping and phase errors. Jackson and shifted Green solves are better suited to questions where the energy-resolved output itself is needed.

The Chebyshev reference tolerances are for individual realizations and their fixed-sample mean. Estimating the exact ensemble mean more closely requires increasing the sample count, independent of solver choice. Spectral runs in small Dirichlet boxes can illustrate broadening and energy resolution even when the spatial certificate is vacuous. All measured time-domain comparisons stop at finite time. This study makes no infinite-time estimate or claim about the order of the \(L\to\infty\), \(\eta\to 0\), and \(t\to\infty\) limits.

## 7. Strengths / weaknesses / failure modes

- **Chebyshev.** Matrix-free, reusable over times, and directly certifies the infinite-lattice projected amplitudes. Both domain side and degree grow with time, so long-time stencil work becomes expensive.
- **Lanczos.** At similar state accuracy it gives a meaningful data-dependent certificate on the Dirichlet domain and can adapt to a narrower spectral measure. It needs a basis per restart. Loss of orthogonality and box truncation can limit what a small defect predicts.
- **Split operators.** Exactly unitary in ideal arithmetic, and each factor can be cheap for separable hopping or disjoint bonds. Worst-case commutator constants can be much larger than observed errors. High-order stages have negative time coefficients and raise the transform count.
- **Cayley and explicit stepping.** Cayley stays unitary but can have large phase bias and incurs fill-in. RK4 is cheap per step, but high-energy modes can be damped or unstable. Taylor-12 improves short-step accuracy at a larger stencil count.
- **Spectral methods.** Jackson densities are useful for energy-resolved questions. Their smoothing suppresses the time signal. Hard-wall recursion can be competitive for a single return amplitude on a fixed lattice if enough moments resolve the phase. The terminator models unresolved spectral detail. The Green route delivers many sites from one RHS, but repeated shifted factorizations and late-time dewindowing make it expensive.

## 8. Generalisation

A small support projector can replace the square \(Q\); exact polynomial locality then follows from the minimum graph distance for a path through the exterior. One can propagate pure states and trace mixtures using multiple starting vectors, including representative stochastic trace vectors where their sampling errors are accounted for. Jackson and resolvent methods require the relevant off-diagonal measures for coherent initial states or box probabilities. For irregular graphs and higher-dimensional lattices, polynomial and Krylov methods need only sparse applications. The sine splitting used here requires separable hopping, while bond splitting can use a graph coloring. The same functional calculus works for finite many-body Hamiltonians, but the Hilbert-space dimension, bandwidth, and norms governing Trotter or Krylov bounds can scale quickly. Many-body locality bounds for observables and tensor-network truncation control would then matter.

## 9. Open ideas

- **Speculation.** An interaction-picture path bound can use hopping norm \(4\) alone for finite-volume effects. The local diagonal contributes phases of unit modulus. This may reduce the required spatial radius at large \(W\) compared with bounding all Chebyshev paths by \(4+W/2\).
- **Speculation.** A tighter local probability certificate could integrate the cropped solution's leakage at the boundary, with Chebyshev bounds on the boundary amplitudes and a certified integration remainder. It might help where localization is visible in the matched samples.
- **Speculation.** Directly subtract more known resolvent moments in the energy tail. Their transforms are analytic, and the remaining energy integral decays faster. This could reduce cutoff cost while leaving the alias constraint in place.

## Reproduction

Run from this directory. The launcher builds the fused local stencil with the system C compiler, then runs the benchmark with one numerical-library thread, nice level 19, a per-run timeout, and an address-space limit below 2 GB. Run one command at a time. The 10-sample runs resume until their 50 realizations are complete.

    ./run.sh checks
    ./run.sh time --w 4
    for w in 2 8 16; do
      for batch in 1 2 3 4 5; do ./run.sh time --w "$w" --batch 10; done
    done
    ./run.sh haydock
    for w in 4 16; do
      for batch in 1 2 3 4 5; do ./run.sh energy --w "$w" --batch 10; done
    done
    ./run.sh scale
    ./run.sh merge
    ./run.sh plot

Wall times in the tables and diagnostics are single-thread averages per sample under shared workstation load. The results CSV multiplies them by the sample count. The Green and Haydock times amortize energy transforms over the times evaluated together, and their work counts show the cost of the full reusable grid or recursion. The large \(W=16\) Chebyshev curves share the degree and wall time of their longest-time run. The bounds in the results CSV refer to the exact disorder average. See the diagnostics for per-sample solver errors and ideal-arithmetic bounds. [Results](results.csv) · [Diagnostics](diagnostics.csv)

The seven retained computation groups used about 20 CPU minutes in total, with an additional few minutes for pilot and validation runs. Peak resident memory among the retained groups was 128 MiB. All numerical runs were single-threaded, and the long sweeps were split into 10-sample runs.
