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

|W|Hybrid P_esc at t=1|M01 at t=1|Hybrid indicator at t=1|Clean / hybrid last t within .01|Hybrid ideal Hoeffding last t within .01|M15 last t at .01|Hybrid indicator at t=2|
|---|---|---|---|---|---|---|---|
|1|0.9931|0.9931|3.755e-07|1.25 / 1.5|1.5|1.5|0.4288|
|4|0.9379|0.9375|4.907e-06|0.75 / 1.25|1.25|1.25|10.7|
|16|0.6349|0.6349|0.002918|0.75 / 1|0.75|1.25|2.055|

Within an order the sign is the signed phase mean divided by its estimated absolute mean. The all-order sign uses the independent M01 return probability as its numerator because the sampled sum can be noise-dominated. Its denominator is the sampled absolute hopping mass including the order-zero term.

|W|t|h=12 sign|h=22 sign|h=48 sign|Absolute mass|All-order sign using M01|
|---|---|---|---|---|---|---|
|1|1|1|-1|1|26.54|0.0002601|
|1|2|1|-1|1|1.529e+04|1.683e-06|
|1|4|1|-1|1|2.797e+10|7.96e-14|
|1|8|0.9962|-0.9998|1|4.108e+23|3.78e-27|
|4|1|1|-1|1|20.77|0.003011|
|4|2|0.9962|-0.9998|1|6152|7.181e-06|
|4|4|0.7884|-0.8446|0.9892|2.773e+09|9.264e-12|
|4|8|0.6637|-0.4722|0.5658|2.531e+21|6.586e-24|
|16|1|0.7884|-0.8446|0.9892|4.885|0.07473|
|16|2|0.6637|-0.4722|0.5658|139.6|0.002521|
|16|4|0.6203|-0.2969|-0.3594|1.727e+06|2.07e-07|
|16|8|0.5663|-0.1731|-0.4762|6.378e+15|5.114e-17|

The two-hop phase mean agrees with independent simplex integration to 0.003177 at worst (2.683 estimated standard errors). The independently summed clean orders agree with the Bessel return within the asserted tolerance on the short-time check.

**Verdict.** Analytic low orders plus stochastic high orders move the empirical window at this error target, with weak-disorder reach t=1.5 versus t=1.25 for the clean control alone. M04's deterministic width-0.001 results at W=1 reach t=0.8609 for its hopping expansion and 1.537 for its moment re-expansion. The error targets and the probabilistic status differ between these comparisons. The hybrid matches M15's observed time reach at weak and mid disorder. M15 reaches farther at strong disorder in its highest-throughput variant. The high-order cap of 208 leaves a severe sign problem. Individual orders can retain a stable sign even where their sum is unusable, in line with M15. The analytic hopping tail bound at t=8 is about 4.13e-19. At W=1 and t=1.5, the hybrid gives 0.9936399 against 0.9937157 in M15's independent Chebyshev check.

### B. Stopped dressed expansion

The Born regularization uses eta=8 and clean moments through degree 8. Largest tested lower endpoints for continuous Wt at R=0 under a symmetric absolute-error budget of 0.001, before physical clipping.

|W|Bare 2|Dispersive 2|Damped 2|Bare 4|Dispersive 4|Damped 4|
|---|---|---|---|---|---|---|
|1|0.468069|0.442245|0.394859|1.047002|1.012211|0.935369|
|2|0.468068|0.419454|0.343212|1.062658|0.979936|0.840808|
|4|0.468068|0.380980|0.273372|1.062656|0.911268|0.702692|
|8|0.468064|0.323320|0.193528|1.062656|0.802488|0.533424|
|16|0.468064|0.249120|0.119296|1.062656|0.652560|0.361216|

