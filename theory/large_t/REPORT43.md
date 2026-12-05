# Report 43. Gaussian disorder as a local tensor network

## Summary

1. **PROVED.** The one-particle Gaussian dilation has conserved site coordinates, product initial data and a local circuit limit. Its particle–field entropy is at most \(\log_2 N\) on an \(N\)-site patch. Escape is one product observable in this circuit. The entropy bound concerns the particle register.
2. **PROVED.** The two-resolvent Gaussian average is an exactly normalized two-dimensional graded tensor integral, absolutely integrable coefficient by coefficient at positive imaginary heights. Equations (2)–(4) specify site, edge, mark and measure. In the equal-energy zero-regulator action the Gaussian weight preserves the global indefinite isometry. The cone tip contributes to the strong-disorder limit.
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
Insert the four mark factors in their displayed order, including for \(x=o\). This ordering together with the site order defines a graded contraction, or ordinary arrays with parity swaps \((-1)^{pq}\) when legs of parities \(p,q\) cross.

⟨1⟩5. Before averaging let \(K_s=b_s I+is(H-E_s)\). Diagonalizing the real symmetric \(H\) gives a complex Gaussian integral \(1/\det K_s\) by multiplying \(\int_0^\infty e^{-ku}du=1/k\), \(\Re k>0\). In the odd exponential saturation selects permutations of distinct row and column indices, with permutation signs and the chosen Berezin signs giving \(\det K_s\). Differentiating this polynomial with respect to \((K_s)_{ox}\) inserts \(\psi_x\bar\psi_o\) and yields \(\det K_s(K_s^{-1})_{xo}\). The unmarked integral is exactly 1 for each fixed field. The marked products give factors \(-iG(z)\) and \(+i\overline{G(z')}\), with total prefactor one. Gaussian averaging the common real potential at each site gives (2) by differentiating its characteristic function for the finitely many nilpotent powers. These computations justify the cancellation before any tensor is truncated.

⟨1⟩6. Absolute convergence holds at each finite volume. Before averaging, after extracting odd coefficients the integrand is bounded by a polynomial in the potentials times \(\exp[-\sum b_s|\phi_s|^2]\); all Gaussian moments exist. After averaging, the additional factors are polynomials in the radii times the same damping times a Gaussian of the difference of radii. Thus Fubini applies at fixed energies. A commuting bond in polar coordinates is \(e^{2isJ\sqrt{r_i r_j}\cos(\theta_i-\theta_j)}\); the coefficient of angular index \(m\) is \((is)^m J_m(2J\sqrt{r_i r_j})\), by multiplying the two oppositely directed exponential series and collecting powers. This integer counts directed excess, permitting repeated backtracking at fixed index. At a finite radius the series is absolutely convergent. We first cut the radii when truncating it. Odd hopping factors carry their own directed occupations. In the local-time cofactor version, the last-exit tree carries the missing part of the current, as in `e-tree` (b), `s-cofactor` (a,b). The differential cofactor of `f-measure` (a) includes the faces of the closed orthant. The positive-generator formula of `in-bhk` alone would omit the justification of imaginary hopping. The two fixed-time constraints and the same marks in `f-superfield` (b) give the time slice of this representation directly.

⟨1⟩7. With \(I=B_R\) (intersect the patch), either sum over exterior landings or use the finite complement:
\[
 A_R(\eta)=1-\frac b\pi\int_{\mathbb R}\sum_{x\in I}F_x(E+ib,E+ib)\,dE .        \tag{3}
\]
Indeed \(G(E+ib)o=i\int_0^\infty e^{(iE-b)t}U(t)o\,dt\); vector Plancherel gives (3) and integrated total mass one. The plane tensor integral means the limit of finite boxes with open edges. The time series of step 3 converges on finite time intervals to the infinite series since the finitely many short paths eventually fit. The positive-height transform then converges by the integrable bound \(e^{-bt}\); the two-entry product is bounded by \(1/(b_+b_-)\). For (3) use the time side or the uniform energy-tail bound below. This construction needs no infinite-dimensional Lebesgue integral. As \(\eta\downarrow0\), the Abel limit is \(1-\sum_{x\in I}\Pi_{xo}\), by the dictionary's Cesàro identity and integration by parts of the Abel mean of a bounded function with convergent Cesàro means.

⟨1⟩8. At equal real energies and zero heights the on-site interaction depends only on the indefinite form \(B_+-B_-\). Every site isometry preserves it, and edge terms impose the same isometry on endpoints of each edge. In complex-linear conventions this leaves the global boson body \(U(1,1)\) and the \(U(1,1|2)\)-type symmetry with the independent advanced odd dual convention of `f-superfield` (c). Nonzero positive damping, unequal energies, or the two individual fixed-time constraints break continuous branch mixing; insertions transform as sources. This is a symmetry of the unregulated action, without asserting convergence at zero height. The commuting zero set of the Gaussian exponent is \(r_+=r_-\); at zero radius both circles collapse. For example `f-obstructions` I(b) gives a tip contribution 1 on the body test \(e^{-r_+-r_-}\), with remainder \(-\tfrac12\int e^{-\sigma^2t^2 u^2/2-|u|}du\) in the scaled fixed-time calculation. Multiplying by the naive delta normalization diverges on that test. There is no derivation here of a fixed nonzero-norm sigma-model orbit.
