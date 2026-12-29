# A single Fermi cut and two homogeneous solutions

29 December 2026. Working proof, unrefereed. This strengthens the [sixth-power calculation](single-cut.md) and [HALL Theorem 4](../proofs/HALL.md). The implication to a finite-square pass below is self-contained apart from magnetic covariance. The interpretation in terms of exceptional energies uses the unrefereed bootstrap in [HALL Theorems 6–7](../proofs/HALL.md).

## Result

Use the infinite plane $K=-A_\phi+q$, $\phi=2\pi/3$, iid $q_x\sim N(0,1/25)$, $B_r=\{x:|x|_\infty\le r\}$ and coordinate projectors $\chi_S$. Fix a deterministic $|E|\le4$, write $P=\mathbf1_{(-\infty,E]}(K)$ and let
$$
 \mathcal B_m=\mathbb E\sum_{|x|_\infty>m}|P_{xo}|^2,\qquad
 \mathcal M_{k,m}=\mathbb E\sum_{k<|x|_\infty\le m}|x|_\infty^2|P_{xo}|^2 .
$$
For integers $n\ge4$ let $p_n(E)$ be the probability that a nonzero vector $f$ on $B_{4n}$ solves $(K-E)f=0$ on $B_{4n-1}$ with $\|\chi_{B_n}f\|>\|f\|/(1024n)$.

**Theorem (derived here, unrefereed).** Put $\ell_j=\lceil\log_2 j\rceil$. For every integer $m\ge10^{16}$ set $\ell=\ell_m$. Either of the following is sufficient to obtain $p_N(E)<10^{-8}$:

1. **One radius.** $\mathcal B_m\le 2^{-370}m^{-9/2}\ell^{-21}$. Take $k=m$.
2. **A range of radii.** $\mathcal B_j\le 2^{-372}j^{-4}\ell_j^{-21}$ for every integer $\lceil m^{2/3}\rceil\le j\le m$. Take $k=\lceil m^{2/3}\rceil$.

In each case $N=2^{46}\ell^5 m\lceil\sqrt k\rceil$. In particular $\mathcal B_m\le m^{-14}$ suffices at one radius. Any estimate $\mathcal B_j=O(j^{-4-\eta})$ for some $\eta>0$ at the fixed cut suffices at all large $m$ in case 2.

**Contrapositive.** If the pass fails at every size, the one-radius lower bound is strict for every $m\ge10^{16}$ and the stronger fourth-power lower bound is strict somewhere in each range in case 2. In particular
$$
 \mathbb E\sum_{|x|_\infty\ge2}|x|_\infty^4
          \ell_{|x|_\infty}^{21}|P_{xo}|^2=\infty.                  \tag{1}
$$
This is a statement about one half-line spectral projection. The plateau escape $D(R)$ and its upper exponent remain open.

**Why two solutions help.** In a boundary layer chosen away from resonant groups, both a trial solution and a column combination of a finite inverse solve the homogeneous equation. The pairing across that layer costs the product of their two small norms. Tiles detected by the shifted projections need not be independent. Their joint probability is controlled by spectral averaging on many distinct diagonal variables.

## Proof

⟨1⟩1. **Scales.** Use integers $m^{2/3}\le k\le m$ and set
$$
 \begin{gathered}
 \delta=2^{-40}m^{-2}\ell^{-4},\quad
 L=2^{30}\ell^2 m\lceil\sqrt k\rceil,\quad
 h=2^{12}\ell^2L,\quad N=16\ell h,\quad
 \varepsilon=2^{-60}N^{-1/2}\ell^{-3},\\
 \Delta=2^{16}\ell\delta,\qquad \alpha=\varepsilon/(\delta L).
 \end{gathered}
$$
It suffices to prove the assertion under
$$
 \mathcal B_m\le2^{-100}\varepsilon^2/N^2,\qquad
 \mathcal M_{k,m}\le2^{-100} k^2/N^2 .                              \tag{2}
$$

⟨2⟩1. Indeed $N\le2^{47}\ell^5m\sqrt k$. Thus the first right side of (2) is at least $2^{-361}\ell^{-21}m^{-3} k^{-3/2}$. Case 1 gives this directly, with $\mathcal M_{m,m}=0$. In case 2 use $k\le2m^{2/3}$. For the second bound divide the range into $(2^i k,2^{i+1}k]$ up to $m$. Since $\ell_k\ge\ell/2$, case 2 gives
$$
 \mathcal M_{k,m}\le
 2^{-351}\ell^{-21} k^{-2}\sum_{i\ge0}4\cdot 2^{-2i}
 \le 2^{-194}\ell^{-10}k^{-2}\le 2^{-100}k^2/N^2,
