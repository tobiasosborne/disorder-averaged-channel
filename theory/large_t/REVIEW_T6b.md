# Fourth supplemental referee report, part b

| Item | Node | Verdict | Statement change? |
|---|---|---|---|
| TN1 | `tn-grid` | CORRECT | No |
| TN2 | `tn-certificate` | CORRECT | No |
| TN3 | `tn-dilation` | CORRECT | No |
| TN3 | `tn-graded` | CORRECT AFTER REPAIR | No |
| TN3 | `tn-certificate` | CORRECT | No |
| TN3 | `tn-bases` | CORRECT AFTER REPAIR | Yes, specify the vacuum case in (a) |
| TN3 | `tn-grid` | CORRECT | No |
| TN3 | `tn-cut` | CORRECT | No |
| TN3 | `tn-schmidt` | CORRECT | No |
| TN3 | `tn-time` | CORRECT | No |
| TN3 | `tn-endpoints` | CORRECT | No |
| TN4 | `tn-bases` | CORRECT (remark true for the bounded register) | No |
| TN4 | `tn-grid` | CORRECT (remark true) | No |
| TN5 | `tn-graded` | CORRECT | No |
| TN5 | `tn-bases` | CORRECT | No |
| SP1 | `sp-stationary` | CORRECT | No |
| SP2 | `sp-stationary` | CORRECT | No |
| SP3 | `sp-stationary` | CORRECT AFTER REPAIR (i). CORRECT (ii), (iii). In (iv), the equivalence holds on connected patches and the singleton claim is FALSE at \(N=1\). | Yes, give the connected-patch hypothesis in (f) |
| SP4 | `sp-gaussian` | CORRECT | No |
| SP4 | `sp-stationary` | CORRECT AFTER REPAIR | Yes, same change to (f) as in SP3 |
| SP4 | `sp-cubic` | CORRECT AFTER REPAIR | No |
| SP4 | `sp-words` | CORRECT AFTER REPAIR | Yes, specify the sign of the quadratic cost in (b), (d) |
| SP4 | `sp-expansion` | CORRECT | No |
| SP4 | `sp-frame` | CORRECT | No |
| SP4 | `sp-rare` | CORRECT | No |
| SP4 | `sp-annealed` | CORRECT | No |
| SP4 | `sp-gap` | CORRECT | No |
| SP4 | `sp-numerics` | CORRECT (parameter reading) | No |
| SP4 | `sp-open` | CORRECT (transcription of open items) | No |
| SP5 | `sp-cubic` | CORRECT | No |

## TN1. The grid telescope

REPORT43 §7 step 3 and REVIEW43 §4 give the telescope on the normalized site laws. The one-coordinate bound is uniform in the other real coordinates, including when those coordinates already have grid laws. With \(u=\varepsilon/(16N)\), one has \(\exp(-V_*^2/2)=u\), \(m_g\Delta_v\ge V_*\) and \(2u/(1-u)\le 32u/15\). Thus the error at the end of the telescope is at most
\[
 2N(a_{\rm al}+2u)\le 2Nu(32/15+2)=31\varepsilon/60<\varepsilon .
\]
This covers \(N\ge1\) and \(0<\varepsilon\le1\), including \(u=1/16\). The intermediate \(31/60\) is correct.

## TN2. Absolute mass and the radial integrals

The estimate in REPORT43 §3 steps 1–2 and REVIEW43 §3 applies to the purely odd mark in `tn-graded` (1). That mark is a monomial of coefficient norm one, including for the return \(x=o\). The real energies and all commuting hopping terms supply phases of modulus one on the boson contour. At each site, if \(q=r_+-r_-\) and \(n=\bar\psi_+\psi_+-\bar\psi_-\psi_-\), the Gaussian factor has coefficient norm at most
\[
 \exp\{\sigma^2(-q^2/2+2|q|+2)\}\le e^{4\sigma^2}.
\]
The remaining on-site odd factors cost at most \(e^{2(K+b)}\) per site. The four directed odd hopping factors cost at most \(e^{4J}\) per edge. Each angular measure has mass one and each radial damping integral is **exactly** \(b^{-1}\), bounded above by \(\max(1,b^{-1})\). The measure has no extra power of \(r\), since \(d^2\phi/\pi=dr\,d\theta/(2\pi)\) for \(r=|\phi|^2\). The factor in \(C\) is therefore valid. The same envelope on \(r>\mathsf B\) contributes \(b^{-1}e^{-b\mathsf B}\) for the constrained coordinate. A union bound over the \(2N\) coordinates gives \(2NCe^{-b\mathsf B}=\delta/4\). Berezin extraction is a coefficient functional of norm one in the chosen norm.

For precision, the sentence about radial integration can read as follows.

> In polar coordinates \(d^2\phi/\pi=dr\,d\theta/(2\pi)\) with \(r=|\phi|^2\). Each angular integral has mass one and each radial integral of \(e^{-br}\) equals \(b^{-1}\le\max(1,b^{-1})\). The commuting energy and hopping factors have modulus one, and the mark from `tn-graded` (1) is purely odd. The envelope just obtained therefore bounds the integral of the coefficient norm by \(C\).

## TN3. The other supplied derivations

**`tn-dilation`.** Step 3 has the ket phase \(e^{-i\sigma l_yv_y}\) and conjugate bra phase \(e^{i\sigma l'_yv_y}\). The site average is \(\exp[-\sigma^2(l_y-l'_y)^2/2]\) by the standard-normal characteristic function. Independence gives the product. The phases and the site tensor agree with REPORT43 §2 step 3 and REVIEW43 §1.

