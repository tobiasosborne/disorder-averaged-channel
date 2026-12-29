# Finite-square tests for the magnetic plateau and local response

**29 December 2026 · Unrefereed planning calculation.** See the [priority order](attack-plan.md). The implications below are candidates for checking. **No decay estimate for the finite data at the benchmark has been obtained.** None of this changes a status in the project record.

The idea is to use the same local equations in two ways. A homogeneous solution reaching the centre of a square is a possible warning. The measure of energies giving that warning in **two independent squares** controls a truncation error. A forced solution in a larger square then tests whether mass actually reaches an annulus. This separates two questions that a count of Hall changes cannot decide.

The calculations adapt [MASS §1 and Lemma 4](../theory/large_t/campaign6/synthesis/MASS.md) and [HALL Lemma 7A](../theory/large_t/campaign6/synthesis/HALL.md). The main changes are to cut the *minimiser*, control all its future changes from one size and use the same error to certify a spatial lower bound. Sections 1–5 give the details to check independently of those drafts. Sections 6–7 specify where other unrefereed arguments enter.

## 1. Quantities and proposed bounds

Use the [magnetic benchmark](../NORTH_STAR.md), $K=-A_\phi+\operatorname{diag}(q_x)$, $\phi=2\pi/3$, independent $q_x\sim N(0,\lambda^2)$, $\lambda=1/5$. Write $\rho_\lambda(t)=W\exp(-t^2/(2\lambda^2))$, $W=5/\sqrt{2\pi}<2$. Use $B_r=\{x:|x|_\infty\le r\}$, $\mu_o$ the site spectral measure and $P_{\{e\}}$ the eigenspace projection. Put
$$
 D_R(I)=\mathbb E\mu_o(I)-\sum_{x\in B_R}\mathbb E\sum_{e\in I}|P_{\{e\}}(x,o)|^2,
 \qquad D(R)=D_R(\mathbb R).
$$
The sum runs over atoms. Thus $D_R$ includes the continuous part. The difference $A_{R,S}(I)=D_R(I)-D_S(I)$ for $S>R$ counts only atoms in the spatial annulus. The inputs below are from [REVIEW58 §6](../theory/large_t/REVIEW58.md), with identifiers in the [result graph](../dag.md) and the [pending audit](../consolidation/audit/PENDING5.md).

* A1 (me-spectral) and A3 (me-moments) give plane limits, covariance, spectral averaging and simplicity.
* A2 (me-gap) and A4 (me-certificate) give regular endpoint bounds in §5 at the stated computer-assisted scope.
* A9 (mk-escape), A10 (mk-third), A15 (mt-channel) and A17 (mw-weight) supply the consequences for the three windows, full mass and the exterior tail.

Let $b=2+\sqrt3$, $g=(1+\sqrt3)/2$, $\epsilon=3/1000$ and
$$
 \mathcal J=[-b,-g-\epsilon]\cup[-g+\epsilon,g-\epsilon]\cup[g+\epsilon,b].
