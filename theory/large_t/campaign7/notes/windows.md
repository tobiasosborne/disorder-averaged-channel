# Three smaller windows and the first size at which an energy passes

29 December 2026. Working synthesis, unrefereed. The [exterior](exterior.md) and [inner strips](inner.md) use the computer-assisted part of [REVIEW58 A4, me-certificate](../../REVIEW58.md) within its existing scope. A separate [rerun](../RETURNS.md#checks) of the four original programs reproduced their archived output. Use the [audit notice](../../../../consolidation/audit/PENDING5.md). The claims below are conditional on the named drafts. The proof does not assume a number of exceptional energies or an upper bound on the plateau.

## Location and weight

Take the infinite plane $K=K_0+\operatorname{diag}q$, $K_0=-A_\phi$, $\phi=2\pi/3$, iid $q_x\sim N(0,\lambda^2)$, $\lambda=1/5$. Put $B_j=\{x:|x|_\infty\le j\}$, $P_I=\mathbf1_I(K)$, $P(E)=P_{(-\infty,E]}$ and $N(I)=\mathbb E\langle\delta_o,P_I\delta_o\rangle$. Write
$$
 D_R(I)=N(I)-\sum_{x\in B_R}\mathbb E\sum_{e\in I}|P_{\{e\}}(x,o)|^2,
 \qquad D(R)=D_R(\mathbb R).
$$
This includes all continuous mass. With $g=(1+\sqrt3)/2$ use the three closed intervals in increasing order
$$
 J_1^\sharp=[-3.24,-g-.032],\qquad
 J_2^\sharp=[-g+.032,g-.032],\qquad
 J_3^\sharp=[g+.032,3.24].
$$
Write $\mathcal J^\sharp$ for their union and $\mathcal J$ for the original three windows of [A10, mk-third](../../REVIEW58.md) at the benchmark. Set
$$
 B=1024,\quad W=5/\sqrt{2\pi},\quad \tau=10^{-7},\quad n_0=10^6 .
$$
For each integer $n\ge4$, $p_n(E)$ is the probability that some unit vector on $B_{4n}$ solves $(K-E)f=0$ on $B_{4n-1}$ with $\|\chi_{B_n}f\|>1/(Bn)$. It is a deterministic function of energy. Let $H_n=\{E\in\mathcal J:p_n(E)\ge\tau\}$ and
$$
 T(E)=\inf\{n\ge n_0:p_n(E)<\tau\},\qquad
 S=\{E\in\mathcal J^\sharp:T(E)=\infty\}.
$$
Infima over sizes are over integers and an empty infimum is infinite.

**Proposition 1.** With the two strip estimates, the following statements hold.

1. The markers on $J_i^\sharp$ are $c,-2c,c$ with the same $|c|\ge1$ as in A10. For every integer $R\ge0$,
$$
 D_R(J_i^\sharp)\ge\frac1{35000\max(R,2800000)^2},\qquad
 D_R(\mathbb R\setminus\mathcal J^\sharp)\le C_{\rm out}e^{-w(R+1)/4}, \tag{1}
$$
where $w=1/20000$, $B_0=1200000$ and $C_{\rm out}=(20\lambda^{-1/3}B_0/\sqrt{2\pi}+1)(1+8/w)^2$. Retain the better original onset $55000$ for the **total** lower bound in A10.
2. $N(J_1^\sharp),N(J_3^\sharp)>.28$ and $N(J_2^\sharp)>.296$. These are mean spectral masses. Their division between atoms and continuous spectrum remains unknown.
3. For every $n\ge n_0$, $H_n\subset\operatorname{int}\mathcal J^\sharp$. In particular the moving sets in [MASS Proposition 15](../proofs/MASS.md#proposition-15-what-the-actual-suspect-energies-must-carry) are unchanged if the original windows there are replaced by the smaller ones.
4. Using [MASS Propositions 4–5 and Theorem 8](../proofs/MASS.md), the compact set $S$ meets each of the three interiors, carries all continuous mass and satisfies $p_n(E)>3.5\tau$ at every $E\in S$ and every $n\ge4$. For each integer $L\ge n_0$,
$$
 S+[-e_L,e_L]\ \subset\
 \{E\in\mathcal J^\sharp:T(E)>L\},\qquad
 e_L=\frac{\lambda}{8L+1}\left[\Phi^{-1}(3.5\tau)-\Phi^{-1}(\tau)\right], \tag{2}
$$
where $\Phi$ is the standard normal distribution function. Under [HALL Theorem 7](../proofs/HALL.md#5-identification-of-the-survivors-and-a-necessary-transport-bound) $S$ is precisely the set failing local exponential dynamical localisation. Under the [positive-form test](positive-energy.md), at **every** $E\in S$,
$$
 \mathbb E\sum_{|x|_\infty\ge2}|x|_\infty^\alpha
 \lceil\log_2 |x|_\infty\rceil^{32}|P(E)_{xo}|^2=\infty,
 \qquad \alpha=(9+\sqrt{17})/4.                                     \tag{3}
$$
The last conclusion and nonemptiness here do not need the identification in HALL.

### Proof of Proposition 1

⟨1⟩1. **Moving the endpoints.** The two strip estimates give
$$
 \sum_x e^{w|x-y|_1}\mathbb E|G_{xy}(E+i\eta)|^{2/3}\le B_0
$$
for $E$ outside the three interiors, all sources $y$ and all nonzero real heights $\eta$. By [A3, me-moments](../../REVIEW58.md), the mean absolute Fermi entries have exponential bounds with constants $B_0+4,w$ there. Along each path from an original endpoint to its new value, entries vary continuously in probability. Indeed at each deterministic energy A1 (me-spectral) gives zero atom almost surely by averaging at countably many sites. Strong continuity there along every convergent sequence follows from the spectral theorem. A5 (mk-marker) gives constancy on each path. Its additivity for the difference of the endpoint projections gives the claimed markers by A10. Both endpoint conventions agree almost surely.

⟨2⟩1. The interval projection has constants $C=2(B_0+4),w$. In [A8, mk-test](../../REVIEW58.md), $1-e^{-w/2}\ge w/(2+w)=1/40001$ and $\sqrt{24C}<7600$. Since $100\cdot7600\cdot40001^2<\sum_{j=0}^{80}35^j/j!<e^{35}$, the onset is at most $(4/w)35=2800000$. A9(iii) (mk-escape) now proves the first inequality in (1).

⟨2⟩2. By A3 the complement is almost surely pure point. At $d=|x-o|_1$, intersect it with $[-H,H]$ for $H=5e^{wd/2}$. The expected variation of the spectral matrix entry there is at most $4H\lambda^{-1/3}B_0 e^{-wd}/\sqrt{2\pi}$ by A3. The other energies cost at most $(4+\lambda^2)/H^2$ by Cauchy–Schwarz on spectral partitions, translation and the mean of $\|K\delta_o\|^2$. Squared atomic entries are bounded by absolute entries. Outside $B_R$ retain $e^{-w(R+1)/4}$ and sum $e^{-wd/4}$, whose plane sum is at most $(1+8/w)^2$ by $e^{w/4}-1\ge w/4$. This proves (1).

⟨1⟩2. **Mean mass.** The three clean bands of A4 have projections $Q_i$ with trace per site $\mathcal T(Q_i)=1/3$. Indeed each three-site Fourier fibre has one eigenvalue per band by the cubic of A4, and magnetic covariance makes the three diagonal entries of the plane projection equal. By the clean endpoints, distances from band to complementary window are bounded below by $\delta_i=.5079$ in the two outer cases and $.6019$ in the middle.

⟨2⟩1. Partition the clean band into finitely many Borel pieces $U$ of diameter at most $h>0$, with $t_U\in U$ and clean projections $Q_U$. Write $P=P_{J_i^\sharp}$. For the deterministic vector $v=Q_U\delta_o$ the expected squared norm of $\operatorname{diag}(q)v$ is $\lambda^2\|v\|^2$ by Tonelli. Thus $v$ is in the domain almost surely, and the cross term with $(K_0-t_U)v$ has zero mean by centring and square integrability. Consequently
$$
 \delta_i^2\mathcal T(Q_U(1-P)Q_U)
 \le\mathbb E\|(K-t_U)v\|^2
 \le(h^2+\lambda^2)\mathcal T(Q_U).
$$
Only bounded projections enter the cyclic trace in A1. Sum, use cyclicity and send $h$ to zero to get $N(J_i^\sharp)\ge\mathcal T(P Q_i P)\ge(1-\lambda^2/\delta_i^2)/3$. This proves part 2.

⟨1⟩3. **Excluding warnings in the localised regions.** Cut a unit trial to $B_{4n-1}$. Its residual for $K-E$ is supported on $Y=B_{4n}\setminus B_{4n-2}$ and has norm at most eight, by the hopping commutator and the homogeneous rows. At a fixed deterministic energy the additional term from the height $1/j$ in the resolvent identity tends to zero uniformly in the trial. Indeed $j^{-1}G(E+i/j)\to0$ strongly almost surely by A1 and the spectral theorem, and the input is in a fixed finite-dimensional space. Thus on the warning event
$$
 \liminf_{j\to\infty}\|\chi_{B_n}G(E+i/j)\chi_Y\|\ge1/(8Bn).
$$
Bound the $2/3$ power of the norm by the sum of the entry powers. For $E$ as in step 1, Fatou, the source bound there and separation $3n-1$ give
$$
 p_n(E)\le(8Bn)^{2/3}(8n+1)^2 B_0 e^{-w(3n-1)}<\tau
 \quad(n\ge n_0).
$$
For the last comparison replace the first power by $8Bn$, use $e^{w(3n_0-1)}>2^{149}$ and note the logarithmic derivative is at most $3/n-3w<0$. This proves part 3.

⟨1⟩4. **Simultaneous failure.** The Gaussian common shift gives continuity of $p_n$ by MASS Proposition 5, so $S$ is compact. It misses the endpoints by step 3. By MASS (21) each Borel $I\subset\mathcal J^\sharp$ on which $p_n<\tau$ at any one fixed $n\ge n_0$ satisfies
$$
 D_{r+1}(I)\le4W|I|\,8^{-(r/(4B^2 n))^{3/10}}\qquad(r\ge4Bn).       \tag{4}
$$
Thus the continuous mass there vanishes. Take a countable union and use step 1 outside the windows. The conclusion for the expected continuous site measure gives the almost sure conclusion for every site by positivity and translation, hence for the spectral projection.

⟨2⟩1. If any $J_i^\sharp$ missed $S$, the open passing sets would cover that compact interval. Take a finite subcover and partition by the first covering set. For all sufficiently large $r$, apply (4) on each part using the largest selected size in the right hand side. This contradicts (1). In particular one and the same deterministic energy per window fails at every size $n\ge n_0$.

⟨2⟩2. MASS Propositions 4–5 give $p_{Bn}<\tau$ whenever $p_n\le3.5\tau$ at any $n\ge4$. Iteration would contradict membership in $S$. Also $\Phi^{-1}(p_n)$ is $(8n+1)/\lambda$-Lipschitz by MASS (11). Hence every point within $e_L$ of $S$ has $p_n>\tau$ for $n_0\le n\le L$ and is inside the windows by step 3. This proves (2). The HALL equivalence now gives the stated identification, using step 3 also outside the windows. Finally a finite moment in (3) would give $p_n<10^{-8}$ along unbounded sizes by the positive-form test, a contradiction.

⟨1⟩5. **QED** by ⟨1⟩1–4.

## A length estimate with no loss in the power

There are two ways to define the first passing size below. The first is $T$ above. The other uses only the disorder average of a finite Fermi column. Write $P^t(E)$ for the Fermi projection of the open square $B_t$, extended by zero, and $F_{j,t}(E)=\mathbb E\|\chi_{B_j^c}P^t(E)\delta_o\|^2$. For integers $\ell\ge128$ set
$$
 \begin{gathered}
 m_\ell=2^{\lfloor\ell/(\alpha-2)\rfloor},\quad
 k_\ell=(2^\ell/m_\ell)^2,\quad n_\ell=2^{46}\ell^5 2^\ell,\\
 b_s=2^{-650-\alpha s}s^{-32},\qquad t_\ell=\lceil 2^{14}/b_\ell\rceil,\\
 \Omega_\ell=\{E\in\mathcal J^\sharp:\text{some integer }s\in[\log_2 k_\ell,\ell]
       \text{ has }F_{2^s,t_\ell}(E)>b_s/4\},\\
 T_F(E)=\inf\{n_\ell:\ell\ge128,\ E\notin\Omega_\ell\}.
 \end{gathered}                                                     \tag{5}
$$
In (5) $n_\ell$ is the size entering $p_n$, while $t_\ell$ is the much larger finite square radius used to measure a column. The two are different. In particular
$$
 \{E\in\mathcal J^\sharp:T_F(E)>n_\ell\}=\bigcap_{i=128}^\ell\Omega_i .
$$

**Proposition 2.** Use the inputs of parts 1–4 of Proposition 1 through (4), adding [the finite approximation](energy-length.md) and [the positive-form test](positive-energy.md) for the $T_F$ option. For $U=T$ or $T_F$ put
$$
 L_U(t)=|\{E\in\mathcal J^\sharp:U(E)>t\}|\quad (t>0).
$$
Every finite stage uses a finite union of intervals. One has $T\le T_F$ on $\mathcal J^\sharp$. If $L_U(t)\to0$, then $D(R)\to0$, almost surely the whole plane is pure point and the time-dependent averaged channel converges in trace norm on each fixed trace-class input.

For any $q>0$ define
$$
 C_q=4B^2\max\left(1,4^{1/q}
     \left(\frac{10q}{3e\log8}\right)^{10/3}\right).
$$
For all integers $R\ge2$,
$$
 D(R)\le C_{\rm out}e^{-w(R+1)/4}+
    W\int_{\mathcal J^\sharp}\min\left(1,\left(\frac{C_q U(E)}{R-1}\right)^q\right)dE .
                                                                    \tag{6}
$$
If $L_U(t)\le A t^{-\beta}$ for $t>0$, $0<\beta<q$, this gives
$$
 D(R)\le C_{\rm out}e^{-w(R+1)/4}
      + W A\frac{q}{q-\beta}\left(\frac{C_q}{R-1}\right)^\beta .      \tag{7}
$$
In particular either bound
$$
 \left|\mathcal J^\sharp\cap\bigcap_{n=n_0}^N H_n\right|=O(N^{-1/10}),
 \qquad
 \left|\bigcap_{i=128}^\ell\Omega_i\right|=O(2^{-\ell/10}\ell^{-1/2}) \tag{8}
$$
suffices for $D(R)=O(R^{-1/10})$. The first bound allows different energies to pass at unrelated sizes. The second uses a finite family of radii at each size and thresholds on expectations. Neither bound in (8) is established.

### Proof of Proposition 2

⟨1⟩1. **A passing column.** For $s$ in (5), $t_\ell\ge2^s$ and $b_s\ge b_\ell$. By [the finite approximation (3)](energy-length.md) the difference between $\sqrt{F_{2^s,t_\ell}}$ and the corresponding infinite-plane square root is at most $17/\sqrt{t_\ell}\le(17/128)\sqrt{b_s}$. Outside $\Omega_\ell$ the infinite-plane squared tail is therefore bounded by $(1/2+17/128)^2 b_s<b_s$ throughout the required range. The positive-form test gives $p_{n_\ell}<10^{-8}$. This proves $T\le T_F$. The finite-union assertion follows by real analyticity and decay at infinity of $p_n$ and $F_{j,t}$ for fixed indices, proved in MASS Proposition 5 and the finite approximation, step 2. All thresholds are positive and the windows compact, so level sets have only finitely many points for each test. Intersections retain the assertion.

⟨1⟩2. **Integrate by first pass.** Put $r=R-1$. Partition $\mathcal J^\sharp$ into the countably many Borel sets $U=n$ and the set $U=\infty$. Charge $W$ per unit length everywhere by A1 and $D_R\le N$. When $n\le r/(4B)$ also use (4) on the part $U=n$, valid by step 1 for the column option. If $x=r/(4B^2 n)>0$, then
$$
 4 x^q 8^{-x^{3/10}}\le4\left(\frac{10q}{3e\log8}\right)^{10q/3}
$$
by maximising in $x^{3/10}$. On the other parts $C_q U/r\ge1$. Summing the better bound on each part and adding (1) gives (6). In particular there is no factor counting the number of sizes tried. No power law for a per-size warning set is needed.

⟨1⟩3. **Tail integration.** If the limiting length is zero, $U<\infty$ almost everywhere and bounded convergence in (6) gives $D(R)\to0$. Use [A1, A13 and A15, mt-channel](../../REVIEW58.md) for spectral type and convergence. Quantitatively, put $z=(R-1)/C_q$. By Tonelli the integral in (6) equals
$$
 q z^{-q}\int_0^z t^{q-1} L_U(t)\,dt .
$$
The assumed bound gives (7) by integration. A bound for all sufficiently large $t$ extends to all $t>0$ after enlarging $A$, since $L_U\le|\mathcal J^\sharp|$. In (8) use $\lfloor t\rfloor\ge t/2$ for the first alternative at large $t$. For the second, $n_{\ell+1}/n_\ell=2(1+1/\ell)^5<3$, and $2^{-\ell/10}\ell^{-1/2}=2^{46/10} n_\ell^{-1/10}$. Monotonicity in $t$ fills the gaps in both cases.

⟨1⟩4. **QED** by ⟨1⟩1–3. The length conditions have a limitation of their own. By (2), either length is at least $6e_L$ at every integer $L\ge n_0$, since the three required neighbourhoods lie in disjoint windows. Thus this sufficient route cannot give a power above one. The argument does not impose that ceiling on the true plateau exponent.

**First missing estimate.** It would suffice even to halve the length of the running intersection of $H_n$ from $N$ to $1024N$ for all large $N$ along one such geometric sequence. Indeed after $j$ steps the length is bounded by the initial length times $2^{-j}=(1024^j)^{-1/10}$, and monotonicity fills the gaps. A pass at any intermediate size counts. This differs from a comparison of the two single-size lengths at the endpoints.