**`tn-graded`.** The marked determinant division of step 2 agrees with REPORT43 §2 step 5 and REVIEW43 §2 steps 1–2. In particular \(K_+=i(H-z)\) and \(K_-=-i(H-\overline{z'})\), so the inverse factors are \(-iG(z)\) and \(+i\overline{G(z')}\) in the two ordered marks. In step 5 the squared projected resolvent norm is the sum of \(|G_{xo}|^2\) over \(x\in I\). The Plancherel convention in `a-slab` (a) uses the width \(b/\sigma\) in \(\sigma\)-units. Under the physical energy change the multiplier is \(b/\pi\), and the physical time law is \(2b e^{-2bt}dt\). Either integrating the complementary projection or subtracting from the total mass one gives the retention \(1-\mathcal A_R(2b)\). In step 8 dropping \(e^{-|u|}\) gives \(\tfrac12\sqrt{2\pi/\lambda}\), as in REVIEW43 §2 step 4. The other part of this row, the phrase “for \(v\ne E/\sigma\)”, uses an exceptional set that varies with the limiting parameter and can be false at \(v=0\) when \(E\ne0\).

**Replacement for the last sentence of step 8.**

> At fixed \(E\in\mathbb R\) and \(b>0\), for each fixed \(v\ne0\) one has \(|\sigma v-E|\to\infty\) as \(\sigma\to\infty\). The integrand \(\bigl((\sigma v-E)^2+b^2\bigr)^{-1}\) is bounded by \(b^{-2}\) and tends to zero for Gaussian-almost every \(v\). Dominated convergence gives the claimed vanishing expectation. The dependence of physical tests on the scaling is discussed in `f-obstructions` I(d).

**`tn-certificate`.** The square-completion row in step 1 follows from \(-q^2/2+2|q|=2-(|q|-2)^2/2\). On the radius box the real link phase has modulus at most \(2J\sqrt{r_i r_j}\le2J\mathsf B\). With \(n=m+1\), the Taylor remainder is bounded by \((2J\mathsf B)^n/n!\le \exp(2eJ\mathsf B-n)=\gamma\), using \(n!\ge(n/e)^n\) and \(n\log(n/a)\ge n-a\) with \(a=2eJ\mathsf B\). Definition (1) gives \(p\gamma\le\delta/(8eC)\). Likewise (3) gives \(N\beta\le\delta/(16eC_{\mathsf B})\) with \(\beta=e^{eY-(k+1)}\). Both \(C,C_{\mathsf B}\ge1\), so \(p\gamma+N\beta<1\). This gives \(Cp\gamma e^{p\gamma}\le\delta/8\) and \(C_{\mathsf B}e^{p\gamma}N\beta e^{N\beta}\le\delta/16\), each below \(\delta/4\). These are the supplied constants of REPORT43 §3 steps 1–4 and REVIEW43 §3. The radial-factor row is TN2.

**`tn-bases`.** The Hermite generating function gives the Poisson coefficients squared, including the point mass at zero for \(s=0\). As the setting includes \(s=0\), the Chebyshev expression \(1-4/s^2\) in (a) and step 1 requires \(s>0\). In step 4, for unit vectors \(\psi,\varphi\) and a site projection \(Q\), the difference of the two squared projected norms is at most \(2\|\psi-\varphi\|\). For the omitted part of the cubature the integrand is in \([0,1]\), so its contribution is bounded by the omitted probability. These are the two charges of (2). In step 7 the annihilation identity gives \(\|a_yU_{\mathcal H}\Omega\|^2=\|D_y(t)\Omega\|^2\). The adjacent sentence about the creation operator needs the vacuum creation term. For the radial bound on the plane, \(p_u(y)\le P_{j-1}(u)\), and `z-threshold` (c) uses exactly \(R=j-1\), \(d=j\), with \(h=J/\sigma\). For finite patches the corresponding input is the finite-graph part of the same proof, as in REVIEW43 §5. The walk bound of `z-threshold` step 8 bounds any induced subgraph and `s-rate` (a), proof step 1 gives the spectral estimate before the volume limit. Finally (5) gives \(2Ne^{-V^2/2}=\alpha\), \(2\sigma TV/m_v\le\alpha\), and a clock tail \(\alpha\), as in REPORT43 §4 step 9 and REVIEW43 §4.

**Replacement for the first two sentences of (a).**

> The Hermite coefficients of \(g_s\) are \(e^{-s^2/2}(-is)^j/\sqrt{j!}\), with \(g_0=|0\rangle\). The number law is Poisson with mean and variance \(s^2\). For \(s>0\), at least the fraction \(1-4/s^2\) of the weight lies in \([s^2/2,3s^2/2]\) by Chebyshev. For \(s=0\), all the weight is at level zero.

**Replacement for the Chebyshev sentence in step 1.**

> For \(s>0\), Chebyshev at distance \(s^2/2\) from the mean bounds the probability outside \([s^2/2,3s^2/2]\) by \(4/s^2\). At \(s=0\) the law is the unit mass at zero.

**Replacement for the creation-operator sentence of step 7.**

> Multiplication by \(v_y\) commutes strongly with \(U_{\mathcal H}(t)\). Thus \(a_y^\dagger U_{\mathcal H}(t)\Omega=U_{\mathcal H}(t)a_y^\dagger\Omega+iU_{\mathcal H}(t)D_y(t)\Omega\), from \(a_y^\dagger=v_y-a_y\) and \(a_y\Omega=0\).

**Replacement for the strong-disorder deduction in step 7.**

