# A sixth-power test at a single Fermi energy

29 December 2026. Working proof, unrefereed. This continues [HALL Theorem 4](../proofs/HALL.md) with a different propagation estimate. The statement below ends at the finite-square probability and rederives its inputs. Applications to dynamical localisation are conditional on the separate bootstrap in [HALL Theorem 6](../proofs/HALL.md).

## Statement

Fix the plane $K=-A_\phi+q$, $\phi=2\pi/3$, iid $q_x\sim N(0,1/25)$, in the project gauge. Let $B_r=\{x:|x|_\infty\le r\}$, $\chi_S$ denote a coordinate projection, $P(E)=\mathbf1_{(-\infty,E]}(K)$ and
$$
 \mathcal B_m(E)=\mathbb E\|\chi_{B_m^c}P(E)\delta_o\|^2 .
$$
For an integer $n\ge4$, $p_n(E)$ is the probability that a nonzero vector $f$ on $B_{4n}$ solves $(K-E)f=0$ on $B_{4n-1}$ with $\|\chi_{B_n}f\|>\|f\|/(1024n)$.

**Theorem (derived here, unrefereed).** For every deterministic $|E|\le4$ and every integer $m\ge10^{16}$ set
$$
 \ell=\lceil\log_2 m\rceil,\qquad
 N=2^{40}\ell^4\lceil m^{3/2}\rceil.
$$
Then
$$
 \boxed{\quad\mathcal B_m(E)\le 2^{-400}m^{-6}\ell^{-22}
            \quad\Longrightarrow\quad p_N(E)<10^{-8}.\quad}       \tag{1}
$$
In particular a tail at most $m^{-16}$ suffices throughout this range. If a fixed energy fails the probability test at **every** size, then its tail exceeds the left threshold of (1) at **every** such $m$. No decay estimate for the actual cut at zero is assumed elsewhere in the proof. The general upper bound $128/m$ in [HALL Proposition 11](../proofs/HALL.md) is insufficient to apply (1).

The idea is to move the potential by a small constant in a large square, in each direction. The difference of the two Fermi projections almost fixes a homogeneous solution in the interior. An estimate on the positive spectral subspaces also makes the difference almost idempotent there. A large response of this difference requires a nearby resonance. One can cut off its output using a function that is constant across the sparse groups of resonant squares. The same events control **all** boundary data.

## Proof

⟨1⟩1. **Scales and operators.** Assume the left side of (1). Set
$$
 \delta=2^{-40}m^{-2}\ell^{-4},\quad
 L=2^{30}\ell^2\lceil m^{3/2}\rceil,\quad
 h=64\ell L,\quad N=16\ell h,\quad
 \varepsilon=\frac{2^{-65}}{N\ell^3},\quad
 \Delta=2^{16}\ell\delta.
$$
Here $\delta$ is a scalar shift. Write $Q=\chi_{B_{4N}}$, $D=K-E$. For $\sigma=\pm1$ define
$$
 D_\sigma=D-\sigma\delta Q,\quad
 P_\sigma=\mathbf1_{(-\infty,0]}(D_\sigma),\quad A_\sigma=|D_\sigma|,
 \qquad R_+=1-P_+,\quad R_-=P_-,\quad C=P_+-P_-.
$$
Thus $R_++R_-=1-C$ and $\sigma D_\sigma R_\sigma=A_\sigma R_\sigma$. The norm of $C$ is at most one by $-1\le C\le1$.

⟨2⟩1. All the self-adjoint generators have the common maximal diagonal domain since the hopping has operator norm at most four, the shifts are bounded and taking absolute value preserves the domain. The associated spectral projections preserve it, as do bounded diagonal cutoffs. The only recorded input is [REVIEW58 A1, me-spectral](../../REVIEW58.md) for measurability and magnetic covariance, with the [audit scope](../../../../consolidation/audit/PENDING5.md). Alternatively the spectral kernels are measurable by strong resolvent approximation on the finitely supported core and Borel approximation of indicators. Translation of the diagonal accompanied by the project magnetic phase preserves moduli of translated kernels in law. The constraint matrix has more columns than rows and its kernel projection is the limit of $(1+jT^*T)^{-1}$ for constraint matrix $T$. This gives measurability of the test event.

