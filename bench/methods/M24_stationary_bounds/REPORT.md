# M24_stationary_bounds

## 1. Method in one paragraph

I bound the equal-energy part of the shared-disorder, two-copy spectral measure. A matrix moment relaxation uses positivity, the equation of stationarity, and exact mixed energy moments from local propagation in the product Legendre basis. Its small semidefinite programs have explicit Schur-complement duals. A bounded quadratic auxiliary function gives a second calculation. A finite-rank inequality and rank-one resolvent estimates inject spatial information that the moment relaxation leaves out. The resolvent calculation includes a checked band-edge criterion and a separate full-band test. I also discretize the Krein extension problem for the return probability and verify the Fourier-moment LP duals on the continuous support.

- Gustave Robichon and Antoine Tilloy, *Bootstrapping the stationary state of bosonic open quantum systems* (2026), and Luke Mortimer et al., *Certifying steady-state properties of open quantum systems* (2025). [Robichon–Tilloy](https://doi.org/10.1103/5db2-q49l) · [Mortimer et al.](https://doi.org/10.1103/hbrt-cn8q)
- Ian Tobasco, David Goluskin and Charles R. Doering, *Optimal bounds and extremal trajectories for time averages in nonlinear dynamical systems* (2018). Giovanni Fantuzzi et al., *Bounds for deterministic and stochastic dynamical systems using sum-of-squares optimization* (2016). [Tobasco–Goluskin–Doering](https://arxiv.org/abs/1705.07096) · [Fantuzzi et al.](https://doi.org/10.1137/15M1053347)
- Michael Aizenman, Jeffrey H. Schenker, Roland M. Friedrich and Dirk Hundertmark, *Finite-Volume Fractional-Moment Criteria for Anderson Localization* (2001). Barry Simon and Thomas Wolff, *Singular continuous spectrum under rank one perturbations and localization for random hamiltonians* (1986). [Aizenman et al.](https://doi.org/10.1007/s002200100441) · [Simon–Wolff](https://doi.org/10.1002/cpa.3160390105)
- Mark G. Krein, *Sur le problème du prolongement des fonctions hermitiennes positives et continues* (1940). [Bibliographic reference](https://www.mathnet.ru/links/94af2586c65b1ccf7db60d44655690d7/im884_eng.pdf#page=26) · [Carathéodory–Toeplitz extension](https://encyclopediaofmath.org/wiki/Carath%C3%A9odory%E2%80%93Toeplitz_extension_problem)

## 2. What is computed exactly and what is approximated

**Which pinching is relevant.** Write the one-copy augmented operator as the direct integral of $H_omega$ on $L^2(Omega;\ell^2)$. The Cesàro rank-one augmented density has stationary weak-* cluster states on the bounded operators. Each is positive and normalized, vanishes on commutators with the Hamiltonian, and agrees with the initial functional on *every* operator in the commutant. For bounded $f$ and commuting $A$, this includes $f(H_{\rm aug})A$. Testing finite-rank matrix units gives the ordinary trace-class pure-point pinching wherever such a normal part exists. For this model, spectral averaging gives $1_{\{E\}}(H_{\rm aug})=0$ at every fixed $E$. Thus the augmented weak-* cluster states vanish on augmented compact operators. The physical box observable is decomposable and has infinite rank as an augmented operator.

Instead use the same disorder for both copies and work on $\mathcal K=L^2(\Omega;\mathrm{HS}(\ell^2))$. Put $B=8+W$, $X=(H_L-H_R)/B$, $Z=(H_L+H_R)/B$ with $H_L D=HD$, $H_R D=DH$, and let $P_0=1_{\{0\}}(X)$. Set $f_0=|0\rangle\langle0|$, $f_1=1_{\Lambda_R}$, both viewed as constant Hilbert–Schmidt fields. The mean ergodic theorem gives the strong Cesàro limit $P_0 f_0$ in $\mathcal K$, with
$$
 (P_0 f_0)(\omega)=\sum_E P_E(\omega)f_0P_E(\omega),\qquad
 1-P_{\rm esc}^{\inf}=\langle f_1,P_0 f_0\rangle_{\mathcal K}.
$$
The sum runs over atoms and permits degeneracy. This is equivalent to averaging the two spectral phases and using dominated convergence. The resulting physical operator is positive and its trace is the initial pure-point weight. A continuous component contributes its full norm squared to Cesàro escape from every finite box. The formula requires neither full-band localization nor an ordinary long-time annealed limit.

In a pure-point fiber with full initial weight, the commuting tests fix the energy-block density, including coherences within a degenerate eigenspace. The dephased purity of the physical normal part is $\sum_E w_E^2$, where $w_E=\|P_E\delta_0\|^2$. Its average is precisely the unknown return weight. A pure initial density majorizes every normalized density, so this majorization alone adds no constraint. With finitely many spectral blocks $m$, Cauchy–Schwarz gives $\rho_0\preceq m\sum_E P_E\rho_0P_E$. There is no uniform finite $m$ in the model. The fixed commuting data of the weak-* cluster state include any singular contribution and cannot all be assigned to its physical normal part.

**Finite relaxation.** On $F=(f_0,f_1)$ let $A_{ij}=\langle f_i,P_0 f_j\rangle$. Use one component for $R=0$. The exact matrix spectral measure $M$ of $(X,Z)$ compressed to $F$ has mass $A$ on $X=0$, after integrating over $Z$. Its support satisfies $|X|+|Z|\le1$. For any vector of polynomial coefficients the exact moment form is positive and the contribution from $A$ annihilates all test monomials with a factor $X$. I use tests $X^aZ^bf_i$ with $a\ge2$ even, $b\ge0$ even, and $a+b\le n$, together with the constant block. Exchange of the copies and disorder sign reversal with the bipartite gauge decouple the other parities. The comparison drops $Z$ from the tests. Eliminating the zero rows gives $0\preceq A\preceq C$ for an exact rational Schur complement $C$. The objective is $A_{00}$ or $A_{01}$, with the physical interval imposed. I also use the positive localizer $1-X^2$ at scalar odd order. This finite relaxation retains mixed energy information through the degree tested. It omits arbitrary commutant tests and generally does not reconstruct the energy-resolved atom matrix.

For each disorder, the one-particle graph gives $\mathbb E\langle x|H^j|0\rangle\langle x|H^k|0\rangle$ site orbit by site orbit. The Legendre recurrence and orbit norms are rational. Binomial expansion converts these into the two-energy moments, and translation invariance supplies the Gram entry for two box sums via their displacement counts. Strict locality makes all computed mixed moments infinite-volume quantities. The highest scalar gap order additionally uses the published M04 exact Taylor coefficients, as in M17. [M04](../M04_time_series/taylor.json) · [M09](../M09_augmented_pc/REPORT.md) · [M17](../M17_moment_bounds/REPORT.md)

**Quadratic auxiliary function.** Let $Y=X^2$ and let $h(y)=(1-y)^{n\bmod 2}p(y)^2$ with $p(0)=1$. Choose $p$ by minimizing the exact $h$ moment at $f_0$. With $L=BX$ and $D=-i\,(h(Y)-1)L^{-1}f_1$, the quotient denotes a polynomial. The real bounded quadratic storage $V(\psi)=\mathbb E\langle\psi,D\psi\rangle$ satisfies $P_{\rm in}(t)+\dot V=\langle f_1,h(Y)e^{-itL}f_0\rangle\le\|h(Y)^{1/2}f_1\|\|h(Y)^{1/2}f_0\|$. This is a pointwise inequality on the full evolution, after disorder averaging. Constructing $D$ uses finitely many commutators and its support follows from locality. The derivative averages to zero. At $R=0$ this gives the same scalar Christoffel bound as the stationary program. At $R=3$ it uses a single scalar filter and Cauchy–Schwarz, while the matrix program permits different polynomials across the two probes.

## 3. Error control

**Moment and auxiliary duals.** The exact Schur minimizer specifies a matrix of residual polynomials with identity constant block. Its rational Gram equals $C$ and is a dual certificate for $A\preceq C$. For the box objective, let $J=(e_0e_1^*+e_1e_0^*)/2$. The positive part of $C^{1/2}JC^{1/2}$ bounds $\mathrm{Tr}(JA)$ for $0\preceq A\preceq C$. Its positive eigenvalue is $(C_{01}+\sqrt{C_{00}C_{11}})/2$, enclosed with Arb. The scalar and auxiliary duals are weighted sums of polynomial squares. The CSV endpoints are rounded outwards. No optimization stopping flag is used as evidence for an interval.

**A spatial-rank constraint.** For a fixed realization let $u_E=P_E\delta_0$, $Q=1-1_{\Lambda_R}$, $d=|\Lambda_R|$, and $\epsilon=P_{\rm esc}^{\inf}$ before disorder averaging. Fix $0<\gamma<1$. At most $d/(1-\gamma)$ of the orthonormal nonzero $u_E/\|u_E\|$ can have exterior fraction below $\gamma$, by Bessel's inequality inside the box. Split $\epsilon=\epsilon_g+\epsilon_b$ over that set and its complement, putting all continuous mass in $\epsilon_b$. The outside norm at any time is at most
$$
 \sqrt{d\epsilon_g/(1-\gamma)}+\sqrt{\epsilon_b/\gamma}
 \le \sqrt{\left[d/(1-\gamma)+1/\gamma\right]\epsilon}.
$$
Choosing $\gamma=1/(1+\sqrt d)$ proves $P_{\rm esc}(t)\le(1+\sqrt d)^2P_{\rm esc}^{\inf}$ also after disorder averaging. I use a certified finite-time lower endpoint from the projected Chebyshev state on the shell from radius $R+1$ to radius $6$. Projecting to a shell discards a nonnegative contribution. The state-norm error is bounded by the sum of omitted Bessel coefficients, using Arb and a factorial-geometric tail. Subtracting this error before squaring yields the lower endpoint. This dual uses physical spectral orthogonality in addition to finite energy moments.

**Rank-one input.** Delete the origin and write $b=H_{\cdot,0}$ on the cavity. At energy $E$ put $S=\|(H^{(0)}-E)^{-1}b\|^2$ and let $S_{\rm out}$ be its outside part. An eigenstate with origin weight has origin mass $1/(1+S)$ and outside fraction $S_{\rm out}/(1+S)$. The eigenstate's origin weight is the multiplier in the local spectral measure $d\mu_0(E)$. Conditional on the cavity, rank-one averaging over $v_0$ gives $\mathbb E_{v_0}d\mu_0(E)\le dE/W$. An independent upper bound $K$ on $\mathbb E\int S^{s/2}d\mu_0$ therefore controls how much weight can have a large ratio. If the integral is over a band with spectral mass at least $m$, Markov gives a return floor $m/[2(1+(2K/m)^{2/s})]$. The full-band calculation takes $m=1$ and uses the global affine minorant tangent to $f(x)=1/(1+x^{2/s})$ at $x=K$, where $K^{2/s}\ge2/s-1$. The affine minorant has intercept at most $f(0)$ and touches the convex branch, giving return at least $f(K)$. For the box, the normalized outside fraction is bounded by $c_s S_{\rm out}^{s/2}$, where $c_s=(s/2)^{s/2}(1-s/2)^{1-s/2}$ is the maximum of $x^{1-s/2}/(1+x)$.

The full-band $K$ is certified with the depleted self-avoiding expansion. In the complex upper half-plane each diagonal factor contributes at most $q_s=(W/2)^{-s}/(1-s)$, by the centered single-site uniform integral. Summing paths uses the exact M11 counts and submultiplicativity to enclose the infinite tail. A finite path sum estimate plus analytic tail gives uniform summability whenever the last block count times $q_s$ to the block length is below one. Strong resolvent convergence and Fatou extend the bound to the infinite cavity. Monotone convergence of $\|(H^{(0)}-E-i\eta)^{-1}b\|^2$ as $\eta\downarrow0$ gives finite $S$ for almost every energy and almost every cavity and a strong boundary vector there. Rank-one averaging removes the remaining energy-null set from $\mu_0$ for almost every $v_0$. Full-band pure point for the spectral measure at the origin follows from the rank-one criterion or the full-band fractional-moment theorem. Applying the same argument to the outside part permits the normalized box inequality. [M11 path counts and comparison](../M11_rigorous_bounds/REPORT.md) · [Rank-one criterion](https://doi.org/10.1002/cpa.3160390105)

**Explicit edge certificate.** This uses the finite-volume fractional-moment criterion of Aizenman et al., Eq. (1.9) and the uniform depletion iteration (2.23). Shift the lower edge to zero so the operator is $4-A+u$, $u_x\in[0,W]$. Tile a test square of side $131072$ with squares of side $b=32$. A tile is good if at least a quarter of its sites have $u_x\ge W/2$. If $g$ is the deviation from the tile mean and $G$ is its set of high sites, then $\|f\|^2\le9\|g\|^2+8\|1_G f\|^2$. The Neumann Laplacian gap is at least $4/b^2$, so an all-good box has lower spectral gap $g_*=\min(4/(9b^2),W/16)$ above the global lower edge. This holds for every Dirichlet subset by extension by zero. The probability of a bad box is bounded by the number of tiles times the exact lower binomial tail. On the good box, exponential conjugation in one signed coordinate with rate $1/(8b)$ bounds the boundary resolvent by $4e^{-\mathrm{dist}/(8b)}/g_*$ uniformly for $E$ in the edge interval of width $g_*/2$. The real-part perturbation has norm at most $2(\cosh(1/(8b))-1)$. On the bad event I use Cauchy–Schwarz and the two-site weak bound (B.5), which gives a moment cap $(8/W)^s/(1-s)$ for exponent $s$. At $s=1/4$ the outward upper bound on the boundary criterion is below $1/2$ at every tested $W$. Iteration gives a geometric Green-function bound for any finite cavity. Summing the shells of width $131074$ supplies an explicit upper bound on the ratio moment integral.

A Dirichlet sine vector on a square of side $1024$ has shifted kinetic energy below one quarter of the edge-window width $\Delta=g_*/2$. If all potentials there are below $\Delta/4$, its edge spectral weight is at least $1/2$. The annealed mass per site is thus at least $(\Delta/(4W))^{1024^2}/(2\cdot1024^2)$, using stationarity in space and the trace of the local compression. The finite-volume version of the Markov dual passes to infinite volume using weak convergence of the local spectral measures and their averaged product gap measures. The edge-window mass converges because its deterministic endpoints have zero mass by spectral averaging. The atom at zero of the limiting positive gap measure is at least the limsup of the finite-volume atoms by the closed-set inequality. This gives an affine lower constraint on $A_{00}$, and on $A_{01}$ for the box since it includes the origin. It proves an explicit edge-derived deficit from one at both radii. Its base-ten exponent is stored in the CSV notes because an ordinary decimal endpoint of practical length rounds to one. The bound concerns localized edge spectral weight, with no full-band conclusion at these widths. [Finite-volume criterion and constants](https://arxiv.org/abs/math-ph/9910022)

**Positive-definite extension.** At time step $h=1/m$ I take the even positive gap measure modulo $2\pi$ and let $x=\cos(h\omega)$. Positive semidefiniteness of the $(tm+1)\times(tm+1)$ Toeplitz matrix is equivalent to a positive trigonometric moment measure. For the even data its coefficients are $\int T_j(x)d\nu$. The first $m$ coefficients are enclosed from exact M04 moments, either by certified principal rules with a Hermite remainder sign or by a verified LP on the Chebyshev–Bessel residual. I solve a finite atomic-grid LP on the full circle, and a second one on the arc allowed by $|\omega|\le B$. The candidate dual multipliers are converted to rationals. A continuous residual minimum is enclosed at the two endpoints and the isolated real derivative roots using exact polynomial arithmetic and Arb. The dual uses the original outward input intervals regardless of solver padding or the frequency grid. Physical target clipping yields the CSV intervals. The raw dual interval for return and the floating grid objectives are in the diagnostics.

With an *exact* Anderson return function on a real interval around zero the positive-definite extension is unique. For any proposed positive-definite continuation, Bochner's measure has the same integrals of $(2-2\cos(h\omega))^j/h^{2j}$ for sufficiently small $h$. Fatou then bounds each even moment by the corresponding Anderson moment. Dominated convergence gives equality, and the moment growth yields the same compact support. On compact support the moments determine the measure, or equivalently its Fourier transform is entire and the identity theorem applies. The computed envelopes quantify the information lost by retaining finitely many short-time intervals. They also allow positive measures that need not be disorder averages of autocorrelations.

## 4. Results

### Infinite-time escape

Endpoints in display tables are abbreviated. ED used 48 samples per width, radius and domain size. The maximum difference in the independent dimer check was 5.55e-17.

| W | R | Certified interval | M11 floor | M11 ceiling | Finite Dirichlet ED means, L = 4 / 8 / 12 | ED SE at L = 12 |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 0 | [0.6998396, 1] | 0.33803 | 1 | 0.952001 / 0.981925 / 0.990139 | 0.000499 |
| 4 | 3 | [0.0006143752, 1] | 4.5886e-09 | 1 | 0.341973 / 0.752777 / 0.858764 | 0.00226 |
| 8 | 0 | [0.5803659, 1] | 0.25263 | 1 | 0.88154 / 0.929591 / 0.932756 | 0.00857 |
| 8 | 3 | [2.599039e-05, 1] | 3.8673e-10 | 1 | 0.234263 / 0.528012 / 0.590752 | 0.0145 |
| 16 | 0 | [0.3706401, 1] | 0.12565 | 1 | 0.667228 / 0.71701 / 0.686783 | 0.0281 |
| 16 | 3 | [2.277588e-07, 1] | 1.2721e-11 | 1 | 0.0703923 / 0.142288 / 0.133101 | 0.0156 |
| 32 | 0 | [0.1688428, 1] | 0.041739 | 1 | 0.409044 / 0.426169 / 0.401768 | 0.0313 |
| 32 | 3 | [5.925133e-10, 1] | 1.866e-13 | 1 | 0.010851 / 0.00953715 / 0.0152552 | 0.00584 |
| 64 | 0 | [0.05565861, 0.9967833] | 0.011369 | 1 | 0.210498 / 0.23932 / 0.21563 | 0.0285 |
| 64 | 3 | [8.625306e-13, 0.7272745] | 1.548e-15 | 0.727275 | 0.005759 / 0.000155314 / 0.00159492 | 0.00107 |

### Relaxation levels

Entries at each level are the gap-only, joint-energy and auxiliary escape floors. The scalar order-eleven bound reproduces M17 at the common widths and extends the same dual to the two larger widths. All plain moment and auxiliary upper endpoints are one. The joint-energy tests improve the scalar floor at the higher tested local levels. The raw box retention cap explains why increasing the available polynomial degree does not yield a useful box floor through that particular semidefinite program.

| W | R | n=2 | n=4 | n=6 | Spatial-rank floor | Trial t | Raw R=0 or box cap at n=6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0 | 0.338028 / 0.338028 / 0.338028 | 0.497806 / 0.50362 / 0.497806 | 0.589166 / 0.599517 / 0.589166 | 0.237966 | 7/6 | 0.400483 |
| 4 | 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.000614375 | 5/3 | 2.44563 |
| 8 | 0 | 0.252632 / 0.252632 / 0.252632 | 0.389648 / 0.400294 / 0.389648 | 0.474612 / 0.489453 / 0.474612 | 0.20377 | 1 | 0.510547 |
| 8 | 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 2.59904e-05 | 1 | 2.82858 |
| 16 | 0 | 0.125654 / 0.125654 / 0.125654 | 0.214865 / 0.229186 / 0.214865 | 0.279758 / 0.299039 / 0.279758 | 0.127174 | 3/4 | 0.700961 |
| 16 | 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 2.27759e-07 | 7/12 | 3.34204 |
| 32 | 0 | 0.0417391 / 0.0417391 / 0.0417391 | 0.0787664 / 0.0879121 / 0.0787664 | 0.111311 / 0.126848 / 0.111311 | 0.0522508 | 9/20 | 0.873152 |
| 32 | 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 5.92513e-10 | 1/4 | 3.7366 |
| 64 | 0 | 0.011369 / 0.011369 / 0.011369 | 0.022388 / 0.0255996 / 0.022388 | 0.033053 / 0.0397466 / 0.033053 | 0.0156962 | 2/9 | 0.960253 |
| 64 | 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 8.62531e-13 | 1/9 | 3.91959 |

### Resolvent insertion

For $W=64$, the full-band ratio dual gives an origin retention floor of 0.0032167231 at $s=3/4$, with ratio-moment cap 8.594. The separate normalized box dual gives an escape ceiling of 1.078201 at $s=71/100$ before intersection with the published M11 ceiling. At lower widths the tested self-avoiding full-band criterion did not close.

| W | Edge contraction upper | k for ceiling $1-10^{-k}$ | $\log_{10}$ of trial mass floor |
| --- | --- | --- | --- |
| 4 | 3.62e-15 | 45936871 | -5.10409e+06 |
| 8 | 2.65e-15 | 48777744 | -5.41974e+06 |
| 16 | 1.95e-15 | 51618616 | -5.73539e+06 |
| 32 | 1.45e-15 | 54459488 | -6.05105e+06 |
| 64 | 1.08e-15 | 57300361 | -6.3667e+06 |

The edge floor on retained mass is represented exactly as $10^{-k}$ in the notes. This strictly improves a ceiling of one even in cells where standard decimal arithmetic cannot distinguish the two.

### Positive-definite extension at finite times

The highest tested Fourier sample count is eight within $[0,1]$. The maximum input interval width is 0.001966. The maximum downward repair of a signed floating grid objective is 0.06103. The arc intervals overlap the production confidence intervals in 12/12 displayed cells. The full-circle calculation removes the Anderson bandwidth restriction on the continuation. M17 instead imposes energy-gap support and more constraints than the tested short-time Fourier samples. Small differences between independent arc and circle certificates can reflect dual conditioning and continuous residual corrections.

| W | t | 4 samples, circle | 8 samples, circle | 8 samples, arc | M17 moment/Jensen bound | Production reference mean |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | [0.01006267, 1] | [0.5878126, 1] | [0.7767194, 1] | [0.9736798, 0.9743717] | 0.9742675 |
| 1 | 4 | [0, 1] | [0.005822849, 1] | [0.005770258, 1] | [0.06304446, 0.9997477] | 0.9977735 |
| 1 | 8 | [0, 1] | [0, 1] | [0, 1] | [0.0008413767, 1] | 0.9984473 |
| 4 | 2 | [0.002718122, 1] | [0.4737715, 1] | [0.5158964, 1] | [0.9503257, 0.9565064] | 0.9558187 |
| 4 | 4 | [0, 1] | [0, 1] | [0, 1] | [0.007819169, 0.9997169] | 0.974307 |
| 4 | 8 | [0, 1] | [0, 1] | [0, 1] | [0, 1] | 0.9833321 |
| 8 | 2 | [0.008942438, 1] | [0.4087505, 1] | [0.4088372, 1] | [0.7399241, 0.9201588] | 0.866092 |
| 8 | 4 | [0, 1] | [0, 1] | [4.952561e-05, 1] | [0.0006320766, 1] | 0.883622 |
| 8 | 8 | [0, 1] | [0, 1] | [0, 1] | [0, 1] | 0.9073072 |
| 16 | 2 | [0, 1] | [0.008413609, 1] | [0.008413519, 1] | [0.02560441, 0.9990929] | 0.6480085 |
| 16 | 4 | [0, 1] | [0, 1] | [0, 1] | [0, 1] | 0.6425795 |
| 16 | 8 | [0, 1] | [0, 1] | [0, 1] | [0, 1] | 0.6738175 |

All stationary intervals target the infinite lattice. The finite-volume ED means provide a comparison with uncontrolled volume bias. The finite-time production reference supplies no dephased values. The free spectral check uses the exact closed-walk count for the DOS and the independent Bessel return formula in the Toeplitz experiment. The uniform dimer check averages the rank-one integral separately and compares it with the elementary closed form. The exact spatial moments at both radii also reproduce the separate M04 expansion through degree twelve. [Production reference](../../reference/reference.csv) · [Results and diagnostics](results.csv) · [Diagnostics JSON](diagnostics.json)

## 5. Complexity

| Legendre depth | Reachable orbits in last layer | Cumulative seconds, W=4 |
| --- | --- | --- |
| 8 | 3,001 | 0.0075902 |
| 10 | 27,197 | 0.070726 |
| 11 | 82,382 | 0.24366 |
| 12 | 250,023 | 0.80839 |

The last measured state ratio is 3.03. Extending that ratio to depth 17 predicts 6.44e+07 last-layer states and 208 seconds at the measured time per state. At 48 bytes per map entry for the key and integer object alone, the final layer would already require 2.88 GiB. This extrapolation excludes hash buckets, integer limbs and earlier layers and would also require expanding the current encoding.

The measured median and maximum times for a Fourier configuration with three target times are 5.45 s and 11.4 s. The Python sweep including ED took 154 s and reached 135 MiB RSS. The reproducible workflow streams exact graph output through separate guarded, single-threaded runs.

At fixed graph depth, the exact gram uses roughly $O(n\sum_{k\le n}S_k)$ hash lookups and integer products, where $S_k$ is the size of the $k$th reachable orbit layer. Stored state size and integer bit lengths also grow. The bivariate polynomial block has $O(n^2)$ test columns per spatial probe, so a naive dense solve uses $O(n^6)$ arithmetic operations before accounting for rational bit complexity. The output has only two probes for the box SDP. For the shell data the number of recorded displacements is bounded by the number of positions within the graph radius. Extending to larger boxes needs pair displacements up to twice their radius or knowledge of the moments that vanish by finite reach. The spatial-rank prefactor grows quadratically with $R$ in two dimensions.

The Toeplitz data use $m$ input moments and objective degree $tm$. The cost of the atomic-grid LP and root isolation grows with that degree. Resolving oscillations requires a frequency grid that grows at least proportionally to the degree in this construction. The edge check handles the large test boxes via scalar inequalities and binomial probabilities. It allocates no Hamiltonian on those boxes. The rare-event deficit depends exponentially on the number of trial sites. The scan over fractional exponents is inexpensive once path counts are available.

For a hypothetical known nonzero gap $g$ around zero, the test $h(y)=(1-y)^{2d}$ bounds the extra atom envelope by $\exp[-2d(g/B)^2]$. This offers a sufficient order proportional to $(B/g)^2\log(1/\varepsilon)$ for that modified information model. In the actual problem arbitrarily small nonzero gaps are allowed. The atom is discontinuous under weak convergence and there is no corresponding accuracy-cost guarantee from any finite number of moments. Time enters only the finite-time auxiliary input to the rank bound and the separate Fourier extension experiment.

## 6. Trustable regime

The stationary, auxiliary, rank and resolvent intervals are deterministic for the listed uniform-disorder cells and the infinite-volume Cesàro observable. The widest part of the uncertainty comes from relaxation, not arithmetic. The exact edge proof gives a strict ceiling at every listed disorder for both radii, with extremely small deficits. The full-band ratio calculation produces a visibly subunit ceiling at $W=64$ and $R=0$. The Fourier intervals are deterministic outer enclosures at the stated finite times. None of the dephased intervals yields a precise intermediate-disorder diagonal-ensemble estimate.

## 7. Strengths / weaknesses / failure modes

- Exact finite sections of the shared-disorder energy measure can be calculated without evolving to long times or using finite diagonalization as a certificate.
- The stationary dual, the storage function, and the Fourier dual are all checked in rational or ball arithmetic.
- The proposed atom $A=0$ satisfies every block constraint of the tested stationary hierarchy at every order. The scalar Gaussian quadrature even realizes all eleven supplied scalar moments with a strictly positive gap at each node. A one-copy invariant positive state with the correct unconditional $H^k$ moments and zero box weight can also be constructed. Start at sites going to infinity, average over windows with durations tending to infinity, and take a weak-* cluster state. Translation invariance fixes the energy moments, exact locality plus polynomial approximation allows the sites to outrun each chosen finite time window, and translating the time window by a fixed amount changes its average by a vanishing amount. Full commuting data include more discriminating tests and do not follow from these unconditional moments.
- A one-energy Wegner bound limits the DOS density and justifies rank-one integration. It imposes no positive diagonal mass by itself. A bound on the spatial sum of the **cavity eigenvector ratios** on a band carrying known positive local spectral mass supplies the missing inequality. At intermediate disorder the depleted-path criterion fails over the full band. The verified edge calculation accesses an exceptionally small mass, which explains the size of the resulting deficit.
- Truncated Fourier data can continue to admit both nearly unit return and negligible return several time steps beyond the observed window. Better frequency-grid precision cannot manufacture additional short-time data or compactness of the spatial dynamics.

## 8. Generalisation

The same two-copy Hilbert–Schmidt formulation applies to other local finite-rank effects or finitely supported initial states. The rank inequality generalizes directly to other ranks and dimensions. Local exact moments apply on bounded-degree lattices with bounded hopping and suitable disorder recurrences. The rank-one estimates use the single-site spectral averaging structure and the geometry of depleted Green functions. Interacting finite-volume Hamiltonians also have an energy-gap representation, but the Hilbert–Schmidt and moment probes grow rapidly, and the one-site perturbation generally has large rank. A many-body infinite-volume extension would require a local operator formulation and an independent tightness estimate.

## 9. Open ideas

- Speculation. Retaining the energy-resolved matrix atom, rather than only its integral, could combine the stationary SDP with bounds from the rank-one resolvent at different energies. It would also let verified finite-volume fractional-moment tests cover wider bands incrementally.
- Speculation. A certified upper bound on the mass of *off-diagonal* gaps in a punctured neighborhood of zero would turn the finite-moment upper approximation for the diagonal atom into a convergent two-sided estimate. A DOS cap alone cannot provide that inequality.
- Speculation. A spatial Fourier formulation could combine the positive-type kernel $\mathbb E\sum_E|P_E(x,0)|^2$ with finite-rank or resolvent constraints before projecting onto a box.