$$
using $k^3\ge m^2$. The simpler one-radius comparison uses $(19/2)(\ell-1)\ge370+21\log_2\ell$ for $\ell\ge54$, by $\log_2 54<6$ at the first value and the increasing difference.

⟨2⟩2. The elementary margins used below are
$$
 \begin{gathered}
 \ell\ge54,\quad N\le2^{3\ell},\quad
 \log_2(2\ell/\delta)\le4\ell,\quad45N\delta\le1,\quad
 \varepsilon\ge2^{-3\ell},\\
 L\ge112\ell m,\qquad
 2^{20}k\le\delta L^2\le2^{22}k,\qquad
 \delta L\le1,\qquad
 \alpha\le2^{-73},\qquad \varepsilon L/k\le1 .
 \end{gathered}                                                     \tag{3}
$$
For the logarithmic bounds use $47+5\log_2\ell\le3\ell/2$, $41+5\log_2\ell\le2\ell$, $60+3\log_2\ell\le3\ell/2$, first at $54$ and then by the derivatives. Also $45N\delta\le45\cdot2^7\ell/\sqrt m\le1$ by $m>2^{\ell-1}$. Substitution gives $\alpha\le2^{-73}\ell^{-7/2}\sqrt m/k^{3/4}$, and $\varepsilon L/k=\alpha\delta L^2/k$. The other comparisons follow directly.

⟨1⟩2. **A common event.** Put $D=K-E$, $Q=\chi_{B_{4N}}$ and, for $\sigma=\pm1$,
$$
 D_\sigma=D-\sigma\delta Q,\quad
 P_\sigma=\mathbf1_{(-\infty,0]}(D_\sigma),\quad A_\sigma=|D_\sigma|,
 \qquad R_+=1-P_+,\quad R_-=P_-,\quad C=P_+-P_-.
$$
Then $R_++R_-=1-C$, $\sigma D_\sigma R_\sigma=A_\sigma R_\sigma$ and $\|C\|\le1$ by $-1\le C\le1$. All generators have the common maximal diagonal domain by bounded hopping and bounded shifts. Spectral projections of either shifted generator and bounded diagonal multipliers preserve that domain. Use [REVIEW58 A1, me-spectral](../../REVIEW58.md) for magnetic covariance and measurability, with the [pending audit](../../../../consolidation/audit/PENDING5.md). For the finite test the kernel projector is the limit of $(1+jT^*T)^{-1}$ for constraint matrix $T$, giving a Borel norm test.

⟨2⟩1. Except with probability below $2^{-44}$ one has $\max_{B_{4N}} |q_x|\le\ell$ and, for each sign, with $d=|x-y|_\infty$ in the sums,
$$
 \sum_{x\in B_{4N}}\sum_{y:\ d>m}|(P_\sigma)_{yx}|^2\le\varepsilon^2,
 \qquad
 \sum_{x\in B_{4N}}\sum_{y:\ k<d\le m}d^2|(P_\sigma)_{yx}|^2\le k^2.
                                                                    \tag{4}
$$
For the unshifted projection each sum fails its bound with probability at most $81\cdot2^{-100}$ by covariance, (2) and Markov. The shift in standard Gaussian coordinates has length at most $45N\delta\le1$. The density ratio has second moment at most $e$, also in the presence of the unchanged exterior variables. For each sign apply Cauchy–Schwarz to the union of the two unshifted failures. This costs $2\sqrt{162 e}\,2^{-50}$ in total. The diagonal maximum costs at most $162N^2e^{-25\ell^2/2}<2^{-60}$. Their sum is below $2^{-44}$. In what follows write $\mathcal G$ for this common event of success.

⟨2⟩2. We record two deterministic consequences of $\mathcal G$. First, for any real cutoff $0\le\theta\le1$ with Lipschitz constant $1/L$ in sup norm, constant outside $B_{4N}$, and either $R=R_\sigma$,
$$
 \|[\theta,R]v\|\le 32(k/L)\|\chi_{\mathcal V}v\|+2\varepsilon\|v\|. \tag{5}
