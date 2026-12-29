# RANK · The two ends of the magnetic channel

Campaign 8 working manuscript. Unrefereed. This file changes no entry in the project graph. The claim under investigation is §2 and the transport claim in §3 of [Campaign 6](../../campaign6/PLAN.md). A positive spectral density at an energy and a positive coefficient of that energy in a spatial tail are separate assertions.

## Setting and admissible inputs

Work first and throughout on the infinite plane. In hopping time $u=Jt$ let
$$
 K=C+\operatorname{diag}q,\qquad C=-A_{2\pi/3},\qquad q_x=v_x/5,
 \qquad \lambda=1/5,\qquad
 p(t)=W\exp[-t^2/(2\lambda^2)],\qquad W=5/\sqrt{2\pi}.
$$
The $v_x$ are independent standard real Gaussians. The forward horizontal and vertical entries of $C$ are $-1,-\exp(2\pi i x_1/3)$. Set $r(x)=|x|_\infty$, $B_R=\{r\le R\}$, $P=P_o=|o\rangle\langle o|$, $U_u=e^{-iuK}$, $P_I=\mathbf1_I(K)$ for Borel energy sets $I$, and $G(z)=(K-z)^{-1}$. In $P_x$ with a lattice subscript the projection is onto the site. Inner products are linear on the right. All energies in the boundary arguments are deterministic, with sample null sets allowed to depend on them.

The operator domain is $\{f\in\ell^2:qf\in\ell^2\}$. Multiplication is self-adjoint there, finite sequences are a core by truncation, and hopping is bounded by four by the row and column sums. The same applies on each induced deletion. Open exhaustion on the core gives strong resolvent convergence by testing on the image of the core under $K-z$ and using the inverse bound $1/|\Im z|$. Borel spectral entries are measurable by functional calculus. At every retained site and $\eta>0$, Schur complementation gives $G_{xx}(E+i\eta)=1/(q_x-\zeta)$ with $\Im\zeta\ge\eta$ independent of $q_x$. Conditional integration gives $\mathbb E_{q_x}\Im G_{xx}\le\pi W$. Test against compactly supported continuous functions and send $\eta\downarrow0$ to get the corresponding site spectral measure bound $W\,dE$. Thus each deterministic energy has zero kernel almost surely by countability of the sites.

