# Stationary profiles of the Gaussian pair integral and an Abel escape bound

## 1. Summary

1. **PROVED.** For every realization on the square lattice or an open patch containing the launch, at physical killing rate \(\eta>0\),
   \[
   0\le A_{d-1}(\eta)\le\min\{1,4\exp[-2d\,\operatorname{arsinh}(\eta/(4J))]\}.
   \tag{1}
   \]
   In particular \(A_{10}(J)\in[0,0.017285]\), giving an absolute error below \(0.008643\) at the midpoint. This uses a diagonal test operator. It also improves the fixed-width spatial-rate lower bound.
2. **PROVED / REFUTED.** The action for a resolved pair is Gaussian in the difference of the residence times. The stationary set retains the entire common profile. For an identical self-avoiding \(n\)-hop word the leading weight is \((2\pi)^{n/2}(J^2t/\sigma)^n/(n!\sqrt{n+1})\), with relative deficit at most \(n\sqrt{n(n+1)/(2\pi)}/(\sigma t)\). The proposed rate \(\sqrt\pi J^2/\sigma\) works at one hop. Independent multiplication of this rate already misses a factor \(2/\sqrt3\) at two hops.
3. **PROVED.** For a retarded/advanced pair with strictly positive dampings, the bare superfield action has only the origin as a stationary body on the convergent commuting contour. The real part of its Hessian there is positive. Its Gaussian integral with the marks gives the *clean* resolvent pair. The fixed-time matched-profile problem instead has an \((N-1)\)-dimensional family of identical simple full-support rays after phase quotients.
4. **PROVED, computer-assisted / FORMAL for its application to escape.** On the open \(43^2\) square, in \(J\)-units, a one-centre solution of \((-A-\operatorname{diag}w^2)w=zw\) exists for \(z=-8+i\gamma\), \(\gamma=0,0.5,0.05,0.005\). It satisfies \(|w_x|\le3(4/7.75)^{|x|_1}\). At real energy its normalized centre intensity is about \(0.92177\). The three positive-width solutions lie on the complexification. They have one complex bosonic zero direction and retarded odd zero variables. Their local Hessian gives no normalized single-profile prediction for \(A_{10}\).
5. **NUMERICS, sampled.** With \(\sigma/J=2.309\), \(R=10\) and 96 Gaussian samples on the open \(43^2\) patch, the Abel means at \(\eta/J=1,0.1,0.01\) are \(0.00001631,\ 0.01983,\ 0.16143\). The deterministic bare Gaussian values on the same patch are \(0.002838,\ 0.45575,\ 0.71558\). **PROVED, integer check.** At width \(J\) the infinite-lattice Gaussian prediction exceeds the true value by more than \(0.00051439\). The paired \(31^2\)-to-\(43^2\) change at the smallest width is \(0.02714\pm0.00182\) (one sampled standard error).
6. **PROVED.** At finite positive width the Gaussian disorder correction of order \(\sigma^2\) is explicitly computable. For a retention set of \(m\) sites, truncating after that term costs at most \(12\sqrt m(\sigma/\eta)^4\) on any patch or the lattice. This expansion is controlled at large width. None of the three benchmark widths satisfies \(\sigma/\eta<1\).
7. **PROVED / NUMERICS, sampled.** Displacing a Hermite ancilla by \(-i\sigma s_x\) gives a Poisson tail of mean \(\sigma^2(l_x-s_x)^2\) on a history. The optimal displacement for the actual state's mean number is \(s_x=\int_0^tp_u(x)\,du\). On 32 sampled \(31^2\) patches at \(Jt=10\), the launch occupation changes from \(32.5\) to \(18.8\) with the fitted mean, and to \(328.1\) with the localized reference.
8. **PROVED.** A genuine rare one-level constraint \(\lambda_{\min}(H)\le-b\), \(b>4J\), has a finite-patch optimal Gaussian cost \(I_b/(2\sigma^2)\), with \(I_b\) given by (9) below, and upper and lower probability bounds in terms of standard Gaussian tails. The minimizer satisfies the focusing cubic equation. The level constraint is an additional physical hypothesis.
9. **PROVED.** At fixed width and disorder the square and half-plane have the same spatial rate, with difference of their finite-distance logarithms at most \(\log4\). The exact variational crossing cost optimizes over *laws* with a relative entropy term. The minimizing law at each distance is the disorder law tilted by the conditional crossing probability.
10. **PROVED / PROVED MODULO a local gap-density estimate for a leading equivalent.** The Abel correction is an exact signed near-gap integral. On a finite patch of \(N\) sites it is \(o(\eta)\) at fixed disorder and bounded by \(\eta (N-1)m^{3/4}M/(2\sigma)\). A conditional infinite-lattice linear law and its explicit error are given in (15). A leading small-gap density or a controlled positive-width instanton sum for the benchmark remains open.

These are author proof states. A referee of a different model is to check the proofs, integer inequalities and sampling protocol before entry in the project record.

## 2. Notation