⟨2⟩2. The following comparisons will be used:
$$
 \begin{gathered}
 \ell\ge54,\quad
 2^{40}m^{3/2}\ell^4\le N\le 2^{41}m^{3/2}\ell^4\le 2^{3\ell},
 \qquad \log_2(2\ell/\delta)\le4\ell,\\
 L^2\ge2^{20}m/\delta,\quad L>4m,\quad
 45N\delta\le90/\sqrt m\le1,\quad
 2^{-5\ell}\le\varepsilon\le 2^{-25}m\delta,\quad
 h\delta\ge(16\sqrt m\,\ell)^{-1}.
 \end{gathered}                                                    \tag{2}
$$
For the logarithmic comparisons substitute $m\le2^\ell$. The inequalities $41+4\log_2\ell\le3\ell/2$, $41+5\log_2\ell\le2\ell$ and $65+3\log_2\ell\le2\ell$ hold at $54$ using $\log_2 54<6$ and their right sides increase faster. For the upper bound on $\varepsilon$ use $m\ell\le N$. The rest follows by substitution. The simplification to $m^{-16}$ uses $10(\ell-1)\ge400+22\log_2\ell$ for $\ell\ge54$, first by $54^{22}<2^{130}$ and then by the increasing difference.

⟨1⟩2. **Control both projections on one event.** Except with probability below $2^{-45}$ one has
$$
 \max_{x\in B_{4N}}|q_x|\le\ell,\qquad
 \sum_{x\in B_{4N}}\|\chi_{(x+B_m)^c}P_\sigma\delta_x\|^2
 \le\varepsilon^2\quad(\sigma=\pm1).                               \tag{3}
$$
For the unshifted projection the failure probability of the sum bound is at most $81N^2\mathcal B_m(E)/\varepsilon^2\le81\cdot 2^{-106}$ by covariance, Markov and (2). The change in standard Gaussian coordinates has Euclidean norm $u\le45N\delta\le1$ for each sign. Its likelihood ratio has second moment $e^{u^2}$ by the Gaussian exponential formula, including when we leave the exterior field untouched. Cauchy–Schwarz bounds each shifted failure probability by $18\cdot2^{-53}$. The diagonal maximum costs at most $162 N^2 e^{-25\ell^2/2}<2^{-60}$. Sum the three bounds. We impose (3) for the deterministic estimates. No later probability bound uses conditional independence given (3).

⟨1⟩3. **Propagation on a positive subspace.** Fix either sign and write $R=R_\sigma$, $H=\sigma D_\sigma$, $A=A_\sigma$. For a unit vector $v$ supported on $B_a$, $a\le5N/2$, put
$$
 u(t)=e^{-t(A+\delta/2)} Rv,\qquad
 \mathcal E_s=\delta\int_0^\infty\|\chi_{B_s^c}u(t)\|^2\,dt .
$$
Then $\mathcal E_s\le1$ and
$$
 \mathcal E_s\le \varepsilon/8\quad\text{if}\quad
             a+10\ell L\le s\le4N.                              \tag{4}
$$

⟨2⟩1. Let $\theta$ be zero through radius $s-L$, linear in the sup radius up to one at $s$ and constant one thereafter. Write $G=\|\chi_{B_{s-2L}^c}u\|$, $F=\|u\|$, $e=(1-R)\theta u$. For $s\le4N$,
$$
 \|e\|\le32(m/L)G+2\varepsilon F .                                 \tag{5}
$$
Indeed $e=[\theta,R]u$ since $Ru=u$. Tile the lattice by $T_z=z+\{0,\ldots,m-1\}^2$, $z\in m\mathbb Z^2$. Split the commutator into pairs of tiles with $|z-z'|_\infty\le m$ and the rest. On the latter pairs the point distance is $>m$, and a nonzero entry requires at least one endpoint in $B_{4N}$ since $\theta=1$ outside it. Thus the far part has Hilbert–Schmidt norm at most $2\varepsilon$ by (3), self-adjointness and $|\theta(x)-\theta(y)|\le1$. For a near pair subtract $\theta(z)$ from both multiplier blocks. Their norms are then at most $m/L,2m/L$, respectively, so the block of the commutator costs at most $3m/L$. Any nonzero block has its entire input tile beyond $s-2L$, since one endpoint has radius $>s-L$ and the two tiles together have diameter at most $2m$. There are at most nine blocks per row and per column. Cauchy–Schwarz on the at most nine summands and summation over rows give the factor $9\cdot3\le32$.