For $T_x\delta_y=\exp(2\pi i x_1y_2/3)\delta_{x+y}$, $B_x=T_xBT_x^*$, use the [plan's](../../campaign6/PLAN.md) bilinear response
$$
 K_{R,u}(B,A)=\sum_{r(x)>R}\mathbb E\operatorname{Tr}(B_x U_u A U_u^*).
$$
Here $A,B$ are deterministic Hermitian matrices supported on fixed finite site sets. At $u=\infty$ replace $U_u A U_u^*$ by the sum of $P_{\{t\}}A P_{\{t\}}$ over the countable atoms. Define
$$
 D_R(I)=\mathbb E(P_I)_{oo}
 -\sum_{r(x)\le R}\mathbb E\sum_{t\in I}|P_{\{t\}}(x,o)|^2.
$$
This includes all continuous mass in $I$. Only the atomic tail is counted by $K_{R,\infty}(P,P)$. Never impose equality without accounting for that mass. Magnetic covariance and the trace per site $\mathcal T(F)=\mathbb E F_{oo}$ use [REVIEW58 A1](../../REVIEW58.md) as qualified by [PENDING5](../../../../consolidation/audit/PENDING5.md). The plateau convention is A15. The computer-assisted enclosures in A4 and A10, where mentioned for comparison, retain the qualifications of §0 of that review. The previous campaigns are research drafts. They receive no change of status here.

## Questions kept separate

1. At a prescribed energy $e$, write $D_e=K^{(o)}-e$ on the deletion of $o$, $h=A_{2\pi/3}(\cdot,o)$ there, and $L_\eta=1+\|(D_e-i\eta)^{-1}h\|^2$. The proposed branch needs both $L_\eta\to\infty$ almost surely and $\eta L_\eta\to0$ in probability. Either assertion requires its own argument.
2. In a shrinking energy interval one needs the distribution seen by a far pair of channel entries. Pointwise existence of the ordinary spectral functions does not identify this distribution.
3. At the quadratic clock the spatial and temporal limits are joint. A resolvent integral gives a time mean. A separate estimate is needed to remove that mean and another is needed to integrate large displacements against growing powers.

## 1. Two resolvent signs at a prescribed energy

**Main algebraic lemma.** This section does not require a statement about spectral type. Let $e_1,e_2$ be any two prescribed energies, possibly equal. Suppose the limits $G_j^\pm=\lim_{\eta\downarrow0}G(e_j\pm i\eta)$ exist entrywise in probability, are finite, and $J_j=(G_j^+-G_j^-)/(2i)$ has strictly positive diagonals almost surely. In §2 the limit hypothesis is proved on the benchmark plane. In this section the positivity hypothesis is retained. The assertion below thus concerns the positive imaginary alternative itself, without assuming that any particular energy belongs to it.

Allow one label, or a family of labels $l\in\mathbb Z$ translated by an integer coordinate $d(x)=x_i$. Use $d=0$ in the one-label case. For a measurable field $H_l$ of matrices indexed by sites, suppose
$$
 T_z^*H_l(q)T_z=H_{l-d(z)}(S_zq),\qquad S_z q=(q_{x+z})_x.
 \tag{1}
$$
This is an entrywise statement including the phases. For the one-label case omit subscripts. Use positive matrix order on every finite block. The following two conclusions hold.

* For $e_1=e_2=e$ write $J=J_1=J_2$. If $H_l\ge0$ and $\sum_l H_l\le J$, the one-label field is $cJ$ for a deterministic $c\in[0,1]$. In the translated-label case all fields are zero.
* For $e_1\ne e_2$ with one label, if
$$
                       \begin{pmatrix}J_1&H\\H^*&J_2\end{pmatrix}\ge0,
 \tag{2}
$$
then $H=0$ almost surely.

Neither conclusion asserts that $J_j$ is a bounded operator on the plane. The resampling law of $H$ is **not** a hypothesis.

### 1.1 Preliminaries

⟨1⟩1. On a common full set, $G_j^-=(G_j^+)^*$, $J_j\ge0$, $\mathbb E(J_j)_{xx}\le\pi W$, and $(K-e_j)J_j=0$ entrywise. Indeed pass to probability limits on finite blocks, using Fatou along a subsequence and the finitely many entries in a row of $K$. All matrices are covariant by uniqueness of the probability limit.

⟨2⟩1. We will use that $(G_j^+)_{xy}\ne0$ almost surely for each pair, proved by the finite-square argument of §2. Fix a site $b$, replace $q_b$ by a fresh Gaussian, put $t=q'_b-q_b$ and use a prime for the new field. At a fixed energy let
$$
 g^\sigma=G^\sigma_{bb},\qquad
 D^\sigma=1-\frac{t}{1+tg^\sigma}G^\sigma_{\cdot b}\delta_b^*,
 \qquad \sigma\in\{+,-\}.
$$
Every action by $D^\sigma$ below involves only a finite number of entries per output. The inverse is $1+tG^\sigma_{\cdot b}\delta_b^*$. Rank-one inversion at positive absolute height and convergence in probability of both fields give
$$
 G'^{\sigma}=D^\sigma G^\sigma,\qquad
 J'=D^\sigma J(D^\sigma)^*,\qquad
 (D^-)^{-1}D^+=1-\frac{2it}{1+tg^+}J_{\cdot b}\delta_b^* .
 \tag{3}
$$
For the middle identity subtract the adjoint, multiplying by the inverse of $D^\sigma$ and its adjoint. Denominators cannot vanish because $\Im g^+>0$. All these identities hold under the joint law of old and fresh variables. They do not couple fields at different disorder strengths.

⟨2⟩2. In particular $J_{xy}\ne0$ for every $x,y$ almost surely. For $b=y$, the $xy$ entry after replacement is
$$
 J'_{xy}=\big[J_{xy}(1+tg^+)-tG^+_{xy}J_{yy}\big]/|1+tg^+|^2 .
$$
The numerator has nonzero constant coefficient or nonzero linear coefficient. Integrate the fresh variable and use equality in law. Countably many pairs suffice.

⟨1⟩2. **The vector space used in the proof.** Write $J_2=XX^*$ on finite blocks, with rows $X_x$ in a separable Hilbert space, and $H_l=Y_l X^*$. Here row products with adjoints are the usual matrix products. One can choose these rows so that
$$
 Y_l Y_l^*\le J_1,\qquad
 \mathbb E\sum_l\|Y_l(o)\|^2\le\pi W,\qquad
 (K-e_1)Y_l=0
 \tag{4}
$$
entrywise. Each $Y_l(x)$ belongs to the closed span of the $X_y$. All Gram products of the rows transform as in (1), with the corresponding shift of each label.

⟨2⟩1. Construct $X$ by Gram–Schmidt on the countable set, with zero used in a null direction. This gives measurable coordinates by finite arithmetic at each stage. For (2) the inequality
$|a^*Hc|^2\le(a^*J_1a)(c^*J_2c)$
for finite vectors gives a unique representing row in the span closure for each row of $H$. This gives the first two bounds of (4), measurability by the same orthogonalization and covariance of all Gram products by uniqueness under isometric identification. The last follows since the row of $K-e_1$ at $x$ has finite support and zero $J_1$ quadratic form. For a family dominated by $J$ the representing rows are $Y_l(x)=X_x B_l$ with $B_l$ positive contractions on the row space, $\sum_l B_l\le1$ as quadratic forms. This follows by representing the bounded positive forms first on finite linear combinations of the $X_x$. Now $B_l^2\le B_l$ proves even $\sum_l\|Y_l(x)\|^2\le J_{xx}$. These constructions leave the Hilbert space realization free to change by an isometry at each field.

⟨1⟩3. **Stationary contraction.** For any row family $F_l(x)$ with this joint Gram covariance and $\|F\|_*^2:=\mathbb E\sum_l\|F_l(o)\|^2<\infty$, put
$$
 W_\eta^\sigma=-\sigma i\eta\,(K-e_1-\sigma i\eta)^{-1},\qquad \eta>0,
$$
where signs have numerical values $\pm1$. Acting on the site index on the left,
$$
                   \|W_\eta^\sigma F\|_*\le\|F\|_*,
 \qquad W_\eta^\sigma Y_l=Y_l.
 \tag{5}
$$
The equality holds for each fixed height. We give details since a stationary row need not be square summable in its site index.

⟨2⟩1. The entries of $W_\eta^\sigma$ have modulus at most $2e^{-\alpha|x-y|_1}$ with $\alpha=\log(1+\eta/8)$. Conjugate the denominator by the bounded weight $e^{\alpha\min(|\cdot-y|_1,M)}$, bound the hopping change in norm by $4(e^\alpha-1)=\eta/2$, and use the inverse series before increasing $M$. The domain is unchanged. Thus every row action on $F$ is absolutely convergent in mean Hilbert norm and almost surely, by the finite first moment of its row norms. The Gram products after action are covariant by absolute convergence. The same holds for products against any of the original rows.

⟨2⟩2. Restrict the input to $B_{n+m}$ and the output to $B_n$. The squared norm summed over output sites and labels is at most that of the restricted input since the site operator has norm at most one, also on Hilbert-valued vectors. After expectation, division by $|B_n|$ and square root, this costs at most $(|B_{n+m}|/|B_n|)^{1/2}\|F\|_*$. The omitted input contributes at most $2\sum_{k>m}4k e^{-\alpha k}\|F\|_*$ by Minkowski and Gram covariance. Send $n\to\infty$ at fixed $m$, then $m\to\infty$. This proves the inequality. To see the equality apply the inverse to $(K-e_1-\sigma i\eta)\mathbf1_{B_n}Y_l$. Relative to $-\sigma i\eta\mathbf1_{B_n}Y_l$ the only difference is the commutator with hopping, supported in $B_{n+1}\setminus B_{n-1}$. Each of its row norms in field $L^2$ is at most $4\|Y\|_*$. The exponentially decreasing inverse entries at any fixed output kill this boundary term. This proves (5).

⟨1⟩4. **Approximation before resampling.** There are finite-range matrices $A_{m,l}(q)$ of bounded cylinder coefficients, satisfying (1) with their labels, with
$$
              \|A_m X-Y\|_*\longrightarrow0 .
 \tag{6}
$$
At the origin keep finitely many labels and approximate each of their rows by linear combinations of finitely many $X_y$, first projecting to their span. The projection errors tend to zero in mean square by (4) and dominated convergence. The measurable coefficients from Gram–Schmidt may be truncated together on the event that any exceeds an increasing bound, since the projected row itself is square integrable. Approximate each remaining coefficient by bounded cylinder functions in $L^2(\|X_y\|^2d\mathbb P)$, possible by simple-function approximation in a finite measure and generation by the cylinder algebra. Extend the origin coefficients $a_{l,j}$ by
$$
       (A_{m,l})_{x,x+j}=e^{-i\phi x_1 j_2}\,a_{l-d(x),j}(S_xq).
$$
All other entries are zero. Here and below $\phi=2\pi/3$. For fixed $m$ a change at $b$ affects just a finite set of rows, independent of the field. The action $A_m X$ has the required joint Gram covariance by the phase in this formula. By (5), (6) also approximates $Y$ after left multiplication by $W_\eta^\sigma$, uniformly in both signs and the height.

### 1.2 The resampling comparison

⟨1⟩5. For each fixed label and site $b$, independently choose signs $\sigma,\tau$ at $e_1,e_2$ respectively. Then every row of
$$
               (D_1^\sigma)^{-1} H'_l ((D_2^\tau)^*)^{-1}-H_l
 \tag{7}
$$
is proportional to the row $(J_2)_{b\cdot}$, almost surely in the coupled fields. This is the crucial use of the two signs.

⟨2⟩1. Realize the new Gram rows as $X'=D_2^\tau X$ by (3). This does not change any approximation error or any matrix $H_l'$ by uniqueness of the representing rows. Let $P_\perp$ on the row space denote projection perpendicular to $X_b$. Thus $X'P_\perp=XP_\perp$. At fixed $m$ abbreviate $A=A_{m,l}$. With the old and new $W$ at the same sign $\sigma$ and height $\eta$, put $D_{1,\eta}^\sigma$ equal to the corresponding matrix in (3) at that nonzero height. Exact rank-one inversion gives
$$
 (W' A' X'-D_{1,\eta}^\sigma W A X)P_\perp
                     = W'(A'-A) X P_\perp .
 \tag{8}
$$
All row actions on the left converge absolutely at fixed height as in (5), also for the new field. On the right each changed row uses finitely many of the old $X_y$, and there are only finitely many changed rows. Each fixed $W'_{xy}$ tends to zero in probability as $\eta\downarrow0$ because the resolvent entry has a finite probability limit. Consequently the right side tends to zero row by row in probability, at fixed $m$. No sum over all sites of a boundary resolvent column has been taken.

⟨2⟩2. The convergence in (6) after (5) holds at each fixed output and label by covariance and the sum over labels. For each $m$ choose one deterministic $\eta_m<1/m$ so that the right side in (8) on the first $m$ output sites has norm at most $1/m$ except with probability at most $1/m$. Along these heights $D_{1,\eta_m}^\sigma$ converges entrywise in probability, and each row of it uses just its own coordinate and $b$. Thus (8) gives $(Y_l'-D_1^\sigma Y_l)P_\perp=0$ row by row almost surely. Products of a tight coefficient with an error tending to zero in probability tend to zero in probability, with no moment bound on the coefficient needed. Multiplying on the left by $(D_1^\sigma)^{-1}$ and on the right by $X^*$ proves (7) using $H_l'=Y_l'X'^*$. One can intersect the countably many full sets. The sign $\tau$ was held fixed during this argument.

⟨1⟩6. **Scalar rows.** Suppress the label. For fixed $\tau$ write $M=H'((D_2^\tau)^*)^{-1}$ and take the difference of (7) for the two choices of $\sigma$. Each row of
$$
         2it(J_1)_{\cdot b} M_{b\cdot}
$$
is proportional to $(J_2)_{b\cdot}$ by the inverse formula in (3). Almost surely $t\ne0$ and $(J_1)_{bb}>0$. Therefore $M_{b\cdot}$ is proportional to that row. Applying (7) once more at row $b$ proves
$$
              H_{b\cdot}=c_b(J_2)_{b\cdot},
              \qquad c_b=H_{bb}/(J_2)_{bb}.
 \tag{9}
$$
This conclusion concerns only the old field. It holds at all sites by countability. The argument did not require a lower bound on $\Im g^+$, a real boundary, a scattering limit, a uniform-in-energy assertion, or simplicity of an absolutely continuous spectrum.

⟨1⟩7. **Equal energies.** For each label, (9) and Hermiticity give $c_b=c_x$ for all $b,x$ by nonvanishing of every $J_{bx}$ and reality of $c_b$. Denote the common number by $c_l(q)$. In the one-label case it is invariant under every shift and bounded by one. It is constant because a bounded function of the independent field and its translate become independent in the limit of diverging displacements, first on bounded cylinder functions and then by $L^2$ approximation. With translated labels, $\sum_l c_l\le1$ and the expectations of the $c_l$ all agree by (1). Thus all are zero. This proves the first assertion of the lemma.

### 1.3 Distinct positive imaginary energies

⟨1⟩8. **Two-point invariants.** Apply (9) to (2) and to its block reversal. Put $b_x=H_{xx}/(J_2)_{xx}$ and $a_x=H_{xx}/(J_1)_{xx}$. We obtain
$$
             H_{xy}=b_x (J_2)_{xy}=(J_1)_{xy}a_y .
 \tag{10}
$$
Either all coefficients vanish or none do, by the nonzero entries of both $J_j$. The latter event is translation invariant, so if it has positive probability it has probability one. Assume it for a contradiction. Taking the conjugate of (10) with reversed sites shows $b_x\bar a_x=b_y\bar a_y=:c^2>0$. Hence
$$
   (J_1)_{xy}=b_x\bar b_y (J_2)_{xy}/c^2,\qquad
   \frac{|(J_1)_{xy}|^2}{(J_1)_{xx}(J_1)_{yy}}
    =\frac{|(J_2)_{xy}|^2}{(J_2)_{xx}(J_2)_{yy}} .
 \tag{11}
$$
The second equality is preserved after resampling. At every site $x$ we also have $G^+_{1,xx}\ne G^+_{2,xx}$ almost surely. Indeed delete $x$ and its four neighbours, and use the four neighbours' common Gaussian shift $v$ given the deviations and exterior. The two Schur centres for $q_x$ are
$e_j+h_x^*(vI-Z_j)^{-1}h_x$
with finite $Z_j$ independent of $v$, by the deletion limit in §2. Their distinct limits as $v\to\infty$ show rational inequality except at finitely many $v$. The conditional shift has a density. This also separates the conjugate values by the sign of the imaginary part.

⟨1⟩9. **A nonzero principal determinant is impossible under (11).** Fix $x\ne y$, resample $x$, and put $\Delta_j=\det J_j|_{\{x,y\}}$. If one is positive the other is positive by (11). By (3), $\Delta'_j=\Delta_j/|1+tG^+_{j,xx}|^2$ and the $xx$ entry transforms by the same factor. Subtract the ratios in (11) from one before and after the change. It follows that
$$
                       (J'_1)_{yy}/(J_1)_{yy}
                        =(J'_2)_{yy}/(J_2)_{yy}
$$
for almost every real $t$ at almost every such old field. But $(J'_j)_{yy}$ is the imaginary part on real $t$ of
$$
        G^+_{j,yy}-\frac{t G^+_{j,yx}G^+_{j,xy}}{1+tG^+_{j,xx}} .
$$
Its rational continuation obtained by subtraction of the conjugate-coefficient expression and division by $2i$ has exactly two poles, $-1/G^+_{j,xx}$ in the upper half-plane and its conjugate. The residues are nonzero since both off-diagonal entries are nonzero. Rational equality on a full set of real $t$ forces equality of the upper poles, contradicting step 8. Countability now forces all these determinants to vanish. Each $J_j$ is rank one, since its Gram rows are all proportional to the nonzero root row.

⟨1⟩10. **The possible one-way case.** For $z\ne o$ set
$$
       u_j(z)=(J_j)_{zo}/(J_j)_{oo},\quad
       R_j(z)=G^+_{j,zo}/(2i(J_j)_{zo}),\quad g_j=G^+_{j,oo}.
$$
The magnetic phases cancel in $R_j$. Under the rank-one conclusion,
$|(J_j)_{zo}|^2=(J_j)_{zz}(J_j)_{oo}$.
The reciprocal of this product is tight uniformly in $z$ by the identical, finite, strictly positive diagonal laws. We claim
$$
                 \operatorname{dist}(R_j(z),\{0,1\})\to0
                  \quad\text{in probability as }r(z)\to\infty .
 \tag{12}
$$

⟨2⟩1. A fixed finite measurable function of the whole field evaluated at $S_z q$ changes by $o(1)$ in probability under resampling $o$ as $r(z)\to\infty$. Approximate it in probability by a bounded cylinder function, which is exactly unchanged for all sufficiently distant $z$, with the same approximation error under the fresh law. Apply this to $G^+_{j,zz}$. Its change is
$-tG^+_{j,zo}G^+_{j,oz}/(1+t g_j)$
by (3). The inverse multiplier is finite almost surely on the coupled fields, hence $G^+_{j,zo}G^+_{j,oz}\to0$ in probability. The definition of $J_j$ gives
$$
 |R_j(z)|\,|1-R_j(z)|=
     \frac{|G^+_{j,zo}G^+_{j,oz}|}{4|(J_j)_{zo}|^2}.
$$
This proves (12) even without a uniform deterministic lower bound on the diagonals.

⟨2⟩2. Let $\epsilon_j(z)\in\{0,1\}$ be the nearer point in (12), ties resolved by zero. Formula (3) at $b=o$ and (11) give
$$
 \frac{u'_j(z)}{u_j(z)}=1+t(g_j-2i(J_j)_{oo} R_j(z)),\qquad
 \frac{u_1(z)}{u_2(z)}=\frac{b_z}{b_o}.
$$
Apply the cylinder approximation also to $b_z$, which is nonzero with a fixed marginal law. Thus $b'_z/b_z\to1$ in probability. With $g_j^{[0]}=g_j$, $g_j^{[1]}=\bar g_j$, it follows that
$$
 \frac{b'_o}{b_o}
   -\frac{1+t g_2^{[\epsilon_2(z)]}}{1+t g_1^{[\epsilon_1(z)]}}
             \longrightarrow0\quad\text{in probability}.
 \tag{13}
$$
Indeed $g_j-2i(J_j)_{oo}=\bar g_j$ and the finitely many denominators after replacement are nonzero almost surely. This justifies division by tightness of their reciprocals.

⟨2⟩3. Almost surely the four fractions in (13) indexed by the two binary signs are distinct. At fixed old field each is a nonconstant rational function of $t$ with its own pair of numerator zero and denominator pole. No cancellation is possible by step 8 and positivity. Distinct choices coincide at only finitely many real $t$. The new variable has a density. Select the pair nearest $b'_o/b_o$ in the complex plane, using a fixed order on ties. The random minimum separation of the four fractions is strictly positive almost surely. By (13) the selected pair equals $(\epsilon_1(z),\epsilon_2(z))$ with probability tending to one. In particular there is a *single* binary measurable function $L$ of the field and the fresh root variable with
$$
                          R_1(z)-L\to0
                         \quad\text{in probability}.
$$
This statement holds along every deterministic sequence of diverging displacements.

⟨2⟩4. Enlarge the space to an independent copy of the field of fresh variables and let $S_z$ translate both fields. The reversed quotient $G^+_{1,oz}/(2i(J_1)_{oz})$ equals $1-\overline{R_1(z)}$ identically. By magnetic covariance it equals the quotient for displacement $-z$ evaluated at $S_zq$. Thus $L+L\circ S_z\to1$ in probability. Independence of distant cylinders on this enlarged product implies
$$
 \Pr(L=L\circ S_z)\longrightarrow
           \Pr(L=0)^2+\Pr(L=1)^2\ge1/2,
$$
by bounded cylinder approximation. This contradicts the preceding convergence. The argument permits nonreciprocal sample entries, including a different direction in the two energies. It never uses equality of their moduli.

⟨1⟩11. **QED** by steps 1–10. In particular a nonzero covariant matrix satisfying (2) cannot connect two distinct positive imaginary energies. No assumption on their distance from zero or on a Hall index was used.

### 1.4 Spatial phases

**Corollary 1.** With one label in (2), allow
$$
          T_z^*H(q)T_z=\chi(z) H(S_zq)
 \tag{14}
$$
where $\chi$ is any fixed character of $\mathbb Z^2$. If $e_1\ne e_2$ or $\chi\ne1$, then $H=0$. Otherwise $H=cJ_1$ with a deterministic complex $|c|\le1$.

⟨1⟩1. For (2) and (14), the rows $Y$ constructed in step 2 acquire a common extra factor $\chi(z)$ under translation, compared with $X$. Their own Gram products are covariant as before. Multiply the extension of each approximate row in step 4 by $\chi(x)$. The Gram products of the differences $A_mX-Y$ are then covariant. The estimate (5) and the finite support of changes in $A_m$ are exactly as in steps 3–4. Thus (7)–(9) still hold. Apply the result also to $H^*$ with the conjugate character.

⟨1⟩2. In (10) the ratios now obey $b_z(q)=\chi(z)b_o(S_zq)$. Their absolute values and zero sets are stationary, and $b'_z/b_z$ has the character cancelled. Hence steps 8–10 apply verbatim for distinct energies. For equal energies the two row conclusions and every $J_{xy}\ne0$ give a single complex coefficient $b(q)$ everywhere, with $|b|\le1$ by (2). The relation $b=\chi(z)b\circ S_z$ forces $b=0$ for a nontrivial character. Indeed the mean vanishes and mixing of the product field gives $\mathbb E\bar b\,(b\circ S_z)\to0$, of constant modulus $\mathbb E|b|^2$. The trivial character gives constancy. QED.

## 2. Spectral data at every real point

We verify the boundary and spectral input, using the absorbing rank-one perturbation of [CHANNEL, Theorems 6–8](../../campaign7/proofs/CHANNEL.md). We will need matrix measures on the field as well as deterministic expectations. This section does not depend on §1.

**Lemma 2.** On the plane and on each fixed induced deletion every entry of $G(e+i\eta)$ has a finite probability limit $G^+$ as $\eta\downarrow0$ for every fixed real $e$. On the plane all its entries are nonzero almost surely. With $G^-=(G^+)^*$ and $J=(G^+-G^-)/(2i)$, exactly one of the following three cases holds at each fixed $e$.

* $L_0:=\lim_{\eta\downarrow0}L_\eta<\infty$ almost surely and $J=0$ almost surely.
* $L_0=\infty$ almost surely and $J=0$ almost surely.
* $L_0=\infty$ almost surely and every diagonal of $J$ is strictly positive almost surely.

In the last case $\eta L_\eta$ tends in probability to a finite strictly positive variable. In either other case it tends to zero in probability. We call $e$ divergent in either case with $L_0=\infty$.

⟨1⟩1. Fix a nonzero finite vector $v$ supported on retained sites in $B_k$. For $s>0$ define
$$
 Y_s=\frac{1+i v^*G(e+is)v}{1-i v^*G(e+is)v}
    =1+2i v^*(K-e-is-ivv^*)^{-1}v .
$$
The second formula is rank-one inversion. The first takes values in the closed disk. For $r>0$, $m\ge8(k+1)$ integral, let $d=r\mathbf1_{B_m}$ on retained sites, and average $Y_s(q+td)$ in real $t$ with the standard Cauchy probability density $1/[\pi(1+t^2)]$. Denote this average by $S_dY_s$. We have
$$
                     \|S_dY_s-Y_{s+r}\|_\infty\le8/(mr).
 \tag{15}
$$

⟨2⟩1. The averaged function is bounded by one, holomorphic for $\Im t<0$ and continuous on the real axis. The operators in its formula have imaginary part at most $-s$, their adjoints at least $s$, so the inverses exist by closed range and zero adjoint kernel, with holomorphy by the inverse series. The disk mean with $t=-i(1+z)/(1-z)$ evaluates the Cauchy average at $t=-i$ by bounded convergence at all boundary points except one.

⟨2⟩2. Compare the two absorptions $D_1=s+d$, $D_2=s+r$ and put $C_j=(K-e-iD_j-ivv^*)^{-1}$. For $w=C_jv$ or $C_j^*v$, the imaginary identity gives
$\|D_j^{1/2}w\|^2\le |v^*w|-|v^*w|^2\le1/4$.
Use a diagonal cutoff equal to one on $B_{m/2}$, zero from radius $3m/4$, linear in between. In $C_1^{-1}\xi-\xi C_2^{-1}$ only the hopping commutator remains, with norm at most $16/m$ by absolute row and column sums and both endpoints in $B_m$. Sandwich by $v^* C_1$ and $C_2v$, restricting those vectors to the box at cost $1/(2\sqrt r)$ each. Multiplication by two proves (15).

⟨1⟩2. Extract a weak-star subsequential limit $Y$ in $L^\infty$ as $s\downarrow0$ by diagonal extraction on dense $L^1$ tests. For fixed $d$ the averaging operation preserves that convergence since a finite shift $u$ changes the Gaussian law by density
$$
 R_u(q)=\exp((u\cdot q-\|u\|^2/2)/\lambda^2),\qquad
 \|R_u\|_2=\exp(\|u\|^2/(2\lambda^2)).
$$
The shifted preadjoint of a test $f$ is $R_u f(q-u)$, with the original $L^1$ norm, so its mixture is integrable. Weak-star passage in (15) gives $\|S_d Y-Y_r\|_\infty\le8/(mr)$. Choose $m=\lceil L/r\rceil$, $L\ge1$, $0<r\le1$. Then $\|d\|\le2L+3$, and each coordinate tends to zero. For a continuous cylinder $f$ of modulus at most one, Cauchy–Schwarz with the density on $|t|\le T$ and the Cauchy tail on the complement give
$$
 \limsup_{r\downarrow0}\|S_dY-Y\|_1
 \le\big[1+e^{T^2(2L+3)^2/(2\lambda^2)}\big]\|Y-f\|_2+
       4/(\pi T).
$$
Here $S_d f\to f$ in $L^1$ by bounded convergence. Approximate $Y$ arbitrarily closely by these cylinder functions, then take $T\to\infty$ and finally $L\to\infty$. This proves $Y_r\to Y$ in $L^1$ and hence in probability through all heights.

⟨1⟩3. To exclude $Y=-1$ compress to the support of $v$, of size $j$, and condition on the exterior and centered differences. The compression is $(tI-Z)^{-1}$ with independent Gaussian common mean $t$ of standard deviation $\delta=\lambda/\sqrt j$ and $\Im Z\ge sI$ by Schur complementation. Put $h'(t)=v^*(tI-Z)^{-1}v$. The real part of the principal square root of $-i h'(t)$ is harmonic below the line, dominates $\sqrt{|h'(t)|/2}$ on the line and is at most $\|v\|/\sqrt\delta$ at $-i\delta$. Use the scaled disk mean from step 1. The Gaussian density is at most twice the centered Cauchy density of scale $\delta$ since $\sqrt{\pi/2}(1+x^2)e^{-x^2/2}\le2$. Thus $\mathbb E\sqrt{|h'|}\le4\|v\|/\sqrt\delta$ uniformly in height. Along an almost surely converging subsequence Fatou and $1+Y_s=2/(1-i h')$ exclude $Y=-1$. Continuous inversion and polarization on pairs of sites now give all the entrywise limits. Intersection over sites is countable. The lower sign follows by adjunction.

⟨1⟩4. On the plane, place a shortest path from $x$ to $y$ strictly inside a fixed square. At positive height eliminate the exterior. The finite Schur denominator consists of the real diagonal variables plus a matrix independent of them, convergent in probability by the finite set of exterior entries already treated. Its limiting determinant has full diagonal monomial coefficient one. A nonzero polynomial in real inputs has a null zero set by induction and Fubini, so inversion is legitimate. The cofactor for the $xy$ entry is also a nonzero polynomial at every fixed exterior correction. Send all off-path variables to a common positive number tending to infinity and take the path potentials $e+10$. The complement inverse tends to zero by the inverse series. The limiting path is chordless, with invertible denominator by the row sum bound, and its end-to-end entry has numerator the nonzero product of its bonds up to sign. This includes a single site. This proves nonvanishing for all entries of $G^+$.

⟨1⟩5. The positive semidefinite $J$ obeys (3) without assuming positive diagonals, since the finite denominator can vanish for at most one value of the independent fresh variable. If $J_{bb}>0$ then $J'_{bb}>0$. If also $J_{xx}=0$, its row is zero and $J'_{xx}=|tG^+_{xb}/(1+t g^+)|^2J_{bb}>0$ almost surely. A nonzero $J_{xx}$ stays nonzero almost surely since after multiplication by $|1+t g^+|^2$ the new diagonal is a polynomial with positive constant term. Equality in law excludes mixed zero and nonzero diagonals. The event that all vanish is shift invariant, hence has probability zero or one by cylinder approximation and disjoint translates. This proves the claimed imaginary alternative.

⟨1⟩6. With the deletion notation in the setting, define
$$
 w_\eta=\delta_o+(D_e-i\eta)^{-1}h,\qquad
 \zeta_\eta=e+i\eta+h^*(D_e-i\eta)^{-1}h .
$$
Vectors on the deletion are extended by zero at $o$. Schur complementation gives $G\delta_o=w_\eta/(q_o-\zeta_\eta)$ and $\Im\zeta_\eta=\eta L_\eta$. The finite probability limit $\zeta$ is independent of $q_o$, so $q_o-\zeta\ne0$ almost surely. Thus $J_{oo}=\Im\zeta/|q_o-\zeta|^2$. Spectral monotonicity gives $L_0=1+\int t^{-2}d\langle h,\mathbf1_{dt}(D_e)h\rangle$. It is finite precisely when $D_e w=h$ has a solution in the domain, almost surely by injectivity and the spectral theorem. In that case $w=(D_e)^{-1}h$ on the range and the deleted resolvent column converges in norm by dominated convergence. The domain condition follows from $t/t=1$ off zero.

⟨2⟩1. This solvability event is unchanged almost surely under replacing any one exterior coordinate $q_y$. Fix all other coordinates and impose every row except $y$. The image of this affine solution set in the two coordinates
$(w_y,(D_e w)_y-q_y w_y-h_y)$
is an affine subset of $\mathbb C^2$, possibly empty, independent of $q_y$. The missing row intersects it with the line of slope $-q_y$ through the origin. A point off the origin works at most once, a line avoiding zero works except possibly in its parallel direction, and a set containing the origin always works. Thus each section is null or conull. Measurability follows from the spectral integral test including the pole, which also characterizes existence if a kernel occurs. Fubini and successive fresh replacements give independence of each finite list of old variables, hence of the event itself. This proves zero-one. The argument applies on the exterior product. In the finite case $\eta L_\eta\to0$ almost surely. QED by steps 1–6.

### 2.1 Matrix measures on the field and the ordinary probes

**Lemma 3.** Let $E_m\to e$ be arbitrary deterministic energies and $s_m>0$ tend to zero in any relation to $E_m-e$. Set
$$
      I(E,s)=[E-s,E+s],\qquad M(E,s)=P_{I(E,s)}/(2s).
$$
Entrywise as matrix measures on the field, against bounded continuous cylinder functions,
$$
 M(E_m,s_m)\,d\mathbb P\longrightarrow d\Gamma_e,\qquad
 \pi^{-1}\Im G(E_m+i s_m)\,d\mathbb P\longrightarrow d\Gamma_e .
 \tag{16}
$$
In the positive imaginary case $d\Gamma_e=J\,d\mathbb P/\pi$. In a real case define $u_o=1$ and $u_{o^c}=G^{(o),+} h$. Then
$$
 d\Gamma_e=uu^*d\nu_e,\qquad
 \nu_e(F)=\widehat{\mathbb E}\big[p(\zeta) F(\zeta,q_{\ne o})\big],
 \tag{17}
$$
with the hat denoting the product law off the root. All coordinates $u_x$ are finite and nonzero $\nu_e$-almost surely. The site measures of two distinct energies are mutually singular whenever at least one is real, including for different anchoring sites.

For each fixed Hermitian local $A$ the expectation $\mathbb E\operatorname{Tr}(A P_{dt})$ has continuous density $s_A(e)=\int\operatorname{Tr}(A\,d\Gamma_e)$. It is strictly positive on nonzero positive $A$. In particular $0<n(e)=s_P(e)\le W$, and the ordinary local functionals in the question are
$$
 f_e(A)=s_A(e)/n(e),\qquad
 f_e(P_x)=1,\qquad |f_e(A)|\le\|A\|_{\rm ent}:=\sum_{x,y}|A_{xy}|.
 \tag{18}
$$
The limit in the question exists for every deterministic $e$. It also holds with the same value along arbitrary positive-length Borel subsets of intervals shrinking to that point.

⟨1⟩1. **Poisson limit at fixed energy.** For a diagonal, Schur integration in $q_o$ gives exactly
$$
 \frac1\pi\mathbb E[F(q)\Im G_{oo}(e+i\eta)]
   =\widehat{\mathbb E}\int p(a+bt) F(a+bt,q_{\ne o})\,
                          \frac{dt}{\pi(1+t^2)}
$$
where $a+ib=\zeta_\eta$. The limit follows by bounded convergence in probability with an independent Cauchy variable. If $b$ has strictly positive limit, this is precisely the integral with density $J_{oo}/\pi$ by the limiting Schur formula. Thus the nonnegative diagonals converge in probability and in expectation to their integrable limits, hence in $L^1$ by considering their minima with those limits. Cauchy–Schwarz on the positive matrix gives uniform integrability of its entries, proving the positive case at fixed energy. In a real case this gives the root law (17), whose projection off the root is equivalent to the exterior product law. The same holds at every site by covariance.

⟨1⟩2. **Real matrix law.** Take a finite square $S$ containing the tested sites and the root strictly inside. Given its exterior and centered differences on $S$, the compressed inverse is $(tI-Z_\eta)^{-1}$ in the common mean $t$ of the site variables in $S$. Its Gaussian standard deviation is $\lambda/\sqrt{|S|}$. The matrix $Z_\eta$ converges in probability to a finite $Z$ by Lemma 2 on the exterior. The limiting inverse denominator is invertible almost surely by the leading diagonal monomial, and its inverse is Hermitian since $J=0$ on the plane. Thus $Z$ is Hermitian almost surely. Its eigenvalues are simple almost surely. Indeed the discriminant polynomial on the sum-zero hyperplane of centered differences is nonzero, as seen by making the diagonal entries widely separated at fixed exterior. The centered Gaussian is nondegenerate on that hyperplane.

⟨2⟩1. Take a further almost surely converging subsequence of $Z_\eta$ from any given sequence. For each such conditioning, the positive matrix measures $\pi^{-1}\Im(tI-Z_\eta)^{-1}dt$ converge against continuous functions vanishing at infinity to the spectral measure of $Z$. Their total mass is the identity. To check this, convolution at a real $x$ with the Poisson kernel of width $b>0$ evaluates the imaginary part at $x-ib$ divided by $\pi$, by the disk mean. Multiply the result at zero by $\pi b$ and send $b\to\infty$ using finite matrix inversion and monotone convergence in quadratic forms to obtain the total mass. At fixed $b$ the convolutions converge by matrix inversion. Integrate against compact continuous tests and let $b\downarrow0$, using their uniform Poisson approximation and the mass bound. Density handles all tests vanishing at infinity. The actual tests include the Gaussian density of $t$ and have this property. The mass bound gives dominated convergence over the retained field. The limit is independent of subsequence.

⟨2⟩2. This limit has rank one relative to its trace on $S$, since the retained field and $t$ are recovered from the full field, and a single simple eigenvalue can equal that $t$. On the root graph its direction normalized at $o$ is $u|_S$. Indeed the complementary minor after removing $o$ is the Schur denominator on the deletion with the same exterior correction because the root is strictly inside. It is invertible almost surely in the product exterior of the root by the full diagonal monomial, hence also for the tilted marginal in (17). Solving the remaining rows gives $G^{(o),+}h$ there. For any other site choose the square large enough to contain a shortest path strictly inside. Sending the other off-path variables except the root to infinity in the deleted inverse as in Lemma 2 gives a nonzero numerator for that coordinate, since the deleted path receives a source of modulus one at its first site and no other source. Thus every $u_x$ is nonzero almost surely. To exclude trace mass invisible at $o$, apply the argument with each site of the tested block in turn as root in a common larger square. Its rank-one direction has nonzero $o$ component almost everywhere in its diagonal measure. Therefore all the diagonal measures are equivalent. This proves (17) on all finite blocks.

⟨2⟩3. Each real graph has product measure zero. For distinct real energies the rational comparison in §1 step 8 uses only the deletion limit, not the imaginary sign. Thus their graph values disagree almost surely on the product exterior. The exterior marginals are equivalent to that product. For a positive imaginary energy its diagonal law is equivalent to product measure. This proves the claimed singularity with either anchoring site.

⟨1⟩3. **Changing deterministic centres.** We justify the joint limit since it also permits selecting shrinking intervals after a finite covering argument. For a unit finite vector $v$ and each integer $k\ge1$, the $k$th power of $Y_s$ from Lemma 2 satisfies (15) with right side $8k/(mr)$. The Cauchy integral evaluates the power by holomorphy, and telescoping costs $k$. Any weak-star cluster point of $Y_{s_j}(E_j)^k$ with $(E_j,s_j)\to(e,0)$ therefore satisfies the same estimate against $Y_r(e)^k$ at fixed $r,m$ by continuity away from height zero. The cylinder translation argument of Lemma 2, step 2 implies that this point coincides with the probability limit at fixed $e$. Thus all powers have joint weak-star limits.

⟨2⟩1. For $0<\rho<1$ put $g_\rho(z)=-i(\rho z-1)/(\rho z+1)$. Uniform polynomial approximation on the disk by the geometric series gives a joint limit for its expectation against each bounded field test. To remove $\rho$ take initially a cylinder character $F(q)=\exp(i\sum b_y q_y)$ with finitely many real $b_y$. In the common mean $t$ on the support of $v$ shift the integration contour from $t$ to $t-i$ for both the original quadratic resolvent and its regularization. Rectangles in the lower half-plane are legitimate by the inverse bound $1/s$, the Cayley bound one, holomorphy and Gaussian decay on the vertical sides. At the shifted arguments $h'=v^*((t-i)I-Z_s)^{-1}v$ has modulus at most one with nonnegative imaginary part. Thus $|1+Y_s|=2/|1-i h'|\ge1$. Since $|1+\rho Y_s|\ge1/2$ for $\rho\ge1/2$, the regularization error is at most $4(1-\rho)$. With $j=|\operatorname{supp}v|$, its expectation against $F$ before shifting is bounded in modulus by
$$
             4(1-\rho)\exp\left(j/(2\lambda^2)+\sum_y|b_y|\right).
$$
This works uniformly in the real energy and positive height. Let $\rho\uparrow1$. Testing also with the conjugate character gives the same joint assertion for the imaginary part. Polarization yields the statement for every entry.

⟨2⟩2. The positive diagonal laws are uniformly tight on each finite group of field coordinates. At a tested site $x$, the portion with $|q_x|>T$ is bounded by $\sup_{|t|>T}p(t)$ by root integration. At $y\ne x$ the cost of $|q_y|>T$ is at most $W\Pr(|q_y|>T)$ by conditioning at $x$. Entry variation is dominated by the half-sum of the two diagonal laws. Consequently the characteristic function limits at step 3.1 give joint convergence for every bounded continuous cylinder test. For instance one can extract weakly on each compactified finite block, exclude endpoint mass by tightness and use Fourier uniqueness on the finite real coordinates. This proves the second limit of (16).

⟨1⟩4. **Sharp energy intervals.** For bounded cylinder $F$ the variation of $\mathbb E[F(P_{dt})_{xy}]$ is at most $W\|F\|_\infty dt$ by positivity on finite partitions and the site bound. In the variable $v=(t-E_m)/s_m$, the function $\mathbf1_{[-1,1]}(v)/2$ is in the $L^1$ closure of the span of $b/[\pi(v^2+b^2)]$ for $b>0$. Indeed differences in $b^2$ of the reciprocal denominator at one give $(1+v^2)^{-k}$ for all positive integers $k$, with the derivatives dominated near one by $(k-1)!(1/2+v^2)^{-k}$. Approximate $(1+v^2)$ times an even compact continuous test uniformly as a continuous function of $(1+v^2)^{-1}$ on $[0,1]$ by polynomials and divide back. Continuous approximation of the interval finishes the argument. Each Poisson kernel with fixed relative width $b$ gives the same limit, and the $L^1$ errors cost at most $W\|F\|_\infty$ times that error. This gives the first limit in (16).

⟨1⟩5. **Ordinary ratios.** The expected spectral entries have the claimed densities by testing the Poisson limits in energy against compact continuous functions, using entry domination by $W$ and Poisson approximation in finite measures. Joint convergence implies continuity at boundary points by choosing one small positive height at each varying point with error below $1/m$ on any fixed entry. Positivity on all finite blocks and stationarity give the bounds (18) once strict positivity is checked.

⟨2⟩1. Fix nonzero finite $v$ and choose a support site $b$ with $v_b\ne0$. At a real point reroot (17) at $b$. In a large square the numerator of $v^*u$ after multiplying by the complementary Schur determinant has full diagonal monomial coefficient $\bar v_b$, since the other terms use cofactors of smaller degree. This gives positivity almost everywhere under that site law. In the positive imaginary case $v^*G^+_{\cdot b}\ne0$ almost surely by the cofactor polynomial with coefficient $\bar v_b$ on the product of all diagonal variables except $b$ in a containing square. If $v^*Jv=0$, then $v^*J=0$ by positivity, and (3) after resampling $b$ makes $v^*J'v>0$ almost surely since $J_{bb}>0$. If it is positive the polynomial with that constant term stays positive almost surely after the replacement. Equality in law proves positivity almost surely in this case as well. Spectral decomposition of positive probes now gives the assertion. This argument concerns each fixed $v$, without claiming strict positivity on all sample-dependent vectors. Continuity and $n(e)>0$ give the shrinking-set ratios. QED.

## 3. Spectral rigidity and a full set of spatial Fourier tests

Interpret the character law (14) for a matrix of measures $D$ as the equality
$$
          (S_z)_*(T_z^* D T_z)=\chi(z)D .
 \tag{19}
$$
This agrees with (14) for densities relative to the product field. Write $\Gamma_e$ for Lemma 3, with total matrix denoted by $\Gamma_e(1)$. The limiting graph in (17) can be singular. A density with respect to the product law is not presumed in (19).

**Theorem 4 (all prescribed energies).** Suppose $D$ is a matrix of finite complex measures satisfying (19) and
$$
              \begin{pmatrix}\Gamma_e&D\\D^*&\Gamma_{e'}\end{pmatrix}\ge0
 \tag{20}
$$
on every event and finite site block. If $e\ne e'$ then $D=0$, with no branch assumption. If $e=e'$ is divergent, then $D=c\Gamma_e$ for a deterministic $|c|\le1$ when $\chi=1$, and $D=0$ otherwise. This includes the positive imaginary case. For a finite branch the diagonal assertion with trivial character can fail.

⟨1⟩1. If either energy is real and they differ, the entry measures of $D$ are absolutely continuous with respect to both associated diagonal laws by (20). These laws are mutually singular by Lemma 3. For two positive imaginary energies take Radon–Nikodym derivatives with respect to product measure using (20). On the common full set given by countably many sites and rational complex vectors the order is pointwise. Corollary 1, applied after multiplication by $\pi$, gives exactly the assertion. This covers the equal positive case too.

⟨1⟩2. **Real divergent case.** Write $\nu=\nu_e$, $r_y=|u_y|^2$. By the rank-one density in (17), (20) forces $D=F\,\Gamma_e$ with measurable $|F|\le1$. Indeed the two diagonal blocks have the same one-dimensional range at almost every point on every block containing $o$, and the $oo$ entry fixes the scalar. From translation of the approximating projections in (16) and (19) one has
$$
 (S_z)_*(r_z\nu)=\nu,\qquad r_{y+z}=r_z(r_y\circ S_z),\qquad
                  F\circ S_z=\overline{\chi(z)}F .
 \tag{21}
$$
The second identity follows by composing shifts in the first and uniqueness of densities. The last follows by comparing the $oo$ entries for $D,\Gamma_e$. The positive $r_z$ ensure all shifts preserve measure class. Also $\sum_z r_z=\infty$ almost everywhere. Otherwise the deleted solution from (17) would be square summable, satisfy $D_e u_{o^c}=h$ by taking the finite row limits, and be in the domain since rearrangement gives a square summable diagonal product. This contradicts divergence and the equivalence of the exterior marginal to product measure.

⟨1⟩3. We show that **every** bounded measurable $F$ obeying the last equation of (21) is constant. The extra character matters for moving boundaries. Normalize $\nu$ to $\nu^\circ=\nu/n(e)$ and define for $L\in\mathbb N$
$$
 A_L f=\frac{\sum_{z\in B_L}r_z f\circ S_z}{\sum_{z\in B_L}r_z}.
$$
For $f\ge0$, $\int A_L f\,d\nu^\circ\le4\int f\,d\nu^\circ$. Indeed (21) changes the multiplier under the integral to
$\sum_{z\in B_L}r_z/(\sum_{y\in z+B_L}r_y)$.
Partition each coordinate interval into its nonpositive and positive parts. Within each of the four product pieces every denominator contains the entire piece's mass. Each piece contributes at most one.

⟨2⟩1. Fix a nonroot coordinate $q_b=t$. As functions of this variable given the other exterior coordinates, the $u_y$ all have affine numerators with a common affine denominator, off at most one pole and null sets. For example apply the rank-one inverse formula on the deletion of $o$ between an old typical value and a fresh $t$. Lemma 2 gives the limits in probability of both fields. The denominator is $1+(t-q_b)G^{(o),+}_{bb}$, and the change to $u_y$ is $-(t-q_b)G^{(o),+}_{yb}u_b$ divided by that denominator, with the old values on the right. The root value one fits the same denominator. Fubini gives a single old base choice working for almost every fresh $t$ and all $y$, for almost every retained exterior. This is a calculation on the product exterior before the graph root is inserted.

⟨2⟩2. Approximate $F$ in $L^1(\nu^\circ)$ by bounded cylinder functions $f_m$ of modulus at most one within $2^{-m}$. Insert $\chi(z)$ in the numerator of $A_L f_m$. For fixed $m$ omit all numerator terms whose shifted cylinder uses the root or $b$. There are finitely many. Their total relative weight tends to zero almost surely by step 2, hence in mean. Choose $L=L_m$ making that cost at most $2^{-m}$. The resulting averages differ from $F$ by at most $5\cdot2^{-m}$ in $L^1$ by step 3 and the eigenfunction equation. They converge almost surely by summability. After graph substitution and conditioning as in step 3.1 the retained tests are independent of $t$. Each modified average is a rational function $P_m(t)/Q_m(t)$ with both degrees at most two, $|P_m|\le Q_m$, since the common squared denominator cancels. Normalize the polynomial pair by the maximum of $Q_m$ on $[-1,1]$, which is nonzero. A coefficientwise convergent subsequence exists by norm equivalence in finite dimension. Its denominator limit has maximum one, so outside finitely many roots $F$ is a rational function of degree at most two almost everywhere in $t$.

⟨2⟩3. The same argument applies to $F^3$ with character $\chi^3$. For almost every retained exterior the cube of the first rational function agrees with a rational function of degree at most two off a null set. Equality there is equality of rational functions. In reduced form a nonconstant rational function has either numerator or denominator of degree at least one, and its cube has a corresponding degree at least three. Thus $F$ is constant in $t$ almost everywhere. This power argument avoids inferring constancy merely from unit modulus, which would allow nonconstant rational functions. Apply it separately at each exterior coordinate. Equivalence of the exterior marginal to product and successive fresh replacements as in Lemma 2 imply $F$ constant almost surely. For a nontrivial character (21) then forces zero.

⟨1⟩4. **QED** by steps 1–3. The real case extends the invariant-indicator argument of [FACTORISATION, Lemma 6](../../campaign6/synthesis/FACTORISATION.md) to all characters. The positive imaginary proof used a different argument in §1. We justify the finite-branch caveat below.

### 3.1 Consequences for one shrinking interval

Call a family $V=(V_\alpha)$ admissible on $I$ if its measurable bounded kernels are covariant as a family, with permutations of a countable label set allowed, and almost surely
$$
         \sum_\alpha V_\alpha^*V_\alpha\le P_I,\qquad
         \sum_\alpha V_\alpha V_\alpha^*\le P_I .
 \tag{22}
$$
The positive sums are strong limits. In a mixed expression the permutation is common to the two families. In particular every single filter $g(K)$ with $|g|\le\mathbf1_I$ is allowed, as are the individual atomic projections in $I$. One may enumerate atoms by rational quantiles strictly inside the jumps of a positive summable mixture of site measures of mass one, removing nonatoms and duplicates by their measurable singleton weights. Covariance is required only up to the resulting permutations. Define
$$
 \pi_V(x)=\mathbb E\sum_\alpha |V_\alpha(x,o)|^2,\qquad
 m_V=\sum_x\pi_V(x)\le W|I|.
$$

**Theorem 5 (spatial phases and thin sets).** Let $s_m\downarrow0$, $E_m\to e$ with $e$ divergent and $V$ admissible on $I(E_m,s_m)$. In each assertion the upper bound is uniform over these families, which can vary with $m$. No relation between $|E_m-e|$ and $s_m$ is imposed. Use the torus $\mathbb T^2=\mathbb R^2/(2\pi\mathbb Z)^2$.

1. For every closed $F\subset\mathbb T^2$ missing zero,
$$
 \sup_{k\in F}\left|\sum_x e^{ik\cdot x}\pi_V(x)\right|=o(s_m).
 \tag{23}
$$
2. For every fixed $L<\infty$, uniformly in Euclidean unit vectors $v$ and $a\in\mathbb R$,
$$
                       \sum_{|v\cdot x-a|\le L}\pi_V(x)=o(s_m).
 \tag{24}
$$
This includes all coordinate lines and the sides of arbitrarily translated or rotated squares with bounded boundary thickness.
3. For every fixed $L<\infty$, uniformly in Euclidean centres $y\in\mathbb R^2$ and radii $R\ge0$,
$$
                   \sum_{\big||x-y|_2-R\big|\le L}\pi_V(x)=o(s_m).
 \tag{25}
$$

⟨1⟩1. We specify the extraction used here and below. For positive matrix measures dominated by $M(E_m,s_m)d\mathbb P$, all entry variations are bounded by half the sum of the corresponding diagonal measures, by positivity and partitions. Compactify each real field coordinate by adding its two endpoints and use the compact countable product. Use a countable dense family of continuous functions, diagonal subsequences and representation by finite measures to extract all entries. The limiting dominating measures are those in Lemma 3, since continuous cylinders are uniformly dense on this compact product. They charge no added endpoints. Cutoffs in finitely many coordinates then give convergence on every bounded continuous cylinder of the original field. Positive matrix inequalities pass by nonnegative tests against countably many rational complex vectors on finite blocks. The same applies to a positive matrix on doubled indices with fixed diagonal bounds on each copy. One can add compact mark coordinates and keep domination on the field marginal. All statements follow by subsequence extraction, with no change of the dominating energy limit.

⟨1⟩2. Put $D_k\delta_x=e^{ik\cdot x}\delta_x$. The matrix
$$
 Q_m=(2s_m)^{-1}\sum_\alpha V_\alpha^* D_{k_m} V_\alpha
$$
is the off-diagonal block of a positive doubled matrix with diagonals $M(E_m,s_m)$, by (22) and Cauchy–Schwarz. Indeed the column map $\xi\mapsto(V_\alpha\xi)_\alpha$ is a contraction supported on $P_I$. Extract $k_m\to k\in F$ and a weak limit of the off-diagonal measures as in step 1. Since $T_z^*D_{k_m}T_z=e^{ik_m\cdot z}D_{k_m}$, (19) holds with $\chi(z)=e^{ik\cdot z}$. Theorem 4 forces zero. Evaluation on the root and constant test proves (23) by contradiction along arbitrary sequences.

⟨1⟩3. For $L\ge0$ take $\delta=1/(1+L)$. The characteristic function of the sum of two independent uniform variables on $[-\delta/2,\delta/2]$ is $\psi(t)=(\sin(\delta t/2)/(\delta t/2))^2$, nonnegative and at least $1/2$ on $[-L,L]$ by $\sin b/b\ge1-b^2/6$ there. Majorize the slab by $2\psi(v\cdot x-a)$. For every fixed nonzero frequency $h$ in that distribution's support, the possible $hv$ stay in a compact set missing zero modulo $2\pi$. Apply (23), divide by $s_m$ and use domination by $2W$ for the modulus of the unmultiplied Fourier sum after division. The distribution has no atom at zero. This proves (24) by dominated convergence, including varying $v,a$.

⟨1⟩4. **Curved boundaries.** For bounded $R$ this follows from (24) in one coordinate. Suppose along a sequence $R_m\to\infty$ and centres $y_m$ that (25) fails. Mark the output sites by
$$
           v_m(x)=\frac{x-y_m}{|x-y_m|_2},\qquad
           t_m(x)=|x-y_m|_2-R_m
$$
using any fixed unit vector if the denominator is zero. For the compact mark space $\mathbb S^1\times[-\infty,\infty]$, extract the positive matrix measure induced by
$$
 (2s_m)^{-1}\sum_\alpha V_\alpha^*\operatorname{diag}
                  [f(v_m(x),t_m(x))] V_\alpha\,d\mathbb P
$$
for continuous mark tests $f$. Its field marginal is at most $\Gamma_e$ by (22). Restrict the limit $M$ to finite $t$. Its $oo$ entry has positive mass on $|t|\le L$ by the closed-set upper bound on the limiting upper mass of that set. Under translation by $z$ it satisfies
$$
 (S_z)_*(T_z^* M(f) T_z)= M\big(f(v,t+z\cdot v)\big).
 \tag{26}
$$
For a continuous test compactly supported in $t$ this follows from the uniform expansions
$v_m(x+z)-v_m(x)\to0$ and $t_m(x+z)-t_m(x)-z\cdot v_m(x)\to0$
on the contributing sites where $|x-y_m|_2\ge R_m-O(1)$. They follow by the triangle inequality and subtraction of squared distances. The uniform error in expectations of each entry is controlled by (22) and the site bound. Approximation by cutoffs extends (26) to bounded Borel tests on the finite marks by uniqueness of measures.

⟨2⟩1. For every Borel direction set $U$, the field marginal $M(\mathbf1_{v\in U})$ is covariant, between zero and $\Gamma_e$. Apply Theorem 4 to get $M(\mathbf1_{v\in U})=\kappa(U)\Gamma_e$, where $\kappa$ is the finite positive measure obtained by dividing the $oo$ total by $n(e)$. Thus the direction and field marginal is the product $\kappa\otimes\Gamma_e$. At each rational $0<\rho\le1$ take the matrix of measures with mark multiplier $e^{i\rho t}$ on directions and field. It is an off-diagonal block with both diagonal measures $\kappa\otimes\Gamma_e$, by positivity and the unit modulus of the multiplier.

⟨2⟩2. For precision, dominate every entry on the field by a positive summable mixture of the diagonal measures of $\Gamma_e$, say $\gamma=\sum_{j\ge1}2^{-j}(\Gamma_e)_{x_jx_j}$ for an enumeration of the sites. Use Radon–Nikodym derivatives on $\kappa\otimes\gamma$ for the last doubled matrix. At almost every $v$ the sections define field measures satisfying (20), by Fubini on the countably many finite rational matrix tests. Equation (26) gives (19) there with character $\chi(z)=e^{i\rho z\cdot v}$, by testing all direction sets and a countable determining class of field cylinders, then intersecting over $z$. This character is nontrivial since $0<\rho\le1$ and $v$ has unit length. Theorem 4 gives zero. Hence the $oo$ integral of $e^{i\rho t}$ over the finite marks vanishes for every such $\rho$. Send $\rho\downarrow0$ through rationals and apply bounded convergence. This contradicts the positive finite-mark mass. QED.

## 4. Sharp factorisation without choosing the imaginary branch

For a deterministic bounded weight $m(x)$ and two admissible families on common labels define
$$
 C_m(V,W';B,A)=\sum_x m(x)\mathbb E\sum_\alpha
                     \operatorname{Tr}(B_x V_\alpha A (W'_\alpha)^*).
 \tag{27}
$$
In this section $m$ as a subscript on $C$ denotes a mask, not a subsequence number. Use masks of modulus at most one with the following property. For each fixed $z$ the differences $m(x+z)-m(x)$ tend uniformly to zero outside the union of a bounded number of slabs or annuli of uniformly bounded thickness as in (24)–(25). All locations, orientations, centres and radii can vary. This includes the sharp square exterior, Euclidean disk exterior, their intersections with any angular sector, and products with bounded uniformly continuous functions of $x/R$ for $R\to\infty$ after normalization. An angular sector here has two bounding rays and a vertex. Crossing either ray under a shift puts the point in a fixed-width strip of its line. For disks the triangle inequality gives the asserted annulus. The reflected masks $m(-x)$ satisfy the same condition.

**Theorem 6 (unconditional local result).** At a prescribed $e$, the following are equivalent.

1. $L_0(e)=\infty$ almost surely.
2. For every $E_j\to e$, $s_j\downarrow0$, every admissible pair on the same $I(E_j,s_j)$, every mask sequence just specified and all fixed local Hermitian $A,B$,
$$
 C_m(V,W';B,A)
       = f_e(B) f_e(A) C_m(V,W';P,P)+o(s_j).
 \tag{28}
$$
3. The same replacement holds even just for $E_j=e$, $V=W'=P_{I(e,s_j)}$, the fixed square exterior $r>0$, $A=P$, and all fixed single-site $B$.

If the two families are supported on intervals $I(E_j,s_j)$ and $I(E_j',s_j)$ with $E_j\to e$, $E_j'\to e'\ne e$, then
$$
                        C_m(V,W';B,A)=o(s_j)
 \tag{29}
$$
without any branch assumption. The estimates are uniform in families, hence in all real times and separately at the atomic plateau. Uniformity here and in the mask statements means the assertion along every permitted sequence. In particular compact sets of centres contained in the divergent set admit the same estimates with $f_{E_j}$ and $s_j\downarrow0$ uniformly by sequential compactness and Lemma 3. No polynomial rate is asserted by (28)–(29).

⟨1⟩1. A fixed matrix unit summed over translates with coefficients of modulus at most one is a partial shift with phases and bounded coefficients of modulus at most one. Partial sums converge strongly by squared summability on vectors. Thus $B[m]=\sum_x m(x)B_x$ has norm at most $\|B\|_{\rm ent}$. If $A,B$ are supported on $B_d$ and $m$ is supported on $U$, the absolute sum in (27), even with absolute values before the label sum and expectation, is at most
$$
 \|A\|_{\rm ent}\|B\|_{\rm ent}
 \left(\sum_{x\in U+B_{2d}}\pi_V(x)\right)^{1/2}
 \left(\sum_{x\in U+B_{2d}}\pi_{W'}(x)\right)^{1/2}.
 \tag{30}
$$
For each pair of units the two entry displacements change $x$ by no more than $2d$ after reanchoring at the origin. Cauchy–Schwarz over sites, labels and field and magnetic covariance prove (30). Cycling the trace, translating by $-x$ and relabeling gives the exact reversal
$$
 C_m(V,W';B,A)=C_{m(-\cdot)}(W'^*,V^*;A,B).
 \tag{31}
$$
The second bound of (22) ensures admissibility of the adjoint families.

⟨1⟩2. Take $\|B\|_{\rm ent}\le1$. For the diagonal case put
$$
 Z_j=(2s_j)^{-1}\sum_\alpha (W'_\alpha)^* B[m] V_\alpha .
$$
It is the off-diagonal block of a positive doubled matrix with diagonals $M(E_j,s_j)$ by (22) as in Theorem 5. Extract an entry limit as measures on the field. This limit satisfies (19) with trivial character. Indeed translation by $z$ changes the mask to $m(x+z)$. Test any fixed matrix entry against a bounded cylinder function. On the region of uniform small change use (30) times that small bound and $\pi_V(\mathbb Z^2),\pi_{W'}(\mathbb Z^2)\le2Ws_j$, with $\pi_V(U)$ denoting the sum on $U$. On the remaining set use (30), with an extra factor two, and Theorem 5. Enlarging by $B_{2d}$ adds at most $2\sqrt2 d$ to the width of each slab or annulus. Both errors divided by $2s_j$ vanish. This proves covariance of every entry as a measure, including the off-diagonals.

⟨2⟩1. Theorem 4 at divergent $e$ implies the extracted limit is $c\Gamma_e$. Pair with $A$ and with $P$ to deduce
$$
               C_m(V,W';B,A)-f_e(A) C_m(V,W';B,P)=o(s_j)
$$
by Lemma 3. The conclusion holds on the original sequence since a violation would persist on an extracted subsequence, and scaling handles general $B$. Reverse by (31) and apply it once more for $B$, proving (28) and hence $1\Rightarrow2\Rightarrow3$.

⟨1⟩3. In the mixed case the two diagonal bounds in the extraction use the respective energies. If either energy is real, the limit block is zero even without covariance because of the singularity of the limiting diagonal measures in Lemma 3. Otherwise both energies are divergent and the mask comparison applies to both. Now (20) for distinct energies gives a zero block. This proves (29).

⟨1⟩4. **Necessity and a finite-branch obstruction in this model.** Assume instead that $L_0(e)$ is finite almost surely. We prove a strictly positive lower bound for
$\liminf_{s\downarrow0}(2s)^{-1}\mathbb E |P_{I(e,s)}(o,o)|^2$.
Put $w=\delta_o+D_e^{-1}h$, $\zeta=e+h^*D_e^{-1}h$ at the fixed exterior. At root potential $\zeta$ we have $(K-e)w=0$, $w_o=1$ and $w$ is in the domain. For $q_o=\zeta+st$, $|t|\le1/2$, the residual has norm $s|t|$. Consequently $\|(1-P_I)w\|\le |t|$ by the spectral theorem. Thus $|\langle \delta_o,P_I w\rangle|\ge1/2$ and $P_I(o,o)\ge1/(4 L_0)$. Integrate the square on this interval of root potentials. Fatou gives
$$
 \liminf_{s\downarrow0}\frac{\mathbb E |P_{I(e,s)}(o,o)|^2}{2s}
            \ge\frac1{32}\widehat{\mathbb E}\frac{p(\zeta)}{L_0^2}>0 .
 \tag{32}
$$
Since $\sum_y\mathbb E|P_I(y,o)|^2\le2Ws$, property 3 is impossible. Indeed the response for $B=P_y$ is $\mathbb E(P_I)_{oo}-\mathbb E|P_I(y,o)|^2$, and $f_e(P_y)=1$. Property 3 would give the same strictly positive lower bound at every fixed site, contradicting summation over a sufficiently large finite set. This proves $3\Rightarrow1$. It rules out the uniform local theorem on the finite branch. It does not rule out a leading formula for a detector sent to infinity only.

⟨2⟩1. The caveat in Theorem 4 can also be seen at the level of (19). At a finite branch the normalized vector $\psi=u/\|u\|$ on the graph is a genuine eigenvector. The quantities $\sum_x |\psi_x|^4$ are invariant under rerooting. This follows by covariance of $\Gamma_e$ and rank one, or by translating and normalizing the unique solution with root value one. On almost every graph this sum is strictly below one by nonvanishing of all coordinates. Its essential supremum is one, as follows. In the finite branch all plane site sources lie in $\operatorname{Ran}(K-e)$ almost surely. For the root a solution is $w/(q_o-\zeta)$, and translation and countability give the rest. On any fixed finite deletion $J'$ the remaining site inverse columns also lie in $\ell^2$. To see this use the Schur formula for the deletion resolvent on the complementary block,
$$
 G^{(J')}=G_{J'^c,J'^c}-G_{J'^c,J'}G_{J',J'}^{-1}G_{J',J'^c}.
$$
Each plane site column has a norm limit by the finite inverse-square integral. The inverse of the finite middle block converges in probability to a finite matrix by eliminating the exterior of $J'$ and invoking Lemma 2. Hence along a subsequence every needed deleted column has a norm limit. The increasing squared norm of that column as height decreases gives finiteness of its inverse-square integral. This is a statement on the product law off the deletion, independent of the deleted variables.

⟨2⟩2. Delete $o$ and its four neighbours. The inverse applied to their finitely many coupling columns is now a bounded map from the four-dimensional space to the remaining sites almost surely. At fixed remaining field and fixed centred differences on the neighbours, vary their common mean $t$. Elimination in $D_e u_{o^c}=h$ gives the four neighbour coordinates $(tI-Z)^{-1}h|_{\text{neighbours}}$ with a fixed finite matrix $Z$, and the exterior coordinates are a fixed bounded map of those four. Thus $u\to\delta_o$ in norm as $t\to+\infty$, off the finitely many possible poles. The Gaussian law and equivalence in (17) give positive probability arbitrarily near unit fourth sum. The invariant multiplier is nonconstant and between zero and one. Multiplying $\Gamma_e$ by it gives a nonscalar example in (19)–(20) when the branch is finite. QED.

## 5. A consequence at every energy for the instantaneous motion

Use $V_i=\mathrm i[K,X_i]$ for the velocity in coordinate $i$ and $Q(E,\eta)=\Im G(E+i\eta)$ for the positive spectral multiplier. The velocity extends to a bounded matrix of norm at most two, with two entries of modulus one in each row. Write $\|A\|_{\mathcal T}^2=\mathcal T(A^*A)$ for uniformly bounded covariant operators. A twist $D_k$ is as in Theorem 5. When $A$ transforms with a character, the same squared norm is defined using its covariant square.

**Theorem 7.** Uniformly over $E\in\mathbb R$,
$$
 \begin{aligned}
   &\frac{\|P_{I(E,s)} V_i P_{I(E,s)}\|_{\mathcal T}^2}{2s}
                                      \longrightarrow0 &&(s\downarrow0),\\
   &\eta\,\mathcal C(E,\eta)\longrightarrow0 &&(\eta\downarrow0),\\
   &\mathcal C(E,\eta)
    :=\sum_{i=1}^2\mathcal T(V_i Q(E,\eta) V_i Q(E,\eta))
     =\eta^2\sum_x |x|_2^2\mathbb E|G(E+i\eta)_{xo}|^2 .
 \end{aligned}
 \tag{33}
$$
In particular for each $b>0$, uniformly in deterministic energy, the resolvent mass $\eta\mathbb E\sum_{|x|_2>b/\eta}|G(E+i\eta)_{xo}|^2$ tends to zero. There is also a time-domain assertion. Uniformly in $E$ and $0<s\le1$, in the joint limit $s\downarrow0$, $|u|s\to\infty$,
$$
 \frac{1}{2s}\mathbb E\sum_{|x|_2>b|u|}
                   |(U_u P_{I(E,s)})_{xo}|^2\longrightarrow0
                    \qquad(b>0).
 \tag{34}
$$
These are statements at the scale of a fixed positive speed. They give no upper bound at distance proportional to $\sqrt{|u|}$.

⟨1⟩1. Fix $s_j\to0$, $E_j\to e$ finite and abbreviate $P_j=P_{I(E_j,s_j)}$. For a deterministic finite-range covariant contraction $A$ the measures $(2s_j)^{-1}P_j A P_j\,d\mathbb P$ satisfy the doubled bound of Theorem 5, so their extracted limits $D$ satisfy (19)–(20) with $e=e'$ and trivial character. Consequently
$$
 \lim_j\frac{\|P_j A P_j\|_{\mathcal T}^2}{2s_j}
                =\int(A^* dD)_{oo}
 \tag{35}
$$
along the extracted sequence, by cycling one projection and the finite support of the tested row. Take $A=V_i/2$. In the divergent case $D=c\Gamma_e$ by Theorem 4 and the right side is zero. Indeed $\delta_x\mapsto\delta_{-x}$ preserves the hopping in this gauge and reverses the velocity. The iid field and origin are invariant in law. Passing the corresponding expectation through (16) gives zero.

⟨2⟩1. At a finite branch, $D=F uu^* d\nu_e$ with $F$ invariant and $|F|\le1$, by rank one and (21) without the divergence step. As $u$ denotes the graph solution in this calculation only, put $\psi=u/\|u\|$. For any deterministic finite-range covariant $A$,
$$
          \int (A^* dD)_{oo}=\int F\langle\psi,A^*\psi\rangle\,d\nu_e .
 \tag{36}
$$
To verify this let $f(q)=(A^*u)_o$ on the graph. The rank-one matrix covariance gives $u(S_xq)=T_x^*u(q)/u_x(q)$ since $T_x\delta_o=\delta_x$. Thus the $x$ summand on the right is $F r_x(f\circ S_x)/\|u\|^2$. Use (21) to integrate it, leaving $F f\, r_{-x}/\|u\|^2$ in the new variables. The absolute-value sums are integrable since $\sum_x r_{-x}=\|u\|^2$ and $f$ is integrable by the finite row and $\int r_x d\nu_e=n(e)$. Summation gives (36). The eigenvector expectation of $V_i$ vanishes by replacing $X_i$ by clipping at $\pm M$, commuting against the eigenvector and letting $M\to\infty$. The clipped coordinate preserves the multiplication domain and its velocity has norm at most two and converges strongly by testing finite vectors. This proves zero in (35) also at a finite branch. By compactness the conclusion is uniform over bounded energy ranges.

⟨2⟩2. The continuous density $n(E)$ is uniformly continuous. For completeness use the proof of (16) on any sequences $|E_j|\to\infty$, $s_j\downarrow0$. At each fixed positive height $r$, the resolvent entries tend to zero by dominated spectral convergence, so $Y_r(E_j)^k\to1$. The argument of Lemma 3 step 3 gives weak-star convergence of all the powers to one, first by (15) against any weak-star cluster point and then by the escaping translations in Lemma 2. Removing the regularization by the very same contour bound gives $\mathbb E\Im G_{oo}(E_j+i s_j)\to0$. Step 4 of Lemma 3 then gives $\mathcal T(P_j)/(2s_j)\to0$. This also proves $n(E)\to0$ at infinity by choosing a small height at each varying point. Since $\|P_j A P_j\|_{\mathcal T}^2\le\|A\|^2\mathcal T(P_j)$, the first assertion of (33) is uniform on the whole line.

⟨1⟩2. For the last identity of (33) clip $X_i$ as in step 1.1. Commuting through $G$ gives $[X_i^{(M)},G]=G[K,X_i^{(M)}]G$. Pass to the root column by strong convergence of the middle factor, square and take expectation. Cycling and $\eta GG^*=\eta G^*G=Q$ give the identity. To prove its uniform little-$o$ bound fix $L\ge1$ and split $Q$ into its part $Q_0$ on $I(E,L\eta)$ and the complement $Q_1$. They have norm at most $1/\eta$ and $\mathcal T(Q_1)\le2W/L$ by energy integration. The term $\eta\mathcal T(V_i Q_0 V_i Q_0)$ is at most $\eta^{-1}\|P_{I(E,L\eta)}V_i P_{I(E,L\eta)}\|_{\mathcal T}^2$ by cycling and monotonicity in each positive factor. It tends uniformly to zero at fixed $L$. The two remaining terms with factors $(Q_1,Q)$ and $(Q_0,Q_1)$ including $\eta$ are at most $8W/L$ each. Send $L\to\infty$. The stated resolvent tail follows by $|x|_2^2>b^2/\eta^2$ on the tail.

⟨1⟩3. **Individual times for a narrow packet.** Write $P_s=P_{I(E,s)}$, and $Z_s$ for the scalar multiplier $z((t-E)/s)$ of $K$ with $z=1$ on $[-1,1]$, zero for $|t|\ge1+\epsilon$, linear on the two gaps, $0<\epsilon\le1$. Then
$$
  \|P_s-Z_s\|_{\mathcal T}^2\le2W\epsilon s,\qquad
  \|[X_i,Z_s]\|_{\mathcal T}^2\le 32 W/(\epsilon^2 s).
 \tag{37}
$$
Here a coordinate commutator norm denotes the mean squared column with the corresponding coordinate weight. To justify the second bound take the difference quotient of the twist $D_k^* Z_s D_k$ in direction $i$ at zero. For $K'=D_k^* K D_k$, the difference $K'-K$ is bounded covariant of norm at most $2|k|$, since only two hopping entries per row change. On the trace Hilbert space, left spectral multiplication by $K'$ and right spectral multiplication by $K$ commute. Their joint calculus on the vector $1$ represents the difference of the two $z$ multipliers by $z((t'-E)/s)-z((t-E)/s)$. The multiplier $t'-t$ on that vector represents $K'-K$, since each diagonal unbounded term has finite second moment and is obtained by spectral truncation. Thus the squared norm of the difference is bounded by
$$
 (\epsilon s)^{-2}
 \left(\|P'_{2s}(K'-K)\|_{\mathcal T}^2+
       \|(K'-K)P_{2s}\|_{\mathcal T}^2\right)
       \le 32 W|k|^2/(\epsilon^2 s).
$$
Here $P'_{2s}$ uses $K'$ and at least one of the two energies must be within $2s$ if the difference is nonzero. Divide by $|k|^2$ and use Fatou on coordinate entries. This proves (37). The joint spectral calculus used here follows by completing bounded covariant operators in $\|\cdot\|_{\mathcal T}$, where left and right projections are commuting orthogonal projections and are strongly countably additive by dominated convergence on root columns on the left and by adjunction on the right.

⟨2⟩1. By Duhamel for the bounded hopping change under a twist, the derivative of the propagator at zero is the time integral of left and right propagation with one $V_i$ insertion, up to a scalar of modulus one. Equivalently use the clipped coordinate commutator on the domain and take its strong limit. The squared trace norm of this insertion applied on the right to $Z_s$ is bounded by
$$
  |u|^2\|P_{3s}V_i P_{3s}\|_{\mathcal T}^2
       +4s^{-2}\|V_i Z_s\|_{\mathcal T}^2
  \le |u|^2 o(s)+64 W/s .
 \tag{38}
$$
Indeed in the joint left and right spectral calculus of $K$ on $V_i$ its time multiplier has modulus at most $\min(|u|,2/|t-t'|)$. Outside the left $3s$ interval the right energy is within $2s$, so the gap is at least $s$. Both terms are uniform in $E$. Duhamel holds for negative times with the integration limits reversed.

⟨2⟩2. The squared coordinate-weighted norm of the root column of $U_u Z_s$ is at most twice the sum of (37)'s second bound and (38), by the product commutator and the unitary norm. One can first clip $X_i$ in that rule, using the bounded commutator integral and strong convergence in field mean square, and pass in the second term by (37). Sum over the coordinates, divide by $2s b^2 u^2$ and take $s\downarrow0$, $|u|s\to\infty$. The result is zero for each fixed $\epsilon$. The original packet differs by at most $\sqrt{W\epsilon}$ in the field Hilbert norm after dividing by $\sqrt{2s}$. Let $\epsilon\downarrow0$ to obtain (34). QED. No time mean enters this argument.

## 6. A diffusive-scale alternative at a single prescribed energy

The rank here is the supremum of the finite-block ranks of the **sample** matrix $J$ at one deterministic energy. It is unrelated by definition to the rank of the limiting bilinear response. At a positive imaginary energy it is almost surely a fixed integer $m\ge1$ or infinity, by shift invariance and product ergodicity.

**Theorem 8.** At every deterministic positive imaginary energy $e$ with $\operatorname{rank}J=\infty$, for every $C_*>0$,
$$
 \lim_{\eta\downarrow0}\eta\,
  \mathbb E\sum_{|x|_\infty\le C_*/\sqrt\eta}
                |G(e+i\eta)_{xo}|^2=0,\qquad
                  \lim_{\eta\downarrow0}\mathcal C(e,\eta)=+\infty .
 \tag{39}
$$
This is a fixed-energy assertion. In conjunction with (33) the column intensity at this energy is asymptotically outside every fixed multiple of $\eta^{-1/2}$ and inside every fixed positive multiple of $\eta^{-1}$. There is no assumption of uniform integrability of its spatial second moment. In particular a bounded subsequence of $\mathcal C(e,\eta)$ and a positive imaginary part at that point force **finite** rank of $J$.

⟨1⟩1. We first prove the order parameter identity, with $1/\infty=0$,
$$
 \lim_{N\to\infty}\frac1{|B_N|}
       \sum_{x\in B_N}\mathbb E\frac{|J_{xo}|^2}{J_{xx}J_{oo}}=\frac1m.
 \tag{40}
$$
Take the Gram rows $X$ of §1, and let $P_y^X=X_y^*X_y/J_{yy}$ on the closed span. These are unit-rank orthogonal projections. Write $B_N^X=|B_N|^{-1}\sum_{y\in B_N}P_y^X$. It is a positive contraction of trace one. Form
$$
                 H_N=X B_N^X X^* .
$$
Each entry is bounded by $\sqrt{J_{xx}J_{yy}}$ at $xy$. Extract weak-star limits of all the normalized entries $(H_N)_{xy}/\sqrt{J_{xx}J_{yy}}$ in the unit ball of $L^\infty(\mathbb P)$. The corresponding unnormalized limits $H$ satisfy $0\le H\le J$ by positive testing. They are covariant since translating the averaging square by any fixed vector changes $B_N^X$ in norm by at most the symmetric difference divided by $|B_N|$, using the isometric identification of Gram rows. Thus §1 gives $H=cJ$. Testing the normalized $oo$ entry against one gives $c$ as the limit of the averages in (40).

⟨2⟩1. Take any $l\le m$ finite. Construct $l$ orthonormal rows by Gram–Schmidt in a fixed enumeration, skipping null residuals. Almost surely each involves just a finite number of original normalized rows $X_x/\sqrt{J_{xx}}$, with finite measurable coefficients. The expected sum of the $l$ quadratic forms of $B_N^X$ on this frame tends to $lc$ along the subsequence. Indeed first restrict to the event that the indices and coefficients are bounded by a fixed integer. The conclusion there follows from weak-star convergence against bounded measurable functions. Outside the event each unit-row cost is at most one. Increase the cutoff by bounded convergence. Since the trace is one this gives $lc\le1$, with equality for $l=m<\infty$. This proves (40) for every subsequential limit.

⟨1⟩2. Write $Q=Q(e,\eta)$, $p_\eta(x)=\mathbb E |Q_{xo}|^2/(Q_{xx}Q_{oo})$, with the ratio taken **inside** the expectation. For clarity write $p_0$ for the same function of $J$. We claim that if $m=\infty$ then
$$
                 \frac1{|B_R|}\sum_{x\in B_R}p_\eta(x)\to0
                       \quad(R\to\infty,\ \eta\downarrow0)
 \tag{41}
$$
jointly. At fixed $x$, $p_\eta(x)\to p_0(x)$ by Lemma 2 and the bounded ratio. In the Gram realization of $Q$ average the associated unit-rank projections over $B_R$ and take the expected squared Hilbert–Schmidt norm $H_R(\eta)$ of that average. Then
$$
       H_R(\eta)=|B_R|^{-2}\sum_{x,y\in B_R}p_\eta(x-y).
$$
This uses translation of inner products with the phases cancelled. The same definition applies at zero. By (40), $H_R(0)\to0$, since it is at most $|B_R|^{-1}\sum_{x\in B_{2R}}p_0(x)$. For any fixed integer $L$, replace each projection in the $B_R$ average by the mean over its $B_L$ translates. In mean Hilbert–Schmidt norm the error is bounded by $\max_{z\in B_L}|B_R\triangle(z+B_R)|/|B_R|$, since the summands have norm one. The new average has mean squared norm at most $H_L(\eta)$ by Jensen and stationarity. Let $R\to\infty$, $\eta\downarrow0$ and then $L\to\infty$. This gives $H_R(\eta)\to0$. For integer $R\ge1$ each displacement in $B_R$ occurs at least $|B_R|$ times between pairs in $B_{2R}$. Thus the left side in (41) is at most $16 H_{2R}(\eta)$. Flooring gives the real-radius version.

⟨1⟩3. Put $R=\lfloor C_*/\sqrt\eta\rfloor$. For $M>0$ discard terms with $Q_{oo}>M$ or $Q_{xx}>M$ in the sum of $\eta\mathbb E|Q_{xo}|^2$ over $B_{4R}$. The cost is at most
$$
                 2\mathbb E[ Q_{oo}\mathbf1_{Q_{oo}>M}]
$$
by $\eta Q^2\le Q$, Hermiticity and translation with reversal of the displacement. This tends to zero as $M\to\infty$ in the height upper limit by the $L^1$ convergence of Lemma 3 at a positive imaginary point. At fixed $M$ the retained sum is at most $M^2\eta\sum_{x\in B_{4R}}p_\eta(x)$, which tends to zero by (41). In particular
$$
              \eta\mathbb E\sum_{x\in B_{4R}}|Q_{xo}|^2\to0 .
 \tag{42}
$$

⟨1⟩4. To recover the full complex inverse, split it at spectral distances $L\eta$, $L\ge1$. The outside part $G_1$ costs $\eta\mathbb E\|G_1\delta_o\|^2\le2W/L$. Inside write $G_0=Q^{1/2} D Q^{1/2}$, where $D=(K-e+i\eta)P_{I(e,L\eta)}/\eta$ has norm at most $\sqrt{1+L^2}$. With $P'=\mathbf1_{B_{2R}}$ in position,
$$
           \|P' G_0 P'\|_{\rm HS}^2
             \le (1+L^2)\|P' Q P'\|_{\rm HS}^2 .
$$
Indeed writing $U=Q^{1/2}P'$, cyclicity for finite-rank products gives the left side as $\operatorname{Tr}(UU^*D^*UU^*D)$, bounded by Hilbert–Schmidt Cauchy–Schwarz and $\|D\|^2\|UU^*\|_{\rm HS}^2$. The last squared norm is $\|P'QP'\|_{\rm HS}^2$. In expectation the left side includes at least $|B_R|$ copies of every root displacement through $R$. The right side uses at most $|B_{2R}|$ copies through $4R$, so the root sum for the near part multiplied by $\eta$ is bounded by $4(1+L^2)$ times (42). This vanishes at fixed $L$. Send $L\to\infty$ using the two-term squared inequality. This proves the first assertion of (39).

⟨1⟩5. The full mass at this height is $\mathbb E Q_{oo}\to\pi n(e)>0$. Outside the stated square, $\eta |x|_2^2>C_*^2$. Hence (33) gives $\liminf\mathcal C(e,\eta)\ge C_*^2\pi n(e)$ for every $C_*>0$. QED. The order of limits is important. Entrywise convergence alone would not have justified the joint spatial estimate in (41).

## Stopping point · incomplete

Stopped at the general work stop on 29 December 2026. §§1–6 are unrefereed arguments, with no final adversarial check. The main proposed advance is Theorem 6, which removes the choice between the two divergent branches from the local replacement and removes all branch assumptions from distinct-energy separation. Theorem 8 leaves the finite-rank positive imaginary case open. An unfinished idea was to use the asymptotic one-way alternatives of §1.3 to exclude finite rank at a *single* energy. The contradiction in step 10 uses two distinct energies and does not apply to a single one.

The full conjecture has not been proved or refuted. In particular there is no selection of the branch at actual exceptional energies, no proof of their number or the independence of their ordinary fingerprints, no sharp energy concentration, no four positive weights or common scaled profile, no rescaled error rate and no diffusive uniform integrability or moment hierarchy. The thin-set estimates control bounded thickness only. No project status changes are intended.
