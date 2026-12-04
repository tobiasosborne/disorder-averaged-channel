## 1. Model and conclusions

Use an open chain with a marked bulk site 0. Write the Hamiltonian in units of \(|J|\), gauge away the sign of the hopping, and put
\[
 H=\sum_x d_x n_x+2v\sum_x n_xn_{x+1}
       +\sum_x(c_x^\dagger c_{x+1}+c_{x+1}^\dagger c_x),\qquad
 d_x\overset{\rm iid}{\sim}N(0,\epsilon^{-2}).
\]
Here \(\epsilon=|J|/W>0\), \(\tau=|J||t|\), and \(v=V/(2|J|)\). Replacing \(n_xn_{x+1}\) by \((n_x-1/2)(n_{x+1}-1/2)\) leaves the bulk formulas below unchanged with both spectator sites present. The two forms may differ at open ends. The convention for the random field is its coefficient multiplying \(n_x\). In particular, a field multiplying a Pauli matrix requires a conversion.

Put \(Z=2n_0-1\) and use the normalized full trace \(\langle A\rangle=2^{-L}\operatorname{tr}A\). The random local memory loss is \(Y=1-\langle e^{i\tau H}Ze^{-i\tau H}Z\rangle\). Its moments average the same disorder realization across all copies. For integers \(k\ge1\), define
\[
 p_\tau(u)=\frac{\sin^2(\tau\sqrt{1+u^2})}{1+u^2},\qquad
 g(u)=\tfrac14 p_\tau(u-v)+\tfrac12 p_\tau(u)+\tfrac14 p_\tau(u+v),
 \qquad I_k(\tau,v)=\int_{\mathbb{R}}g(u)^k\,du .
\]

**Theorem 1 (bulk moments).** At fixed \(k,v,\tau\), uniformly over open chains containing sites \(-2,\ldots,2\), and in the thermodynamic limit,
\[
  \mathbb{E} Y^k=\frac{2\epsilon}{\sqrt\pi} I_k(\tau,v)+O_{k,v,\tau}(\epsilon^2).
\]
At \(\tau=0\), both sides vanish exactly. At \(\tau>0\), the coefficient is positive. The bridge/path proof below also gives additive \(o(\epsilon)\), uniformly for \(0\le\tau\le c\log(1/\epsilon)\) if \(c<1/(4k)\). The local-cut estimate extends the leading result to \(\tau\le\epsilon^{-\alpha}\) for \(\alpha<1/2\). Dressing the local spin to second order extends this to every fixed \(0\le\alpha<1\), and more generally to \(\epsilon(1+\tau)[1+\log(1/\epsilon)]\to0\). Both arguments are given in the appendices. The second coefficient in §5 is a fixed-time statement.

## 2. Exact support and the common-disorder Gaussian kernel

For a set of bonds \(T\), let \(H_T\) keep all diagonal terms and only hops on \(T\). Let \(F(T)=\mathbb{E} Y(H_T)^k\) and
\[
 A(S)=\sum_{T\subseteq S}(-1)^{|S|-|T|}F(T).
\]
Index bond \((x,x+1)\) by \(x\). For \(r=|S|\ge1\), the following bounds and identities hold in every finite open chain:
\[
 F(B)=\sum_{S\subseteq B} A(S),\qquad
 |A(S)|\le 2^k(2kr\sqrt{2\pi}\,\epsilon)^r e^{2kr\tau}.
 \tag{1}
\]
A coefficient can be nonzero only if \(S\) contains bond \(-1\) or 0 and successive sorted bond indices have gaps at most 2. Thus at rank \(r\) there are at most \(2r\,2^{r-1}\) candidates, regardless of chain length.

**Proof.**

\(\langle1\rangle1.\) **Express the memory as a transition probability.** In the occupation basis let \(z_\eta\in\{-1,1\}\) denote the initial local spin and \(U=e^{-i\tau H_T}\). Unitarity gives
\[
 Y(H_T)=2\,2^{-L}\sum_{\eta,\xi:z_\xi\ne z_\eta}|U_{\xi\eta}|^2 .
\]
Hence \(0\le Y\le2\). In the \(k\)th power there are \(k\) independent uniformly sampled initial configurations and \(k\) copies of the final-flip indicator. There is one shared field vector.

\(\langle1\rangle2.\) **Represent the evolution by paths at common ordered times.**

\(\langle2\rangle1.\) Expand the diagonal interaction-picture propagators, or equivalently expand the hopping part of the Liouville evolution on the tensor product of the \(k\) ket–bra pairs. A history of length \(n\) specifies, at ordered times \(0<s_1<\cdots<s_n<\tau\), a replica, ket or bra, and a bond at each event. Each event exchanges the two occupations when allowed and otherwise gives zero. Given initial configurations, these data determine the entire history and the final endpoints. The final trace keeps histories ending in equal ket and bra configurations within every replica, with local flips as in step 1. Each hopping matrix element in absolute value is at most 1.

\(\langle2\rangle2.\) On the time intervals, let \(q(s)=\sum_a(n_{\eta_a(s)}-n_{\xi_a(s)})\) be the vector of total ket minus bra occupations. Its jumps are \(b_j=\pm(e_x-e_{x+1})\) on the used bonds. Both endpoints have \(q=0\). Integration by parts gives \(\int_0^\tau q(s)ds=-\sum_j b_js_j\). The Gaussian characteristic function therefore multiplies each path by
\[
 \exp\!\left[-\frac{1}{2\epsilon^2}\left\|\sum_j b_js_j\right\|_2^2\right].
\]
The remaining diagonal interaction contributes a continuous phase of modulus 1, with exponent linear in the interval lengths. This occupation-time Gaussian is the characteristic-function counterpart of the Gaussian disorder/bridge method. The construction uses quenched replicas even for the second moment.

\(\langle2\rangle3.\) At finite volume the Dyson series converges absolutely, bounded by the exponential series with parameter \(2k|T|\tau\). Inclusion–exclusion therefore retains exactly the histories whose set of used bonds equals \(S\). Boolean inversion gives the first identity in (1), and \(F(\varnothing)=0\).

\(\langle1\rangle3.\) **Integrate \(r\) independent event times.**

\(\langle2\rangle1.\) The incidence vectors of distinct edges of an open chain are independent: eliminate a leaf of each nonempty forest component, then repeat. Choose one event per bond, with event-time variables \(y\in\mathbb{R}^r\) and incidence matrix \(B_S\) of the signed chosen columns. The rank is exactly \(r\), including for shared disorders across replicas. Some \(r\times r\) minor is a nonzero integer, so Cauchy–Binet gives \(\det(B_S^TB_S)\ge1\).

\(\langle2\rangle2.\) Holding the remaining event times fixed and extending the \(y\)-domain to \(\mathbb{R}^r\), the integral of the Gaussian is at most \((\sqrt{2\pi}\epsilon)^r/\sqrt{\det(B_S^TB_S)}\), by shifting and diagonalizing the quadratic form. The other \(n-r\) ordered times occupy a simplex of volume \(\tau^{n-r}/(n-r)!\).

\(\langle2\rangle3.\) Summing at most \((2kr)^n\) event words, the normalized initial weights sum to 1. The factor \(2^k\) comes from step 1. Sum the preceding bound over \(n\ge r\) to get (1).