⟨2⟩2. Since $u'=-(H+\delta/2)u$ and $H$ is nonnegative on the range of $R$, differentiation of $\Phi=\|R\theta u\|^2$ gives
$$
 \tfrac12\Phi'\le-\tfrac\delta2\Phi+
       \Re\langle\theta u,[H,\theta]u\rangle-
       \Re\langle e,[H,\theta]u\rangle .
$$
The derivative is legitimate at zero too, since $v$ has finite support and the spectral projection preserves the domain. Only the hopping contributes to the commutators. The first real part is half the quadratic form of $[\theta,[H,\theta]]$, whose hopping entries have moduli bounded by $L^{-2}$ and both endpoints beyond $s-2L$. Thus it is at most $2G^2/L^2$. Also $\|[H,\theta]u\|\le4G/L$. These estimates follow by the row and column sums. By (5) and $8\varepsilon FG/L\le4m G^2/L^2+4\varepsilon^2 F^2/m$ we get
$$
 \Phi'\le-\delta\Phi+268m G^2/L^2+8\varepsilon^2 F^2/m .
$$

⟨2⟩3. For $s-L>a+m$, $\Phi(0)\le\varepsilon^2$ by (3), since the columns on $B_a$ going to the support of $\theta$ have distances $>m$. Integrate the last inequality. Using $F\le e^{-\delta t/2}$, $\|\chi_{B_s^c}u\|^2\le\Phi+\|e\|^2$, (5) and $m\delta\le1$ gives
$$
 \mathcal E_s\le
 \left(\frac{268m}{\delta L^2}+\frac{2048m^2}{L^2}\right)
     \mathcal E_{s-2L}+\frac{17\varepsilon^2}{m\delta}
 \le 2^{-6}\mathcal E_{s-2L}+\frac{17\varepsilon^2}{m\delta}.
$$
At the radii of (4) iterate $4\ell$ times, always with $s-L>a+m$. The trivial integral bound one follows from the estimate on $F$. Thus $\mathcal E_s\le 2^{-24\ell}+18\varepsilon^2/(m\delta)\le\varepsilon/8$ by (2). This proves (4).

⟨1⟩4. **Two consequences for the difference $C$.** With $U=B_{5N/2}$,
$$
 \|\chi_U(C^2-C)\chi_U\|\le\varepsilon/2,\qquad
 \|\chi_{B_{3N}}DC\|\le32\ell\delta .                              \tag{6}
$$
All left restrictions of unbounded generators here are bounded extensions by adjunction from finite columns.

⟨2⟩1. Put $Z=R_+R_-$ and $Y=P_+(1-P_-)$. On the common domain,
$$
 A_+Z+ZA_-=-2\delta R_+Q R_-,
 \qquad A_+Y+YA_-=2\delta P_+ Q(1-P_-).
$$
These follow from the spectral signs on each factor and $D_+-D_-=-2\delta Q$. Add $2\delta Z$ to the first identity. Integrating the negative derivative of $e^{-t(A_++\delta)}Z e^{-t(A_-+\delta)}$ from zero to infinity gives
$$
 Z=2\delta\int_0^\infty
 e^{-t(A_++\delta)} R_+(1-Q)R_- e^{-t(A_-+\delta)}\,dt .
$$
The calculation holds first on domain vectors, then by boundedness, with vanishing endpoint by the exponential factor. Between any two unit vectors supported in $U$, apply Cauchy–Schwarz in time on the exterior of $B_{4N}$, dropping the spare factors $e^{-\delta t/2}$. The modulus is at most $2\sqrt{\mathcal E_{4N}^{(+)}\mathcal E_{4N}^{(-)}}\le\varepsilon/4$ by (4). Since $C^2-C=Z+Z^*$ this proves the first assertion. In particular it uses no monotonicity of the two spectral projections.

