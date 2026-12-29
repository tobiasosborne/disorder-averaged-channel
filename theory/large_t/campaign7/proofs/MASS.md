# The plateau in the magnetic plane

Working chapter, **unrefereed**. No change to the result graph.

## Executive summary

**Derived here (unrefereed).** Theorem 7 gives the plane fractional-moment bound with exponent $2/3$, spatial weight $.001$ and constant $12000$ for $|E|\ge 3.27$. It guarantees atomic launch mass greater than $e^{-37.5}$, improving the comparison point $3.285$ and lower bound $e^{-39}$ of the earlier unrefereed clipping argument. This is still a very small lower bound. Theorems 8–9 give stretched-exponential upper bounds after a pass and genuine two-layer atomic mass on moving bands in each window, with an exponential penalty.

**Derived here (unrefereed).** Theorem 2 controls the forced overlap on every later square using a deleted resolvent at height $8/r$. Theorem 10 recovers the actual $D_R(I)$ as a supremum of explicit finite lower bounds, including the continuous part. Proposition 12 sums the losses at bounded and very large initial norms. Proposition 15 places an inverse-square floor on moving suspect energy sets, with an atomic annulus on a subsequence in the zero-defect alternative. Propositions 4–5 audit the sixteen-annulus mechanism, sharpen the common-shift score and quantify loss of length on each component.

**Conditional.** Proposition 13 gives the $R^{-1/10}$ ceiling under (28) or the stated dyadic loss estimate, and comparable powers under a matching annular signal (29). An additional summable bound on relative amplitude variations would give the asymptotic with error. None of these input estimates is assumed elsewhere.

**Refuted, with scope.** Proposition 6 excludes almost-sure thinness at each size as a pathwise argument for the actual Hamiltonian. Proposition 14 disproves contraction from the Gaussian score and scalar recursion alone. It uses artificial warnings.

**Open.** Almost sure pure point type on the whole plane, every positive power ceiling for total escape, a lower exponent below two, the proposed interval $[1/3,1/2]$ and a power asymptotic with a coefficient. No number of critical energies is assumed.

**Scope and dependencies.** Use the [magnetic dictionary](../../../../dictionary-body.tex), [group M](../../../../dag.md) and [REVIEW58 §§6–7](../../REVIEW58.md) as required by [PENDING5](../../../../consolidation/audit/PENDING5.md). The [finite tests](../../../../docs/finite-window-tests.md), [restart plan](../../../../docs/attack-plan.md) and [Campaign 6 MASS](../../campaign6/synthesis/MASS.md) motivate calculations only. New calculations need review.

Take the plane first. Write $K=K_\phi=-A_\phi+\operatorname{diag}(q_x)$ on $\ell^2(\mathbb Z^2)$ with Landau gauge as in the dictionary, $\phi=2\pi/3$, iid $q_x=\lambda v_x$, $v_x$ standard normal, $\lambda=1/5$. The hopping has norm at most four by row and column sums. The maximal multiplication domain, with finite vectors a core by truncation, works also after adding hopping and on deletions. Use inner products linear in slot two. Write $W=5/\sqrt{2\pi}<2$, $\rho_\lambda(s)=W\exp(-s^2/(2\lambda^2))$, $B_r=\{|x|_\infty\le r\}$ at integer radii, $b=2+\sqrt3$, $g=(1+\sqrt3)/2$, $\epsilon=.003$ and
$$
 \mathcal J=[-b,-g-\epsilon]\cup[-g+\epsilon,g-\epsilon]\cup[g+\epsilon,b].
$$
The three components are $J_i$ in increasing order. REVIEW58 A1 (me-spectral), A13 (mt-gaplaw) identify the fixed-radius long-time escape in $u=Jt$,
$$
 D(R)=D_R(\mathbb R),\qquad D_R(I)=\mathbb E\mu_o(I)-\sum_{x\in B_R}\mathbb E\sum_{e\in I}|\mathsf P_{\{e\}}(x,o)|^2 .
$$
Here $I$ is Borel, $\mu_o$ the site spectral measure and the inner sum over atoms. Include the whole continuous mass even on exceptional energy sets. The annular difference $A_{R,S}(I)=D_R(I)-D_S(I)$ for $0\le R<S$ removes it. No single sample reciprocity is assumed.

## 1. The free rows and the mark

Let $h_o$ be the column of $A_\phi$ from $o$ with that site removed. On the deletion set
$$
 C_r=\chi_{B_r\setminus\{o\}}(K^{(o)}-E)\chi_{B_{r+1}\setminus\{o\}},
 \quad z_r=\arg\min_{C_r z=h_o}\|z\|,
 \quad w_r=\delta_o+z_r,\quad N_r=\|w_r\|^2,\quad r\ge1.
$$
Use row and column restrictions and extend solutions by zero. Write $N_\infty=\sup_rN_r$, $F_{r,l}=1-N_r/N_l$ for $r\le l\le\infty$ with finite over infinity zero, and $F_r=F_{r,\infty}$. A hat omits $q_o$. Use
$$
 \nu_I(f)=\int_I\widehat{\mathbb E} f(E,\widehat q)\,dE,\qquad
 \mathfrak m_I(f)=\mathbb E\int_I f(E,\widehat q)\,\mu_o(dE).
$$

### Lemma 1. Exact continuous part and a sharper annular comparison

For each deterministic $E$, $\widehat{\mathbb P}(N_\infty=\infty)=\mathbf1_{\mathcal C}(E)$ for a Borel $\mathcal C$. For every Borel $I\subset\mathcal J$, $0\le f\le1$ Borel on energy and exterior and $t'>0$,
$$
 \rho_\lambda(b+t')\big[\nu_I(f)-16W|I|/t'\big]_+
 \le\mathfrak m_I(f)\le W\nu_I(f),\qquad
 d_{\rm c}(I)=\mathbb E\mu_o(I\cap\mathcal C)
 =\mathfrak m_I\{N_\infty=\infty\},                                      \tag{1}
