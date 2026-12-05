# Referee report on REPORT46

I use the seven items of the author's summary. The model is the real nearest-neighbour hopping Hamiltonian with independent standard Gaussian site variables. Rates and energies below are physical unless stated otherwise. The referee is gpt-6.2-astra and the author is gpt-6.2-sol. This review supplies the final repairs.

| Item | Verdict | What the verdict covers |
|---:|---|---|
| 1 | CORRECT | Projective equivalence for labelled, timed suffixes. The summed channel has a separate linear observation map. |
| 2 | CORRECT | Normalized complex Gaussian tilt, weighted generator and independent exponential stopping. |
| 3 | CORRECT | Gaussian influence operator with specified Lebesgue measures, two distinct spectral limits, joint-domain bounds and exact signed grid count. |
| 4 | CORRECT AFTER REPAIR | The reached-state bound and its analytic plaquette check stand. The resolvent tail in the basis comparison is an upper bound. The quadrature spectra remain NUMERICS. |
| 5 | CORRECT AFTER REPAIR | Closure, resolution and depth bounds stand. The proposition refuted by the example is unconditional depth suppression. Exact cancellation itself is true. |
| 6 | CORRECT AFTER REPAIR | Schur data, identification for the stated tests and equality of averaged response jets stand. Specify total-mass normalization and the adjoint convention for the strip transfer. |
| 7 | CORRECT (ESTIMATE) | The patch radii and split-step counts are sufficient cutoffs proved by inequalities. The storage table gives address counts. Contracting the law or the tensor train at the target accuracy is an open cost. |

## 1. Time quotient and Gaussian recursion (summary 1–2)

