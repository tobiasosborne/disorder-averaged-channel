# Report 43. Gaussian disorder as a local tensor network

## Summary

1. **PROVED.** The one-particle Gaussian dilation has conserved site coordinates, product initial data and a local circuit limit. Its particle–field entropy is at most \(\log_2 N\) on an \(N\)-site patch. Escape is one product observable in this circuit. The entropy bound concerns the particle register.
2. **PROVED.** The two-resolvent Gaussian average is an exactly normalized two-dimensional graded tensor integral, absolutely integrable coefficient by coefficient at positive imaginary heights. Equation (2) and its integration convention specify the site, edge and mark tensors. In the equal-energy zero-regulator action the Gaussian weight preserves the global indefinite isometry. The cone tip contributes to the strong-disorder limit.
3. **PROVED.** Patch, local-basis, energy-window and spatial row-truncation errors have separate explicit bounds. Equation (9) gives a finite prescription for the Abel average, including amplification of each certified absolute discarded norm. Equation (11) gives the finite-time circuit counterpart.
4. **PROVED.** The fixed number basis has an exactly Poisson occupation law for a single dwell. The uniform approximate dimension of the one-parameter dwell family grows linearly in its length at fixed accuracy. A bounded interval grid for the conserved coordinate gives a certified full-dynamics alternative. A displaced and squeezed basis gives a linear upper bound even for a coherent sum of paths. Equations (12)–(16) treat all four candidates in the addendum.
5. **PROVED.** Across a matching cut the Schur data are two boundary matrices and two marked vectors. At real energy the chain's weighted projective transfer and the strip's symplectic transfer have different state spaces from the positive-height cavity law. Group dimension alone gives no complexity lower bound.
6. **PROVED.** For \(\sigma/J\ge11.249903\), equation (18) gives an explicit absolute Schmidt-tail bound for a marked resolvent, uniform in the size of the surrounding lattice. It uses confinement to truncate *dynamics*, then a finite ancilla representation. At zero hopping the return has rank one. The along-row Schmidt tail of the graded integral remains undetermined.
7. **PROVED.** Gaussian smoothing of the two-energy integral recovers the instantaneous escape uniformly up to a stated time with explicit errors. A positive-real-width inversion using increasingly many Abel widths also has a certified error, equation (20).
8. **PROVED.** At \(\sigma/J=2.309\), \(0\le A_{10}(J)\le0.002323478\). This is an evaluated sampling-free consequence of earlier finite-time endpoints. At widths \(0.1J,0.01J,0.001J\) the same test gives upper endpoints \(0.515253234,0.935186860,0.993265433\).
9. **ESTIMATE.** A fully specified dense fallback for the fixed-energy construction costs roughly \(10^{4214}\) scalar operations even at width \(J\). Section 8 gives all four sizes and what was counted. These deliberately loose sufficient cutoffs do not predict the rank an adaptive calculation will observe.
10. **CONJECTURE (subjective odds 1 in 2 for the precise formulation in §9).** At fixed positive height and finite localization length the spatial row state in a fixed local representation has width-independent approximate Schmidt rank per cut. Stability of contraction must also be checked to obtain a useful error in escape.

These are author proofs submitted for verification by a referee of a different model. The report adds no accepted node to the record.

## 1. Notation

