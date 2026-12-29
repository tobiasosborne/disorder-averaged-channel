# Finite local plateau second moment and exponential localisation

29 December 2026. Working proof, unrefereed. This addresses the reverse inclusion left open in [Campaign 6 HALL §3 and Theorem 7D](../../campaign6/synthesis/HALL.md). The argument for the finite test uses [REVIEW58 A1, me-spectral](../../REVIEW58.md) and two proved steps of [Descent in height](local-plateau.md), specifically that note's equations (2) and (7)–(9). The exponential conclusion uses [Campaign 7 HALL Theorem 6](../proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates). The new implications require independent review. See the [audit notice](../../../../consolidation/audit/PENDING5.md).

## Statements

On the infinite plane take $K=-A_\phi+\operatorname{diag}q$, $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$ and $B_r=\{x:|x|_\infty\le r\}$. Use $P_I=\mathbf1_I(K)$, $N(I)=\mathbb E\langle\delta_o,P_I\delta_o\rangle$ and
$$
 D_d(I)=N(I)-\mathbb E\sum_{x\in B_d}\sum_{a\in I}|P_{\{a\}}(x,o)|^2,
 \qquad \mathcal V(I)=\sum_{d=0}^\infty(2d+1)D_d(I).
$$
A positive continuous contribution to $N(I)$ makes $\mathcal V(I)$ infinite. Otherwise it equals the mean atomic displacement second moment in sup distance, by summing $2d+1$ up to one less than the displacement. For each integer $n\ge4$, $p_n(E)$ is the probability that a unit vector on $B_{4n}$ solves $(K-E)f=0$ on $B_{4n-1}$ with core norm on $B_n$ greater than $1/(1024n)$.

**Theorem 1 (finite implication, derived here).** Fix real $E$ and an integer $r\ge1$. Define for $j\ge0$
$$
 \begin{gathered}
 L_j=2^{168}1024^j r,\qquad I=[E-1/r,E+1/r],\\
 a_j=160(8/5)^j,\qquad b_j=2^{-a_j},\qquad t_j=b_j/L_j,\qquad
 J=\min\{j\ge0:a_j\ge 80+2\log_2 L_j\}.
 \end{gathered}                                                     \tag{1}
$$
This minimum is finite since the right side is affine in $j$. Then
$$
 r^2 D_r(I)\le2^{-1200}
              \quad\Longrightarrow\quad p_{L_J}(E)<10^{-8}.         \tag{2}
$$
This tests the plane plateau at one radius and on one energy interval. The finite-square probability on the right is measurable using only the diagonal variables on $B_{4L_J-1}$. No prior localisation or spectral-type hypothesis enters (2).

**Theorem 2 (conditional on HALL Theorem 6).** For every real $E$ the following are equivalent.

1. Some open interval $I$ about $E$ has $\mathcal V(I)<\infty$.
2. On some open interval $I$ about $E$, $D_d(I)=o(d^{-2})$ as $d\to\infty$.
3. For some integer $r\ge1$ the left side of (2) holds.
4. For some integer $n\ge4$ one has $p_n(E)<10^{-8}$.
5. On some bounded open interval $I$ about $E$ the expected total variation of the spectral matrix entries satisfies $\mathbb E|\omega_{xy}|(I)\le C e^{-w|x-y|_1}$ for all sites $x,y$ and some finite $C,w>0$.
6. On such an interval the corresponding expected supremum in time of $|(e^{-iuK}P_I)_{xy}|$ has an exponential bound.

Thus the two closed sets $S$ and $S_{\exp}$ of Campaign 6 HALL (3.1) coincide. In particular a point with **no Hall jump** could still be exceptional, but it would have to violate every local second-moment bound. The proof does not show that such points occur or that there are four points.

At any point failing the finite tests of item 4 at every $n\ge10^6$, one has for **each** integer $r\ge1$
$$
 r^2 D_r([E-1/r,E+1/r])>2^{-1200}.                                 \tag{3}