\(\langle1\rangle4.\) **Determine which supports survive.**

\(\langle2\rangle1.\) If no chosen bond touches 0, \(n_0\) commutes with \(H_T\) for every \(T\subseteq S\). Thus \(A(S)=0\).

\(\langle2\rangle2.\) If successive bond indices differ by at least 3, at least one site between the two hopping pieces has no incident allowed hop. Its occupation is conserved for every subset \(T\). Condition on that occupation. The remaining Hamiltonians on opposite sides commute and act on separate factors, since the interactions are nearest-neighbor and diagonal. The local memory in the full normalized trace is independent of all hopping choices on the opposite side. The two values of the conditioned occupation are weighted equally for all those choices. Pairing subsets in the Boolean sum cancels \(A(S)\).

\(\langle2\rangle3.\) Choose one of the two anchor bonds, its position in the sorted list, and one of two gaps between each consecutive pair. This bounds the number of supports by \(2r2^{r-1}\). The diagonal interaction can connect two hopping intervals separated by one missing edge, which explains the allowed gap of 2. \(\square\)

## 3. Locality, truncation by rank, and the logarithmic window

**Lemma 2.** On restricting the chain to \([-R,R]\) intersected with its original sites, the norm error in \(Z(\tau)\) is at most \(\sum_{m>R}(4h\tau)^m/m!\), where \(h=1+2|v|\). This estimate is uniform in the onsite fields and in every choice of deleted hopping edges.

**Proof.**

\(\langle1\rangle1.\) Let \(Z_m(t)\) be the centered radius-\(m\) truncated evolution and \(\Delta_m=Z_m-Z_{m-1}\). Duhamel's formula compares the evolutions with an integral of \([H_m-H_{m-1},Z_{m-1}(s)]\) conjugated by unitary evolution. The new onsite terms commute. At most two boundary bonds remain, each of norm at most \(h\).

\(\langle1\rangle2.\) For \(m\ge2\) those bonds commute with \(Z_{m-2}(s)\). Therefore \(\|\Delta_m(t)\|\le4h\int_0^t\|\Delta_{m-1}(s)\|ds\). The initial case is \(\|\Delta_1(t)\|\le4ht\). Induction and telescoping give the claim, including when a radius meets an open endpoint. The convergent tail defines the infinite-volume dynamics of this observable, and moment errors are at most \(k2^{k-1}\) times that norm tail. \(\square\)

**Proposition 3.** At fixed \(\tau,v,k\), for every fixed \(m\ge1\),
\[
 F(B)=\sum_{1\le |S|\le m} A(S)+O_{m,k,\tau,v}(\epsilon^{m+1}),
 \tag{2}
\]
where supports range over the original chain. In the growing-time regime \(\tau\le cD\), \(D=\log(1/\epsilon)\), the error after retaining singleton terms is \(o(\epsilon)\) whenever \(c<1/(4k)\).

**Proof.**

\(\langle1\rangle1.\) At fixed time take \(R=\lceil(m+3)D/\log D\rceil\) for sufficiently large \(D\). The factorial bound and \(n!\ge(n/e)^n\) make the tail \(o(\epsilon^{m+1})\). Every anchored support of size at most \(m+1\) lies within a fixed distance of 0, including its exterior spectator sites. Once the box contains these sites, its coefficient agrees with the full-chain coefficient. This also covers a clipped box with original open endpoints.

\(\langle1\rangle2.\) For exactly \(m+1\) bonds, the support count and (1) give \(O(\epsilon^{m+1})\). For the rest put \(b\le2R\) equal to the number of box bonds. Since \(\binom br\le(eb/r)^r\), the sum of absolute contributions at rank \(r\) is bounded by \(2^k[C_k b\epsilon e^{2k\tau}]^r\), with \(C_k=2ek\sqrt{2\pi}\). The geometric tail beginning at \(m+2\) is \(o(\epsilon^{m+1})\). This proves (2).

\(\langle1\rangle3.\) For \(\tau\le cD\), instead take \(R=\lceil KD\rceil\). For \(K>4ehc\) sufficiently large that \(K\log[K/(4ehc)]>2\), the factorial tail is \(o(\epsilon)\). The geometric tail from rank two is \(O(D^2\epsilon^{2-4kc})=o(\epsilon)\) at the stated \(c\). \(\square\)

## 4. Singleton evaluation and fluctuation coefficients

**Lemma 4.** For a single retained bond touching the origin, with a spectator on each side, \(Y=g(u)\) exactly, where \(u=(d_x-d_{x+1})/2\). Consequently
\[
 A(\{x\})=\frac{\epsilon}{\sqrt\pi}\int_{\mathbb{R}}
        e^{-\epsilon^2u^2}g(u)^k\,du .
 \tag{3}
\]

**Proof.**

\(\langle1\rangle1.\) The \(00\) and \(11\) states do not move. In the singly occupied sector, fix the two neighboring static occupations \(n_\ell,n_r\). The off-diagonal matrix element is 1, and half the diagonal difference is \(u+v(n_\ell-n_r)\). Direct exponentiation of the two-level Hamiltonian gives the transfer probability \(p_\tau(u+v(n_\ell-n_r))\).

\(\langle1\rangle2.\) Half of the initial full-trace states are singly occupied. This factor cancels the 2 in the memory/transition identity. The spectator difference has probabilities \(1/4,1/2,1/4\) for its three values. Thus one first averages over spectators to get \(g(u)\), then raises to the \(k\)th power. The field half-difference has density \(\epsilon e^{-\epsilon^2u^2}/\sqrt\pi\). This proves (3). \(\square\)

**Proof of Theorem 1.**

\(\langle1\rangle1.\) All singletons other than the two touching 0 vanish by §2. For fixed \(v\), \(0\le g(u)\le C_v/(1+u^2)\) uniformly in time. Using \(1-e^{-x}\le\min(1,x)\) and splitting at \(|u|=1/\epsilon\), replacing the Gaussian by 1 in (3) costs \(O_v(\epsilon^2)\), uniformly in \(\tau\). For \(k\ge2\), \(\int u^2 g(u)^kdu<\infty\) and the cost is \(O_{k,v}(\epsilon^3)\).

\(\langle1\rangle2.\) Add the two contributions and apply Proposition 3 for the fixed and growing time claims from paths. Nonnegativity and the fact that \(p_\tau\) is continuous and positive on some interval for \(\tau>0\) give strict positivity. Lemma 2 permits the thermodynamic limit. \(\square\)

**Corollary 5.** The leading mean is independent of \(v\). At fixed positive time,
\[
 \operatorname{Var}Y=\frac{2\epsilon}{\sqrt\pi} I_2(\tau,v)
           +O_{v,\tau}(\epsilon^2).
\]
For every \(v\ne0\),
\[
 \tfrac38\int p_\tau^2<I_2(\tau,v)<\int p_\tau^2.
\]
The lower bound is attained in the limit \(|v|\to\infty\) at the level of these coefficients.

**Proof.**

\(\langle1\rangle1.\) Integrating translations gives \(I_1=\int p_\tau\). The square of the mean has order \(\epsilon^2\). Jensen's inequality for the three weights gives the upper bound. Equality would imply, by continuity, invariance of the nonzero decaying function \(p_\tau\) under translation by \(v\ne0\), which is impossible.