$$
A17 bounds $D_R(\mathcal J^c)$ by $C_{\rm tail}e^{-w'(R+1)/4}$ with the constants there. Use Borel $I\subset\mathcal J$ throughout.

**Warning from a square.** The constants here are local to this note. In particular the threshold differs from HALL §7. Set
$$
 B=1024,\qquad A=10^6,\qquad \tau=10^{-7}.
$$
For an integer $n\ge4$, define
$$
 X_n(E)=\max\{\|\chi_{B_n}v\|\mid v\in\ell^2(B_{4n}),\quad
 \|v\|=1,\ (K-E)v=0\text{ on } B_{4n-1}\},
$$

$$
 p_n(E)=\mathbb P\{X_n(E)>1/(Bn)\}.
$$
Here $\chi$ denotes coordinate restriction or projection. The kernel is nonempty by counting rows and the maximum is Borel by taking the norm of the restricted kernel projection, the latter obtained as $\lim_{j\to\infty}(1+jC^*C)^{-1}$ for constraint matrix $C$. Define
$$
 Q_n(I)=\int_I p_n(E)^2\,dE,\quad H_n=\{E\in\mathcal J:p_n(E)\ge\tau\},\quad
 \Delta_n(I)=\tau^{-2}Q_n(I)+6(Bn)^{-3}|I|.
$$
By Tonelli, $Q_n(I)$ is the expected length in $I$ where **both** independent samples exceed the threshold at the **same** energy. Squaring the mean bad length would test a different quantity.

**Response in a second square.** Delete the origin and use $h=(A_\phi)_{\cdot o}$ on that deletion. For integer $r\ge1$ let $z_r$ be the least-norm vector supported in $B_{r+1}\setminus\{o\}$ solving
$$
 (K^{(o)}-E)z_r=h\qquad\text{on } B_r\setminus\{o\}.
$$
Put $w_r=\delta_o+z_r$, $N_r=\|w_r\|^2$, $N_\infty=\sup_r N_r$ and $F_r=1-N_r/N_\infty$, with finite over infinity zero. The hat on an expectation omits $q_o$. Define the finite observable
$$
 U_r(R,S;I)=\int_I\widehat{\mathbb E}
    \frac{\|\chi_{B_S\setminus B_R}w_r\|^2}{N_r}\,dE .
$$

**Proposed one-size bounds.** For $r=4Bn$, any integers $0\le R<S$ and $t>0$,
$$
 D_{r+1}(I)\le W\int_I\widehat{\mathbb E}F_r\,dE\le W\Delta_n(I), \tag{1}
$$

$$
 A_{R,S}(I)\ge \rho_\lambda(b+t)
 \left[ U_r(R,S;I)-\sqrt{|I|\Delta_n(I)}-\frac{64W}{t}|I|\right]_+ . \tag{2}
$$
In (2) any other upper bound for $\int_I\widehat{\mathbb E}F_r\,dE$ works at its own radius $r$. The Gaussian prefactor can be extremely small. The purpose here is to retain exponents.

## 2. Passing from finite rows to the spectral measure

**Claim.** With $d\mathfrak m$ defined by $\mathfrak m_I(f)=\mathbb E\int_I f(E,\widehat q)\,\mu_o(dE)$, one has
$$
 D_{r+1}(I)\le\mathfrak m_I(F_r),\qquad
 A_{R,S}(I)=\mathfrak m_I(u_\infty),\qquad
 |u_r-u_\infty|\le\sqrt{F_r}.
 \tag{3}
$$
Here $u_r$ is the integrand before expectation in $U_r$, and $u_\infty$ uses the normalised limit if $N_\infty<\infty$ and is zero otherwise.

⟨1⟩1. The finite row matrix has full row rank. Extend a vector in its adjoint kernel by zero. It solves the homogeneous deletion equation everywhere by range one. At an occupied site of largest nonnegative first coordinate, the row one step farther right contains just one nonzero term with a unit-modulus hopping coefficient. If all occupied first coordinates are negative, use a leftmost site and step left. Both rows avoid the deletion. This contradiction proves rank. The least-norm solution is Borel by the right inverse $C^*(CC^*)^{-1}$.

⟨1⟩2. For $l\ge r$, the restriction of $z_l$ obeys the earlier rows. Orthogonality to the earlier kernel gives $\langle w_r,w_l\rangle=N_r$ and $\|z_l-z_r\|^2=N_l-N_r$. Bounded $N_r$ therefore gives norm convergence to a solution on the deletion. Rearrangement of the equation puts the limit in the multiplication domain since hopping is bounded by four. Conversely any square-summable solution bounds the minima by restriction.

⟨1⟩3. A visible atom gives a solution by normalising its projection column to be one at the origin. Conversely, when $N_\infty<\infty$,
$$
 (K-E)w_\infty=(q_o-E-h^*z_\infty)\delta_o.
$$
If the coefficient is nonzero then $\int |x-E|^{-2}\mu_o(dx)<\infty$ by spectral inversion. For each sample this happens on a $\mu_o$-null set. Indeed on $[-j,j]$ cover the set where that integral is at most $j$ by grid intervals of length $s$ meeting it. Each has mass at most $js^2$, and there are at most $2+2j/s$. Send $s$ to zero then exhaust integer $j$. Thus at almost every spectral mark with finite limit the vector $v_\infty=w_\infty/\sqrt{N_\infty}$ is the visible eigenvector up to phase by A3.

⟨1⟩4. On these atoms the mass outside $B_{r+1}$ is bounded by $\|w_\infty-w_r\|^2/N_\infty=F_r$. On the continuous part $F_r=1$ almost everywhere. The annular difference removes this part. For $v_r=w_r/\sqrt{N_r}$ the two rank-one orthogonal projections differ on their span by a trace-zero operator with eigenvalues $\pm\sqrt{1-|\langle v_r,v_\infty\rangle|^2}=\pm\sqrt{F_r}$ in the two-dimensional case. This follows by taking the trace of the square. Testing against any coordinate projection costs at most the positive eigenvalue. The collinear case is equality at zero, and $|u_r|\le1$ suffices for infinite $N_\infty$. This proves (3).

⟨1⟩5. Conditional spectral averaging gives $\mathfrak m_I(f)\le W\int_I\widehat{\mathbb E}f\,dE$ for nonnegative Borel $f$ by A1 on sections. QED for (3) and the first inequality of (1) by ⟨1⟩1–5.

## 3. Sixteen disjoint annuli

**Claim.** Put $M=Bn$, $r=4M$, $\delta_n=400B^2M^{-6}$ and $\ell_r=1-N_r/N_{Br}$. At each fixed $E$,
$$
 p_{Bn}(E)\le (A p_n(E))^{16}+\delta_n,\qquad
 \widehat{\mathbb E}\ell_r\le (A p_n(E))^{16}+\delta_n+M^{-3}.
 \tag{4}
$$
In fact the first inequality still holds with threshold $1/(9\cdot 2^{16} M)$ in the definition of the event on the left. The use of many annuli lets the probability threshold be far less stringent than a union bound over just two annuli would allow.

⟨1⟩1. On $2n\mathbb Z^2$ take sixteen families of centres indexed by $j=0,\ldots,15$ with
$$
 a_j=1216+160j,\qquad (a_j-64)n\le |z|_\infty\le(a_j+64)n.
$$
⟨2⟩1. There are exactly $260a_j$ centres in a family, by summing $8l$ over 65 consecutive grid radii $l$ centred at $a_j/2$. This gives at most $940160<A$ centres. The translated $B_{4n}$ squares lie strictly between radii $M$ and $4M$ since $1216-68>B$ and $3616+68<4B$. Squares belonging to different families are disjoint since $160>2\cdot68$.

⟨2⟩2. By magnetic covariance the failure probability is $p_n(E)$ at every centre. The event that a family contains a failure has probability at most $A p_n(E)$ by a union bound. The sixteen events use disjoint sets of sites and are independent at fixed $E$. Hence the chance that every family contains a failure is at most $(A p_n(E))^{16}$. No independence within a family is used.

⟨1⟩2. Exclude spectral distance less than $M^{-8}$ from $E$ for the sixteen open squares of radii $a_j n$ and the open **deleted** square of radius $4BM$. This costs at most $\delta_n$.

⟨2⟩1. On any such finite graph the diagonal inverse at $x$ and height $\eta>0$ has form $(q_x-\zeta)^{-1}$ by Schur complementation, with $\Im\zeta\ge\eta$ and $\zeta$ independent of $q_x$. Its averaged imaginary part divided by $\pi$ is at most $W$ by the Poisson kernel. Test against continuous compactly supported functions and send $\eta$ to zero to get the same density bound for the mean site measure. Sum over sites.

⟨2⟩2. The resulting cost is at most $2WM^{-8}[16(9M)^2+(9BM)^2]\le400B^2 M^{-6}$. This estimate is unconditional. No independence from ⟨1⟩1 is needed.

⟨1⟩3. On the remaining event choose a family with no failure and let $d=a_j n$ be its midpoint radius. For any vector $v$ satisfying the homogeneous equations on the interiors of its squares,
$$
 \|\chi_{B_{d+1}\setminus B_{d-1}}v\|\le1000(5/M)^{16}\|v\|.
 \tag{5}
$$
⟨2⟩1. Put $m_z=\|\chi_{z+B_n}v\|$. At each good centre,
$m_z\le M^{-1}\|\chi_{z+B_{4n}}v\|
\le (5/M)\max_{|z'-z|_\infty\le4n}m_{z'}$
over grid centres, since 25 smaller squares cover the larger one. Zero restrictions obey the same inequality.

⟨2⟩2. Cover the two boundary layers by centres of radii within $2n$ of $d$. Every site has a centre within distance $n$. Before each of sixteen applications of ⟨2⟩1 the centre stays within $2n+15\cdot4n<64n$ of $d$. Terminal masses are at most $\|v\|$ and their centres need no test. Sum squares over at most $10^6$ initial centres. This proves (5).

⟨1⟩4. Apply (5) to any unit trial vector for $X_M$. Cutting to $B_d$ creates an error of norm at most $8000(5/M)^{16}$. Indeed the commutator with the indicator involves only the two boundary layers and has norm at most twice the hopping norm. Invert on $B_d$ by ⟨1⟩2. Since $B_M\subset B_d$ the core norm is at most
$$
 b_M=8000\cdot5^{16} M^{-8}\le 1/(9\cdot 2^{16}M).
$$
The inequality holds at $M=4096$ and improves thereafter. All trials use the same event.

⟨1⟩5. Apply (5) to $w_r$. The off-root equations there are homogeneous. Cutting $z_r$ to $B_d$ leaves the source $h$ unchanged. Its residual on the deleted $B_{4BM}$ is the commutator applied to $z_r$ of norm at most $8000(5/M)^{16}\sqrt{N_r}$. Subtract the open deleted inverse applied to that residual and extend by zero. This satisfies every row required for $z_{Br}$, with one admissible choice of zero on the last free layer. Hence
$$
 \sqrt{N_{Br}}\le(1+b_M)\sqrt{N_r},\qquad
 \ell_r\le2 b_M\le M^{-3}.
$$
The last estimate uses $1-(1+x)^{-2}\le2x$ for $x\ge0$ and $16000\cdot5^{16}\le4096^5$. Charge one on the excluded events. We can average over the full field since the loss ignores $q_o$. QED for (4) by ⟨1⟩1–5.

**Claim.** For $r=4Bn$, $\widehat{\mathbb E} F_r\le\min(1,(p_n(E)/\tau)^{16})+6(Bn)^{-3}$, which gives (1) since $\min(1,x^{16})\le x^2$ for $x\ge0$.

⟨1⟩1. Write $n_j=B^j n$, $p_j'=p_{n_j}(E)$ and $M_j=Bn_j$. If $p_0'>\tau$ the unit bound suffices. Otherwise $\delta_{n_j}\le\tau/4$ for $n_j\ge4$ by substitution, and $(A p)^{16}\le 10^{-9}p\le p/(4B)$ for $0\le p\le\tau$. Hence (4) gives inductively $p_{j+1}'\le p_j'/2+\delta_{n_j}$ and $p_j'\le\tau$.

⟨1⟩2. Sum the first estimate in (4), keeping the sixteenth power at $j=0$ and using $(A p_j')^{16}\le p_j'/2$ at $j\ge1$. Moving half of the sum to the left on each finite prefix gives
$$
 \sum_{j\ge1}p_j'\le2(Ap_0')^{16}+2\sum_{j\ge0}\delta_{n_j},
 \qquad
 \sum_{j\ge0}(A p_j')^{16}\le2(Ap_0')^{16}+\sum_{j\ge0}\delta_{n_j}.
$$

⟨1⟩3. Pointwise $F_r=1-\prod_{j\ge0}(1-\ell_{B^jr})\le\sum_{j\ge0}\ell_{B^jr}$ by telescoping the ratios and increasing the finite products' lengths. Use (4), $2(A\tau)^{16}\le1$, $\delta_{n_j}\le M_j^{-3}$ and $3/(1-B^{-3})<6$. QED for the remaining estimate in (1), including $N_\infty=\infty$, by ⟨1⟩1–3.

## 4. Certifying annular mass

**Claim.** For any Borel $0\le f(E,\widehat q)\le1$ and $t>0$,
$$
 \mathfrak m_I(f)\ge\rho_\lambda(b+t)
 \left(\int_I\widehat{\mathbb E} f\,dE-\frac{64W}{t}|I|\right).
 \tag{6}
$$

⟨1⟩1. On an open square containing the four neighbours, average the site measure over $q_o$ at fixed exterior. Its density almost everywhere is
$\rho_\lambda(E+h^*(K^{(o)}_{\rm box}-E)^{-1}h)$.
Indeed at positive height the averaged imaginary part divided by $\pi$ is the Poisson convolution of $\rho_\lambda$ evaluated at the real part of the Schur centre and with its positive imaginary part as width. Off the finitely many deletion eigenvalues the centre tends to the displayed real argument. The convolution is at most $W$. Test against continuous compactly supported functions and use dominated convergence and the Poisson approximation to the site measure.

⟨1⟩2. At fixed $E$ condition on all nonroot sites other than the four neighbours and on the neighbours' centred differences. Their average $s$ is independent Gaussian of density bounded by $2W$. Eliminating the other nonroot sites gives the neighbour inverse $(s\,1-Z)^{-1}$ for a fixed Hermitian matrix of size four. The eliminated block is invertible almost surely by the finite spectral bound in §3. Since $\|h\|^2=4$, a shift exceeding $t$ in absolute value requires $s$ within $4/t$ of an eigenvalue of $Z$. Four intervals of length $8/t$ have probability at most $64W/t$. Else the density in ⟨1⟩1 is at least $\rho_\lambda(b+t)$. This proves (6) in the box even when $f$ depends on those neighbours.

⟨1⟩3. Couple the boxes to the plane. For bounded continuous cylinder tests and a finite union of intervals the integrals converge by A1, since deterministic endpoints have zero site mass almost surely. For an arbitrary $I$ absorb its indicator into the test on $\mathcal J$. Approximate that test in $L^1(dE\,d\widehat{\mathbb P})$ on $\mathcal J$ by continuous cylinder functions clipped to $[0,1]$ using the cylinder algebra and finite-dimensional regularity. To preserve the error proportional to $|I|$, first apply the finite-box inequality to the original Borel $I,f$ and pass its left side by this approximation. Both box and plane marks are dominated by $W\,dE\,d\widehat{\mathbb P}$. This proves (6).

⟨1⟩4. Apply (6) to $u_\infty$. By (3) and Cauchy–Schwarz its unweighted integral on $I$ is at least $U_r(R,S;I)-\sqrt{|I|\int_I\widehat{\mathbb E} F_r\,dE}$. Use nonnegativity and §3. QED for (2) by ⟨1⟩1–4.

## 5. What would suffice, and a limitation of the test

Work on a scale sequence $n_j=B^j n_0$, $n_0\ge4$. For intersections with any fixed $I\subset\mathcal J$ write $V_n(I)=|H_n\cap I|$. Let $\gamma=1/(8B^2)$.

**Claim.** The sets $H_{n_j}$ are decreasing compact sets, and
$$
 \tau^2 V_n(I)\le Q_n(I),\qquad
 Q_{Bn}(I)\le V_n(I)+\gamma Q_n(I)+2|I|\delta_n^2 .
 \tag{7}
$$
Consequently the following are sufficient targets.

* $\liminf_{n\to\infty} Q_n(\mathcal J)=0$, even over sparse sizes, gives full mass. Alternatively $V_{n_j}(\mathcal J)\to0$ suffices.
* For $0<\beta\le2$, $V_{n_j}(\mathcal J)=O(n_j^{-\beta})$ and $Q_{n_j}(\mathcal J)=O(n_j^{-\beta})$ are equivalent. Either gives $D(R)=O(R^{-\beta})$ with no exponent loss in this implication. A limitation below rules out $\beta>1$ for these finite tests.
* For finite $Z\subset\mathbb R$, put $I_n(L)=\{E\in\mathcal J:\operatorname{dist}(E,Z)>L n^{-\beta}\}$. Under the preceding power upper bound on **finite data**, if $\lim_{L\to\infty}\limsup_j n_j^\beta V_{n_j}(I_{n_j}(L))=0$, then
$$
 \lim_{L\to\infty}\limsup_{R\to\infty}
 R^\beta D_R\{E:\operatorname{dist}(E,Z)>L R^{-\beta}\}=0 .
 \tag{8}
$$

⟨1⟩1. A shift in energy is a common shift of the $(8n+1)^2$ Gaussians. The sample mean is independent of the centred field and has density bounded by $(8n+1)W$. Translating a one-dimensional Gaussian by $s$ changes its probability of any event by at most its maximum density times $|s|$, by integrating the difference on the half-line where it is positive. Thus $p_n$ is $(8n+1)W$-Lipschitz. If $p_n\le2\tau$, then $p_{Bn}\le(2A\tau)^{16}+\delta_n\le\tau/4+\tau/4<\tau$. This proves compactness and nesting. Off $H_n$ use $p_{Bn}\le p_n/(4B)+\delta_n$ in (4), square and integrate. On $H_n$ use one. The lower bound in (7) is immediate.

⟨1⟩2. By (1), A17 and monotonicity of $D(R)$, the liminf condition gives $D(R)\to0$. This is equivalent to full mass by A15. For the other assertions put $Y_j=n_j^\beta Q_{n_j}(\mathcal J)$, also allowing $\beta=0$. From (7),
$$
 Y_{j+1}\le\gamma B^\beta Y_j+
 B^\beta n_j^\beta\big[V_{n_j}(\mathcal J)+2|\mathcal J|\delta_{n_j}^2\big].
$$
The multiplier is at most $1/8$. Thus a bounded additive term of supremum $C$ gives $Y_j\le Y_0+8C/7$, and a vanishing one gives $Y_j\to0$ by taking the upper limit. For $R\ge4Bn_0+1$ take the largest $n_j$ with $4Bn_j+1\le R$, so $R\le4B^2n_j$. Apply (1) there and A17 on the complement.

⟨1⟩3. For (8) use (7) on $I_{Bn}(L)=I_n(L/B^\beta)$. Take the upper limit in $j$, then let $L$ increase. The resulting limit for $n_j^\beta Q_{n_j}(I_{n_j}(L))$ exists by monotonicity, is bounded by ⟨1⟩2, and is at most $1/8$ of itself. Transfer via (1) with $L/(4B^2)^\beta$ at the selected size. The remainder is $O(n_j^{\beta-3})$ after scaling and A17 controls the exterior. QED for the three targets by ⟨1⟩1–3.

**Limitation from the recorded lower bound.** For each of the three intervals $J_i$ making up $\mathcal J$ and every $n\ge4$,
$$
 V_n(J_i)\ge \frac{\tau}{9W n}.
 \tag{9}
$$

⟨1⟩1. If $H_n\cap J_i$ were empty, it would remain empty along $B^jn$. Apply ⟨1⟩2 above on $J_i$ with $\beta=2$ and vanishing additive term. Then $(B^jn)^2 Q_{B^jn}(J_i)\to0$, hence $R^2D_R(J_i)\to0$ along $R=4B^{j+1}n+1$ by (1). This contradicts A9–A10 on that interval.

⟨1⟩2. A point of $H_{Bn}\cap J_i$ has $p_n>2\tau$. The Lipschitz bound gives $p_n\ge\tau$ over a radius $\tau/(9Wn)$ around it. Each $J_i$ is longer than twice this radius. This proves (9). In particular $Q_n(\mathcal J)$ cannot be $o(1/n)$. This limits the method alone. It leaves the actual plateau exponent undecided. QED for (9) by ⟨1⟩1–2.

**A matching lower signal.** Suppose $\int_{\mathcal J}\widehat{\mathbb E}F_r\,dE\le C_F r^{-a}$ on $r=4Bn_j$ for some $0<a\le2$. Fix $m\ge2$ integer, $H,d>0$ and $\Lambda\ge m$ with $\sqrt{H C_F}\Lambda^{-a/2}\le d/4$. For every sufficiently large integer $R$ take the first such $r\ge\Lambda R$. Seek a deterministic interval $I_R\subset\mathcal J$ satisfying
$$
 |I_R|\le H R^{-a},\qquad U_r(R,mR;I_R)\ge d R^{-a}.
 \tag{10}
$$
Then $A_{R,mR}(I_R)\ge d_* R^{-a}$ and $D(R)\asymp R^{-a}$, where $d_*=(d/2)\rho_\lambda(b+256WH/d)$.

⟨1⟩1. Use (2) with the actual error bound and $t=256WH/d$. The square-root and Gaussian truncation errors each cost at most $dR^{-a}/4$. For the upper bound use (1) at the preceding admissible scale with $r+1\le R$ and A17. For the lower bound use $D(R)\ge A_{R,mR}(I_R)$. This proves the claim. Unequal powers would give a bracket only. For instance with an upper loss exponent $\beta<a$, taking $r\ge\Lambda R^{a/\beta}$ and $\sqrt{H C_F}\Lambda^{-\beta/2}\le d/4$ would retain the lower implication if (10) holds at those larger sizes. QED by ⟨1⟩1.

### A single-scale route to contraction

Put $V_n=V_n(\mathcal J)$, $T_n=\{s\in\mathcal J:\tau\le p_n(s)\le2\tau\}$. As soon as the denominator is positive define
$$
 C_n=V_n\frac{\int_{T_n}|p_n'(s)|^2\,ds}
                  {(\int_{T_n}|p_n'(s)|\,ds)^2}.
$$
**Claim.** For all sufficiently large $n$, $C_n$ is defined and
$$
 1\le C_n,\qquad V_{Bn}\le(1-C_n^{-1})V_n,\qquad
 p_n'(s)=-\frac{8n+1}{\lambda}\mathbb E\big[Y_n\,\mathbf1_{\{X_n(s)>1/(Bn)\}}\big],
 \quad Y_n=\frac{\sum_{x\in B_{4n}}q_x}{\lambda(8n+1)}.
$$
This isolates a possible estimate on the correlation with a single standard normal. No bound of the required strength on that correlation is known here.

⟨1⟩1. If the bound in A2 holds at $s$ with constants $B',w$ for every nonzero height, then
$$
 p_n(s)\le (8Bn)^{2/3}(4n+3)^2 B'e^{-wn}.
$$
Indeed let $\chi=\chi_{B_{2n}}$ and cut a witnessing unit solution $v$ to that square. The residual $(K-s)\chi v=[K,\chi]v$ is supported in $Y=B_{2n+1}\setminus B_{2n-1}$ with norm at most eight. Apply $G=(K-s-i\eta)^{-1}$ and project to $B_n$. The additional term has norm at most $\|\eta G\chi\|$, tending to zero almost surely at fixed $n$ by the spectral theorem, finite rank and A1 at deterministic $s$. Thus on the event, $\liminf_{\eta\downarrow0}\|\chi_{B_n}G\chi_Y\|\ge 1/(8Bn)$. The expected sum of $2/3$ powers of entries of this block is at most $(4n+3)^2B'e^{-wn}$ by summing A2 over the source sites. It dominates the expectation of the block norm to that power. Apply Fatou along $\eta=1/j$.

⟨1⟩2. By A2 and A4 one endpoint of each $J_i$ satisfies this estimate with $B'=100000,w=.002$. For instance it gives $p_n<\tau$ at the inner strip endpoints for every $n\ge10^6$ by substitution and monotonicity of the displayed bound. Each interval also contains a point with $p_n>2\tau$ by (9) applied at $Bn$. The derivative formula follows by changing variables $q\mapsto q-s$ on the finite square and differentiating the shifted Gaussian density, whose first derivative is integrably dominated on compact shift ranges. The fundamental theorem of calculus between the two levels gives $\int_{T_n}|p_n'|\ge\tau$.

⟨1⟩3. Cauchy–Schwarz gives $|T_n|\ge V_n/C_n$, while $T_n\subset H_n\setminus H_{Bn}$ by the strict margin in (7). This proves the claim. In particular $\sum_j C_{n_j}^{-1}=\infty$ would give full mass by $1-x\le e^{-x}$ and (7). An eventual bound $C_{n_j}\le C$ with $C\ge2$ would give the power $\beta=-\log(1-1/C)/\log B$ by geometric iteration. It would suffice even to have this bound on a positive lower fraction of scales, with any strictly smaller positive fraction multiplying $\beta$. A single narrow change of $p_n$ inside a much wider set $H_n$ can make $C_n$ large. In that case test the actual loss of length after several enlargements. QED for the contraction criterion by ⟨1⟩1–3.

## 6. Connections requiring separate checks

**Counting and concentration.** Conditional on [HALL Theorems 5 and 7D](../theory/large_t/campaign6/synthesis/HALL.md), the intersection of the $H_{n_j}$ equals the exponentially exceptional set $S_{\exp}$. In particular the following pair of estimates would decide the spectral geometry and give (8) together.

1. Find a single $n\ge4$ with $p_n(0)<\tau$.
2. Cover $H_{n_j}$ for every sufficiently large $j$ by at most four intervals of length $C n_j^{-a}$ each, for some $a>0$.

⟨1⟩1. If $p_n(E)<\tau$, (4) and $\delta_{B^jn}\to0$ give $p_{B^jn}(E)\to0$ by contraction. The strengthened threshold in (4) makes the probability at size $M=B^{j+1}n$ for the **HALL** ratio $2^{16}$ tend to zero too. Eventually it is below $1/[4(10\cdot2^{16})^4]$. Theorem 7D item 5 gives an exponentially regular neighbourhood.

⟨1⟩2. Conversely if $E$ is exponentially regular, Theorem 7D item 6 gives the fractional-moment estimate used at the end of §5, so $p_n(E)\to0$. Theorem 7D puts all exceptional points in $\mathcal J$.

⟨1⟩3. The central pass and reflection force at least four distinct points by Theorem 5. Five fixed points cannot fit in the stated cover as its widths shrink. The four resulting points have changes $+1,-1,-1,+1$ in the orientation of HALL. Each covering interval eventually contains one of the four points, since the four are separated and all belong to every $H_{n_j}$. Thus $V_{n_j}(\mathcal J)\le4C n_j^{-a}$ and the hypothesis for (8) holds with these four centres and $L>C$. A cover with widths merely tending to zero would settle the count, with no power conclusion. QED for the conditional implication by ⟨1⟩1–3.

**Transport.** Conditional on [SCALES Corollary 3](../theory/large_t/campaign6/synthesis/SCALES.md), (10) and the loss upper give average escape at least $d_*R^{-a}/12$ on **every** shifted interval in $u=Jt$ of length at least $\max(1,864(25\pi/2)m^2(H+12)/(\pi d_*))R^2$. No pointwise profile follows. For [FACTORISATION](../theory/large_t/campaign6/synthesis/FACTORISATION.md), (8) supplies just the scalar tightness assumption. The local spectral law at each centre, scalar limits, their positivity and linear independence of the probes remain separate tasks.

**Scope check.** The warning uses a maximum over boundary data and a threshold decreasing as $1/n$. Even a model estimate of the form $X_n\approx e^{-n/\xi}$ would place that threshold at $\xi$ of order $n/\log n$. A logarithmic loss in the *input* is plausible. This is a reason to run the direct least-norm test alongside it. No such model estimate is assumed in (1)–(10).

## 7. A local test without specifying the centres in advance

This part is independent of the rate in (1). It uses the same deleted rows, now allowing a residual at a cost. Its interpretation as the local condition (L) of [FACTORISATION §1](../theory/large_t/campaign6/synthesis/FACTORISATION.md) is **conditional on [M1 Theorem 3 and Lemma 4](../theory/large_t/campaign6/proofs/M1.md)**. Those claims require review. The calculation does not assume their conclusions simultaneously almost surely in energy.

Fix a deterministic $e$. Put $D=K^{(o)}-e$ on the deletion and
$$
 Z_m(e)=1+\min_{\operatorname{supp}v\subset B_m\setminus\{o\}}
       \big(\|v\|^2+m^2\|Dv-h\|^2\big),\qquad
 L_\eta=1+\|(D-i\eta)^{-1}h\|^2 .
$$
The residual includes the outside layer. This is a finite strictly convex problem on complex vectors, with continuous value by inversion of a positive definite matrix.

**Claim.** For $m\ge1$ one has $L_{1/m}\le Z_m(e)\le25 L_{1/m}$ and $Z_m(e)\le17N_m(e)$. Subject to the stated M1 results, (L) at $e$ is equivalent to the following requirement for **every** integer $k\ge2$,
$$
 e\in \bigcup_{m>k^2} O_{k,m},\qquad
 O_{k,m}=\{s:\widehat{\mathbb P}(k<Z_m(s)<m/k)>1/10\}.
 \tag{11}
$$
In the desired branch the probability actually tends to one as $m\to\infty$ at every fixed $k$. The constant $1/10$ may be replaced by any one fixed value in $(0,1)$.

⟨1⟩1. Without the support constraint the minimum including the initial one is $L_{1/m}$. In spectral coordinates minimise $|v|^2+m^2|xv-h|^2$ pointwise. The minimiser is $v_*=D(D^2+m^{-2})^{-1}h$ in the domain, with density of the minimum $|h|^2/(x^2+m^{-2})$. This proves the lower comparison.

⟨1⟩2. Take $\chi(x)=(1-(|x|_\infty-1)/m)_+$ off the root. This is one on the support of $h$, vanishes past $B_m$, and $\|[D,\chi]\|\le4/m$ by absolute row and column sums. For $a=\|v_*\|$, $c=m\|Dv_*-h\|$, the trial $\chi v_*$ costs at most $1+a^2+(c+4a)^2\le 25(1+a^2+c^2)$ by the triangle inequality in two dimensions. The trial $\chi z_m$ has only the commutator residual since the equations hold where $\chi\ne0$. Its cost is at most $1+17\|z_m\|^2$.

⟨1⟩3. At fixed $e$ the full and deleted kernels are trivial almost surely by spectral averaging at every site and countable intersection. The deletion uses the same Poisson bound as §3 on the plane, or open exhaustion on the finitely supported core. By the spectral theorem $L_0=\lim_{\eta\downarrow0}L_\eta$ is finite exactly when $Dz=h$ is solvable in the domain. The corresponding full equation $(K-e)f=\delta_o$ is solvable precisely then almost surely. Indeed a solution has nonzero root component by deletion injectivity and gives a deleted solution by division. Conversely use §2 ⟨1⟩3 and the fact that the exceptional root value has conditional probability zero. Full solvability is equivalent to $\int |x-e|^{-2}\mu_o(dx)<\infty$ by spectral inversion.

⟨2⟩1. This deletion event has probability zero or one, as in [MASS Theorem 1](../theory/large_t/campaign6/synthesis/MASS.md). Fix all variables except one $q_y$. The image of solutions of all rows except $y$ under $z\mapsto (z_y,(Dz)_y-q_y z_y-h_y)$ is empty or a complex affine subspace independent of $q_y$. The remaining row asks that it meet the line $v=-q_y u$ in these two coordinates. A point off the origin works at most once, a line avoiding zero works except possibly in its parallel direction, and a set containing zero works always. Existence is measurable by §2. Thus resampling any one variable preserves the event almost surely. Resampling any finite list preserves it and makes it independent of the original list. Independence of all cylinders gives the zero-one alternative.

⟨1⟩4. Schur complementation gives $G_{oo}(e+i\eta)=(q_o-\zeta_\eta)^{-1}$ where
$$
 \zeta_\eta=e+i\eta+h^*(D-i\eta)^{-1}h,\qquad
 \Im\zeta_\eta=\eta L_\eta .
$$
By M1 Theorem 3 the centre converges in probability to a finite limit independent of $q_o$. The limiting inverse is well defined by the continuous root law. M1 Lemma 4 makes the limiting imaginary part of the centre either zero almost surely or positive almost surely, since the inverse has imaginary part $\Im\zeta/|q_o-\zeta|^2$.

⟨1⟩5. Under (L), $L_{1/m}\uparrow\infty$ almost surely by ⟨1⟩3, while $L_{1/m}/m\to0$ in probability by ⟨1⟩4. The comparison in ⟨1⟩1–2 gives (11) and the asserted limit for fixed $k$. If instead $L_0$ is finite almost surely, $\widehat{\mathbb P}(Z_m>k)\le\widehat{\mathbb P}(25 L_0>k)\to0$ uniformly in $m$. In the positive-imaginary-part case, along any $m_k>k^2$,
$\widehat{\mathbb P}(Z_{m_k}/m_k<1/k)\le\widehat{\mathbb P}(\Im\zeta_{1/m_k}<1/k)\to0$
by convergence in probability to a strictly positive variable. Either failure precludes (11).

⟨1⟩6. Each $O_{k,m}$ is open by continuity of the finite value and Fatou's lemma for the strict event. For $Z=\bigcap_j H_{n_j}$, (L) at **every** $e\in Z$ is therefore equivalent, subject to M1, to
$$
 \text{for each integer } k\ge2\text{ there exist finite }j,N
 \text{ with }\quad H_{n_j}\subset\bigcup_{m=k^2+1}^N O_{k,m}.
 \tag{12}
$$
Indeed finitely many of the open sets for fixed $k$ cover compact $Z$ if (11) holds there. Their union eventually contains the decreasing compact sets $H_{n_j}$, or a subsequence of missed points would have a limit in $Z$ outside that union. The reverse implication follows by inclusion. No common successful size for all energies or rate in $k$ is needed. A proof for finitely many $k$ alone would leave the limit unresolved. QED for (11)–(12) by ⟨1⟩1–6.

## Small checks and their scope

* At $n=4$, $M=4096$, $\delta_n/\tau=1953125/2199023255552<1/4$. The ratios for this inequality and $9\cdot2^{16}\cdot8000\cdot5^{16}/M^7\le1$, $16000\cdot5^{16}/M^5\le1$, $400B^2/M^3\le1$ decrease thereafter. The largest family has $260\cdot3616=940160$ centres and $(2A\tau)^{16}/\tau=128/1953125<1/4$. For the endpoint estimate in §5, replacing $(8Bn)^{2/3}$ by $8Bn$ and $e^{-2000}$ by $2^{-2000}$ already suffices at $n=10^6$.
* As an algebra check only, use the open $7\times7$ square, $q_{x,y}=(x+2y+xy)/19$, $e=2/7$, with the origin deleted. Arithmetic in $\mathbb Q(\sqrt{-3})$ is exact since the phase is $(-1+\sqrt{-3})/2$. For the row minima at radii one and two and the exact deleted solution on the whole square, the nested norm identity and the squared annular comparison in §2 passed for all three pairs on $B_2\setminus B_1$. With the finite deleted operator in $L_{1/m}$, both comparisons of §7 passed at $m=1,2$. These are deterministic formula checks. They supply no estimates on the Gaussian integrals or their large-size behaviour.
