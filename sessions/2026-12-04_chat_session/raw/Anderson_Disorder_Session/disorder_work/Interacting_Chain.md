# The interacting chain: local memory, hopping clusters, and a second coefficient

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
 \qquad I_k(\tau,v)=\int_{\mathbb R}g(u)^k\,du .
\]

**Theorem 1 (bulk moments).** At fixed \(k,v,\tau\), uniformly over open chains containing sites \(-2,\ldots,2\), and in the thermodynamic limit,
\[
  \mathbb E Y^k=\frac{2\epsilon}{\sqrt\pi} I_k(\tau,v)+O_{k,v,\tau}(\epsilon^2).
\]
At \(\tau=0\), both sides vanish exactly. At \(\tau>0\), the coefficient is positive. The bridge/path proof below also gives additive \(o(\epsilon)\), uniformly for \(0\le\tau\le c\log(1/\epsilon)\) if \(c<1/(4k)\). The local-cut estimate extends the leading result to \(\tau\le\epsilon^{-\alpha}\) for \(\alpha<1/2\). Dressing the local spin to second order extends this to every fixed \(0\le\alpha<1\), and more generally to \(\epsilon(1+\tau)[1+\log(1/\epsilon)]\to0\). Both arguments are given in the appendices. The second coefficient in §5 is a fixed-time statement.

## 2. Exact support and the common-disorder Gaussian kernel

For a set of bonds \(T\), let \(H_T\) keep all diagonal terms and only hops on \(T\). Let \(F(T)=\mathbb E Y(H_T)^k\) and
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

\(\langle2\rangle1.\) The incidence vectors of distinct edges of an open chain are independent: eliminate a leaf of each nonempty forest component, then repeat. Choose one event per bond, with event-time variables \(y\in\mathbb R^r\) and incidence matrix \(B_S\) of the signed chosen columns. The rank is exactly \(r\), including for shared disorders across replicas. Some \(r\times r\) minor is a nonzero integer, so Cauchy–Binet gives \(\det(B_S^TB_S)\ge1\).

\(\langle2\rangle2.\) Holding the remaining event times fixed and extending the \(y\)-domain to \(\mathbb R^r\), the integral of the Gaussian is at most \((\sqrt{2\pi}\epsilon)^r/\sqrt{\det(B_S^TB_S)}\), by shifting and diagonalizing the quadratic form. The other \(n-r\) ordered times occupy a simplex of volume \(\tau^{n-r}/(n-r)!\).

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
 A(\{x\})=\frac{\epsilon}{\sqrt\pi}\int_{\mathbb R}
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
 \mathcal P=\{(-3,-1),(-2,-1),(-1,0),(-1,1),(-2,0),(0,1),(0,2)\}.
\]
Each pair specifies two bond indices. There exist finite computable real coefficients \(a_S=\lim_{\epsilon\downarrow0}\epsilon^{-2}A(S)\) such that
\[
 \mathbb E Y^k=\frac{2\epsilon}{\sqrt\pi}I_k(\tau,v)
    +\epsilon^2\left[\sum_{S\in\mathcal P}a_S-2\mathbf1_{k=1}\right]+o(\epsilon^2).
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
 \int_{\mathbb R^r} e^{-\|B_Sz\|^2/2}\chi(x,z)\,dz .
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

## Sources and scope

Kurečić and Osborne give the Gaussian stochastic-integral representation and develop applications to disordered dynamics. The local interacting-chain asymptotic, its cluster bounds, and the second-coefficient formula here are derived above. [I. Kurečić and T. J. Osborne, Phys. Rev. A 107, 042213 (2023)](https://doi.org/10.1103/PhysRevA.107.042213).

The deterministic locality argument in §3 is a direct one-dimensional boundary iteration. For the general propagation-of-correlations framework see [B. Nachtergaele, Y. Ogata and R. Sims, J. Stat. Phys. 124, 1–13 (2006)](https://doi.org/10.1007/s10955-006-9143-6).

These estimates concern the normalized full trace, independent Gaussian site fields, and a nearest-neighbor open chain. Independence of incidence vectors changes on a cycle. The estimates give neither a fixed-disorder infinite-time plateau nor localization of the full many-body dynamics.