\(\langle1\rangle2.\) Squaring \(g\), the diagonal weights sum to \(3/8\). All cross integrals are strictly positive, since the functions are positive except on discrete sets. As \(|v|\to\infty\), those overlaps vanish by square-integrability and approximation by compactly supported functions. \(\square\)

## 5. Second-order coefficient from finite clusters

**Proposition 6.** At fixed \(v,k,\tau>0\), for a bulk site far enough to include sites \(-4,\ldots,4\), write
\[
 \mathcal{P}=\{(-3,-1),(-2,-1),(-1,0),(-1,1),(-2,0),(0,1),(0,2)\}.
\]
Each pair specifies two bond indices. There exist finite computable real coefficients \(a_S=\lim_{\epsilon\downarrow0}\epsilon^{-2}A(S)\) such that
\[
 \mathbb{E} Y^k=\frac{2\epsilon}{\sqrt\pi}I_k(\tau,v)
    +\epsilon^2\left[\sum_{S\in\mathcal{P}}a_S-2\mathbf{1}_{k=1}\right]+o(\epsilon^2).
 \tag{4}
\]
A convergent formula below defines each \(a_S\). No sign assumption about the pair coefficients enters. More generally, each *individual* fixed support has a leading scaled limit \(a_S^{(r)}=\lim_{\epsilon\downarrow0}\epsilon^{-r}A(S)\), which may be zero. At higher orders, subleading terms of the lower-rank supports can also contribute.

**Proof.**

\(\langle1\rangle1.\) **Take the individual-support limit.**

\(\langle2\rangle1.\) In each path from §2, denote the unchosen ordered times by \(x\) and the chosen times by \(y\). Every column belongs to the range of \(B_S\), so there is a unique linear \(y_0(x)\) making \(\sum_j b_js_j=B_S(y-y_0(x))\). Let \(\Phi(x,y)\) be the remaining path weight, including hopping signs and the interaction phase, extended continuously by its linear phase formula beyond the simplex. The discrete indicators and matrix elements are fixed for the given word and configurations.

\(\langle2\rangle2.\) Substitute \(y=y_0(x)+\epsilon z\). For fixed \(x,z\), membership in the open simplex stabilizes as \(\epsilon\downarrow0\), since each defining inequality is affine in \(\epsilon\). Write \(\chi(x,z)\) for this limiting indicator. Explicitly, a strictly violated base inequality gives 0; a strict satisfied one imposes no condition; a base equality requires that its first-order change point into the open simplex. This definition retains contributions from one-sided Gaussian limits at coincident event times.

\(\langle2\rangle3.\) The limiting scaled contribution of that word, before the normalized initial-state sum and factor \(2^k\), is
\[
 \int_{0<x_1<\cdots<x_{n-r}<\tau}\!dx\;\Phi(x,y_0(x))
 \int_{\mathbb{R}^r} e^{-\|B_Sz\|^2/2}\chi(x,z)\,dz .
\]
For \(n=r\) the outer integral denotes evaluation. Dominated convergence follows from the Gaussian bound of §2 on this product domain. That same bound, divided by \(\epsilon^r\), is summable over words and orders at fixed \(\tau,r,k\). Summing the displayed formula with the original trace weights gives \(a_S^{(r)}\). Reality follows from the finite-\(\epsilon\) identity. Truncating at order \(N\ge r\) incurs at most
\[
 2^k(2kr\sqrt{2\pi})^r\sum_{j>N-r}(2kr\tau)^j/j!.
\]

\(\langle1\rangle2.\) **Evaluate the singleton density correction.**

\(\langle2\rangle1.\) For \(k\ge2\) the correction is \(O(\epsilon^3)\) per singleton by §4. For \(k=1\) and fixed shift \(a\in\{0,v,-v\}\), put \(y=\epsilon u\). Then
\[
 \epsilon^{-1}\int(1-e^{-\epsilon^2u^2})p_\tau(u+a)\,du
 =\int \frac{1-e^{-y^2}}{\epsilon^2+(y+\epsilon a)^2}
    \sin^2\!\left(\tau\sqrt{1+(y/\epsilon+a)^2}\right)dy .
\]

\(\langle2\rangle2.\) The integrand is bounded by an integrable constant multiple of \((1-e^{-y^2})/y^2\), because \(y^2\le C_a[\epsilon^2+(y+\epsilon a)^2]\). On compact sets bounded away from 0, the phase is \(\tau(|y|/\epsilon+a\operatorname{sgn}y)+o(1)\) uniformly. The oscillating cosine in the double-angle formula integrates to zero by the Riemann–Lebesgue lemma. Approximation by such compact sets gives the limit \(\tfrac12\int(1-e^{-y^2})/y^2\,dy=\sqrt\pi\), by integration by parts. With the factor in (3), each singleton contributes \(-\epsilon^2+o(\epsilon^2)\) beyond its leading term.

\(\langle1\rangle3.\) At rank two §2 lists exactly the seven candidates displayed above. All rank-three and higher terms together are \(O(\epsilon^3)\) by (2). Apply steps 1 and 2 to finish (4). \(\square\)

## 6. Dephasing of the leading coefficients

Write \(f(u)=1/(1+u^2)\). Merge coincident shifts in the representation \(g(u)=\sum_a w_a p_\tau(u+a)\), so for \(v=0\) the single weight is 1. For fixed \(v\),
\[
 \lim_{\tau\to\infty} I_1=\pi/2,\qquad
 \lim_{\tau\to\infty} I_2=
 \frac{3\pi}{16}\sum_a w_a^2
 +\sum_{a\ne b}w_aw_b\frac{\pi}{2[4+(a-b)^2]} .
 \tag{5}
\]
The pair sum is ordered. For \(v\ne0\), the right side is
\[
 \frac{9\pi}{128}+\frac{\pi}{4(4+v^2)}
               +\frac{\pi}{16(4+4v^2)}.
\]
At \(v=0\) it equals \(3\pi/16\); the \(v\ne0\) expression tends to \(19\pi/128\) as \(v\to0\). These orders of limits resolve or merge the shifted frequencies differently.

**Proof.**