⟨2⟩2. For $W'=Y,Z$, integrate the negative derivative of $e^{-t A_+}W'e^{-t A_-}$ up to $1/\delta$, now multiplying on the left by $\chi_{B_{3N}} A_+$. This is bounded by $2\ell$ in norm by adjunction, since $\|A_+\chi_{B_{3N}}\|=\|D_+\chi_{B_{3N}}\|\le\ell+4+4+\delta$. The endpoint costs at most $\delta$ using $\|A_+e^{-t A_+}\|\le1/t$. Each integrand costs at most $2\delta\min(2\ell,1/t)$ by the preceding two identities. Thus
$$
 \|\chi_{B_{3N}} A_+ W'\|\le\delta+2\delta(1+\log(2\ell/\delta)).
$$
Now $C=Y-Z$, $DY=-A_+Y+\delta QY$ and $DZ=A_+ Z+\delta QZ$. Add the two estimates and $2\delta$, and use (2), giving the second part of (6).

⟨1⟩5. **Small rows of $C$ away from local resonances.** Retain all tiles $T_z$ meeting $U$, and call one bad if
$$
 \operatorname{dist}(E,\operatorname{spec}K^{z+B_{4m}})\le\Delta .
$$
Superscripts denote open compressions. Every retained tile that is not bad obeys
$$
 \|\chi_{T_z}C\|\le1/512 .                                         \tag{7}
$$
In fact for a unit vector $w$ supported on $T_z$, multiply $Cw$ by a cutoff $\xi$ equal to one on $z+B_{2m}$, zero from radius $3m$ about $z$ and linear in between. The support and its neighbours lie inside $z+B_{4m}\subset B_{3N}$. The commutator $[D,\xi]$ has norm at most $4/m$ and its active input sites have radius at least $2m$ about $z$, at distance $>m$ from $T_z$. Hence (3) and (6) give
$$
 \|(K^{z+B_{4m}}-E)\xi Cw\|
 \le 32\ell\delta+8\varepsilon/m .
$$
Off a bad tile, divide by $\Delta$ to bound $\|\xi Cw\|$. The remaining norm is at most $2\varepsilon$ by (3). Thus $\|Cw\|\le40/2^{16}+2\varepsilon\le1/512$ by (2). Take adjoints for (7).

⟨1⟩6. **Separation of groups of bad tiles.** For each bad $z$ enlarge to $H_z=z+B_{8\ell m}$. Join two bad origins if their distance in sup norm is at most $24\ell m$. For each connected component let its associated set be the union of the $H_z$ over its members. Except on an event of probability below $2^{-60}$, every such union has diameter at most $112\ell^2m$. Distinct unions are always separated by more than $8\ell m$. Additionally, outside an event of probability below $2^{-32}$,
$$
 \operatorname{dist}(E,\operatorname{spec}K^{B_{3N}})>2^{-40}N^{-2}.
                                                                    \tag{8}
$$

⟨2⟩1. On a deterministic finite induced set $S$, the probability of distance at most $b>0$ to its spectrum is at most $4b|S|$. Indeed condition on all but one diagonal $q_x$. At positive imaginary height the diagonal resolvent at $x$ is $(q_x-\zeta)^{-1}$ by the Schur complement, with $\Im\zeta>0$ independent of $q_x$. Its imaginary part divided by $\pi$ averages to at most the maximum Gaussian density $5/\sqrt{2\pi}<2$. Integrate against nonnegative continuous functions of compact support and let the height decrease to zero, using the Poisson kernel and the unit mass of the site measure. The resulting bound on the averaged site measure passes to closed intervals by approximation from above. Summing over the sites proves the assertion. This costs at most $196\cdot2^{-40}<2^{-32}$ in (8) and gives for each tile
$$
 q_{\rm bad}\le 4(8m+1)^2\Delta\le 2^{-15}\ell^{-3}.
$$