|W|R|t|Dispersive quartic estimate|Dispersive enclosure|M01|Bare enclosure|
|---|---|---|---|---|---|---|
|1|0|0.5|0.655244|[0.65522648, 0.65526121]|0.655258|[0.65523299, 0.65525470]|
|1|0|1|0.993056|[0.99213066, 0.99398070]|0.993096|[0.99233349, 0.99377837]|
|4|0|0.25|0.221362|[0.21972318, 0.22300102]|0.221346|[0.22066658, 0.22205548]|
|16|0|0.25|0.190141|[0E-8, 1.00000000]|0.185309|[0E-8, 1.00000000]|
|1|3|1|0.0047686|[0.00336670, 0.00617050]|0.00476872|[0.00358856, 0.00594863]|
|1|10|2|5.38485e-09|[0E-8, 1.00000000]|5.38519e-09|[0E-8, 1.00000000]|

The largest matched bare-quartic discrepancy from M05 at t≤0.5 is 3.662e-10. Dressed and M05 deterministic intervals intersect on every shared certified quartic cell.

**Verdict.** The quartic dressed Wt window drops from 1.012 at W=1 to 0.6526 at W=16, while the matched bare window is 1.063 at W=16. Including Born damping lowers the W=16 window further to 0.3612. This leaves the wave-one certificate frontier in place. The absolute unitary stopping bound retains counterterm words of lower physical length and grows faster even when the point agrees with the reference.

### C. Origin-conditioned TCL2

|W|m=1 / 4 max error t≤1|m=1 / 4 max error t≤2|m=1 / 4 end at .01|m=1 / 4 first t with min site < −1e−5|
|---|---|---|---|---|
|1|1.178e-05 / 3.319e-05|8.5e-05 / 5.448e-05|4 / 4|— / —|
|2|0.0006067 / 0.0002464|0.0008837 / 0.0008507|4 / 4|— / —|
|4|0.006288 / 0.00191|0.01185 / 0.006995|1 / 2|— / —|
|8|0.04307 / 0.009838|0.084 / 0.0639|0.25 / 1|— / —|
|16|0.1727 / 0.01449|0.2791 / 0.1415|0.25 / 0.25|2 / 2|

The open-lattice clean check has max error 1.641e-06. The unconditioned calculation agrees with M08 within 1.64e-06 through t=1 over both radii. Compare the finite-size changes at stronger disorder and later times.

|W|t|M01 R=0|m=1|m=2|m=4|m=8|m=4 size change|
|---|---|---|---|---|---|---|---|
|4|1|0.9375|0.9437|0.9403|0.9394|0.9391|4.561e-13|
|4|2|0.9558|0.9677|0.9635|0.9628|0.9625|1.109e-08|
|4|4|0.9743|0.9893|0.9872|0.9864|0.9861|3.609e-06|
|16|1|0.6349|0.8077|0.6764|0.6494|0.6456|1.006e-11|
|16|2|0.648|0.9271|0.8735|0.7896|0.7868|3.404e-05|
|16|4|0.6426|-1.683e+05|1.331e+06|-1.411e+06|-1.491e+06|2.876e+05|

**Verdict.** For W=4, the joint two-radius accuracy window ends at t=1 for plain TCL2 and t=2 for four bins. For W=16, the corresponding endpoints are 0.25 and 0.25. Keeping the origin label changes central escape while leaving the disorder at other sites unconditioned. At W=8, the four-bin error at t=1 is 0.009838 across the two radii, close to the 0.01 cutoff relative to the reference standard error 0.0007326 at R=0. Positivity and size diagnostics still degrade at strong disorder.

### D. Two-time SCBA and GKBA

|W|Max normalized time/contour SCBA diff t≤4|Max same-torus GKBA increment through t=4|KBE / GKBA max M01 error t≤1|KBE / GKBA last t within .01|
|---|---|---|---|---|
|1|1.315e-05|0.0003115|3.674e-05 / 6.009e-05|8 / 4|
|2|7.121e-06|0.003714|0.0002138 / 0.0001129|8 / 4|
|4|1.025e-06|0.02812|0.001517 / 0.002602|1 / 2|
|8|1.941e-05|0.06767|0.008656 / 0.02042|1 / 0.5|
|16|5.218e-05|0.07462|0.03497 / 0.03965|0.5 / 0.25|