\(\langle1\rangle1.\) Expand the trigonometric factors into cosines. Each nonconstant phase is a multiple of \(\omega_a(u)=\sqrt{1+(u+a)^2}\) or a sum/difference of two such functions. A difference for distinct shifts is nonconstant because \(\omega_a'(u)=(u+a)/\sqrt{1+(u+a)^2}\) is strictly increasing as a function of its argument. A sum is nonconstant from its growth at infinity. On any compact interval the derivative of each nonconstant real-analytic phase has finitely many zeros. Discard arbitrarily small neighborhoods of them and the far tails of the integrable amplitude; changing variables on the remaining monotone intervals and applying Riemann–Lebesgue shows the oscillatory integrals vanish.

\(\langle1\rangle2.\) The surviving averages of \(\sin^2\), \(\sin^4\), and the cross product at distinct shifts are \(1/2,3/8,1/4\), respectively. Use \(\int f=\pi\), \(\int f^2=\pi/2\), and \(\int f(u+a)f(u+b)du=2\pi/[4+(a-b)^2]\); the last follows from \(\widehat f(s)=\pi e^{-|s|}\) and Fourier inversion. Substituting the weights yields (5). \(\square\)

For a single retained bond, its time-averaged memory is \(\bar g=\tfrac12\sum_aw_af(u+a)\). The difference between \(\lim_{\tau\to\infty}\int g^2\) and \(\int\bar g^2\) equals \((\pi/16)\sum_aw_a^2\), by subtraction in (5). Thus dephasing the instantaneous variance and forming the disorder variance of the time-averaged dimer give distinct coefficients. The calculation proves the iterated strong-disorder, then long-time limit; it also applies along diverging times within a proven uniform leading-order window. It does not evaluate the diagonal-ensemble variance of the full interacting chain at fixed disorder.

## Comparison with previous work

Haldar, Scoquart, Alet and Laflorencie used two- and three-site resonances to explain peaks of the local autocorrelation in the random-field XXZ chain, including the bulk Heisenberg value $5/8$. Here the time-averaged isolated-bond autocorrelation at $u=0$, $v=1$ is also $5/8$, by Lemma 4. The present expansion gives integrated resonance weights and fluctuation coefficients at specified times, with a chain-size-independent error. Peak positions alone leave these weights undetermined. [Haldar et al., Phys. Rev. B 114, 024208 (2026)](https://doi.org/10.1103/q3r8-6vyt).

Earlier work describes rare-pair corrections to remanent magnetization and independent resonant dimers after a quench. Multiple-resonance approaches model the much longer-time evolution. An exact disorder-averaged influence matrix has also been constructed for disordered Floquet spin chains. The estimates here concern the specified continuous-time Hamiltonian and do not assume the stability of localized eigenstates. [Ros and Müller (2017)](https://doi.org/10.1103/PhysRevLett.118.237202), [Benini et al. (2020 preprint)](https://arxiv.org/abs/2008.12719), [Long et al. (2023)](https://doi.org/10.1103/PhysRevLett.131.106301), [Sonner, Lerose and Abanin (2020 preprint)](https://arxiv.org/abs/2012.00777).

Rigorous quasi-locality and slow-relaxation results control other observables or other sectors, in some cases for substantially longer times. The observable-specific distribution coefficients here address a different question. [De Roeck et al. (2023)](https://arxiv.org/abs/2308.08462), [Elgart and Klein (2026 preprint)](https://arxiv.org/abs/2602.01441).

## Sources and scope

Kurečić and Osborne give the Gaussian stochastic-integral representation and develop applications to disordered dynamics. The local interacting-chain asymptotic, its cluster bounds, and the second-coefficient formula here are derived above. [I. Kurečić and T. J. Osborne, Phys. Rev. A 107, 042213 (2023)](https://doi.org/10.1103/PhysRevA.107.042213).

The deterministic locality argument in §3 is a direct one-dimensional boundary iteration. For the general propagation-of-correlations framework see [B. Nachtergaele, Y. Ogata and R. Sims, J. Stat. Phys. 124, 1–13 (2006)](https://doi.org/10.1007/s10955-006-9143-6).

These estimates concern the normalized full trace, independent Gaussian site fields, and a nearest-neighbor open chain. Independence of incidence vectors changes on a cycle. The estimates give neither a fixed-disorder infinite-time plateau nor localization of the full many-body dynamics.

\newpage

## Appendix. A polynomial time window for local memory

This appendix proves a time-uniform estimate for the return loss in both models. It uses a local unitary rotation after the single-bond dynamics has been identified. For the Anderson model, the estimate applies at a specified vertex of any simple graph of bounded degree with hopping of modulus $|J|$ on every edge. For the interacting model, it applies in the bulk of the nearest-neighbour chain with interaction $Vn_jn_{j+1}$. In both cases the independent site fields are $N(0,W^2)$ and $J\ne0$.

Write $\varepsilon=|J|/W$, $\tau=|Jt|$, $T=1+\tau$, and divide the Hamiltonian by $|J|$. Orient each edge arbitrarily. Its dimensionless bare detuning is $d_e=(h_i-h_j)/|J|$. All constants below are uniform in the volume and in the fields, apart from the stated dependence through the $d_e$. They may depend on the degree bound, $|V/J|$ and the fixed integer moment order $k\ge1$.

### Theorem P. Local return and spin-memory losses

For the single particle set $Y=1-|\langle x|U|x\rangle|^2$. For the spin chain put $Y=1-2^{-L}\operatorname{tr}(Z_x U^* Z_x U)$ and take the full infinite-temperature trace. Let $I$ be the edges meeting $x$. Write $Y_e$ for the loss with just edge $e$ allowed to exchange particles locally, and with its two exterior occupations frozen in the spin-chain case. The latter still participate in the trace and their diagonal interactions are retained. The isolated-bond observable has exactly the same random detuning as in the full model.

For $0<\varepsilon T\le1$, one has
$$
\left|\mathbb{E} Y^k-\sum_{e\in I}\mathbb{E} Y_e^k\right|
\le C_k (\varepsilon T)^2
            [1+\log(1/(\varepsilon T))]^2. \tag{P1}
$$
In particular the error is $o(\varepsilon)$ uniformly on $0\le \tau\le\varepsilon^{-\alpha}$ for every fixed $0\le\alpha<1/2$. This gives a window in hopping units. It is not a bound uniform over all times.

### Proof of the local cutting estimate

**$\langle1\rangle1$.** Deleting one hopping edge $e$ changes the full unitary in operator norm by at most $C m_e$, where
$$
m_e=\min\{1,T/|d_e|\}.
$$
Set $m_e=1$ at $d_e=0$. The estimate holds after any subset of other hopping edges has already been deleted.

**$\langle2\rangle1$.** Write the remaining Hamiltonian as $H=F+B$, with $F$ the site fields. Write the hopping term as $K_e=A_e+A_e^*$, choosing its oriented partial isometry (including its phase) so that $[F,A_e]=d_e A_e$. If $d_e\ne0$, set $S_e=(A_e-A_e^*)/d_e$. Then $S_e^*=-S_e$, $[S_e,F]=-K_e$, and $\|S_e\|\le 2/|d_e|$.

**$\langle2\rangle2$.** Only boundedly many terms of $B$ meet $e$; all other terms commute with $S_e$. Hence $\|[S_e,B]\|+\|[S_e,K_e]\|\le C/|d_e|$. The same statement holds on one-particle graphs and for the even fermionic terms on the chain. For $R=e^{S_e}He^{-S_e}-(H-K_e)$, integrate the conjugation derivative from zero to one. The field part of $R$ is $K_e-\int_0^1e^{sS_e}K_e e^{-sS_e}\,ds$, of norm at most $\|[S_e,K_e]\|/2$. The remaining term has norm at most $\|[S_e,B]\|$.

**$\langle2\rangle3$.** Duhamel's formula for two unitary evolutions gives a propagator difference at most $\tau\|R\|$ in the rotated basis. Undoing the rotation costs at most $2\|e^{S_e}-1\|\le2\|S_e\|$. Taking the smaller of this estimate and the trivial bound $2$ proves the assertion, including $d_e=0$.

**$\langle1\rangle2$.** Deleting a set $D$ of edges costs at most $C\sum_{b\in D}m_b$. Apply $\langle1\rangle1$ successively and use the triangle inequality. The constant in each step is independent of the deletions. $\square$

### Proof of Theorem P

**$\langle1\rangle1$.** The square root $a(U)=\sqrt{Y}$ is nonnegative, bounded, and Lipschitz in $U$ with volume-independent constant.

**$\langle2\rangle1$.** For the particle, $a(U)=\|(1-|x\rangle\langle x|)U|x\rangle\|$. For the spin, $a(U)=\|[Z_x,U]\|_{2,\mathrm{tr}}/\sqrt{2}$, where $\|A\|_{2,\mathrm{tr}}^2=2^{-L}\operatorname{tr}(A^*A)$. Expand the square and use $Z_x^2=1$ and unitarity. The trace of the product of the two Hermitian spins is real by cyclicity. The triangle inequality gives Lipschitz constants $1$ and $\sqrt2$, respectively.

**$\langle1\rangle2$.** Choose $e\in I$ of smallest $|d_e|$, breaking ties deterministically. Write $a_e=\sqrt{Y_e}$. Then $a(U)+a_e\le C m_e$ and $|a(U)-a_e|\le C\sum_{b\in D(e)}m_b$, where $D(e)$ is a bounded set disjoint from $\{e\}$.

**$\langle2\rangle1$.** Deleting all edges in $I$ gives zero loss, since $|x\rangle$ is then an eigenvector or $Z_x$ commutes with the Hamiltonian. By the cutting estimate and Lipschitz continuity, $a(U)\le C\sum_{b\in I}m_b\le C|I|m_e$. Deleting $e$ in the isolated-bond experiment likewise gives $a_e\le C m_e$. If $I$ is empty the theorem holds identically.

**$\langle2\rangle2$.** In the particle case take $D(e)$ to consist of every other edge touching either endpoint of $e$. In the spin case, for $e=(i,i+1)$ delete the hopping on $(i-2,i-1),(i-1,i),(i+1,i+2),(i+2,i+3)$ when present. Both exterior occupation operators are then conserved. On fixing their values, the dimer and distant regions evolve independently up to scalar terms, so that the local full trace gives precisely $Y_e$. The analogous statement for the particle follows from its invariant two-site subspace. Apply the cutting estimate to these deletions.

**$\langle1\rangle3$.** Pointwise, relative to the selected edge, the difference between $Y^k$ and $\sum_{b\in I} Y_b^k$ is bounded in absolute value by a sum of $C_k m_b m_c$ over a fixed bounded set of pairs of *distinct* edges, independently of the choice of $e$.

**$\langle2\rangle1$.** Since $a(U)$ and $a_e$ are bounded, factorizing the difference of their $2k$-th powers gives $|Y^k-Y_e^k|\le C_k(a(U)+a_e)|a(U)-a_e|$. Apply $\langle1\rangle2$. For every omitted $b\in I$, $Y_b^k\le C_k m_b^2\le C_k m_e m_b$. Take the union of the possible pairs over all choices of $e$. The number of pairs depends only on the degree. This step uses the factor $a(U)+a_e$; estimating the difference of the two moments by a first power of the unitary error alone loses a disorder factor.

**$\langle1\rangle4$.** For two distinct edges of a simple graph and $0<\varepsilon T\le1$,
$$
\mathbb{E}[m_b m_c]\le C (\varepsilon T)^2[1+\log(1/(\varepsilon T))]^2 .
$$

**$\langle2\rangle1$.** The centered Gaussian vector $(\varepsilon d_b,\varepsilon d_c)$ has variances $2$ and covariance $0$ or $\pm1$ according to whether the edges meet. The joint density is bounded by $C\exp[-c(s^2+u^2)]$ with absolute positive constants. Thus the expectation is at most a constant times the square of $\int_{\mathbb{R}} e^{-cs^2}\min(1,\varepsilon T/|s|)\,ds$. Split the integral at $|s|=\varepsilon T$ and $|s|=1$ to obtain the bound.

**$\langle1\rangle5$.** Take expectations in $\langle1\rangle3$ and insert $\langle1\rangle4$. Dividing the bound by $\varepsilon$ gives a quantity tending to zero uniformly in the stated time window. All bounds hold in every finite volume with the prescribed local geometry. Passing to the infinite-volume local observable at fixed parameters preserves them, by bounded convergence and the local thermodynamic limit. For the particle this limit also follows by a hopping expansion with bounded hopping in the interaction picture of $F$. For the spin chain a nearest-neighbour locality estimate after removing the site fields applies. $\square$

### Corollary P. Coefficients and order of limits

For $u=d_e/2$ its density is $(\varepsilon/\sqrt\pi)e^{-\varepsilon^2u^2}$. Define $p(u)=\sin^2(\tau\sqrt{1+u^2})/(1+u^2)$ and set $v=V/(2|J|)$. For the particle let $f=p$; for the bulk spin chain let $f(u)=[p(u-v)+2p(u)+p(u+v)]/4$. Writing $z=|I|$, one has
$$
\mathbb{E} Y^k=\frac{z\varepsilon}{\sqrt\pi}\int_{\mathbb{R}} f(u)^k\,du
 + O_k\left(\varepsilon^2+
 (\varepsilon T)^2[1+\log(1/(\varepsilon T))]^2\right). \tag{P2}
$$

**$\langle1\rangle1$.** The transition matrix on the singly occupied dimer, up to a scalar and a choice of hopping phase, is the exponential of $u\sigma_z+\sigma_x$. Squaring this matrix's generator gives $(1+u^2)I$ and evaluating its exponential gives $p$. For the spin, half the central configurations are flippable, and a flip changes the spin product from $+1$ to $-1$. The outside occupations shift $u$ by $-v,0,v$ with probabilities $1/4,1/2,1/4$. This proves $Y_e=f(u)$.

**$\langle1\rangle2$.** Uniformly in time, $0\le f^k\le f\le C_v/(1+u^2)$. The error in replacing $e^{-\varepsilon^2u^2}$ by one inside the integral, including its prefactor, is $O_v(\varepsilon^2)$. Indeed $1-e^{-\varepsilon^2u^2}\le\min(1,\varepsilon^2u^2)$ and the two pieces at $|u|=1/\varepsilon$ have the required order. Substitution in (P1) proves (P2). $\square$

The logarithms come from averaging inverse field gaps. The proof bounds many realizations in absolute value and controls the *local observable*; it makes no assertion about an optimal exponent, spectral localization, a growing spatial separation, or the limit $t\to\infty$ at fixed $W$. In physical units the window includes $|t|\le |J|^{-1}(W/|J|)^\alpha$ for every fixed $\alpha<1/2$. The dressed-observable estimate below gives a longer window.

### The rare-event distribution

Fix $\tau>0$ and model parameters $v,k$ as above. For each fixed threshold $0<h<1$ in either model, the return or memory loss satisfies
$$
\lim_{\varepsilon\downarrow0}\frac{\mathbb{P}(Y>h)}{\varepsilon}
     =\frac{z}{\sqrt\pi}\,|\{u\in\mathbb{R}:f(u)>h\}|. \tag{P4}
$$
The same result extends to continuous probes supported away from zero, by integration against the image of $z\,du/\sqrt\pi$ under $f$. Formula (P4) concerns losses of specified positive size. It does not characterize the much smaller loss in a typical sample.

**$\langle1\rangle1$.** On $[0,2]$ define the finite measure $\eta_\varepsilon(B)=\varepsilon^{-1}\mathbb{E}[Y\,\mathbf{1}_{\{Y\in B\}}]$. By (P2) its total mass and each integer moment converge to those of the image of $(z/\sqrt\pi) f(u)\,du$ under $u\mapsto f(u)$. These measures have bounded masses. The polynomial approximation theorem on a compact interval now gives weak convergence.

**$\langle1\rangle2$.** The real-analytic function $f$ is nonconstant at $\tau>0$, tends to zero at infinity and has a discrete level set at positive $h$. The limiting measure assigns that level zero mass. Integrating $\mathbf{1}_{\{y>h\}}/y$ against $\eta_\varepsilon$ gives (P4) by approximation by continuous functions. Division by $y$ is bounded on every compact set separated from zero. $\square$


## Extending the time window by dressing the local spin

In this section energies are in hopping units. Write $d_x=h_x/|J|$, $v=V/(2|J|)$ and use $Y$, $p$, $f$ as in Theorem P. In the chain $g=f$, and $I_k$ denotes the integral of $g^k$. For the bounded-degree Anderson graph see the corollary below. Write \(H=D_0+I+T\), where \(D_0=\sum d_xn_x\), \(I=2v\sum n_xn_{x+1}\), and \(T=\sum T_b\) is the nearest-neighbor hopping. Let \(\delta_b=d_x-d_{x+1}\), \(M=1+\tau\), and \(\ell_\epsilon=1+\log(1/\epsilon)\), for \(0<\epsilon\le1/2\). Constants may depend on fixed \(v,k\).

**Theorem.** Uniformly in chain length for a marked bulk site, if \(\epsilon M\ell_\epsilon\to0\), then
\[
  \mathbb{E} Y^k=\frac{2\epsilon}{\sqrt\pi} I_k(\tau,v)+o(\epsilon).
\]
In particular this covers \(0\le\tau\le\epsilon^{-\alpha}\) for each fixed \(\alpha<1\). More explicitly, on the indicated window the additive error is at most \(C_{k,v}\epsilon\sqrt{\epsilon M\ell_\epsilon}\). This is an absolute error at times approaching zero.

**Proof.**

\(\langle1\rangle1.\) **Establish local estimates for deleting hops.**

\(\langle2\rangle1.\) Write \(R_b=c_x^\dagger c_{x+1}\), \(T_b=R_b+R_b^\dagger\), and \(S_b=(R_b-R_b^\dagger)/\delta_b\) whenever \(\delta_b\ne0\). Then \([D_0,S_b]=T_b\). If \(H'=H-T_b\), then
\[
 H S_b-S_bH'=T_b+[I+T,S_b]+S_b T_b .
\]
Only finitely many local terms occur in the commutator, so the norm of the last two terms is at most \(C_v/|\delta_b|\). Integration of the derivative of \(e^{-i(\tau-s)H}S_be^{-isH'}\), followed by Duhamel's formula, gives
\[
 \|e^{-i\tau H}-e^{-i\tau H'}\|\le C_v\min(1,M/|\delta_b|).
\]
The same proof works with any subset of the other hopping terms present.

\(\langle2\rangle2.\) To isolate an incident dimer, delete the bonds crossing the boundaries of that dimer and the outer incident bonds of its two spectator sites. There are at most four deleted bonds, none equal to the dimer bond. The spectators are conserved. Conditioning on their occupations splits the dimer and exterior Hamiltonians into commuting factors, giving exactly the singleton \(Y_i=g(\delta_i/2)\) in the normalized trace. The memory difference is at most twice the unitary norm difference, and \(x\mapsto x^k\) is Lipschitz on \([0,2]\). Thus the error in \(Y^k\) on isolating dimer \(i\) is bounded by \(C_{k,v}\sum_{b\text{ deleted}}\min(1,M/|\delta_b|)\).

\(\langle1\rangle2.\) **Construct an almost conserved spin when the two incident gaps are large.** Let \(i\) range over the two incident bonds. Work on the event \(G_D=\{\min_i|\delta_i|>D\}\), with \(D\ge1+4|v|\).

\(\langle2\rangle1.\) For \(i=(x,x+1)\), \([D_0+I,R_i]=L_iR_i\), where \(L_i=\delta_i+2v(n_{x-1}-n_{x+2})\) and a missing spectator occupation is taken as zero. Let \(s_i=1\) if 0 is the left endpoint and \(s_i=-1\) if 0 is the right endpoint. Since \([T_i,Z]=-2s_i(R_i-R_i^\dagger)\), the Hermitian operator
\[
 A_i=2s_i L_i^{-1}T_i
\]
satisfies \([D_0+I,A_i]=-[T_i,Z]\). The inverse acts only on exterior spectator occupations, commutes with \(T_i\), and has norm at most \(2/|\delta_i|\). Thus \([T_i,A_i]=0\).

\(\langle2\rangle2.\) The remaining commutators \(C_{ij}=[T_j,A_i]\) involve only \(j\ne i\) at index distance at most 2. Split each into at most four oriented commutators \(C_{ij}^{\sigma\rho}=[R_j^\rho,2s_iL_i^{-1}R_i^\sigma]\), where \(R^+=R\), \(R^-=R^\dagger\), and signs in frequencies have values \(\pm1\). By the derivation property and commutation of \(D_0\) with \(L_i\),
\[
 [D_0,C_{ij}^{\sigma\rho}]=(\sigma\delta_i+\rho\delta_j)C_{ij}^{\sigma\rho},
 \qquad \|C_{ij}^{\sigma\rho}\|\le 8/|\delta_i|.
\]
All these nonconstant Gaussian denominators are nonzero almost surely. Put
\[
 B_{ij}=-\sum_{\sigma,\rho}
  \frac{C_{ij}^{\sigma\rho}}{\sigma\delta_i+\rho\delta_j}.
\]
This operator is Hermitian: adjunction negates the commutator and negates the frequency of its oppositely oriented term. It has fixed bounded support and \([D_0,B_{ij}]=-C_{ij}\).

\(\langle2\rangle3.\) Set \(Q=Z+\sum_i A_i+\sum_{ij}B_{ij}\). All first-order terms and the \(C_{ij}\) cancel. Only \([H,Q]=\sum_{ij}[I+T,B_{ij}]\) remains. Each summand is bounded by \(C_v\|B_{ij}\|\), because only a bounded number of terms overlap the support. The exact inequality \(\|Z(\tau)-Z\|\le2\|Q-Z\|+\tau\|[H,Q]\|\) now gives on \(G_D\)
\[
 \|Z(\tau)-Z\|\le C_v\sum_i\frac1{|\delta_i|}
 + C_v M\sum_{i,j,\sigma,\rho}
    \frac1{|\delta_i|\,|\sigma\delta_i+\rho\delta_j|}.
 \tag{D1}
\]
No small-denominator truncation of \(B_{ij}\) is required in this pointwise inequality.

\(\langle1\rangle3.\) **Average (D1) on the far event.**

\(\langle2\rangle1.\) For \(i\ne j\) the two gaps have variances \(2\epsilon^{-2}\) and covariance of magnitude at most \(\epsilon^{-2}\). Thus \(\delta_j\mid\delta_i=x\) has density bounded by \(C\epsilon\), uniformly in \(x\). The same holds for \(y=\sigma\delta_i+\rho\delta_j\) conditional on \(\delta_i=x\). For every \(a>0\), integrating the cap on the line gives
\[
 \mathbb{E}[\min(1,a/|y|)^2\mid x]\le C\epsilon a .
\]
The first term of (D1) squared and integrated on \(|x|>D\) costs at most \(C\epsilon/D\). For a product term in (D1), use the displayed bound with \(a=M/|x|\). Then integrate \(x\) on \(|x|>D\ge1\); splitting at \(1/\epsilon\) gives \(\mathbb{E}[|x|^{-1};\ |x|>D]\le C\epsilon\ell_\epsilon\).

\(\langle2\rangle2.\) The trace identity \(Y=\tfrac12\langle (Z(\tau)-Z)^2\rangle\), together with \(Y\le2\), bounds \(Y^k\) by a constant times the square of the norm in (D1) capped at 1. There is a bounded number of terms, and \(\min(1,\sum u_j)^2\le N\sum\min(1,u_j)^2\) for \(N\) nonnegative summands. Step 3.1 consequently shows
\[
 \mathbb{E}[Y^k;G_D]\le C_{k,v}(\epsilon/D+\epsilon^2 M\ell_\epsilon).
\]
Each singleton has \(Y_i^k\le C_v/(1+\delta_i^2)\), so both singleton contributions on this event cost at most \(C_v\epsilon/D\).

\(\langle1\rangle4.\) **Compare with the two singletons on the near event.**

\(\langle2\rangle1.\) In \(G_D^c\), choose one incident bond \(i\) with \(|\delta_i|\le D\) by a fixed priority. Bound the error on its selection event by the error on \(|\delta_i|\le D\). For every deleted \(b\ne i\) the conditional Gaussian bound, integration on \(|\delta_b|\le1/\epsilon\) and the trivial tail bound give
\[
 \mathbb{E}[\min(1,M/|\delta_b|)\mid\delta_i=x]\le C\epsilon M\ell_\epsilon
\]
when \(1\le M\le1/\epsilon\). Also \(\mathbb{P}(|\delta_i|\le D)\le C\epsilon D\). By step 1 the error in the selected single-dimer comparison costs at most \(C\epsilon^2DM\ell_\epsilon\).

\(\langle2\rangle2.\) The unselected incident dimer \(j\) on the same event costs at most \(C\epsilon^2 D\), because its integrable envelope \(C_v/(1+\delta_j^2)\) has conditional expectation at most \(C_v\epsilon\). This includes configurations with both incident gaps small.

\(\langle1\rangle5.\) **Optimize and pass to the bulk.** Together these bounds give
\[
 \left|\mathbb{E} Y^k-\sum_{i\,\mathrm{incident}}\mathbb{E} Y_i^k\right|
 \le C_{k,v}\,[\epsilon/D+\epsilon^2(D+1)M\ell_\epsilon].
\]
Set \(D=(\epsilon M\ell_\epsilon)^{-1/2}\), which eventually exceeds \(1+4|v|\). The exact singletons differ from their flat-density leading coefficient by \(O_v(\epsilon^2)\), absorbed in the stated bound. Every estimate is uniform over finite open chains; the factorial locality lemma gives the infinite-volume statement at each \(\epsilon,\tau\). \(\square\)

The proof also works at \(v=0\). It does not control \(\tau\) of order \(\epsilon^{-1}\), where a typical second-order energy shift can accumulate a phase of order one. That scale remains outside this estimate.

**Corollary (Anderson graphs).** Let the one-particle Hamiltonian on a simple graph of uniformly bounded degree have independent \(N(0,\epsilon^{-2})\) site energies, unit nearest-neighbor hops, and root \(o\) of degree \(z\). For \(Y_{\rm A}=1-|\langle o|e^{-i\tau H}|o\rangle|^2\), the same window and uniform error hold with leading term
\[
     \frac{z\epsilon}{\sqrt\pi}\int p_\tau(u)^k\,du .
\]
The constants can depend on the degree bound and \(k\).

**Proof.**

\(\langle1\rangle1.\) Use \(Z=2|o\rangle\langle o|-1\), \(R_i=|x\rangle\langle y|\), and \(I=0\). For rank-one projections, \(\|Z(\tau)-Z\|=2\sqrt{Y_{\rm A}}\): restrict to the span of \(|o\rangle\) and \(e^{i\tau H}|o\rangle\) and diagonalize their projection difference. The mean-value bound on the memory when deleting edges also follows directly from \(||U_{oo}|^2-|U'_{oo}|^2|\le2\|U-U'\|\).

\(\langle1\rangle2.\) Sum \(A_i\) over the \(z\) root edges and \(B_{ij}\) over overlapping edges. The matrix-unit commutators and bare frequency eigenoperator identities from step 2 apply unchanged. Each term now has support on at most three vertices. The number of terms and the number of overlaps in every residual commutator are bounded using the degree bound. Distinct simple edges have the same two-gap covariance bound whether or not they share a vertex.

\(\langle1\rangle3.\) In the near event, select any root edge of gap at most \(D\) by priority and cut every other edge incident to its two endpoints. This leaves an isolated dimer with \(Y_i=p_\tau(\delta_i/2)\). There are at most \(2(\deg_{\max}-1)\) deleted edges. The other root dimers each have integrable envelopes. Apply the same far and near estimates and sum \(z\) identical single-edge densities. For an infinite bounded-degree graph the adjacency operator is bounded and the diagonal random operator is self-adjoint on its multiplication domain. Finite-ball dynamics converge on the root vector: expand in the diagonal interaction picture, where the hopping norm is bounded by the degree bound, and retain words of order less than the graph distance to the boundary. The remaining exponential-series tail tends to zero at fixed time. \(\square\)

**Remark (cutoffs and frequency denominators).** The threshold \(D\) in this theorem belongs only to the large-time estimate. The fixed-time rank-two coefficient separately takes \(\epsilon\downarrow0\) with the full Gaussian kernel on each support and its own factorial spatial cutoff. No threshold or deletion from the present proof enters those coefficients.

### Resolving an arbitrarily weak interaction in time

The variance coefficient has a further scaling limit. Let $\varepsilon\to0$, $\tau\to\infty$, $v\to0$ and $\tau v\to\lambda\in\mathbb{R}$. Assume $\varepsilon(1+\tau)[1+\log(1/\varepsilon)]\to0$, allowing $\tau\le\varepsilon^{-\alpha}$ for each fixed $\alpha<1$. The dressed-observable proof is uniform on bounded sets of $v$. Then in the bulk
$$
\frac{\operatorname{Var}_h C_h(t)}{\varepsilon}
  \longrightarrow \frac{2}{\sqrt\pi}B(\lambda),\qquad
B(\lambda)=\frac14\int_{-1}^1\sqrt{1-x^2}
       \left(1+\tfrac12\cos^4(\lambda x)\right)dx. \tag{P3}
$$
In particular $B(0)=3\pi/16$ and $\lim_{|\lambda|\to\infty}B(\lambda)=19\pi/128$. These are successive limits of the crossover law. Their ratio is $19/24$. The scaling variable has the physical magnitude $|\lambda|=|Vt|/2$ before taking the limit.

**$\langle1\rangle1$.** Formula (P2) applies with uniform constants on bounded sets of $v$, as seen in the bounds on the commutators and on the translated Lorentzians. The squared mean is $O(\varepsilon^2)$ in the stated time regime. It suffices to calculate the limit of $\int g_{\tau,v}^2$.

**$\langle1\rangle2$.** Write $r(u)=\sqrt{1+u^2}$. With weights $1/4,1/2,1/4$ at shifts $a=-1,0,1$, replace $r(u+av)$ by $r(u)+av r'(u)$ in the phase of $p_\tau$. Since $|r''|\le1$ and $\tau v^2\to0$, the phase error tends uniformly to zero. The amplitude $r(u+av)^{-2}$ can be replaced by $r(u)^{-2}$ with error tending pointwise to zero and with a common bound $C/(1+u^2)$. The same bound on the resulting squared functions gives convergence of the integrated error by dominated convergence. The remaining integrand is the square of
$$
\frac{1}{2r(u)^2}\big[1-\cos^2(\lambda r'(u))\cos(2\tau r(u))\big].
$$
Here the sine terms at opposite shifts cancel and $[1+\cos(2s)]/2=\cos^2 s$.

**$\langle1\rangle3$.** In the square, the terms with $\cos(2\tau r)$ and $\cos(4\tau r)$ integrate to zero in the limit. On each half-line the substitution $y=r(u)$ takes the integrable coefficients to integrable densities on $[1,\infty)$, so the Riemann–Lebesgue lemma applies even at the stationary point $u=0$. Replacing $\cos^2(2\tau r)$ by its mean $1/2$ leaves $[1+\cos^4(\lambda r')/2]/(4r^4)$. Put $x=r'(u)=u/r(u)$, so $du/r(u)^4=\sqrt{1-x^2}\,dx$. This is (P3).

**$\langle1\rangle4$.** The integral of $\sqrt{1-x^2}$ is $\pi/2$. At zero the fourth power is one. At large $|\lambda|$ its constant Fourier coefficient is $3/8$, and all the other coefficients integrate to zero by the same lemma. The two stated values and their ratio follow. $\square$

The approximately 21 percent change is a prediction for the disorder variance of the instantaneous infinite-temperature trace, within the joint limits just specified. Taking a time average of the trace in each sample and then computing a variance defines another experiment.


## Typical samples at a fixed positive time

Couple all disorder strengths by writing \(d_x=G_x/\epsilon\), with independent standard normal \(G_x\). For each incident bond let \(\Delta_i=G_x-G_{x+1}\) with the same left-to-right orientation. The two gaps have variances 2 and covariance \(-1\). Let \(\Theta_i\) be independent uniform phases on \([0,2\pi)\), independent of the gaps.

**Proposition.** At fixed \(\tau>0\) and fixed \(v\), in the bulk,
\[
  \frac{Y}{\epsilon^2}\ \Longrightarrow  X=\sum_{i\,\mathrm{incident}}\frac{2[1-\cos(\Theta_i)\cos^2(v\tau)]}{\Delta_i^2}.
\]
This law describes typical samples and has infinite mean. Its upper tail satisfies
\[
  \lim_{x\to\infty}\sqrt{x}\,\mathbb{P}(X>x)
   =\frac{2}{\sqrt\pi}\,\mathbb{E}\sqrt{2[1-\cos(\Theta)\cos^2(v\tau)]}.
\]
The mean of the unscaled loss is of order \(\epsilon\), while its typical scale is \(\epsilon^2\).

**Proof.**

\(\langle1\rangle1.\) **Use the dressed spin with sample-dependent bounds.** Almost surely every gap and every two-edge signed combination in the preceding construction is nonzero on the fixed finite neighborhood of the root. Hence \(A_i=2s_i\epsilon T_i/\Delta_i+O_G(\epsilon^2)\), \(B_{ij}=O_G(\epsilon^2)\), and \([H,Q]=O_G(\epsilon^2)\) in operator norm. At fixed time,
\[
 Z(\tau)-Z=\sum_i[A_i-A_i(\tau)]+O_{G,\tau,v}(\epsilon^2).
\]
All sample constants here involve only finitely many local Gaussian variables and are independent of chain length.

\(\langle1\rangle2.\) **Compute the leading operator with diagonal evolution.** Delete all hopping edges incident to the endpoints and the two spectator sites of bond \(i\). The previous deletion bound gives a unitary-norm error \(O_G(\epsilon)\) at fixed time, hence an \(O_G(\epsilon^2)\) error in evolution of \(A_i\). In the cut Hamiltonian all four occupations are static. Its evolution of \(R_i\) is exactly \(e^{i\tau L_i}R_i\), since the coefficient \(L_i=\Delta_i/\epsilon+2v(n_{x-1}-n_{x+2})\) commutes with the cut Hamiltonian. Denote the resulting evolution of \(T_i\) by \(T_i^D(\tau)\). Step 1 becomes
\[
 Z(\tau)-Z=2\epsilon\sum_i s_i [T_i-T_i^D(\tau)]/\Delta_i+O_G(\epsilon^2).
\]

\(\langle1\rangle3.\) **Take the squared normalized Hilbert--Schmidt norm.** Different bonds are orthogonal in the trace, because their individual occupation changes cannot cancel. In the singly occupied sector of bond \(i\), the diagonal entries of \((T_i-T_i^D(\tau))^2\) are \(2[1-\cos(\tau L_i)]\); the other sector contributes zero. The singly occupied sector has normalized weight \(1/2\). Averaging the two independent spectator bits multiplies the complex phase \(e^{i\tau\Delta_i/\epsilon}\) by \(\cos^2(v\tau)\). The trace identity for \(Y\) gives, almost surely,
\[
 \epsilon^{-2}Y=\sum_i\frac{2[1-\cos(\tau\Delta_i/\epsilon)\cos^2(v\tau)]}{\Delta_i^2}
                      +O_G(\epsilon).
\]
The almost-sure remainder makes no integrable-majorant claim near resonances.

\(\langle1\rangle4.\) **Average the rapid phases in distribution.** For any nonzero integer two-vector \(m\), the vector \(m\) is a nonzero frequency direction in the two-dimensional Gaussian gap space, which has a nonsingular joint density. For each bounded continuous test function of the gaps, Riemann–Lebesgue applied to its product with that density shows the mixed Fourier moment at \(\tau m/\epsilon\) tends to zero. The zero Fourier mode is the original Gaussian marginal. Trigonometric approximation on the phase torus and tightness of the Gaussian gaps imply joint weak convergence to the stated gaps and independent uniform phases. The mapping in step 3 is continuous except at gaps equal to zero, a null set. This proves the claimed weak convergence, with the same argument for the thermodynamic limit by the volume-uniform bounds.

\(\langle1\rangle5.\) **Evaluate the tail.** For one term \(A/\Delta^2\), \(A=2[1-\cos(\Theta)\cos^2(v\tau)]\in[0,4]\) is independent of the gap. Its centered Gaussian gap density at zero is \(1/(2\sqrt\pi)\), so \(\sqrt{x}\,\mathbb{P}(A/\Delta^2>x)\to\mathbb{E}\sqrt A/\sqrt\pi\) by bounded convergence. Both terms exceeding \(\eta x\) has probability \(O_\eta(x^{-1})\), from boundedness of the joint gap density. If their sum exceeds \(x\), either one term exceeds \((1-\eta)x\) or both exceed \(\eta x\), for \(0<\eta<1/2\). Bound below by the union of the one-term events at \(x\), then let \(\eta\downarrow0\) in the upper bound. This proves the displayed tail and infinite mean. \(\square\)