$$
where $d_{\rm c}(I)=\mathcal T(\mathsf P_I(1-\mathsf P_{\rm pp}))$.
For integers $0\le R<S$, $r\ge1$, put
$u_r=\|\chi_{B_S\setminus B_R}w_r\|^2/N_r$, $U_r=\nu_I(u_r)$ and $L=\nu_I(F_r)$. Then
$$
 \begin{split}
 D_{r+1}(I)&\le\mathfrak m_I(F_r)\le W L,\\
 A_{R,S}(I)&\ge
 \rho_\lambda(b+t')\left[\left(\sqrt{U_r}-\sqrt{2 L}\right)_+^2-
                         16W|I|/t'\right]_+,\\
 A_{R,S}(I)&\ge \rho_\lambda(b+t')
      [U_r-\sqrt{|I|L}-16W|I|/t']_+ .                                \tag{2}
 \end{split}
$$
In the second line the truncation tolerance scales with the measured signal even when the signal is a small fraction of $|I|$.

**Proof.**

⟨1⟩1. The finite minima exist and are continuous. In fact $C_r^*$ is injective. A vector in its kernel extended by zero solves the entire homogeneous deletion equation by range one. At any occupied site of largest first coordinate if that coordinate is nonnegative, the row one step to its right has a single nonzero term. It avoids the deletion and the coefficient has modulus one. If all first coordinates are negative, use a leftmost occupied site and its left row. Both alternatives are impossible. Thus $z_r=C_r^*(C_rC_r^*)^{-1}h_o$. For $l\ge r$ restriction preserves the earlier equations. Orthogonality to the earlier kernel gives
$$
 \langle w_r,w_l\rangle=N_r,\qquad
 \|w_l-w_r\|^2=N_l-N_r .
$$
A finite limit therefore gives norm convergence to $w_\infty=\delta_o+z_\infty$. The limit solves the deletion equations row by row. Its diagonal product is square summable by rearrangement and bounded hopping. Conversely every domain solution bounds the minima by restriction.

⟨1⟩2. The solvability event has probability zero or one at each fixed $E$. Fix all nonroot coordinates except $q_y$. The domain and all equations except row $y$ are independent of this variable. The set of attainable pairs
$$
 \big(z_y,[(K^{(o)}-E)z]_y-q_y z_y-h_o(y)\big)
$$
from these partial solutions is empty or complex affine. A full solution exists exactly when this set meets the line $v=-q_y u$ in the two coordinates. A point other than zero works at most once, a line avoiding zero works except possibly for its parallel direction, and a set containing zero always works. Thus each section is null or conull. The event is Borel by ⟨1⟩1. Independently refreshing any finite list preserves the indicator almost surely by successive resampling, and the refreshed indicator is independent of the original list. Independence of all cylinders gives independence of itself. Take $\mathcal C=\{E:\lim_r\widehat{\mathbb E}N_r^{-1}=0\}$, Borel by bounded convergence.

⟨1⟩3. The upper mark bound follows by conditional averaging on sections from A1 (me-spectral). It applies also on every open finite square, as follows directly by integrating the imaginary diagonal resolvent divided by $\pi$. Conditional on the exterior the latter is the Poisson kernel in $q_o$ with centre $\Re\zeta$ and width $\Im\zeta\ge\eta$,
$$
 \zeta=E+i\eta+h_o^*(K^{(o)}_{\rm box}-E-i\eta)^{-1}h_o .
$$
The Gaussian integral is at most $W$. As $\eta\downarrow0$, except at finitely many deletion eigenvalues, it tends to $\rho_\lambda(E+h_o^*(K^{(o)}_{\rm box}-E)^{-1}h_o)$. Testing on continuous compactly supported functions and using the Poisson approximation to the spectral measure gives this density for the root average. The upper bound works at each site of any such finite deletion too.

⟨2⟩1. Fix $E$ and condition on all nonroot variables except the four neighbours' arithmetic mean $a$, retaining their centred differences. This scalar is independent Gaussian of standard deviation $\lambda/2$. Eliminate the remaining sites in the deletion, whose block is invertible almost surely by the preceding spectral bound. The shift in the real density argument is
$\sum_{j=1}^k c_j/(a-t_j)$ with distinct real $t_j$, $c_j>0$, $\sum c_j=4$ by diagonalizing the four-dimensional Hermitian Schur complement and dropping zero residues. This uses the adjoint, without a transpose symmetry assumption.

⟨2⟩2. The positive superlevel at $t'$ has length $4/t'$. Order the poles. In each interval from a pole to the next or to infinity the function decreases strictly from infinity to minus infinity or zero. The $k$ right endpoints of the superlevel therefore solve the degree-$k$ polynomial equation obtained by clearing denominators. Their sum is $\sum_j t_j+4/t'$ by the two leading coefficients. Left of the first pole the function is negative. Negation and reflection give the same length for the negative tail. The density of $a$ is at most $2W$, so exclusion costs at most $16W/t'$. Else the density after root averaging is at least $\rho_\lambda(b+t')$. This proves the lower mark inequality in a finite box even for tests using the neighbours.

⟨2⟩3. Couple the boxes to the plane. For bounded continuous cylinder tests restricted to $\mathcal J$ the integrals converge by A1 open strong resolvent convergence, absence of mass at deterministic endpoints and bounded convergence. The site measures and Borel tests are measurable by this exhaustion, bounded Borel extension and nonnegative approximation. Approximate $\mathbf1_I f$ in $L^1(\nu_{\mathcal J})$ by continuous cylinder functions clipped to $[0,1]$, using the generating finite-coordinate algebra and regularity on Euclidean spaces. The error in all marks is bounded by $W$ times this error. Thus the left side integral in the finite mark estimate converges even for the original test. Since the estimate itself used the original $I$, the cost retains $|I|$.

⟨1⟩4. At a visible atom normalize the projection column to be one at the root. This gives a deletion solution. Conversely for finite $N_\infty$,
$(K-E)w_\infty=(q_o-E-h_o^*z_\infty)\delta_o$.
If the coefficient is nonzero then $\int |x-E|^{-2}\mu_o(dx)<\infty$ by spectral inversion, including no atom at $E$. For any fixed sample the set of such energies has zero site measure. Indeed cover $[-j,j]$ by at most $2+2j/s$ grid intervals of length $s$. Each meeting the set where that integral is at most $j$ has mass at most $js^2$. Send $s\downarrow0$ and exhaust integer $j$. Thus finite minima at the mark give precisely the atoms up to a null set. The zero-one equality from ⟨1⟩2 transfers by the upper mark inequality and Tonelli, proving (1).

⟨1⟩5. On the finite branch write $v_\infty=w_\infty/\sqrt{N_\infty}$, on the infinite branch $v_\infty=0$, and put $v_r=w_r/\sqrt{N_r}$. By simplicity A3 (me-moments), at marked atoms $v_\infty$ gives the normalized eigenvector. The atomic mass beyond $r+1$ per unit mark is bounded by $\|w_\infty-w_r\|^2/N_\infty=F_r$ on that branch. On the continuous part $F_r=1$ almost everywhere. Also $A_{R,S}(I)=\mathfrak m_I(u_\infty)$ where $u_\infty$ is the squared annular norm of $v_\infty$.

⟨2⟩1. On the finite branch $\langle v_r,v_\infty\rangle=\sqrt{1-F_r}$ gives $\|v_r-v_\infty\|^2\le2F_r$. The difference of their rank-one projections has nonzero eigenvalues $\pm\sqrt{F_r}$ if they are independent, by trace and trace of the square, and is zero otherwise. Testing against any coordinate projection costs at most $\sqrt{F_r}$. Both bounds persist on the infinite branch by the zero convention. Apply the reverse triangle inequality in $L^2(\nu_I)$ to the annular vectors and separately Cauchy–Schwarz to $|u_r-u_\infty|$. Apply (1) to $u_\infty$ in both results. QED for (2) and the lemma by ⟨1⟩1–5.


## 2. A forced solution on arbitrary later squares

Write $P_r^0$ for the orthogonal projection onto $\ker C_r$ extended by zero (including at the root), and set $Z_{r,R}=\|\chi_{B_R}P_r^0\|^2$. For the full plane use the same superscript only for the deleted projection. Write $a_R=(2R+1)^2-1$ and
$$
 d_{r,R}=1-\|\chi_{B_R}v_r\|^2,\qquad
 v_r=w_r/\sqrt{N_r}
$$
including $r=\infty$ with Lemma 1's convention. Thus $\mathfrak m_I(d_{\infty,R})=D_R(I)$.

### Theorem 2. One-sided finite errors uniform over all later radii

At every real deterministic $E$, for integers $r\ge2$ and $0\le R\le r/2$,
$$
 \widehat{\mathbb E} Z_{r,R}\le 16\pi W a_R/r.                        \tag{3}
$$
At every exterior and energy, simultaneously for $r\le k\le l\le\infty$ with $k$ finite,
$$
 d_{k,R}\le d_{l,R}+Z_{r,R},\qquad
 F_{k,l}\le (\sqrt{d_{l,R}}+\sqrt{Z_{r,R}})^2.                       \tag{4}
$$
Thus for any Borel $I\subset\mathcal J$,
$$
 \begin{split}
 \mathfrak m_I\!\left(\sup_{k\ge r}d_{k,R}\right)
   &\le D_R(I)+16\pi W^2 a_R |I|/r,\\
 \sqrt{\mathfrak m_I(F_r)}
   &\le \sqrt{D_R(I)}+4 W\sqrt{\pi a_R |I|/r},\\
 D_R(I)&\ge
 \rho_\lambda(b+t')\left[\nu_I\left(\max_{k\in\mathcal K} d_{k,R}\right)
   - (16\pi W a_R/r+16W/t') |I|\right]_+ ,\qquad t'>0,                \tag{5}
 \end{split}
$$
where $\mathcal K$ is **any** nonempty finite list of integers at least $r$. In particular the last line uses only finite data. Replacing the maximum there by $\tfrac12 F_{r,l}$ for any finite $l\ge r$ also works.

**Proof.**

⟨1⟩1. On the deletion take a unit vector $f\in\operatorname{ran}P_r^0$ and the real multiplier $\chi(x)=\min(1,(2-2|x|_\infty/r)_+)$. The equation is homogeneous wherever $\chi\ne0$. All vectors after truncation have finite support. For $\eta=8/r$,
$$
 \|(K^{(o)}-E-i\eta)\chi f\|^2
 =\|[K^{(o)},\chi]f\|^2+\eta^2\|\chi f\|^2\le2\eta^2 .
$$
Indeed the unbounded diagonal commutes on this domain, the absolute hopping row and column sums of the commutator are bounded by $8/r$, and the cross term vanishes by self-adjointness. For $x\ne o$ in $B_R$, apply the **row** of $G^{(o)}=(K^{(o)}-E-i\eta)^{-1}$ and Cauchy–Schwarz. This gives
$$
 |f(x)|^2\le 2\eta^2\|(G^{(o)})^*\delta_x\|^2
 =2\eta\Im G^{(o)}_{xx}.
$$
The equality is by spectral calculus, with no equality of individual reversed entries required. The expectation of the imaginary diagonal is at most $\pi W$ by the one-site Schur formula at positive height in Lemma 1, applied on the plane deletion. Elimination of the complement is valid on its multiplication domain since it is self-adjoint with bounded hopping. Its resolvent is measurable by open exhaustion on the core as in A1. Sum the site bounds and take the supremum, proving (3).

⟨1⟩2. On finite $N_l$,
$$
 v_l=\sqrt{N_k/N_l}\,v_k+y,\qquad
 y=(z_l-z_k)/\sqrt{N_l},\quad \|y\|^2=F_{k,l}.
$$
The restriction of $y$ to the deleted $B_{r+1}$ belongs to $\ker C_r$, so $\|\chi_{B_R}y\|\le\sqrt{Z_{r,R}}\|y\|$. By Cauchy–Schwarz in the two scalar coefficients,
$$
 1-d_{l,R}\le
 \big(\sqrt{1-F_{k,l}}\sqrt{1-d_{k,R}}+\sqrt{F_{k,l}Z_{r,R}}\big)^2
 \le 1-d_{k,R}+Z_{r,R}.
$$
Also $\langle y,v_l\rangle=\|y\|^2$ by earlier-row orthogonality. Split the inner product inside and outside $B_R$ to obtain $\|y\|\le\sqrt{Z_{r,R}}+\sqrt{d_{l,R}}$ when $y\ne0$. The zero case is immediate. If $N_l=\infty$ then $d_{l,R}=1$, proving both inequalities directly.

⟨1⟩3. Measurability follows from the matrix formula in Lemma 1 and countable limits. Use (4) with $l=\infty$, take the supremum **before** averaging, and apply the upper mark inequality in (1) to (3). For the second inequality of (5) use Minkowski in $L^2(\mathfrak m_I)$. For the last line take $\nu_I$ first in (4), then use the lower mark bound on $d_{\infty,R}$, avoiding the inverse of the Gaussian prefactor in the projection error. For the variant, $F_{r,l}\le F_r\le2d_{\infty,R}+2Z_{r,R}$. QED by ⟨1⟩1–3.

**Comparison.** At $R=0$ the cardinality $a_R$ is zero and $d_{r,0}=1-1/N_r$ increases exactly. At positive radii the last line improves the direction of approximation needed for escape. It does not imply a lower bound for $A_{R,S}$ without controlling the mass lost after $S$. The middle line of (5) costs $a_R/r$ on the whole energy set, or $a_R|I|/r$ on a moving set. For example, if $D_R(I)\le C(R+1)^{-a}$ for $a>0$ and all $R\ge1$, take $R=\lfloor r^{1/(a+2)}\rfloor$ at $r\ge4$. Then $R\le r/2$, $a_R\le9r^{2/(a+2)}$ and (5) gives $\mathfrak m_I(F_r)\le (\sqrt C+12W\sqrt{\pi |I|})^2 r^{-a/(a+2)}$. This includes $a<1$ without a small-gap estimate.


### Corollary 3. The actual residual tested by the new rows

Take $1\le n<l<\infty$ and a deterministic real $E$. Use full vectors on $B_{l+1}$, and write $C$ for the rows of $K-E$ at $B_n\setminus\{o\}$ together with the coordinate row at $o$. Let $B'$ be the new rows on $B_l\setminus B_n$. Set
$$
 P=1-C^*(CC^*)^{-1}C,\quad
 G'=B'P(B')^*,\qquad h'=B'v_n.
$$
For each field $G'$ is positive definite and
$$
 \frac{F_{n,l}}{1-F_{n,l}}=\langle h',(G')^{-1}h'\rangle,\quad
 \sum_{j=1}^k F_{2^j,2^{j+1}}\mathbf1_{\{N_{2^j}\le U\}}
 \le1+\log U\quad(U\ge1,\ k\ge1).                                  \tag{6}
$$
In particular for any $c'>0$ and each energy
$$
 \limsup_{k\to\infty}\frac1k\sum_{j=1}^k\widehat{\mathbb E} F_{2^j,2^{j+1}}
 \le c'\log 2+
 \limsup_{k\to\infty}\frac1k\sum_{j=1}^k
     \widehat{\mathbb P}\{N_{2^j}>2^{c'j}\}.
$$
More sharply, for any Borel $I\subset\mathcal J$ and $0\le R\le n/2$, $n\ge2$,
$$
 \nu_I(F_{n,l})\le
 \left(\sqrt{\nu_I(d_{l,R})}+4\sqrt{\pi W a_R|I|/n}\right)^2.           \tag{7}
$$
There is no exceptional set of small singular values of $G'$ in (7).

**Proof.**

⟨1⟩1. By the deleted full rank argument of Lemma 1, adding a coordinate row at the root makes the stacked matrix full row rank, by expansion of any row dependence off the root first. Thus $P$ projects onto $\ker C$, and $B'P$ has full row rank. The earlier minimum $w_n$ is perpendicular to $\ker C$ even with unused columns added. The correction of least norm in this kernel solving $B'\Delta=-B'w_n$ is
$-P(B')^*(G')^{-1}B'w_n$. Its squared norm is $N_l-N_n$ by orthogonality. Divide by $N_n$ for the first formula.

⟨1⟩2. The indicated indices in (6) form an initial segment. Before its last term use $1-x\le-\log x$ for $0<x\le1$ and telescope the log ratios up to the last initial norm, at most $U$. Charge one for the final term and zero on an empty segment. Taking $U=2^{c'k}$ dominates every cutoff $2^{c'j}$ in the sum and gives the limsup statement after averaging. Finally take the $L^2(\nu_I)$ norm in (4) and use (3), proving (7). QED by ⟨1⟩1–2.

In particular the losses on $\{N_n\le U\}$ are summable for every fixed $U$, even before energy averaging. Large initial norms and large losses at once are the obstruction left by this argument. The finite Schur identity charges only those directions that overlap the residual. It supplies no independence between the Gram matrix and that residual.

## 3. Audit of the sixteen-annulus mechanism

Use $B=1024$, $A_0=10^6$, $\tau_0=10^{-7}$. The warning $X_n(E)$ is the maximum of $\|\chi_{B_n}v\|$ over unit vectors on $B_{4n}$ satisfying all homogeneous rows of $K-E$ on $B_{4n-1}$. The constraint has fewer rows than columns and its kernel projection is the limit of $(1+jD^*D)^{-1}$ for constraint matrix $D$. Thus the norm of the restricted projection is Borel. Define for $n\ge4$
$$
 p_n(E)=\mathbb P(X_n(E)>1/(Bn)),\quad H_n=\{E\in\mathcal J:p_n(E)\ge\tau_0\},
 \quad Q_n(I)=\int_I p_n^2,\quad V_n(I)=|H_n\cap I|.
$$

### Proposition 4. Simultaneous enlargement and tail transfer

At each real $E$, for integer $n\ge4$, $m=Bn$, $r=4m$, $\delta_n=400 B^2 m^{-6}$,
$$
 \begin{split}
 \mathbb P\{X_m(E)>1/(9\cdot2^{16}m)\}&\le(A_0 p_n(E))^{16}+\delta_n,\\
 \widehat{\mathbb E} F_{r,Br}&\le(A_0 p_n(E))^{16}+\delta_n+m^{-3},\\
 \widehat{\mathbb E} F_r
 &\le\min(1,(p_n(E)/\tau_0)^{16})+6m^{-3}.
 \end{split}                                                       \tag{8}
$$
Consequently for any Borel $I\subset\mathcal J$,
$$
 D_{4Bn+1}(I)\le W\nu_I(F_{4Bn})
 \le W\big[\tau_0^{-2}Q_n(I)+6(Bn)^{-3}|I|\big].                     \tag{9}
$$

**Proof.**

⟨1⟩1. For $0\le j<16$ let $a_j=1216+160j$. Use centres $z\in2n\mathbb Z^2$ with $||z|_\infty-a_j n|\le64n$ in family $j$. Their number is $260a_j$, the sum of $8i$ for 65 consecutive grid radii centred at $a_j/2$. This is at most $940160<A_0$. Their $B_{4n}$ squares lie strictly between radii $m,4m$ since $1216-68>B$ and $3616+68<4B$. Distinct families have disjoint squares since $160>136$. By A1 magnetic covariance each centre fails with probability $p_n(E)$. The chance all families have some failed centre is at most $(A_0p_n)^{16}$ by a union bound in each and independence between families at fixed energy.

⟨1⟩2. Require spectral distance at least $m^{-8}$ from $E$ on the sixteen **undeleted** open $B_{a_j n}$ and on the **deleted** open $B_{4Bm}$. By the finite averaging argument of Lemma 1 summed over sites, failure costs at most
$2W m^{-8}[16(9m)^2+(9Bm)^2]\le\delta_n$.
No independence from the family tests is asserted. This bound uses no resolvent estimate on an open boundary from a plane gap.

⟨1⟩3. On success take any fully passing family and put $d'=a_jn$. If $v$ is homogeneous in its squares' interiors, write $b_z=\|\chi_{z+B_n}v\|$. At any of its centres,
$$
 b_z\le m^{-1}\|\chi_{z+B_{4n}}v\|
 \le(5/m)\max_{|z'-z|_\infty\le4n}b_{z'}
$$
on the grid by the cover of 25 squares. Cover $B_{d'+1}\setminus B_{d'-1}$ by starting centres of radial deviation at most $2n$ since every site has a centre within $n$. Before the last of sixteen iterations the deviation is at most $(2+15\cdot4)n<64n$, and the terminal masses need only the norm bound. Sum squares over at most $A_0$ starting centres to get layer norm at most $1000(5/m)^{16}\|v\|$.

⟨1⟩4. Cut a unit trial for $X_m$ to $B_{d'}$. The indicator commutator is supported in both slots on the two layers and has norm at most eight by the hopping bound. Inverting the undeleted interior block bounds the norm on $B_m$ by
$$
 b_m'=8000\cdot5^{16}m^{-8}\le(9\cdot2^{16}m)^{-1}.
$$
All trials use this same event. Likewise cut $z_r$ there. Its source is unchanged and the homogeneous rows for $w_r$ on the annuli are available. The residual on the whole larger deletion costs at most $8000(5/m)^{16}\sqrt{N_r}$. Subtract the open deleted inverse applied to the residual. This gives an admissible solution with zero free last layer, so
$\sqrt{N_{Br}}\le(1+b_m')\sqrt{N_r}$ and $F_{r,Br}\le2b_m'\le m^{-3}$. Both constant comparisons follow at $m=4096$ by $9\cdot2^{16}8000\cdot5^{16}\le4096^7$, $16000\cdot5^{16}\le4096^5$ and improve thereafter. Average over the full field, since the free loss ignores $q_o$.

⟨1⟩5. Along $n_j'=B^jn$ put $p_j'=p_{n_j'}(E)$, $m_j=Bn_j'$. If $p_0'\le\tau_0$ all $p_j'\le\tau_0$ by the first bound of (8), as $(A_0 p)^{16}\le10^{-9}p$ on $[0,\tau_0]$ and $\delta_n\le\tau_0/4$. Summing the recursion on finite prefixes and using $(A_0p_j')^{16}\le p_j'/2$ from $j=1$ gives
$$
 \sum_{j\ge0}(A_0p_j')^{16}
 \le2(A_0p_0')^{16}+\sum_{j\ge0}\delta_{n_j'}.
$$
The products of successive norm ratios decrease to $N_r/N_\infty$, including zero. The complement is bounded by the sum of the step losses. Apply monotone convergence to that sum, using $\delta_{n_j'}\le m_j^{-3}$, $2(A_0\tau_0)^{16}\le1$ and $3/(1-B^{-3})<6$. For $p_0'>\tau_0$ charge one. Lemma 1 and $\min(1,x^{16})\le x^2$ give (9). QED by ⟨1⟩1–5.


## 4. Gaussian shifts, erased components and broad intervals

For this section $\Phi_{\rm G}$ and $\varphi_{\rm G}$ are the standard Gaussian distribution function and density. Set
$$
 s_n=\lambda/(8n+1),\qquad
 \alpha_0=\Phi_{\rm G}^{-1}(3.5\tau_0)-\Phi_{\rm G}^{-1}(\tau_0)>0,
 \qquad e_n=s_n\alpha_0 .
$$
Let $\mathcal B_n^0$ be the set of real warning energies for the field on $B_{4n}$ after subtracting its sample mean. Write $a_n(E)=\mathbb P(E\in\mathcal B_n^0)$. A centred field has the induced Gaussian law on the zero-sum subspace, without any further independence claim.

### Proposition 5. Length loss and overlap at the benchmark

For every integer $n\ge4$ and each $J_i$, $H_n\cap J_i$ is a finite union of compact intervals, possibly including singleton components. It is nonempty. For $n\ge10^6$ let $\mathcal L_{n,i}$ be the multiset of lengths of its components. Then
$$
 \begin{split}
 V_{Bn}(J_i)&\le\sum_{d'\in\mathcal L_{n,i}}(d'-2 e_n)_+,\\
 V_n(J_i)&\ge 2e_n,\qquad
 Q_n(J_i)\ge 2\tau_0^2 e_n .                                       \tag{10}
 \end{split}
$$
In fact the derivative obeys, at every real energy and every $n\ge4$,
$$
 p_n'(E)=-s_n^{-1}\mathbb E[Y_n\mathbf1_{\{X_n(E)>1/(Bn)\}}],
 \qquad
 |s_np_n'(E)|\le \varphi_{\rm G}(\Phi_{\rm G}^{-1}(p_n(E))),
 \quad Y_n=\frac{\sum_{x\in B_{4n}}q_x}{\lambda(8n+1)}.               \tag{11}
$$
For each $L'>0$ put
$M_n(L')=\sup_u |[u-L's_n,u+L's_n]\cap\mathcal B_n^0|/s_n$.
For any Borel $I\subset\mathcal J$,
$$
 Q_n(I)\le\left[2\Phi_{\rm G}(-L')+
            \mathbb E M_n(L')/\sqrt{2\pi}\right]\int_I p_n(E)\,dE .
                                                                         \tag{12}
$$
Conversely if $a_n\ge d_0>0$ almost everywhere on an interval $U\subset I$, then
$$
 Q_n(I)\ge d_0^2(1-2\Phi_{\rm G}(-L'))^2 (|U|-2L's_n)_+ .             \tag{13}
$$

**Proof.**

⟨1⟩1. Orthogonal decomposition separates the mean $s_n Y_n$ from the centred field. Adding a constant to all sites translates the warning set by that same constant. Hence $p_n=a_n*(s_n^{-1}\varphi_{\rm G}(\cdot/s_n))$, and differentiation gives (11) including the minus sign. Gaussian derivatives are integrably dominated on compact shifts. In fact this is entire in the shift by the same domination on compact complex disks. At fixed field $X_n(E)\to0$ as $|E|\to\infty$ by the interior equation and bounded norm of the finite matrix. Thus $p_n$ tends to zero by bounded convergence and is not identically $\tau_0$. Real level crossings at $\tau_0$ are isolated, so only finitely many lie on the compact windows.

⟨2⟩1. At each finite $E$, $0<p_n(E)<1$. For positivity choose all diagonals equal to $E$ and use a homogeneous wave at clean energy zero. Here is an explicit construction also for other clean energies. Take $e^{ik_2 x_2}f(x_1)$, $f(x_1+3)=e^{ik_1}f(x_1)$. Substitution gives diagonal $-2\cos(k_2-\phi j)$ for $j=0,1,2$ and horizontal entries $-1$ with wrap phase and its adjoint. Expansion of $\det(E-K_0)$ gives $E^3-6E+2\cos k_1+2\cos(3k_2)$ using the three cosine phases. For $E=0$ choose both cosines zero. A nonzero null vector gives the wave. Normalize $\max_j|f(j)|=1$. Its core norm is at least $\sqrt{(2n+1)\lfloor(2n+1)/3\rfloor}$ and its full norm at most $8n+1$. The ratio exceeds $1/(Bn)$. It persists under sufficiently small perturbations by full rank of the homogeneous row matrix, proved as in Lemma 1 without the deletion. For strict upper bound choose all $q_x$ with $|q_x-E|>8Bn$ so the interior norm is at most $4/(8Bn)$ by the equations. Both open events have positive probability.

⟨2⟩2. Among all events of probability $p$ the expectation of $Y_n$ times the event indicator is largest on the upper half-line of that probability. Indeed subtract its endpoint from $Y_n$ before comparing the two integrals and compare signs. Reflection gives the negative extreme, and integration of the Gaussian derivative gives the bound in (11). The chain rule makes $\Phi_{\rm G}^{-1}(p_n)$ Lipschitz with constant $s_n^{-1}$.

⟨1⟩2. By Proposition 4, $p_n\le3.5\tau_0$ implies $p_{Bn}<\tau_0$ since $.35^{16}+\delta_4<10^{-7}$. On $H_n^c\cap\mathcal J$, $p_{Bn}\le p_n/(4B)+\delta_n$. Thus the sets are nested along every $B$-ladder and
$$
 \tau_0^2V_n(I)\le Q_n(I),\qquad
 Q_{Bn}(I)\le V_n(I)+(8B^2)^{-1} Q_n(I)+2|I|\delta_n^2 .               \tag{14}
$$
Here square off $H_n$ using $(x+y)^2\le2x^2+2y^2$. If $H_n\cap J_i$ were empty, it would stay empty. Multiplying (14) by $(Bn)^2$ gives a contraction by $1/8$ with additive error tending to zero. Iteration gives $n_j'^2 Q_{n_j'}(J_i)\to0$ along $n_j'=B^jn$. Equation (9) then contradicts
$D_R(J_i)\ge1/(35000\max(R,55000)^2)$ at $R=4Bn_j'+1$, by A9(iii) (mk-escape) and A10 (mk-third).

⟨1⟩3. Both endpoints of each $J_i$ have $p_n<\tau_0$ for $n\ge10^6$. A2 (me-gap) at the clean outer distance one and A4 (me-certificate) at the inner endpoints give
$\sum_x e^{.002|x-y|_1}\mathbb E |G_{xy}(E+i\eta)|^{2/3}\le10^5$ for $\eta>0$. This uses the recorded computer-assisted scope of A4.

⟨2⟩1. Cut a unit trial to $B_{2n}$. Its residual has norm at most eight on $Y=B_{2n+1}\setminus B_{2n-1}$. On the warning event
$\liminf_{j\to\infty}\|\chi_{B_n}G(E+i/j)\chi_Y\|\ge1/(8Bn)$ almost surely. Indeed the additional imaginary term tends to zero uniformly in the trial, by strong convergence of $j^{-1}G$ to zero at a deterministic nonatom (A1), followed by finite-rank restriction on the right. Bound the operator norm to power $2/3$ by the sum of entry powers and apply Fatou and the endpoint bound with sources in $Y$. This gives
$p_n\le(8Bn)^{2/3}(4n+3)^2\,10^5 e^{-.002n}<\tau_0$
on the indicated range, by replacing the first power with $8Bn$, checking with $e^{2000}>2^{2000}$ at $10^6$ and logarithmic differentiation thereafter.

⟨2⟩2. Every point of $H_{Bn}\cap J_i$ has $p_n>3.5\tau_0$ and hence lies farther than $e_n$ from each endpoint of its containing component at size $n$ by (11). Trimming both ends proves the first inequality of (10), and nonemptiness at $Bn$ and (14) prove the others.

⟨1⟩4. The overlap is at a common energy. For two independent samples, condition on both centred fields and use independent mean translations. Tonelli gives $Q_n(I)$ as the expected common length in $I$. On each centred sample, mean translations larger than $L's_n$ cost at most $2\Phi_{\rm G}(-L')$ in probability. On the remainder use the maximum density and the centred length in that energy interval, giving (12) after averaging, multiplying by $p_n$ and integrating. The supremum defining $M_n$ is measurable since translated interval integrals are continuous in the centre and a countable dense set suffices. For (13) use the convolution on the interval with both ends trimmed by $L's_n$ and then square. QED by ⟨1⟩1–4.

### Proposition 6. A fixed-model obstruction to a pathwise short-interval argument

For every integer $n\ge4$ and each clean band $U$ (the three bands in REVIEW58 A4), the actual sample warning set contains **all of** $U$ with probability at least
$$
 \left[2\varepsilon_n\rho_\lambda(\varepsilon_n)\right]^{(8n+1)^2},
 \qquad \varepsilon_n=10^{-8n-4}.
$$
With $\varepsilon_n/2$ in place of $\varepsilon_n$ the same assertion holds for $\mathcal B_n^0$. In particular two samples can share a whole band even after the independent translations. These probabilities shrink very fast. The assertion rules out a pathwise bound requiring thin components almost surely at each scale. It does not show that an interval persists with probability uniformly bounded below.

**Proof.**

⟨1⟩1. Every energy in $U$ admits the wave in Proposition 5 by $|E^3-6E|\le4$ on the clean bands, verified at the endpoints and by monotonicity on each band. For a field with $|q_x|\le\varepsilon_n$ on the square, extend it by zero. Keep the two leftmost columns of the clean wave. Solve the full equation successively for the next column using the horizontal hopping coefficient $-1$ on every row of the infinite vertical line. This supplies a trial before restriction and normalization, and imposes the required equations throughout $B_{4n-1}$.

⟨1⟩2. If the running maximum of column errors in the sup norm is $d''$, the next error is at most $(|E|+2+1+\varepsilon_n)d''+\varepsilon_n\le7d''+\varepsilon_n$, by the two vertical unit entries, one previous column and the clean wave bound. Through the square it is at most $10^{8n}\varepsilon_n=10^{-4}$. The core norm is therefore at least $\sqrt{(2n+1)\lfloor(2n+1)/3\rfloor}-10^{-4}(2n+1)$. The full norm is at most $(1+10^{-4})(8n+1)$. The ratio is larger than $1/(Bn)$ for $n\ge4$, uniformly in $E$. Independence and the Gaussian minimum on the restricted cube give the displayed probability. If all original coordinates are at most $\varepsilon_n/2$ in modulus then all centred coordinates are at most $\varepsilon_n$. This proves the centred bound and independent intersection claim. QED by ⟨1⟩1–2.


## 5. Removing a further part of the actual energy windows

Here the target is to force genuine passes on intervals of $\mathcal J$, independently of the as yet unbounded widths of the persistent components. This develops the clipping construction of [Campaign 6 MASS §4](../../campaign6/synthesis/MASS.md). Two changes are to reserve a smaller positive form and maximize a scalar quadratic in the weighted column estimate, and to keep the curvature of the Gaussian exponent by a tangent estimate in the overflow calculation. The construction is rederived below. The only imported tilted-law data are the percentages of REVIEW58 A4 (me-certificate), with that item's computer-assisted qualification. The new arithmetic comparisons can be checked in [constants.py](../checks/MASS/constants.py).

### Theorem 7. A smaller uncertified energy region and an atomic sector

Set $b_1=327/100$, $s=2/3$, $w=.001$, $G(z)=(K-z)^{-1}$ and $K_0=-A_\phi$. Put
$$
 \mathcal L=\{|E|\ge b_1\}\cup\{||E|-g|\le\epsilon\},
 \qquad \mathcal J'=\mathcal J\cap[-b_1,b_1].
$$
Then for every $y\in\mathbb Z^2$, $\eta\ne0$ and $|E|\ge b_1$,
$$
 \sum_x e^{w|x-y|_1}\mathbb E |G_{xy}(E+i\eta)|^s \le12000 .            \tag{15}
$$
In particular $\mathsf P_{\mathcal L}=\mathsf P_{\mathcal L}\mathsf P_{\rm pp}$ almost surely. With $M=(2\pi)^{-1/2}$ and $\mathcal Q(t)=\int_t^\infty\varphi_{\rm G}(v)\,dv$, define
$$
 c_{\rm at}=2[\mathcal Q(8.36)-112 e^{-48}]>e^{-37.5},\quad
 C_{\rm out}=(20M\lambda^{-1/3}\,10^5+1)(1+8/w)^2 .
$$
For each integer $R\ge0$,
$$
 \begin{split}
 \mathbb E\mu_o(\{|E|\ge b_1\})&\ge c_{\rm at},\\
 d_{\rm c}(\mathbb R)&\le1-c_{\rm at},\\
 D(R)&\le D_R(\mathcal J')+ C_{\rm out} e^{-w(R+1)/4}
 \le1-c_{\rm at}+C_{\rm out} e^{-w(R+1)/4}.                           \tag{16}
 \end{split}
$$
Also $H_n\subset\mathcal J'$ for $n\ge10^6$.

**Proof.**

⟨1⟩1. Checkerboard conjugation followed by negation and $q\mapsto-q$ reduces (15) to $E\ge b_1$ for both signs of height. By A4 the clean norm is $D=1+\sqrt3$. For $p(x)=x^3-6x$, $p(K_0)$ is minus the sum of ordinary translations by the four axial vectors of length three. Indeed the three straight hops have product $-1$ since $3\phi=2\pi$. The three orders of two parallel steps with one perpendicular step cancel by the three cube roots of unity. For a nearest-neighbour endpoint the relative factors from three collinear paths, four other adjacent backtracks and two detours sum to $3+4+2\cos\phi=6$. Write $x\sim_3 j$ for the resulting length-three edges. Since $p(D)=4$ and $p'(x)\le 3D^2-6<50/3$ on $[-D,D]$, spectral calculus gives
$$
 \tfrac34(D-K_0)\ \ge\ a_0(4-p(K_0)),\qquad a_0=.045,\qquad
 \langle f,(4-p(K_0))f\rangle=\sum_{\{x,j\}:x\sim_3j}|f(x)+f(j)|^2 .
$$

⟨1⟩2. Let $c=.5$, $u_x=(c-q_x)_+$ and call $j$ high when $q_j>c$. Use
$$
 k_{x,j}=1+\#\{y\sim_3 x:y\ne j,\ q_y>c\},\quad
 r_j'=\sum_{x\sim_3 j}\frac{a_0 u_x}{k_{x,j}a_0+u_x},\qquad
 V_c(j)=\min(q_j,c+r_j'),\quad D_j'=q_j-V_c(j).
$$
The quantity $r_j'$ is independent of $q_j$. If $j$ is high and $x$ low, then $k_{x,j}$ counts all high neighbours of $x$. Completing a square gives
$$
 a_0|f(x)+f(j)|^2+(u_x/k_{x,j})|f(x)|^2
 \ge \frac{a_0u_x}{k_{x,j}a_0+u_x}|f(j)|^2 .
$$
Each low-site contribution is used at most once in total. The high-to-high edges have $u_x=0$. Thus the diagonal multiplication by $V_c$ satisfies
$$
 D-K_0+c-V_c\ge (D-K_0)/4 .
$$
This first holds on finite vectors and then on the multiplication domain by truncating. The operator $K_0+V_c$ is self-adjoint there and its domain contains that of $K$, since $|V_c(j)|\le |q_j|$. In particular $G_c=(K_0+V_c-E-i\eta)^{-1}$ exists and $G=G_c-G_cD'G$ on columns, with $D'G\delta_y\in\ell^2$. Local dependence of $V_c$ and open exhaustion ensure measurability for positive or negative nonzero height.

⟨1⟩3. We claim the **deterministic** column cost is at most 235,
$$
 \sum_x e^{w|x-j|_1}|G_c(x,j)|^s\le235 .                            \tag{17}
$$

⟨2⟩1. For a positive integer $l$ take $d(x)=\operatorname{dist}(|x-j|_1,2l\mathbb Z)$ and $k=.13$. Conjugate $E+i\eta-K_0-V_c$ by multiplication by $e^{kd}$ on the left and its inverse on the right, both bounded domain-preserving at fixed $l$. Edge increments are $\pm1$, hence the real part of conjugated $K_0$ is $\cosh(k)K_0$ by Hermiticity. The real part of the full conjugated denominator is at least
$$
 .0125\,1+C_0,\qquad C_0=.002\,1+(D-K_0)/4 .
$$
Indeed $E-c-D\cosh(k)>.0145$ by $D<2.7321$ and $\cosh(k)\le1+k^2/2+k^4/24+2k^6/720$.

⟨2⟩2. We have $\langle\delta_j,C_0^{-1}\delta_j\rangle<10.5$. Let $v=2.74$ so $D<v<D+.008$. Use
$$
 C_0^{-1}\le4(v-K_0)^{-1}
 =4(v^2+vK_0+K_0^2-6)(p(v)-p(K_0))^{-1}.
$$
The second factor preserves $j+3\mathbb Z^2$, on which the compression of the first polynomial is $(v^2-2)1$. The odd diagonal moments of $p(K_0)$ vanish and the even moment at $2i$ is $\binom{2i}{i}^2$. Indeed the number of returns with $2h$ horizontal steps is $(2i)!/[h!^2(i-h)!^2]$, and summation uses the coefficient of degree $i$ in $(1+x)^{2i}$. For $i\ge0$, $\binom{2i}{i}^2\le16^i/(3i+1)$ by induction using $(2i+1)^2(3i+4)\le(2i+2)^2(3i+1)$. The convergent clean geometric series thus bounds the diagonal by
$$
 \frac{4(v^2-2)}{p(v)}
 \left[1+\frac13\log\frac1{1-16/p(v)^2}\right]<10.5.
$$
The logarithm is below $2.9$ by comparing its argument with the positive exponential series through degree ten.

⟨2⟩3. For $f=-e^{kd}G_c\delta_j$ the right-hand side is $\delta_j$. By ⟨2⟩1–2 and Cauchy–Schwarz in the $C_0$ form,
$$
 .0125\|f\|^2
 \le |f(j)|-\langle f,C_0 f\rangle
 \le |f(j)|-|f(j)|^2/10.5\le 10.5/4 .
$$
The maximization saves a factor four relative to dropping this entire form after bounding the source entry. Remove the fold by Fatou as $l\to\infty$. Hölder with exponents $3,3/2$ bounds the cube of the left side in (17) by
$$
 \frac{10.5}{4\cdot.0125}
 \left(1+\frac{2}{\exp(k-w/s)-1}\right)^4 <235^3
$$
using the geometric sums in both coordinates and the exponential through degree three. This proves (17).

⟨1⟩4. We need a one-sided Gaussian estimate. For $v$ a standard real normal, $a\ge 5/2$ and $z'\in\mathbb C$,
$$
 \frac{\mathbb E (v-a)_+^s |v-z'|^{-s}}{\mathbb E |v-z'|^{-s}}
 \le M e^{-a^2/2} a^{-1/3}
 \left(2.56+\frac{s(3.32+1.28)}{a^2}+a^{-2s}\right).                 \tag{18}
$$

⟨2⟩1. Jensen bounds the denominator below by $(1+|z'|^2)^{-s/2}$. Put $v=a+x/a$ on the contributing ray. The density with Jacobian is at most $Me^{-a^2/2-x}/a$. Use
$\sqrt{1+|z'|^2}\le|v-z'|+\sqrt{1+v^2}$ and subadditivity at $s$. The term cancelling the denominator costs $a^{-1-s}$ after removing the Gaussian prefactor because $\int_0^\infty x^se^{-x}\,dx\le1$ by Jensen. In the other term use
$\sqrt{1+v^2}\le a+(x+1/2)/a$, $(1+y)^s\le1+sy$ for $y\ge0$, and $|v-z'|=|x-a(z'-a)|/a$.

⟨2⟩2. For $h=s,1+s$ the density $x^h e^{-x}$ on the positive ray has mass bounded by $m_h=1,1+s$, respectively, by Jensen and integration by parts. Its maximum is $(h/e)^h$. Integrating the bound $\min(m_h,2(h/e)^h r)$ for its mass within distance $r$ of any complex pole against $s r^{-1-s}dr$ gives
$(2(h/e)^h)^s m_h^{1-s}/(1-s)<2.56,3.32$, respectively, by raising to the ninth power and $e>2.718$. This proves (18).

⟨2⟩3. Conditional on the exterior of $j$, $G_{jy}$ has a constant numerator over $\lambda v_j-\zeta$ by Schur elimination. Apply (18) at $a=5(c+r_j')$ and multiply by $\lambda^s$. At $a=5/2$ the bound is below $.0149$ by $\lambda^s<.342$, $M<.399$, $(5/2)^{-1/3}<.737$, $(5/2)^{-2s}<.295$ and $e^{-25/8}<.044$. The powers decrease and
$$
 \frac{25}2[(c+r_j')^2-c^2]\ \ge\ 15r_j'-1/8
$$
by completing the square at $r_j'=.1$. Hence
$$
 \mathbb E|D'_jG_{jy}|^s\le .0149\cdot1.134\,
          \mathbb E[e^{-15r_j'}|G_{jy}|^s] .                          \tag{19}
$$
This includes zero conditional numerators.

⟨1⟩5. Tilt by $|G_{jy}|^s$ normalized to mean one when that mean is positive. It is finite at fixed height. Schur elimination at any site gives an affine numerator and an affine denominator in that site's Gaussian variable. Hence its conditional law under the tilt has density proportional to
$e^{-v^2/2}|c_1v+c_2|^s/|v-z'|^s$ for suitable constants, almost surely under the tilt. Use only A4's upper percentages for $|v|>i/8$, $i=4,\ldots,20$, with $p_3'=100$,
$$
 (p_4',\ldots,p_{20}')=(93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17).
$$
These are the referee's item relying on the source's integer programs for the tail list.

⟨2⟩1. The four counts $k_{x,j}$ depend on none of the four $x\sim_3 j$, by absence of triangles and exclusion of $j$. For any such neighbour replace $u_x$ by the lower bound $(.5-.2|v_x|)_+$. The exponential is then nondecreasing in $|v_x|$. Dominate its expectation given all other sites by rounding up to $i/8$ with the above cumulative tails, using one beyond $20/8$ and the positive exponential polynomial in the denominator. The bound at count $k'$ is
$$
 \beta_{k'}=\frac{17}{100}+
 \sum_{i=4}^{20}\frac{p_{i-1}'-p_i'}{100}
 \left(\sum_{h=0}^5\frac{t_{k',i}^h}{h!}\right)^{-1},
 \qquad
 t_{k',i}=\frac{15a_0(.5-i/40)}{k'a_0+.5-i/40}.
$$
Successive conditioning on the four sites thus leaves the mean of the product of the four $\beta_{k_{x,j}}$.

⟨2⟩2. Hölder with four equal exponents bounds this by the maximum of the fourth moments of those factors. For each count the three high indicators have conditional probabilities at most $.17$ given all other coordinates. Since $\beta_{k'}$ increases, replace one indicator at a time by an independent Bernoulli with parameter $.17$, integrating out that coordinate first. This gives
$$
 \mathbb E_{\rm tilt} e^{-15r_j'}
 \le\sum_{h=0}^3\binom3h .17^h .83^{3-h}\beta_{1+h}^4<.245
$$
by rational substitution. Overlaps of the counts are allowed. No tilted independence is assumed.

⟨1⟩6. To absorb (19), first the unweighted sum of $s$-powers of a full column is finite uniformly in the field at fixed nonzero height. Use the same folded distance as in ⟨1⟩3 at exponent $\log(1+|\eta|/8)$. The change of hopping norm is at most $|\eta|/2$ by absolute row and column sums. The Neumann series costs at most $2/|\eta|$ for the conjugated inverse. Fatou and Hölder as in (17) with zero final weight give finiteness. Now let $Z_l'$ denote the expected sum in (15) with weight $e^{w\min(|x-y|_1,l)}$. In the inverse identity of ⟨1⟩2 the intermediate sum converges absolutely by Cauchy–Schwarz. Raise to power $s$, use subadditivity and
$\min(|x-y|_1,l)\le|x-j|_1+\min(|j-y|_1,l)$. Apply (17) before averaging the rest. Tonelli and (19) give
$$
 Z_l'\le235+235\cdot.0149\cdot1.134\cdot.245\, Z_l'
 \le235+.98 Z_l'.
$$
Monotone convergence gives (15). A4 on the inner strips and A3 (me-moments) give the pure point assertion. The endpoint calculation of Proposition 5 applied now at every $|E|\ge b_1$ gives $p_n<\tau_0$ for $n\ge10^6$, even with $w=.001$ since $e^{1000}>2^{1000}$.

⟨1⟩7. We count a definite amount of launch mass in the two outer tails. For a trial at the origin take
$$
 \psi=[1+aK_0+c'(K_0^2-4)+f'p(K_0)]\delta_o,
 \qquad a=2/5,\quad c'=1/8,\quad f'=1/26 .
$$

⟨2⟩1. Before multiplication by the coefficients the supports are disjoint at Manhattan distances zero, one, two, three, with $1,4,8,4$ entries of modulus one. For distance two the four returns cancel, each axial entry comes from a single path and each corner has modulus $|1+e^{i\phi}|=1$. At distance three use ⟨1⟩1. Only successive distances couple and $K_0(K_0^2-4)=p(K_0)+2K_0$. Thus
$$
 U_2=\|\psi\|^2=1+4a^2+8(c')^2+4(f')^2,\quad
 U_4=\sum_x|\psi(x)|^4=1+4a^4+8(c')^4+4(f')^4,\quad
 U_K=\langle\psi,K_0\psi\rangle=8a+16ac'+8c'f'.
$$
The random part of the quadratic form is centred Gaussian of variance $\lambda^2 U_4$. Its Rayleigh quotient exceeds $b_1$ with probability $\mathcal Q(t_*)$, where $8.3<t_*=5(b_1U_2-U_K)/\sqrt{U_4}<8.36$ by squaring. Checkerboard conjugation and Gaussian symmetry give the negative trial.

⟨2⟩2. In an open square use magnetic translates with supports inside it. Two different centres have correlation of the standardized random parts at most $.43$ for each sign. Indeed the two central contributions to the product of squared profiles are at most $2a^2$ in total, the remaining terms at most $U_4-1$ by Cauchy–Schwarz. Divide by $U_4\ge1$. Joint success costs at most $e^{-8.3^2/1.43}<e^{-48}$ by the Gaussian exponential bound for their sum. Keep each success having no other success of the same sign within Manhattan distance seven. There are at most $112$ competitors. Retained supports are disjoint and joined by no hopping edge. The min-max principle on their span bounds the corresponding signed eigenvalue count below by their number. Take expectations and sum both signs, obtaining the stated $c_{\rm at}$ per eligible centre. Integration by parts gives $\mathcal Q(t)\ge M t e^{-t^2/2}/(1+t^2)$ for $t>0$. At $8.36$ the lower exponential polynomial through degree six at $37.5-8.36^2/2$ and $M>.398$ give $2\mathcal Q(8.36)e^{37.5}>1.10$, while $224e^{-10.5}<.01$.

⟨2⟩3. Expected normalized counts converge to the plane site measure. For any sequence of sites whose distance to the boundary tends to infinity, recenter the boxes using magnetic translations and couple to the original plane field. Extending by the exterior diagonal, the operators eventually agree on each finite core vector. The uniform nonreal resolvent bound gives convergence first on the image of the core under $K-i$ and then everywhere. Hence site measures converge weakly, with no plane endpoint atoms almost surely by A1. Bounded convergence gives convergence in expectation along every such sequence, hence uniformly as distance from the boundary increases. Boundary strips of fixed width have vanishing relative size. This proves the first line of (16) and the defect bound.

⟨1⟩8. Use (15) and A4 with common constants $10^5,w$. For $d'=|x-o|_1$ restrict $\mathcal L$ to $[-H',H']$ with $H'=5e^{wd'/2}$. A3 bounds the expected variation of the spectral matrix entry there by $4H'M\lambda^{-1/3}10^5 e^{-wd'}$. Off this interval the expected variation is at most $(4+\lambda^2)/(H')^2$ by Cauchy–Schwarz on spectral partitions, translation, and $\mathbb E\|K\delta_o\|^2=4+\lambda^2$. The squared atomic entries cost at most their moduli, and there is no continuous part on $\mathcal L$. Summing outside $B_R$ while retaining $e^{-w(R+1)/4}$ costs at most $(1+8/w)^2$ by geometric summation. The remaining set is covered by $\mathcal J'$ up to null endpoints, so (16) follows. QED by ⟨1⟩1–8.


## 6. A uniform estimate after one pass and a genuine annular lower bound

### Theorem 8. Decay on the passed portion of each window

For every $n\ge10^6$ and fixed $E$ with $p_n(E)\le\tau_0$, every integer $r\ge4Bn$ satisfies
$$
 \widehat{\mathbb E} F_r
 \le 4\exp\!\left[-(\log8)\left(\frac{r}{4B^2n}\right)^{3/10}\right].     \tag{20}
$$
In particular for $I\subset\mathcal J$ Borel,
$$
 D_{r+1}(I)\le W V_n(I)+4W |I|
 \exp\!\left[-(\log8)\left(\frac{r}{4B^2n}\right)^{3/10}\right] .          \tag{21}
$$
There is a fixed interval of length $10^{-8}$ **inside each $J_i$** starting at each endpoint (or ending there) where $p_{10^6}\le\tau_0$. On all these intervals (20) holds and the spectral projection is almost surely pure point.

**Proof.**

⟨1⟩1. Set $n_j'=B^jn$, $m_j=Bn_j'$, $\theta_j=(Bn)^{-8^j}$, $P_j'=\mathbb P(X_{n_j'}(E)>\theta_j)$. Use the families and cuts of Proposition 4 with threshold $\theta_j$ and excluded distance $\theta_j^6$ on both types of squares. The probability of failure is at most
$$
 (A_0P_j')^{16}+400B^2 m_j^2\theta_j^6 .
$$
On success the bound after the sixteen iterations and inversion is
$8000\cdot5^{16}\theta_j^{10}$, since the layer estimate used $5\theta_j$ at each iteration. This is at most $\theta_{j+1}=\theta_j^8$ by $Bn\ge10^9$. The corresponding $F_{4m_j,4Bm_j}$ is at most twice that bound.

⟨1⟩2. Inductively $P_j'\le A_0^{-1}8^{-8^j}$. At $j=0$ this follows from $\tau_0=10^{-7}$. The sixteenth power at $j$ costs at most half the claimed bound at $j+1$ by $2A_0\le8^8$. Also $m_j\le(Bn)^{8^j}$, so the spectral exclusion costs at most $400B^2(10^9)^{-4\cdot8^j}\le(2A_0)^{-1}8^{-8^{j+1}}$. Both the latter comparison and $16000\cdot5^{16}\theta_j^{10}\le8^{-8^{j+1}}$ follow at $j=0$ and improve thereafter. Thus $\widehat{\mathbb E}F_{4m_j,4Bm_j}\le2\cdot8^{-8^{j+1}}$.

⟨1⟩3. Sum the losses on the successive enlargements as in Proposition 4. At $4m_j$ the sum is at most $4\cdot8^{-8^{j+1}}$ by the geometric bound. For $4m_j\le r<4Bm_j$ use monotonicity of $F_r$ and $(r/(4B^2n))^{3/10}<8^j$. This gives (20), with slack. Charge one off this passing set and apply Lemma 1 to obtain (21).

⟨1⟩4. At each endpoint $E_0$, the bound in Proposition 5 gives $p_{10^6}(E_0)<10^{-100}$ by replacing $e^{2000}$ by $2^{2000}$. At distance $10^{-8}$ the shift has normalized size at most $10^{-8}/s_{10^6}<1$. The density ratio of a standard Gaussian translated by $h$ has second moment $e^{h^2}$ by completing the square. By Cauchy–Schwarz the shifted probability is at most $e^{1/2}\sqrt{p_{10^6}(E_0)}<\tau_0$. This proof includes the inner endpoints with the A4 qualification. Each component has length greater than $2\cdot10^{-8}$. The continuous mass on these intervals vanishes by (21) as $r\to\infty$, and a countable intersection over translates of the root gives the projection assertion by positivity. QED by ⟨1⟩1–4.

### Theorem 9. Nonzero mass in every two-layer annulus, including moving bands

Set
$$
 h_*=\tfrac12\rho_\lambda(b+32W),\qquad
 R_*'=1+\left\lceil 4B^2\,10^6
          \left(1+\frac{\log(8W/h_*)}{\log8}\right)^{10/3}\right\rceil,\quad
 q_*=\frac{h_*}{2(2R_*'+1)^2}.
$$
For each Borel $I\subset\mathcal J$ on which $p_{10^6}\le\tau_0$, and each integer $R\ge0$,
$$
 A_{R,R+2}(I)\ \ge\ \frac{q_*^2}{W\,196^{R+2}}|I| .                  \tag{22}
$$
In particular at either endpoint of **every** $J_i$ one may take the interval pointing into $J_i$ of length $10^{-8}(R+1)^{-a}$ for any fixed $a>0$. This establishes atomic annular mass, with an exponential penalty. On these particular bands a power-sized lower signal is impossible by (20)–(21).

**Proof.**

⟨1⟩1. From (1) with $t'=32W$, $\mathbb E\mu_o(I)\ge h_*|I|$. By (20) and (1), $D_{R_*'}(I)\le h_*|I|/2$. For any $x$, positivity of each projection gives $|\mathsf P_{\{e\}}(x,o)|^2\le\mu_x(\{e\})\mu_o(\{e\})$. Cauchy–Schwarz over atoms, then in disorder and translation invariance give $\Pi_I(x,o)\le\Pi_I(o,o)$. These sums are measurable, for instance by integrating the Borel diagonal atom function against the diagonal measure or using the diagonal of the product of matrix measures. Summing inside the radius $R_*'$ gives
$\Pi_I(o,o)=\mathfrak m_I(|v_\infty(o)|^2)\ge q_* |I|$.

⟨1⟩2. At a marked atom set $\psi=v_\infty$. Write the homogeneous equation one horizontal step to the right of $x$. Unit hopping implies
$$
 |\psi(x)|\le(b+3+|q_{x+e_1}|)\,
  \max_{d'\in\{e_1,2e_1,e_1+e_2,e_1-e_2\}}|\psi(x+d')| .
$$
Start at $o$ and continue until the first coordinate exceeds $R$. At each step the absolute second coordinate is at most the first, and the final first coordinate equals $R+1$ or $R+2$. There are at most $R+1$ steps. Let $Y$ be the maximum of the products of the displayed factors over all such paths. It depends only on nonroot variables. For a fixed path they are independent because their first coordinates increase strictly. Since $b+3+\lambda<7$ by $b<3.8$, each factor has second moment below 49 by Minkowski. Thus
$$
 \widehat{\mathbb E}Y^2\le\sum_{j=1}^{R+1}4^j49^j\le196^{R+2}.
$$
This estimates the cost even though the path maximizing the wave at each step can depend on the whole field.

⟨1⟩3. On the marked atoms, $|\psi(o)|^2\le|\psi(o)|\le Y\|\chi_{B_{R+2}\setminus B_R}\psi\|$. Both sides using $v_\infty$ vanish on the continuous branch. By Cauchy–Schwarz and (1) extended to nonnegative functions by truncation,
$$
 q_*|I|\le (W|I|196^{R+2})^{1/2} A_{R,R+2}(I)^{1/2}.
$$
This proves (22), including null sets by positivity. The moving intervals lie in the passed strips of Theorem 8. On them $D_R(I)/|I|$ tends to zero faster than any power by (20) and (1), and $A_{R,R+2}\le D_R$. QED by ⟨1⟩1–3.


## 7. A finite lower approximation on every energy interval

The following construction uses a second test of the forced column. Its merit is **additive** precision in the lower bound without the small density prefactor in (5). In particular one can test coefficients, even for signals much smaller than the width of the energy band. The uniform upper criterion it yields is a family over all larger finite sizes.

Let $I\subset\mathcal J$ be an interval, inclusive or exclusive at either end. Define
$$
 \begin{split}
 \mathcal N_r(I)&=(2r+1)^{-2}\mathbb E\operatorname{Tr}\mathbf1_I(K_{B_r}),\\
 b_{r,R}&=\|\chi_{B_R}v_r\|^2,\quad
 f_r=\rho_\lambda(E+\Re h_o^* z_r),\qquad C_{r,R}(I)=\nu_I(f_r b_{r,R}),\\
 E_{r,R}(I)&=\frac{8}{2r+1}+16\pi W^2 a_R |I|/r
 +\frac{4\sqrt W}{\lambda}
       \sqrt{16\pi W a_1/r}\sqrt{W(2R+1)^2}\,|I|,\\
 B_{r,R}(I)&=[\mathcal N_r(I)-C_{r,R}(I)-E_{r,R}(I)]_+ .
 \end{split}
$$
The first operator uses the open square without deletion. The other column uses the rows of §1 and no root potential. The Gaussian evaluation $f_r$ need not be the finite spectral mark.

### Theorem 10. Exact supremum for the plateau, with explicit lower errors

For integers $R\ge0$, $r\ge\max(2,2R)$,
$$
 B_{r,R}(I)\le D_R(I),\qquad
 \lim_{r\to\infty} B_{r,R}(I)=D_R(I)
 =\sup_{\substack{r\in\mathcal R\\r\ge\max(2,2R)}} B_{r,R}(I)              \tag{23}
$$
for **every** unbounded set $\mathcal R$ of positive integers. The limit is at each fixed $R$. The displayed error controls the direction $B_{r,R}\le D_R$ only. No rate of convergence to the supremum is claimed.

**Proof.**

⟨1⟩1. Write $N(I)=\mathbb E\mu_o(I)$. Then $|\mathcal N_r(I)-N(I)|\le8/(2r+1)$. Indeed tile an open square of side $m(2r+1)$ by $m^2$ squares of side $2r+1$. There are $2m(m-1)(2r+1)$ deleted bonds on passing to the direct sum. The perturbation has rank at most twice the bond count. Each half-line eigenvalue count changes by at most that rank by the variational principle restricted to the perturbation kernel. Subtracting two counts costs twice as much. Divide by the total area and use magnetic covariance for the expected counts of the smaller squares. Send $m\to\infty$ by the bulk-site convergence argument of Theorem 7 ⟨1⟩7 ⟨2⟩3. This compares a count with a plane mass and invokes no limit of finite plateaux.

⟨1⟩2. On $\{N_\infty<\infty\}$ the conditional mark density equals $f_\infty=\rho_\lambda(E+h_o^*z_\infty)$ almost everywhere for Lebesgue energy and exterior disorder. Here is the boundary argument.

⟨2⟩1. For fixed exterior the root-averaged spectral measure has bounded density by A1, equivalently by the Schur Poisson calculation of Lemma 1. Its convolution with the Poisson kernel of height $\eta$ equals $(\rho_\lambda*\mathcal P_{\Im\zeta})(\Re\zeta)$ at $E$ by the plane Schur formula, where $\mathcal P_v(t)=v/(\pi(t^2+v^2))$ and
$\zeta=E+i\eta+h_o^*(K^{(o)}-E-i\eta)^{-1}h_o$.
The density on the product can be taken jointly measurable by Radon–Nikodym with respect to Lebesgue times the exterior law. Testing on a countable generating class of intervals verifies the sections for almost every exterior. Poisson convolution in energy converges in product $L^1$ to that density, by continuity of translations in $L^1$ (approximate by finite sums of rectangle tests with bounded interval energy side), unit mass and vanishing tails. A subsequence therefore converges almost everywhere.

⟨2⟩2. At finite $N_\infty$, $(K^{(o)}-E)z_\infty=h_o$. By the spectral theorem $(K^{(o)}-E-i\eta)^{-1}h_o$ converges in norm to $z_\infty$ with its kernel component removed. Indeed the scalar multiplier $x/(x-i\eta)$ has modulus at most one. That component is orthogonal to $h_o$. Consequently $\zeta\to E+h_o^*z_\infty$, which is real by the domain equation. Continuity and boundedness of the Gaussian give the asserted density by ⟨2⟩1. We need no formula on the infinite branch.

⟨1⟩3. Set $b_{\infty,R}=\|\chi_{B_R}v_\infty\|^2$, and interpret terms involving $f_\infty$ or $N_\infty b_{\infty,R}$ below as zero on the infinite branch. By Lemma 1 and ⟨1⟩2,
$$
 N(I)-D_R(I)=\nu_I(f_\infty b_{\infty,R}),\qquad
 \nu_I(f_\infty N_\infty b_{\infty,R})\le W(2R+1)^2|I| .              \tag{24}
$$
Indeed at each marked atom the root weight is $1/N_\infty$. Multiplication by $N_\infty$ cancels it, leaving the sum of the normalized inside masses of visible atoms in $I$. This is bounded by the trace of the plane spectral projection on the inside sites by orthogonality. Take expectations, covariance and A1. Use truncations for the nonnegative weight.

⟨1⟩4. On the finite branch,
$$
 |h_o^*(z_\infty-z_r)|
 \le 2\sqrt{Z_{r,1}}\sqrt{N_\infty-N_r}
$$
since the difference on $B_{r+1}$ lies in the deleted kernel and the source has norm two on $B_1$. The derivative of $\sqrt{\rho_\lambda}$ is bounded by $\sqrt W/\lambda$ by elementary differentiation. Thus
$$
 (f_\infty-f_r)_+ b_{\infty,R}
 \le (4\sqrt W/\lambda)
 \sqrt{f_\infty N_\infty b_{\infty,R}}\sqrt{Z_{r,1}} .
$$
Here we used $b_{\infty,R}\le\sqrt{b_{\infty,R}}$. Also $b_{\infty,R}\le b_{r,R}+Z_{r,R}$ by (4). Therefore the integral in the first identity (24) exceeds $C_{r,R}(I)$ by at most the last two terms of $E_{r,R}(I)$, by (3), the second inequality (24), and Cauchy–Schwarz. This is a one-sided assertion even when the difference is negative. Combine with ⟨1⟩1 and positivity to obtain the first bound of (23).

⟨1⟩5. On finite $N_\infty$ the integrand in $C_{r,R}$ converges to $f_\infty b_{\infty,R}$ by norm convergence. On infinite $N_\infty$, $v_r$ converges weakly to zero for every field. Indeed its inner product with each fixed $w_j$ is eventually $N_j/\sqrt{N_r}$ and tends to zero. The $v_r$ are unit vectors in the closed span of the $w_j$, so density in that span proves weak convergence. Hence $b_{r,R}\to0$ at fixed $R$, and $f_r\le W$. By dominated convergence on the bounded interval, $C_{r,R}(I)\to N(I)-D_R(I)$. The explicit error tends to zero. This proves the limit and the supremum formula. QED by ⟨1⟩1–5.

### Corollary 11. No exponent loss when testing all finite sizes

Take $a>0$, any integer $R_0\ge1$ and any finite integer cutoffs $r_0(R)\ge\max(2,2R)$ for $R\ge R_0$. With $J_i'=J_i\cap[-b_1,b_1]$, put
$$
 B_R'=\sup_{\substack{r\ge r_0(R)\\r\ \mathrm{dyadic}}}
      \sum_{i=1}^3 B_{r,R}(J_i').
$$
Then $B_R'\le D(R)\le B_R'+C_{\rm out}e^{-w(R+1)/4}$. In particular $D(R)\le C R^{-a}$ for $R\ge R_0$ implies the same upper bound for **every** sum in this supremum. Conversely if all these sums are at most $C R^{-a}$, then the upper constant for $D(R)$ may be taken as
$C+C_{\rm out}(4a/(e w))^a$.
For any $A_*>0,\delta>0$, $D(R)=A_*R^{-a}+O(R^{-a-\delta})$ is equivalent to the same statement for $B_R'$, with the additive error constant increased if needed by $C_{\rm out}(4(a+\delta)/(e w))^{a+\delta}$. This test requires an unbounded family of finite sizes.

**Proof.** ⟨1⟩1. Apply (23) on all three intervals with the same dyadic sequence. Each lower bound holds simultaneously and all three reach the limit along that sequence at fixed $R$. Hence $B_R'=D_R(\mathcal J')$ by additivity. Use (16) and $\sup_{x\ge0}x^p e^{-wx/4}=(4p/(ew))^p$ for $p=a,a+\delta$. QED by ⟨1⟩1.


## 8. What remains of the forced-vector sum

### Proposition 12. Summable pieces and a uniform bound on the growth of the minima

For any deterministic energy, $n\ge1$ and $U\ge2$,
$$
 \widehat{\mathbb P}\{N_n>U\}\le\min(1,82W n/\sqrt U).                 \tag{25}
$$
In particular for each fixed $U_0\ge1$, $\varepsilon'>0$ and Borel $I\subset\mathcal J$, the dyadic losses outside
$$
 \mathcal E_n=\{U_0<N_n\le n^{2+\varepsilon'}\}
$$
have total integral, summed over $n=2,4,8,\ldots$, at most
$$
 |I|\left[1+\log U_0+\frac{82W}{2^{\varepsilon'/2}-1}\right].
$$
The entire loss $T_n(I)=\nu_I(F_{n,2n})$ satisfies
$$
 \limsup_{k\to\infty}\frac1k\sum_{j=1}^k T_{2^j}(I)
 \le \frac34\,|I\cap\mathcal C| .                                    \tag{26}
$$
Thus the $\tfrac34$ applies even before selecting a spectral branch. It is a bound on a mean, insufficient for decay.

**Proof.**

⟨1⟩1. Use the open deleted $B_n$ operator $K'_n$. At each deterministic $E$ its inverse after subtraction of $E$ exists almost surely by finite site averaging. The vector $(K'_n-E)^{-1}h_o$ extended by zero is admissible. For $s'>0$ the chance of any eigenvalue in $[E-s',E+s']$ is at most $2W(2n+1)^2s'$ by the finite spectral estimate in Lemma 1. Outside that energy interval the expected squared norm of the inverse on $h_o$ is at most $32W/s'$. Indeed for every spectral projection $P$ of $K'_n$,
$\|P h_o\|^2\le4\sum_{x\sim o}\|P\delta_x\|^2$, hence the expected measure is bounded by $16W$ times Lebesgue measure. Integrate the inverse square on the two rays. Markov's inequality at $U-1\ge U/2$ and $s'=1/(n\sqrt U)$ give (25) by $2(2n+1)^2\le18n^2$. The upper exceptional range now sums geometrically, and the lower one is (6), proving the integral statement by Tonelli.

⟨1⟩2. At fixed $E$ and every rational $\varepsilon'>0$, the upper exceptional probabilities are summable along dyadic sizes. The union bound on their tails gives $\limsup_{j\to\infty} j^{-1}\log N_{2^j}\le 2\log 2$ almost surely by countable intersection. The geometric mean of the $k$ positive ratios $N_{2^j}/N_{2^{j+1}}$ for $j=1,\ldots,k$ is $(N_2/N_{2^{k+1}})^{1/k}$, with lower limit at least $1/4$. The arithmetic mean is at least this, hence the sample upper mean of losses is at most $3/4$. At each $E\notin\mathcal C$ the sum of those losses is finite almost surely by the telescoping log bound and Lemma 1. Reverse Fatou for the bounded means on the finite product measure gives (26). QED by ⟨1⟩1–2.

### Proposition 13. Quantitative composition and exact missing inputs

Let $n_j=4B^j$, $j\ge0$. Use $I\subset\mathcal J'$ Borel unless specified. Each of the following claims uses only the cited estimates above and the referee list.

1. If $\liminf_{n\to\infty}Q_n(\mathcal J')=0$, or $V_{n_j}(\mathcal J')\to0$, then $D(R)\to0$ and the spectrum is pure point almost surely. The same conclusion follows from
$$
 \sum_{j\ge1} \nu_{\mathcal J'}\left(
  F_{2^j,2^{j+1}}\mathbf1_{\mathcal E_{2^j}}\right)<\infty               \tag{27}
$$
for any fixed $U_0\ge1,\ \varepsilon'>0$ in Proposition 12.
2. Suppose $0<\beta\le2$, $j_0\ge0$, $V_{n_j}(I)\le C_V n_j^{-\beta}$ for $j\ge j_0$ with $C_V\ge0$. Define
$$
 C_Q=n_{j_0}^\beta |I|
  +\frac87 B^\beta\big[C_V+2|I|n_{j_0}^{\beta}\delta_{n_{j_0}}^2\big],
 \qquad C_F=(4B)^\beta(\tau_0^{-2}C_Q+6|I|).
$$
Then $\nu_I(F_r)\le C_F r^{-\beta}$ for all $r=4Bn_j$, $j\ge j_0$, and $D_R(I)\le W(2B)^\beta C_F R^{-\beta}$ for every integer $R\ge4Bn_{j_0}+1$. In particular for $I=\mathcal J'$ the sufficient component estimate
$$
 \sum_{i=1}^3\sum_{d'\in\mathcal L_{n_j,i}}\min(d',2e_{n_j})
       \ge \tfrac12 V_{n_j}(\mathcal J')                               \tag{28}
$$
for every $j\ge j_0$ with $n_{j_0}\ge10^6$ would give $\beta=1/10$, with $C_V=n_{j_0}^{1/10}|\mathcal J'|$. Independently if $T_{2^j}(\mathcal J')\le C_T 2^{-\beta j}$ for all $j\ge j_1\ge1$, then $D_R(\mathcal J')\le W4^\beta C_T(1-2^{-\beta})^{-1}R^{-\beta}$ for all $R\ge2^{j_1}+1$.
3. Suppose the bound with $C_F$ in part 2 holds for $I=\mathcal J'$ and some $\beta>0$. Fix $a>0$, $H'>0$, $d'>0$, integer $m\ge2$ and $L'\ge m$ with $\sqrt{2 C_F (L')^{-\beta}}\le\sqrt{d'}/2$. For each sufficiently large integer $R$ take the first tested $r\ge L'\max(R,R^{a/\beta})$. If there is a Borel $I_R\subset\mathcal J'$ with $|I_R|\le H'R^{-a}$ and
$$
 \nu_{I_R}\!\left(\|\chi_{B_{mR}\setminus B_R} v_r\|^2\right)\ge d' R^{-a},
                                                                         \tag{29}
$$
then
$$
 D(R)\ge A_{R,mR}(I_R)
 \ge \tfrac18 d'\rho_\lambda(b+128WH'/d')\,R^{-a}.
$$
With the upper hypothesis in part 2 and $a=\beta$ this gives comparable powers. The lower conclusion alone also follows, without (29) or a truncation upper input, for **escape only**, if $\sum_i B_{r,R}(J_i')$ is bounded below by the claimed amount at any tested $r\ge 2R$, by (23).
4. For $a,\delta>0$, let $Y(R)=R^a B'_R$ from Corollary 11. If
$$
 \sup_{2^j\le R\le 2^{j+1}} |Y(R)-Y(2^j)|\le C_\Delta 2^{-j\delta}
$$
for all $j\ge j_2\ge0$, integer radii, then $D(R)=A_*R^{-a}+O(R^{-a-\delta})$ for $R\ge2^{j_2}$ with $A_*=\lim_j Y(2^j)\ge0$ and error constant at most
$$
 2^\delta C_\Delta[1+(1-2^{-\delta})^{-1}]
       +C_{\rm out}(4(a+\delta)/(ew))^{a+\delta}.
$$
A matching lower bound as in part 3 forces $A_*>0$.

**Proof.**

⟨1⟩1. For the sparse limit use (9), (16) and monotonicity of $D(R)$. If $V_{n_j}\to0$, apply (14) with contraction factor $(8B^2)^{-1}$ and vanishing additive error to obtain $Q_{n_j}\to0$. For (27), add the discarded portions by Proposition 12, sum the remaining tail from any dyadic size using $F_{2^j}\le\sum_{l\ge j} F_{2^l,2^{l+1}}$ by the product of successive ratios, and apply (2) and (16). In all cases the continuous part was counted before taking the limit, so A15 (mt-channel) and A1 give the spectral conclusion.

⟨1⟩2. In (14) multiply by $(Bn_j)^\beta$. The preceding scaled overlap has multiplier $B^\beta/(8B^2)\le1/8$, and $n_j^\beta\delta_{n_j}^2$ decreases. Sum the geometric bound and use $Q_{n_{j_0}}\le |I|$ to get $n_j^\beta Q_{n_j}\le C_Q$. Substitute into (9). For any eligible $R$, the largest tested $r$ with $r+1\le R$ satisfies $R\le Br$ by integrality, sufficient for the stated bound. By (10) and $H_{n_j}\subset\mathcal J'$ from Theorem 7, (28) would halve the remaining length at each step. Since $B^{1/10}=2$, iteration gives the stated constant. The direct dyadic assertion follows by summing the product bound in ⟨1⟩1 from the largest $2^j\le R-1$, which exceeds $R/4$. For whole escape add the exponential term in (16), bounded by $C_{\rm out}(4\beta/(ew))^\beta R^{-\beta}$.

⟨1⟩3. In (2) use $L\le C_F(L')^{-\beta}R^{-a}$ and $t'=128 WH'/d'$. The squared positive part before density truncation is at least $d'R^{-a}/4$. The shift costs at most $d'R^{-a}/8$. This proves part 3. For part 4 the given oscillation controls consecutive dyadic differences, so the Cauchy criterion gives the limit and the geometric sum bounds the dyadic tail by $C_\Delta 2^{-j\delta}/(1-2^{-\delta})$. Add the given oscillation, use $2^{-j\delta}\le 2^\delta R^{-\delta}$ and apply Corollary 11. The matching lower forces positivity by passage to the limit. QED by ⟨1⟩1–3.


## 9. Challenge to the contraction step and status

### Proposition 14. Gaussian score and the recursion alone permit persistent intervals

There exist warnings on the same Gaussian squares, depending only on the common shift in each square, whose probabilities satisfy the first probability recursion in (8) even with zero additive error and the exact score formula (11), with exponentially small endpoint probabilities and independent-sample interpretation (12)–(13), yet $\liminf_n Q_n(\mathcal J')>0$ for those warnings. This tests the information in the scalar inequalities. The warnings here are artificial and make no assertion about homogeneous solutions.

**Proof.**

⟨1⟩1. Let $U=[-2.4,-2.2]\cup[-.1,.1]\cup[2.2,2.4]\subset\mathcal J'$. Replace $X_n$ by the indicator of $E-s_nY_n\in U$ and write $\bar p_n$ for its probability. Both thresholds in (8) select this same event. The convolution and score proof of Proposition 5 applies verbatim with centred set $U$. On each interval of $U$, at least one side from any point has length $\ge .1>s_n$ for $n\ge4$. Hence $\bar p_n\ge\varphi_{\rm G}(1)$ there. At the endpoints of $\mathcal J$ the distance to $U$ is above $.8$, so $\bar p_n\le2\exp[-.8^2/(2s_n^2)]$ by Gaussian Chernoff.

⟨1⟩2. Outside $U$ write $x=\operatorname{dist}(E,U)/s_n$. The nearest interval gives probability at least $\int_x^{x+1}\varphi_{\rm G}\ge\varphi_{\rm G}(x+1)$. Through $x=1$ the recursion follows since $A_0\varphi_{\rm G}(2)>1$. For $x>1$ this lower bound is at least $M e^{-2x^2}$ while $\bar p_{Bn}\le2e^{-B^2 x^2/8}$ by $s_n/s_{Bn}\ge B/2$. Thus $\bar p_{Bn}\le(A_0 \bar p_n)^{16}$ throughout. Meanwhile the overlap is at least $|U|\varphi_{\rm G}(1)^2$. QED by ⟨1⟩1–2.

### Proposition 15. What the actual suspect energies must carry

This result uses the actual warnings again. Put $c_*=1/35000$ and for integer $R\ge55000$ define
$$
 L_R'=\left(\frac{\log(256 W R^2/c_*)}{\log8}\right)^{10/3},\qquad
 n(R)=\left\lfloor\frac{R-1}{4B^2 L_R'}\right\rfloor,\qquad
 I_{i,R}=H_{n(R)}\cap J_i
$$
whenever $n(R)\ge10^6$. Then for every such $R$ and each $i$,
$$
 D_R(J_i\setminus I_{i,R})\le c_*/(8R^2),\qquad
 D_R(I_{i,R})\ge7 c_*/(8R^2).                                        \tag{30}
$$
There is a separate alternative on each component.

* If $d_{\rm c}(J_i)>0$, that whole defect is carried by $I_{i,R}$ at every eligible $R$. In fact it is carried by the intersection of these sets.
* If $d_{\rm c}(J_i)=0$, then for infinitely many dyadic $R$,
$$
 A_{R,2R}(I_{i,R})\ge c_*/(2R^2).
$$
For each such $R$ and any $a>0$, one deterministic interval $U_R\subset J_i$ of length at most $R^{-a}$ satisfies $A_{R,2R}(U_R\cap I_{i,R})\ge c_*R^{-2-a}/18$. If $I_{i,R}$ instead has a cover by $m$ intervals of that width, the bound is $c_*R^{-2}/(2m)$ on one of them.

**Proof.**

⟨1⟩1. On $J_i\setminus I_{i,R}$ apply (20) with $r=R-1$ and $n=n(R)$. The right-hand side is at most $4c_*/(256 W R^2)$ by the floor and $L_R'\ge1$. Multiply by $W|J_i|\le8W$ using (1)–(2). Subtraction from the A9(iii) (mk-escape), A10 (mk-third) bound proves (30). For each fixed $R$, keep its passing set fixed and send the spatial radius in (20) to infinity. Its continuous part vanishes. The countable union of those passing sets still has zero continuous mass, proving the first alternative.

⟨1⟩2. In the zero-defect case $D_R(J_i)\downarrow0$ by monotone convergence of the nonnegative atomic sum inside the increasing squares. All sufficiently large dyadic $R$ are eligible since $n(R)\to\infty$. If $A_{R,2R}(J_i)<5 c_*/(8R^2)$ eventually at such radii, summation over all successive doublings from any of them would give $D_R(J_i)\le5c_*/(6R^2)$, contradicting A9–A10. At each successful radius remove at most $c_*/(8R^2)$ by ⟨1⟩1. Partition $J_i$ into at most $1+8R^a\le9 R^a$ intervals of the stated width. Additivity gives the first selection claim. Subadditivity on any given $m$-interval cover gives the second. QED by ⟨1⟩1–2.

Here the annulus is macroscopic, but only on a subsequence and in the zero-defect alternative. Neither (30) nor this extraction improves the inverse-square exponent for total escape.

### Dependency and limit audit

* **REVIEW58 A1 (me-spectral), A3 (me-moments), A13 (mt-gaplaw), A15 (mt-channel).** The plane is defined first. A13 supplies the fixed-radius individual-time identification, A1 also gives the two means. Simplicity is used at the spectral mark. The conditional averaging in §1 is over the root alone. The tests in the exterior are independent of that variable but may depend on all four neighbours. The equality between the divergent-minimum event and the continuous part is a marked almost-everywhere statement. After (1), the full defect is zero exactly when $|\mathcal J'\cap\mathcal C|=0$, since (16) excludes the outside, (1) with $t'=32W$ bounds the mean site density below on $\mathcal J'$, and A15 interprets full mass.
* **A2 (me-gap), A4 (me-certificate), A9(iii) (mk-escape), A10 (mk-third).** The window endpoints, clean spectral edge, tilted percentages and the three lower bounds use the referee list. The qualification on A4 includes its reliance on the author's integer programs for the tilted percentages, capped moment and overflow certificate. The calculation of (18) is separate. A17 (mw-weight) is a comparison for (16), whose tail estimate is derived in §5. No unaudited transcription or specialised exterior publication is needed in addition to the referee items. The small rational check file addresses only displayed scalar inequalities.
* **Finite directions.** All trial equations use nearest-neighbour hopping and the actual phases. The thermodynamic limit in §5 and §7 compares expected single spectral counts or site measures. No finite diagonal ensemble is passed to the plane. In (23) one fixes $R$ before $r\to\infty$ and only then considers large $R$. In (8)–(9) the one-size estimate covers every future enlargement. In (29) both the radius and energy band may move and the tail error has already been paid. All tests are over closed spatial squares with the outer annulus ending at $S$ and beginning strictly beyond $R$. No regularity of a sharp shell is presumed.
* **What the exponents currently say.** With $a_-=\liminf_{R\to\infty}[-\log D(R)]/\log R$, $a_+$ the corresponding upper limit, $0\le a_-\le a_+\le2$ by $D\le1$ and A10's $D(R)\ge3/[35000\max(R,55000)^2]$. If $|\mathcal C\cap\mathcal J'|>0$, then both are zero by (1). Part 2 of Proposition 13 would give $a_-\ge\beta$, and part 3 would give $a_+\le a$. Exact agreement of logarithmic exponents alone supplies no coefficient. For the warning lengths on the other hand (10) precludes $o(1/n)$ on any full component $J_i$ even if the true escape is smaller.

### First unresolved estimate

For the weakest full-mass conclusion it would suffice to prove $\liminf_n\int_{\mathcal J'}p_n(E)^2\,dE=0$ in Proposition 13, part 1. Equations (10)–(13) control the loss from the ends and the short pieces. The missing estimate concerns **how often the actual centred warnings remain broad on the same energy intervals**. Proposition 14 explains why the scalar Gaussian calculation and recursion cannot supply it by themselves. In the independent forced-vector route the unresolved sum is exactly the middle range (27), with residual and Gram matrix given in (6). A sufficient quantitative input for the tenfold ceiling is (28) or the dyadic bound of Proposition 13 at $\beta=1/10$. Neither is established. A polynomial lower signal in the nonregular part of the windows and the amplitude estimate of part 4 remain separate questions.