> For \(\sigma/J\ge11.249903\) the site \(y\) lies outside \(B_{j-1}\), so on the plane \(\sup_u p_u(y)\le\sup_u P_{j-1}(u)\le\mathcal U\nu^{j/2}\) by `z-threshold` (c), with \(R=j-1\) and \(d=j\). On a finite induced patch use the same proof of the bound, with the finite-graph spectral estimate in `s-rate` (a) and the walk counts of `z-threshold` step 8, since walks of the patch are a subset of the plane walks. The same constants apply. Combining with \(p_u(y)\le1\) gives \(\sigma^2(\int_0^t\sqrt{p_u(y)}\,du)^2\le\sigma^2t^2\min(1,\mathcal U\nu^{j/2})\).

If this reference is added, include `s-rate` among the dependencies for the finite-patch argument.

**`tn-grid`.** For \(|k|\ge1\), \(|k|F-\sigma T\ge |k|V_*\), so the alias sum is bounded by \(2\sum_{k\ge1}u^{k^2}\le2u/(1-u)\), as needed in REPORT43 §7 step 2 and REVIEW43 §4. The final telescope is TN1. For the patch row \(L=\lceil3JT+10\rceil\) in the chosen units and \(n=L+1\), so \((JT)^n/n!\le\exp(eJT-n)\le e^{-11-(3-e)JT}<e^{-10}\). The state comparison is in the proof of `ft-costs` (c), step 3.1, and its half-plane input is independent of the field and the benchmark. Passing to probabilities costs at most twice the state distance. The strict decimal comparison follows by squaring and bounding \(e^{20}\) below by its positive Taylor sum. Both integer level columns reproduced in the source replay.

**`tn-cut`.** For the matching cut, the cross blocks of \(H-z\) are \(-J\Xi_L^*\Xi_R\) and \(-J\Xi_R^*\Xi_L\). The forced solution has \(\Xi_Ru_R=Jg_R w\) and \(w=\beta_L+J^2g_Lg_Rw\). The product order in (1) follows from this elimination and the mark uses the transpose because \(G_R^t=G_R\). The two energies use a single field for each half, while the disjoint halves are independent. This matches REPORT43 §5 steps 1–3 and REVIEW43 §5.

**`tn-schmidt`.** The difference of the generators is a symmetric hopping matrix supported on the endpoints of the cut edges, all with radius at least \(L\). The maximum row and column sums are bounded by \(4J\). In the Duhamel formula forced by the full state this costs at most \(4Jt\sqrt{\mathcal U\nu^{L/2}}\) in rms norm, by `z-threshold` (1), (c) at \(d=L\). The finite-patch extension uses the finite-graph argument just checked for `tn-bases`. Formula (6) of `tn-certificate` includes the total-degree cutoff used here. When the exterior is uncoupled the particle remains in the box and each exterior oscillator stays in the initial vacuum. The height-normalized amplitude measure on \([0,T]\) has mass \(1-e^{-bT}\le1\), and the omitted amplitude has norm at most \(e^{-bT}\) after multiplication by \(b\). These are the supplied steps 3–6 of the node, matching REPORT43 §5 steps 4–6 and REVIEW43 §5.

**`tn-time`.** On \([t,t+1/a]\) the Gaussian kernel has lower bound \(ae^{-1/2}/\sqrt{2\pi}\) and the clock factor has lower bound \(e^{-b(T+1/a)}\) on this interval of length \(1/a\). This proves the claimed \(c_*\), even at \(t=0\). In the beta reconstruction clause use the mean-value bound \(|\log(2Y)|\le4|Y-1/2|\) on \([1/4,3/4]\). The \(8J\) commutator bound of `tn-certificate` step 11 is valid for this diagonal observable because the field commutes with it, including on the plane. Cauchy–Schwarz with beta variance \(1/[4(2m+3)]\) gives \(16Jt_0/\sqrt{2m+3}\). Chebyshev at distance \(1/4\) gives \(4/(2m+3)\). In step 8, \(B_m^{-1}=(2m+1)\binom{2m}{m}\) and \(m+1\le m+j+1\le2m+1\). Summing the binomial coefficients gives the two asserted multipliers. The middle coefficient of \((1+x)^{2m}\) is largest, so \(4^m/(2m+1)\le\binom{2m}m\). All checks apply at \(m=0\) as well. These are the expansions of REPORT43 §6 steps 1 and 3 and REVIEW43 §6.

**`tn-endpoints`.** The three upper endpoints and the all-time ceiling of `z-finite-time` (b) and the fourteen upper endpoints of `ft-enclosure` (a) apply at the same ratio, on the full lattice, to initial time intervals with \(s=J|t|\). Integrating the step majorant gives \(U_1+\sum_{i=1}^{17}(U_{i+1}-U_i)e^{-as_i}\), since \(s_0=0\), \(a=\eta/J\) and the last ray has mass \(e^{-as_{17}}\). The one-step comparison of step 4 gives \(0.002902765+(1-0.002902765)e^{-4.25}<0.018\). The inequalities and all eight upward roundings were checked with rational exponential bounds from the endpoint tables, matching REPORT43 §8 and REVIEW43 §7.

## TN4. Two bounded registers in the circuit

**`tn-bases`.** REPORT43 §4 step 4 is correct when the tails are assigned bounded representative values, as in the clipped unit-vector version. Keep the claim in a remark with the following formulation.