The dictionary conventions for \(H,H_0=-JA,v,h,\ell,l,l',B_R,o,M\) and the site plateau are used. A patch has open boundary. The following local conventions resolve collisions between the briefs.

| Symbol | Meaning here |
|---|---|
| \(\eta,\gamma\) | \(A_R=\eta\int_0^\infty e^{-\eta t}P_R(t)\,dt\) in physical units. A resolvent in this integral has imaginary part \(\gamma=\eta/2\). The width argument of the dictionary's \(Q_d^{\rm A}\) is \(\eta/(2\sigma)\). |
| \(n,n',N\) | Hop counts and patch cardinality. A normalized time profile is \(l/t\). |
| \(z,z'\) | Both in the upper half-plane. The advanced factor uses \(\overline{z'}\). \(G=(H-z)^{-1}\). |
| \(w,b\) in the cubic equation | Unnormalized field and positive binding energy parameter. Sections with \(J=1\) use the exact benchmark ratio \(2309/1000\). |
| \(\mathcal E_R,\psi\) | The signed escape gap measure and its off-zero density, in **physical** gap units, i.e. the pushforward of the dictionary's scaled measure under \(g\mapsto\sigma g\). |

## 3. Proofs

### A. A finite-distance escape certificate at positive width

**Statement.** Inequality (1) holds without averaging the static diagonal potential.

⟨1⟩1. Put \(s=\operatorname{arsinh}(\eta/(4J))\), \(r=e^{2s}\), and use a multiplier depending on the first coordinate alone,
\[
 f_j=2r^{\min(|j|,d)-d},\qquad g_j=r^{-\min(|j|,d)/2},\qquad D_j=\mathbf1_{|j|\ge d}.
\]
It satisfies the operator inequality \(\eta f-i[H,f]\ge\eta D\). Indeed the commutator has hopping entries of absolute value \(J|f_k-f_j|\) on horizontal edges and vanishes on vertical and diagonal entries. For each undirected edge use \(2|a_j a_k|\le (g_k/g_j)|a_j|^2+(g_j/g_k)|a_k|^2\). It suffices that \(\sum_{k=j\pm1}J|f_k-f_j|g_k/g_j\le\eta(f_j-D_j)\). At \(0\le |j|<d\) each neighbour costs \(Jf_j(r-1)/\sqrt r=\eta f_j/2\), including both outward neighbours at zero. At \(|j|=d\) just the inward edge costs \(\eta f_j/2=\eta(f_j-1)\). Beyond \(d\) the cost is zero. Deleting edges preserves this bound.

⟨1⟩2. Write \(U_t=e^{-itH}\). For a particle started at \(o\), \(d\langle f\rangle_t/dt=\langle i[H,f]\rangle_t\). Multiply the inequality by \(e^{-\eta t}\), integrate, and use the boundedness of \(f\) to obtain \(\eta\int e^{-\eta t}\langle D\rangle_tdt\le f_0=2r^{-d}\). On the infinite lattice \(f\) preserves the diagonal operator domain and its hopping commutator is bounded, so the derivative and integral are legitimate starting at \(\delta_o\). Repeat for the second coordinate and use the union bound. Normalization supplies the cap one. For \(\eta=J,d=11\), the uncapped right side is \(4[(\sqrt{17}-1)/4]^{22}\). The integer check in §4 encloses it between \(0.01728410\) and \(0.01728412\). This estimate uses the Abel clock throughout.

### B. Stationary residence times, their zero modes and the hop coefficient

**Statement.** For a fixed pair of words, the equal-time real action is a positive semidefinite quadratic with an explicit null space. A self-avoiding identical word has the coefficient and error of Summary 2.

⟨1⟩1. For a ket word, assign nonnegative interval lengths \(s_0,\ldots,s_n\) summing to \(t\), and set \(l_x=\sum_{i:x_i=x}s_i\). Use ordinary Lebesgue measure after dropping the last interval. Assign \(s',l'\) on the bra. The pair integral is the integral of
\[
  (iJ)^n(-iJ)^{n'}\exp[-\sigma^2\|l-l'\|^2/2].
  \tag{2}
\]
This follows from the interaction expansion in the hopping and the real Gaussian characteristic function site by site. The fixed-time absolute sum over landings is at most \(e^{8Jt}\) by the two simplex volumes and degree four. Thus (2) also defines the infinite-lattice population. Integrating splits of \(l_x\) among its \(a_x\) visits gives \(l_x^{a_x-1}/(a_x-1)!\), by the simplex volume. This is the disintegration of accepted node e-cone(a,b). Equivalently insert \(\int e^{-|v|^2/2-i\sigma v\cdot(l-l')}dv/(2\pi)^{k/2}\) on the \(k\) visited sites. Its saddle \(v=-i\sigma(l-l')\) is an exact Gaussian translation, as follows coordinatewise by entire contour shift with Gaussian decay on the vertical closing segments. The separate temporal bridge completion of e-saddle(a) has normalized determinant one for each word.

⟨1⟩2. The stationarity equations on free intervals set \(l_x-l'_x\) constant on the active sites of each branch (two time multipliers). The convex minimizers on the full product of closed simplices are exactly the matched profiles because zero is attainable at the common launch and the quadratic vanishes precisely at equality. Every minimizer satisfies the convex first-order conditions, and conversely these conditions imply a global minimum by convexity. At unequal supports the matched profile puts zero time on exclusive sites. Restricted face stationarity may also occur where feasible inward directions decrease the action. At coincident full supports of size \(k\), the map from the \(n+n'\) dimensional interval tangent space to the differences has rank \(k-1\) since one can vary the total at any \(k-1\) sites and compensate at the last. Hence there are \(n+n'-k+1\) exact zero modes, consisting of the common \(k-1\) totals and the independent splits among repeated visits. Integrate the splits by their simplex volumes and integrate the common totals on the simplex. More generally with \(c\) common sites integrate their \(c-1\) independent totals, and the difference on its one-sided cone as in e-cone(b,c). The leading power of \(1/(\sigma t)\) for that pair is \(k-1+\sum_{\rm exclusive}(a_x^{\rm active}-1)\). Corners enter even though (2) has no higher derivatives.

⟨1⟩3. Take an identical self-avoiding word of \(n\ge1\) hops, \(k=n+1\). In fractional times write \(u=(l-l')/t\) and \(s(u)=\|u\|_1/2\). The common remainder after removing the positive and negative parts of \(u\) is a simplex of side \(1-s(u)\). Its volume is \((1-s(u))_+^n/n!\). In dropped coordinates the zero-sum Gaussian metric has matrix \(I+\mathbf1\mathbf1^T\) with determinant \(k\). With \(Z\) standard Gaussian on the Euclidean zero-sum hyperplane the exact positive term is
\[
 \frac{(2\pi)^{n/2}}{n!\sqrt{n+1}}(J^2t/\sigma)^n
 \ \mathbb E[(1-s(Z)/(\sigma t))_+^n].
 \tag{3}
\]
Each marginal of \(Z\) has variance \(n/(n+1)\), giving \(\mathbb E s(Z)=\sqrt{n(n+1)/(2\pi)}\). Since \(0\le1-(1-y)_+^n\le ny\) for \(y\ge0\), the relative-error bound holds for every \(\sigma t>0\). In particular \(\sigma t\ge n\sqrt{n(n+1)/(2\pi)}/\epsilon\) suffices for relative deficit \(\epsilon\) measured against the leading term.

⟨1⟩4. In differences of ordered hop epochs the interval differences are successive differences with both endpoints fixed to zero. The normal Hessian divided by \(\sigma^2\) is tridiagonal with diagonal 2 and adjacent entries \(-1\). The \(n\) vectors \(\sin(jm\pi/(n+1))\), \(j=1,\ldots,n\), have eigenvalues \(4\sin^2(m\pi/(2n+2))\), \(1\le m\le n\), by the sine addition law. Its determinant is \(n+1\) by the recursion \(D_n=2D_{n-1}-D_{n-2}\), \(D_0=1,D_1=2\). A product of independent single-hop Gaussians would use \(2^n\). The soft collective epoch shifts, already present without revisits, change the leading coefficient by \(2^{n/2}/\sqrt{n+1}\). For one hop direct integration gives \(J^2[t\sqrt\pi\,\mathrm{erf}(\sigma t)/\sigma-(1-e^{-\sigma^2t^2})/\sigma^2]\). A two-hop straight word on the square gives the stated counterexample. These statements concern the specified sector, prior to summing words of either sign.

⟨1⟩5. The large parameter of (3) is for fixed word. At fixed \(Jt\), f-expansion sums the matched-face expansion with the cofactor amplitudes. On a fixed \(N\)-site patch the all-order cone extension error of s-cone(a) is at most \(e^{-\kappa}/(1-e^{-\kappa/8})\) when \(\kappa=2(\sigma t)^2/N-16Jt>0\), by \(v_j^2\ge v_j=1+j/8\) in its shell sum. Neither estimate truncates the signed hopping orders at fixed \(J/\sigma\) as \(t\) grows. At fixed \(h\) normal derivatives of the hopping phase cost \(Jt\). The result f-obstructions(I.d) retains the tilt \(e^{-\|\nabla_u\Phi\|^2/(2\sigma^2)}\) on smooth common faces. The cone tip also has the boundary contribution in f-obstructions(I.b). The obstruction and thresholds of e-obstructions apply unchanged. At large \(\ell\), s-coefficient, w-window and m-joint give a different limit, a shortest-path contribution with the pivot-volume fluctuations integrated. For example, \(Q_d(\infty)\sim h^d\ell^{d-1}C_d(\infty)\) at fixed \(d\) as \(h\downarrow0\). At the benchmark \(\ell\simeq0.837\).

### C. Energy versus time stationarity

**Statement.** On a finite patch the bare positive-width action has a unique physical stationary point. Equal-time and constrained stationary profiles satisfy different equations.

⟨1⟩1. Use two complex vectors \(p,q\in\mathbb C^N\), with bars the usual conjugates on the integration contour \(d^{2N}p\,d^{2N}q/\pi^{2N}\). Add independent Grassmann partners \((\chi_\pm,\bar\chi_\pm)\) with the order \(\int e^{-\bar\chi K\chi}=\det K\). Write \(P,Q\) for the corresponding supervectors, \(D_x=\bar P_xP_x-\bar Q_xQ_x\) with the boson plus fermion scalar product on each branch. The action appearing in \(e^{-S}\) is
\[
 S=-i\bar P(z-H_0)P+i\bar Q(\overline{z'}-H_0)Q+
       \frac{\sigma^2}{2}\sum_xD_x^2 .
 \tag{4}
\]
Insert \(p_x\bar p_o q_x\bar q_o\) for \(G_{xo}(z)\overline{G_{xo}(z')}\) (real symmetric \(H\)). Before averaging, the two inverse bosonic kernels are \(-iG(z)\) and \(iG(\overline{z'})\) and their scalar factors multiply to one. Indeed a commuting Gaussian integral with \(\Re K>0\) gives \((\det K)^{-1}\) and its marked covariance \(K^{-1}\), by diagonalizing the real symmetric \(H\). The odd integral cancels each determinant. The real Gaussian disorder integral then gives (4). Fubini holds coefficientwise. Before the average the integrand is bounded by a polynomial in fields and potentials times their Gaussians with positive dampings. Afterwards the commuting modulus is bounded by \(e^{-\Im z\|p\|^2-\Im z'\|q\|^2}\), times a polynomial after the finite Berezin expansion. For Abel escape multiply the equal-energy pair by \(\gamma/\pi\), sum exterior sites and integrate over real \(E\) at \(z=z'=E+i\gamma\). Plancherel applied to \(\mathbf1_{t\ge0}e^{-\gamma t}U_to\) proves this last identity and bounds its normalized energy integral by one, as in a-slab(a). This order integrates the finite-dimensional fields before energy. No unregulated infinite-volume Berezin measure is needed because the real-time observable is the limit on exhausting boxes by the absolutely convergent fixed-time word expansion and bounded convergence under the Abel clock.

⟨1⟩2. In the complexification write tildes for independent dual vectors. The body equations are
\[
 (H_0-i\sigma^2\operatorname{diag}D)p=zp,\qquad
 (H_0-i\sigma^2\operatorname{diag}D)q=\overline{z'}q,\qquad
 D_x=\widetilde p_xp_x-\widetilde q_xq_x.
 \tag{5}
\]
Varying primal fields gives the transposed equations for the duals. These four equations with \(D\) give the full implicit algebraic characterization, including vanishing components. On the physical contour, the real radial derivative of \(\Re S\) at common scaling by one is \(2\Im z\,\|p\|^2+2\Im z'\,\|q\|^2+2\sigma^2\sum D_x^2\). Thus the sole stationary point is zero. Its real-part Hessian has eigenvalues \(2\Im z,2\Im z'\), each \(2N\) times in real coordinates. For the complex Hessian a clean eigenenergy \(e\) instead gives branch quadratic coefficients \(\gamma\mp i(E-e)\) at equal energy. The phase symmetries fix the origin, leaving zero exact Goldstone modes there. Dropping the quartic and keeping the Gaussian marked covariances gives precisely the clean response. On a \(43^2\) square the numbers of clean eigenvectors with \(|e|\le\eta/2\) at the three widths are \(417,63,43\) (floating-point counts, \(E=0\)). Each gives two real coordinates per branch. The 43 exact zero clean energies follow from \(\cos(\pi j/44)+\cos(\pi(44-j)/44)=0\) and strict monotonicity on \(1,\ldots,43\).

⟨1⟩3. A homogeneous *effective medium* arises after replacing site environments by a common self-energy. For example in the \( (z-H)^{-1}\) sign convention its CPA condition is \(\mathbb E[(V-\Sigma)/(1-(V-\Sigma)g)]=0\), \(g=\langle o|(z-H_0-\Sigma)^{-1}|o\rangle\). This sets the mean one-impurity scattering matrix to zero. This condition imposes translation invariance and a closure on the environment. The bare model at coordination four supplies no controlled large coordination or large number of field species. The first-phase CPA/ladder test, with **uniform** disorder of matched variance, gave \(0.53\) against sampled \(0.133\) at \(Jt=64\) (NORTH_STAR §2 and bench method M06). The Gaussian numbers in §4 test a different expansion. The Gaussian approximation at the origin of (4) has no adjustable transport rate.

⟨1⟩4. In time, the superfield form follows by prescribing \(\sum\bar P_i P_i=\sum\bar Q_i Q_i=t\), in the Berezin-delta sense of f-superfield(a,b). Its ordinary body has two compact spheres of radius \(\sqrt t\). Put \(p=\sqrt t\,u,\ q=\sqrt t\,v\). Its exponent is \(it(v^*H_0v-u^*H_0u)-(\sigma t)^2\||u|^2-|v|^2\|^2/2\). At an exact stationary body on the real spheres both real and imaginary differentials vanish. The two clean eigenray equations follow from imaginary variations. The real variations require \(D/t\) constant on the nonzero support of each ray, as is seen by differentiating with respect to the complex amplitudes with norm multipliers. With intersecting supports these constants coincide and vanish because \(\sum_xD_x=0\) and \(D\) vanishes outside the union. With disjoint supports each ray must have constant modulus on its own support. This classifies physical stationary bodies including nodal patterns by clean eigenspaces. Uniform rays occur on a regular torus (aligned and checkerboard on an even torus), while an open square has boundary-dependent clean eigenvectors.

⟨1⟩5. After normal Gaussian integration at \(\sigma t\gg1\), the phase on the *matched* full-support manifold is stationary iff
\[
 (H_0+V)u=e_i u,\qquad (H_0+V)v=e_jv,\qquad |u|^2=|v|^2
 \tag{6}
\]
for a real diagonal multiplier, defined modulo a scalar. Indeed the constraint differential on projective tangents has rank \(N-1\) (independent density variations). Adding its multiplier and varying both rays gives (6). The normal tilt supplies the Gaussian cost of the multiplier modulo its mean, as in f-stationary and f-density. For simple levels real eigenvectors suffice. An identical positive ray \(u\) gives \(V_x=e+J(Au)_x/u_x\). Positivity on a connected graph makes it a simple ground ray (shift the negative Hamiltonian to a nonnegative irreducible matrix and use Perron–Frobenius). For distinct simple rays, \(v=Su\) for a diagonal site-sign matrix. Subtraction gives \((A-SAS)u/2=(e_j-e_i)u/(2J)\). Together with reconstruction of \(V\) this gives the full-support simple classification. For repeated levels take rays in the prescribed eigenspaces of (6). At zero entries division by the coordinate is unavailable. These qualifications, the rotating currents on cycles and the full-support rank claim are those of f-stationary(b–d).

⟨1⟩6. On the identical simple branch f-stationary(d) gives a clean nullity \(N-1\) and balanced transverse signature. Since the matched projective space has real dimension \(3(N-1)\), there are \(N-1\) positive and \(N-1\) negative normal directions. The null coordinates change the intensity profile. A discrete lattice translation supplies no infinitesimal zero mode. The correct collective integral for the same-level escape plateau is \(\int l_o(\sum_{x\notin B_R}l_x)w_{\rm count}(l)\,dl\) in **unit** intensity variables with the exact nonuniform counting density of f-density(1). Equivalently integrate \(\sum_j |u_j(o)|^2\sum_{x\notin B_R}|u_j(x)|^2\) over the real Gaussian potential. A single chosen full-support intensity in this continuous family has measure zero. Off-diagonal spectral marks still enter at finite width.

### D. A localized stationary solution and the observable it selects

**Statement.** The cubic branch gives a localized solution of (6) at real energy and of the complex equations (5) at all three tested dampings. Its zero and soft modes prevent assigning an escape probability to its local Gaussian determinant.

⟨1⟩1. Set \(J=1\). Choose \(q=\widetilde q=0\), \(p=\widetilde p=e^{-i\pi/4}w/\sigma\). Then \(V_{\rm eff}=-i\sigma^2D=-w^2\) pointwise. With \(b=-z\) the equation and action on this branch are
\[
 F(w)=(b-A)w-w^3=0,\qquad S_*=\frac{1}{2\sigma^2}\sum_xw_x^4.
 \tag{7}
\]
The bar of \(p\) on the real integration contour would be its conjugate, so this substitution uses independent complex variables. At real \(b>4\), real \(w>0\) also gives an identical pair in (6) with \(u=v=w/\|w\|\) and \(V=-w^2\). This imposes the explicit self-consistency \(V_x=-\|w\|^2 |u_x|^2\). We chose the launch as centre and \(\Re z=-8\) to study a state separated from the clean band. The escape observable contains an integral over all real energies and imposes neither choice.

⟨1⟩2. **Existence enclosure.** On \(B_{21}\), for each \(b=8-i\gamma\) of Summary 4, profile.py produces a rational complex vector \(c\) by sparse Newton iteration and rounding to \(10^{-10}\). Its final tests are integer operations verifying
\[
 \|F(c)\|_\infty<10^{-7},\quad |\Re(b-3c_x^2)|>6,\quad
 \|c\|_\infty<3,\quad |c_x|<0.49\ (x\ne o),\quad\Re c_o>2.5 .
\]
For \(L=\operatorname{diag}(b-3c^2)-A\), the maximal-coordinate inequality gives \(\|L^{-1}\|_\infty\le1/2\). On the closed ball \(\|w-c\|_\infty\le10^{-6}\), the frozen Newton map \(w-L^{-1}F(w)\) has Lipschitz constant at most \((18\cdot10^{-6}+3\cdot10^{-12})/2\), by factorizing the difference of two cubes after subtracting their common linear part at \(c\). Its displacement at \(c\) is at most \(5\cdot10^{-8}\), so it maps the ball into itself and has a unique root there. For the strict peak bound 3 used below the script's centre values rounded to \(10^{-10}\) are all below 2.74 in modulus (also directly checkable by squaring the two centre integers). All other entries are below 0.5. At any noncentral site the equation gives \(|w_x|\le(4/7.75)\max_{y\sim x}|w_y|\). Iterate this inequality \(|x|_1\) times, stopping before a possible visit to \(o\), to obtain the bound of Summary 4. At \(\gamma=0\), conjugation and ball uniqueness give a real solution. On deleting \(o\), \(\operatorname{diag}(8-w^2)-A_{\ne o}\) has a nonnegative inverse by its convergent Neumann series in the nonnegative hopping. Acting on the positive centre source gives strict positivity at every remaining site by connectivity to that source.

⟨1⟩3. **Fluctuations.** In sum and difference of the variations of \(p,\widetilde p\), after removing nonzero scalar factors the two linearized blocks are
\[
 L_\parallel=b-A-3\operatorname{diag}w^2,\qquad L_\perp=b-A-\operatorname{diag}w^2 .
 \tag{8}
\]
This follows by differentiating \(p^2\widetilde p,\widetilde p^2p\). The site matrix has diagonal 2 and off-diagonal 1 in units of \(w^2\). \(L_\parallel\) is invertible by the preceding diagonal margin, including the displacement from \(c\). \(L_\perp w=0\). Its outside-centre principal block is invertible by the same maximal-coordinate argument with margin \(8-0.25-4\). Thus its kernel has exactly one complex dimension. It is the orbit \((p,\widetilde p)\mapsto (a p,a^{-1}\widetilde p)\), \(a\in\mathbb C^\times\). At real \(b\), the positive diagonal margin away from \(o\) and negative centre diagonal give one negative direction of \(L_\parallel\) by taking its Schur complement, while \(L_\perp\) is nonnegative with its simple ground-state zero. At complex \(b\) a positive real fluctuation determinant on that complex tangent space is undefined.

⟨1⟩4. For \(z'=z\), the advanced block is proportional to \(\overline z-H_0+\operatorname{diag}w^2\), with an eigenvalue \(\overline z-z=-2i\gamma\) on \(w\). At \(\gamma>0\) it has zero nullity. Indeed let \(C=(-A-\operatorname{diag}w^2)_{\ne o}\). For \(\Re\lambda\le-7\), \(\|(C-\lambda)^{-1}\|_2\le1/(7-4-0.25)\) by the real-part bound on its quadratic form. Eliminating the exterior reduces the eigenvalue equation to \(\lambda=-w_o^2-a^T(C-\lambda)^{-1}a\) with a real hopping column of squared norm four. The right side at any two such energies differs by at most \(4|\lambda_1-\lambda_2|/(2.75)^2\), so there is at most one eigenvalue there, already \(z\). The odd retarded quadratic kernel is proportional to \(L_\perp\) by expanding (4) through quadratic odd degree. Both independent Grassmann coordinates of that null eigenline must be saturated. At zero width the advanced copy acquires a further resonant line. On the physical action one integrates actual compact phases with Haar measure and the odd partners by Berezin integration. On a proposed deformed cycle one must fix a transverse slice to the scaling orbit, integrate its induced orbit measure (the unit-phase subgroup has angle \(0\le\theta<2\pi\)), saturate the odd variables with marks/interactions, and treat the resonant advanced mode with its full coupling before removing the width. The real noncompact extent and intersection coefficient of such a cycle are not specified by a Hessian. We have made no contour deformation to (7). There is consequently **no localized one-loop number** to compare at the three widths from this solution alone. Section 4 compares the Gaussian integral that is actually defined on the physical contour and measures the contribution missing from the same-level family.

⟨1⟩5. **The rare spectral event.** On a finite patch in physical units, for \(b>4J\) define
\[
 I_b=\min_{\|u\|_2=1}\frac{(b+\langle u,H_0u\rangle)^2}{\sum_x |u_x|^4}.
 \quad
 \Phi_{\rm N}(-\sqrt{I_b}/\sigma)\le
 \mathbb P\{\lambda_{\min}(H)\le-b\}
 \le\mathbb P\{\chi_N\ge\sqrt{I_b}/\sigma\}.
 \tag{9}
\]
Here \(\chi_N\) is the Euclidean norm of \(N\) independent standard normals. Rayleigh's principle expresses the event as a union of half-spaces \(\sum_x V_x |u_x|^2\le-b-\langle H_0\rangle_u\). The squared distance of such a half-space from zero is the displayed quotient by Cauchy–Schwarz. Compactness gives a minimizing \(u\). Its particular half-space gives the lower bound and the exterior of the distance ball gives the upper. At contact \(V_x=-(b+\langle H_0\rangle_u)|u_x|^2/\sum |u|^4\). Its ground energy is exactly \(-b\), since a strict inequality would allow decreasing \(\|V\|\) by continuity towards zero. The minimizing ray can be taken positive by the connected hopping and the simple ground state argument in C. Rescaling it by the square root of that positive proportionality constant gives (7) with \(A\) replaced by \(JA\). A one-site trial implies \(I_b\le b^2\), hence the minimizing IPR is at least \((1-4J/b)^2\). In fixed dimension the two explicit Gaussian tails in (9) have common log leading term \(-I_b/(2\sigma^2)\) when \(\sqrt{I_b}/\sigma\to\infty\). Indeed radial integration of \(r^{N-1}e^{-r^2/2}\) gives the upper tail and integration on \([a,a+1/a]\) in the scalar tail gives a lower bound \(e^{-(a+1/a)^2/2}/(a\sqrt{2\pi})\) for \(a=\sqrt{I_b}/\sigma\ge1\). Global minimization of (9) by our particular centre branch is unverified. For historical context, the continuum density-of-states tail also has a Gaussian optimal-fluctuation calculation. We used the abstract for context only. [Yaida, *Instanton Calculus of Lifshitz Tails*](https://arxiv.org/abs/1205.0005)

### E. A computable second order and its actual parameter

**Statement.** For the Abel retention of a finite set \(B\) of \(m\) sites, define \(P=\mathbf1_B,\ \rho_o=|o\rangle\langle o|,\ n_x=|x\rangle\langle x|,\ L_x=[n_x,\cdot]\), and \(R_0=(\eta+i[H_0,\cdot])^{-1}\) on Hilbert–Schmidt matrices. With the Hilbert–Schmidt pairing, retention equals
\[
 \eta\langle P,R_0\rho_o\rangle
 -\eta\sigma^2\sum_x\langle P,R_0 L_x R_0 L_x R_0\rho_o\rangle+\mathcal R,\qquad
 |\mathcal R|\le12\sqrt m(\sigma/\eta)^4 .
 \tag{10}
\]
The bound on the magnitude of the second term alone is \(2\sqrt m(\sigma/\eta)^2\). Escape follows by complement.

⟨1⟩1. On \(L^2(\mu;\mathcal S_2)\), where \(\mu\) is the standard product Gaussian law, the random commutator is multiplication by \(v_i-v_j\) on the matrix unit \(|i\rangle\langle j|\). Write \(B_v=-i\sigma\sum v_xL_x\), and \(R=(R_0^{-1}-B_v)^{-1}\). The direct-integral unitary conjugations are isometries, so \(\|R\|,\|R_0\|\le1/\eta\) by their Laplace transforms. The observable is \(\eta\langle P\otimes1,R(\rho_o\otimes1)\rangle\).

⟨1⟩2. On Gaussian degree zero, \(\|B_v\|\le\sqrt2\sigma\) into homogeneous degree one. On homogeneous degree one its norm into degrees zero and two is at most \(\sqrt6\sigma\). In fact each fiber sees a real linear Gaussian form \(g\) with variance at most two. Rotate Gaussian coordinates so \(g=\|g\|v_1\). For \(f=\sum a_jv_j\), \(\mathbb E|v_1 f|^2=3|a_1|^2+\sum_{j\ne1}|a_j|^2\). Sum the resulting bounds over matrix units. The clean resolvent preserves every chaos degree. Thus two insertions starting from either end with two clean resolvents cost at most \(\sqrt{12}\sigma^2/\eta^2\) in norm, for their adjoints as well.

⟨1⟩3. Expand the resolvent using \(R=R_0+R_0B_vR=R_0+RB_vR_0\). Two insertions from the left and then two from the right yield terms of orders 0 to 3 with clean resolvents and the remainder
\(R_0B_v R_0B_v R B_v R_0B_v R_0\).
On any finite patch this is an algebraic identity for every \(v\). Averaging is legitimate by Gaussian moments and the middle resolvent bound. The odd terms average to zero. \(\mathbb E[v_xv_y]=\delta_{xy}\) gives (10), and Cauchy–Schwarz with \(\|P\|_2=\sqrt m\) proves both estimates. On exhausting boxes the clean and random propagators on finite-support inputs converge at fixed time by the bounded-hopping expansion; Laplace integration gives strong convergence on finite-rank inputs and then by density on \(\mathcal S_2\). The random multiplication between the clean resolvents is bounded on each fixed finite chaos degree by the fiber argument. Thus these products also converge on their vacuum endpoints (equivalently embed boxes by decoupling their exterior). This identifies the infinite sum in (10) as the vacuum contraction, absolutely convergent as a bilinear form by Cauchy–Schwarz over the single-excitation site labels.

⟨1⟩4. An explicit sufficient threshold for absolute remainder \(\epsilon\) is \(\eta/\sigma\ge(12\sqrt m/\epsilon)^{1/4}\). In this Gaussian expansion the paired parameter is \((\sigma/\eta)^2\). The three values here are \(5.331481,533.1481,53314.81\) to the shown precision. Soft clean resolvents and the on-site interaction between the two branches enter together through \(L_x R_0L_x\). In a position representation such interactions tie **all** visits to each site. A large clock time \(1/\eta\) increases those denominators. Neither \(\sqrt\pi h^2\simeq0.3325\), nor the inverse localization volume, nor the IPR of a selected stationary ray supplies an asymptotic ordering of these terms at fixed benchmark disorder. No convergence of the all-orders series follows from the finite remainder. At large \(\sigma t\) and fixed hopping order the second coefficient is instead a boundary moment of the cone, and at large \(\ell\) the pivot fluctuations are a separate expansion.

### F. Which stationary displacement helps a tensor network?

**Statement.** Use the exact mean dwell for the least mean number in a displaced frame. A squeeze along the conserved quadrature gives an explicit dimension bound even for a coherent sum of histories.

⟨1⟩1. In \(L^2(d\mu)\) let \(a_x=\partial_{v_x},\ a_x^\dagger=v_x-\partial_{v_x}\). A single dwell \(l_x\) acts by \(e^{-i\sigma l_x v_x}\) on the vacuum 1. In the frame \(a_c=a_x+i\sigma s_x\) it has number distribution \(\operatorname{Pois}(\sigma^2(l_x-s_x)^2)\) because it is the normalized eigenvector of \(a_c\) with eigenvalue \(-i\sigma(l_x-s_x)\), and the number recursion gives the Poisson coefficients. Equivalently use basis vectors \(e^{-i\sigma s_xv_x}\operatorname{He}_n(v_x)/\sqrt{n!}\). For a real saddle ray set \(s_x=t|u_x|^2\). At the saddle dwell one state suffices. For all histories in \(0\le l_x\le t\), the extremal mean is \((\sigma t)^2\max(|u_x|^2,1-|u_x|^2)^2\). The minimizing constant reference is \(t/2\) for the minimax problem at a single site. This is a per-history calculation. Signed amplitudes cannot be added as Poisson probabilities.

⟨1⟩2. For the actual state \(U_t(v)o\), put \(K_x(t)=\int_0^t U_s(v)^* n_x U_s(v)\,ds\) and \(\mu_x=\int_0^t p_s(x)\,ds\). Differentiating the bounded rank-one variation of \(U_t\) by Duhamel gives \(\partial_{v_x}U_to=-i\sigma U_tK_x(t)o\), with norm at most \(\sigma t\). Hence its true local mean number is
\[
 n(c)=\sigma^2\mathbb E\|(K_x(t)-s_x)o\|^2
      =n(c_{\rm opt})+\sigma^2(s_x-\mu_x)^2,\quad c=\sigma s_x,\ c_{\rm opt}=\sigma\mu_x .
 \tag{11}
\]
Here \(\mathbb E\langle o,K_xo\rangle=\mu_x\) and \(0\le K_x\le tI\), so \(n(c_{\rm opt})\le\sigma^2\mu_x(t-\mu_x)\). This holds for the full joint quantum state and agrees with the dwell operator in the concurrent REPORT43 §4 (steps 7–8 of the local basis discussion).

⟨1⟩3. With \(a_{c,r}=\cosh r\,a_c+\sinh r\,a_c^\dagger\), set \(X=a_c+a_c^\dagger=v_x,\ Y=(a_c-a_c^\dagger)/i\). Conservation of the field marginal, \(\|U_t(v)o\|^2=1\) for every \(v\), gives \(\langle X^2\rangle=1\) exactly. Since \(X^2+Y^2=4a_c^\dagger a_c+2\), the squeezed mean is **exactly** \(\sinh^2 r+e^{-2r}n(c)\), including interference. Choose \(e^{4r}=1+4n(c)\), or substitute a proved upper bound for \(n(c)\). Keeping the first \(D\) levels has squared residual at most
\[
 \frac{\sqrt{1+4n(c)}-1}{2D}.
 \tag{12}
\]
This follows from the number-operator inequality \(\mathbf1_{N\ge D}\le N/D\) after the squeeze. In particular with a single-site midpoint reference \(n(c)\le(\sigma t/2)^2\) by the spectrum of \(K_x\), so dimension linear in \(\sigma t\) suffices for fixed discarded weight. For an Abel mixture use \(T=\log(1/\delta)/\eta\), the fixed centre \(T/2\), and the squeeze designed for the bound \((\sigma T/2)^2\) on \(t\le T\). Add \(\delta\) to (12) with this bound. This is a one-site projection certificate. For simultaneous site projections sum squared tails by the commuting projection union bound. Propagation through multiple truncation times requires adding the discarded **vector norms** as in BRIEF43. A change of basis at each site preserves intersite Schmidt ranks before truncation.

### G. Rare crossings and rare gaps

**Statement.** The spatial Abel rate is an optimization over energies and crossing laws. The long-time Abel correction selects the signed density of near-degenerate marks, with an explicit one-dimensional missing estimate for a leading equivalent.

⟨1⟩1. Write \(q_d(v)=\eta\int_0^\infty e^{-\eta t}\|\mathbf1_{x_1\ge d}U_to\|^2dt\) and \(Q=\mathbb E q_d(v)\). Reflection and rotation invariance after averaging give \(Q\le A_{d-1}\le4Q\). Applying a-abel-rate(c–e) at \(y=\eta/(2\sigma)\) gives
\[
 \lim_{d\to\infty}-d^{-1}\log A_{d-1}(\eta)
 =r^{\rm A}(h,y)=\sup_{n\ge1}-2n^{-1}\log(D_{\rm slab}Z_n)
 =\min_{E\in\mathbb R}\gamma_y(E)\ \ge 2\operatorname{arsinh}(\eta/(4J)).
 \tag{13}
\]
Here \(D_{\rm slab},Z_n\) are the joining constant and annealed slab boundary norm of a-slab, and \(\gamma_y(E)\) is the energy-resolved annealed attenuation in a-abel-rate(e). The energy variable in that node is in \(\sigma\)-units. The last inequality follows from (1). In particular \(\xi_{\rm A}=1/r^{\rm A}\) is well defined at fixed positive width. Equality to a fixed-disorder zero-width localization length of the plane is open.

⟨1⟩2. On the full product measure \(\mu\), \(0<Q\le1\) by the accepted slab floor and comparison. For any law \(\nu\ll\mu\) define the cost by relative entropy plus expected \(-\log q_d\), allowing \(+\infty\). Exactly
\[
 -\log Q=\inf_{\nu\ll\mu}\{\operatorname{Ent}(\nu|\mu)+\mathbb E_\nu[-\log q_d]\},
 \qquad d\nu_*=(q_d/Q)d\mu .
 \tag{14}
\]
Indeed the difference from \(-\log Q\) is \(\operatorname{Ent}(\nu|\nu_*)\ge0\), by convexity of \(s\log s\). Any mass on \(q_d=0\) gives infinite cost. The optimizer has bounded density and \(-q_d\log q_d\le1/e\). Dividing (14) by \(d\) and using (13) gives the large-distance action including entropy. A deterministic potential, viewed as a delta measure, has infinite entropy against the Gaussian law. A single optimal *neighbourhood* would require a rate estimate for the weighted crossing mass and its volume. On the chain the accepted ch-plateau and ch-marks give \(Q_d(\infty)\sim\mathfrak c_h\mathsf b^{d-1}/d^2\), \(\mathsf b=2Mh\,\lambda_{\max}(\Gamma)\), and a nondegenerate bridge-range fluctuation at scale \(\sqrt d\). This is an example of a variational spectral radius with extensive path entropy. It also concerns the plateau, a different order of limits. Neither its minimizing energy nor its bridge law has been transferred to the fixed-disorder plane.

⟨1⟩3. For \(m=|B_R|\), p-gap-measure(c) and p-moments(a) give \(\mathcal E_R=P_R(\infty)\delta_0+\psi(g)dg\) with real even \(\psi\) and \(\|\psi\|_1\le m\) (use the site variation bound by the mean of two return gap measures, each of mass one). Integrate its cosine transform against the Abel clock by absolute integrability. This gives
\[
 A_R(\eta)-P_R(\infty)=\int_{\mathbb R}\frac{\eta^2\psi(g)}{\eta^2+g^2}\,dg.
\]
At every disorder the contribution of \(|g|>\delta\) has absolute value at most \(m\eta^2/\delta^2\). For example, **if** \(|\psi(g)-c|\le H |g|^{1/2}\) a.e. on \(|g|\le\delta\), then
\[
 |A_R(\eta)-P_R(\infty)-\pi c\eta|
 \le\sqrt2\pi H\eta^{3/2}+(m/\delta^2+2|c|/\delta)\eta^2.
 \tag{15}
\]
Use \(\int(1+u^2)^{-1}du=\pi\), \(\int |u|^{1/2}(1+u^2)^{-1}du=\sqrt2\pi\) over the line (substitute \(u^2=v\) and the beta integral), and bound the constant-density tail by \(2|c|\eta^2/\delta\). Equation (15) specifies the hypothesis one would need for this particular linear correction. A logarithmic singularity can change the order. The result p-moments(b) states a conditional \(1/t\) instantaneous law under its own global regularity hypothesis. Instantaneous dephasing samples the entire Fourier transform and does not have the same positive Lorentzian cutoff. The effective p-rate(1–5) controls instantaneous convergence for \(h\le1/11.85\). For the benchmark p-pointwise gives qualitative convergence of the fixed finite retention complement.

⟨1⟩4. On a fixed patch with simple levels let \(g_{jk}=E_j-E_k,\ b_{jk}=u_j(o)u_k(o)\langle u_j,P u_k\rangle\) for the retention projection. The off-diagonal term of escape is the negative of that of retention. For any \(g\ne0\), \(\eta^2/(\eta^2+g^2)\le\eta/(2|g|)\). Cover all unordered level pairs by the \(N-1\) index cuts. The absolute inverse-gap bound f-cut(b)(2) summed over these cuts gives \(2\sum_{j<k}\mathbb E[|b_{jk}|/|g_{jk}|]\le(N-1)m^{3/4}M/\sigma\). Hence the claim of Summary 10 holds. After division by \(\eta\), every kernel tends to zero off the diagonal and dominated convergence with the same bound proves \(o(\eta)\). These estimates do not pass to infinite volume uniformly in \(N\). At the sampled radii, replacing the spectrum by just its diagonal terms overshoots at all three widths (§4).

## 4. Checks and benchmark computations

### 4.1 A sampling-free refutation on the infinite lattice at \(\eta=J\)

**PROVED, integer check.** At \(\sigma/J=2309/1000\) the physical-contour Gaussian approximation overpredicts \(A_{10}(J)\) by **more than \(0.00051439\)**, irrespective of finite-patch sampling.

⟨1⟩1. On the infinite clean lattice the Fourier symbol separates in the two coordinates. In \(J\)-units the one-dimensional amplitude at \(j\) is \(i^j J_j(2t)\), by expanding \(e^{it(e^{ik}+e^{-ik})}\) in its Fourier series. Thus the exact clean escape at time \(t\) is
\[
 P^{(0)}_{10}(t)=1-\left[J_0(2t)^2+2\sum_{j=1}^{10}J_j(2t)^2\right]^2.
\]
At rate 1 integrate \(e^{-t}P^{(0)}_{10}(t)\) on \([0,20]\) by its Taylor polynomial through degree 640. In the coefficient convention \(a_n t^n/n!\) the Bessel coefficients are \((-1)^{(n-j)/2}\binom{n}{(n-j)/2}\) for \(n\ge j\) of the matching parity, zero otherwise. Products are binomial convolutions. Each real-time derivative of order \(k\) of the probability has bound \(8^k\) by \(k\) commutators with \(\|H_0\|\le4\) and a projection of norm one. The derivative of order \(k\) of the weighted integrand is therefore bounded by \(9^k\) for \(t\ge0\). Taylor's theorem bounds the integrated error by \(20(180)^{641}/641!\). The omitted positive tail is at most \(e^{-20}\). The rational computation gives
\[
 0.00283788<A^{(0)}_{10}(J)<0.00283790 .
\]

⟨1⟩2. For the disordered lattice the concurrent REPORT43 §8 integrates the finite-time upper endpoints and gives \(A_{10}(J)\le0.002323478\), a tighter benchmark bound than the disorder-independent (1). We independently checked a version using only z-finite-time(b) at \(Jt=1,2,3\), ft-enclosure(a) thereafter through 9, and the trivial bound one beyond 9. If the increasing endpoint values are \(U_i\) at \(T_i=Jt_i\), integration gives \(U_1+\sum_i (U_{i+1}-U_i)e^{-T_i}\). Replace each exponential by \(1/\sum_{j=0}^{70}T_i^j/j!\), increasing the sum. The exact rational result is below \(0.00232349\). Subtracting these enclosures proves the displayed discrepancy. This certificate establishes an actual lattice error of the Gaussian approximation even though the stronger, sampled discrepancy below pertains to a patch.

### 4.2 Profiles and mode counts

The following profile entries are **deterministic floating point**, with existence certified separately in D. The normalized density in a complex row is \(|w_x|^2/\|w\|^2\) for reporting its spatial shape. The holomorphic saddle equations and the effective potential involve \(w_x^2\).

| \(\gamma/J\) | \(w_o\) | \(w_{(1,0)}\) | Centre density | IPR |
|---:|---:|---:|---:|---:|
| 0 | 2.728273 | 0.379589 | 0.921772 | 0.850944 |
| 0.5 | \(2.730766-0.099426i\) | \(0.378465+0.015628i\) | 0.922343 | 0.851980 |
| 0.05 | \(2.728298-0.009958i\) | \(0.379578+0.001573i\) | 0.921778 | 0.850954 |
| 0.005 | \(2.728273-0.000996i\) | \(0.379589+0.000157i\) | 0.921772 | 0.850944 |

The real root has action \(5.20388\) and normalized exterior mass \(1.40\,10^{-17}\) (floating point). This last number is an eigenfunction tail for a particular potential. Its replacement for a transport observable would omit the integral over centres, profiles, energies and pairs of levels. The matched projective branch on this patch has 1848 exact null directions and signature \((1848,1848)\) transverse to it. On the resolved straight eleven-hop pair there are eleven exact common-time zero modes and eleven positive normal eigenvalues. The smallest in hop-epoch coordinates is \(4\sigma^2\sin^2(\pi/24)\). These counts pertain to different integration variables.

### 4.3 Direct diagonalization

For each of 96 independent Gaussian \(43\times43\) squares, we also took its central \(31\times31\) square, always with open boundary and launch at the centre. We diagonalized each real symmetric matrix and formed
\[
 M_{jk}=u_j(o)u_k(o)\sum_{x\notin B_{10}}u_j(x)u_k(x),\qquad
 A^{(v)}_{10}=\sum_{jk} M_{jk}\frac{\eta^2}{\eta^2+(E_j-E_k)^2}.
\]
This follows by integrating the real part of each evolving spectral pair. \(\operatorname{tr}M\) is the sample plateau almost surely. We retained the full kernel across degeneracies in the clean calculation. All uncertainties below are sample standard deviations divided by \(\sqrt{96}\). Values at different widths or on the two sizes share draws.

| Width \(\eta/J\) | \(31^2\) sampled | \(43^2\) sampled | \(43^2\) bare Gaussian | Gaussian minus sampled \(43^2\) | Infinite clean |
|---:|---:|---:|---:|---:|---:|
| 1 | \(0.0000163065\pm0.0000008958\) | \(0.0000163065\pm0.0000008958\) | 0.00283788 | 0.00282157 | 0.00283789 |
| 0.1 | \(0.0193721\pm0.0009107\) | \(0.0198265\pm0.0009329\) | 0.455747 | 0.435921 | 0.503416 |
| 0.01 | \(0.134293\pm0.005620\) | \(0.161434\pm0.006812\) | 0.715580 | 0.554146 | 0.927401 |
| Plateau | \(0.205113\pm0.007864\) | \(0.295317\pm0.011224\) | | | |

Clean entries are deterministic floating point except for the separate enclosure in §4.1. For the last column, integrate the Bessel expression through \(40J/\eta\) in \(Jt\)-units with panels of width at most two and tail at most \(e^{-40}\) (quadrature rounding is uncertified). The Gaussian-to-sampled ratios on \(43^2\) are \(174.0,\ 22.99,\ 4.43\). At the three widths the means of the paired \(43^2-31^2\) differences are \(-2.95\,10^{-11}\pm3.77\,10^{-10},\ 0.0004544\pm0.0000543,\ 0.02714\pm0.00182\). The plateau difference is \(0.09020\pm0.00488\). The size effect at low width precludes reading off an infinite-volume answer from the sampling errors.

Keeping only the identical-level family would give the last row at **every** width. On \(43^2\) the off-diagonal interference required in addition has sampled mean \(-0.29530,\ -0.27549,\ -0.13388\). The gaps.py computation resolves these corrections further by the actual gap. The signs of individual marks may differ.

| \(\eta/J\) | \(0<\lvert g\rvert \le\eta\) | \(\eta<\lvert g\rvert \le4\eta\) | \(\lvert g\rvert >4\eta\) |
|---:|---:|---:|---:|
| 1 | \(-0.29525\pm0.01122\) | \(-0.0000500\pm0.0000266\) | \(0.00000022\pm0.00000049\) |
| 0.1 | \(-0.27241\pm0.01032\) | \(-0.003127\pm0.000255\) | \(0.0000471\pm0.0000072\) |
| 0.01 | \(-0.10458\pm0.00415\) | \(-0.02788\pm0.00121\) | \(-0.001419\pm0.000070\) |

All gap-bin entries are sampled on \(43^2\) with one standard error. Each draw's three bins plus its plateau reproduce the independent direct sum within \(10^{-10}\). At the smallest width about 78% of the net correction comes from gaps within one clock width, and 21% from the next three widths.

The gap bins diagnose the same-level approximation on the disordered sample. The bare Gaussian discards the entire quartic from (4), including localized eigenvector formation and correlations across repeated visits. There is no basis-invariant assignment of its total transport error to an individual clean mode. The counts in C and the measured off-diagonal terms distinguish small resolvent denominators from exact symmetry modes.

### 4.4 What the stationary frame actually saves

For a single history on the launch site the number of displaced levels needed for discarded weight at most \(10^{-3}\) is \(1+\mathrm{PoissonQuantile}_{0.999}(\sigma^2(l_o-s_o)^2)\). The table gives worst-case counts over \(0\le l_o\le t\), evaluated in floating point. The time \(t=1/\eta\) is the mean Abel time. The clock includes longer histories.

| \(Jt\) | Fixed Hermites | Centre at localized \(0.921772t\) | Centre at \(t/2\) |
|---:|---:|---:|---:|
| 1 | 15 | 13 | 7 |
| 10 | 607 | 521 | 171 |
| 100 | 54031 | 45960 | 13688 |

Under the stronger hypothesis \(|l_x-t|u_x|^2|\le\Delta\), the same formula uses \(\sigma\Delta\) in place of \(\sigma t\). For example, \(\Delta=1/\sigma\) requires six levels at \(10^{-3}\). This quantifies precisely the width of a dwell distribution for which the stationary displacement is economical.

On a separate 32-draw sample of open \(31^2\) squares we evaluated (11) at the launch. In the energy basis \(K_o(t)/t\) has entry \(u_j(o)u_k(o)e^{ia_{jk}}\operatorname{sinc}(a_{jk})\), \(a_{jk}=t(E_j-E_k)/2\), by exact time integration. Apply this matrix to \((u_k(o))_k\) to obtain the first two moments of the dwell operator. The optimal centre in the table is fitted on these draws. The entries are **mean occupations**, which give dimension bounds by (12). They do not measure the discarded Schmidt spectrum.

| \(Jt\) | Sampled \(\mu_o/t\) (one SE) | Fixed | Localized frame | Mean-dwell frame |
|---:|---:|---:|---:|---:|
| 1 | \(0.5099\pm0.0120\) | 1.995 | 1.514 | 0.609 |
| 10 | \(0.1601\pm0.0220\) | 32.49 | 328.15 | 18.82 |
| 100 | \(0.1024\pm0.0243\) | 2203.1 | 37439.5 | 1644.2 |

At \(Jt=10\) the estimated optimized squeezed occupations from (12)'s numerator are respectively \(5.22,\ 17.62,\ 3.87\). Dividing by \(10^{-3}\) gives conservative estimated level counts \(5222,\ 17622,\ 3868\) to roundoff. Actual optimal local dimensions require the one-site spectrum addressed by BRIEF44. At the launch the constrained deep state overcentres the field at the two longer times. For other sites (11) gives the exact penalty for using the same profile.

### 4.5 Reproduction

Run from the project root. The sampled scripts store raw per-realization values. The reported seeds are 451205 (escape and gap bins) and 4512 (dwell). The dense-diagonalization runs used the project's NumPy/SciPy environment at theory/large_t/exp2/raw/.venv. The rational checks also ran with system Python 3.12. All numerical jobs used niceness 10, one or two BLAS threads and less than 4 GB.

~~~sh
cd theory/large_t
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
nice -n 10 exp2/raw/.venv/bin/python -B scratch45/abel.py --radii 15 21 --count 96 --out scratch45/abel.csv
nice -n 10 exp2/raw/.venv/bin/python -B scratch45/gaps.py > scratch45/gaps.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 10 exp2/raw/.venv/bin/python -B scratch45/frame.py > scratch45/frame.txt
nice -n 10 python3 -B scratch45/profile.py > scratch45/profile.txt
nice -n 10 python3 -B scratch45/check.py
nice -n 10 python3 -B scratch45/clean_check.py
~~~

The analytic one-hop integral, Cartan determinant recursion and the isolated-bond resolvent provide independent normalization checks. On an isolated bond the exact Abel probability of the other endpoint is \(2J^2/(\eta^2+4J^2+\Delta^2)\), \(\Delta=\sigma(v_1-v_2)\), from its two eigenvalues and opposite marks. Putting \(K=\eta^2+4J^2\) gives the order-two expansion \(2J^2/K-4J^2\sigma^2/K^2\) with remainder between zero and \(24J^2\sigma^4/K^3\), by the elementary division of \(1/(K+\Delta^2)\) and \(\mathbb E\Delta^4=12\sigma^4\). This checks the sign and physical width in (10). All transport samples and profile computations in the report use two-dimensional patches.

## 5. What failed and what is there instead

The positive-width real-contour stationarity equation has a radial derivative of fixed sign. It cannot pick out the localized configuration hoped for in the brief. Complexifying the fields supplies an actual exponentially localized solution with an explicit mode count, selected by fixing a remote energy. Its centre has a large overlap with the launch and negligible weight in the exterior. Assigning that configuration a one-loop transport weight would require selecting its integration cycle and integrating over physical energies and collective coordinates. Its determinant alone supplies none of those weights.

In time the degeneracy has geometric content. For example, even with no revisits a common residence can slide along the whole time simplex, and adjacent hop-epoch differences share a Gaussian increment. An onsite rate determined from just one hop loses this correlation. After angular resummation the full-support identical-level saddle retains a continuum of intensity profiles. The exact collective measure gives an observable plateau. For positive width the additional signed gap response is large on the tested square, and at narrow widths the patch boundary affects its size.

The commutator certificate in (1) requires no saddle or distributional input and controls the entire lattice at width \(J\). Combining the benchmark time envelopes with the clean integer integral also excludes the bare Gaussian prediction at that width. The two narrower infinite-lattice escape values, a global steepest-descent decomposition and a sharp plateau-approach law at \(\sigma/J=2.309\) remain undetermined here.

## 6. What to do next

1. **Subjective odds 0.75.** Test the cubic beyond the single real part \(-8J\) by continuing its rational root balls towards the band and following the longitudinal gap and the retarded/advanced soft block. An explicitly identified contour carrying the marked two-energy integral is the acceptance criterion for assigning a transport weight. My odds that one remote-energy branch by itself gives \(0.01\) accuracy at all three widths are below 0.05.
2. **Subjective odds 0.65.** At the intermediate width \(0.1J\), adapt the displacement to a measured or bounded mean dwell and use the exact conserved-quadrature squeeze (12). Compare actual one-site discarded weights and boundary Schmidt weights at equal cost. A reference fitted to one conditioned rare eigenstate failed the mean-occupation test at the launch.
3. **Subjective odds 0.4.** For the rare-crossing problem, try a tilted Gaussian *law on a strip* in (14) and retain entropy per unit length. Compare its bound with the slab norm in (13). A strict improvement over the existing bracket at a specified \(h,y\) would test optimal crossing without presupposing a single path. For late times a separate measurable target is a bound on the signed mass \(\int_{-\delta}^{\delta}\psi\) uniform in increasing patch size. Sampled level counts without their marks cannot determine (15).