$$
Here $\mathcal V$ contains every input point within $2m$ of $\operatorname{supp}\theta$. In applications one can always take the entire lattice. To prove (5), tile by $k$-site squares per side, with origins in $k\mathbb Z^2$. Between tiles whose origins have distance at most $k$, subtract the output origin's cutoff value on both sides. The two oscillations are at most $k/L,2k/L$, so the block costs at most $3k/L$. There are at most nine blocks per row and per column, giving $27k/L$ by Cauchy–Schwarz. Any contributing pair of such tiles lies within $2m$ of the support. All other pairs have point distance $>k$. The terms with $d\le m$ cost at most $2k/L$ in Hilbert–Schmidt norm by the second sum in (4), self-adjointness and the bound $d/L$ on the oscillation. The remaining terms cost at most $2\varepsilon$ by the first sum. Any nonzero difference has at least one endpoint in $B_{4N}$. This proves (5).

⟨2⟩3. The second consequence is
$$
 \|\chi_{B_{3N}} DC\|\le32\ell\delta .                              \tag{6}
$$
Let $Y=P_+(1-P_-)$, $Z=R_+R_-$, so $C=Y-Z$. On the common domain, by the spectral signs on each factor,
$$
 A_+Y+YA_-=2\delta P_+ Q(1-P_-),\qquad
 A_+Z+ZA_-=-2\delta R_+ Q R_- .
$$
For $W=Y,Z$ integrate the negative derivative of $e^{-tA_+}We^{-tA_-}$ up to $1/\delta$ and multiply on the left by $\chi_{B_{3N}}A_+$. This left multiplier extends boundedly with norm at most $2\ell$ by adjunction since $\|A_+\chi_{B_{3N}}\|=\|D_+\chi_{B_{3N}}\|\le\ell+4+4+\delta$. The differentiation holds on domain vectors and the resulting bounded identity extends by continuity. The endpoint costs at most $\delta$ and each integrand at most $2\delta\min(2\ell,1/t)$ since $\|A_+ e^{-t A_+}\|\le1/t$. Thus
$$
 \|\chi_{B_{3N}} A_+ W\|\le \delta+2\delta(1+\log(2\ell/\delta)).
$$
Use $DY=-A_+Y+\delta QY$, $DZ=A_+ Z+\delta QZ$ and (3) to obtain (6).

⟨1⟩3. **A local estimate for $R_\sigma F$.** On $\mathcal G$ take a finite set $X\subset B_{2N}$ and write $X_s=\{x:\operatorname{dist}_\infty(x,X)\le s\}$, with the empty case trivial. Suppose $F$ is supported on $B_{4N}$ and $b=DF$ vanishes on $X_{10\ell L}$. For either sign, writing $g=R_\sigma F$,
$$
 \|\chi_X g\|\le 2^{-8\ell}\|g\|+
                   64\alpha(\|g\|+L\|b\|).                         \tag{7}
$$

⟨2⟩1. Set $R=R_\sigma$, $H=\sigma D_\sigma$, and $T=H+\delta$. Then $Tg=\sigma Rb$ since $QF=F$, and $T\ge\delta$ on the range of $R$. For $s=0,2L,\ldots,2L(4\ell-1)$ take $\theta$ equal to one on $X_s$, vanishing from distance $s+L$ from $X$, linear between. Put $G=\|g\|$, $V_s=\|\chi_{X_s} g\|$, $v=V_{s+2L}$, $e=(1-R)\theta g=[\theta,R]g$. By (5), $\|e\|\le32(k/L)v+2\varepsilon G$. Also $\|\theta Rb\|\le\varepsilon\|b\|$ by (4), since its two supports are separated by more than $m$ and the output is inside $B_{4N}$.

⟨2⟩2. Commuting $T$ through the cutoff and using $[T,R]=0$ gives
$$
 \delta\|R\theta g\|^2
 \le \varepsilon\|b\|v+\Re\langle\theta g,[H,\theta]g\rangle
                          -\Re\langle e,[H,\theta]g\rangle .