> Let \(r(v)\) equal the midpoint on each retained bin of \([-V,V]\), and assign the two tails to the two outermost midpoints. The finite register has the induced bin masses and starts in the vector whose basis coefficients are their square roots. The one-particle potential on the product register is \(\sigma\sum_y n_y r_y\). It is diagonal and its value at a particle position \(y\) is \(\sigma r_y\), so its norm is at most \(\sigma V\). The particle propagator decomposes over the register labels and its projected probabilities average with their product weights. Pulling it back to the original Gaussian space via \(v\mapsto r(v)\) bounds the state error in (c) by \(\sigma TV/m_v+2\sqrt{2Ne^{-V^2/2}}\). This may replace \(D_H\) of `tn-certificate` (6) as a state charge, doubled when used as a probability charge. For the clipped register the scalar charge (2) follows by bounding the absolute probability difference on the bad cube complement by one. In the product-formula probability term of `tn-certificate` (7), the four hopping–potential commutator norms sum to at most \(8J\sigma V\).

The probability of the bad complement is counted once in this scalar comparison, also when the discarded law of part (c) is treated as a subprobability. The clipped version is a normalized register.

**`tn-grid`.** REPORT43 §7 step 3 is correct as a scalar-error statement. The finite register realizes the exact dynamics of the grid Hamiltonian before any product formula. Each basis sector fixes the site values \(j\Delta_v\), and the same projector acts on the particle in all sectors. The register phase is diagonal. The norms in the proof of `tn-certificate` (7) only use boundedness on the one-particle sector, and the finite row estimate (4) applies.

**Replacement for the remark on the circuit and clock.**

> For a box \(B_L\) as in `tn-certificate` (d), use the grid of (a) up to horizon \(T\). Give each site a register with value \(j\Delta_v\) at level \(j\), \(|j|\le m_g\), initialized with the square roots of the normalized grid weights. The exact register evolution gives \(P^\Lambda_{\rm grid}(t)\) after tracing the site registers. Its scalar error against the true patch probability is at most \(\varepsilon\). The one-particle diagonal potential has norm at most \(\sigma m_g\Delta_v\), hence its four commutators with the hopping layers are bounded in sum by \(8J\sigma m_g\Delta_v\). By the product formula and the row residual estimate of `tn-certificate` (b), (d), the absolute probability error against the plane for \(0\le t\le T\) is bounded by
> \[
> 4\sqrt2\frac{(JT)^{L+1}}{(L+1)!}
> +\varepsilon+\frac{T^2}{n_t}\bigl(12J^2+8J\sigma m_g\Delta_v\bigr)
> +D_{\rm row}+a_{\rm ar}.
> \]
> For the comparison with the true patch alone, omit the first term. For the Abel average at physical clock rate \(\eta=2b\), choose \(T=\eta^{-1}\log(1/\alpha)\), \(0<\alpha<1\), and build the grid at that horizon. Integrate the pointwise error with the clock on \([0,T]\) and charge at most \(\alpha=e^{-\eta T}\) for the omitted tail. Exact clock masses in cells of width \(u\) incur the additional time quadrature error at most \(8Ju\), as in `tn-certificate` (d).

## TN5. Limit direction and zero-based number cutoff

**`tn-graded` (d).** With \(\lambda=\sigma^2t^2\), the fixed smooth test of `f-obstructions` I(b), with its displayed exponential test admitted by the same direct calculation, gives (3). The subtracted term is nonnegative and at most \(\sqrt{\pi/(2\lambda)}\), so multiplying (3) by \(\sqrt{\lambda/(2\pi)}\) gives a lower bound \(\sqrt{\lambda/(2\pi)}-1/2\to+\infty\). The limit direction agrees with REPORT43 §2 step 8 and REVIEW43 §2 step 4. It concerns a fixed test.

**`tn-bases` Reading (ii).** For \(s>0\) write \(X\sim\mathrm{Pois}(s^2)\). The lowest \(d\) Hermite levels are \(0,\ldots,d-1\), so if \(1\le d\le s^2/2\) then \(\{X<d\}\subseteq\{|X-s^2|\ge s^2/2\}\). Chebyshev gives \(\Pr(X<d)\le4/s^2\), confirming the quantification supplied for REPORT43 §4 step 3 and REVIEW43 §4. Equality in the cutoff condition poses no problem. For small \(s\) the bound can be vacuous.

## SP1. Deformation through an arbitrary nonzero critical point

