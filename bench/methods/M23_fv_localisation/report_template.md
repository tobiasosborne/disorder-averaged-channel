# M23 — Finite-volume fractional-moment criteria for escape

## 1. Method in one paragraph

I estimate real-energy fractional moments from the origin to every boundary bond of Dirichlet squares, integrating the origin potential exactly and solving a sparse direct system on the remaining sites. I test how large a square must be for the Aizenman–Schenker–Friedrich–Hundertmark (ASFH) full-box criterion to give a contraction, and evaluate the all-time escape envelope a true contraction would yield. A uniform-law decoupling calculation reduces a prefactor used in M11. I quantify the sampling and energy-continuity margins required for a certificate.

- Michael Aizenman, Jeffrey H. Schenker, Roland M. Friedrich and Dirk Hundertmark, *Finite-Volume Fractional-Moment Criteria for Anderson Localization* (2001), Theorems 1.1–1.2 and Appendices B–C. [Preprint](https://arxiv.org/abs/math-ph/9910022)
- Jeffrey Schenker, *How Large Is Large? Estimating the Critical Disorder for the Anderson Model* (2015). [Preprint](https://arxiv.org/abs/1305.6987)
- Michael Aizenman and Stanislav Molchanov, *Localization at Large Disorder and at Extreme Energies: An Elementary Derivation* (1993). [Paper](https://doi.org/10.1007/BF02099760)
- Benchmark comparisons use the [M11 bounds](../M11_rigorous_bounds/REPORT.md), [M12 transfer matrices](../M12_sct_scaling/REPORT.md), [M02 diagonalization](../M02_ed/REPORT.md) and [M01 reference](../../reference/reference.csv).

## 2. What is computed exactly and what is approximated

Let $S=\Lambda_L$ have side $2L+1$, let $S^+$ add its graph-distance-one neighbors, and orient $\Gamma(S)$ from inside to outside. Put $B=|\Gamma(S)|=4(2L+1)$ and $F_s(D,E)=\sum_{(u,u')\in\Gamma(S)}\mathbb E|G_D(0,u;E)|^s$ for $D\subset S$. Entries with a missing site count as zero. Each corner of $S$ enters twice. The hopping prefactors use absolute amplitudes, all equal to one.

The uniform law of width $W$ gives the ASFH two-site constant $K_s=(8/W)^s/(1-s)$ for $0<s<1$. In Appendix B's notation, $\lambda=W/2$, $\tau=1$ and $\kappa_1=1$. The conditional weak-tail bound is $\Pr(|G_{xy}|>a)\le\min(1,8/(Wa))$ after averaging over $x,y$. The sharper singleton moment bound is $q_s=(W/2)^{-s}/(1-s)$. Integrating the two-site weak bound gives $K_s$, uniformly in the remaining potentials. The statements also cover complex energy by the subharmonic argument in Appendix B. [ASFH, Appendix B](https://arxiv.org/pdf/math-ph/9910022#page=38)

- **Depleted domains, Theorem 1.1.** The criterion is $b_1=(B+8)K_s\sup_{D\subset S}F_s(D,E)<1$. Here $B+8$ counts $\Gamma(S^+)$. It implies decay uniformly over restrictions in the usual distance. I calculate only the term $D=S$, which is a lower bound on $b_1$ in exact expectations. A value below one for that term leaves the supremum unresolved.
- **Full box, Theorem 1.2.** The criterion is $b_2=(1+B K_s D_s^2)^2 F_s(S,E)<1$, with $D_s$ a constant for one-variable resampling. It yields decay in $\min(d(x,y), d(x,\partial\Omega)+d(y,\partial\Omega))$ on a domain $\Omega$. I use the recurrence in the proof with the max norm for the decay estimate below. The $D_s^2$ inside the parentheses comes from two resampled variables in Lemma C.2. The outer square comes from two resolvent inequalities in the proof. [ASFH, equations (1.9), (1.13) and (2.31)](https://arxiv.org/pdf/math-ph/9910022#page=6)
- **Schenker's self-avoiding walk criterion.** With $\lambda=W/2$ and $\lambda>e$, $\mu_{\rm SAW} e\log(\lambda)/\lambda<1$ implies decay on every restriction, where $\mu_{\rm SAW}$ is the lattice connective constant. It iterates over individual depleted sites and optimizes the one-site moment. Schenker's square-lattice sufficient threshold in disorder width is $W>{{schenker_W}}$ using the rounded value in his table. This criterion supplies no threshold crossing at the tested disorder strengths. [Schenker, Theorem 1 and Table 1](https://arxiv.org/pdf/1305.6987)

**Uniform resampling constant.** M11 uses $D_s^{\rm M11}=2^{1+7s}/(1-2s)$. For $V$ uniform on $[-1,1]$ put $M_z=\max(1,|z|)$ and write the ratio in ASFH R2 as the expectation of the product of $f=|V-a|^{-s}$ and $g=|V-b|^s|V-c|^{-s}$ divided by $\mathbb Ef\,\mathbb Eg$. For $s<1/2$ the centered uniform integral for $|z|\le 1$ and $|V-z|\ge |z|(1-|V|)$ for $|z|\ge 1$ give $\mathbb E|V-z|^{-2s}\le M_z^{-2s}/(1-2s)$. Using $|V-b|\le 2M_b$, Cauchy–Schwarz bounds the numerator by $(2M_b/(M_aM_c))^s/(1-2s)$. For the denominator,

$$
\log M_z-1\le \mathbb E\log|V-z|\le \log M_z+\tfrac12\log(4/3).
$$

The upper inequality follows from Jensen and $\mathbb E|V-z|^2=|z|^2+1/3$. For the lower one with $|z|\le 1$, discard the imaginary part and minimize the real uniform log integral at zero. For $|z|\ge 1$, pair $V$ and $-V$ and use $|z^2-V^2|\ge |z|^2-V^2$ before integrating. Jensen gives $\mathbb Ef\,\mathbb Eg\ge(3M_b/(4eM_aM_c))^s$. The argument extends to constant linear factors by limits. Rescaling to uniform width $W$ leaves the ratio unchanged, so I use

$$
D_s=\frac{(8e/3)^s}{1-2s},\qquad 0<s<1/2 .
$$

The results include the expression with the M11 constant and the optimistic substitution $D_s=1$. The latter quantifies the cost of the resampling factor without justifying its removal.

**Conditional computation.** Remove the origin, put $A=H_{S\setminus\{0\}}-E$, and solve $Ar=h$ with $h$ the indicator of its in-box neighbors. The block inverse gives $G_S(u,0;E)=r_u/(v_0-a)$ for $u\ne 0$, where $a=E+h^\top r$. Poles at fixed energy have probability zero under continuous uniform disorder. I integrate $|v_0-a|^{-s}$ exactly over the full interval of width $W$ using $\operatorname{sgn}(v-a)|v-a|^{1-s}/(1-s)$ and a stable difference formula when $a$ lies outside the interval. I multiply by the bond-weighted sum of $|r_u|^s$. Every other potential remains random, including the boundary-site potentials. The integrations are analytic and their numerical evaluation and the sparse factorization use binary64. Each energy uses independent draws. The calculation mirrors the positive half of the spectral band $[-(4+W/2),4+W/2]$. Flipping all potentials and the alternating sublattice sign maps $H$ to $-H$ in law.

## 3. Error control

**Validation.** Analytic conditioning versus Gauss–Jacobi or adaptive quadrature of dense inverses agreed to {{quadrature_error}} maximum relative error over {{validation_cases}} tiny-box checks. The production sparse solvers versus pivoted COLAMD agreed to {{ordering_error}} maximum relative error over the checks in [solver_timings.csv](solver_timings.csv). At $W={{validate_W}},L={{validate_L}},E={{validate_E}}$, {{validation_n}} paired draws with and without origin conditioning give observed variance reductions by factors {{variance_ratio}} at exponents {{variance_s}}. The largest paired mean discrepancy divided by its empirical standard error was {{validation_z}}. These diagnostics do not bound roundoff near unresolved poles in the larger boxes.

**Sampling.** For $s<1/2$, let $X$ be one conditional bond sum. Conditional Jensen and $(\sum_i x_i)^2\le B\sum_i x_i^2$ give $\operatorname{Var}X\le B^2K_{2s}$. A rigorous exact-arithmetic option is a median of block means. With independent blocks of length $\lceil 4B^2K_{2s}/\epsilon^2\rceil$, Chebyshev gives a per-block failure probability at most one quarter for error $\epsilon$. For $m$ blocks, Hoeffding bounds median failure by $e^{-m/8}$. A union bound allows a prescribed total error across energy and exponent choices. The table uses nominal pointwise Student intervals before taking the maximum over energy at the selected $s$. Pole tails, unusually large draws, and the selection over $s$ can make these nominal intervals optimistic. The diagnostic exponents $s\ge 1/2$ lack this variance argument. A proof via the median construction would also need a model for sampling continuous uniforms and validated sample enclosures.

**Energy interpolation.** Real energy shifts translate all $n=|S|$ onsite intervals. For $u\ne0$, compare boxes obtained by shifting one interval at a time by $d=|E-E'|\le W$. If the shifted coordinate is neither endpoint, integrating over the two endpoints first bounds a one-sided unmatched strip by $K_s d/W$. If the shifted coordinate is an endpoint, bound the matrix-element tail on that strip by the minimum of $d/W$ and $8/(Wa)$ at amplitude $a$. Integrating $s a^{s-1}$ times that minimum gives $K_s(d/W)^{1-s}$. The difference of two unmatched-strip integrals is bounded by their maximum, since both are nonnegative. These bounds hold as the centers of the other uniform intervals change. Hence, for the sampled boxes with $L\ge 1$,

$$
|F_s(S,E)-F_s(S,E')|\le B K_s\left[(n-2)d/W+2(d/W)^{1-s}\right].
$$

This uniform modulus applies across real eigenvalue poles and is a theorem for the disorder expectation. Its margin is far larger than the threshold on the actual mesh. An alternative would sample a uniform law of width $W+2d$ at a grid energy whose neighboring energies are within $d$. Inclusion of the translated boxes gives $F_{s,W}(E)\le(1+2d/W)^n F_{s,W+2d}(E_{\rm grid})$. This removes the additive continuity penalty by sampling a separate, widened distribution. It remains untested and would still need validated concentration around a very small mean.

**Escape conversion.** If the true full-box contraction is at most $b<1$ throughout the spectral band, ASFH's same-domain recurrence steps by at most $h=L+1$ in the max norm. On finite cubes big enough to accommodate all steps for any fixed distance $d$, iterate $\lfloor d/h\rfloor$ times to get $K_s b^{\lfloor d/h\rfloor}$. This gives the exponential rate $\mu=-\log b/h$ and prefactor $K_s/b$. The bound for the real-energy moments holds uniformly on those cubes before taking the infinite-volume limit. [ASFH, equation (2.25)](https://arxiv.org/pdf/math-ph/9910022#page=16)

For finite-volume eigenvectors, define $Q_s(x,y)=\sum_j|\phi_j(x)|^{2-s}|\phi_j(y)|^s$. Rank-one spectral averaging at $x$ gives the energy integral of the conditional eigenvector ratio to the power $s$, with density $W^{-1}\mathbf 1_{a(E)\in[-W/2,W/2]}$. This density follows by changing variables from $v_x$ to the eigenvalue, with derivative $|\phi_j(x)|^2$. Eigenvectors with zero weight at $x$ do not contribute. The uniform-pole moment on that support is at least $W^{-s}/(1-s)$, its value at a support edge. The rank-one formula bounds

$$
\mathbb E Q_s(x,y)\le
\frac{(1-s)W^s}{W}\int_{-4-W/2}^{4+W/2}\mathbb E|G(x,y;E)|^s\,dE.
$$

Cauchy–Schwarz in eigenvectors and disorder bounds $\mathbb E Q_1$ by the geometric mean of the corresponding bounds on $\mathbb E Q_s(x,y)$ and $\mathbb E Q_s(y,x)$. Since $|\langle y|e^{-itH}|x\rangle|^2\le Q_1^2\le Q_1$, summation over max-norm shells yields

$$
P_{\mathrm{esc}}(t;W,R)\le \min\left(1,\; (1+8/W)4^s
      \sum_{d=R+1}^{\infty}8d\,b^{\lfloor d/h\rfloor}\right).
$$

Finite cubes converge strongly at every finite time for the bounded short-range Hamiltonian. For each fixed shell the estimate holds on all sufficiently large cubes. Fatou's lemma passes the sums to the infinite lattice. The estimate also bounds the infinite-time Cesàro value and any ordinary limit that exists. The $K_s/b$ and $(1+8/W)4^s/b$ prefactors in the report refer to the smooth exponential versions. The actual shell calculation retains the integer steps.

## 4. Results

The sweep used {{solves}} sparse solves across {{grids}} disorder, size and grid combinations. The table shows the first **tested** half-side below one, or the absence of a crossing. Optimizing over individual $s$ values separately at each energy is also recorded below. A finite-box threshold on the grid is a diagnostic.

{{crossings}}

{{fine}}

### All-time implication

The table substitutes the best observed grid contractions into the conditional escape formula. It shows what the iteration would give if those values were valid upper bounds across the band. At the requested radii, even perfect contraction after one step would leave an uncontrolled inner shell whenever $R<L$.

{{escapes}}

The only certified interval from this calculation at the benchmark radii is $[0,1]$. M01 gives the comparison at finite times. M02's finite-box dephased values illustrate the scale of the target at long times with uncontrolled finite-volume bias.

{{reference}}

### Size and energy sweep

$L$ is the half-side, and $s$ minimizes the maximum estimated criterion over the energy grid. The nominal interval takes the maxima of the lower and upper pointwise endpoints at that $s$. The largest draw share is measured at the maximizing energy and exponent. The full energy-by-energy data, standard errors and sample-half means are in [criterion.csv](criterion.csv).

{{sizes}}

## 5. Complexity

Each sample solves one real sparse system with $(2L+1)^2-1$ sites and evaluates all exponents along the boundary. I use nested dissection with pivoted SuperLU or a sparse symmetric $LDL^\top$ factorization that reuses its symbolic pattern and falls back to LU if the residual check fails. The approximate work and memory are $O(L^3)$ and $O(L^2\log L)$ in the absence of severe pivot fill. Computing all moments from a common cavity solve adds $O(L)$ work per exponent. There is no propagation time dependence. Increasing $R$ changes the final shell sum, but useful control depends on the ratio $R/L$.

The production sweeps took {{cpu_hours}} CPU-hours, excluding solver pilots and checks. Timings are for the completed runs and include the pole integration. Per-draw timings use the central energy and serve as the anchor for extrapolation.

{{timings}}

I fit the log of the maximum estimated per-bond moment over the common central energies $\{0,1,2\}$, at fixed $s$, to an affine function of $L$. With $F_s/B\sim Ce^{-L/\xi_s}$, the full criterion has a factor asymptotically proportional to $L^3$, so even a short fractional-moment length can require a large box. The table shows the projected crossing from the largest four and largest three main-grid sizes, optimizing over the tested $s<1/2$. This forecast assumes central energies remain decisive and the tail slope persists. At weak disorder the sampled sizes may precede the exponential regime. For scale, the central-energy strip lengths at width 32 from M12 are {{transfer_lengths}}. The fitted moment length has a different definition from these Lyapunov lengths. The screening cost uses a half-unit energy step, 128 draws per energy and cubic scaling anchored at the largest measured size.

{{estimates}}

The additive continuity error alone overwhelms the threshold on the actual mesh.

{{mesh_allowances}}

I also applied two exact-arithmetic confidence constructions to the available sample sizes. For a lower test of grid failure, I cap each draw in criterion units at {{clip}} and normalize it by that cap. Under $b\le1$ its normalized mean is at most the reciprocal of the cap. A bounded-variable Chernoff test then uses the Bernoulli relative entropy at that mean. For the upper margin I use the variance bound and the one-sided Cantelli inequality. The table counts exponents for which at least one energy rejects $b\le1$. Both tests use a union bound over the full sampled family at a combined 95% confidence under exact arithmetic and independent uniform sampling. Floating-point draws and solves are unvalidated. The conservative upper margins by themselves cannot certify $b<1$.

{{sampling_limits}}

For a proof budget with the additive continuity estimate I allocate half the threshold to sampling error and half to continuity, optimistically assuming a negligible true $b$. The median-of-means column applies the variance proof above and a union bound at 95% confidence for one fixed $s$. For comparison, a hypothetical fully endpoint-integrated draw would be in $[0,BK_s]$. A bounded-variable upper interval based only on this range would require the stated draws even if every observation were zero. To see the floor, consider a distribution supported on the two range endpoints with mean equal to the allowed sampling margin. Its all-zero probability must be at most the per-energy failure probability. The resulting hours cost uses this optimistic floor for the particular additive-mesh construction, excluding validated arithmetic. The last column gives the mesh size if one instead tests the widened uniform law and permits a density multiplier of two. It measures the potential reduction in the number of energies while still requiring new moment estimates and validated concentration at each energy.

{{budgets}}

## 6. Trustable regime

The grid scores are *a-posteriori estimates* of criterion expressions at the sampled sizes, energies and exponents. The cross-checks support the conditional solver and the tested ordering. The sampling error near the contraction threshold is judged by repeated grids and sample halves. There is no certified full-band contraction from these runs. For $W$ in the benchmark and every requested $R$, the ASFH route returns no non-vacuous all-time guarantee or estimate of $P_{\rm esc}$. The reported $[0,1]$ is the deterministic probability interval from normalization, valid for all times. The rows at infinity use this all-time convention and therefore also cover the dephased probability.

## 7. Strengths / weaknesses / failure modes

- One cavity solve yields an exact-in-the-origin integral at every boundary bond and for all exponents. Coupling the exponents on the same disorder draws reduces noise when comparing them.
- Testing the full-box criterion avoids an exponential enumeration of depleted domains. The cost of this simplification is a squared boundary and resampling prefactor.
- The conditional integrand may still be large near resonances in the cavity. A few draws can dominate, and naive normal intervals need scrutiny even where a variance exists.
- Decreasing $s$ controls decoupling constants and increases the fractional moments, so finite boxes can fail even in a localized regime.
- The energy mesh and universal sampling constants dominate the cost of a certificate. On the observable side, a block recursion must already give useful control at distances comparable to the measurement radius.

## 8. Generalisation

The recurrence and spectral averaging bound other spatially resolved dynamics and spectral projections whenever the model has an appropriate conditional site distribution. The concentration and energy-shift argument adapt to bounded-density diagonal disorder when a corresponding two-site tail and a bound on the translated law are available. Other finite-degree lattices change the boundary counts and sparse elimination scaling. In an interacting Fock-space representation the disorder values of different configurations are usually correlated, so the two-site resampling and the graph interpretation of escape require separate arguments.

## 9. Open ideas

- A widened-uniform mesh could replace the additive continuity penalty. Checking its actual effect would separate continuity cost from sampling cost.
- Integration over both endpoints could use a common shift at fixed difference, with a two-by-two Schur complement. That would give a bounded statistic. To be useful at the full-box threshold it would need a distribution-sensitive concentration estimate or an analytic bound on rare contributions far below the universal range.
- Directional block weights and a locally sharper estimate of the correlator inside the first block could make a proven long-distance rate useful at observation radii smaller than the block size. The present shell bound leaves that regime open.