The largest same-torus SCBA two-particle difference over all tested times is 0.39 before trace normalization and 0.000152 after. The raw time-grid local retarded amplitudes differ from M06 SCBA by at most 0.0008809 through t=4. Re-running M06's CPA with the small torus and test contour differs from its published CPA by at most 0.0002609 through t=4. The Newton solver's maximum difference from a direct causal discrete recursion is 3.331e-16. Its clean Bessel check is 1.051e-06. The maximum two-time Ward defect at the L=24 fine step is 0.3948. At W=1, R=10 and t=8, increasing the torus size from 24 to 32 changes the result by 0.2895 even though the same-torus contour check agrees.

|W|R|t|Time SCBA|M06 CPA|Time GKBA|M01|
|---|---|---|---|---|---|---|
|1|10|8|0.6589|0.6587|—|0.6584|
|4|0|2|0.9673|0.9675|0.9648|0.9558|
|4|3|4|0.591|0.5917|0.5629|0.5625|
|16|0|1|0.6699|0.6782|0.5953|0.6349|
|16|0|4|0.9357|0.9421|0.911|0.6426|
|16|3|8|0.272|0.2835|—|0.06333|

**Verdict.** Matching SCBA across the two formulations isolates errors of the effective model from numerical errors. The largest GKBA increment, 0.07462, occurs at W=16, R=0, t=1. Time-domain causality gives a residual-to-error argument for the same medium, while its growth factor leaves the wave-one conclusion unchanged on the tested intermediate times. At W=4, R=3 and t=4, GKBA's discrepancy from M01 is 0.0003933 versus 0.02851 for KBE. Here the closure partially compensates for SCBA's scalar-model bias.

### Production-reference discrepancy by regime

Each cell gives the maximum absolute discrepancy (number of matched cells). Unstable raw estimates are included. Absolute agreement can conceal poor relative accuracy when escape is very small.

|Variant|W regime|Short|Intermediate|Long|
|---|---|---|---|---|
|A_exact_low_hops|weak|4.25e-05 (3)|2.447e+20 (3)|—|
|A_exact_low_hops|mid|0.0004415 (3)|4.439e+19 (3)|—|
|A_exact_low_hops|strong|0.0006181 (3)|1.946e+15 (3)|—|
|B_dressed2|weak|0.0004821 (18)|73.26 (6)|—|
|B_dressed2|mid|0.007517 (9)|388 (3)|—|
|B_dressed2|strong|0.2596 (18)|8.595e+05 (6)|—|
|B_dressed4|weak|0.0001637 (18)|84.84 (6)|—|
|B_dressed4|mid|0.002103 (9)|625 (3)|—|
|B_dressed4|strong|0.4658 (18)|5.24e+06 (6)|—|
|B_damped4|weak|0.0001293 (18)|82.34 (6)|—|
|B_damped4|mid|0.002061 (9)|463.1 (3)|—|
|B_damped4|strong|0.4394 (18)|2090 (6)|—|
|C_TCL2_m1|weak|0.0006067 (12)|0.004619 (8)|—|
|C_TCL2_m1|mid|0.006288 (6)|0.03373 (4)|—|
|C_TCL2_m1|strong|0.1727 (12)|1.683e+05 (8)|—|
|C_TCL2_m4|weak|0.0002464 (12)|0.004699 (8)|—|
|C_TCL2_m4|mid|0.00191 (6)|0.03304 (4)|—|
|C_TCL2_m4|strong|0.01449 (12)|4.323e+06 (8)|—|
|D_SCBA_kbe|weak|0.0002138 (18)|0.008742 (18)|—|
|D_SCBA_kbe|mid|0.001517 (9)|0.0566 (9)|—|
|D_SCBA_kbe|strong|0.03502 (18)|0.4965 (18)|—|
|D_SCBA_kbe_trace_normalized|weak|0.0002138 (18)|0.00874 (18)|—|
|D_SCBA_kbe_trace_normalized|mid|0.001517 (9)|0.05655 (9)|—|
|D_SCBA_kbe_trace_normalized|strong|0.03497 (18)|0.2965 (18)|—|
|D_SCBA_gkba|weak|0.0001129 (18)|0.001487 (12)|—|
|D_SCBA_gkba|mid|0.002602 (9)|0.01342 (6)|—|
|D_SCBA_gkba|strong|0.03965 (18)|0.2684 (12)|—|

