# M11 — Rigorous bounds for escape on the square lattice

## 1. Method in one paragraph

For a particle initially at the origin and iid uniform disorder of width $W$, I intersect deterministic bounds from finite propagation, short-time spectral moments, free evolution, and high-disorder eigenfunction correlators. The high-disorder calculation sums exactly counted self-avoiding paths, bounds the infinite path tail, and uses spectral averaging to translate resolvent estimates into an all-time probability ceiling. A spectral time average gives an independent lower bound on dephased escape, including at weak disorder. A finite-volume localization test uses certified one-site and dimer integrals. The envelope uses integer counts and Arb ball arithmetic. Monte Carlo and finite-volume diagonalization supply comparison values.

- Michael Aizenman and Stanislav Molchanov, *Localization at Large Disorder and at Extreme Energies: An Elementary Derivation* (1993). [Paper](https://inspirehep.net/literature/35802)
- Michael Aizenman, *Localization at Weak Disorder: Some Elementary Bounds* (1994). [Paper](https://doi.org/10.1142/S0129055X94000419)
- Michael Aizenman, Jeffrey H. Schenker, Roland M. Friedrich and Dirk Hundertmark, *Finite-Volume Fractional-Moment Criteria for Anderson Localization* (2001), especially Theorems 1.1–1.2 and Appendices A–C. [Paper](https://doi.org/10.1007/s002200100441) · [Preprint](https://arxiv.org/abs/math-ph/9910022)
- Jeffrey Schenker, *How Large Is Large? Estimating the Critical Disorder for the Anderson Model* (2015). [Paper](https://doi.org/10.1007/s11005-014-0729-7)
- Michael Aizenman and Simone Warzel, *Random Operators: Disorder Effects on Quantum Spectra and Dynamics* (2015), especially Ch. 7–12. [Book](https://doi.org/10.1090/gsm/168)
- François Germinet and Abel Klein, *Bootstrap Multiscale Analysis and Localization in Random Media* (2001). [Preprint](https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=01-228)
- Leonid Mandelstam and Igor Tamm, *The Uncertainty Relation Between Energy and Time in Non-relativistic Quantum Mechanics* (1945). [Paper](https://daarb.narod.ru/mandtamm/mt-eng.pdf)

## 2. What is computed exactly and what is approximated

The initial state is A throughout. Let $\lambda=W/2$, $d=R+1$, $U=e^{-itH}$, and $Q_R=1_{\Lambda_R^c}$. The target is $P_{\rm esc}=\mathbb E\|Q_RU\delta_0\|^2$ on the infinite lattice. The $t=\mathrm{inf}$ rows use the infinite-volume Cesàro average, i.e. the dephased quantity. It equals the ordinary long-time annealed limit if that limit exists. Pure-point spectrum alone does not guarantee ordinary time convergence.

The path counts through length 18 are exact integers from depth-first enumeration with one initial direction and fourfold rotation. The short-time bounds use exact uniform moments and the geometry of the nearest escaping sites. Special functions, powers, and endpoints of the table are enclosed at 192-bit Arb precision. Each interval takes the maximum of the lower bounds and the minimum of the upper bounds with $[0,1]$. The estimate column is empty because the output is a certificate. There is no Hamiltonian or disorder-grid truncation in those rows. The infinite path tail is bounded analytically.

For comparison, the code uses the shared sampler, Chebyshev order and hopping stencil to compute the escaped state directly on a Dirichlet box. If the box has half-side $L$, the state error from cutting its boundary is at most $2t^{L+1}/(L+1)!$. Each exterior site on the cut has one interior neighbor. The four sides of the cut have total source norm at most $2s^L/L!$ at time $s$ by the one-sided crossing bound below, which can be integrated. The chosen box error and Chebyshev series tail are each at most $10^{-12}$ in vector norm in exact arithmetic. The comparison uses floating point. The dephased comparison uses finite boxes with size bias uncontrolled. Shared reference values are also included when present.

## 3. Error control

Every CSV interval tagged **rigorous** is a deterministic inequality for the infinite-volume target as defined above. Endpoints are rounded outwards using the exact integers defining an enclosing decimal Arb ball. Confidence levels play no role in the certificate. Shortened figures in the report tables are for display. A printed upper endpoint of 1 in a rare-event regime can hide a retained floor far below the decimal resolution. The CSV notes include an approximate decimal logarithm of that floor when it is below Arb's working resolution.

### Finite time

**One-sided crossing and weighted propagation.** Let $X$ be either coordinate with either sign, and $Q^{X}_j=1_{\{X\ge j\}}$. Duhamel expansion across the cut, with the propagator on $Q^{X}_j$ unitary, gives
$$
  \|Q^{X}_j U(t)\delta_0\|\le \int_0^t\|Q^{X}_{j-1}U(u)\delta_0\|\,du .
$$
The crossing operator is a partial isometry supported at $X=j-1$. Induction gives $\|Q^{X}_d U(t)\delta_0\|\le t^d/d!$. The union of the four half-planes yields $P_{\rm esc}\le 4(t^d/d!)^2$, uniformly in the potential. Another bound follows by conjugating by $e^{\alpha X}$. The operator norm of the anti-Hermitian part of the conjugate is at most $2\sinh\alpha$. Applying the estimate first on finite boxes and passing to the strong limit gives
$$
  \|Q_RU(t)\delta_0\|\le 2\exp(2t\sinh\alpha-\alpha d),\qquad \alpha>0 .
$$
This is the boundary input to the rare-event argument.

**First escaping paths.** In the interaction picture of the onsite potential, the sum of absolute contributions from hopping paths to $(d,0)$ is at most $I_d(2t)I_0(2t)$, by the adjacency exponential on the square lattice. The unique $d$-hop path has magnitude $a_d=t^d/d!$ before averaging its onsite phase. If the $d+1$ dwell times are $\tau_j$, their normalized simplex average satisfies $\mathbb E_{\rm simplex}\sum_j\tau_j^2=2t^2/(d+2)$. The visited sites are distinct. Independence, variance $W^2/12$ and $\cos u\ge 1-u^2/2$ bound the real part of its mean amplitude after removing $i^d$ by $a_d[1-W^2t^2/(12(d+2))]$. Rotation, the absolute hopping tail, and Jensen at the four axial sites give
$$
 P_{\rm esc}\ge 4\big[a_d(1-W^2t^2/(12(d+2)))-(I_d(2t)I_0(2t)-a_d)\big]_+^2 .
$$
Both path bounds have leading coefficient $4/(d!)^2$ of $t^{2d}$ for each fixed $W,R$.

**Return, $R=0$.** Let $E,E'$ be conditionally independent draws from the spectral measure $\mu_0$ of $H$ at the origin. Then $P_{\rm esc}=\mathbb E[1-\cos t(E-E')]$. The second difference moment is 8 for every sample. Write $m_j=\langle 0|(H-v_0)^j|0\rangle$. Then $m_1=0$, $m_2=4$, $m_4=36+\sum_{y\sim0}(v_y-v_0)^2$ by evaluating the two-hop state, and the averaged fourth difference moment is $2\mathbb E m_4+6m_2^2=168+4W^2/3$. The global cosine Taylor inequalities imply
$$
4t^2-(7+W^2/18)t^4\le P_{\rm esc}\le 4t^2 .
$$
Mandelstam–Tamm with energy standard deviation 2 improves the upper bound to $\sin^2(2t)$ on $0\le 2t\le\pi/2$.

**Free comparison and the IDS.** Duhamel and Minkowski in $L^2(\omega;\ell^2)$ bound the difference of the exact and free evolved vectors by $\Delta=tW/\sqrt{12}$, since $\mathbb E\|V e^{-isH_0}\delta_0\|^2=W^2/12$. For either orthogonal projection with free probability $b$, its exact probability lies in $[(\sqrt b-\Delta)_+^2,(\sqrt b+\Delta)^2]$. Use both the escape and retention projections with $b$ from the exact free Bessel formula.

For any $R$, $1-P_{\rm esc}\ge \mathbb E|\langle0|U|0\rangle|^2\ge|\widehat N(t)|^2$, where $N$ is the integrated density of states and $\widehat N(t)=\mathbb E\langle0|U|0\rangle$. The averaged spectral measure is even because sign reversal of the potentials and a sublattice gauge send $H$ to $-H$ in law. The local moments $m_2^\mathrm{raw}=4+\lambda^2/3$, $m_4^\mathrm{raw}=36+16\lambda^2/3+\lambda^4/5$ give $\widehat N(t)\in[1-m_2^\mathrm{raw}t^2/2,1-m_2^\mathrm{raw}t^2/2+m_4^\mathrm{raw}t^4/24]$. The fourth moment follows by summing $\|H^2\delta_0\|^2$ at the origin, the four neighbors and the eight sites at graph distance two. A second interval is $\operatorname{sinc}(\lambda t)\pm(I_0(2t)^2-1)$ from zero-hop averaging and the absolute hopping tail. The distance from zero to the intersection supplies a lower bound on $|\widehat N(t)|$.

**Rare near-free event.** For either free projected probability $b>0$, let $\varepsilon=\min(\lambda,\sqrt b/(4t))$, and take an integer $L$ with $Wt\exp(2t\sinh 1-L-1)\le\sqrt b/4$. On the event $|v_x|\le\varepsilon$ throughout $\Lambda_L$, Duhamel bounds the difference from the free state by $t\varepsilon+Wt\exp(2t\sinh 1-L-1)\le\sqrt b/2$, with no condition on the exterior. Therefore the exact disorder-averaged projected probability is at least
$$
  \frac b4 (2\varepsilon/W)^{(2L+1)^2}.
$$
This gives a positive finite-time lower bound for escape for each $t>0,W>0$, since free propagation immediately has unbounded support. Its practical effect is small. This event also supplies an upper bound on escape via the projected retention probability when its free value is positive.

### High disorder, uniform in time

**Conditional fraction and self-avoiding expansion.** On any finite induced graph, for $z$ off the spectrum, $G(x,x;z)=(v_x-a)^{-1}$ with $a$ independent of $v_x$. For $0<s<1$, the worst-case conditional moment over complex $a$ is
$$
  q_s=\frac{\lambda^{-s}}{1-s}.
$$
Taking $a$ real only increases the integral, and centering that real shift in the uniform support maximizes it. Schur complementation gives $G(x,y)=-G(x,x)\sum_{u\sim x}H_{xu}G^{(x)}(u,y)$ when $x\ne y$. Conditioning in $v_x$, using $|\sum b_j|^s\le\sum |b_j|^s$, and removing one site at each step bounds $\mathbb E|G(x,y;z)|^s$ by $q_s\sum_{\pi:x\to y} q_s^{|\pi|}$, with $\pi$ self-avoiding. The depleted graph removes the dependence on $v_x$ exactly and needs no resampling penalty. For $\lambda>e$, $s_*=1-1/\log\lambda$ minimizes $q_s$, yielding $q=e\log\lambda/\lambda$. For $\lambda\le e$ the infimum is 1 as $s\downarrow0$. With the asymptotic connective constant $\mu$, $q\mu<1$ gives Schenker's sufficient threshold $W>2\lambda_{\rm And}$, where $\lambda_{\rm And}>e$ solves $\lambda_{\rm And}=\mu e\log\lambda_{\rm And}$.

For a quantitative constant let $c_n$ count all $n$-step self-avoiding walks and $C_{n,R}$ count those ending outside $\Lambda_R$. For $N=18$ and $B=c_Nq^N<1$, submultiplicativity gives
$$
  T_N(q)=\frac{B}{1-B}\sum_{r=1}^N c_rq^r
  \ \ge\ \sum_{n>N}c_n q^n .
$$
It also gives $c_nq^n\le D\beta^n$ with $\beta=B^{1/N}<1$ and $D=\max_{0\le r<N}c_rq^r/\beta^r$. Thus $\mathbb E|G(x,y;z)|^{s_*}\le qD\beta^{|x-y|_1}/(1-\beta)$. The bound passes to the infinite lattice for nonreal $z$ by strong resolvent convergence and Fatou's lemma. Real-energy finite-volume averages are defined away from resolvent poles of measure zero.

**From resolvents to dynamics.** For normalized eigenvectors $\phi_j$ on the finite graph put $Q_s(x,y)=\sum_j|\phi_j(x)|^{2-s}|\phi_j(y)|^s$. The eigenvector equation yields the ratio $|\phi_j(y)/\phi_j(x)|=|\sum_{u\sim x}H_{xu}G^{(x)}(y,u;E_j)|$ when the denominator is nonzero and the cavity resolvent is defined. The conditional spectral measure $\mu_x(E)=\sum_j|\phi_j(x)|^2\delta_{E_j}$ obeys $\mathbb E_x\mu_x(dE)\le dE/W$ by rank-one spectral averaging over the uniform potential. One derivation integrates the imaginary part of $(v_x-a(z))^{-1}$ over all $v_x$ and uses the Poisson formula for $\mu_x$. A cavity pole has zero spectral weight in this conditional average. Consequently $\mathbb E Q_s(x,y)\le (1+8/W)\sum_\pi q_s^{|\pi|}$. Cauchy–Schwarz in the eigenvectors gives $Q_1\le\sqrt{Q_s(x,y)Q_s(y,x)}$, and in probability it gives the same bound on $\mathbb E Q_1$ because path counts are invariant under reversal. Since $Q_1\le1$ and $|U_{yx}(t)|\le Q_1$, the mean of the squared supremum has the same upper bound. Summing yields
$$
 P_{\rm esc}(t)\le (1+8/W)\Big[\sum_{n=1}^{N} C_{n,R}q^n+T_N(q)\Big].
$$
The estimate on $\mathbb E\sup_t|U_{yx}|^2$ and the spatial sum pass to the infinite lattice using strong convergence for fixed $t$, a countable dense set of $t$ and Fatou. This gives bounds for all fixed times, the expected supremum of escape, and the Cesàro average.

**Clipping the eigenvector ratio.** Split $Q_1$ into eigenvectors where $|\phi_j(y)|\le|\phi_j(x)|$ and the reverse. Bound the first contribution by integration against $\mu_x$ of the ratio clipped at 1, and the reverse by the symmetric expression. The clipped triangle inequality is subadditive on a path expansion. Each diagonal factor in a given path has conditional tail $\Pr(|G_{uu}|>a)\le\min(1,1/(\lambda a))$. Because the depleted factors never depend on earlier removed variables, iterating the conditional estimate dominates the expectation of the clipped product by that of $n$ independent Pareto factors $e^{X_j}/\lambda$, $X_j$ unit exponential. For $\lambda>1$, direct integration of $\sum_j X_j\sim\Gamma(n,1)$ gives
$$
 h_n=\lambda^{-n}\sum_{k=0}^{n}(n\log\lambda)^k/k!.
$$
For $n>N$ and $\log\lambda>1$, the terms relative to the final one are bounded by a geometric series with ratio $1/\log\lambda$. Stirling's lower bound on $n!$ gives
$$
 h_n\le \frac{q^n}{\sqrt{2\pi(N+1)}(1-1/\log\lambda)}.
$$
Thus a second upper bound is $2(1+8/W)[\sum_{n=1}^{N} C_{n,R}h_n+T_N(q)/(\sqrt{2\pi(N+1)}(1-1/\log\lambda))]$. The code takes the smaller of the two bounds and 1. The preceding entrywise estimate gives the eigenfunction-correlator rate $\beta^{|x-y|_1}$ with explicit prefactor $(1+8/W)D/(1-\beta)$.

**Decoupling constant for the separate ASFH route.** For $V\sim U[-1,1]$, $0<s<1/2$, write $F=|V-a|^{-s}$, $J=|V-b|^s/|V-c|^s$ and $M_z=\max(1,|z|)$. Then
$$
 \mathbb E(FJ) \le D_s\,\mathbb EF\,\mathbb EJ,\qquad
 D_s=2^{1+7s}/(1-2s).
$$
Indeed $|V-z|\le 2M_z$, $\Pr(|V-z|\ge M_z/4)\ge1/2$, and $\mathbb E|V-z|^{-2s}\le (2/M_z)^{2s}/(1-2s)$. The latter follows from the centered integral when $|z|\le2$ and the lower bound $|V-z|\ge |z|/2$ otherwise. Cauchy–Schwarz gives the numerator bound $2^{3s}(M_b/(M_aM_c))^s/(1-2s)$, while the denominator is at least $2^{-1-4s}(M_b/(M_aM_c))^s$. Rescaling leaves the ratio unchanged. This supplies an explicit R2 constant for small $s$, with $D_s^2$ for the two-site rational-function product in ASFH Lemma C.2. The depleted-path estimate works throughout $0<s<1$ and needs no such factor.

### Dephased lower bound

The spectral theorem and Wiener's lemma give the time-averaged probability at a given site as $\sum_E|\langle y|P_E|0\rangle|^2$, where $P_E$ projects onto an atom of the spectrum. In the proof, average $e^{-it(E-E')}$ over $0\le t\le T$ and use dominated convergence in the product of the finite spectral measures. A finite sum over the retained box can also be averaged in disorder by dominated convergence. This definition covers continuous spectrum and degeneracies. [Gerald Teschl, *Mathematical Methods in Quantum Mechanics*, §5.2](https://radon.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe2.pdf)

For $R=0$, the dephased escape probability is $\Pr(E\ne E')$ in the joint disorder and spectral-pair measure. With the moments above, Cauchy–Schwarz on the event $E\ne E'$ gives the rigorous floor
$$
 P_{\rm esc}(\mathrm{inf};W,0)\ge 64/(168+4W^2/3).
$$
The same moments bound the Abel average at any rate $a>0$. Indeed,
$$
 \int_0^\infty a e^{-at}P_{\rm esc}(t;W,0)\,dt
 =\mathbb E\frac{(E-E')^2}{(E-E')^2+a^2}
 \ge \frac{64}{168+4W^2/3+8a^2}.
$$
The inequality is Cauchy–Schwarz applied to the two factors with common numerator $(E-E')^2$ and reciprocal denominators. For instance, at $W=16$ and mean averaging time $1/a=2$ this gives 0.125 rounded. The Abel average is an auxiliary observable.

For larger $R$, let $u_k$ be the entire vertical slice of an eigenvector at horizontal coordinate $k$. The eigenvalue equation backwards along the horizontal direction propagates $(u_{k+1},u_{k+2})$ to $(u_k,u_{k+1})$ with operator norm at most $W+7$. The onsite-minus-energy and vertical hopping block has norm at most $W+6$, and the other block is a norm-one swap. Starting from the nearer of the two exterior sides, $\|u_k\|\le(W+7)^{R+1-|k|}\|Q_Ru\|$ for $|k|\le R$. Every eigenvector therefore has outside fraction at least
$$
 L_R=\Big[1+\sum_{k=-R}^R(W+7)^{2(R+1-|k|)}\Big]^{-1}.
$$
Apply this to $P_E\delta_0$. The continuous component contributes its full norm squared to the Cesàro escape from any finite box, so the same lower bound holds without a localization hypothesis.

### Computer-assisted finite-volume criteria

ASFH (1.9) requires, for a finite set $S$ around the origin and real energy $E$, that
$$
 |\Gamma(S^+)|\,K_s\sup_{D\subset S}\sum_{(u,u')\in\Gamma(S)}
       \mathbb E|G_D(0,u;E)|^s < 1 ,
 \qquad K_s=(8/W)^s/(1-s).
$$
Here $\Gamma$ is the nearest-neighbor bond boundary and $S^+$ takes the one-step enlargement. Entries with either site missing are zero. $K_s$ is valid from the conditional two-site tail in ASFH (B.5), integrating $\min(1,8/(Wa))$ against $s a^{s-1}da$. This version covers arbitrary depleted domains. ASFH (1.13) replaces the supremum by the single box and uses a squared resampling prefactor with $\widetilde K_s$ from the product bound, which can be taken as $K_sD_s^2$ in the range just established.

The toy uses (1.9) at $s=1/2$. For a singleton the exact diagonal moment is the normalized integral of $|v-E|^{-s}$, largest at $E=0$, and the prefactor is $48 K_s$. At $E=0$ for the dimer $S=\{0,e_1\}$ the two entries are $1/(v_0v_1-1)$ and $v_1/(v_0v_1-1)$. I integrate the denominator in $v_0$ exactly using the antiderivative $\operatorname{sgn}(x)|x|^{1-s}/(1-s)$, then enclose the one-dimensional integral over $v_1$ in uniform interval cells. Cells adjacent to $v_1=0$ use the elementary nonsingular bound $|v_0v_1-1|\in[1-\lambda|v_1|,1+\lambda|v_1|]$. The surviving subset cases are the full dimer and the singleton at the origin, and the boundary counts are computed directly.

For a full-band test at $W=8$ or $16$, one would need a strict margin for every required partial-volume average or for the prefactored single-volume variant, across the entire real spectral interval. A validated energy mesh needs interval extensions in $E$, including near eigenvalue poles. For disorder cells with an unbounded interval resolvent, an admissible replacement uses Hölder, $\mathbb E[|G|^s 1_B]\le K_{ps}^{1/p}\Pr(B)^{1-1/p}$ for $1<p<1/s$, with a validated measure for the unresolved cells. A complex-energy grid at fixed imaginary part alone cannot prove the real-energy test. A bootstrap multiscale test starts from an explicit probability bound for boxes with prescribed off-diagonal finite-volume resolvent decay, with a threshold and a minimal scale from the induction and Wegner input. Exact averaging is sufficient but optional if deterministic inequalities can supply the needed probabilities. Ordinary sample means and standard errors do not certify either test. A confidence-certified statistical test would need independent uniform-in-energy and heavy-tail control and would carry its confidence into the conclusion.

## 4. Results

The independent clean check covers all three radii at five times through $t=4$. The directly propagated results and Arb Bessel values agree with the SciPy free formula to $5.22\times10^{-15}$ in absolute probability. At $R=3$ the maximum difference from the shared Chebyshev propagator is $5.11\times10^{-15}$.

The table shows representative values. Bounds were evaluated over 360 entries, including the full core grid, the extended times and five additional disorder widths. The sample uncertainties shown are one standard error. Most $W=4$ entries in the table use the original 200-sample shared reference. Its reported value at $R=10,t=0.25$ is about $6.2\times10^{-17}$, which exceeds the rigorous ceiling by eleven orders of magnitude. The newer M01 value is about $1.1\times10^{-16}$ and is flagged as an estimate. These entries are below the reliable range of computing escape as $1-P_{\rm in}$ in double precision. The local comparison evaluates the escaped norm directly.

| $W$ | $R$ | $t$ | Certified interval, rounded for display | Sample estimate ± SE |
|---:|---:|---:|:---|:---|
| 4 | 0 | 0.25 | [0.219184, 0.229849] | 0.221601 ± 0.000141 |
| 4 | 0 | 1 | [$1.14\times10^{-110}$, 1] | 0.943657 ± 0.00385 |
| 4 | 3 | 0.25 | [$8.76\times10^{-8}$, $1.060\times10^{-7}$] | $(1.02482\pm0.00023)\times10^{-7}$ |
| 4 | 3 | 1 | [$1.74\times10^{-467}$, 0.00694445] | 0.0040676 ± 0.0000109 |
| 4 | 3 | 4 | floor $<10^{-1000}$, ceiling rounds to 1 | 0.56680 ± 0.00405 |
| 4 | 10 | 0.25 | [$1.220\times10^{-28}$, $1.427\times10^{-28}$] | $(1.40430\pm0.00019)\times10^{-28}$, local |
| 4 | 10 | 2 | floor $<10^{-1000}$, ceiling $1.053\times10^{-8}$ | $(3.7475\pm0.0100)\times10^{-9}$ |
| 4 | 10 | 4 | floor $<10^{-1000}$, ceiling 0.0441640 | 0.0007002 ± 0.0000054 |

At $W=1,R=0$ the free comparison gives a lower bound 0.885 at $t=1$, where the M01 mean is 0.9931, and 0.460 at $t=2$. At $W=16,R=10,t=64$, the M01 mean is 0.00104 while our interval is effectively $[0,1]$. The $R=0$ dephased lower bound falls from 0.378 at $W=1$ to 0.126 at $W=16$. The lower bound from the eigenvector recurrence at $W=4$ is $4.59\times10^{-9}$ for $R=3$ and $1.21\times10^{-23}$ for $R=10$, rounded. These floors apply even without a proof of spectral localization.

| $W$ | All-time ceiling $R=0$ | $R=3$ | $R=10$ |
|---:|---:|---:|---:|
| 1–32 on the grid | 1 | 1 | 1 |
| 64 | 1 | 0.72727 | 0.07379 |
| 128 | 1 | 0.013936 | $1.829\times10^{-6}$ |
| 256 | 0.49463 | $6.518\times10^{-4}$ | $2.422\times10^{-10}$ |
| 1024 | 0.12316 | $3.118\times10^{-6}$ | $1.335\times10^{-16}$ |

| $W$ | Local estimate at $t=4$, $R=0$ | $R=3$ | $R=10$ |
|---:|---:|---:|---:|
| 32 | $0.401\pm0.032$ | $(2.10\pm0.63)\times10^{-3}$ | $(2.95\pm0.86)\times10^{-11}$ |
| 64 | $0.204\pm0.032$ | $(1.22\pm0.71)\times10^{-4}$ | $(1.16\pm0.94)\times10^{-15}$ |
| 128 | $0.123\pm0.027$ | $(4.94\pm2.90)\times10^{-7}$ | $(1.84\pm1.79)\times10^{-18}$ |
| 256 | $0.075\pm0.024$ | $(2.13\pm2.12)\times10^{-7}$ | $(2.03\pm1.44)\times10^{-26}$ |
| 1024 | $0.0059\pm0.0025$ | $(1.64\pm1.48)\times10^{-13}$ | $(1.01\pm0.71)\times10^{-40}$ |

The local $t=4$ comparisons use 64 samples per width. The very small entries are floating-point observations. At those scales the analytic propagation error bound and sampling uncertainties do not guarantee relative precision. For example, strong-disorder samples at $R=10$ can be dominated by a few realizations, as seen in their standard errors. At $R=0$, the 64-sample Cesàro estimates from the $L=15$ finite boxes are $0.384\pm0.029$ at $W=32$, $0.209\pm0.025$ at $W=64$ and $0.0509\pm0.0136$ at $W=256$. The corresponding $L=12$ estimates are $0.351\pm0.027$, $0.163\pm0.021$ and $0.0630\pm0.0140$. These boxes use different potential realizations, and the size comparison has both sampling variability and uncontrolled finite-volume bias.

The first tested widths certifying an all-time ceiling of $0.5$ are $256,128,64$ at $R=0,3,10$. The roots for these particular bound formulas are enclosed in $[253.534,253.535]$, $[67.321,67.322]$, and $[57.489,57.490]$. At $W=16$ the optimized $q$ is about 0.7066 and the geometric block factor is $2.40\times10^5$, which explains the failure there. The standalone 18-step summability test starts at $W\simeq48.978$. Combining Schenker's theorem with the published Couronné connective-constant upper bound $2.662342426$ gives a sufficient all-spectrum localization threshold in $[45.095,45.096]$. Tomar's newer reported bound $2.6586513$ gives $45.003<W_{\rm suff}<45.004$ by the same calculation. The quantitative escape ceilings use the independently counted paths. [Olivier Couronné, *New Upper Bound for the Connective Constant for Square-Lattice Self-Avoiding Walks* (2022 preprint)](https://arxiv.org/abs/2211.16146) · [Tejasvi Singh Tomar, *An Upper Bound for the Connective Constant of the Square Lattice* (2026 preprint)](https://hexagonmath.org/pdf/2611.00474v2)

The ASFH singleton smallness expressions are 96 and 48 at the band center for $W=8,16$, and 35.14 and 20.98 at the respective spectral edges. At 4,096 interval cells the dimer off-diagonal moments are enclosed in [0.7995, 0.8097] and [0.4491, 0.4531], outward rounded. Its band-center criterion expressions are in [146.92, 148.12] and [68.10, 68.47], rounded outward. The criterion requires a value below 1. The singleton certifies the full band at $W=1024$, where its maximum is 0.75. Even the exact two-variable averages on the tested boxes fall far short at $W=8,16$.

[Pointwise envelope against reference samples](envelope.png) · [All-time ceilings against strong-disorder samples](large_disorder.png). Lines between evaluated times guide the eye. The pointwise figure omits the numerically negligible rare-event parts of the envelope. Full results are in [results.csv](results.csv), with [comparison data](comparison.csv), [localization criteria values](finite_volume.csv), and [threshold brackets](thresholds.csv).

## 5. Complexity

Run [run.sh](run.sh) from the method directory to regenerate the counts, CSV files and plots. It caps virtual memory below 2 GB, sets the four thread limits, and uses nice level 19 with a 590-second deadline per compute command. The finite-time bound at fixed path depth takes $O(R)$ special-function calls for the free probability and $O(R)$ slice terms for the Cesàro lower bound. Computing a rare event uses $L=O(t+|\log(\sqrt b/(Wt))|)$ in the formula, with one large integer power and no simulation in a box of that size. The vast reduction in probability is dominated by the area $(2L+1)^2$ in the exponent.

The path enumeration takes at most $O(3^N)$ time and $O(N^2)$ storage. Lengths 14, 16 and 18 took roughly 0.02, 0.18 and 1.2 wall seconds in one run, with $c_{18}=124658732$. At the observed growth factor of about 2.7 per layer, enumerating to 24 by the same program would take roughly 8 minutes and depth 26 roughly an hour. These are extrapolations from depth 18. The short-time formulas and path evaluation itself take milliseconds per bound, including certification arithmetic. When a fixed block gives $\beta<1$, cutting a tail below $\epsilon$ by further counting requires depth on the order of $\log(1/\epsilon)/|\log\beta|$. Runtime rises sharply near the summability threshold. Additional precision or path depth does not systematically close the gap between a time-dependent value and its all-time ceiling.

The dimer interval test is $O(m)$ after exact integration in one potential. The two moments at 4,096 cells took about 0.2–0.3 seconds per width. A direct box cubature with only eight cells per potential in a $5\times5$ box would require $8^{25}\simeq3.8\times10^{22}$ cells per energy bracket and domain, or about $1.2\times10^{12}$ CPU-years even at one microsecond per cell. The subset version also has up to $2^{25}$ domains before symmetry or monotonicity reductions. A practical certification would need structural integrations or other analytic bounds before high-dimensional interval work.

The full comparison stage consumed about 6.2 CPU minutes with peak resident memory about 175 MB. Its main expense was dense finite-box diagonalization. Each width and box size is timed in the comparison CSV. The reproducible driver runs the finite-box comparisons in one process per width to give each its own deadline.

## 6. Trustable regime

For the uniform law and central initial state, the certificates are rigorous at every listed time and disorder. Their resolution varies:

- **Short time.** At fixed $W,R$, the width of the leading-path bracket is $O(t^{2R+4})$. For $W=4,R=0,t=0.25$ the interval width is about 0.0107. At $W=4,R=3,t=0.25$ it is $1.84\times10^{-8}$, and at $R=10$ it is $2.07\times10^{-29}$. One-sided short-time bounds remain useful longer as $R$ increases.
- **Intermediate and late pointwise times on the core disorder grid.** At $W=4$, the interval is already effectively $[0,1]$ at $t=1$ for $R=0$ and $t=2$ for $R=3$. For $R=10$, the ceiling is about 0.044 at $t=4$ and the interval is effectively $[0,1]$ at $t=8$. The tiny positive rare-event floors show why the gap concerns useful quantitative bounds. Weak-disorder kinetic limits are scaling statements for other limits or observables and supply no explicit pointwise certificate here. Spectral-dimension transport lower bounds of Guarneri, Combes and Last require suitable continuity or positive spectral dimension, unavailable from these inputs for the full initial spectral measure. A September 2026 preprint claims all-width pure-point spectrum for the same uniform model. Its stated spectral-type conclusion gives no numerical time scale or escape envelope. The certificates above are independent of that claim. [Erdős and Yau, *Linear Boltzmann Equation as the Weak Coupling Limit of a Random Schrödinger Equation* (2000)](https://arxiv.org/abs/math-ph/9901020) · [Yoram Last, *Quantum Dynamics and Decompositions of Singular Continuous Spectra* (1996)](https://doi.org/10.1006/jfan.1996.0155) · [OpenAI, *Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder* (2026 preprint)](https://github.com/openai/math/tree/main/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026)
- **Large disorder.** The listed all-time ceilings are meaningful once $W$ is large enough for the weighted path sum to be small. For example, the ceiling at $W=128,R=10$ is $1.83\times10^{-6}$, uniformly in $t$. The half-escape thresholds are much larger than the widths where samples already show strong confinement.
- **Dephased time at any $W$.** The $R=0$ lower floor remains informative at weak disorder. The slice recurrence floor decays approximately as $(W+7)^{-2(R+1)}$ and is weak at larger radii. These bounds give no convergence rate to the Cesàro average.

## 7. Strengths / weaknesses / failure modes

- Deterministic two-sided intervals, explicit constants, and no truncation of the target system or disorder distribution.
- Correct short-time scale even for escape probabilities far below double-precision subtraction at 1.
- An explicit disorder-dependent ceiling on the expected all-time supremum at sufficiently large $W$.
- Absolute path estimates discard interference. They cannot capture the near-ballistic escape seen in the intermediate-time weak-disorder comparison.
- Summability of the fractional moments only establishes a rate after the path entropy is overcome. Summing to a fixed-radius probability needs substantially higher widths than localization alone.
- The rare event and the larger-radius Cesàro floor prove leakage with extremely conservative magnitudes. The size of an observed numerical tail at large $W,R$ also fluctuates across comparison samples.
- The exact one-site criterion and certified two-site integration test small examples only. They yield no certificate at $W=8,16$.

## 8. Generalisation

The propagation and moment bounds extend to graph cuts with controlled crossing norm and known short paths, and to other initial vectors through their support and spectral moments. The spectral-averaging step controls matrix elements of any bounded function of $H$, including spectrally filtered propagators. Sums of sitewise bounds then control other projections, with geometric constants that depend on the observable. For finite interacting systems, local propagation can be bounded using many-body Lieb–Robinson estimates. The independent single-site conditioning used here changes for correlated configuration-space energies, and the many-body Hilbert-space dimension also changes the finite-volume cost. Fixed-particle-number results do provide related fractional-moment estimates under appropriate hypotheses. [Aizenman and Warzel, *Localization Bounds for Multiparticle Systems* (2009)](https://arxiv.org/abs/0809.3436)

## 9. Open ideas

- **Speculation.** A transfer matrix for allowed paths that tracks the endpoint displacement could combine improved growth bounds with sharper escape-tail counts. This would matter most near the observed ceiling threshold for $R=10$.
- **Speculation.** Bound the distribution of products along short paths using actual conditional shifts, or integrate a small box via Schur complements before enclosing its boundary couplings. Both routes could reduce the loss from a worst-case single-site factor.
- **Speculation.** Conditional spectral averaging can sometimes prove strict loss of static phase coherence. A quantitative two-energy version would be needed to bound convergence of this annealed escape observable to its infinite-time average.
