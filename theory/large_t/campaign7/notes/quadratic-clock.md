# An inverse-square floor on quadratic time windows at every failing energy

29 December 2026. Working proof, unrefereed. This strengthens the clock in [the finite-time test](finite-time.md). The determinant argument is adapted from [Campaign 6 K2, Lemma 5](../../campaign6/proofs/K2.md). It is proved below since the simultaneous use of many spatial and energy scales is important. Other inputs are [REVIEW58 A1, me-spectral](../../REVIEW58.md), the deterministic current estimate of [Descent in height, step 4](local-plateau.md#proof-of-theorem-1) and the explicitly indicated steps of the finite-time proof. See the [audit notice](../../../../consolidation/audit/PENDING5.md).

## Statement

Take the infinite plane $K=-A_\phi+\operatorname{diag}q$, $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$, $U_v=e^{-ivK}$ and $B_r=\{x:|x|_\infty\le r\}$. For a Borel set $I$ use $P_I=\mathbf1_I(K)$ and
$$
 p^I(r,v)=\mathbb E\|\chi_{B_r^c}U_vP_I\delta_o\|^2,\qquad
 M^I(r,h,H)=\frac{1}{H}\int_h^{h+H}p^I(r,v)\,dv .
$$
The packet is unnormalised. Time is in hopping units. For $n\ge4$ let $p_n(E)$ be the probability that a unit vector on $B_{4n}$ solves $(K-E)f=0$ on $B_{4n-1}$ with core norm on $B_n$ greater than $1/(1024n)$.

**Theorem 1 (derived here).** For every integer $r\ge1$ put
$$
 \begin{gathered}
 P=2^{14},\qquad D=2^{16},\qquad s=2^{-P}r^{-2},\\
 L_j=2^{4104}\,192^jr,\qquad \ell=\lceil\log_2(2L_0)\rceil,\qquad
 a_j=4096(7/4)^j,\\
 J=\min\{j\ge0:a_j\ge90+\log_2 L_j+2\log_2\ell\},\\
 N=16\ell L_J,\qquad H_{\rm q}(r)=2^{P+1}r^2.
 \end{gathered}                                                     \tag{1}
$$
Suppose real numbers $E_1,\ldots,E_m$, $m\ge1$, are pairwise separated by more than $1/(2048L_0)$ and satisfy
$$
       [E_i-1/r,E_i+1/r]\subset I,\qquad p_N(E_i)\ge10^{-8}
                       \quad(1\le i\le m).
$$
Then for **every** $h\in\mathbb R$ and $H\ge H_{\rm q}(r)$,
$$
             M^I(r,h,H)> m\,2^{-D-7}/r^2.                          \tag{2}
$$
This includes $I=\mathbb R$ and, for one point, just its interval of radius $1/r$. The test size $N$ depends on $r$ alone. No full-mass assumption, nonzero marker at an individual cut, density of exceptional energies or choice of resolvent boundary branch enters this implication.

**Consequences.** [The three-window argument](windows.md#location-and-weight) supplies a fixed point in each interior failing the test at every size. Thus the bound applies unconditionally within those draft dependencies to each of their shrinking energy packets, and to the unfiltered launch. Under [the second-moment equivalence](second-moment.md), it applies to every energy failing local exponential dynamical localisation. Infinitely many such points would imply
$$
       \lim_{r\to\infty}\ \inf_{h\in\mathbb R,\,H\ge H_{\rm q}(r)}
                   r^2 M^{\mathbb R}(r,h,H)=\infty,                 \tag{3}
$$
by using arbitrarily long finite lists, each separated at all sufficiently large $r$. In particular a bounded subsequence at this clock would force a finite exceptional set. These deductions do not establish which case occurs.

**Scope.** The clock in (2) fits inside that of [K2 Theorem 8](../../campaign6/proofs/K2.md), since $16385\log2<12000$ by $\log2<7/10$ (sum the exponential series through degree three). The new height removes the logarithm of $r$. Its numerical constant is much worse, so the earlier lower bound can be preferable. [CHANNEL Theorem 21](../proofs/CHANNEL.md#8-a-compact-time-test-at-one-energy) had obtained both exponents given a positive imaginary branch at a single energy or suitable annular mass. Neither hypothesis is needed here. There is no assertion of a pointwise lower rate at every time or of a matching upper bound. In particular (2) does not identify a dynamical exponent.

## Proof of Theorem 1

### 1. What a short observation controls

⟨1⟩1. **Compact time integrals.** Write $b_j=2^{-a_j}$ for $j<J$, $b_J=2^{-90}/(L_J\ell^2)$ and $t_j=b_j/L_j$. We use (3) and step 1 of [the finite-time proof](finite-time.md#proof-of-theorem-1), in particular $J\ge1$, $b_{j-1}^{7/4}\le b_j<b_{j-1}$ and $\ell^2 2^{-4J}\le2^{24}$. For a real frequency $u$ and $t=t_j$ put $H_u=K-u$, $G_t=(H_u+it)^{-1}$ and
$$
 \begin{aligned}
 F&=s\int_0^{1/s} e^{iv(H_u+it)}\,dv,\\
 B&=-it\int_0^{1/s}(1-sv)e^{iv(H_u+it)}\,dv,\qquad F_I=FP_I,\quad A=1-F_I .
 \end{aligned}                                                      \tag{4}
$$
These are bounded spectral multipliers. The integrals are strong integrals and both $F,B$ are contractions. For all unit vectors $v_0$ the vector $f=tG_tP_Iv_0$ satisfies
$$
             \|f\|\le1,\qquad Af=BP_Iv_0 .                           \tag{5}
$$
Indeed $B=t(1-F)G_t$ by scalar integration by parts. Here $F_I f=Ff$ since $P_I f=f$. The right side in (5) uses only times up to $1/s$. One must still control the inverse of $A$ when $t$ is much smaller than $s$.

⟨2⟩1. For a centre $E$ define $W_j(E)=[E-1/(4096 L_j),E+1/(4096 L_j)]$ and
$$
 \begin{aligned}
 T_j(u)&=\frac{\mathbb E\|\chi_{B_{4r}^c} F P_I\delta_o\|^2}{2\pi s}
         +\frac{\mathbb E\|\chi_{B_{4r}^c} B P_I\delta_o\|^2}{2\pi t_j},\\
 Z_j(E)&=\int_{W_j(E)} T_j(u)\,du.
 \end{aligned}
$$
For $H\ge2/s$ and every $h$ one has
$$
                  \int_{\mathbb R}T_j(u)\,du\le64 M^I(r,h,H).
                                                                    \tag{6}
$$
Indeed the product expansion of [the finite-time proof, steps 2.1–2.2](finite-time.md#proof-of-theorem-1) gives evenness and $p^I(4r,v)\le32 M^I(r,h,H)$ for $0\le v\le H/2$. By vector Plancherel in $u$ the two integrals on the left are integrals of $p^I(4r,-v)$ over $0\le v\le1/s$ with weights $s e^{-2t_jv}$ and $t_j(1-sv)^2e^{-2t_jv}$. The integrals of the weights are at most one and $1/2$. Tonelli applies to the squares, and the time factors are integrable bounded functions with compact support.

⟨2⟩2. We will prove the finite implication
$$
 \left.
 \begin{array}{c}
 [E-1/r,E+1/r]\subset I\\
 Z_j(E)\le2^{-D}4^j/r^2\quad(0\le j\le J)
 \end{array}
 \right\}\qquad\Longrightarrow\qquad p_N(E)<10^{-8}.                \tag{7}
$$
For now fix $E$ satisfying its premises. At each stage choose $u$ independently of the field and uniformly in $W_j(E)$. Probability for this product will be called product probability. No common choice of $u$ at different stages is required.

⟨1⟩2. **Off-diagonal errors in (5).** For all $0\le j\le J$,
$$
 s/t_j\le 2^{18j},\qquad
 \|A^{-1}\|\le 2^{2+18j}.                                      \tag{8}
$$

⟨2⟩1. If $a_j\le\log_2 r$, then $s/t_j\le2^{-P+4104}192^j$, since $b_j\ge2^{-a_j}$. Otherwise $\ell\le a_j+4106\le2^{14+j}$ and $b_j\ge2^{-90}/(L_j\ell^2)$ by the stopping rule. Hence $s/t_j\le2^{-P+90+8208+28+18j}$. Both suffice. Also $\|F_I\|\le\|F\|\le\int_0^1e^{-tv/s}\,dv$ so $1-\|F\|\ge\frac14\min(1,t/s)$ by integrating $1-e^{-x}\ge x/2$ on $0\le x\le1$ and monotonicity. This gives (8).

⟨2⟩2. Put
$$
                    \delta_j=2^{-24000+30j}\sqrt{b_j}.
$$
With product failure probability at most $2^{-300-8j}$ the following hold simultaneously. For any two site sets at mutual distance greater than $4r$, **at least one** contained in $B_{10L_j}$, the block between them of either $F_I$ or $BP_I$ has norm at most $\delta_j$, in either orientation.

⟨3⟩1. For $FP_I,BP_I$ sum the squared absolute entries with displacement greater than $4r$ in all rows and all columns indexed by $B_{10L_j}$. The expectation of this sum over field and frequency is at most
$$
 \begin{split}
 2(21L_j)^2\,2048 L_j\,2\pi(s+t_j) Z_j(E)
 &\le2^{34-D}4^j (s+t_j)L_j^3/r^2\\
 &\le2^{8243-D+36j}\,b_j .
 \end{split}
$$
Use magnetic covariance to exchange expected rows and columns after summation over displacements. The second inequality follows from (8), $t_j L_j=b_j$ and $L_j/r\le2^{4104+8j}$. By Markov the probability of exceeding $(\delta_j/2)^2$ is at most $2^{8245-D+48000-24j}<2^{-300-8j}$. This gives the block bounds with room to spare by Hilbert–Schmidt domination, even if the second set is unbounded.

⟨3⟩2. Using $F_I$ in (5) avoids estimating the propagation of $F$ outside the launch set. This is valid in every commutator below, where $A=1-F_I$ is applied to general vectors, because outside $I$ the multiplier of $A$ equals one and satisfies the lower estimate in (14). We return to the whole inverse in step 6.

### 2. Simultaneous tests of the spectral mass

⟨1⟩3. **A trace bound at a fixed frequency.** For $\eta>0$ put $R_\eta=\eta^2(H_u^2+\eta^2)^{-1}$. For every fixed finite site set $S$, real $u$ and $l>0$,
$$
 \mathbb E\exp(l\,\operatorname{Tr}\chi_S R_\eta\chi_S)
       \le\exp\big(\pi W\eta\,|S|(e^l-1)\big),\qquad
 W=5/\sqrt{2\pi}<2.                                               \tag{9}
$$
This estimate uses the original disorder, without conditioning on any successful propagation or any choice of a set from the sample.

⟨2⟩1. A principal minor on a fixed set of $k$ sites has expectation at most $(\pi W\eta)^k$. To see this, condition on all variables off those sites. The compression of $(K-u-i\eta)^{-1}$ there is $(V-Z)^{-1}$ where $V$ contains the independent site energies and $Y=\Im Z\ge\eta\,1$ is fixed. This is the Schur formula for the open complement, whose diagonal domain is unchanged by bounded hopping. Its resolvent has nonnegative imaginary part. The determinant of the imaginary part of the compressed inverse is $\det Y/|\det(V-Z)|^2$ by subtraction of the adjoint. Since $R_\eta=\eta\,\Im(K-u-i\eta)^{-1}$, the minor is $\eta^k$ times that determinant.

⟨2⟩2. The Lebesgue integral of the determinant in step 3.1 over the $k$ real variables is at most $\pi^k$. For one variable it is the elementary Cauchy integral. For the last variable take the scalar Schur complement $v_k-\zeta$, with $V'-Z'$ denoting the upper left $(k-1)$-square block of $V-Z$. For the column $w=(w',1)$ annihilating the first $k-1$ rows, $\Im\zeta=w^*Yw\ge\det Y/\det(\Im Z')$ by minimising the positive form with last entry one. Integrating out $v_k$ and using determinant factorisation leaves at most $\pi\det(\Im Z')/|\det(V'-Z')|^2$. Induct and use Tonelli. The independent densities cost at most $W^k$, as asserted.

⟨2⟩3. Each eigenvalue $z$ of the compression of $R_\eta$ lies in $[0,1]$, so $e^{lz}\le1+z(e^l-1)$. Multiply and expand the resulting determinant in principal minors. The expectation is at most $(1+\pi W\eta(e^l-1))^{|S|}$. This proves (9).

⟨1⟩4. **Boxes and the recursive test.** Put $B_*=2^{14}$, $n_i=8r B_*^i$ for $i\ge0$. At a fixed real $u$ assign to each box with centre $z$ and level $i$ the support $\Lambda_i(z)=z+B_{4n_i}$ and the parameters
$$
 \begin{array}{c|ccc}
 &d_i&\eta_i&\tau_i\\ \hline
 i=0&0&8s&1/32\\
 i\ge1&10\cdot4^{i-1}&s\,2^{-d_i}&1/4 .
 \end{array}                                                       \tag{10}
$$
Call the box resonant if $\operatorname{Tr}\chi_{\Lambda_i(z)}R_{\eta_i}\chi_{\Lambda_i(z)}>\tau_i$. At level zero it is bad precisely if resonant. At level $i\ge1$ it is bad if resonant **or** if it contains four bad level $i-1$ boxes with mutually disjoint supports, the supports contained in $\Lambda_i(z)$ and centres on $z+n_{i-1}\mathbb Z^2$. All other boxes are good. These events are Borel since the positive-height entries are measurable by open exhaustion and every test uses finitely many of them. They need not be local in the disorder.

⟨2⟩1. For any deterministic list of $v$ disjoint supports at the same level $i$, the probability they are all resonant is at most
$$
                          2^{-480\cdot2^{\lceil i/2\rceil} v}.                     \tag{11}
$$
Indeed their trace tests add on their union, of size at most $v\,2^{13+28i}r^2$, by $(8n_i+1)^2\le81 n_i^2$. In (9) take $l=(P+d_i-64-28i)\log 2$, which is positive. Since $\eta_i\le8s\,2^{-d_i}$, the positive exponent in (9) is bounded by $v\,2^{19-64}<v\log 2$. Markov gives (11) since
$$
     (P+d_i-64-28i)\tau_i-1\ge480\cdot2^{\lceil i/2\rceil}.
$$
For $i=0$ the left side is $509$. For $1\le i\le6$ it is at least $(16384-64-168)/4-1=4037$, above $3840$. For $i=7$ use $d_7=40960$. Thereafter $d_i/4$ alone dominates $480\cdot2^{\lceil i/2\rceil}+1$ by successive ratios. The linear subtraction $28i$ for very large $i$ is covered as follows. Already at $i=7$, $d_i/4-7i-1>480\cdot2^{\lceil i/2\rceil}$, and the left side more than doubles at each subsequent step.

⟨2⟩2. For every fixed level $k$ box and every fixed frequency,
$$
         \Pr(\text{box is bad})\le2^{-16\cdot 2^{\lfloor k/3\rfloor}} .
                                                                    \tag{12}
$$
Begin at a bad box. If it is resonant, terminate there. If it is nonresonant, choose four witnessing bad children and repeat this rule on each. All leaves are resonances. This is a finite tree with either four children or none at each vertex. Write $v_i$ for the leaf count at level $i$, at depth $d=k-i$. Splitting weight equally at each branch gives $\sum_{i=0}^k 4^{-(k-i)}v_i=1$. Since $\sum_{i=0}^k2^{-\lceil i/2\rceil}<3$, some $i$ has $v_i\ge4^d/(3\cdot2^{\lceil i/2\rceil})$. The selected leaves at this one depth have disjoint supports by containment and disjointness of siblings.

⟨3⟩1. For this depth it suffices to enumerate prefixes through depth $d$, marking which vertices there are leaves. In a full ordered tree there are at most $2\cdot4^d$ potential vertices through this depth. Each child has at most $(8B_*+1)^2<2^{36}$ possible relative centres. One binary flag per vertex indicating termination suffices, since absent vertices below a terminal vertex need no data. Thus at most $2^{74\cdot4^d}$ prefixes are needed. Ignore all conditions except resonance of the marked leaves at that depth, retaining only geometrically valid prefixes with enough marked leaves.

⟨3⟩2. For each prefix the negative binary exponent from (11) is at least both $160\cdot4^d$ and $480\cdot2^{\lceil i/2\rceil}$, since $v_i\ge1$. Weight these bounds by $2/3$ and $1/3$. After counting, the probability for this depth is at most $2^{-32\cdot4^d-160\cdot2^{\lceil i/2\rceil}}$. Either $d\ge k/6$ or $i>5k/6$. Hence at least one of $4^d,2^{\lceil i/2\rceil}$ is at least $2^{\lfloor k/3\rfloor}$. Sum over $k+1$ choices using $\log_2(k+1)\le16\cdot2^{\lfloor k/3\rfloor}$ to get (12). In particular no joint independence, nor a joint determinant estimate at several heights, was used.

### 3. Propagation through the good boxes

⟨1⟩5. **The deterministic estimate.** At stage $j$ work on the event of step 2.2 at its frequency $u$. In (5) let $v_0$ be supported on a set $Y$. For every good level $i$ box with support $\Lambda_i(z)$ contained in $B_{10L_j}$ and at distance greater than $4r$ from $Y$,
$$
 \|\chi_{z+B_{n_i}} f\|\le q_i\|\chi_{\Lambda_i(z)} f\|+e_i\delta_j,
 \qquad
 q_0=3/16,\quad q_i=2^{-6\cdot4^i}\ (i\ge1),\qquad e_i=2^{2+(30+18j)i}.                     \tag{13}
$$
This holds for all unit sources simultaneously. The meaning of the two terms is important. We use a strong inverse estimate on a nonresonant support to pay for the multiplicative term. The possibly much smaller inverse bound in (8) pays for the additive error.

⟨2⟩1. Two scalar bounds suffice. For real $\xi$ let $F(\xi)$ be the multiplier in (4) at $H_u=\xi$. Then
$$
 |F(\xi)|^2\le(17/16)(8s)^2/(\xi^2+(8s)^2),\qquad
 |1-F(\xi)|\ge 2^{-10}\min(1,\xi^2/s^2).                           \tag{14}
$$
For the first use $\min(1,2s/|\xi|)$ on $|F|$ and split at $2s$. For the second, when $|\xi|\ge4s$ use $|F|\le1/2$. Otherwise take the real part of $1-F$, integrating $1-e^{-tv/s}\cos(\xi v/s)$ over $0\le v\le1$. The integrand is nonnegative, and on $[0,1/4]$ it is at least $(\xi v/s)^2/4$ since $|\xi v/s|\le1$. The integral there is at least $(\xi/s)^2/768$. This proves (14). Both inequalities remain true for the multiplier of $F_I$ since it is either that of $F$ or zero.

⟨2⟩2. At level zero put $\Lambda=\Lambda_0(z)$. By (14) and nonresonance,
$$
 \|\chi_\Lambda F_I\|^2
   \le (17/16)\operatorname{Tr}\chi_\Lambda R_{8s}\chi_\Lambda
   \le 17/512\le(3/16)^2.
$$
Restrict $f=F_I f+BP_Iv_0$ to the core. The part from outside $\Lambda$ and the source term each cost at most $\delta_j$ by step 2.2 since $3n_0>4r$. The part inside $\Lambda$ gives $q_0\|\chi_\Lambda f\|$. This proves the base.

⟨2⟩3. At any good level $i\ge1$ put $\Lambda=\Lambda_i(z)$. For every vector $g$ supported on $\Lambda$,
$$
                \|g\|\le \min(2^{11+2d_i},2^{2+18j})\,\|A g\| .    \tag{15}
$$
In fact the spectral projection for $|H_u|\le\eta_i$ is at most $2R_{\eta_i}$, and the compression of this upper bound has norm at most twice the trace threshold, namely $1/2$. Hence at least half the squared norm is at $|H_u|>\eta_i$. Apply (14) and the spectral theorem there. The second bound in the minimum follows from (8). This argument uses a projection of the plane Hamiltonian even for a finitely supported $g$.

⟨2⟩4. Assume (13) at level $i-1$, put $n=n_{i-1}$, $n_i=16384n$, and work relative to the centre $z$. In the grid $z+n\mathbb Z^2$ take four families of centres at sup radii between $(a-4096)n$ and $(a+4096)n$ for
$$
                          a=23000,\ 35000,\ 47000,\ 59000 .
$$
Their level $i-1$ supports fit in $\Lambda$ since $59000+4096+4<65536$. Supports in distinct families are disjoint by $12000>2(4096+4)$. If every family contained a bad box there would be four disjoint bad children. Thus one family has only good boxes. Fix its $a$. The surface of radius $an$ lies beyond the parent core since $23000-4096>16384$.

⟨3⟩1. Let $S=z+B_{an}$ and $\mathcal R=\{x:\big||x-z|_\infty-an\big|\le4r\}$. At any centre $z'$ in the family, write $m_{z'}=\|\chi_{z'+B_n} f\|$. The norm on $z'+B_{4n}$ is bounded by five times the largest $m_{z''}$ at grid centres within $4n$, using the 25 squares of radius $n$ centred at the two-coordinate offsets $-4n,-2n,0,2n,4n$. Apply (13) at $z'$. The bound for $m_{z'}$ is $5q_{i-1}$ times that maximum plus $e_{i-1}\delta_j$. Start at all grid centres within $2n$ in radius of $an$. Their cores cover $\mathcal R$ since $4r\le n/2$. Iterate 1000 times. All centres up to the last step stay in the family because $2+4\cdot1000<4096$. Bound the terminal norms by $\|\chi_\Lambda f\|$ and sum the geometric errors using $5q_{i-1}\le15/16$. There are at most $2^{36}$ starting centres. Summing squares and taking the square root gives
$$
 \|\chi_{\mathcal R} f\|\le
  2^{18}\big((5q_{i-1})^{1000}\|\chi_\Lambda f\|+16e_{i-1}\delta_j\big).
                                                                    \tag{16}
$$

⟨3⟩2. By (5),
$$
       \|A\chi_S f\|\le 3\delta_j+2\|\chi_{\mathcal R}f\| .
$$
Indeed the restricted source costs $\delta_j$. The two terms in $[F_I,\chi_S]$ are the blocks between $S$ and its complement with opposite signs. On inputs in $\mathcal R$ each has norm at most one. For the other inputs the distance to the opposite side exceeds $4r$, so each costs at most $\delta_j$ by step 2.2, including the block with outputs outside the entire large observation region. This is why the estimate was required in both orientations.

⟨3⟩3. Apply (15) to $\chi_S f$ and insert (16). For the coefficient of $\|\chi_\Lambda f\|$ use
$$
 2^{11+2d_i+19}(5q_{i-1})^{1000}\le q_i .
$$
For $i=1$, $(15/16)^{11}<1/2$ gives the bound $2^{50-90}<2^{-24}$. For $i\ge2$ use $5q_{i-1}\le2^{-3\cdot4^{i-1}}$ and $30+(20-3000)4^{i-1}\le-6\cdot4^i$. For the error use $2^{2+18j}(3+2^{23}e_{i-1})\le e_i$. Since $S$ contains the parent core this proves (13). **QED for the induction** by steps 5.1–5.4.

⟨1⟩6. **Simultaneous inverse blocks.** Put $k=40+\lfloor j/2\rfloor$. Require all level $k$ boxes with centres in $n_k\mathbb Z^2\cap B_{9L_j}$ to be good. For use below take $X,Y\subset B_{8L_j}$ at separation greater than $L_0$ when $j=0$ and greater than $L_{j-1}/16$ when $j\ge1$. With product failure probability at most $2^{-299-8j}$ one has simultaneously
$$
 \|\chi_X G_{\pm t_j}(u)\chi_Y\|\le
 \begin{cases}
 b_0 L_0 & j=0,\\
 M_j b_j^{-1/2} L_{j-1},\qquad M_j=b_{j-1}^{-1/256} & j\ge1 .
 \end{cases}                                                       \tag{17}
$$

⟨2⟩1. In fact $n_k\le 2^{563+7j}r$ and $L_j\ge2^{4104+7j}r$. Thus the level $k$ boxes with cores meeting $X$ belong to the chosen grid, their supports lie in $B_{10L_j}$ and remain at distance greater than $4r$ from $Y$. For the last point subtract at most $5n_k$ from the given separation, using $L_{j-1}/16=L_j/(192\cdot16)>2^{-12}L_j$ when $j\ge1$. There are at most $(18L_j/n_k+1)^2\le2^{8220+16j}$ centres. By (12) the probability of any bad box at each fixed $u$ is at most $2^{-300-8j}$ since
$$
      16\cdot 2^{\lfloor k/3\rfloor}
           \ge 2^{17+\lfloor j/6\rfloor}>8520+24j.
$$
This follows by grouping $j$ in blocks of six. Integrate in $u$ and intersect with the event of step 2.2 by a union bound.

⟨2⟩2. The cores cover $X$. Use (13) on each with $\|f\|\le1$, sum squares and take the supremum over unit sources on $Y$. The complementary spectral packet costs at most $2t_jr$ by the distance to the complement of $I$. Thus
$$
   \|\chi_X t_j G_{t_j}\chi_Y\|
       \le 2t_j r+2^{4110+8j}(q_k+e_k\delta_j).                    \tag{18}
$$
This works for the opposite sign by interchanging $X,Y$ and taking the adjoint, using commutation with $P_I$.

⟨2⟩3. At $j=0$ the first term is $2^{-8199}$, and the other two are each at most $2^{-8200}$ by $k=40$ and (13). Thus (18) is at most $b_0^2$. At $j\ge1$ the first term and the $q_k$ term are each at most $2^{-12}\sqrt{b_j}$. For the latter use
$$
 6\cdot4^k\ge3\cdot2^{80+j}>
                  4122+8j+2048(7/4)^j,\qquad b_j\ge2^{-a_j}.
$$
The binary logarithm of the error term divided by $\sqrt{b_j}$ is at most
$$
 4110+8j+2+(30+18j)(40+j/2)-24000+30j
         =9j^2+773j-18688
         \le16(7/4)^{j-1}-12 .
$$
For $1\le j\le16$ the polynomial is below $-12$. For $j\ge16$, $16(7/4)^{j-1}$ dominates $9j^2+773j$ by the comparison at $16$ and the successive ratio bounded by $(17/16)^2$ for the polynomial. Since $16(7/4)^{j-1}=\log_2 M_j$, (18) is at most $3\cdot2^{-12}M_j\sqrt{b_j}\le M_j\sqrt{b_j}/192$. Divide by $t_j$ to get (17).


### 4. Return to the fixed energy

⟨1⟩7. **Iteration of the local current.** Use the local event (7) of [the finite-time proof, step 4](finite-time.md#proof-of-theorem-1) at $k'=1,4$ and the present $L_j,b_j,t_j$. Here $k'$ indexes annuli, independently of the level $k$ used in step 6 above. We claim the same failure probabilities $\epsilon_j=2^{-120-4j}$ there at the fixed $E$. We give the changes and all uses of (17) explicitly.

⟨2⟩1. That event compares the absolute current across the cutoff on an annulus about $z+B_{k'L_j}$ to $2^{11}(b_j/L_j)$ times the two annular norms. It is required for **all** pairs of homogeneous solutions on the strict interior, with two independently chosen imaginary offsets in $[-t_j,t_j]$. It is measurable on the annulus alone. At any fixed frequency the two events about the same centre use disjoint sites and are independent. In contrast the good-box events in steps 4–6 need not be independent. The implication from the inverse block bound at separation greater than $L_j$ on $z+B_{7L_j}$ is exactly [the deterministic current estimate](local-plateau.md#proof-of-theorem-1) used in that proof. Gaussian shift in either direction between $E$ and $u\in W_j(E)$ for a current event at stage $i\le j$ bounds its new failure probability by two times the old one to power $7/8$, as proved there in step 4.1. In the direction back to $E$ use concavity before the power. Consequently (17) at $j=0$ gives a failure probability at $E$ at most $2(2^{-299})^{7/8}<\epsilon_0$. Translate by magnetic covariance.

⟨2⟩2. Suppose the claim holds at $j-1$. Put $L=L_{j-1}$, $L'=L_j$, $b=b_{j-1}$ and $b'=b_j$. At $u\in W_j(E)$ require a successful previous current event at one of the two annuli at each $z\in L\mathbb Z^2\cap B_{9L'}$. As in step 4.2 of the finite-time proof the product failure probability is at most $2^{26}\epsilon_{j-1}^{7/4}$, using independence only at fixed $u$. Intersect with (17). The sum of the failure bounds is at most
$$
             2^{26}\epsilon_{j-1}^{7/4}+2^{-299-8j}
                      \le2^{-176-7j}.
$$

⟨2⟩3. To verify the next inverse estimate, take $X,Y\subset B_{7L'}$ at separation greater than $L'$. As in step 4.3 of the finite-time proof put $X_i=X^{+8iL}$, $0\le i\le23$, let $\sigma=\pm t_j$ and take $f'=G_\sigma v$ with $v$ a unit source in $Y$. The current argument there uses (17) first between $z+B_L$ and a successful annulus $A$ around $z$, at separation at least $L/8$. The second use is between $X_{23}$ and $Y$, at separation greater than $8L$. Both separations exceed $L/16$. The tested annuli and expanded sets are all in $B_{8L'}$ as required by (17), since the centres actually used in the cover lie within $L$ of $X_i$ and $23\cdot8L<L'$.

⟨3⟩1. For clarity, at each grid centre within $L$ of $X_i$ the current identity with $w=G_{-\sigma}v'$ and any unit $v'$ on $z+B_L$ reads
$$
 |\langle v',f'\rangle|=|\langle w,[K,\psi]f'\rangle|
       \le 2^{11}(b/L)\|\chi_A w\|\,\|\chi_A f'\|.
$$
The sources are off the annulus, $\psi v'=v'$, $\psi v=0$, and $|\sigma|\le t_{j-1}$. The first use of (17) gives $\|\chi_A w\|\le M_j(b')^{-1/2}L$. Taking a supremum and summing squares on the grid with multiplicity at most $15^2$ for the larger boxes gives
$$
 \|\chi_{X_i} f'\|\le 2^{18}M_j b^{1/8}\|\chi_{X_{i+1}} f'\|
                         \qquad(0\le i<23),
$$
since $b'\ge b^{7/4}$. The second use of (17) then gives
$$
 \|\chi_X f'\|\le (2^{18}M_j b^{1/8})^{23}M_j(b')^{-1/2}L
 \le b'L\,2^{414} M_j^{24}b^{1/4}
 = b'L\,2^{414} b^{5/32}\le b'L' .
$$
Here $1/4-24/256=5/32$ and $(5/32)4096=640>414$. This is where the error allowance of step 6 is used.

⟨2⟩4. Thus the sufficient inverse bound for the stage $j$ current events holds with product failure probability at most $2^{-176-7j}$. Transfer back to the fixed energy and use $2(2^{-176-7j})^{7/8}<\epsilon_j$. This closes the induction.

⟨1⟩8. **Finite real square.** The conclusion of step 7 is exactly (9) of [the finite-time proof](finite-time.md#proof-of-theorem-1) with its same stopping rule. Step 5 there now applies without alteration. Namely on a grid through $B_{3N}$ demand the final $k'=1$ event and the open real inverse bound $2^{54}\ell^2 L_J^2$. The total failure probability is at most $2^{14}(2^{-120+24}+324\cdot2^{-54})<10^{-8}$. The annular current against this inverse gives the factor $2^{-25}$ from each $4L_J$ square to its core. After $\ell$ enlargements by $5L_J$ and summing squares with multiplicity at most $9^2$, the core norm of every unit trial is at most $2^{-21\ell}<1/(1024N)$. This proves (7).

⟨1⟩9. **Add the frequency costs.** For each of the $m$ centres at least one test in (7) must fail. At fixed $j$ their $W_j(E_i)$ are disjoint by the separation assumption. Since $I$ is the same for all centres, $T_j$ is likewise common. By (6),
$$
       m\,2^{-D}/r^2
       <\sum_{j=0}^J4^{-j}\sum_{i=1}^m Z_j(E_i)
       \le\tfrac43\cdot64 M^I(r,h,H).
$$
This yields (2) since $256/3<128$. It uses additivity of integrals over frequency, with no assumption that spatially truncated packets at different spectral energies are orthogonal.

⟨1⟩10. **QED** by ⟨1⟩1–9. The extra room in the off-diagonal estimates at the later stages permits control of the inverse at heights below $s$. This is why the length in (2) uses $1/s$, even though some of the intermediate inverse heights in the proof can be much smaller.


## Time quantiles at the same power of the radius

**Corollary 2.** Let $0<\beta\le1$, $b=4\lceil2/\beta\rceil$ and $R=2br$. Suppose the hypotheses on the $m$ centres in Theorem 1 hold at radius **$R$**, with its corresponding test size $N(R)$. For every interval $J'$ of length $H\ge H_{\rm q}(R)$,
$$
 \left|\left\{v\in J':p^I(r,v)\le
              \frac{m\,2^{-D-7}}{36b^4r^2}\right\}\right|<\beta H.
                                                                    \tag{19}
$$
This is a quantile for the time variable of the **disorder mean**. It does not assert a similar probability for an individual sample. In particular with one persistent failure, one can take $I=[E-1/R,E+1/R]$.

⟨1⟩1. We give the difference argument from [K2 Lemma 10](../../campaign6/proofs/K2.md) for this packet. If the set $A'$ on the left has measure at least $\beta H$, every $w\in[0,H]$ is a sum of at most $b$ signed elements of $A'$ with equal numbers of plus and minus signs. Indeed start at $s_1=0$ and choose a maximal family of translates $s_i+A'$, $s_i\in[0,w]$, pairwise disjoint up to measure zero. There are at most $2/\beta$ of them since they lie in an interval of length $2H$. The sets of $s\in[0,w]$ for which $s+A'$ has positive overlap with $s_i+A'$ cover the interval. These sets are relatively open by translation continuity of the integrable indicator in $L^1$, obtained by approximation by step functions with bounded support. Connectedness gives a simple chain of intersections from the first set to one containing $w$. Consecutive centres differ by a sum of two elements of $A'-A'$ and the last displacement by one. This uses at most $b$ signed terms, with padding by zero differences if necessary.

⟨1⟩2. Write $w=u_1+\cdots+u_b$ in this form and put $V_i=U_{u_i}P_I$. Each factor is a contraction and their product in time order is $U_w P_I$. Let $C$ be a square of side $br$ sites, $C_i=C^{+ir}$. Compare the product with the product restricted to $C_i$ after each step on inputs in $C$. Its output vanishes off $C_b$. Telescoping at the first missed restriction and applying Hilbert–Schmidt Cauchy–Schwarz bounds the sum of squared entries from $C$ to the complement of $C_b$ by
$$
          b\sum_{i=1}^b\|\chi_{C_i^c}V_i\chi_{C_{i-1}}\|_{\rm HS}^2 .
$$
Displacements greater than $2br$ from $C$ end outside $C_b$. Each summand on the right includes only displacements greater than $r$. Take expectations and divide by $|C|$. By covariance, evenness and $|C_b|=9|C|$,
$$
          p^I(R,w)\le9b^2\sup_{v\in A'}p^I(r,v)
                     \le m\,2^{-D-7}/R^2.
$$
This holds for every $w\in[0,H]$. Averaging contradicts (2). **QED** by ⟨1⟩1–2.

## A finite observable with a gap at zero

**Corollary 3.** In (4) and step 1.1 take $I=\mathbb R$. At fixed $E$ form
$$
        Z(r,E)=\sum_{j=0}^J4^{-j}Z_j(E).
$$
Use the same expression with the open square $B_d$ in place of the plane for $Z^{\rm box}(r,E)$, extending its output by zero, with
$$
            d=64/s=2^{P+6}r^2 .
$$
This uses only one finite Gaussian field distribution, times through $1/s$, the windows $W_j(E)$ and distances beyond $4r$. Then
$$
 \begin{split}
 \big|\sqrt{Z(r,E)}-\sqrt{Z^{\rm box}(r,E)}\big|&\le 2^{1-d},\\
 r^2 Z^{\rm box}(r,E)\le2^{-D-2}
            &\quad\Longrightarrow\quad p_{N(r)}(E)<10^{-8}.
 \end{split}                                              \tag{20}
$$
If $E$ is regular in the sense of exponential decay of expected spectral total variation on a neighbourhood, then $r^2 Z^{\rm box}(r,E)\to0$. With [HALL Theorem 6](../proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates), this gives both directions of the test. Either the scaled finite observable tends to zero, or it exceeds the fixed threshold at **every** $r$. The constants render direct evaluation impractical.

⟨1⟩1. **Finite comparison.** Couple the fields by restriction. At $|v|\le1/s$ the difference of the root columns of the two unitary groups has norm at most
$$
          2\sum_{n>d}\frac{(4|v|)^n}{n!}\le 2^{-d}.
$$
Indeed expand in hopping in the interaction picture of the diagonal potential. The diagonal propagators are unitary and diagonal, each hopping factor has norm at most four, and the time simplices have volume $|v|^n/n!$. Iterated Duhamel gives a remainder bounded by the next simplex bound with a final unitary factor and hence tending to zero. The first $d$ terms and the term of order zero coincide since a path starting at zero cannot leave the box in $d$ hops. For $n>d$ use $n!\ge(n/e)^n$ by integrating $\log x$ and $4e|v|/n\le3/16<1/4$. The geometric sum suffices.

⟨2⟩1. Apply Plancherel as in step 1.1 of Theorem 1 to the *difference*, enlarging the frequency intervals to the whole line in the squared norm. The sum of the time weights there has integral at most $3/2$. Multiply by $\sum_{j=0}^J4^{-j}\le4/3$ and take square roots. The reverse triangle inequality gives the first line of (20). Since $2^{1-d}\le2^{-D/2-1}/r$, the second premise implies $Z(r,E)\le2^{-D}/r^2$. Positivity gives all the tests in (7).

⟨1⟩2. **Decay on the regular set.** Let $V$ be a bounded open interval about $E$ on which $\mathbb E|\omega_{xy}|(V)\le C e^{-w|x-y|_1}$. Decompose the plane integrals using $P_V$ and $1-P_V$, applying the triangle inequality to the square roots. On $V$ both multipliers have modulus at most one. Since the entry variations are bounded by one, the outer squared norms in expectation on this part are at most $C(1+4/w)^2 e^{-w(4r+1)/2}$. The factors $s^{-1}$ and $t_j^{-1}$ are bounded by $2^P r^2+2^{8298}r^2\ell^{21}$ by [finite-time (3)](finite-time.md#proof-of-theorem-1). The intervals have lengths at most one and the weights are summable. This part is $o(r^{-2})$.

⟨2⟩1. Write $a=\operatorname{dist}(E,\mathbb R\setminus V)>0$. For large $r$ the distance to the complementary energies is at least $a/2$ uniformly for every $u\in W_j(E)$. There $|F|\le4s/a$, so its squared contribution to $Z$ is $O(s/L_0)=O(r^{-3})$ by the interval lengths. For $B=t_j(1-F)G_{t_j}$ on that complement the term $t_jFG_{t_j}$ has norm at most $8t_js/a^2$. Its squared contribution is $O(t_0s^2/L_0)=o(r^{-2})$.

⟨2⟩2. Finally $G_{t_j}(1-P_V)$ converges uniformly in those $j,u$ in operator norm to the bounded multiplier $\mathbf1_{\mathbb R\setminus V}(x)/(x-E)$ of $K$. Indeed the difference of the scalar multipliers is at most $2(|u-E|+t_j)/a^2\to0$. The fixed limiting column has mean squared norm off $B_{4r}$ tending to zero by dominated convergence. Thus for $t_jG_{t_j}(1-P_V)$ the squared contribution after the weight $1/(2\pi t_j)$ and frequency integration is $o(t_0/L_0)=o(r^{-2})$, since the uniform error is common to all $j$ and $\sum 4^{-j}\le4/3$. This proves the claimed limit for $Z$, then for $Z^{\rm box}$ by (20).

⟨1⟩3. **QED** by ⟨1⟩1–2 and HALL Theorem 6 for the implication from a pass to regularity. At a fixed energy the same dichotomy holds for $r^2 M^{I_r}(r,h_r,H_r)$ with $I_r=[E-1/r,E+1/r]$, arbitrary starts $h_r$ and any $H_r\ge H_{\rm q}(r)$. On a regular neighbourhood its uniform decay follows from the same entry-variation bound once $I_r\subset V$. At an exceptional point use (2) with $m=1$ and threshold $2^{-D-7}$ instead. This last assertion concerns real times on the plane.

## Consequence for the Euclidean second moment

**Corollary 4.** Write $m_2(v)=\sum_x |x|_2^2\mathbb E|(U_v)_{xo}|^2$. Suppose there are $m\ge1$ distinct energies at which $p_n(E)\ge10^{-8}$ for every $n\ge10^6$. Fix $0<\alpha\le1$, set $b=4\lceil4/\alpha\rceil$ and let $\Delta$ be the minimum separation of the energies, infinite if there is just one. Put
$$
     r_0=\max(1,\lceil1/\Delta\rceil),\qquad
     R_H=\left\lfloor\frac{\sqrt{H/2^{P+1}}}{2b}\right\rfloor .
$$
Whenever $R_H\ge r_0$, every real interval $J'$ of length $H$ satisfies
$$
 \left|\left\{v\in J':m_2(v)
   <\frac{m\,2^{-D-7}}{36b^4}\log\frac{R_H+1}{r_0}\right\}\right|
               <\alpha H .                                         \tag{21}
$$
In particular a single persistent failure forces at least logarithmic growth outside any specified fraction of any sufficiently long interval. If there are infinitely many, for every $A>0$ the fraction of times with $m_2(v)<A\log H$ tends to zero uniformly in the start of the interval. The unfiltered logarithmic conclusion for a single point should be read alongside [REVIEW58 A14, mt-times](../../REVIEW58.md), which already supplies a quantitative exceptional set using a gap law. The additional information here is the dependence on the number of points. This does not control every individual time. The probability law in the definition of $m_2$ is already averaged over disorder.

⟨1⟩1. Apply (19) with $\beta=\alpha/2$ and $I=\mathbb R$ for each integer $r_0\le r\le R_H$. The chosen separations suffice at $R=2br$ by (1), and $H\ge H_{\rm q}(2br)$. Thus on any measurable subset $A'\subset J'$ of size at least $\alpha H$, more than half of $A'$ satisfies the strict lower bound at that $r$. The subsets witnessing this may differ with $r$.

⟨1⟩2. By $|x|_2^2\ge |x|_\infty^2$ and the expansion of the integer square, the mean of $m_2$ on $A'$ is at least the sum of the corresponding means of $(2r+1)p^{\mathbb R}(r,v)$. The contribution from the stated range is strictly greater than
$$
 \frac{m\,2^{-D-7}}{36b^4}
    \sum_{r=r_0}^{R_H}\frac{2r+1}{2r^2}
 \ \ge\ \frac{m\,2^{-D-7}}{36b^4}\log\frac{R_H+1}{r_0}.
$$
Tonelli applies by positivity. Taking $A'$ to be the sublevel set in (21) gives the claim.

⟨1⟩3. For each fixed list the logarithmic factor in (21) divided by $\log H$ tends to $1/2$. For any $A$ and $\alpha$ choose the list long enough that half the prefactor exceeds $A$, then take $H$ large at this fixed list. This proves the last assertion. **QED** by ⟨1⟩1–3.