The auxiliary A times without an M01 row contribute to indicator crossings only. Medium numerical windows in C and D end at their largest computed finite times. There are no long-time or infinite-time predictions in this run.

## 5. Complexity

- A used 54.53 s for the shared sweep through order 208. At W=1, scaling the same allocation to a 0.01 indicator gives 1.003e+05 s at t=2 and 1.886e+19 s at t=4. This projection keeps the measured variance per trial and excludes gains from new controls.
- B took a median 1.886 ms per evaluated cell after loading the immutable M04 coefficients. The cost of the original coefficient enumeration sits upstream.
- C took 2.054 s at L=9, 4.308 s at L=13, 6.949 s at L=17 for the four-bin W=4 run to t=4 at a common step. Doubling lattice side and time horizon at fixed step gives an upper-cost scaling factor of order 128 for the dense operations.
- D took 24.35 s for KBE at W=4, L=24, to t=8 with step 1/32. GKBA took 6.886 s to t=4. The raw trace defects in the reporting runs were at most 0.3948 and 2.853e-14. The Volterra residual multiplier at W=16 and t=4 is about 7.344e+14 and at t=8 about 5.782e+30.

**A.** An order-\(h\) trial generates and sums the residence fractions in \(O(h)\) plus the phase products for each distinct \(Wt\) in \(O(h)\). The touched-site table uses \(O(h^2)\) memory. Reaching a given truncation tail requires \(h\) to grow linearly in \(t\) plus the precision margin. Sampling precision depends on the signed cancellation of the order weights, with cost proportional to the inverse square of target error at fixed variance.

**B.** Once the exact M04 coefficient data exist, evaluation is linear in the stored hopping degree for each retained disorder and counterterm pair. Stopping-word enumeration grows exponentially with requested weighted order in this implementation. The uniform variance and factorial norm set the scale in \(Wt\), and the kinetic expansion requires more hopping orders as dressed \(t\) grows. The degree of the first nonzero escape term grows with the box radius.

**C.** With \(N=L^2\) sites and \(S\) lag substeps, computing the lag propagators and loss products uses dense matrix operations. The work per bin is bounded by \(O(N^3 S+N^2 S^2)\), and peak working memory is \(O(N^2S)\). Reflections and the pairing of bins reduce constants. The expansion suffers increasing conditioning demands in \(Wt\) and has no guarantee of converging to the exact channel as \(m\) grows with this one-site label.

**D.** For \(N=L^2\) momenta and \(S\) time nodes, the momentum-block double-time FFT solve uses \(O(NS^2\log S)\) after bubble setup. Dense bubble setup and the GKBA history are \(O(N^2S^2)\) upper bounds before momentum and energy grouping. Only one two-time momentum block is held at once. Box sums for more radii cost a Fourier weighting of the same block solution. For leading trapezoid error of order \(\Delta t^2\), halving the desired discretization error gives a \(\sqrt{2}\) increase in time-node count at fixed physical time. No finer discretization removes the approximation bias.

## 6. Trustable regime

- **A, numerical indicators.** The hybrid's last tested contiguous times with a 0.01 normal indicator are t=1.5 at W=1, t=1.25 at W=4, t=1 at W=16. The ideal-sampling Hoeffding windows in the table are more conservative.
- **B, rigorous.** The dressed R=0 quadratic Wt window at absolute error 0.001 spans 0.2491 to 0.4422 over the tested disorder strengths. Its quartic counterpart spans 0.6526 to 1.012. The CSV gives the full intervals and box-specific tests.
- **C, empirical.** With four bins and the 0.01 criterion across both radii the endpoints are 4 at W=1, 4 at W=2, 2 at W=4, 1 at W=8, 0.25 at W=16 on the tested grid.
- **D, empirical.** With SCBA KBE and the 0.01 criterion across all radii the endpoints are 8 at W=1, 8 at W=2, 1 at W=4, 1 at W=8, 0.5 at W=16. The contour agreement concerns the approximation and supplies no independent scalar Anderson error certificate.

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