The wider wording of `sp-stationary` (d) is correct. REPORT45 §3 C provides the action and REVIEW45 §3 step 4 gives the compact deformation for the §4 roots. The proof uses no property of those roots beyond \(c\ne0\) and holomorphic stationarity. In the even space \(\mathbb C^{4N}\) choose a smooth path \(\xi\) in the complement of zero from a nonzero point of the original cycle to \(c\). Its compact image has positive distance from zero. Choose a smooth bump \(\chi\) supported in a ball smaller than that distance and equal to one near zero. The real time-dependent vector field \(X_s(w)=\chi(w-\xi(s))\,\xi'(s)\) is compactly supported away from zero and its flow sends \(\xi(0)\) to \(c\), by uniqueness of the ODE. Both the origin and the tails of the cycle are fixed. The holomorphic coefficient forms after Berezin extraction are entire and closed, so Stokes on the swept truncated cycle proves invariance coefficient by coefficient. Absolute convergence on the modified compact portion follows by smoothness, and the tails are the original damped tails. Vanishing of the ambient derivative at \(c\) implies vanishing on the image tangent. The proof neither uses the root witness nor asserts its relevance to any steepest-descent representation.

The Scope remark can state the range directly.

> The compact-deformation argument in (d) applies to any nonzero holomorphic critical point. The roots in \texttt{sp-cubic} furnish examples at their certified positive heights.

## SP2. Normalized energy mass and Goldstone modes

**Part (a).** The bound at the end of REPORT45 §3 C step 1 follows from REVIEW45 §3 step 1. For every sample and the exterior coordinate projection \(Q\), the equal-energy norm on the energy side is \(\|QG(E+i\gamma)o\|^2\). By the identity in `a-slab` (a), written at physical height \(\gamma\), its integrated mass after multiplication by \(\gamma/\pi\) equals \(2\gamma\int_0^\infty e^{-2\gamma t}\|QU_to\|^2dt\). It is bounded by one because the propagator is unitary, the projection is contractive, and the clock has mass one. Taking the disorder expectation is legitimate by nonnegativity. The fields are evaluated before the energy integral, exactly as in the node.

**Part (b).** For \(z,z'\) of positive imaginary part the real-part Hessian on the original cycle is positive definite, with blocks \(2\Im z\,I_{2N}\) and \(2\Im z'\,I_{2N}\). The quartic supplies no Hessian at zero. At \(z=z'=E+i\gamma\) both complex quadratic coefficients at each clean energy \(e\) are nonzero, \(\gamma\mp i(E-e)\), as in REVIEW45 §3 step 2. The branch phase action sends each primal to its phase multiple and its dual to the inverse phase multiple. It fixes zero, so every corresponding orbit tangent there is zero. This proves the report's statement that there is no nonzero phase-generated Goldstone direction at the origin.

## SP3. The four items in the stationary remark

**(i) CPA closure correct, with a historical attribution repair.** REPORT45 §3 C step 3 and REVIEW45 §3 step 4 identify the common-medium condition. For \(G_\Sigma=(z-H_0-\Sigma I)^{-1}\) let \(g=\langle o,G_\Sigma o\rangle\). Reintroduce a single site contrast \(d=V-\Sigma\). The resolvent identity for \(d|o\rangle\langle o|\) gives the scalar one-site \(T\)-matrix \(d/(1-dg)\). Requiring the averaged correction to vanish yields the quoted condition. The square lattice and this action have fixed coordination and fixed field multiplicities. The comparison in NORTH_STAR §2 gives the historical pair \(0.53,0.133\). The M06 comparison row with \(W=8,\ R=10,\ Jt=64\) gives \(0.52546124290645\) against the reference \(0.137763652949\). The archived M01 reference file has a 1,024-draw estimate \(0.132492814362\) at the same parameters. Attribute the figures to their respective records. The uniform width \(W=8\) has standard deviation \(8/\sqrt{12}\) in \(J\)-units, which rounds to the Gaussian benchmark value.

**(ii) Correct.** If the torus has side lengths \(L_1,L_2\), the Fourier characters \(x\mapsto e^{2\pi i(m_1 x_1/L_1+m_2 x_2/L_2)}/\sqrt{L_1L_2}\) are constant-intensity clean eigenvectors. They include the aligned ray and, when both lengths are even, the checkerboard ray. On the open square the products of Dirichlet sines form a clean eigenbasis. The sentence is true as an example and does not require the absence of all constant-intensity rays on every open square.

**(iii) Correct.** The quadratic truncation at the origin drops the quartic term containing \(\sigma^2\). Its marked covariance is the clean resolvent pair by (c). The projected population is then fixed by the clean Hamiltonian and the given clock, without a fitted transport rate.

**(iv) Equivalence correct with connectedness for the density. A fixed intensity has zero mass if \(N\ge2\).** By `f-density` (a), (b), on a connected finite patch the expected eigenray counting measure has density \(w(l)\) in dropped coordinates. Its integral of \(l_o\sum_{x\notin B_R}l_x\) equals the expectation of the stated eigenray sum. The density has mass \(N\) and the escape weight is bounded. In dimension \(N-1\ge1\) a singleton therefore has zero mass under both measures. At \(N=1\) the counting measure is a unit atom at \(l_o=1\), so the unqualified singleton sentence about the counting measure fails. Also (f) cites the density and stationary results for connected patches, while the node's general setting permits a finite patch without a connectedness hypothesis. Two isolated sites, where the diagonal Hamiltonian has simple coordinate eigenrays almost surely and the expected counting measure is atomic at the two simplex vertices, give a counterexample. The density claim in the accepted statement (f) is false as written for general finite patches.

**Replacement for the remark.**

> (i) In the \((z-H)^{-1}\) convention, let \(g=\langle o|(z-H_0-\Sigma I)^{-1}|o\rangle\) be the diagonal resolvent of a common effective medium. A single contrast \(V-\Sigma\) has scalar \(T\)-matrix \((V-\Sigma)/(1-(V-\Sigma)g)\). Setting its expectation to zero gives the CPA closure. The lattice coordination and the number of fields in (1) are fixed. For historical comparison, the M06 row at \(W=8\), \(R=10\) and \(Jt=64\) reports a CPA/ladder estimate of approximately \(0.52546\) and a sampled reference of \(0.13776\pm0.00297\) (one standard error). The archived M01 reference gives \(0.13249\) at the same parameters from \(1{,}024\) draws. The disorder in both comparisons is uniform, with standard deviation \(8/\sqrt{12}\) in \(J\)-units.
>
> (ii) The Fourier rays of the periodic square lattice have constant intensity. The aligned ray is one of them, as is the checkerboard ray when both periods are even. An open square has a clean eigenbasis of products of Dirichlet sines.
>
> (iii) The bare quadratic marked integral in (c) is determined by the clean Hamiltonian and the prescribed resolvent arguments. It has no adjustable transport rate.
>
> (iv) On a connected finite patch the same-level escape plateau in (f) also equals \(\mathbb E\sum_j |u_j(o)|^2\sum_{x\in\Lambda\setminus B_R}|u_j(x)|^2\), where the expectation is over the real Gaussian potential and the \(u_j\) form a normalized sample eigenbasis. If \(N\ge2\), a single chosen full-support intensity has zero mass under the expected counting measure and under the measure weighted by the escape mark. For \(N=1\) the expected counting measure is a unit atom at the sole intensity.

**Statement repair in (f).** Replace its first sentence, together with the introduction to (3), by the following. Keep the equations (3) and subsequent clauses.

> For this part let \(\Lambda\) be connected. On the matched full-support manifold (\(|u|^2=|u'|^2\) with full support), the phase \(u'^{*}H_0u'-u^*H_0u\) is stationary if and only if there are a real diagonal multiplier \(V\), defined modulo a scalar, and real numbers \(e_i,e_j\) satisfying (3).

Then replace the last two sentences of (f) by the following.

> In unit intensities \(l\), the same-level escape plateau on this connected patch is \(\int_\Delta l_o\bigl(\sum_{x\in\Lambda\setminus B_R}l_x\bigr)w(l)\,dl\), where \(w\) is the exact expected eigenray counting density of `f-density` (1). Off-diagonal spectral marks still enter at finite width.

The first line of its proof may read “On the matched full-support projective manifold of this connected patch, the reduced phase is the restriction of \(\Phi=u'^*H_0u'-u^*H_0u\).” The subsequent local Gaussian tilt uses the smooth compact interior cutoff of `f-stationary` (h). Both that node and `f-density` have the connected-patch hypothesis.

## SP4. The supplied derivations

**`sp-gaussian`.** In step 1 the one-site clean amplitude at \(j\) in \(J\)-time is \(i^j\mathcal B_j(2u)\). Its squared modulus is the same at \(-j\), and the two-dimensional evolution is a product. For retention in the product of the two intervals \([-10,10]\) the sum factors into the square in (1), as in REPORT45 §4.1 and REVIEW45 §5 step 1. In step 3 the first three horizons and ceilings in `z-finite-time` (b), and the fourteen in `ft-enclosure` (a), agree with the node and bound the whole initial intervals. Summation of the exact clock masses gives the displayed difference sum, with \(U_{18}=1\), and the positive increments permit the positive-series upper bound for the exponentials. The rational comparison and the decimal subtraction \(0.00051440157553\) were reproduced. The tail inequality \(e^{-20}\le(\sum_{j=0}^{99}20^j/j!)^{-1}\) occurs in both the author's `scratch45/clean_check.py` and the referee's `review45_scratch/exact_checks.py`. The unambiguous wording in step 2.1 is “Both exact-arithmetic scripts bound the positive omitted tail by \(e^{-20}\le(\sum_{j=0}^{99}20^j/j!)^{-1}\).” The square formula and enclosure are correct as written.

**`sp-stationary`.** The coefficientwise Fubini merge in step 1 uses the positive dampings in both fields and a Gaussian bound in the potentials before integrating them. The real-part expression in step 2.2 uses \(\widetilde p=\bar p,\ \widetilde q=\bar q\) and real quadratic forms of \(H_0\). The widths scale quadratically in the real rescaling factor and the density term quartically, giving (2). The normalization and widened range in (a), (d) are checked in SP2 and SP1. The \(3(N-1)\) dimension in (f) comes from \(N-1\) intensities and \(N-1\) phase coordinates on each branch after the two global phase quotients. The identical simple branch and its balanced normal signature follow from `f-stationary` (b)–(d), so \(3(N-1)-(N-1)=2(N-1)\) and the two signs have \(N-1\) directions each. Remarks about the density and the use of these earlier results in the supplied (f) passage require the connected scope of SP3. No change to the phase quotients or their count is needed.

**`sp-cubic`.** The supplied multiplication of the two field factors gives \(D_x=-iw_x^2/\sigma^2\), then \(-i\sigma^2D_x=-w_x^2\). The reference in step 1 to body equation “(2)” of `sp-stationary` is incorrect, since (2) there is the radial derivative. Replace that sentence by the following.

> With \(b=-z\) the holomorphic body equations in step 2.1 of `sp-stationary`, evaluated at this substitution with \(H_0=-A\), reduce on the retarded branch to \((bI-A)w-w^3=0\), and the action there is \(\mathbb S_\ast=\sum_xw_x^4/(2\sigma^2)\). Indeed the quadratic contributes \(\sum_xw_x^4/\sigma^2\) by the body equation, and the quartic contributes \(-\sum_xw_x^4/(2\sigma^2)\).

The supplied contraction estimates in steps 3.1–3.2 follow by testing a maximal coordinate and using \(6-4=2\), then by bounding the coordinatewise derivative of the nonlinear remainder by \(6\|c\|_\infty\varrho+3\varrho^2\le18\varrho+3\varrho^2\). The transverse exterior block in step 4.2 has row margin at least \(8-0.25-4=3.75\). In step 5 the exterior numerical-range margin at \(\Re\lambda\le-7\) is \(2.75\). The resolvent difference bound in the Schur equation is \(4/(2.75)^2<1\), so only \(z\) can be an eigenvalue there. As \(\bar z\ne z\) at positive height and \(\Re\bar z=-8\), the advanced block is invertible. This follows as in REPORT45 §3 D and REVIEW45 §4 steps 1–6. On the clean plane the Fourier symbol \(-2J(\cos k_1+\cos k_2)\) has minimum \(-4J\), the bottom used for the clean-band comparison. The finite open square has a higher clean bottom. The sign reading is checked in SP5.

**`sp-words`.** The ordered pair sum is the product of the ket series and the conjugate bra series followed by expectation. Absolute convergence for all landings follows from \(\sum_{n,n'\ge0}(4Jt)^{n+n'}/(n!n'!)=e^{8Jt}\). The disintegration applicable here is `e-cone` (a), (b), with one simplex factor for each set of visits. Assigning all of both times to the launch attains zero cost in (b). The node calls the exponent itself positive semidefinite in (b), and uses “exponent” again in (d) and the supplied justification of step 3.2. The literal exponent in (1) is nonpositive. For instance, for two identical one-hop words, assigning all the ket time at the launch and all the bra time at the landing gives exponent \(-\sigma^2t^2<0\), while it is zero for a matched pair. The minima under discussion and the positive Hessians concern the cost in the negative exponential. This is the sign used in the arguments of REPORT45 §3 B and REVIEW45 §2.

**Replacement for the beginning of (b), through the sentence on exclusive sites.**

> The Gaussian cost \(\sigma^2\|l-l'\|^2/2\) in (1) is a positive semidefinite quadratic form in the interval lengths. Its minimizers over the product of the two closed simplices are exactly the matched profiles \(l=l'\), where the cost is zero. A matched profile assigns zero dwell time to every site exclusive to one word.

**Replacement for the first two sentences of (d).**

> For the same words let \(e_1,\ldots,e_n\) be the differences of the ordered hop epochs, with \(e_0=e_{n+1}=0\). The interval differences are \(e_{j+1}-e_j\), and the Gaussian cost in (1) is \((\sigma^2/2)\sum_{j=0}^n(e_{j+1}-e_j)^2\). Its Hessian in the \(n\) difference coordinates, divided by \(\sigma^2\), has diagonal \(2\) and adjacent entries \(-1\).

In step 3.2 replace the justification with the following.

> In dropped coordinates \(u_0,\ldots,u_{n-1}\) on the zero-sum hyperplane one has \(u_n=-\sum_{j=0}^{n-1}u_j\), so the Gaussian cost uses the quadratic metric \(I+\mathbf1\mathbf1^\top\). This matrix has eigenvalues \(1\) on the orthogonal complement of \(\mathbf1\) and \(n+1\) along \(\mathbf1\), giving determinant \(n+1\).

In step 3.3 the supplied rescaling \(u=Z/(\sigma t)\) gives (2). The hopping weight and time change supply \(J^{2n}t^{2n}\), the normal Gaussian mass in dropped coordinates is \((2\pi)^{n/2}/[(\sigma t)^n\sqrt{n+1}]\), and the shared simplex supplies the mean of \((1-s(Z)/(\sigma t))_+^n/n!\) under the normalized Gaussian. Dividing by the time-ordered product of independent one-hop leading rates gives \(2^{n/2}/\sqrt{n+1}\) in this sector. The comparison remark should specify the sector as follows.

> For an identical self-avoiding \(n\)-hop pair, the ratio of \(C_n\) to the time-ordered independent one-hop product \(\pi^{n/2}(J^2t/\sigma)^n/n!\) is \(2^{n/2}/\sqrt{n+1}\).

**`sp-expansion`.** The matrix units are orthogonal in Hilbert–Schmidt norm. On each, the linear site difference has variance at most two and acts on first chaos with squared norm at most six by rotating that difference to the first Gaussian coordinate, which has fourth moment three. Two insertions and two clean resolvents therefore cost \(\sqrt2\sqrt6\,\sigma^2/\eta^2\). For the bond check of REPORT45 §4.5, the independent potential difference has variance \(2\sigma^2\), and \(2J^2/(K+\Delta^2)=2J^2/K-2J^2\Delta^2/K^2+2J^2\Delta^4/[K^2(K+\Delta^2)]\). Its expectation gives the two stated terms. The fourth-power threshold uses \(12\sqrt{441}/0.01=25200\). This agrees with REVIEW45 §6 steps 1–4.

**`sp-frame`.** In step 1 direct differentiation of the coherent phase gives \(-i\sigma l\) times the phase. The maximum of \((l-s)^2\) on \(0\le l\le t\) is the larger of \(s^2,(t-s)^2\), equal to the printed form for real \(s\) since \(t\ge0\). A Poisson law with mean \(\lambda\le1\) can be coupled to one with mean one by adding an independent Poisson variable of mean \(1-\lambda\), proving tail monotonicity. At mean one, the tail from six is bounded by \(e^{-1}(1/6!)/(1-1/7)<10^{-3}\). In step 2 the variation of the Hamiltonian is bounded rank one, so Duhamel gives \(-i\sigma U_tK_x(t)\) on the launch. The cross term vanishes in the square completion since \(\mathbb E\langle o,(K_x-\mu_x)o\rangle=0\), and \(K_x^2\le tK_x\) gives the variance bound. In step 3, \(0\le K_x\le tI\) implies \(\|K_x-t/2\|\le t/2\). For \(0\le t\le T\), \(0\le K_x(t)\le TI\) gives the same estimate with fixed centre \(T/2\) and bound \(T/2\), so the squeeze applies on the whole clock interval. The remaining clock mass is exactly \(\delta\). These steps agree with REPORT45 §3 F and REVIEW45 §6 steps 5–7.

**`sp-rare`.** The squared norm of the half-space normal is \(\sum|u_x|^4\ge1/N\) by Cauchy–Schwarz for a unit vector. The offset is positive since \(b>4J\), and dividing the potential by \(\sigma\) gives the half-space probability \(\Phi_{\rm N}(-\sqrt{I_b}/\sigma)\). In step 3 the ground eigenray can be chosen strictly positive by the connectedness assumption. Then \(\operatorname{diag}V\,u=-\alpha u^3\), and the rescaling \(\sqrt{\alpha}u\) gives the printed cubic. These are the supplied expansions of REPORT45 §3 D step 5 and REVIEW45 §4 step 7.

**`sp-annealed`.** The realization-wise upper bound of `sp-escape` (1) is valid at \(d\ge1,\eta>0\) with \(R=d-1\), and averaging preserves \(A_{d-1}\le4e^{-2d\operatorname{arsinh}(\eta/(4J))}\). The logarithm has the asserted inequality since the averaged escape is positive. Positivity comes from the unique straight \(d\)-hop path to \((d,0)\), and \(q_d\le1\) is the integral of a projected probability under a normalized clock. The half-plane limit matches `a-abel-rate` (d), (e) at \(y=\eta/(2\sigma)\) and uses `a-slab` for the quantities at that width. The supplied lines match REPORT45 §3 G steps 1–2 and REVIEW45 §7 steps 1–3.

**`sp-gap`.** The off-zero variation bound in `p-gap-measure` (c) and the density in `p-moments` (a) give the norms used in the split of step 3 after scaling gaps by \(\sigma\). The local part changes variables \(g=\eta u\), giving a factor \(\eta^{3/2}\) and integral \(\int_{\mathbb R}|u|^{1/2}/(1+u^2)\,du=\sqrt2\pi\). The outer density costs at most \(m\eta^2/\delta^2\), and the missing constant tail costs at most \(2|c|\eta^2/\delta\) from \(\int_\delta^\infty g^{-2}\,dg=1/\delta\). In step 4.2 the fixed-index cuts in `f-cut` (b), display (2), cover all unordered pairs, with physical \(\|\rho_\sigma\|_\infty=M/\sigma\). Summing gives \(2\sum_{j<k}\mathbb E|b_{jk}/g_{jk}|\le(N-1)m^{3/4}M/\sigma\). The factor two in the sample Abel difference cancels the \(1/2\) in \(\eta^2/(\eta^2+g^2)\le\eta/(2|g|)\). The remaining \(1/2\) in the final bound is from the summed estimate. These steps match REPORT45 §3 G steps 3–4 and REVIEW45 §7 steps 4–6.

**`sp-numerics`.** The two producing scripts `scratch45/profile.py` and `scratch45/frame.py` fix \(\sigma/J=2.309\), with midpoint \(t/2\) in the former and the localized centre \(0.9217720862874706\,t\) in the latter. The deterministic Poisson-quantile table was checked with these parameters, using the survival probability on both sides of each reported count. This is a floating-point replay of a parameter reading, with no sample or new error certificate.

**`sp-open`.** Items (a)–(e) preserve the scope of the open claims in REPORT45 §§3, 5–6 and in REVIEW45 verdict rows 4 and 10 and §§4, 7. In particular the stationary branch and its mode counts in `sp-cubic` do not assign a contour weight, `sp-gap` is conditional at the benchmark, and `sp-expansion` provides a finite-order estimate with the stated \((\sigma/\eta)^2\) parameters. The inverse-rate question in `sp-annealed` stays open. The three suggestions and odds in (f) are those printed in REPORT45 §6.

## SP5. Sign of the cubic witness

REPORT45 §3 D, REVIEW45 §4 steps 1–3 and the node all set \(J=1\), \(z=-8+i\gamma\), \(b=-z\), with the cubic \((bI-A)w-w^3=0\) on \(B_{21}\). The saved witness has the four labels \(k=0,-100,-10,-1\). The generator uses \(b=8+ik/200\), and the exact checker multiplies \(\Im b=k/200\) by \(10^{10}\) in its integer residuals. Thus \(k=-200\gamma\) and \(b=8-i\gamma\) in every case. The four integer witness checks and the real center intensity bound passed in replay. The independent multiplication in `reviewT6b_scratch/check.py` also gives \(|\Re \mathfrak F(c)_x|+|\Im\mathfrak F(c)_x|<10^{-7}\) at all sites with the stated sign. Keeping the same centres and reversing the sign fails the residual test at the centre for each positive \(\gamma\). The statement in \(\gamma\) is the one certified. In the Scope remark use “the four energies at real part \(-8J\)” in place of “the four real parts \(-8J+i\gamma\)”.

## Statements to change

- `tn-bases` (a) specifies the Chebyshev window at \(s>0\) and states the vacuum law at \(s=0\).
- `sp-stationary` (f) specifies a connected finite patch for the imported matched-phase and counting-density results. The fixed-intensity qualification \(N\ge2\) is in the remark.
- `sp-words` (b), (d) call \(\sigma^2\|l-l'\|^2/2\) the Gaussian cost and identify it as the quantity whose minima and Hessian are stated.

## Checks

The independent rational/integer script `reviewT6b_scratch/check.py` checks the grid prefactor and patch constant, beta moments and amplification, the eight clock-envelope roundings and the one-step bound, the clean Bessel coefficients through order 50 by two expansions, the discrepancy subtraction, the Poisson-six and large-rate thresholds, and the signed cubic residuals from the saved coordinates. I replayed `scratch43/check.py`, `review43_scratch/exact_checks.py`, `scratch45/clean_check.py`, `review45_scratch/exact_checks.py`, and `review45_scratch/root_witness.py verify`. The replay of `scratch14/threshold14.py` from its saved inputs recovered the threshold \(11.249903\) and upper contraction \(0.999999945852\). The `review43_scratch/plaquette.py` replay is a deterministic floating-point check of the graded formula on one four-site square, with largest discrepancies \(2.49\cdot10^{-15}\) at fixed field and \(9.23\cdot10^{-15}\) after averaging. The separate `reviewT6b_scratch/quantiles.py` concerns the deterministic floating-point quantiles. The proof verdicts do not depend on sampling.