$$
The first real part is half the form of $[\theta,[H,\theta]]$, bounded above by $2v^2/L^2$ since only hops contribute and each entry costs at most $L^{-2}$. Also $\|[H,\theta]g\|\le4v/L$, by the same row and column sums. The active endpoints are in $X_{s+2L}$. Use $V_s^2\le\|R\theta g\|^2+\|e\|^2$ to obtain
$$
 V_s^2\le
 \left(\frac{130k}{\delta L^2}+\frac{2048k^2}{L^2}\right)v^2
       +\alpha(L\|b\|+8G)v+8\varepsilon^2G^2 .
$$
The coefficient is below $1/256$ since $k\delta\le1$ and (3) holds. Bound the cross term by $v^2/64+16\alpha^2(L\|b\|+8G)^2$. Taking square roots and using $\varepsilon\le\alpha$ gives $V_s\le v/4+36\alpha(G+L\|b\|)$. Iterating $4\ell$ times proves (7).

⟨1⟩4. **Joint spectral averaging.** Let $S=B_{3N}$, $K^S$ the open compression, and $\Pi=\mathbf1_{[E-\Delta,E+\Delta]}(K^S)$. For any $a$ distinct fixed sites in $S$, forming a set $J$, one has
$$
 \mathbb E\det(\Pi|_J)\le(16\Delta)^a .                             \tag{8}
$$
The notation denotes the principal matrix on $J$. We give the many-site argument here, extending the two-site calculation in [REPORT58 §6](../../REPORT58.md).

⟨2⟩1. By scalar comparison $\Pi\le2\Delta\Im(K^S-E-i\Delta)^{-1}$. Positive matrices ordered in this way have ordered eigenvalues by the variational principle, also after compression. Condition on all diagonals outside $J$. The compressed resolvent is $(V-B)^{-1}$ by the Schur complement, with $V$ the diagonal of the $a$ remaining independent variables and $\Im B\ge\Delta I$ independent of them. Here $\Im B=(B-B^*)/(2i)$ and the eliminated resolvent has nonnegative imaginary part. Thus
$$
 \det\Im(V-B)^{-1}=\det(\Im B)/|\det(V-B)|^2
$$
by the inverse difference identity.