$$
This obstruction uses just Theorem 1. In particular every exceptional energy has its own inverse-square floor, whether or not its Hall jump is nonzero. On the regular set the quantity on the left tends to zero exponentially. The [first descent argument](local-plateau.md) has a larger threshold at some radii but loses a power of the logarithm asymptotically.

**How the proof differs from a single large square.** The current estimate for a pair of homogeneous solutions is an event on one annulus. At a fixed energy, separate annuli give independent trials of that estimate. This lets each new scale use fresh probability bounds for a local property. Reusing the same plateau estimate costs a growing factor at later stages. The small factors from the current estimate decay fast enough to pay for it. Neither the plane resolvents nor their spectral projections on neighbouring regions are treated as independent.

## Proof of Theorem 1

⟨1⟩1. **The local event.** At stage $j$ write $L=L_j$, $b=b_j$, $t=t_j$. For $z\in\mathbb Z^2$ and $k\in\{1,5,9,13,17,21,25,29\}$ take the core $C=z+B_{kL}$, $\rho(x)=\operatorname{dist}_\infty(x,C)$, and
$$
      A=A(z,k,L)=\{x:L/8\le\rho(x)\le 23L/8\}.
$$
Use $\psi=1$ through $\rho=11L/8$, zero from $13L/8$ onwards, linearly interpolated in between. At real energy $u$ let $\mathcal G_j(z,k,u)$ be the following property. For every $|\omega|,|\omega'|\le t$ and every two vectors $f,w$ on $A$ solving
$$
 (K-u+i\omega)f=0,\qquad (K-u+i\omega')w=0
           \qquad\text{at }L/8<\rho<23L/8 ,
$$
one has
$$
     |\langle w,[K,\psi]f\rangle|
       \le 2^{11}(b/L)\|\chi_A w\|\,\|\chi_A f\| .                  \tag{4}
$$
The vectors on the left can be extended by zero. Every neighbour needed in a strict interior equation lies in $A$, and all changing endpoints of $\psi$ lie there too.

⟨2⟩1. This is a finite-variable Borel event. A violation can be tested on unit vectors, with the strict excess replaced by a countable union of positive non-strict margins $1/m$ for positive integers $m$. For each margin the frequencies and unit vectors lie in a fixed compact space. The constraints and the inequality are closed jointly with the field parameters. Their projection is closed by subsequence extraction. For fixed $z$ the eight events are independent at any fixed $u$, since the closed annuli are disjoint. They have the same probabilities at all centres by magnetic covariance for fixed $k$.

⟨2⟩2. Write $G_v(u)=(K-u+iv)^{-1}$ for nonzero real $v$. The deterministic step 4 of [Descent in height](local-plateau.md) implies (4) if, for all subsets $X,Y\subset z+B_{32L}$ at separation greater than $L$,
$$
                  \|\chi_X G_{\pm t}(u)\chi_Y\|\le bL .             \tag{5}
$$
Indeed $C^{+3L}\subset z+B_{32L}$ and the cutoff $\theta$ in that proof vanishes at both boundaries of $A$. Only the strict interior equations are used when forming $(K-u+it')\theta f$. Thus (5) suffices for the stated local event even with no equations at the boundary sites. The proof below iterates **(4)**, which only depends on the annulus. The sufficient condition (5) uses the full plane.

⟨1⟩2. **Gaussian transfer and the input at each height.** At stage $j$ let $u$ be independent, uniform on $[E-1/(4096 L_j),E+1/(4096 L_j)]$. For any $i\le j$, either direction of transfer of the failure probability of $\mathcal G_i(z,k,\cdot)$ between $E$ and this $u$ costs at most the square root times $\sqrt e$. In fact shifting the variables on the annulus by $u-E$ translates every interior equation and preserves both the commutator and all test norms. In standard Gaussian coordinates the shift length is at most $5(64L_i+1)/(4096 L_j)<1$. Its likelihood ratio has second moment at most $e$ by completing squares, so Cauchy–Schwarz proves the assertion. This is pointwise in $u$ on the averaging interval. In the direction back to $E$ square the bound before averaging.

⟨2⟩1. Work about $z=o$. Put
$$
 Z_j=\sum_{x\in B_{40L_j}}\ \sum_{|y-x|_\infty>3r}
                 |(P_IG_{t_j}(u))_{yx}|^2 .
$$
By [the weighted filter (2)](local-plateau.md), covariance, Tonelli and the hypothesis of (2),
$$
 \mathbb E Z_j
 \le 2^{30} L_j^3 D_r(I)/t_j
 \le 2^{-834}1024^{2j} L_j^2/b_j .                                         \tag{6}
$$
Indeed there are at most $(81L_j)^2$ possible inputs. The density of $u$ is $2048 L_j$ and the squared inverse integrates in $u$ to $\pi/t_j$ for each spectral energy. Use $17\cdot81^2\cdot2048\pi<2^{30}$ and $30-1200+2\cdot168=-834$. For both signs, all inverse blocks between subsets of $B_{40L_j}$ at separation greater than $3r$ thus have norm at most $\sqrt{Z_j}+2r$. Use the operator norm bound on the complementary energies and adjunction for the opposite sign.

⟨2⟩2. At stage zero, $b_0L_0=256r$. With product failure probability at most $4\cdot2^{-834}b_0^{-3}=2^{-352}$ one has $\sqrt{Z_0}\le b_0 L_0/2$ by Markov. This proves (5) at the initial stage outside the failure event. At each stage $j\ge1$ put $M_j=1024^{j-1}$. The weaker estimate needed from (6) is
$$
 \|\chi_X G_{\pm t_j}(u)\chi_Y\|\le M_j b_j^{-1/2} L_{j-1}
 \quad\big(X,Y\subset B_{40L_j},\ \operatorname{dist}_\infty(X,Y)>3r\big)
                                                                    \tag{7}
$$
with product failure probability at most $4\cdot2^{-834}1024^4=2^{-792}$. Here Markov bounds the chance of exceeding half this threshold in $\sqrt{Z_j}$ and $2r\le L_{j-1}/2$. The cancellation $1024^{2j}(L_j/L_{j-1})^2/M_j^2=1024^4$ holds at every step. There is no conditioning of (7) on any annular event.

⟨1⟩3. **Induction in local probabilities.** For every $0\le j\le J$ and every $z,k$,
$$
               \Pr\{\mathcal G_j(z,k,E)^c\}\le2^{-120}.             \tag{8}
$$
The base follows from steps 1–2 and $\sqrt{e\,2^{-352}}<2^{-120}$. Suppose (8) holds at $j-1$ and write $L=L_{j-1}$, $b=b_{j-1}$, $L'=L_j=1024L$, $b'=b_j=b^{8/5}$. Use the uniform variable of **stage $j$**.

⟨2⟩1. On the grid $z\in L\mathbb Z^2\cap B_{34L'}$, require at least one of the eight events $\mathcal G_{j-1}(z,k,u)$ at each centre. At each fixed $u$ the failure of one specified annulus costs at most $\sqrt{e\,2^{-120}}<2^{-59}$ by step 2. At a fixed centre, conditional on $u$ alone, independence of the eight annuli gives probability below $2^{-472}$ that all fail. The number of grid centres is at most $(68\cdot1024+1)^2<2^{34}$. A union bound and integration therefore cost at most $2^{-438}$. Intersect with (7) by a union bound. There is no assumed independence across the grid, between different stages, or after a global inverse event.

⟨2⟩2. On this intersection take $X,Y\subset B_{32L'}$ separated by more than $L'$, $\sigma=\pm t_j$ and $f=G_\sigma(u)v$ with $v$ a unit vector supported on $Y$. Put $X_i=X^{+33iL}$ for $0\le i\le30$, using sup neighbourhoods. We prove
$$
 \|\chi_{X_i} f\|\le 2^{18} M_j b^{1/5}\|\chi_{X_{i+1}} f\|
                         \qquad(0\le i<30).                        \tag{9}
$$
The assertion is trivial if $X$ is empty. The enlarged sets lie in $B_{33L'}$, and $X_{30}$ is at distance greater than $34L$ from $Y$ since $1024-30\cdot33=34$.

⟨3⟩1. Use every grid centre with $\operatorname{dist}_\infty(z,X_i)\le L$. All such centres are in the chosen grid. Their $z+B_L$ cover $X_i$ and their $z+B_{32L}$ lie in $X_{i+1}$. At any of them choose a successful annulus and take any unit vector $v'$ supported in $z+B_L$. Put $w=G_{-\sigma}(u)v'$. Both sources vanish on the chosen annulus, since $Y$ is exterior and $v'$ is interior. Also $|\sigma|=t_j<t_{j-1}$. Hence (4) applies and, using $\psi v'=v'$, $\psi v=0$,
$$
 |\langle v',f\rangle|
   =|\langle w,[K,\psi] f\rangle|
   \le 2^{11}(b/L)\|\chi_A w\|\,\|\chi_A f\| .
$$
The first equality uses the adjoint, with the two opposite heights. The distance from $z+B_L$ to $A$ is at least $L/8>3r$. Apply (7) to obtain $\|\chi_A w\|\le M_j(b')^{-1/2}L$. Taking the supremum in $v'$ and using $b(b')^{-1/2}=b^{1/5}$ gives
$$
       \|\chi_{z+B_L} f\|\le 2^{11} M_j b^{1/5}\|\chi_{z+B_{32L}} f\| .
$$

⟨3⟩2. Square and sum over the chosen grid centres. The larger squares have multiplicity at most $65^2$ since the grid spacing is $L$. Taking the square root and using $65<2^7$ proves (9). All statements are simultaneous for the admissible sources and sets.

⟨2⟩3. Apply (7) once more to $\chi_{X_{30}} f$, whose separation from the source exceeds $34L>3r$. Iterating (9) yields
$$
 \|\chi_X f\|\le (2^{18} M_j b^{1/5})^{30} M_j(b')^{-1/2} L
        = b' L\,2^{540} M_j^{31} b^{18/5}
        \le b' L',
$$
by the following estimate, which accounts for **all** later uses of the same initial plateau value. By Bernoulli's inequality,
$$
 -\tfrac{18}{5}\log_2 b=576(8/5)^{j-1}
       \ge576+\tfrac{1728}{5}(j-1)
       >540+310(j-1)=\log_2(2^{540}M_j^{31}).
$$
Thus (5) holds at stage $j$ about the origin. Step 1 gives every required local event there at $u$ with product failure probability at most $2^{-438}+2^{-792}$. Step 2 gives the bound $\sqrt{e(2^{-438}+2^{-792})}<2^{-120}$ at $E$ for each event. Translate by magnetic covariance. This completes the induction.

⟨1⟩4. **Pass at a real energy.** Put $L=L_J$ and take $z=o,k=1$. Let $K^\Lambda$ be the open restriction to $\Lambda=B_{4L}$. Except on an event of probability at most $324\cdot2^{-42}$,
$$
               \|(K^\Lambda-E)^{-1}\|\le2^{42}L^2 .
$$
Indeed at each site the conditional diagonal resolvent at positive imaginary height is $(q_x-\zeta)^{-1}$ with independent centre of positive imaginary part. Its imaginary part divided by $\pi$ averages to at most the maximum site density $W<2$. Poisson approximation on compact tests gives the same density bound for the mean site measure. Sum over at most $81L^2$ sites on the interval of radius $2^{-42}L^{-2}$ about $E$ and use Markov on the eigenvalue count.

⟨2⟩1. Suppose the inverse estimate and $\mathcal G_J(o,1,E)$ hold. For a unit homogeneous trial $f$ for $p_L(E)$ and a unit $v$ supported on $B_L$ take $w=(K^\Lambda-E)^{-1}v$. The annulus in (4) ends at radius $31L/8<4L-1$ and the cutoff vanishes before that. Thus both homogeneous equations hold on its strict interior at zero height. Since $\psi v=v$ and $\psi(K^\Lambda-E)f=0$, (4) yields
$$
 |\langle v,f\rangle|=|\langle w,[K,\psi]f\rangle|
             \le 2^{53} b_J L\le 2^{-27}/L<1/(1024L).
$$
Use (1) at the middle comparison. Supremising proves the desired core bound. By (8) and the finite inverse estimate, $p_L(E)\le2^{-120}+324\cdot2^{-42}<10^{-8}$.

⟨1⟩5. **QED** by ⟨1⟩1–4. All uses of product probabilities at a stage were made *before* returning to the fixed energy. The induction hypothesis at each new stage is an unconditional bound for each local failure event at that same fixed energy.

## Proof of Theorem 2

⟨1⟩1. **From the second moment.** If $\mathcal V(I)<\infty$, monotonicity of $D_d(I)$ gives
$$
  \left((d+1)^2-\lceil d/2\rceil^2\right)D_d(I)
          \le\sum_{n=\lceil d/2\rceil}^d(2n+1)D_n(I)\longrightarrow0.
$$
This gives $1\Rightarrow2$. For $2\Rightarrow3$ take $r$ sufficiently large that $[E-1/r,E+1/r]\subset I$ and $r^2 D_r(I)\le2^{-1200}$. Positivity gives the one-interval test. Theorem 1 proves $3\Rightarrow4$.

⟨1⟩2. **Back to the second moment.** Item 4 implies item 5 by HALL Theorem 6 and [REVIEW58 A3, me-moments](../../REVIEW58.md). The stated $10^{-8}$ is below its allowable probability. Item 5 implies 6 because spectral total variation dominates every filtered time entry. Finally in item 6 the Cesàro mean of the squared modulus of a filtered entry tends after expectation to the corresponding sum of squared atom entries. Indeed integrate the time phase against the spectral entry measure and its conjugate, of variation at most one by spectral Cauchy–Schwarz. The averaged phase is bounded by one and tends to the energy-diagonal indicator. Apply dominated convergence and Fubini. Subtract the sum inside $B_d$ from the time-independent expected norm squared $N(I)$. Since each entry has modulus at most one, the result satisfies
$$
 D_d(I)\le\sum_{x\notin B_d}C e^{-w|x|_1}
     \le C(1+4/w)^2 e^{-w(d+1)/2}.
$$
Hence $\mathcal V(I)$ is finite and $6\Rightarrow1$ follows. The time supremum is measurable by continuity and rational times.

⟨1⟩3. **Lower bound.** For every integer $r\ge1$ the size $L_J$ exceeds $10^6$, even if $J=0$. Hence failure at every such size implies (3) by (2). On the regular set choose the fixed interval of item 5 and use the exponential bound of step 2 for all sufficiently large $r$, since the shrinking intervals eventually lie inside it.

⟨1⟩4. **QED** by ⟨1⟩1–3. Thus finite local second moment rules out an exceptional energy even with no quantitative decay rate supplied in advance. This does not turn a zero cut marker into a finite second moment. The latter is still missing at zero.

## Counting exceptions and measuring the divergent moment

**Corollary 3.** Write $n(r)=L_J$ from (1), the same size for every energy. For a compact interval $F$ contained in an open interval $U$ (possibly the line), suppose $1/r<\operatorname{dist}(F,\mathbb R\setminus U)$ with distance to the empty set infinite. Put
$$
 A_r(F)=\{E\in F:p_{n(r)}(E)\ge10^{-8}\}.
$$
Write $P_s(A)$ for the largest cardinality of a subset of $A$ whose distinct points are more than $s$ apart, and $|A|$ for Lebesgue measure. Then
$$
 \begin{split}
 P_{2/r}(A_r(F)) &\le 2^{1200} r^2D_r(U),\\
 |A_r(F)| &\le 2^{1201}r D_r(U).
 \end{split}                                                       \tag{10}
$$
In particular these bounds apply to $S_{\exp}\cap F$ under Theorem 2, and to the set in $F$ still failing to pass $p_n<10^{-7}$ at **all** sizes from $10^6$ through any $N\ge n(r)$ without using HALL. The following consequences use the corresponding inclusion.

* If $D_r(U)=O(r^{-q})$ for $0\le q\le2$, the upper box dimension of a nonempty exceptional set in $F$ is at most $\min(1,2-q)$. For $q>1$ its Lebesgue measure is zero. At $q=2$ there are only finitely many such points, even if the boundedness of $r^2D_r(U)$ holds only along an unbounded sequence. If $r^2D_r(U)$ has zero lower limit there are none.
* For the whole line any infinite exceptional set forces $r^2D_r(\mathbb R)\to\infty$. No assumption about the number or size of Hall jumps is needed.
* At any exceptional $E$ and on each open interval $U$ about it, either the expected continuous mass there is positive or
$$
 \sum_{|x|_\infty\ge 2}
 \frac{|x|_\infty^2}{1+\log_2 |x|_\infty}\,
         \mathbb E\sum_{a\in U}|P_{\{a\}}(x,o)|^2=\infty.           \tag{11}
$$
Thus the moment in item 1 of Theorem 2 can even be weakened by this logarithmic denominator if the continuous mass is still excluded.

⟨1⟩1. **Counting.** For any $E\in A_r(F)$ the contrapositive of (2) gives (3) at that $r$. The closed intervals in (3) for points more than $2/r$ apart are disjoint in $U$. Sum their costs to obtain the first bound of (10). For the second, integrate (3) on $A_r(F)$, a Borel set since the finite test is jointly measurable in the energy and field by projection of compact unit-vector constraints with a positive margin, as in Theorem 1, step 1. Each spectral energy in $U$ occurs for a set of centres of length at most $2/r$. Tonelli gives the asserted constant. Item 4 of Theorem 2 gives the first inclusion. The second follows because $n(r)$ is among the tried sizes and $10^{-7}>10^{-8}$.

⟨1⟩2. **Size of the set.** Maximal separated sets give covers by closed intervals of radius $2/r$. Taking $r=\lceil 2/s\rceil$ gives a cover at every sufficiently small radius $s$. This proves the dimension bound, using also that $F$ is bounded in the line. The measure assertion follows directly from (10). Any fixed finite list of distinct exceptional points is separated as required at **all** sufficiently large radii. Its cardinality is therefore at most $2^{1200}\liminf_{r\to\infty} r^2D_r(U)$. For the whole line take $U=\mathbb R$ and let $F$ enclose each finite list in turn. This also proves the divergence assertion for an infinite set.

⟨1⟩3. **Moment.** For large dyadic $r=2^\ell$, (3) gives $4^\ell D_{2^\ell}(U)>2^{-1200}$. Divide by $\ell$ and sum to get divergence. In the absence of the continuous contribution, Tonelli sums the weights $4^\ell/\ell$ for each site of radius $d$ over integers $\ell\ge1$ with $2^\ell<d$. The weights increase by a factor at least two, so their sum is at most twice the last weight. If $m$ is the last index, $m\ge1$, $4^m\le d^2$ and $1+\log_2d\le m+2\le3m$. Thus the sum is at most $6d^2/(1+\log_2d)$, proving (11). The reverse implication for the weakened moment uses item 5 of Theorem 2, which implies finiteness of the original moment and zero continuous mass locally.

⟨1⟩4. **QED** by ⟨1⟩1–3. The lower bound in (3) acts on the entire positive measure. By itself it supplies neither a lower bound for an atomic annulus nor an upper bound for the length in (10) tending to zero at the benchmark.