⟨2⟩2. Exclude an ordered sequence of $4\ell$ bad origins, pairwise separated by more than $8m$, with consecutive distances at most $26\ell m$. The open boxes for a fixed such sequence are disjoint, so its bad events are independent in the original field. There are at most $81N^2$ choices for the first origin and $(53\ell)^2$ for each successor. The probability cost is at most
$$
 81N^2 q_{\rm bad}\left((53\ell)^2 q_{\rm bad}\right)^{4\ell-1}
 \le 2^{7+6\ell-8(4\ell-1)}<2^{-60},
$$
where $(53\ell)^2q_{\rm bad}<2^{-8}$ by $\ell\ge54$.

⟨2⟩3. Take a maximal subset of the bad origins with pairwise distances $>8m$. Each bad origin has a representative in this subset within $8m$. Adjacent origins have representatives at distance at most $24\ell m+16m\le26\ell m$. A path within a component therefore induces a walk on representatives with that step bound. Erase loops. Since the sequence in ⟨2⟩2 was excluded, the distance between any two representatives so connected is at most $(4\ell-1)26\ell m$. To include all points in the union add $2(8m+8\ell m)$, giving the asserted diameter bound. The separation follows by subtracting $16\ell m$ from the strict distance between origins in distinct components.

⟨1⟩7. **A cutoff whose active edges lie deep in good tiles.** Assume (3), (8) and the component conclusion above. For each integer $r$ with $N\le r\le2N-h$ there is a function $0\le\psi\le1$ equal to one on $B_r$, zero at radii $\ge r+h/4$, with Lipschitz constant $128\ell/h$ and constant on every component union. For any vector $b'$ supported on $B_{2N}$ with norm at most one, set $g=Cb'$. Then
$$
 \|[D,\psi]g\|\le 2048\ell\varepsilon/h .                           \tag{9}
$$

⟨2⟩1. Measure distance from $B_r$ by paths paying the sup distance for an ordinary step and zero for jumps within one component union. Write $d(x)$ for the infimum of these costs to $x$. This function is one-Lipschitz in the ordinary sup metric and constant on each union. In estimating the infimum we may shortcut repeated visits to any union by a single free jump and combine consecutive ordinary steps. A path of cost $b$ with distinct visited unions uses at most $1+b/(8\ell m)$ free jumps by the separation. Thus
$$
 (|x|_\infty-r)_+\le (1+14\ell)d(x)+112\ell^2m .
$$
For $|x|_\infty\ge r+h/4$ this gives $d(x)\ge h/(128\ell)$, since $112\ell^2m\le h/8$ and $1+14\ell\le16\ell$. Take $\psi=(1-128\ell d/h)_+$.

⟨2⟩2. Let $W$ be the set of endpoints of edges on which $\psi$ changes. None is within $8\ell m-1$ of a bad origin, as both endpoints would then lie in the same union. Let $V_0$ be the union of all tiles meeting $W$, and $V_j$ the enlargement by $j$ steps of neighbouring tiles, each step allowing sup distance at most $m$ between origins. For $0\le j\le4\ell$, all these tiles are inside $U$ since $r+h/4+1+(4\ell+1)m\le5N/2$. They are good, since a bad origin among them would lie within $(4\ell+1)m\le8\ell m-1$ of an endpoint.

⟨2⟩3. By (6), $\|\chi_U(g-Cg)\|\le\varepsilon/2$. Split $\chi_{V_j}C$ into near and far tile pairs as in ⟨1⟩3. The far part has norm at most $2\varepsilon$ by (3), since the rows lie in $B_{4N}$. For the near part apply (7) to the input on each row tile's nine neighbours, including itself. The sum of the squared input norms so used is at most $9\|\chi_{V_{j+1}}g\|^2$. Therefore for $j<4\ell$,
$$
 \|\chi_{V_j}g\|\le \frac{3}{512}\|\chi_{V_{j+1}}g\|+
                  \frac52\varepsilon .
$$
Since $\|g\|\le1$, iterating gives $\|\chi_Wg\|\le4\varepsilon$ by $(3/512)^{4\ell}\le2^{-28\ell}\le\varepsilon$ and the geometric sum. The commutator uses only $W$ and has norm at most $4\cdot128\ell/h$ by row and column sums. This proves (9).