| Symbol here | Convention |
|---|---|
| \(o,B_R,P_R,h,G\) | Dictionary conventions, in particular \(G(z)=(H-z)^{-1}\). |
| \(\eta,b\) | Physical exponential-clock rate and resolvent height, \(b=\eta/2\). The dictionary's half-plane width in disorder units is \(b/\sigma\). |
| \(N,M_e,W\) | Number of sites, undirected edges and row width of the finite patch. \(M\) still denotes the maximum standard Gaussian density. |
| \(l,l'\) | Physical dwell times. In commuting field integrals \(r=|\phi|^2\) has the units of time. |
| \(d_{\rm loc},D,\chi\) | Local basis dimension, edge dimension, and boundary MPS bond dimension. A local moment basis in the energy integral and an ancilla basis in the dilation represent different variables. |
| \(\xi_{\rm loc}\) | Localization length in the conjecture, distinct from the dictionary's scaled time \(\xi\). |

In estimates involving sums of energies and pure numbers we first choose an energy unit and express all energies and inverse times as numbers in that unit (and rescale commuting and odd fields accordingly). The cost table uses \(J=1\).

## 2. Two exact networks

**Dilation and time network.** On a patch use \(L^2(\mu)=\bigotimes_yL^2(\rho(v_y)dv_y)\) with reference vector 1. On the plane use the product probability space, equivalently the incomplete tensor product with that reference vector. In flat Lebesgue coordinates on a patch the reference wavefunction is \(\sqrt{d\mu/dv}\).

⟨1⟩1. On the one-excitation subspace of occupation qubits the dilation is
\[
  \mathcal H=-J\sum_{y\sim j}^{\rm unordered}(S_y^+ S_j^-+S_j^+S_y^-)
       +\sigma\sum_y n_y v_y .
\]
The diagonal is the self-adjoint real multiplication operator on the joint site/disorder space on its maximal domain. The hopping is a bounded self-adjoint perturbation of norm at most \(4J\). Multiplication by any bounded function of any field coordinate commutes with the fibrewise propagator. This proves strong conservation, including for the spectral projections of the unbounded coordinates.

⟨1⟩2. The initial occupation string is occupied only at \(o\) and all field factors equal 1. In the fibre \(v\), the component at \(x\) after time \(t\) is \(U_{xo}(t;v)\), \(U=e^{-itH}\). Taking the field partial trace therefore gives the averaged state. Escape is the sum of squared component norms outside \(B_R\), or the expectation of the product of empty-site projections on \(B_R\). The Schmidt rank between particle and field is bounded by the dimension of the particle space, giving the entropy assertion; on the plane a finite effective support does not by itself give an exact rank bound.

⟨1⟩3. Explicit gates for a time slice of size \(s\) are the field-copy kernel \(\delta_\mu(v'-v)\delta_{nn'}e^{-is\sigma n v}\) (identity kernel w.r.t. \(\mu\)) and four successive matching layers, horizontal even/odd and vertical even/odd. On an edge the hopping gate is identity on \(00,11\) and \(\cos(Js)I+i\sin(Js)X\) on \(01,10\). Input and output are as in step 2. Contract ket and conjugate bra, identifying the two final field coordinates at each site. A trajectory pair then has the site tensor
\[
                    \exp[-\sigma^2(l_y-l'_y)^2/2].                 \tag{1}
\]
Indeed all field phases commute and the Gaussian characteristic function evaluates their product. In the slice circuit dwell times count occupied diagonal layers times \(s\). At \(s=t/n\to0\) each finite-field fibre on a finite patch converges by the product formula for bounded matrices (a one-step error quadratic in \(s\), telescoped \(n\) times). Unit norms permit dominated convergence. Equivalently the hopping Dyson series has simplex volume \(t^k/k!\), at most \(4^k\) walks of length \(k\) and coefficient \((iJ)^k\). It gives continuous dwell times, converges absolutely for finite \(t\), and extends to the plane by the same bound. Integrate the resulting probability against \(\eta e^{-\eta t}dt\) to get \(A_R\); interchange with the finite-time limit by domination by one. No absolute walk sum at infinite time is required.

**Fixed energies.** For \(z=E+ib_+,z'=E'+ib_-\), both heights positive, use two independent complex bosons and two independent odd pairs at each site. Write \(s=+1,-1\), \(E_+=E,E_-=E'\), \(B_{ys}=\bar\phi_{ys}\phi_{ys}+\bar\psi_{ys}\psi_{ys}\), \(C_{ij,s}=\bar\phi_{is}\phi_{js}+\bar\psi_{is}\psi_{js}\). Measures are \(d^2\phi/\pi\) and Berezin integration with \(\int\bar\psi\psi=-1\) per pair. Fix a row-major site order and within it the order of species and of barred/unbarred variables; use the exterior algebra multiplication rule (swapping odd factors changes sign).

⟨1⟩4. The integral of the product of the following tensors is \(F_x(z,z')=\mathbb E[G_{xo}(z)\overline{G_{xo}(z')}]\):
\[
 \begin{split}
 S_y&=\exp\{\sum_s(-b_s+is E_s)B_{ys}-\tfrac12\sigma^2(B_{y+}-B_{y-})^2\},\\
 H_{ij}&=\prod_s\exp[isJ(C_{ij,s}+C_{ji,s})],\\
 O&=(\psi_{x+}\bar\psi_{o+})(\psi_{x-}\bar\psi_{o-}).
 \end{split}                                                       \tag{2}
\]
For distinct sites the two local mark factors can be written \(-\psi_{x+}\psi_{x-}\) and \(\bar\psi_{o+}\bar\psi_{o-}\), both even. Alternatively insert the four mark factors in their displayed order, including for \(x=o\). This ordering together with the site order defines a graded contraction, or ordinary arrays with parity swaps \((-1)^{pq}\) when legs of parities \(p,q\) cross.

⟨1⟩5. Before averaging let \(K_s=b_s I+is(H-E_s)\). Diagonalizing the real symmetric \(H\) gives a complex Gaussian integral \(1/\det K_s\) by multiplying \(\int_0^\infty e^{-ku}du=1/k\), \(\Re k>0\). In the odd exponential saturation selects permutations of distinct row and column indices, with permutation signs and the chosen Berezin signs giving \(\det K_s\). Differentiating this polynomial with respect to \((K_s)_{ox}\) inserts \(\psi_x\bar\psi_o\) and yields \(\det K_s(K_s^{-1})_{xo}\). The unmarked integral is exactly 1 for each fixed field. The marked products give factors \(-iG(z)\) and \(+i\overline{G(z')}\), with total prefactor one. Gaussian averaging the common real potential at each site gives (2) by differentiating its characteristic function for the finitely many nilpotent powers. These computations justify the cancellation before any tensor is truncated.

⟨1⟩6. Absolute convergence holds at each finite volume. Before averaging, after extracting odd coefficients the integrand is bounded by a polynomial in the potentials times \(\exp[-\sum b_s|\phi_s|^2]\); all Gaussian moments exist. After averaging, the additional factors are polynomials in the radii times the same damping times a Gaussian of the difference of radii. Thus Fubini applies at fixed energies. A commuting bond in polar coordinates is \(e^{2isJ\sqrt{r_i r_j}\cos(\theta_i-\theta_j)}\); the coefficient of angular index \(m\) is \((is)^m J_m(2J\sqrt{r_i r_j})\), by multiplying the two oppositely directed exponential series and collecting powers. This integer counts directed excess, permitting repeated backtracking at fixed index. At a finite radius the series is absolutely convergent. We first cut the radii when truncating it. Odd hopping factors carry their own directed occupations. In the local-time cofactor version, the last-exit tree carries the missing part of the current, as in `e-tree` (b), `s-cofactor` (a,b). The differential cofactor of `f-measure` (a) includes the faces of the closed orthant. The positive-generator formula of `in-bhk` alone would omit the justification of imaginary hopping. The two fixed-time constraints and the same marks in `f-superfield` (b) give the time slice of this representation directly.

⟨1⟩7. With \(I=B_R\) (intersect the patch), either sum over exterior landings or use the finite complement:
\[
 A_R(\eta)=1-\frac b\pi\int_{\mathbb R}\sum_{x\in I}F_x(E+ib,E+ib)\,dE .        \tag{3}
\]
Indeed \(G(E+ib)o=i\int_0^\infty e^{(iE-b)t}U(t)o\,dt\); vector Plancherel gives (3) and integrated total mass one. The plane tensor integral means the limit of finite boxes with open edges. The time series of step 3 converges on finite time intervals to the infinite series since the finitely many short paths eventually fit. The positive-height transform then converges by the integrable bound \(e^{-bt}\); the two-entry product is bounded by \(1/(b_+b_-)\). For (3) use the time side or the uniform energy-tail bound below. This construction needs no infinite-dimensional Lebesgue integral. As \(\eta\downarrow0\), the Abel limit is \(1-\sum_{x\in I}\Pi_{xo}\), by the dictionary's Cesàro identity and integration by parts of the Abel mean of a bounded function with convergent Cesàro means.

⟨1⟩8. At equal real energies and zero heights the on-site interaction depends only on the indefinite form \(B_+-B_-\). Every site isometry preserves it, and edge terms impose the same isometry on endpoints of each edge. In complex-linear conventions this leaves the global boson body \(U(1,1)\) and the \(U(1,1|2)\)-type symmetry with the independent advanced odd dual convention of `f-superfield` (c). Nonzero positive damping, unequal energies, or the two individual fixed-time constraints break continuous branch mixing; insertions transform as sources. This is a symmetry of the unregulated action, without asserting convergence at zero height. The commuting zero set of the Gaussian exponent is \(r_+=r_-\); at zero radius both circles collapse. For example `f-obstructions` I(b) gives a tip contribution 1 on the body test \(e^{-r_+-r_-}\), with remainder \(-\tfrac12\int e^{-\sigma^2t^2 u^2/2-|u|}du\) in the scaled fixed-time calculation. Multiplying by the naive delta normalization diverges on that test. There is no derivation here of a fixed nonzero-norm sigma-model orbit.

## 3. A finite two-dimensional contraction with certified error

**Statement.** For \(L\ge R\), use \(B_L\), equal heights \(b>0\), \(|E|\le K\) and a requested absolute error \(0<\delta<1\) for one resolvent product. The following cutoffs give local error at most \(\delta\). They work also for \(|E'|\le K\) at the same height, with the modification of the energy polynomial specified below. All logarithms in bounds are natural. Tail constants are chosen for ease of replication.

⟨1⟩1. Put \(p=\max(1,2M_e)\), \(C=\exp[N(2(K+b)+4\sigma^2)+4JM_e]\max(1,b^{-1})^{2N}\). Choose
\[
 B=(\log C+\log(8N/\delta))/b,\qquad
 m=\lceil 2eJB+\log C+\log(8p/\delta)\rceil.                       \tag{4}
\]
Restrict both radii \(r=|\phi|^2\) per site to \([0,B]\). Use the coefficient \(\ell^1\) norm of the odd polynomial in a fixed monomial basis; it is submultiplicative because basis monomials multiply to zero or to a signed monomial. If \(q=r_+-r_-\), the odd part \(n=\bar\psi_+\psi_+-\bar\psi_-\psi_-\) has norm 2. Hence the full Gaussian has coefficient norm at most
\(\exp[-\sigma^2q^2/2+2\sigma^2|q|+2\sigma^2]\le e^{4\sigma^2}\).
Odd energy/height terms cost at most \(e^{2(K+b)}\) per site and odd hopping at most \(e^{4J}\) per edge. A mark has norm at most one. After the body damping is integrated in polar coordinates \(dr\,d\theta/(2\pi)\), the absolute mass is bounded by \(C\). A union over \(2N\) exponential radial tails gives cut error \(2NCe^{-bB}\le\delta/4\).

⟨1⟩2. On each edge and each species replace the commuting hopping exponential by its Taylor polynomial of total degree \(m\). Its separable terms have indices \(u,w\ge0,\ u+w\le m\), coefficients
\((isJ)^{u+w}/(u!w!)\) times \((\bar\phi_i\phi_j)^u(\bar\phi_j\phi_i)^w\). The net current satisfies \(|u-w|\le m\); this cutoff also controls large cancelling flows at fixed net current. For a real phase \(y\) the integral remainder gives error at most \(|y|^{m+1}/(m+1)!\). Since \(n!\ge(n/e)^n\) and \(n\log(n/a)\ge n-a\), this is at most \(\gamma=\exp[2eJB-(m+1)]\). Replacing all phases changes their product by at most \(p\gamma e^{p\gamma}\): telescope, using \(1+\gamma\) for each approximate factor. Thus the integrated cost is \(Cp\gamma e^{p\gamma}<\delta/4\).

⟨1⟩3. Each odd link factor is the product of four binomials \(1+isJ\bar\psi_i\psi_j\), one in each direction and species. The two endpoint monomials and scalar coefficient in each ordered term define the edge tensor; a coefficient may all be assigned to the first endpoint. Multiply the incident monomials, the on-site tensor and its assigned mark factors, integrate the angles and saturate the odd variables. Equivalently use graded contractions with the insertion order of (2). The resulting single-site functional acts on the basis \(\prod_s\bar\phi_s^{a_s}\phi_s^{c_s}\) with \(a_s+c_s\le4m\), times an odd monomial. Sufficient sizes are
\[
        D=16 {m+2\choose2}^2,\qquad d_{\rm loc}=16{4m+2\choose2}^2 .       \tag{5}
\]
On each species angular integration enforces \(a_s=c_s\). Each surviving monomial therefore requires one radial integral indexed by two nonnegative powers. Fermionic contraction can use a fixed left-to-right frontier order: pairing odd half-edges uses the sign of the permutation bringing their partners together. This is equivalent to graded tensor products of even edge factors; open mark lines can be carried as fixed-parity labels with a predetermined path of parity swaps.

⟨1⟩4. An elementary finite evaluation of each local moment is available. Keep \(e^{-b(r_++r_-)}\) in the measure. Replace only the on-site body \(e^y\), \(y=i(E r_+-E'r_-)-\sigma^2q^2/2\), by the Taylor polynomial through degree \(k\). Define
\[
 C_B=\exp[N(2(K+b)+2\sigma^2+2\log(1+2\sigma^2 B))+4JM_e]\max(1,b^{-1})^{2N}.
\]
The remaining on-site nilpotent factor has its \(q\)-dependent norm bounded by \((1+2\sigma^2 B)^2\) because \(n^3=0\). Put \(Y=KB+\sigma^2B^2/2\) for equal energies and \(Y=2KB+\sigma^2B^2/2\) for unequal energies. Choose
\[
                  k=\lceil eY+\log C_B+\log(16N/\delta)\rceil .           \tag{6}
\]
The integral remainder on the segment from 0 to \(y\), \(\Re y\le0\), costs at most \(e^{eY-(k+1)}=\beta\). The remaining product of truncated commuting bonds costs at most \(e^{p\gamma}\) before expansion into monomials. Thus the error of this replacement is \(\le C_B e^{p\gamma}N\beta e^{N\beta}<\delta/4\). Angular integration leaves ordinary powers of \(r_\pm\); the moment of degree \(a\) is \(a!b^{-a-1}[1-e^{-bB}\sum_{j=0}^a(bB)^j/j!]\), by integration by parts. These closed forms and exterior multiplication specify every entry without sampling. Directed enclosures can be obtained by interval arithmetic and increasing precision, with absolute arithmetic error budgeted separately. In particular (4)–(6) treat the oscillatory cancellations before charging individual link terms.

⟨1⟩5. For a finite network let \(T_j\) be the complete tensor of row \(j\) interpreted as a linear map on vertical legs. Contract successive rows starting from the scalar 1 and ending at a scalar. Take \(c_j\ge\|T_j\|_{2\to2}\); one explicit choice is the product of the Frobenius norms of the local tensors in the row. Indeed a single joining contraction is a matrix product after reshaping, bounded in Frobenius norm by the product of the two Frobenius norms. Building an open row from left to right has no self-contraction. Graded signs are isometries on regrouped homogeneous indices; alternatively bound by the nonnegative entrywise absolute tensors throughout. A finite dense Frobenius norm of the complete row also works. At truncation \(i\) of row \(j\), let \(\epsilon_{ji}\) bound the *absolute* sum of squares discarded in one canonical Schmidt decomposition of the current vector, with no renormalization. Then
\[
 D_{\rm row}=\sum_j\left(\prod_{\ell>j}c_\ell\right)\sum_i\sqrt{\epsilon_{ji}}
                                                               \tag{7}
\]
bounds absolute scalar error. In canonical form both environments are isometries, so dropping the singular values changes the vector norm by exactly the square root of the discarded weight. Telescope within each sweep; propagate the resulting row error by the **exact** subsequent row maps. This does not assume the SVD map is nonexpansive. A relative weight must first be multiplied by the squared pretruncation norm. Normalization factors must be restored. An interval-certified local residual norm, including arithmetic in an approximate SVD, can replace each square root. Errors in forming row entries or maps can instead be charged as local vector residuals against the exact row. Exact energies do not imply contractive rows.

⟨1⟩6. Two analytic cutoffs turn these scalar bounds into an Abel certificate. Put \(S_2=\sigma^2+4J^2\), an upper bound on \(\mathbb E\|Ho\|^2\) on every patch. For \(T>0\) the patch error is at most
\[
 D_{\rm box}=e^{-\eta T}+4\sqrt2\,(JT)^{L+1}/(L+1)!.                      \tag{8}
\]
Here the finite-time state error \(2\sqrt2(Jt)^{L+1}/(L+1)!\) is the explicit finite-square comparison used in the proof of node ft-costs (c), step ⟨2⟩1. It applies for each potential. Two unit states give a projected probability difference at most twice their distance, and the remaining exponential-clock mass is \(e^{-\eta T}\). The energy tail of the retention integral costs at most \(4S_2/K^2+4b/(\pi K)\): the total landing density is the root spectral measure convolved with the Cauchy density \(b/[\pi(u^2+b^2)]\), by summing squared resolvent entries in the spectral theorem. Root mass \(|\lambda|>K/2\) costs \(4S_2/K^2\); for the rest use \(\int_{|u|>K/2}b/(\pi u^2)du\). The retention density before its \(b/\pi\) multiplier has derivative bounded by \(2/b^3\), since \(\partial_EG=G^2\), \(\|G\|\le1/b\). With \(n_E\) equal midpoint cells, length \(\Delta=2K/n_E\), the integrated derivative bound costs at most \(2K\Delta/(\pi b^2)\).

⟨1⟩7. Form \(1-(b\Delta/\pi)\sum_{j,x\in I}\widehat F_{x,j}\), the sum running over all energy midpoints and all interior landings. With \(a_{\rm ar}\) an enclosure of residual scalar arithmetic error beyond (7), this estimate has absolute error at most
\[
 D_{\rm box}+\frac{4S_2}{K^2}+\frac{4b}{\pi K}
 +\frac{2K\Delta}{\pi b^2}
 +\frac{b\Delta}{\pi}\sum_{j,x\in I}(\delta+D_{{\rm row},x,j})+a_{\rm ar}. \tag{9}
\]
This follows by consecutive triangle inequalities from steps 1–6. Intersect with \([0,1]\). The same proof allows nonuniform energy cells and separate per-entry budgets. The use of the inside sum keeps the number of marked contractions independent of \(L\).

## 4. Local time-domain truncations and the site-basis addendum

**Hermite circuit.** Write \(v=a+a^\dagger\) on normalized probabilists' Hermites, \(a|j\rangle=\sqrt j\,|j-1\rangle\), as follows from their recurrence. Restrict each site to levels \(0,\ldots,d_0-1\). This replaces the field-copy phase by the matrix exponential of the compressed Jacobi matrix times \(-is\sigma n\).

⟨1⟩1. The error in the state for all \(t\le T\) is bounded by
\[
                          D_H=(\sigma T)^{d_0}/\sqrt{d_0!}.                 \tag{10}
\]
In the compressed unitary evolution let \(f_j(t)\) be the norm on total occupation at least \(j\). Across its entrance from total occupation \(j-1\) the coupling norm is \(\le \sigma\sqrt j\): particle position labels are orthogonal and only the oscillator at the particle is raised. Duhamel with unitary motion internal to the upper subspace gives \(f_j(t)\le\sigma\sqrt j\int_0^t f_{j-1}(u)du\), with \(f_0=1\). Iteration gives \((\sigma t)^j/\sqrt{j!}\). The exterior source of the whole cube can occur only when the occupied site's oscillator is at \(d_0-1\); its norm is bounded by \(\sigma\sqrt{d_0} f_{d_0-1}\). Duhamel from the embedded compressed solution into the full unitary gives (10). The identical argument gives (10) for a cutoff on *total* occupation at \(d_0-1\).

⟨1⟩2. The compressed potential has one-particle norm at most \(2\sigma\sqrt{d_0}\); each of the four hopping layers has norm at most \(J\). For \(n_t\) equal slices, the probability error of the finite circuit, including row compression, is bounded by
\[
 4\sqrt2(JT)^{L+1}/(L+1)!+2D_H+
 \frac{T^2}{n_t}(12J^2+16J\sigma\sqrt{d_0})+D_{\rm row}+a_{\rm ar}.      \tag{11}
\]
For bounded self-adjoint \(A,B\), differentiating the product approximation and integrating the identity for \([A,e^{-iuB}]\) bounds its one-step error by \(s^2\|[A,B]\|/2\). Iterate over layers, bound pair commutators by twice the product of their norms, telescope through unitary steps, and double for the probability. For the last term of (11) group each site's ket/bra time gates and measurement into a spatial tensor, splitting each two-site gate in the matrix-unit basis across its sites (coefficient the corresponding gate entry). Apply (7) to these rows. Step operators preserve particle number; the norm estimates need only the one-particle sector. For an Abel computation in this representation, add \(e^{-\eta T}\) and integrate over the finite interval; using exact exponential masses in cells of width \(u\) costs at most \(8Ju\) for the time quadrature since \(\|[H,\mathbf1_{B_R}]\|\le8J\). Errors (11) at the quadrature points are averaged with their positive weights.

**(a) Conserved coordinate and effective bandwidth.**

⟨1⟩3. A dwell of dimensionless length \(s=\sigma l_y\) gives the unit vector \(g_s=e^{-isv}\) in \(L^2(\rho)\). Its Hermite coefficients are \(e^{-s^2/2}(-is)^j/\sqrt{j!}\), from the Hermite generating function or integration against a translated Gaussian. Occupation has mean and variance \(s^2\); Chebyshev gives at least \(1-4/s^2\) of its weight in \([s^2/2,3s^2/2]\). A fixed number basis starting at zero therefore needs quadratically many levels for a long dwell. The span for all \(0\le s\le S\) has **infinite exact dimension** for \(S>0\): a finite linear relation of distinct exponential functions vanishing Gaussian-a.e. vanishes everywhere and differentiation through order one less than their number gives a nonsingular Vandermonde system. For uniform absolute vector error \(\varepsilon\) the best dimension satisfies
\[
 \frac{(1-\varepsilon^2)(1+\lfloor S/2\rfloor)}{1+2/(e^2-1)}
 \ \le d_{\rm eff}\le 1+\lceil S/\varepsilon\rceil .                       \tag{12}
\]
The upper bound uses a dwell mesh since \(\|g_s-g_{s'}\|^2=2(1-e^{-(s-s')^2/2})\le(s-s')^2\). At the test points \(0,2,4,\dots\) the Gram row sums are at most \(1+2\sum_{j\ge1}e^{-2j}\). Any rank-\(d\) projector captures at most \(d\) times this operator norm in the sum of the tests' squared norms, while success requires at least \(1-\varepsilon^2\) per test.

⟨1⟩4. For the **whole dynamics** one concrete conserved-coordinate discretization cuts at \(|v|\le V\) with \(m_v\) equal cells per site. Use midpoint potentials, exact Gaussian bin masses and omit the Gaussian tail. Then
\[
       D_{\rm prob}\le 2N e^{-V^2/2}+2\sigma TV/m_v .                      \tag{13}
\]
On the retained product cube the operator perturbation has norm at most \(\sigma V/m_v\), so Duhamel costs that times \(T\) in state norm. The complement costs its probability. This proves linear dimension in \(\sigma T\) at fixed precision and box. It uses no cancellation estimate for sums of paths. For a unit-vector version keep tail cells (or clip to a midpoint) on the whole product space; the squared state difference on bad configurations is at most four, giving norm error \(\sigma TV/m_v+2\sqrt{2Ne^{-V^2/2}}\). This cubature is the site register in the time circuit and can replace (10); its compressed potential norm is bounded by \(\sigma V\).

⟨1⟩5. A sharper *frequency grid* theorem explains the sinc/Nyquist suggestion. At fixed other fields the unweighted walk amplitude is a Fourier transform of a finite complex measure of support \(0\le s\le \sigma T\) (either sign convention for the transform), by the time-simplex expansion. The pair frequency has \(|s|\le S=\sigma T\). Multiplying by the square root of a Gaussian in flat coordinates destroys compact Fourier support. On a grid \(v_j=j\Delta_v\) with weights \(\Delta_v\rho(v_j)\), the infinite-grid characteristic function equals \(\sum_{k\in\mathbb Z} e^{-(s-2\pi k/\Delta_v)^2/2}\): periodize the Gaussian in frequency, integrate its Fourier coefficients over one period, and use their absolute summability. If \(F=2\pi/\Delta_v>S\), the error on \([-S,S]\) is bounded by
\[
 a=2e^{-(F-S)^2/2}/(1-e^{-(F-S)^2/2}).
\]
Indeed \(kF-S\ge k(F-S)\) for \(k\ge1\). For \(|j|\le m_g\), monotone Gaussian tails cost at most \(2e^{-(m_g\Delta_v)^2/2}\) (compare the omitted sum to the integral starting at \(m_g\Delta_v\)). Normalize the positive retained weights. The normalization changes the characteristic function by at most the unnormalized mass error, hence uniform one-site error at most \(u=2[a+2e^{-(m_g\Delta_v)^2/2}]\). On the finite box, both normalized and exact factors are bounded by one; telescope (1) over sites and use the absolute two-walk sum to bound the probability error by \(Ne^{8JT}u\). This explicitly tests \(\Delta_v=\pi/S\), and also gives a safe oversampling and tail prescription at small \(S\). Merely counting Nyquist points ignores periodization, truncation and the norm in which the packet is used. Alternatively Gaussian quadrature with \(d_g\ge2\) nodes has uniform one-factor error at most \(2(S^2/2)^{d_g-1}/(d_g-1)!\). Subtract the Taylor polynomial of degree \(2d_g-3\) and apply moment exactness through degree \(2d_g-2\) to bound both remainders. This is a quadratic sufficient scaling, with no universal sharp prefactor asserted.

**(b) Optimal site basis.**

⟨1⟩6. For an exact state let \(\rho_y\) be the reduced state of oscillator \(y\). Its exact kernel in the \(L^2(\rho)\) convention is
\[
  \rho_y(v,w)=\int\sum_x U_{xo}(t;v,v_{\ne y})
        \overline{U_{xo}(t;w,v_{\ne y})}\,d\mu_{\ne y}.
\]
It is positive trace class, with trace one, being the partial trace of a unit vector. The best \(d_y\)-dimensional subspace has squared residual \(r_y=\sum_{j>d_y}\lambda_j(\rho_y)\) (eigenvalues in decreasing order, numbered from one). In the eigenbasis the capture by any rank-\(d_y\) projector is a sum of the eigenvalues with coefficients in \([0,1]\) summing to \(d_y\), maximal by putting the weight on the largest. At one instant, independent site truncations lose squared norm at most \(\sum_y r_y\) by the union inequality for commuting projectors. For adaptive updates at several times apply the **current** preprojection tail at each update and add the vector residual norms through subsequent unitary gates. This gives a certificate for any chosen or learned site basis if its losses are enclosed. A spectrum estimated by sampling gives no such enclosure.

⟨1⟩7. There is also a radial bound requiring no reduced-state diagonalization. Define \(D_y(t)=\sigma\int_0^t U_{\mathcal H}(u)^*n_y U_{\mathcal H}(u)du\), with \(U_{\mathcal H}\) the joint unitary and initial vector \(\Omega\). Then \(0\le D_y(t)\le\sigma t I\) and
\[
  1-\lambda_1(\rho_y)\le 1-\langle0|\rho_y|0\rangle
   \le \|D_y(t)\Omega\|^2
   \le \sigma^2\left(\int_0^t \sqrt{p_u(y)}du\right)^2 .                  \tag{14}
\]
Indeed \(U_{\mathcal H}^* a_y U_{\mathcal H}=a_y-iD_y(t)\) on the initial vacuum, by the commutator with \(a_y\). More explicitly on Gaussian \(L^2\), \(a_y=\partial_{v_y}\); bounded perturbation Duhamel gives \(\partial_{v_y}U(t)o=-i\sigma\int_0^t U(t-u)n_yU(u)o\,du\), whose norm is finite. The same identity for \(a_y^\dagger=v_y-\partial_{v_y}\) has the opposite sign. Mean occupation bounds all nonvacuum weight, proving (14). At distance \(j=|y|_\infty\ge1\), \(\sqrt{p_u(y)}\le \min(1,(Ju)^j/j!)\). For a half-plane at distance \(j\), the source entering from the preceding plane has norm at most \(J\) times the norm in the half-plane at distance \(j-1\); iteration of the integral inequality from the initial state proves this bound. Thus the last expression in (14) is at most \(\sigma^2\min(t,J^jt^{j+1}/(j+1)!)^2\). In the certified disorder range of §5 one can instead use \(\sigma^2t^2\min(1,\mathcal U\nu^{j/2})\). These are upper envelopes on the site spectrum by distance and time; empirical spectra are the separate BRIEF44 experiment.

**(c) Displaced and squeezed Hermites.**

⟨1⟩8. In the frame whose annihilator is
\(a_{r,c}=\cosh r\,(a_y+ic)+\sinh r\,(a_y^\dagger-ic)\), keep the lowest \(d_y\) number eigenstates. This canonical oscillator can equivalently be obtained by a momentum translation and a dilation of the real coordinate in the flat Gaussian wavefunction convention. For a single dwell \(s\) the mean number is \(\sinh^2 r+e^{-2r}(s-c)^2\) by applying the annihilator to the coherent vector. With \(r=0\) the whole occupation law is Poisson of mean \((s-c)^2\). At \(c=S/2\) this reduces the worst squared displacement by four while its order remains quadratic. For the **actual joint state**, step 7 gives the squared projection error bound
\[
   \frac1{d_y}\left(\sinh r+e^{-r}\|(D_y(t)-c)\Omega\|\right)^2 ,
       \qquad r\ge0.                                                       \tag{15}
\]
The two contributions come from the single raised initial vacuum and the integrated occupation; the triangle inequality permits arbitrary interference. Use \(c=\langle D_y(t)\rangle=\sigma\int_0^tp_u(y)du\) to minimize the second norm; its square is then at most \(c(\sigma t-c)\), by \(D_y^2\le\sigma tD_y\). Alternatively \(c=S/2,\ S=\sigma t\), gives norm \(\le S/2\) without any dynamics. For any upper bound \(A\) on this norm choose \(e^{2r}=\sqrt{1+4A^2}\). Bounding the square in (15) by twice the sum of squares gives residual squared at most \((\sqrt{1+4A^2}-1)/d_y\); this follows by substituting the stated \(r\) into \(2(\sinh^2r+e^{-2r}A^2)\). Thus even a deterministic squeezed frame has linear sufficient dimension at fixed one-site accuracy. Equation (15) concerns projection at specified times. Evolving indefinitely with a moving truncated Hamiltonian would also require its residual or the explicit projection schedule of step 6.

**(d) Width and local dimension.**

⟨1⟩9. The exponential clock allows a **soft** cutoff. For a probability tolerance \(0<\alpha<1\), take
\[
 T=\eta^{-1}\log(1/\alpha),\quad V=\sqrt{2\log(2N/\alpha)},\qquad
 m_v=\max(1,\lceil2\sigma TV/\alpha\rceil).                              \tag{16}
\]
The tail plus the conserved-grid probability error is at most \(3\alpha\), apart from the patch and contraction terms. For the time-mixture of reduced states use the fixed frame \(c=\sigma T/2\), \(A=\sigma T/2\), and the associated squeeze of step 8 for every \(t\le T\). The lost local weight is at most \(\alpha+(\sqrt{1+(\sigma T)^2}-1)/d_y\). For a resolvent amplitude with height \(b\), the corresponding clock in the amplitude integral is \(b e^{-bt}\), and projection residuals are in **norm**, so use \(T=b^{-1}\log(1/\alpha)\), not (16)'s shorter clock. There is no hard \(\sigma/\eta\) band edge. Even at \(J=0\) the return \(1/(\sigma v-z)\) has a one-sided exponential transform with unbounded frequency support. All these estimates retain control as functions of the target error.

## 5. What boundary data and what entanglement?

**Schur identity and chain transfer.**

⟨1⟩1. Cut a finite rectangle across \(W\) matching links, with \(o\) on the left and \(x\) on the right. Let \(G_L,G_R\) be the two insulated resolvents, \(P_L,P_R^{\partial}\) the coordinate restrictions to the facing sites (write \(P_R^\partial\) to avoid confusion with escape), and \(g_i\) their boundary compressions. Set \(b_L=P_LG_Lo,\ a_R=P_R^\partial G_R x\). At any upper-half-plane \(z\),
\[
             G_{xo}=J a_R^t (I-J^2g_L g_R)^{-1}b_L.                      \tag{17}
\]
The equations for the two components of the forced solution are \(u_L=G_L(o+JP_L^*P_R^\partial u_R)\), \(u_R=JG_R(P_R^\partial)^*P_Lu_L\). Substitution gives (17), using transpose from complex symmetry. A nonzero vector in the kernel of the displayed inverse denominator would reconstruct a nonzero homogeneous solution of \((H-z)u=0\); self-adjointness excludes it. For a general cut insert the actual rectangular hopping map at both occurrences. For the product of two resolvents at different energies the pair of boundary data must have its **joint** law on each half; independent halves may be drawn independently.

⟨1⟩2. On adding a site to a chain the new last diagonal entry is \(g_{\rm new}=(\sigma v-z-J^2 g_{\rm old})^{-1}\); the propagated marked entry acquires the factor \(Jg_{\rm new}\). This follows by eliminating the old block. At a real energy in disorder units the eigenfunction recursion is \((u_{j+1},u_j)=((v_j-E)u_j/h-u_{j-1},u_j)\), yielding the projective ratio recursion \(x_{j+1}=(v_j-E)/h-1/x_j\) for \(x_j=u_j/u_{j-1}\). The transition density is \(h\rho(E+h/x_j+hx_{j+1})\). The reciprocal change of variable coupled to its half-density weight \(1/|x|\) gives the interior factors in node u-transfer (d); that node explicitly gives the endpoint terms and additional normalization weight for squared marks. In angle and log-length coordinates each matrix sends the angle to its projective image and adds \(\log\|\mathsf A e_\theta\|\) to the length coordinate. Node ch-local, cylinder-walk definition, uses the tilted and Doob-transformed angular kernel and its killing factors. These marked transfers originate from the same recurrence. Even at width one the unweighted law of one complex diagonal entry alone does not propagate arbitrary marks.

⟨1⟩3. On a strip the Riccati step replaces the scalar denominator by the new row Hamiltonian minus \(zI+J^2 g_{\rm old}\), then takes a matrix inverse. The boundary matrix is complex symmetric with positive imaginary part at \(b>0\). Its ambient real dimension is \(W(W+1)\); the real symplectic transfer group dimension \(W(2W+1)\) of node q-rate is that of a **different object**, a full real-energy transfer matrix. A single random row depends on only \(W\) Gaussian inputs. Direct gridding of many independent matrix coordinates can be expensive, but group dimension gives neither full support of this positive-height law nor an exponential lower bound on algorithms. The boundary vectors in (17) are also needed, including on the chain when the marks are in the interior.

**An absolute Schmidt-tail theorem.**

⟨1⟩4. Consider \(G_{xo}(z;v)\) as a vector in \(L^2(\mu_L)\otimes L^2(\mu_R)\) across any partition of the Gaussian sites. Its singular values are those of the associated Hilbert–Schmidt integral operator (complex conjugate one input space); best squared rank-\(q\) error is \(\sum_{j>q}s_j^2\) by orthogonal Schmidt decomposition. For \(J=0\) the return is a one-site function of rank one, the off-site entries vanish, the dilated time state is a product over sites and the unmarked spatial row factorizes. Particle–field entanglement, half-plane Schmidt spectrum of this function, and the Schmidt spectrum *along a row of open legs of (2)* have different bipartitions.

⟨1⟩5. Fix \(0<h\le1/11.249903\). Use the explicit constants of z-threshold (1),
\(s=12/13,\ h_0=1/11.25,\ c_s=2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi,\)
\(\alpha_h=c_sh^s[1-(1-.333664)\min(1,(h/h_0)^{2(1-s)})]\),
\(\nu=2.683139\alpha_h<1,\ S_h=4\cdot3^{54}/(1-\nu),\ \Gamma_h=c_sh^s/\alpha_h,\ \mathcal U=4M\Gamma_h S_h(4h+1)+4\).
For \(L\ge1\), let \(N_s\) be the smaller number of box sites on the two sides. Embed the box dynamics by uncoupling its boundary, leaving an independent exterior block. Duhamel using the **full** state as the forcing term bounds its rms difference from the embedded box vector by \(4Jt\sqrt{\mathcal U\nu^{L/2}}\): the bond difference has norm at most \(4J\) by the absolute row/column sums and only sees sites of radius at least \(L\). The full rms norm there is bounded by the square root of the uniform escape bound z-threshold (c) for \(R=L-1\). This proof uses neither a time-uniform *state* comparison nor spatial independence of returning paths. Node h-spatial (b,c) supplies the earlier plateau comparison and uniform confinement at \(11.85\); s-remainder (d,g) bounds a cavity response and an integrated plateau error. Neither is by itself an estimate of field entanglement.

⟨1⟩6. Compress the box to total Hermite degree \(d_0-1\). Every scalar particle component then uses at most \({N_s+d_0-1\choose d_0-1}=q_*\) monomials on the smaller side; group the coefficients of each such monomial on the other side. The integrated finite-box, finite-degree time vector up to \(T\) stays in the same subspaces. The following absolute bound on the infinite-volume marked function follows from steps 4–5 and (10):
\[
 b\left(\sum_{j>q_*}s_j(G_{xo}(E+ib))^2\right)^{1/2}
 \le e^{-bT}+4JT\sqrt{\mathcal U\nu^{L/2}}
                +(\sigma T)^{d_0}/\sqrt{d_0!}.                            \tag{18}
\]
Indeed omit the tail of the Laplace integral at cost \(e^{-bT}\) after multiplying by \(b\), and average the uniform errors of the two truncations over the remaining subprobability measure. For the marked time amplitude use the last two terms only. The analogous vector of all landings in the box has rank bounded by \(Nq_*\) by resolving the particle index and summing ranks. For any disorder one may replace the middle term by the finite-time state error preceding (8). For example to make the strong-disorder terms each \(\le u<1\), use \(T=\log(1/u)/b\), \(L\ge\max(1,\lceil 4\log(4JT\sqrt{\mathcal U}/u)/|\log\nu|\rceil)\), and \(d_0\ge\lceil e(\sigma T)^2+2\log(1/u)\rceil\) by the factorial bound. This proves an absolute approximate rank independent of additional cut width outside the chosen box. It can say very little about a **relative** Schmidt tail of a small Green function. Nor does it imply (7) has small residuals at low rank.

## 6. Recovering a time curve

**Two-energy formula with uniform error.**

⟨1⟩1. Take a frequency scale \(a>0\), \(k_a(s)=a e^{-a^2s^2/2}/\sqrt{2\pi}\), and \(c_t=\int_0^\infty k_a(t-u)e^{-bu}du\). For \(0\le t\le T\), \(c_t\ge c_*=\exp[-1/2-b(T+1/a)]/\sqrt{2\pi}\), by integrating from \(t\) to \(t+1/a\). With \(o\) the launch vector define the reconstruction
\[
 V(t)=\frac{-i}{2\pi c_t}\int_{-K}^K e^{-iEt}e^{-E^2/(2a^2)}
                                    G(E+ib)o\,dE .                        \tag{19}
\]
The uncut energy integral is \(\int_0^\infty k_a(t-u)e^{-bu}U(u)o\,du/c_t\) by the Gaussian transform. Its distance in disorder-averaged Hilbert norm from \(U(t)o\) is at most \(\sqrt{S_2}\sqrt{2/\pi}/(ac_*)\): the spectral theorem gives \(\|(U(u)-U(t))o\|\le|u-t|\|Ho\|\), then integrate \(|u-t|k_a\) over the line. The energy cut adds at most \(a^2 e^{-K^2/(2a^2)}/(\pi K b c_*)\), by the resolvent norm and the one-dimensional Gaussian tail. These bounds hold on a patch or on the plane, including \(t=0\).

⟨1⟩2. A midpoint mesh of width \(\Delta=2K/n_E\) adds at most \(K\Delta[(T+K/a^2)/b+1/b^2]/(2\pi c_*)\) in vector norm, by differentiating the integrand and using the maximal half-cell distance. Let \(u_*\) be the sum of the three vector errors. The retention probability from the discretized (19) costs at most \(2u_*+u_*^2\) in probability. Its squared norm projected to \(I\) is precisely a double sum of (2) with weights \(w_j\bar w_k\), \(w_j=-i\Delta e^{-iE_jt-E_j^2/(2a^2)}/(2\pi c_t)\). Add \(\sum_{j,k,x\in I}|w_jw_k|(\delta+D_{{\rm row},x,j,k})\), the finite-time part of (8) if using a patch, and arithmetic error. This gives a uniform certificate for the curve using the same two-dimensional network at unequal energies. Arbitrarily small error follows by choosing \(a\) large, then \(K\) large, then the mesh sufficiently fine and the rows sufficiently accurate. Rates and stopping bounds appear above. The normalized Gaussian convolution avoids an unregulated double Fourier inversion.

**Real-width inversion.**

⟨1⟩3. For \(t>0\) put \(t_0=t/\log 2\). If \(B_m=\int_0^1 y^m(1-y)^m dy=(m!)^2/(2m+1)!\), define
\[
 H_m(t)=B_m^{-1}\sum_{j=0}^m(-1)^j{m\choose j}
                \frac{A_R((m+j+1)/t_0)}{m+j+1}.
 \quad |H_m(t)-P_R(t)|\le
 \frac{16J t_0}{\sqrt{2m+3}}+\frac4{2m+3}.                               \tag{20}
\]
Changing variables \(u=-t_0\log y\) identifies the sum with the expectation of \(P_R(-t_0\log Y)\) for \(Y\) of beta density \(y^m(1-y)^m/B_m\). Integration by parts gives mean \(1/2\) and variance \(1/[4(2m+3)]\) from the factorial moments. On \([1/4,3/4]\) the time displacement is at most \(4t_0|Y-1/2|\); the escape is \(8J\)-Lipschitz by the bounded hopping commutator in §4. Outside that interval use unit error and Chebyshev. If the Abel inputs have errors \(e_j\), add \(B_m^{-1}\sum_j{m\choose j}e_j/(m+j+1)\). This can be very ill conditioned. At \(t=0\) the answer is exactly zero for \(R\ge0\). Four fixed positive widths cannot determine a general smooth probability curve: take five smooth bumps of disjoint compact time supports, find a nonzero vector in the nullspace of their four Abel integrals, and add a small multiple of the resulting combination to a smooth curve equal to \(1/2\) on their supports. This is an obstruction to inference from four data alone, without a model-specific estimate.

## 7. A Gaussian grid bound without the absolute path count

**PROVED.** For a physical site register in the time circuit, the finite positive uniform grid of §4(a) admits a stronger error bound than the path estimate. In particular for \(0<\varepsilon\le1\) set
\[
 V_*=\sqrt{2\log(16N/\varepsilon)},\quad F=\sigma T+V_*,\quad
 \Delta_v=2\pi/F,\quad m_g=\lceil V_*/\Delta_v\rceil .
\]
Use the \(2m_g+1\) nodes \(j\Delta_v,\ |j|\le m_g\), with weights proportional to \(\rho(j\Delta_v)\). Replacing all Gaussian sites by these registers costs at most \(\varepsilon\) in **escape probability**, uniformly through \(T\). The cost is \(1+2\lceil V_*(\sigma T+V_*)/(2\pi)\rceil\) levels. This bound applies before any time-step or boundary approximation.

⟨1⟩1. Fix every other potential real, and write \(f(v)=\langle o|e^{itH(v)}Qe^{-itH(v)}|o\rangle\) with \(Q\) the escape projector. Extend both matrix exponentials holomorphically using the same complex coordinate, without conjugating \(v\). For \(v=x+iy\), the two propagators have norm bounds \(e^{\sigma t(y)_+}\) and \(e^{\sigma t(-y)_+}\). In fact the derivative of squared solution norm is twice the expectation of the Hermitian part of its generator, bounded above by twice the corresponding rate times squared norm. Thus \(|f(x+iy)|\le e^{\sigma T|y|}\), uniformly in real spectator fields and volume. This single-site estimate retains the sign of the occupation projection.

⟨1⟩2. In Fourier convention \(\widehat g(\omega)=\int e^{-i\omega v}g(v)dv\), shift the contour for \(g=\rho f\) by \(-i\,{\rm sign}(\omega)q\). The vertical segments vanish as their real parts tend to infinity because of \(e^{-x^2/2}\) and the uniform strip bound. The Gaussian costs \(e^{q^2/2}\); choosing \(q=(|\omega|-\sigma T)_+\) gives
\[
                   |\widehat g(\omega)|\le e^{-(|\omega|-\sigma T)_+^2/2}.
\]
Periodize \(g\) with period \(\Delta_v\); the real-axis sum converges uniformly on a period by the Gaussian bound. Its Fourier coefficients are \(\widehat g(kF)/\Delta_v\) by integrating one period. The last display gives absolute convergence, hence evaluating the Fourier series at zero proves that the infinite-grid quadrature error is at most \(a\) of §4 step 5. On the real line \(0\le f\le1\). Tail omission and normalization contribute at most \(2e^{-(m_g\Delta_v)^2/2}\) and \(a+2e^{-(m_g\Delta_v)^2/2}\), respectively, the latter by taking \(f=1\) and bounding a normalized expectation by one. The total is at most \(2[a+2e^{-(m_g\Delta_v)^2/2}]\).

⟨1⟩3. Telescope the \(N\) one-coordinate integrations, keeping the already substituted measures positive and normalized. Every conditional one-site estimate is uniform, so the cost is at most \(2N[a+2e^{-(m_g\Delta_v)^2/2}]\). Put \(u=\varepsilon/(16N)\le1/16\). Then \(a=2u/(1-u)\) and the finite tail term is \(\le2u\), proving the claim. In (11) use this probability charge instead of \(2D_H\) and replace \(2\sigma\sqrt{d_0}\) in the potential norm by \(\sigma m_g\Delta_v\) (thus the last commutator contribution becomes \(8J\sigma m_g\Delta_v\)). The grid proof concerns averaged observables and does not identify a discrete-register wavefunction with the continuous one in vector norm. At width \(\eta\) put \(T=\log(1/\alpha)/\eta\) and add \(\alpha\) for the discarded clock tail. This log-accuracy grid is the more economical of the two uniform grids proved here.

## 8. Checks, certified benchmark endpoints and cost

**Evaluated certificate.** Let \(a=\eta/J\). Combine the monotone sequence of upper endpoints \(U_i\) for \(P_{10}\) at horizons \(t_i=Jt\) from ft-enclosure (a) with the earlier endpoints at 1, 2 and 3 and the all-time ceiling from z-finite-time (b). Use the exact decimal values in those nodes. Then
\[
                A_{10}(\eta)\le U_1+\sum_i (U_{i+1}-U_i)e^{-a t_i}.
\]
⟨1⟩1. Integrate the step function that takes the bound of its right endpoint on each interval and the all-time bound on the final ray. Collecting endpoint coefficients gives the display; they are nonnegative. Replace \(e^{-y}\) by \(1/\sum_{j=0}^{70}y^j/j!\), an upper bound for nonnegative \(y\). All inputs are rational and all endpoint arithmetic uses integers/fractions. Rounding upward gives the following absolute intervals, with the trivial lower endpoint zero.

| \(\eta/J\) | Certified interval for \(A_{10}(\eta)\) |
|---:|---:|
| 1 | \([0,0.002323478]\) |
| 0.1 | \([0,0.515253234]\) |
| 0.01 | \([0,0.935186860]\) |
| 0.001 | \([0,0.993265433]\) |

At width \(J\) the midpoint \(0.001161739\) has error at most \(0.001161739\). This uses time information through \(Jt=9\), including the coarser certified bounds after \(4.629085\). It does not evaluate a tensor network. A still cheaper calculation using just \(P_{10}\le0.002902765\) through \(4.25\) and \(P_{10}\le1\) thereafter already gives radius below \(0.009\) about the midpoint of the resulting interval.

⟨1⟩2. **Closed-form checks, only of identities.** For a one-site patch each unmarked integral is one and (2) with both marks equals the Gaussian mean of \([(\sigma v-E)^2+b^2]^{-1}\) at equal energy. Its energy integral times \(b/\pi\) is one. On an isolated bond with marks at opposite sites let \(D_v=\sigma(v_1-v_2)\), \(C_0=\sqrt{\eta^2+4J^2}\). The Schur expression is \(J/[(\sigma v_1-z)(\sigma v_2-z)-J^2]\), matching the cofactor obtained by saturating the two Grassmann copies. For the energy integral, partial fractions at the two real eigenvalues \(\lambda_\pm\) give opposite marks of magnitude \(J/(\lambda_+-\lambda_-)\). The diagonal terms of (3)'s exterior sum have clock factor one and the cross term has real clock factor \(\eta^2/[\eta^2+(\lambda_+-\lambda_-)^2]\). Their sum is \(2J^2/(C_0^2+D_v^2)\). Direct evolution of the traceless two-by-two matrix gives \(4J^2\sin^2(t\sqrt{D_v^2+4J^2}/2)/(D_v^2+4J^2)\), with the same Abel integral. Average the rational answer using \(C_0/(C_0^2+D_v^2)=\int_0^\infty e^{-C_0 s}\cos(D_v s)ds\) and \(\mathbb E\cos(D_v s)=e^{-\sigma^2s^2}\). The result is \(J^2\sqrt\pi\, e^{C_0^2/(4\sigma^2)}{\rm erfc}(C_0/(2\sigma))/(\sigma C_0)\), by completing the square. These checks fix the factor of two in the physical width and the sign of the cut-link formula.

**Cost at \(\sigma/J=2.309,\ R=10\) (ESTIMATE).** To make the numbers reproducible, take \(J=1,\ T=7/a,\ L=\lceil3T+10\rceil,\ W=2L+1,\ b=a/2,\ K=512+1000b,\ n_E=\lceil4K^2/(.001\pi b^2)\rceil,\ \delta=.001\pi/(2Kb\,441)\). These parameters in exact arithmetic make (9) smaller than 0.01 when \(D_{\rm row}=0\) and \(a_{\rm ar}\le.001\). In fact (8) costs at most \(e^{-7}+4\sqrt2e^{-10}\) by \(n\log(n/(eT))\ge n-eT\); the spectral tail is below .002 by \(K\ge512,\ b/K\le.5/1012\). The energy grid and local moments cost at most .001 each. The remaining margin could be allocated to certified row residuals. The floating-point table describes sizes; when instantiating the theorem one rounds the ceilings outward.

| \(a\) | \(L\) | \(\log_{10}d_{\rm loc}\), energy (5) | \(\log_{10}D\) | \(\log_{10}\chi\), dense cap | \(\log_{10}\) scalar work, dense estimate |
|---:|---:|---:|---:|---:|---:|
| 1 | 31 | 34.96 | 32.55 | 1,009 | 4,214 |
| .1 | 220 | 44.58 | 42.18 | 9,279 | 37,340 |
| .01 | 2,110 | 56.28 | 53.88 | 113,700 | 455,000 |
| .001 | 21,010 | 68.26 | 65.85 | 1,384,000 | 5,535,000 |

Here \(\chi=D^{\lfloor W/2\rfloor}\) suffices for *exact* MPS storage of any row vector on \(W\) vertical legs: each bipartition has at most that many basis vectors on its smaller side. The operation estimate uses a dense row map, counting \(441 n_E W^2 D^{2W+3}\) unit-cost scalar operations up to constant factors. For each of \(D^{2W}\) input/output strings a row is an open chain of \(W\) matrices of size at most \(D\); assembling and multiplying all rows gives this conservative count. Exact contraction can retain dense boundary vectors and skip their SVD. In this count each local moment table is reused. For example compute the coefficients of the bivariate polynomial (6) by successively multiplying by the fixed degree-two polynomial \(y\), collecting coefficients in a degree-\(2k\) array. This takes \(O((1+k)^3)\) operations; preparing all shifted radial moments for the at most \((4m+1)^2\) matched radial indices costs \(O((1+m)^2(1+k+m)^2)\) using precomputed monomial integrals. Multiplying by the fixed odd polynomial and constructing local arrays costs in addition \(O(D^4)\) operations per site up to absolute constants. Even charged per site per marked energy these polynomial setup terms are smaller in log scale than the displayed dense cost (the orders \(k\) are about \(1.93\,10^{15},1.47\,10^{20},1.06\,10^{26},1.03\,10^{32}\)). Required arithmetic precision, memory traffic and interval implementation are outside the unit-cost estimate. The count is a fallback size, with no inference about the measured minimal \(\chi\).

The **time-network** site register is much smaller. At the same horizons and boxes the grid in §7 at probability error .001 and (10) at probability error .001 give:

| \(a\) | \(JT\) | Gaussian grid scale \(V_*\) | Conserved-coordinate levels | Fixed Hermite sufficient levels |
|---:|---:|---:|---:|---:|
| 1 | 7 | 5.9944 | 45 | 726 |
| .1 | 70 | 6.6119 | 357 | 71,029 |
| .01 | 700 | 7.2631 | 3,755 | 7,101,325 |
| .001 | 7,000 | 7.8705 | 40,515 | 710,130,944 |

The last column uses \(\lceil e(\sigma T)^2+2\log(2000)\rceil\); the other uses the normalized discrete Gaussian grid with its two tails enclosed. These are sufficient dimensions for *different algorithms*, not measured optimum local ranks. The local reduction leaves the problem of compressing many simultaneously correlated site registers. For a cost scenario with measured (or assumed) row rank \(q\), a row MPO of bond at most \(D\) acting on an MPS of bond \(q\) has intermediate bond at most \(Dq\). Contracting each local MPO with the MPS by summing its input leg, then making a canonical SVD sweep, gives a conservative dense count \(O(441 n_E W^2 D^5(1+q)^3)\) for the energy-network contraction, plus the same local setup. Indeed an SVD/QR of the reshaped tensor has at most \(D^2 q\) rows and \(Dq\) columns in a single-site sweep; the input contraction uses at most \(D^5 q^2\) scalar products per site counted as multiply-adds. Applying this model with a guessed \(q\) does not certify its result. Only the residual test (7) determines whether a run qualifies. No large contraction was run.

**Reproduction.** From the project root run

    nice -n 10 python3 theory/large_t/scratch43/check.py

The first four lines are the rational Abel upper bounds in billionths. The middle tables are floating-point planning estimates. The last four lines independently certify the time-register level counts by rational inequalities. A positive exponential series verifies upper bounds on the logarithms, and alternating arctangent series in Machin’s formula bound the grid spacing constant. No sampled test enters the report.

## 9. What failed, precedent and next test

**The unresolved implication.** Finite particle escape length controls the source seen at a distant boundary. It does not identify the distribution of singular values along an open row of (2). The row map can be complex and nonnormal. Even scalar row maps with a factor \(K>1\) multiply an earlier error by \(K\); hard truncation errors cannot generally be added without the environment factors in (7). Nor can exponential decay of selected two-point functions alone establish the required Schmidt tail. The full finite-height integral exists before any leading row eigenvector or thermodynamic boundary vector has been constructed.

**A testable conjecture (odds 1 in 2).** Fix \(J,\sigma,b>0\), compact energy window and a homogeneous local discretization of (2), fixing its \(B,m,k\), the monomial coefficient assignment and index inner product. Use unmarked rows with open lateral boundaries and product lower boundary, or the same rows with the two paired site marks for one fixed landing. For parameter values with finite spatial localization length \(\xi_{\rm loc}\), conjecture that there are finite \(C,p>0\), depending on the local discretization, \(b\), energy window, model and \(\xi_{\rm loc}\), independent of strip width, row depth and horizontal bond, for which the **normalized nonzero** boundary vector has squared Schmidt tail at rank \(\lceil C u^{-p}\rceil\) at most \(u^2\) for each \(0<u<1/2\). This is an approximate area law for the one-dimensional boundary. It neither places the mean of an unweighted boundary Green matrix in a product law nor asserts uniformity as the imaginary part vanishes. A polynomial-time contraction at prescribed global accuracy would need tolerable local approximation and suffix/error factors as the volume grows. The extremely loose rigorous cutoffs (4)–(6) depend on volume. Efficient simultaneous control of these three quantities is open. The certified whole-plane absolute-rank bound (18) answers a separate question.

**Precedent and reading level.**

- Paredes, Verstraete and Cirac encoded random parameters in an auxiliary-system superposition and simulated random spin-chain dynamics. Andraschko, Enss and Sirker applied purification and infinite-system DMRG to a binary-disorder Bose–Hubbard chain. Both statements are from the abstracts. The exact disorder average in the representation allows time evolution to be approximated separately. [Paredes et al. (2005)](https://arxiv.org/abs/cond-mat/0505288) · [Andraschko et al. (2014)](https://arxiv.org/abs/1407.4251)
- Hubig and Cirac already used auxiliary spins in a two-dimensional iPEPS time evolution with discrete disorder; this comparison is from the project's abstract-level literature note LIT4_tensor, item 4. The same note, item 6, identifies Zhu et al.'s discretized Gaussian auxiliary layer for spin-chain dynamics. The local register of §7 has an explicit averaged-observable error in the present model. [Hubig and Cirac](https://arxiv.org/abs/1812.03801) · [Zhu et al.](https://arxiv.org/abs/2508.16286)
- Sonner, Lerose and Abanin's influence matrix implements the disorder average exactly for their disordered spin system; its temporal entanglement controls their trajectory-MPS computation. Read at abstract level. The spatial row in (7) has a different cut. [Sonner et al.](https://arxiv.org/abs/2012.00777)
- The 1999 paper is by **Shan-Wen Tsai and J. B. Marston**, in that order. Their DMRG treats an integer quantum Hall plateau-transition supersymmetric chain with infinite local dimension. The abstract compares supersymmetry-preserving and supersymmetry-breaking local truncations. This supplies precedent for the importance of the local basis. [Tsai and Marston](https://arxiv.org/abs/cond-mat/9908180)
- Smith, Knolle, Kovrizhin and Moessner identify extensive conserved quantities producing effective disorder in a translationally invariant local fermion–spin system. Read at abstract level. The conserved Gaussian coordinates here encode an externally specified continuous law. [Smith et al.](https://arxiv.org/abs/1701.04748)
- Kadoh et al., two-dimensional real scalar \(\phi^4\) theory, §3 equations (13)–(17), discretize a noncompact real field by Gauss–Hermite quadrature, factor a bond by SVD and contract the resulting rank-four tensors. Read in the full-text methods section and the abstract. Their Appendix B studies quadrature dependence numerically. The oscillatory doubled field, odd determinant cancellation and analytic error charges here require additional estimates. [Kadoh et al., §3](https://arxiv.org/html/1811.12376)
- For the local-time and symmetry background I used the project notes LIT_local_times and LIT_susy, REPORT3 §§1–2 and 8, and the repaired node statements identified in §§2–5. The determinant argument in §2 proves the needed identity directly.

**Next tests (subjective).** I would first use the positive site grid of §7 and measure the one-site discarded mass in (14)–(15) against an interval bound on the propagated residual. I assign 2 in 3 odds that, at \(Jt\) around 6, adapting the local basis will reduce storage compared with keeping a uniform Hermite cutoff at equal one-site error. For the spatial contraction I would measure \(\|\ell_j\|\sqrt{\epsilon_{ji}}\), where \(\ell_j\) is the contracted upper environment, on the same small rectangles as the Schmidt spectra. Cauchy–Schwarz permits replacing the product in (7) by a certified bound on this actual suffix functional. I assign below 1 in 4 odds that using only the raw Frobenius products in (7) will give a practical \(0.01\) certificate at \(0.1J\). The computed interval at width \(J\), the local time-grid theorem and the explicit residual tests can be checked independently of these predictions.
