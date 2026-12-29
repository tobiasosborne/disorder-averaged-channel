# A local finite-time test at a nearly quadratic clock

29 December 2026. Working proof, unrefereed. This uses the local current argument of [the second-moment test](second-moment.md), the overlapping time intervals of [CHANNEL §8](../proofs/CHANNEL.md#8-a-compact-time-test-at-one-energy), and [REVIEW58 A1, me-spectral](../../REVIEW58.md). The finite implication below does not assume any conclusion about spectral type, boundary values or Hall jumps. See the [audit notice](../../../../consolidation/audit/PENDING5.md).

## Result

Use the infinite plane $K=-A_\phi+\operatorname{diag}q$, $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$, $U_v=e^{-ivK}$ and $B_r=\{x:|x|_\infty\le r\}$. Time is in hopping units. For a Borel set $I$ use $P_I=\mathbf1_I(K)$ and the unnormalised packet
$$
 p^I(r,v)=\mathbb E\|\chi_{B_r^c}U_vP_I\delta_o\|^2,\qquad
 M^I(r,h,H)=\frac{1}{H}\int_h^{h+H}p^I(r,v)\,dv .
$$
Keep $p_n(E)$ for a **different** test, the probability of a unit vector on $B_{4n}$ solving $(K-E)f=0$ on $B_{4n-1}$ with norm on $B_n$ exceeding $1/(1024n)$.

**Theorem 1 (derived here).** Fix a real $E$, an integer $r\ge1$, and *any* Borel $I$ containing $[E-1/r,E+1/r]$, including the choice $I=\mathbb R$. Define
$$
 \begin{gathered}
 L_j=2^{4104}\,192^j r,\qquad \ell=\lceil \log_2(2L_0)\rceil,\qquad
 a_j=4096(7/4)^j,\\
 J=\min\{j\ge0:a_j\ge90+\log_2 L_j+2\log_2\ell\},\\
 N=16\ell L_J,\qquad H_*=2^{8304}r^2\ell^{22}.
 \end{gathered}                                                     \tag{1}
$$
For every real $h$ and every $H\ge H_*$,
$$
        M^I(r,h,H)\le 2^{-25006}/r^2
               \quad\Longrightarrow\quad p_N(E)<10^{-8}.           \tag{2}
$$
In particular at *every* point failing all these finite tests the opposite strict bound holds for every such window. The proof also gives a sufficient condition in terms of finitely many integrals of open-square resolvents in Corollary 2.

For the three windows of [Proposition 1](windows.md#location-and-weight) there is at least one such fixed point in each interior. Thus (2) gives an inverse-square floor **even after restricting the launch to a shrinking energy interval** about each of these fixed points. With $I=\mathbb R$ it applies to the unfiltered site packet. In comparison, [Campaign 6 K2 Theorem 8](../../campaign6/proofs/K2.md) has a shorter, exactly quadratic clock with one logarithm lost in the height. [CHANNEL Theorem 21](../proofs/CHANNEL.md#8-a-compact-time-test-at-one-energy) has both quadratic length and full height under additional hypotheses. The present bound does not establish a scaling limit, a lower bound at each instant or a quadratic clock without logarithms.

## Proof of Theorem 1

⟨1⟩1. **Scales.** The minimum in (1) exists by geometric growth, and $J\ge1$. Write
$$
 b_j=2^{-a_j}\quad(0\le j<J),\qquad
 b_J=2^{-90}/(L_J\ell^2),\qquad t_j=b_j/L_j .
$$
For $1\le j\le J$,
$$
 b_{j-1}^{7/4}\le b_j < b_{j-1},\qquad
 L_J\le 2^{4104}r\ell^{19/2},\qquad t_J H_*\ge64\ell,\qquad
 \ell^2 2^{-4J}\le 2^{24}.                                         \tag{3}
$$

⟨2⟩1. Only the last step can raise $b_j$ above $b_{j-1}^{7/4}$, and the stopping thresholds for $a_j$ increase. For a bound on $J$ take $m=\lceil2\log_2\ell\rceil$. For $\ell\ge4105$,
$$
 90+\log_2 L_m+2\log_2\ell
 \le \ell+98+18\log_2\ell<2\ell<4096(7/4)^m .
$$
The strict upper estimate by $2\ell$ holds at $4105$ and thereafter by differentiation. The last inequality uses $(7/4)^2>2$. Thus $J\le m$ and $a_{J-1}<2\ell$. In particular $(7/4)^J<\ell$. Since $192^2<(7/4)^{19}$ the spatial bound follows. Use $t_J^{-1}=2^{90}L_J^2\ell^2\le2^{8298}r^2\ell^{21}$. Finally $\ell\le a_J\le4096\cdot 2^J$ gives the last bound. This also shows $\log_2 N\le3\ell$.

⟨1⟩2. **From a translated window to resolvent estimates.** Put $G_t(u)=(K-u+it)^{-1}$ and define at positive $t$
$$
 Q_d^I(t)=\frac{t}{\pi}\int_{\mathbb R}
  \mathbb E\|\chi_{B_d^c} P_I G_t(u)\delta_o\|^2\,du .
$$
Under the premise of (2) one has
$$
                     Q_{4r}^I(t_j)\le 2^{-25000}/r^2
                         \qquad(0\le j\le J).                      \tag{4}
$$
All subsequent steps require just (4), at these finitely many heights.

⟨2⟩1. For a covariant bounded kernel $V$ let $V_0$ multiply its entries by the product cutoff $l$ of [the weighted filter, step 1](local-plateau.md#proof-of-theorem-1) with $d=r$. Thus the entries out to $r$ are unchanged and $V_0$ has range at most $2r$. That step proves $\|V_0\|\le3\|V\|$ by Fourier inversion. For $V=U_vP_I$ the expected squared norm of the discarded root column is at most $p^I(r,v)$. The same bound holds for the root row by covariance and summation over displacements. In particular $p^I(r,v)$ is even in $v$, by adjunction and reversal of displacements.

⟨2⟩2. Take $V=U_vP_I$, $W=U_wP_I$ and expand $VW=(V-V_0)W+V_0(W-W_0)+V_0W_0$. The last term has range at most $4r$. The first term has mean squared root row norm at most $p^I(r,v)$ by contraction on the right, and hence the same bound on the root column. The second term costs at most $9p^I(r,w)$ on the root column. For $0\le s\le H/2$ use $w=s-v$ and average in $v\in[h+s,h+H]$. Both $v$ and $v-s$ run in the observation interval and the averaging length is at least $H/2$. Since $VW=U_sP_I$, Minkowski in the joint Hilbert norm gives
$$
              p^I(4r,s)\le(1+3)^2\,2 M^I(r,h,H)=32 M^I(r,h,H).
$$
The projection on both factors is essential to obtain the same filtered response on the right for shifted times.

⟨2⟩3. The scalar identity $(x+it)^{-1}=-i\int_0^\infty e^{-ts+ixs}\,ds$ and vector Plancherel, with evenness from step 2.1, give
$$
 Q_{4r}^I(t)=2t\int_0^\infty e^{-2ts}p^I(4r,s)\,ds
       \le32 M^I(r,h,H)+e^{-tH}.
$$
The vectors have norm at most one before the exponential weight. Fubini for the transform and Tonelli for the squares therefore apply. The last term is at most $2^{-25006}r^{-2}$ by (3), $t_j\ge t_J$ and $64\ell\ge25006+2\log_2 r$. Since $33\le64$ this proves (4).


⟨1⟩3. **A local version of the input.** Define
$$
 \begin{split}
 W_j(E)&=[E-1/(4096 L_j),E+1/(4096 L_j)],\\
 Q_j^I(E)&=\frac{t_j}{\pi}\int_{W_j(E)}
  \mathbb E\|\chi_{B_{4r}^c}P_I G_{t_j}(u)\delta_o\|^2\,du .
 \end{split}
$$
In place of (4), it suffices to have
$$
             Q_j^I(E)\le 2^{-25000}4^j/r^2\qquad (0\le j\le J).
                                                                    \tag{5}
$$
Indeed (4) implies (5), and the rest of the proof uses (5) alone. Allowing a larger threshold at later stages will matter in the counting argument.

⟨2⟩1. At each stage choose $u$ uniform on $W_j(E)$, independently of the field. Define
$$
 Z_j=\sum_{x\in B_{10L_j}}\sum_{|y-x|_\infty>4r}
                   |(P_I G_{t_j}(u))_{yx}|^2 .
$$
By covariance, (5), $21^2\cdot2048\pi<2^{30}$ and $t_j=b_j/L_j$,
$$
 \mathbb E Z_j\le 2^{30} L_j^3 Q_j^I(E)/t_j
       \le 2^{-16762} 4^j192^{2j} L_j^2/b_j .
$$
The expectation on the left includes the independent $u$. For all $X,Y\subset B_{10L_j}$ with separation greater than $4r$, the norm of $\chi_X G_{\pm t_j}(u)\chi_Y$ is at most $\sqrt{Z_j}+2r$. The part outside $I$ costs at most $2r$ by the distance to the complementary energies. Use adjunction for the other sign.

⟨2⟩2. At stage zero $b_0L_0=256r$. Markov at $\sqrt{Z_0}=b_0L_0/2$ costs at most $4\cdot 2^{-16762}b_0^{-3}=2^{-4472}$. Off this exception all the indicated blocks have norm at most $b_0 L_0$. For $1\le j\le J$, put $M_j=2^{14(j-1)}$ and use the simultaneous weaker bound
$$
        \|\chi_X G_{\pm t_j}(u)\chi_Y\|\le M_j b_j^{-1/2} L_{j-1}.
                                                                    \tag{6}
$$
The product failure probability is at most
$$
        4\cdot2^{-16762}4^j192^{2j+2}/M_j^2\le2^{-16716-10j}.
$$
Use half the right side of (6) for the Markov estimate on $\sqrt{Z_j}$ and $2r\le L_{j-1}/2$.

⟨1⟩4. **Propagation at the prescribed energy.** Use the annular event $\mathcal G_j(z,k,u)$ of [the second-moment proof, step 1](second-moment.md#proof-of-theorem-1) with the present $L_j,b_j,t_j$ and just $k=1,4$. In detail let $C=z+B_{kL}$, $L=L_j$, $\rho=\operatorname{dist}_\infty(\cdot,C)$ and $A=\{L/8\le\rho\le23L/8\}$. Use $\psi$ equal to one through $\rho=11L/8$, zero from $13L/8$ onwards and linear between. For all $f,w$ on $A$ solving the equations with $K-u+i\omega$ and $K-u+i\omega'$ on its strict interior for any $|\omega|,|\omega'|\le t_j$, the event requires
$$
 |\langle w,[K,\psi] f\rangle|
              \le2^{11}(b_j/L)\|\chi_A w\|\,\|\chi_A f\| .          \tag{7}
$$
The Borel proof there applies verbatim. Each annulus lies in $z+B_{7L}$, and the two annuli are disjoint since $1+23/8<4+1/8$. Thus at fixed $u$ these are independent events. By [the deterministic current estimate, step 4](local-plateau.md#proof-of-theorem-1), a sufficient condition for both at $z$ is
$$
       \|\chi_X G_{\pm t_j}(u)\chi_Y\|\le b_j L_j
       \quad\text{for all } X,Y\subset z+B_{7L_j}
       \text{ at separation greater than }L_j .                    \tag{8}
$$
As in the second-moment argument, both inner and outer boundary values are allowed to be free since the auxiliary cutoff vanishes there.

⟨2⟩1. We claim, for each event individually, that
$$
 \Pr(\mathcal G_j(z,k,E)^c)\le\epsilon_j=2^{-120-4j}.                \tag{9}
$$
For $i\le j$ transfer its failure probability at stage $i$ from $E$ to any $u\in W_j(E)$ or conversely. This costs a factor at most two and the power $7/8$. Indeed a common shift of the variables on the annulus translates the equations, with normalised Gaussian displacement at most $5(14L_i+1)/(4096L_j)<1/4$. The likelihood ratio has eighth norm at most $\exp(7/(2\cdot16))<2$ by completing squares, so Hölder gives the claim. In transferring back to $E$ one may first average at $u$ and then apply the power by concavity. Magnetic covariance allows working at the origin. At $j=0$ step 3.2 and (8) prove (9) since $2(2^{-4472})^{7/8}<2^{-120}$.

⟨2⟩2. Assume (9) at $j-1$. Write $L=L_{j-1}$, $L'=L_j$, $b=b_{j-1}$, $b'=b_j$. At $u\in W_j(E)$ require a successful event of stage $j-1$ for at least one $k$ at each $z\in L\mathbb Z^2\cap B_{9L'}$. By the preceding transfer and independence at fixed $u$, the probability of failure at a centre is at most $4\epsilon_{j-1}^{7/4}$. There are at most $(18\cdot192+1)^2<2^{24}$ centres. Intersect with (6) by a union bound, giving total product failure probability at most
$$
        2^{26}\epsilon_{j-1}^{7/4}+2^{-16716-10j}\le2^{-176-7j}.
$$
No conditional independence given (6) is used.

⟨2⟩3. On this intersection consider $X,Y$ in (8) at stage $j$ about the origin, $\sigma=\pm t_j$, $f=G_\sigma(u)v$ with $v$ a unit vector supported on $Y$. Put $X_i=X^{+8iL}$, $0\le i\le23$, where plus denotes a closed sup neighbourhood. These sets lie in $B_{8L'}$ and are at distance greater than $8L$ from $Y$ since $192-8\cdot23=8$. We show
$$
       \|\chi_{X_i} f\|\le2^{18}M_j b^{1/8}\|\chi_{X_{i+1}} f\|
                    \qquad(0\le i<23).                             \tag{10}
$$

⟨3⟩1. Take grid centres at distance at most $L$ from $X_i$. Their $z+B_L$ cover $X_i$ and their $z+B_{7L}$ lie in $X_{i+1}$. For a unit $v'$ on $z+B_L$ write $w=G_{-\sigma}(u)v'$. Both sources are disjoint from the successful annulus and $|\sigma|<t_{j-1}$. With the corresponding $\psi$, $\psi v'=v'$ and $\psi v=0$. Adjunction and (7) at the preceding stage give
$$
 |\langle v',f\rangle|
    =|\langle w,[K,\psi]f\rangle|
    \le 2^{11}(b/L)\|\chi_A w\|\,\|\chi_A f\|.
$$
The separation of $A$ from $z+B_L$ is at least $L/8>4r$. Both are inside $B_{10L'}$. By (6), $\|\chi_A w\|\le M_j(b')^{-1/2} L$. Use $b(b')^{-1/2}\le b^{1/8}$ and take the supremum in $v'$. Square, sum over the chosen grid centres, and use multiplicity at most $15^2$ of the larger squares. Taking the square root gives (10) since $15<2^7$.

⟨3⟩2. Apply (6) to $\chi_{X_{23}} f$, still at distance greater than $4r$ from the source. Iterating (10) gives
$$
 \|\chi_X f\|\le(2^{18}M_j b^{1/8})^{23} M_j(b')^{-1/2}L
          \le b'L\,2^{414}M_j^{24}b^{1/4}\le b'L'.
$$
The middle comparison uses $23/8-3(7/4)/2=1/4$. The last follows from
$$
 -\tfrac14\log_2 b=1024(7/4)^{j-1}
             \ge1024+768(j-1)>414+336(j-1).
$$
Thus (8) holds. All bounds applied simultaneously to the admissible sets.

⟨2⟩4. The transfer in step 4.1 gives each failure probability at $E$ at most $2(2^{-176-7j})^{7/8}<\epsilon_j$. This closes (9).

⟨1⟩5. **Using the final height.** Write $L=L_J$. On the grid $z\in L\mathbb Z^2\cap B_{3N}$ require $\mathcal G_J(z,1,E)$ and the bound
$$
  \|(K^{z+B_{4L}}-E)^{-1}\|\le 2^{54}\ell^2 L^2
$$
for the open restriction. The latter fails with probability at most $324\cdot2^{-54}\ell^{-2}$ by the finite spectral averaging in [the second-moment proof, step 4](second-moment.md#proof-of-theorem-1). There are at most $(96\ell+1)^2\le2^{14}\ell^2$ centres. By (3) and (9) the probability of any failure is at most
$$
      2^{14}(2^{-120+24}+324\cdot2^{-54})<10^{-8}.
$$

⟨2⟩1. For a solution $f$ in the definition of $p_N(E)$, at each such centre the box $z+B_{4L}$ fits in $B_{4N-1}$. Use (7) with $w$ the indicated open inverse applied to a unit vector on $z+B_L$. Since the cutoff is one there and vanishes near the rim, the same adjunction as in step 4.3 gives
$$
 \|\chi_{z+B_L} f\|
 \le 2^{11}(b_J/L)2^{54}\ell^2 L^2\|\chi_{z+B_{4L}} f\|
       = 2^{-25}\|\chi_{z+B_{4L}} f\| .
$$
This is only a constant contraction. Going down to a height that directly gives the full $1/(1024N)$ would cost an extra power of the radius.

⟨2⟩2. Starting at $B_N$, take $\ell$ enlargements by $5L$ each. At each step cover the current square by $z+B_L$ with centres at distance at most $L$ from it. They lie on the tested grid since $N+5\ell L+L<3N$, and the $z+B_{4L}$ lie in the next square with multiplicity at most $9^2$. The preceding estimate and a square sum give a factor $9\cdot2^{-25}<2^{-21}$ per step. The final square is inside $B_{4N}$. Hence the core norm of a unit solution is at most $2^{-21\ell}<1/(1024N)$ by step 1. This proves (2).

⟨1⟩6. **QED** by ⟨1⟩1–5. In particular (5) alone implies the conclusion of (2). The stopping rule permits a fixed, finite list of heights for each $r$.


## Finite matrices and counts on a common time window

**Corollary 2 (finite sufficient test).** In (5) take $I=\mathbb R$. Define $Q_j^{\rm box}(E)$ by using the open restriction to $B_{d_j}$ in the same integral, extending the output by zero, where
$$
          d_j=\lceil 2^{22}\ell/t_j\rceil .
$$
Then
$$
 \left[\,Q_j^{\rm box}(E)\le2^{-25002}4^j/r^2\
            \text{ for }0\le j\le J\,\right]\quad\Longrightarrow
                   \quad p_N(E)<10^{-8}.                            \tag{11}
$$
This is a test of expectations on a finite Gaussian space. All sizes are explicit and extremely large.

⟨1⟩1. Fix $t=t_j\in(0,1)$, $d=d_j$ and real $u$. Conjugate the open matrix $K^{B_d}-u+it$ by the diagonal weight $e^{t|x|_\infty/16}$. The change has row and column sums of absolute values at most $4(e^{t/16}-1)\le t/2$ by convexity on $[0,1]$. Thus the weighted inverse has norm at most $2/t$ by a Neumann series. On the outer rim the open inverse column at zero has norm at most $(2/t)e^{-td/16}$. Its zero extension has an extra source in the plane of norm at most four times the rim norm. Applying the full inverse gives error at most $8t^{-2}e^{-td/16}$ in norm.

⟨1⟩2. By (3), $\log_2(t^{-1})\le8298+2\log_2 r+21\log_2\ell\le 4\ell$ for $\ell\ge4105$ (use $\log_2 r\le\ell-4105$ and $21\log_2\ell+88\le2\ell$). Since $td/16\ge 2^{18}\ell$, the error is at most $2^{-12502}/r$. The integrated weight $t|W_j(E)|/\pi$ is below one. Thus by the triangle inequality for the integrated root norm,
$$
       \sqrt{Q_j^{\mathbb R}(E)}
       \le \sqrt{Q_j^{\rm box}(E)}+2^{-12502}/r
       \le 2^{-12500}2^j/r .
$$
This proves (5) and hence (11). **QED** by ⟨1⟩1–2. The calculation uses an unfiltered inverse for (11). An arbitrary sharp spectral projection on the open square would require a separate comparison.

**Corollary 3 (additive costs).** Fix $r,H,h$ as in Theorem 1 and one Borel launch set $I$. If $E_1,\ldots,E_m$, $m\ge1$, are separated by more than $1/(2048L_0)$, each $[E_i-1/r,E_i+1/r]\subset I$ and each $p_N(E_i)\ge10^{-8}$, then
$$
                    M^I(r,h,H)> m\,2^{-25006}/r^2.                 \tag{12}
$$
In particular if there are infinitely many exceptional points, the unfiltered $r^2 M^{\mathbb R}(r,h,H)$ tends uniformly to infinity for $h\in\mathbb R$, $H\ge H_*(r)$. Here one can use failure at every size $n\ge10^6$ as the definition of exceptional, or use [the second-moment equivalence](second-moment.md) under its stated dependencies.

⟨1⟩1. For each centre at least one test in (5) fails by the implication proved above. For each fixed $j$, the $W_j(E_i)$ are disjoint. Thus by positivity, step 2.3 and (3),
$$
 \begin{split}
 m\,2^{-25000}/r^2
  &< \sum_{j=0}^J4^{-j}\sum_{i=1}^m Q_j^I(E_i)
     \le\sum_{j=0}^J4^{-j} Q_{4r}^I(t_j)\\
  &\le \tfrac43\big(32 M^I(r,h,H)+2^{-25006}/r^2\big).
 \end{split}
$$
Rearranging gives (12) since $48m-1>32m$. The summable weights permit a different failing height for each centre.

⟨1⟩2. Every finite list of distinct fixed points is separated as required at all sufficiently large $r$. Use (12) and then take arbitrarily long finite lists. **QED** by ⟨1⟩1–2. The sum in this argument is over disjoint *resolvent frequencies*. It does not impose additivity of simultaneously evolving energy packets in a restricted spatial region.