⟨1⟩8. **Contraction for every trial.** On the same event, any solution on $B_{4N-1}$ with data on $B_{4N}$ satisfies
$$
 \|\chi_{B_r} f\|\le\tfrac14\|\chi_{B_{r+h}}f\|
       \qquad(N\le r\le2N-h).                                     \tag{10}
$$
The zero right side is immediate. Otherwise rescale to $\|\chi_{B_{r+h}} f\|=1$ and extend $f$ by zero.

⟨2⟩1. Take a radial cutoff equal to one through $r+3h/4$, zero from $r+h$, linear between, and write $b'$ for its product with $f$. Then $\|b'\|\le1$, $Qb'=b'$ and $b=Db'$ is supported at radii $r+3h/4$ through $r+h$ with $\|b\|\le16/h$. Indeed the cutoff times $Df$ vanishes and the commutator has input sites inside $B_{r+h}$ and entries at most $4/h$.

⟨2⟩2. We have $(A_\sigma+\delta)R_\sigma b'=\sigma R_\sigma b$ by the sign identities and $Qb'=b'$. For a unit $v$ supported on $B_r$, use the inverse as an integral of the heat operator. With $u(t)$ of ⟨1⟩3,
$$
 |\langle v,R_\sigma b'\rangle|
 \le\|b\|\int_0^\infty e^{-\delta t/2}
          \|\chi_{B_{r+h/2}^c}u(t)\|\,dt
 \le\frac{16\sqrt{\varepsilon}}{h\delta}.
$$
The last step is Cauchy–Schwarz and (4), since $h/2\ge10\ell L$. Write $g=Cb'$ so $b'-g=(R_++R_-)b'$. By (2),
$$
 \|\chi_{B_r}(f-g)\|\le\frac{32\sqrt{\varepsilon}}{h\delta}
 \le512\sqrt m\,\ell\sqrt{\varepsilon}\le1/8,
$$
using $N\ge m$ and $\varepsilon=2^{-65}/(N\ell^3)$.

⟨2⟩3. In $B_{4N}$ the vector $Dg$ agrees with $Cb$. Indeed $[D,C]=\delta[Q,P_++P_-]$ on the domain and $Q[Q,P_++P_-]b'=0$. The support of $\psi$ from ⟨1⟩7 is more than $m$ from that of $b$. By (3), $\|\psi C b\|\le2\varepsilon\|b\|$. Thus
$$
 \|D(\psi g)\|\le32\varepsilon/h+2048\ell\varepsilon/h
      \le4096\ell\varepsilon/h .
$$
The vector is supported inside $B_{3N}$. Compress and use (8) to obtain
$$
 \|\chi_{B_r}g\|\le\|\psi g\|
 \le 2^{40}N^2\cdot4096\ell\varepsilon/h
 =2^{56}N\ell^2\varepsilon\le1/8.
$$
Together these prove (10). The small commutator with the *projection difference* is important here. The approximation to $f$ in ⟨2⟩2 is used only after the finite inverse has been applied to $\psi g$.

⟨1⟩9. **QED.** Iterate (10) at $r=N,N+h,\ldots,2N-h$. The resulting core norm is at most $4^{-16\ell}\|f\|\le\|f\|/(1024N)$ by (2). All choices made in ⟨1⟩2 and ⟨1⟩6 were independent of the trial. A union bound gives
$$
 p_N(E)<2^{-45}+2^{-60}+2^{-32}<10^{-8}.
$$
This proves (1) by ⟨1⟩1–8.

## What remains

This proof supplies no new upper bound on $\mathcal B_m(0)$ itself. The power and logarithms are sufficient conditions. By (1), decay $O(m^{-6-\eta})$ for *any* $\eta>0$ at one cut would eventually suffice, even along a subsequence. Conditional on [HALL Theorems 6–7](../proofs/HALL.md), any exceptional energy in $[-4,4]$ has $\mathcal B_m(E)>2^{-400}m^{-6}\ell^{-22}$ at every $m\ge10^{16}$. The passage from a central interval to exactly four transitions would still require an upper count.

[Exact scalar checks](../checks/single_cut.py) cover the numerical margins. They do not verify the operator arguments.