⟨2⟩2. The integral of the right side over the $a$ real diagonal entries of $V$ is at most $\pi^a$. To see this, remove the last coordinate, putting primes on principal submatrices of the others. With $A'=V'-B'$ one has
$$
 \det(V-B)=\det A'\,(V_{aa}-b_*),\quad
 b_*=B_{aa}+B_{a,\cdot}(A')^{-1}B_{\cdot,a},
$$
where the dotted indices run over the first $a-1$ sites. For $z=((A')^{-1}B_{\cdot,a},1)$,
$\Im b_*=z^*(\Im B)z\ge\det(\Im B)/\det(\Im B')$. The equality follows by applying $V-B$ to $z$. The inequality follows by minimising the positive form over vectors with last coordinate one, or completing the square. Integration in $V_{aa}$ gives the factor $\pi/\Im b_*$ and leaves at most $\pi\det(\Im B')/|\det A'|^2$. The scalar integral starts the induction. All integrands are nonnegative. Bounding each Gaussian density by two and using $4\pi<16$ proves (8).

⟨2⟩3. Also, except on an event of probability below $2^{-32}$,
$$
 \operatorname{dist}(E,\operatorname{spec}K^S)>2^{-40}N^{-2}.       \tag{9}
$$
For this sharper scalar constant, condition on all but one diagonal $q_x$. The diagonal resolvent at positive imaginary height is $(q_x-\zeta)^{-1}$ with independent centre of positive imaginary part. The imaginary part divided by $\pi$ averages to at most the maximum density, below two. Integrate against continuous functions of compact support and let the height decrease to zero, using the Poisson kernel and unit site mass. By majorising closed interval indicators this bounds their mean site mass by twice their length. Summing over sites gives failure cost at most $196\cdot2^{-40}<2^{-32}$.

⟨1⟩5. **Detect resonances from $C$.** Use tiles $T_z=z+\{0,\ldots,m-1\}^2$, $z\in m\mathbb Z^2$, retaining those meeting $B_{5N/2}$. Call $z$ bad when $\|\chi_{T_z}C\|>1/512$. For every fixed list of $a$ retained origins with mutual distances $>8m$,
$$
 \Pr\{\mathcal G \ \text{and all listed origins are bad}\}
       \le (800m^2\Delta)^a\le (2^{-14}\ell^{-3})^a .               \tag{10}
$$
The definition involves the full field. The proof makes no independence assumption on these events.

⟨2⟩1. Assume $\mathcal G$ and badness for the list. Choose unit $u_i$ supported on $T_{z_i}$ with $\|Cu_i\|>1/512$, using self-adjointness. Let $S_i=z_i+B_{2m}$. These sets are disjoint, contained in $B_{5N/2+3m}$. Write $v_i=\chi_{S_i}Cu_i$. For $u=\sum_i b_i u_i$, $v=\sum_i b_i v_i$,
$$
 \|Cu-v\|\le2\varepsilon\|u\|,\qquad
 \|v\|\ge(1/512-2\varepsilon)\|u\|.
$$
Indeed the discarded pieces come from a single matrix whose tile columns are restricted to distances $>m$. Its Hilbert–Schmidt norm is at most $2\varepsilon$ by (4). In particular the $v_i$ are nonzero and mutually orthogonal.

⟨2⟩2. Choose a radial cutoff $\xi$ equal to one on $B_{11N/4}$ and zero from radius $3N$, linear between. Put $w=\xi Cu$ as a vector on $S$. Since $\xi v=v$, $\|w-v\|\le2\varepsilon\|u\|$. By (6), and since every active input of $[D,\xi]$ is outside all $S_i$,
$$
 \|(K^S-E)w\|\le(32\ell\delta+32\varepsilon/N)\|u\|
                      \le33\ell\delta\|u\|,
$$
using $\varepsilon=\alpha\delta L$ and $N\ge L$. The spectral theorem gives
$$
 \|(1-\Pi)v\|\le(2\varepsilon+33/2^{16})\|u\|\le\tfrac12\|v\|.
$$
Consequently the compression of $\Pi$ to the span of the $v_i$ is at least $3/4$ times the identity as a quadratic form.

⟨2⟩3. In the $a$-th exterior power of $\ell^2(S)$, wedge together the unit vectors $v_i/\|v_i\|$. This is a unit vector in the span of coordinate wedges with one point in each $S_i$. Its quadratic form for $\bigwedge^a\Pi$ equals the determinant of the compressed matrix on these vectors, hence is at least $2^{-a}$. The trace on the indicated coordinate span dominates that quadratic form by positivity. In the coordinate basis this trace is
$$
 \sum_{x_1\in S_1,\ldots,x_a\in S_a}
       \det(\Pi|_{\{x_1,\ldots,x_a\}}).
$$
Both determinant formulas follow by expanding the inner product of two alternating products. By (8) the expectation of the trace is at most $(25m^2\cdot16\Delta)^a$. Markov gives (10) since $800<2^{10}$. The trace depends only on the fixed sets and the finite operator, so no measurable choices of the vectors are required.

⟨1⟩6. **Construct cutoffs.** Put $H_z=z+B_{8\ell m}$ for bad origins. Join two bad origins if their distance is at most $24\ell m$. For each connected component take the union of its $H_z$. On $\mathcal G$, except for an event of unconditional probability below $2^{-60}$, these unions have diameter at most $112\ell^2m$ and are mutually separated by more than $8\ell m$.

⟨2⟩1. By (10), the probability on $\mathcal G$ of any sequence of $4\ell$ bad origins, pairwise separated by more than $8m$ and with successive steps of length at most $26\ell m$, is at most
$$
 81N^2 q_* \big((53\ell)^2 q_*\big)^{4\ell-1}
 \le 2^{7+6\ell-8(4\ell-1)}<2^{-60},\qquad q_*=2^{-14}\ell^{-3}.
$$
Here the first origin has at most $81N^2$ choices and each successor at most $(53\ell)^2$, with $(53\ell)^2 q_*<2^{-8}$ for $\ell\ge54$.

⟨2⟩2. Take a maximal subset of the bad origins with mutual distances $>8m$. Each bad origin has a representative in it within $8m$. Adjacent origins have representatives at distance at most $24\ell m+16m\le26\ell m$. Follow a path of adjacent origins and erase loops in the induced walk on representatives. In the absence of the excluded sequence, the resulting distance between the representatives of its endpoints is at most $(4\ell-1)26\ell m$. Add $2(8m+8\ell m)$ to include the full component union. This is at most $112\ell^2m$. The separation follows by subtracting $16\ell m$ from the strict distance between origins in distinct components.

⟨2⟩3. For any nonempty finite set $A$, let $d_A(x)$ be the infimum of path costs from $A$ to $x$ when an ordinary step costs the sup distance and a jump within a single component union is free. Then $d_A$ is one-Lipschitz and constant on each union. Repeated visits to any union can be replaced by a single free jump, and consecutive ordinary steps can be combined. Thus a path of cost $b$ needs at most $1+b/(8\ell m)$ free jumps, by separation. The triangle inequality and passage to the infimum give
$$
 \operatorname{dist}_\infty(x,A)\le(1+14\ell)d_A(x)+112\ell^2m .
                                                                    \tag{11}
$$
For $a>0$, the cutoff $(1-d_A/a)_+$ equals one on $A$, has Lipschitz constant $1/a$, and both endpoints of any nearest-neighbour edge on which it changes are at distance at least $8\ell m$ from every bad origin. Otherwise the entire edge lies in a single union. These properties hold simultaneously for all these cutoffs.

⟨1⟩7. **Uniform smallness on a boundary layer.** Assume $\mathcal G$, (9) and the component bounds of ⟨1⟩6. Fix any integer $N\le r\le2N-h$ and write $c=r+h/2$. Apply ⟨1⟩6 with $A=B_{r+7h/16}$ and $a=h/(256\ell)$, obtaining a cutoff $\psi$. It equals one on $B_r$ and vanishes before radius $r+h$. In fact the set $W$ of endpoints of edges on which $\psi$ changes lies in
$$
 \{x:\big||x|_\infty-c\big|\le h/16\},
$$
since $(1+14\ell)h/(256\ell)+112\ell^2m+1\le h/8$ by (3). We prove for **every** $f$ of norm at most one with $Df=0$ at $r<|x|_\infty<r+h$ that
$$
                    \|\chi_W f\|\le8\varepsilon .                  \tag{12}
$$
Only finite restrictions of $f$ enter, so one may first set it to zero outside $B_{r+h}$.

⟨2⟩1. For $0\le j\le4\ell$ put
$$
 s_j=h/8+64j\ell L,\quad
 X_j=\{x:\big||x|_\infty-c\big|\le s_j\},\quad
 A_j=\{x:\big||x|_\infty-c\big|\le s_j+16\ell L\}.
$$
Define $\theta_j=(1-d_{A_j}/L)_+$, $F_j=\theta_j f$, $b_j=DF_j$. Each $\theta_j$ equals one on $A_j$. Its support and the endpoints $W_j$ of edges on which it changes lie within radial deviation $s_j+32\ell L$ from $c$, since $(1+14\ell)L+112\ell^2m+1\le16\ell L$. As $s_{4\ell}=3h/16$, all cutoffs are supported strictly in the homogeneous annulus. Consequently $b_j=[D,\theta_j]f$ vanishes within distance $10\ell L$ of $X_j$, and
$$
 L\|b_j\|\le4\|\chi_{W_j} f\|,\qquad
 F_j=\theta_j F_{j+1}\quad(j<4\ell).
$$
The estimate follows from the row and column sums. The support statement uses that an edge with a change must have one endpoint outside $A_j$.

⟨2⟩2. Define
$$
 t_j=\sum_{\sigma=\pm1}\|\chi_{X_j} R_\sigma F_j\|.
$$
We claim
$$
 \|\chi_W f\|\le4\varepsilon+2t_0,\qquad
 \|\chi_{W_j} f\|\le4\varepsilon+2t_{j+1}\quad(0\le j<4\ell).       \tag{13}
$$
For either endpoint set use index $i=0$ or $i=j+1$, respectively. Start with the union $V_0$ of all $m$-tiles meeting that endpoint set. Enlarge to $V_a$ by $a$ steps of neighbouring tiles, each step allowing sup distance at most $m$ between origins. Through $a=4\ell$ every such tile lies in $X_i$, by the radial margins $h/16$ or $32\ell L$ and $(4\ell+1)m$ as maximum added distance. All these tiles are good by ⟨1⟩6, since a bad origin would then be within $(4\ell+1)m<8\ell m$ of an endpoint.

On $X_i$ the vector $f$ equals $F_i$, and $\|\chi_{X_i}(F_i-CF_i)\|\le t_i$. For rows on $V_a$ split $C$ into neighbouring tile pairs, including each tile itself, and the rest. The latter have point distances $>m$ and the restricted matrix has Hilbert–Schmidt norm at most $2\varepsilon$ by (4). Each near row tile costs at most $1/512$ times the input norm on its nine neighbours by goodness. Each input tile is counted at most nine times in the sum of squares. Therefore
$$
 \|\chi_{V_a} f\|\le(3/512)\|\chi_{V_{a+1}} f\|+2\varepsilon+t_i
        \qquad(0\le a<4\ell).
$$
Iteration, $\|f\|\le1$ and $(3/512)^{4\ell}\le2^{-28\ell}\le\varepsilon$ give (13).

⟨2⟩3. To use (7) repeatedly, control the **whole** projected vectors, including their parts outside $X_j$. For $j<4\ell$ and either sign the identity $F_j=\theta_j F_{j+1}$ and (5) give
$$
 \|R_\sigma F_j\|\le
   \|\chi_{X_{j+1}}R_\sigma F_{j+1}\|+32k/L+2\varepsilon .
$$
Also $L\|b_j\|\le16\varepsilon+8t_{j+1}$ by (13). Apply (7) with $X_j,F_j$ for each sign, using the trivial bound one for each projected norm in its first term. Thus
$$
 t_j\le2^{1-8\ell}
   +64\alpha(17t_{j+1}+64k/L+36\varepsilon)
 \le t_{j+1}/4+\varepsilon .
$$
For the last inequality use $\alpha\le2^{-73}$, $\alpha k/L\le2^{-20}\varepsilon$ and $\varepsilon\ge2^{-3\ell}$. Since $t_{4\ell}\le2$, iteration gives $t_0\le2\varepsilon$. Equation (13) proves (12).

⟨1⟩8. **Pair with the second solution.** Let $f$ be any trial before normalisation for the square of radius $4N$. For $r$ as above it satisfies the homogeneous equation on $B_{r+h}$. Given a unit vector $v$ supported on $B_r$, put $w=(K^S-E)^{-1}v$, extended by zero. By (9), $\|w\|\le2^{40}N^2$. Both $f$ and $w$ satisfy the equation on the open annulus used for (12). Apply (12) to their normalised restrictions to $B_{r+h}$, with trivial conclusions for zero restrictions. By the support of $\psi$ and self-adjointness,
$$
 \begin{aligned}
 |\langle v,f\rangle|
 &=|\langle w,[D,\psi]f\rangle|\\
 &\le \frac{1024\ell}{h}\,(8\varepsilon)^2
            2^{40}N^2\|\chi_{B_{r+h}}f\|\\
 &= 2^{60}\ell^2N\varepsilon^2\|\chi_{B_{r+h}}f\|
 \le\tfrac14\|\chi_{B_{r+h}}f\|.
 \end{aligned}
$$
Indeed $\psi v=v$, $\psi Df=0$, and $Dw=v$ on $S\supset\operatorname{supp}\psi$. The commutator has both input and output in $W$ and norm at most four times the Lipschitz constant. The same smallness estimate on **both** vectors gives the square of $\varepsilon$. Take the supremum over $v$.

⟨1⟩9. **QED.** Iterate the last inequality at $r=N,N+h,\ldots,2N-h$ to get $\|\chi_{B_N} f\|\le4^{-16\ell}\|f\|\le\|f\|/(1024N)$ by (3). The event is common to all trials and the total failure cost is below $2^{-44}+2^{-32}+2^{-60}<10^{-8}$ by ⟨1⟩2, ⟨1⟩4 and ⟨1⟩6. This proves both tests by ⟨1⟩1–8. For (1), if the weighted moment were finite then its tails would tend to zero by monotone convergence of the partial sums. They dominate $j^4\ell_j^{21}\mathcal B_j$, contradicting the failed range test at unbounded $j$.

## Scope and next estimate

The [exact checks](../checks/two_solutions.py) cover scalar inequalities and integer rounding. The joint averaging and projection estimates need independent review. The only probabilistic inputs are the independent Gaussian diagonals, magnetic covariance and the finite-dimensional integrations above. No spectral type, asymptotic power or count of transitions was used.

Subject to [HALL Theorems 6–7](../proofs/HALL.md), (1) holds at **every** exceptional energy in $[-4,4]$. Finiteness of the weighted fourth moment would suffice to prove neighbourhood regularity at zero. The available bound $\mathcal B_m(0)\le128/m$ from [HALL Proposition 11](../proofs/HALL.md) leaves that question unresolved. Even a central pass would leave the upper count open.
