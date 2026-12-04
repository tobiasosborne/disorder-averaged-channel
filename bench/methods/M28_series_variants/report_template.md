# M28 series, projection and two-time variants

## 1. Method in one paragraph

**A** samples individual total-hop orders of the quenched return series, then adds a clean control variate and optionally replaces the low orders with analytic phase integrals. **B** puts a real, linearized Born self-energy into the free dispersion, includes its counterterm and stops Duhamel expansion at a weighted order. **C** conditions the density matrix on equal-probability bins of the origin potential and solves TCL2 separately within each bin. **D** solves the self-consistent Born approximation (SCBA) in two time variables and compares it with a single-time equation closed by the generalized Kadanoff–Baym ansatz (GKBA). Every comparison uses the center start. Error relative to M01 below means absolute discrepancy from its production sample mean.

- A uses the diagram sampling idea of Prokof’ev and Svistunov, *Polaron Problem by Diagrammatic Quantum Monte Carlo* (1998). Pollet, Prokof’ev and Svistunov, *Incorporating dynamic mean-field theory into diagrammatic Monte Carlo* (2011), use bold diagrams for the **one-particle** propagator and density of states of the Anderson model. The real-time escape observable here requires paired paths for the same disorder. [Prokof’ev and Svistunov](https://doi.org/10.1103/PhysRevLett.81.2514), [Pollet et al.](https://doi.org/10.1103/PhysRevB.83.161103)
- B follows the unitary stopping idea of Erdős, Salmhofer and Yau, *Feynman graphs and renormalization in quantum diffusion* (2008), and their lattice scaling-limit work. Their recollision estimates have different hypotheses from this benchmark. [Review](https://research-explorer.ista.ac.at/record/2702), [Lattice scaling limit](https://arxiv.org/abs/math-ph/0502025)
- C follows Breuer, Gemmer and Michel, *Non-Markovian quantum dynamics: Correlated projection superoperators and Hilbert space averaging* (2006), and Fischer and Breuer, *Correlated projection operator approach to non-Markovian dynamics in spin baths* (2007). [Breuer et al.](https://doi.org/10.1103/PhysRevE.73.016139), [Fischer and Breuer](https://doi.org/10.1103/PhysRevA.76.052119)
- D uses Lipavský, Špička and Velický, *Generalized Kadanoff–Baym ansatz for deriving quantum transport equations* (1986), and the M06 contour and Ward-identity implementation for comparison. [Lipavský et al.](https://doi.org/10.1103/PhysRevB.34.6933), [M06 implementation](../M06_cpa_ladder/ladder.py)

## 2. What is computed exactly and what is approximated

**A.** At total order \(h=a+b\) of two return paths, independently draw both spatial bridges, with the split distributed in proportion to \(C_a C_b/(a!b!)\), where \(C_a=\binom a{a/2}^2\) for even \(a\). The walk maps to independent bridges in its two rotated coordinates. Positive exponential variables normalized separately on each path give uniform simplex residence fractions. If \(d_x\) is the bra-ket difference of these fractions, the disorder average for given paths and fractions is exactly \(F=\prod_x\operatorname{sinc}(Wt d_x/2)\). The contribution to return is \((-1)^{h/2}B_h t^h\mathbb E F\), where \(B_h=\sum_a C_a C_{h-a}/[a!(h-a)!]\). Subtracting the clean diagram before sampling gives \(F-1\), and the exact sum of clean diagrams is \(J_0(2t)^4\). The second variant also integrates low orders through reusable exact phase coefficients from M04 whenever their analytic remainder is small enough. Different orders use separate random streams. A single sample batch per order is reused across times and disorders.

**B.** The retarded Born self-energy is \(\sigma^2 g_0(E+i\eta)\), with \(g_0(z)=\langle 0|(z-K)^{-1}|0\rangle\) and \(K\) the clean hopping. A finite Neumann expansion at \(i\eta\) supplies a real slope \(\delta\) and a band-center imaginary term \(-i\gamma\). The dispersive variant retains the slope and the damped variant also includes the imaginary term. Both use a counterterm through \(H_\lambda=(1+\delta)K+\lambda V-\lambda^2\delta K-i\gamma(1-\lambda^2)I\). At \(\lambda=1\) the target Hamiltonian is recovered exactly. Retain the averaged grades through quadratic or quartic, counting the counterterm twice. The pure kinetic terms and their scale derivatives follow from Arb Bessel functions. Mixed terms use M04's exact rational coefficients for \(t^{h+d}(W/2)^d\). For \(c\) kinetic counterterms the monomial weight acquires \(\binom{h}{c}(1+\delta)^{h-c}(-\delta)^c\). The scalar damping multiplies the centered observable generating function by \(\exp[-2\gamma(1-\lambda^2)t]\) before truncation. The matched bare calculation uses the same mixed coefficients with zero shift and damping.

**C.** Conditioning on the origin bin changes the free Hamiltonian to \(H_b=K+\mu_b P_0\) and the residual variance at the origin to \(W^2/(12m^2)\). The other site variances stay at \(W^2/12\). The conditional projector maps to a classical label and its conditional spatial density matrix. Thus the mean field for each label is included to all orders. Within a label, the Schrödinger-picture TCL2 generator is
\[
-i[H_b,\rho]-\sum_x s_x^2[P_x,[Q_x(t),\rho]],\qquad
Q_x(t)=\int_0^t e^{-iH_b u}P_x e^{iH_b u}\,du .
\]
The code diagonalizes the conditional **open** square Hamiltonian and uses composite Simpson quadrature (with Simpson 3/8 for an odd number of lag substeps and a trapezoid on the first half step) and classical RK4. Reflections, coordinate exchange and sublattice conjugation reduce the number of rows and bins. The final density is the equally weighted average. Some reported large-square points also include the observed small-square time-step correction.

**D.** Write \(U_k(0)=1\), \(g(t)=\langle U_k(t)\rangle_k\) and \(B_x(t,s)=U_x(t)U_x(s)^*\). The retarded Born equation is \(\dot U_k=-i\epsilon_k U_k-\sigma^2(g*U_k)\). Initial delta occupation gives the double Volterra equation
\[
F_x(t,s)=B_x(t,s)+\sigma^2\int_0^t da\int_0^s db\sum_y B_{x-y}(t-a,s-b)F_y(a,b).
\]
Taking a time transform on each branch gives the SCBA Bethe–Salpeter geometric ladder with constant irreducible vertex \(\sigma^2\). The M06 comparison runs the same torus and contour algorithm with that self-energy and vertex, and also runs its CPA variant for a comparison of the two models. The time solve uses implicit trapezoid for \(U_k\) and the product trapezoid for \(F\). Half weights on the axes of both causal factors produce ordinary 2D time convolution on the interior. An explicit boundary source restores \(F(t,0)=B(t,0)\). Cropped FFT convolutions and Newton inversion of the causal convolution operator solve the grid equation. GKBA replaces the unequal-time density matrix for \(t\ge s\) by \(U(t-s)\rho(s)\), and by the adjoint expression on the other branch. Substitution gives a single-time memory equation for the occupation matrix, using the same dressed \(U\). The normalized momentum block for \(k+q,k\) has loss proportional to \((g U_k^*+g^* U_{k+q})f_k\) and gains \(U_k^*\langle U_{k+q} f_k\rangle+U_{k+q}\langle U_k^* f_k\rangle\). Both use the appropriate lag and past occupation. The GKBA integration uses implicit trapezoid with an explicit history sum. The reported estimates use time refinement and where available a measured torus-size correction. These runs treat the SCBA and its GKBA closure. The CPA serves as a frequency-domain baseline.

The two-time grid drifts in total mass because the two trapezoidal discretizations do not satisfy the continuum Ward identity exactly. A second KBE variant divides the computed equal-time density by its mass at each time and grid, before taking step and size differences. This consistent numerical correction enforces the conservation identity, with its accuracy checked independently against the contour. The raw trapezoid solution is retained in the CSV.

## 3. Error control

- **A.** Each sampled stratum is unbiased for its exact hopping term in ideal arithmetic. The omitted even tail is bounded by the geometric majorant of \(\sum_{h>K}(8t)^h/h!\). The clean subtraction can be bounded by twice that tail. At return, all path splits at a fixed order have the same kinetic sign, so the first discarded integrated cosine coefficient bounds the absolute local phase truncation. For ideal independent uniforms, if \(z=Wt/2\), the variable \(F-1\) lies in \([-\min(2,z^2/3),0]\). This follows by telescoping the sinc product and applying \(1-\mathrm{sinc}(x)\le x^2/6\) with \(\sum_x d_x^2\le2\). The notes include the resulting stratified Hoeffding half-width, plus analytic tails, and the normal-error indicator from the measured per-order variances. PRNG sampling, categorical probabilities, sinc evaluation and the floating sum were not enclosed. The CSV therefore uses `a-posteriori-estimate` and leaves interval endpoints empty.
- **B.** Stop a Duhamel word the first time its grade reaches \(n+2\). All retained words of odd grade have odd disorder count and average to zero. A stopped word has exact unitary density evolution on its last segment and free dressed contractions on the other segments. With the centered projector, a word with \(d\) random and \(c\) counterterm insertions is bounded by \((Wt)^d[(8|\delta|+2\gamma)t]^c/[2(d+c)!]\). Summing those words gives the deterministic stopping error. For the finite mixed series, either Taylor in the real kinetic scale with norm-bounded mixed derivatives, or sum the positive hopping mass for omitted orders and use \(\mathbb E|\sum_x v_x\Delta\tau_x|^d\le(Wt)^d/(d+1)\). The latter follows from Jensen with \(\sum_x|\Delta\tau_x|\le2t\). The remaining positive tail uses a geometric bound. The damped case multiplies these tails by the corresponding scalar counterterm weights. The code drops the common contraction factor from the bound to retain rational monotone windows. No spatial truncation enters. Rational bounds, Arb evaluation and outward-rounded endpoints give intervals for the exact iid uniform model. A dressed interval may be vacuous even when its estimate is close.
- **C.** Conditional residual laws are symmetric and independent across sites within each bin, and have the same global support and maximum variance bounds as the plain projector. The M08 analytic TCL2 truncation estimate therefore applies bin by bin and to their convex average. In its notation, the ideal continuum error is bounded by \([D(z)+e^{z^2/6}-1-z^2/6]/2\), with \(D(z)=(\cosh z-1-z^2/2)/3\) and \(z=Wt\). Conditioning one site leaves this worst-case guarantee unchanged because all other variances are still full. Time and domain comparisons for the numerical solutions are empirical. Population negativity tests failure of positivity but supplies no upper error bound.
- **D.** For an exact SCBA retarded kernel and a continuous trial \(F\), an \(\ell^1\) residual of size \(r\) in the double Volterra equation implies a same-model error at most \(r\sum_{j\ge0}(\sigma^2ts)^j/(j!)^2\). Each iteration is bounded by the two simplex volumes because \(\sum_x|U_x(t)U_x(s)^*|\le1\). The retarded contraction follows from the unitary realization on a free semicircular on-site model. Applying the estimate numerically would require bounds on the continuous residual and on retarded-kernel error. We use discrete verification, the Ward identity, contour agreement and refinement. These control different numerical symptoms and give no certified scalar-disorder model bias. In the ideal medium the Born ladder sums the free-semicircular pairings. Its expansion and the scalar iid uniform expansion agree through second order in \(W\), and the odd orders vanish. The centered-observable Duhamel norm gives the coarse fourth-order ideal bias bound \([(Wt)^4+(2Wt/\sqrt3)^4]/(2\cdot4!)\) using the respective potential norm bounds. There is no comparable control here of the GKBA replacement.

## 4. Results

### A. Sampled hopping orders

@@A_FRONTIER@@

@@A_SIGN@@

@@A_VERDICT@@

### B. Stopped dressed expansion

@@B_WINDOWS@@

@@B_POINTS@@

@@B_VERDICT@@

### C. Origin-conditioned TCL2

@@C_RESULTS@@

@@C_VERDICT@@

### D. Two-time SCBA and GKBA

@@D_RESULTS@@

@@D_VERDICT@@

### Production-reference discrepancy by regime

@@REGIMES@@

The auxiliary A times without an M01 row contribute to indicator crossings only. Medium numerical windows in C and D end at their largest computed finite times. There are no long-time or infinite-time predictions in this run.

## 5. Complexity

@@COSTS@@

**A.** An order-\(h\) trial generates and sums the residence fractions in \(O(h)\) plus the phase products for each distinct \(Wt\) in \(O(h)\). The touched-site table uses \(O(h^2)\) memory. Reaching a given truncation tail requires \(h\) to grow linearly in \(t\) plus the precision margin. Sampling precision depends on the signed cancellation of the order weights, with cost proportional to the inverse square of target error at fixed variance.

**B.** Once the exact M04 coefficient data exist, evaluation is linear in the stored hopping degree for each retained disorder and counterterm pair. Stopping-word enumeration grows exponentially with requested weighted order in this implementation. The uniform variance and factorial norm set the scale in \(Wt\), and the kinetic expansion requires more hopping orders as dressed \(t\) grows. The degree of the first nonzero escape term grows with the box radius.

**C.** With \(N=L^2\) sites and \(S\) lag substeps, computing the lag propagators and loss products uses dense matrix operations. The work per bin is bounded by \(O(N^3 S+N^2 S^2)\), and peak working memory is \(O(N^2S)\). Reflections and the pairing of bins reduce constants. The expansion suffers increasing conditioning demands in \(Wt\) and has no guarantee of converging to the exact channel as \(m\) grows with this one-site label.

**D.** For \(N=L^2\) momenta and \(S\) time nodes, the momentum-block double-time FFT solve uses \(O(NS^2\log S)\) after bubble setup. Dense bubble setup and the GKBA history are \(O(N^2S^2)\) upper bounds before momentum and energy grouping. Only one two-time momentum block is held at once. Box sums for more radii cost a Fourier weighting of the same block solution. For leading trapezoid error of order \(\Delta t^2\), halving the desired discretization error gives a \(\sqrt{2}\) increase in time-node count at fixed physical time. No finer discretization removes the approximation bias.

## 6. Trustable regime

@@TRUST@@

## 7. Strengths / weaknesses / failure modes

- A averages the static disorder inside each integrand and uses infinite-lattice bridges. Strata isolate orders with severe cancellation and let analytic low orders remove a large fraction of the variance. A high expansion cap can coexist with a useless point estimate.
- B gives deterministic intervals and lets the kinetic dress propagate exactly between vertices. A nondissipative energy-linear dressing leaves large counterterm contributions in the absolute stopping estimate.
- C examines a physically meaningful retained correlation with a modest number of bins. Conditional TCL2 remains trace-preserving and can still lose positivity. Size and time-step comparisons can become unreliable after secular growth.
- D reproduces the conserving SCBA in two times, with explicit access to unequal-time correlations. The model omits crossed diagrams of the scalar disorder average. The GKBA can add substantial error while still conserving trace.

## 8. Generalisation

A can condition on endpoints in other regions or use other independent site characteristic functions. A return bridge is particularly economical. B applies to bounded generators and bounded observables, with new mixed coefficients and an observable-dependent numerical tail. C extends to other labels and generators with computable conditional correlations. The cost of conditioning on many sites can grow exponentially. D extends to other dispersions and ladder vertices. For interacting models, the contour structure and objective cost of two-time propagation remain relevant, while the vacuum one-particle factorization used here no longer applies.

## 9. Open ideas

- A two-control sampler could integrate multiple disorder-phase moments within each high-order stratum and estimate only the residual. Its benefit depends on controlling correlation between oscillatory diagrams before averaging.
- A B stopping criterion keyed to repeated sites could resum more self-energy contributions while preserving a unitary terminal factor. A useful finite-time estimate would require disorder-averaged or oscillatory cancellation in the stopped words.
- Conditioning C on a collective near-origin potential and treating the conditional covariance as non-diagonal could distinguish the one-site correction from the larger-source secular error.
- A validated interpolation residual and an enclosure of \(U\) would give D a genuinely time-domain numerical error test for the medium. This would still leave model error and the GKBA closure to assess.