1. Section 3, steps 1–2. For a finite connected graph or the square lattice, fix elapsed time \(s\), ordered heads \((p,q)\), \(J,\sigma>0\), and the admissible suffix language. Write \(F(D)=\exp(-\sigma^2\|D\|^2/2)\). The signed past and future hop factors multiply \(F(D+d)\), by the Gaussian characteristic function. With degree bound \(\Delta\), absolute convergence at finite time follows from the two exponential simplex sums, bounded by \(e^{2\Delta Jt}\). This reproduces the relevant part of accepted **x-am-strong** (a). Each head contributes a mass-\(s\) occupancy vector, giving \(\sum D=0\), \(\|D\|_1\le2s\) and finite support for a finite word. Two nonzero residual functions are equivalent if one nonzero scalar relates their weights for **all** legal labelled continuations and their legal supports agree. For common endpoints and common nonempty language their ratio is a constant times \(\exp[-\sigma^2(D-D')\cdot d]\). It is constant exactly when
   \[
       D-D'\perp\operatorname{span}(\mathcal D-\mathcal D),
   \]
   where \(\mathcal D\) consists of the attainable future differences. If keeping the scalar as part of the state, also match the actual weight on one legal reference word. Empty residuals have the common zero response. A history-dependent budget must be fixed in the comparison or included in the continuation rule.

2. Steps 2–3. With fixed \(u>0\), separate per-head caps \(k,k'\) and free terminal sites, each \(u(e_i-e_j)\) with \(i\in B_k(p),j\in B_{k'}(q)\) is a limit of legal suffix dwells. Route each head to its target in arbitrarily short time. Differences of these limits force separate constants on the two balls. Conversely the dot product is \(u(c_p-c_q)\) for every suffix. Intersecting balls force the constants to coincide. On disjoint balls the constants may differ at one fixed duration. If the same caps and free ends are available at two distinct positive durations, one proportionality factor across both forces equality. Values outside the union impose no further future constraint, subject to past feasibility. At zero duration the affinely varying part is empty. With unrestricted hop counts and any fixed positive duration, connectivity gives the same tests at all sites, including after appending arbitrarily short routes to a prescribed common landing. Finite support on an infinite component or the zero-sum law on a finite component fixes the common difference to zero. Continuity supplies separating words with open, positive dwell intervals. Distinct ordered heads have disjoint labelled starting words. The positive-duration statement concerns the family of words at that duration. With separate starting components, use the fixed branch masses to fix each additive constant.

3. Steps 4–5. The product Gaussian tilted by \(e^{-i\sigma v\cdot D}/F(D)\) has mass one and mean \(-i\sigma D\) on its finite active coordinates. Completing the square gives the stated displacement on the real integration contour. A dwell increment \(e\) updates the scalar by \(F(D+e)/F(D)\) and translates the parameter to \(D+e\). With \(\beta=e_p-e_q\), differentiating the hold, then inserting each possible hop once, gives the mass-weighted backward operator
   \[
   \beta\cdot\nabla_D-\sigma^2D\cdot\beta
       +iJ\sum_{p'\sim p}T_{p\to p'}-iJ\sum_{q'\sim q}T_{q\to q'} .
   \]
   This is a signed evolution on regular tests (for example bounded smooth cylinder tests with bounded derivatives). No compensating Poisson jump rate belongs in it. The residual life of an independent clock of rate \(\eta>0\) has density \(\eta e^{-\eta u}\). For time-resolved stopped words this leaves the projective quotient unchanged. The generator loses \(\eta I\) and terminal readout occurs at rate \(\eta\). For a summed bounded detector, first perform the unitary propagation, then integrate in \(u\). The bound on a normalized prefix response for a unit-norm detector is \(1/F(D)\). One need not integrate the absolute simplex series when \(\eta\le2\Delta J\).

4. Step 6 and the owner's linear question. Summing paths specifies a different experiment. For a finite graph an explicit linear output map on normalized individual registers is
   \[
       R_u(p,q,D)=F(D)^{-1}\mathbb E\left[e^{-i\sigma v\cdot D}
                    U_v(u)|p\rangle\langle q|U_v(u)^*\right].
   \]
   For linear combinations of registers the observable quotient is by the joint nullspace of the requested matrix elements of these maps for the allowed \(u\), or of their requested time integrals. There is a nontrivial nullspace **even with the entire output matrix at all future times** on a finite connected graph with at least two sites. For any two different feasible interior differences \(D,D'\), unitarity gives \(\sum_pR_u(p,p,D)=I=\sum_pR_u(p,p,D')\) identically. These individual registers can occur at the same \(s>0\) from one launch: take \(\|D\|_1<2s\), add a strictly positive common occupancy of total mass \(s-\|D\|_1/2\) to the positive and negative parts, and take routes visiting every site ending at \(p\). Divide each site's occupancy positively among its visits. This proves an exact linear dependence on the span of actual word states. It does not assert pairwise indistinguishability for the full matrix or determine the rank on the span reached by a specific uncontrolled launch. For a fixed reflection-invariant scalar escape detector even individual reflected histories can have identical summed outputs, by Gaussian invariance. Minimal linear dimension of the uncontrolled channel is **NOT PROVED** by the time quotient or by the window ranks. For one integrated scalar query its value is a sufficient response coordinate.

## 2. Window spectra and counting (summary 3)

1. Section 4, steps 1–3. Use Lebesgue measures, \(a_i=\sigma T_i>0\), \(a=\min_i a_i\), and count singular values strictly above \(\epsilon\sqrt{2\pi}\), \(0<\epsilon<1\), in scaled coordinates. Reflecting the input turns the sum kernel into the restricted convolution by \(e^{-z^2/2}\). Its norm is at most \(\sqrt{2\pi}\). Compress to the shorter interval on both sides. On the first \(k\) Dirichlet modes extended by zero, Plancherel bounds the second frequency moment by \((\pi k/(2a))^2\). Jensen gives a quadratic form lower bound \(\sqrt{2\pi}\exp[-(\pi k/(2a))^2/2]\). The min–max principle and contraction under compression give (4) for the rectangle. For (5), place the shorter interval at the input, crop the output at \(a+r\) and periodize with \(P=2(a+r)\), \(r=\sqrt{2\log(4/\theta)}\), \(0<\theta<\epsilon\). Both the lost rows and the period images have Schur norm at most the integral of the Gaussian outside \([-r,r]\): the translated intervals in each row and each column are disjoint. Together these errors cost at most \(\theta\sqrt{2\pi}\). The torus Fourier multiplier then gives the two counts
   \[
   \max\{0,\lceil(2a/\pi)\sqrt{2\log(1/\epsilon)}\rceil-1\}
   \le r_\epsilon\le
   1+2\left\lfloor(P/(2\pi))\sqrt{2\log(1/(\epsilon-\theta))}\right\rfloor.
   \]
   At fixed tolerance choose \(\theta=\epsilon e^{-\sqrt a}\). The quotient of the rank by \((2a/\pi)\sqrt{2\log(1/\epsilon)}\) tends to one as \(a\to\infty\), without a bound on the longer/shorter ratio. The same holds for \(\epsilon\to0\) if \(a/\sqrt{\log(1/\epsilon)}\to\infty\), using \(\theta=\epsilon/2\). In physical Lebesgue measures the fixed multiplier threshold is \(\epsilon\sqrt{2\pi}/\sigma\). A threshold relative to the leading singular value has the same large-window limit by (4). On equal windows the modes are the eigenfunctions of the restricted positive **reflected** Gaussian convolution, with input reflection undone for the sum kernel. For unequal windows use the two Gramians. Applying the regular prolate differential expression to the two arguments gives the nonzero difference \((x^2-y^2)((x-y)^2-3+c^2)e^{-(x-y)^2/2}\) on the interior. No ordinary prolate basis diagonalizes this convolution. The sine and periodic Fourier modes in the proof are comparison functions.

2. Steps 4–5. The closure of the reachable scaled dwells on a connected \(N\)-site patch is \(K_{a_i}=\{\sum x=0,\ \|x\|_1\le2a_i\}\), by the occupancy construction in §1 and taking limits on its boundary. Use induced Euclidean measure, \(n=N-1\ge1\), \(r_*=2a/\sqrt{Nn}\), \(L_*=2a_1a_2\), \(d_m=\binom{m+n-1}{n}\). A common cube of half-side \(r_*\) is inscribed by Cauchy–Schwarz. The positive and negative parts separately have mass at most \(a_i\), giving the outer radius \(\sqrt2a_i\). Splitting into sign sectors and deleting one coordinate gives Jacobian \(\sqrt N\). At a given mass \(l\) the sector density is \(\sqrt N l^{n-1}/[(p-1)!(N-p-1)!]\) with \(p\) positive sites. Integration and Vandermonde's identity give \(V_i=\sqrt N\binom{2n}{n}a_i^n/n!\).

   In these units (6)–(8) hold with their printed constants. Explicitly, the norm is at most \((2\pi)^{n/2}\),
   \[
   s_{d_m+1}\le\sqrt{V_1V_2}e^{L_*}L_*^m/m!,\qquad
   s_{k^n}\ge(2\pi)^{n/2}e^{-n(\pi k/(2r_*))^2/2},
   \]
   \[
   s_{d_m}\ge
   \frac{e^{-n r_*^2}}{(m-1)!d_m[(2m-1)/(2r_*)]^n
                            [3\max(1,r_*^{-1})]^{2(m-1)}} .
   \]
   The first estimate retains the separable monomials of total degree below \(m\) in the cross exponential. The second uses Dirichlet products on the cube. For the third the omitted monomials on the same cube are positive rank-one kernels. The retained column Gramian bounds the least quadratic form by the squared polynomial norm times \(e^{-nr_*^2}\). In a normalized Legendre product basis, each monomial coefficient vector has 1-norm bounded by \([(2m-1)/(2r_*)]^{n/2}[3\max(1,r_*^{-1})]^{m-1}\), by the three-term recurrence and interval scaling. Restoring the square-root factorial costs at most \(\sqrt{(m-1)!}\) and summing the basis expansion costs \(\sqrt{d_m}\). Squaring gives exactly the denominator. The one-dimensional interval versions take \(n=1,r_*=a,L_*=a_1a_2,V_i=2a_i\). Infinite rank follows. At fixed nonzero windows and fixed \(n\), \(m\log m+O(m+\log d_m)\) is the corresponding log inverse singular scale, so the small-error rank is of order \([\log(1/\epsilon)/\log\log(1/\epsilon)]^n\). At fixed tolerance and growing windows it is of order \(a^n\): (7a) follows from the same crop and periodization on the bounding cube, replacing \(P\) by \(2(\sqrt2a+\sqrt{2\log(4n/\theta)})\) and taking the \(n\)th power of the upper count in §2.1. The error now uses a union bound over the \(n\) coordinate tails. For \(N=1\) the joint space is a point. These statements concern the Lebesgue influence operator. The walk measure has face contributions, including atoms, and signed hopping contractions.

3. Step 6. For \(m\) integer dwell units on each branch, a zero-sum integer vector occurs as a difference of histograms exactly when its positive mass \(j\le m\). Choose its disjoint supports of sizes \(p,q\) and two positive compositions of \(j\). This gives
   \[
   C_N(m)=1+\sum_{j=1}^m\sum_{1\le p,q\le j,\ p+q\le N}
       \binom Np\binom{N-p}q\binom{j-1}{p-1}\binom{j-1}{q-1}.
   \]
   I independently evaluated an equivalent single sum. Put \(B(m)=\binom{m+N-1}{N-1}\) and \(C(-1)=0\). Subtracting the coordinatewise minimum from an ordered pair of histograms leaves the disjoint signed parts and an arbitrary common histogram. Hence \(B(m)^2=\sum_{j=0}^m[C(j)-C(j-1)]B(m-j)\). Taking generating functions gives \(C(m)=\sum_{i=0}^{\min(m,N-1)}(-1)^i\binom{N-1}i B(m-i)^2\). This also gives \(C_N(1)=1+N(N-1)\). Fixing the negative histogram injects \(B(m)\) distinct vectors, while the ordered pairs give upper bound \(B(m)^2\). All-singleton signed supports give the additional lower bound in (9).

   For \(N=317,\ J=1,\ \sigma=2.309\), the report's coarse convention is nearest-integer \(m=\mathrm{round}(\sigma t)\), equivalently \(\delta=t/m\). No integer-grid theorem picks this mesh as an accuracy threshold.

   | \(t\) | \(m\) | \(\log_2 C_N(m)\) | bits for the difference | bits for difference and two ordered heads together |
   |---:|---:|---:|---:|---:|
   | 6 | 14 | 159.909547 | 160 | 177 |
   | 64 | 148 | 768.281716 | 769 | 785 |
   | 1000 | 2309 | 1984.400760 | 1985 | 2002 |

   Ceilings were found by integer bit lengths. The last column uses the dense product address \(N^2C_N(m)\). A single-histogram log count would give 80.381888, 414.455059, 1387.058640. These measure uniform address sets before launch, graph or step restrictions. They exclude coefficient precision.

## 3. Reached-state projection (summary 4)

1. Section 4, step 7. Let \(\psi=U_v(t)e_o\), \(\Psi=|\psi\rangle\langle\psi|\) in the Gaussian direct integral with Hilbert–Schmidt fibre. The pointwise unit norm removes the real part of \(\langle\psi,\partial\psi\rangle\). The parallel derivative cancels in \(\partial\Psi\), leaving two orthogonal terms of equal norm. Gaussian Poincaré (the squared Hermite coefficients of the derivative carry the original degree) and unitary Duhamel thus give squared loss on projecting coordinate \(v_x\) to constants at most
   \[
       2\sigma^2\left(\int_0^t(\mathbb E|U_v(l)_{xo}|^2)^{1/2}\,dl\right)^2
       \le 2\sigma^2\min\{t,J^jt^{j+1}/(j+1)!\}^2,\quad j=|x-o|_\infty .
   \]
   The last bound is for the square lattice or its induced patches. For each half-plane at distance \(j\ge1\) only the adjacent parallel line forces its dynamics, with hopping block norm at most \(J\). Duhamel and induction give the samplewise norm bound \((Jl)^j/j!\), also bounded by one. This is the argument of accepted **ft-positivity**, proof of (a). Its derivative use has precedent in **ft-costs** (c). The product projection on a finite collection of cells costs at most the sum of the individual squared losses since the projections commute. The one-coordinate reduced Gramian gives the exact optimal modes for this reached vector by the variational principle. An accuracy statement for time evolution with repeated projection requires the discarded norms at each update.

2. Step 8. For one phase of dimensionless frequency \(|s|\le a\), \(m_v\) midpoint cells on \([-V,V]\) with zero extension have squared approximation error at most \((aV/m_v)^2+2e^{-V^2/2}\). For evolution on \(N\) sites and any site projection, on the good cube the potential perturbation has norm at most \(\sigma V/m_v\), and the complement has mass at most \(2Ne^{-V^2/2}\). The probability bound is \(2\sigma tV/m_v+2Ne^{-V^2/2}\). Hermite coefficients of a phase have squared Poisson law with mean \(s^2\), giving the stated Chebyshev bound \(4/s^2\) for retention below half the mean. Centering reduces the unsigned displacement to \(a/2\), and the symmetric signed interval has minimax displacement \(a\). For a pointwise unit state and \(\|(\partial_v+ic)\Psi\|\le B\), the displaced squeezed annihilator has norm on that state at most \(\sinh r+e^{-r}B\). The number bound and Markov's inequality at level \(k\), with \(e^{2r}=\sqrt{1+4B^2}\), give squared loss at most \((\sqrt{1+4B^2}-1)/k\). Duhamel for the pair gives \(B=\sigma t\) at \(c=0\), and step 7 gives the alternative spatially weighted derivative estimate. This statement concerns the reached state or states satisfying the derivative and norm hypotheses.

   **Repair to the Abel basis comparison.** Truncating a bounded probability at \(T=\eta^{-1}\log(1/\alpha)\) costs at most \(\alpha\). For \(z=E+ib\), a unit source and \(b=\eta/2\), direct change of variable gives
   \[
     ib\int_T^\infty e^{(iE-b)t}U_v(t)e_o\,dt
       =e^{(iE-b)T}U_v(T)bG_v(z)e_o.
   \]
   The omitted norm is **exactly** \(e^{-bT}\|bG_v(z)e_o\|\le e^{-bT}\). Equality with \(e^{-bT}\) requires the source spectral measure to be concentrated at energy \(E\). The omitted normalized exponential time mass has the simpler exact value. Even a single diagonal resolvent has unbounded time support.

3. Section 8, check 4. The small system is explicitly presented as a formula/launch-conditioning check. On the open four-site plaquette the two successive distance-layer coupling norms are both \(\sqrt2J\). Two Duhamel integrations, with the factor \(1/2!\), give \(|U_v(l)_{xo}|\le J^2l^2\) at the opposite vertex. Therefore the loss of the constant mode is at most \(2\sigma^2J^4t^6/9=5331481/18432000000<29/100000<10^{-3}\) at \(\sigma/J=2309/1000, Jt=1/4\). This is an analytic certificate with an exact rational comparison. Rank zero loses one. Thus the tolerance rank here really is one, with no assertion that the exact vector has Schmidt rank one. The launch rank three, the reported singular losses, and the longer-time ranks are floating-point quadrature results. The 8-, 12- and 16-point reruns reproduce them, including the drift. No plaquette rank is used to infer a lattice scaling law.

## 4. Forgetting, propagation and depth (summary 5)

1. Section 5, step 1. If all allowed suffixes have \(d_x=0\) for the cells being closed, one may multiply their \(F(D_C)\) into the scalar and erase them. Coincident visits can satisfy this just as absence of visits can. This is a sufficient exact closure rule. The general projective criterion is the affine-span test of §1. With unrestricted hops one cannot exclude a distant cell solely by a finite remaining time. For approximate closure the operation defined here is to resample the old cells independently on the future side, preserving the field off them. It changes their joint factor to \(F(D_C)F(d_C)\). Let both heads lie outside \(C\), let \(K\) contain all endpoints of edges across that cut and put \(f_i(l)=(\mathbb E\|1_KU_v(l)e_i\|^2)^{1/2}\). The cut evolution from either head agrees with that for the resampled field. The removed hopping operator is supported on \(K\) with norm at most \(\Delta J\). Apply Duhamel with the full evolution on the forcing side, then take the rms norm and use the two identical marginals. The unnormalized response error after stripping past hop factors is bounded by
   \[
       \min\{2,\ 2\Delta J\int_0^u(f_p(l)+f_q(l))\,dl\}.
   \]
   The past phase has modulus one for this comparison. Normalizing the prefix divides the bound by \(F(D)\). Cutting the edges for the future requires just one comparison, with integral prefactor \(\Delta J\). Summing many prefix errors requires a signed contraction estimate or the absolute past weight bound \(e^{2\Delta Js}\).

2. Step 2. At graph distance at least \(r\) from \(K\), the hopping-simplex tail gives \(f_i(l)\le\min(1,\sum_{k\ge r}(\Delta Jl)^k/k!)\). At square distance at least integer \(r\ge1\), taking the union of the four half-planes costs 2 in norm. The resulting bounds are
   \[
      f_i(l)\le\min\{1,2(Jl)^r/r!,\ 2e^{-ar+2Jl\sinh a}\}\qquad(a>0).
   \]
   For the exponential bound, conjugate along one coordinate by \(e^{\pm a(x_i-p_i)}\). The anti-Hermitian part of the tilted Hamiltonian divided by \(i\) has norm at most \(2J\sinh a\), since it is proportional to the difference of the forward shift and its adjoint. The norm differential inequality gives exactly this growth exponent. The real potential contributes zero. The finite-patch proof passes to the plane at each fixed time by the volume-uniform factorial hopping majorant. Thus the constants are samplewise for arbitrary real diagonal potentials. The exponent in (14) is a directed-coordinate estimate derived here. Accepted **a-slab** (b) uses a general weight and the coarser \(4J(e^a-1)\) growth bound. Its constant is not the one used for the table.

3. For the Gaussian model the additional rms bounds in (15) have the following precise dependencies. Accepted **x-am-strong** (c),(h) gives \(f_i(l)\le[(2\sqrt{2\pi}\Delta h)^r e^{2\Delta Jl}/\sqrt{r+1}]^{1/2}\) for \(h=J/\sigma\) on bounded-degree graphs at graph distance at least \(r\). Its time dependence is essential. On square-lattice induced patches and the plane, **z-threshold** (c), accepted, gives \(\sqrt{U_z}\nu^{r/4}\) at \(\sigma/J\ge11.249903\), where
   \[
   \gamma=12/13,\quad c=2^{-\gamma/2}\Gamma((1-\gamma)/2)/\sqrt\pi,\quad
   \alpha=ch^\gamma[1-(1-.333664)\min(1,(11.25h)^{2(1-\gamma)})],\quad \nu=2.683139\alpha,
   \]
   \[
      U_z=4(2\pi)^{-1/2}(4h+1)\,[4\cdot3^{54}/(1-\nu)]\,ch^\gamma/\alpha+4 .
   \]
   Checked **zb-threshold** (a),(b) gives \(\sqrt{4+e^{80027}}\,(.999975)^{r/4}\) at \(\sigma/J\ge11.135\) conditional on the published walk bound \(\mu_{\rm SAW}\le2.662343\), or at \(\sigma/J\ge11.110\) conditional on the preprint bound \(\mu_{\rm SAW}\le2.6586513\). These thresholds and their input status are inherited. Substituting \(R=r-1\) in the population estimate and taking its square root explains \(r/4\). The proofs in the nodes run on finite induced restrictions before passage to the plane. For the single-site finite-patch eigenfunction correlator, with the exponent \(0<s<1\) of the respective localization proof, Hölder gives \(Q_I^{2-s}\le Y_s=\sum_{j\in I}|u_j(i)|^{2-s}|u_j(x)|^s\le1\). Hence \(Q_I^2\le Y_s\). On the complementary band, Cauchy–Schwarz bounds the squared correlator by the root spectral tail. Combining with \((a+b)^2\le2(a^2+b^2)\) is the same band/tail estimate as in the localization proofs. For the whole set \(K\), use the dynamical exterior mass directly. An applicable common time-uniform rms envelope \(f\) yields response error at most \(4\Delta Juf\), or \(4\Delta J f/\eta\) after exponential stopping. The record provides neither strong-disorder envelope at \(\sigma/J=2.309\).

4. Steps 3–4. The Euclidean Lipschitz constant of \(F\) is \(\sigma/\sqrt e\). Rounding a merged hold to the nearest multiple of \(\delta\) costs at most \(\delta/\sqrt2\) in the imbalance. A word with \(k\) hops has \(k+1\) holds and integrated absolute weight bounded after summing routes by \((2\Delta Jt)^k/k!\). This proves (16a), \((\sigma\delta/\sqrt{2e})e^{2\Delta Jt}(1+2\Delta Jt)\). Rounding only the final \(N\) coordinates gives \(e^{2\Delta Jt}\sigma\delta\sqrt N/(2\sqrt e)\). For \(t=m\delta\) on a finite patch, Lie splitting has one-step operator error at most \(\delta^2\|[JA,V]\|/2\), by integrating the unitary commutator twice. Multiplying by \(m\) and 2 for the probability and using \(\|[JA,V]\|\le2\Delta J\sigma\max|v_x|\) gives (16b), \(2\Delta J\sigma t\delta\sqrt{2\log(2N)}\). The Gaussian maximum estimate follows by optimizing \(\log(2N)/z+z/2\). The on-site detector commutes with the potential, so a nearest-time readout adds at most \(2\Delta J|t-t_{\rm grid}|\). The split amplitudes on signed histogram addresses contract by exact unitary hopping on the two position indices.

   For \(L\ge R\) the edge perturbation leaving \(B_L\) is supported at square distance at least \(L\) from the launch, with norm at most \(4J\). Probability difference costs twice the state difference. Integration of the preceding exponential envelope gives
   \[
     \sup_{0\le t\le T}|P_R(t)-P_{R,B_L}(t)|
        \le \frac{16}{2\sinh a}e^{-aL}(e^{2JT\sinh a}-1). \tag{R1}
   \]
   The factorial version is \(16(JT)^{L+1}/(L+1)!\). The applicable strong-disorder version for \(L\ge1\) is \(8JT\) times the minimum of one and the applicable uniform rms envelopes of §4.3 at \(r=L\). Truncation of an Abel average at \(T\) in a patch comparison costs at most an additional \(e^{-\eta T}\).

5. Step 5. When deleting a prefix with \(|D_x|>\Lambda\) and at most \(u_0<\Lambda\) remaining, any deleted complete word has \(|D_x+d_x|>\Lambda-u_0\). Sum the absolute weights once per deleted word. The total error is bounded by \(e^{2\Delta Jt-\sigma^2(\Lambda-u_0)^2/2}\). In particular \(\Lambda\ge u_0+\sigma^{-1}\sqrt{4\Delta Jt+2\log(1/\epsilon)}\) suffices. For a fixed prefix stripped of its hop factor replace the absolute simplex cost by \(e^{2\Delta Ju}\) and the residual depth by \((|D_x|-u)_+\).

   **Repair to the FALSE label.** The false assertion is that a large past depth forces a small final Gaussian factor uniformly over unrestricted future durations. Here is an exact word with strictly separated hop times. Start both heads at \(a\) on any plaquette edge \(a,b\), keep the ket there, and move the bra to \(b\) at \(\varepsilon\in(0,s)\). The past difference is \((s-\varepsilon)(e_a-e_b)\). At the cut hold both in their respective positions for \(\varepsilon\), move the ket to \(b\), and hold the coincident pair for some \(\kappa>0\). Move the bra to \(a\), wait \(s\), move the ket back to \(a\) and wait a positive time. The suffix contributes \((\varepsilon-s)(e_a-e_b)\). The final factor equals one for arbitrarily large \(s\), and nearby hop times give a positive-measure set with factor arbitrarily close to one. For an escape endpoint one may locate the edge outside the detector after a common preparatory route (or continue the coincident pair on a common route, taking a limit if strict global ordering is required). This is a word-level obstruction. It supplies no lower bound for a signed sum of the omitted amplitudes. The four-site example checks a construction on an edge, which embeds directly in the lattice.
