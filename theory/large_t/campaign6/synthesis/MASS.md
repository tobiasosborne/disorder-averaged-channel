# Mass in the magnetic plane

Analytical working chapter, **unrefereed**. All new statements below are derived here. No recorded status changes.

## Executive summary

At flux \(2\pi/3\) and Gaussian disorder \(\lambda=1/5\) we pursue two different finite questions. One compares least-norm solutions of local equations on successive squares. The other measures transmission through one square. A loss in the first test includes the possibility that the limiting column ceases to be square summable. At a passing energy the second test rules out that possibility. The estimates below combine the tests on changing energy sets.

**New ingredient in the synthesis.** In closing a collection of ports, the flux lost by repeated returns to the closed group telescopes. This permits a capped transmission test with *both* the tolerated amplitude and the tolerated exceptional probability independent of size. The proof does not identify a row of the scattering matrix with its column.

**Open.** Neither a vanishing tail nor a nonzero continuous component at the benchmark has been deduced.

## 1. What the finite rows measure

Use the notation of the magnetic dictionary with \(K=K_\phi=K_0+\lambda V,\ K_0=-A_\phi,\ \phi=2\pi/3,\ \lambda=1/5\), iid standard Gaussian \(v_x\), and \(q_x=\lambda v_x\). Put \(W=M/\lambda=5/\sqrt{2\pi}<2\). The diagonal acts on its maximal multiplication domain, with finitely supported vectors a core by truncation. Hopping has norm at most four by the row and column sums. The same domain conclusions hold on deletions. The inner product is linear in the second slot. Write \(G(z)=(K-z)^{-1}\), \(B_n=\{|x|_\infty\le n\}\), \(m_n=(2n+1)^2\), \(dN=\mathbb E\mu_o\), and
\[
  \mathfrak m_I(f)=\mathbb E\int_I f(E,\widehat v)\,\mu_o(dE),
  \qquad d_{\rm c}(I)=\mathcal T(\mathsf P_I(1-\mathsf P_{\rm pp})).
\]
Here \(\widehat v\) omits the origin. We use **me-spectral**, REVIEW58 A1, for covariance, open strong resolvent convergence, the atomic formula for \(D_R(I)\), and
\[
 \mathfrak m_I(f)\le W\int_I\widehat{\mathbb E} f(E,\widehat v)\,dE
 \quad(f\ge0),                                                   \tag{1}
\]
by conditional spectral averaging on Borel sections and simple approximation. Simplicity is **me-moments**, REVIEW58 A3. The escape \(P_R(\infty)=D_R(\mathbb R)\) counts the entire continuous part, and \(d_{\rm c}(\mathbb R)=0\) is equivalent to almost sure pure point type and trace-norm convergence on fixed inputs by **mt-channel**, REVIEW58 A15. We use the referee list as specified in PENDING5.

Delete the origin, put \(b=(A_\phi)_{\cdot o}\) off the origin, and for \(n\ge1\) form the rectangular rows
\[
 C_n=\mathbf1_{B_n\setminus\{o\}}(K^{(o)}-E)\mathbf1_{B_{n+1}\setminus\{o\}},
 \quad z_n=\arg\min_{C_n z=b}\|z\|,\qquad
 N_n=1+\|z_n\|^2,\quad L_n=1-N_n/N_{2n}.                         \tag{2}
\]
Read the indicators as row and column restrictions. The last layer has free values and no equations. Extend vectors by zero. Write \(N_\infty=\sup N_n\).

### Theorem 1. Energy sets and the marked loss

There is a Borel set \(\mathcal C\) such that at **each fixed** real \(E\),
\[
 \widehat{\mathbb P}(N_\infty=\infty)=\mathbf1_{\mathcal C}(E)
   =\mathbb P\!\left(\int|a-E|^{-2}\mu_o(da)=\infty\right).
\]
Almost surely \(\mathsf P_{\rm pp}=\mathsf P_{\mathbb R\setminus\mathcal C}\). For every Borel \(I\),
\[
 \begin{split}
 d_{\rm c}(I)&=N(I\cap\mathcal C)=\mathfrak m_I\{N_\infty=\infty\},\\
 D_{n+1}(I)&\le\mathfrak m_I(1-N_n/N_\infty)
              \le \sum_{j\ge0}\mathfrak m_I(L_{2^jn}).
 \end{split}                                                     \tag{3}
\]
At fixed \(E\), \(E\notin\mathcal C\) iff for some \(U<\infty\), \(\limsup_n\widehat{\mathbb P}(N_n\le U)>0\). Pointwise in the exterior and energy, \(\sum_{j\ge0} L_{2^j}<\infty\) iff \(N_\infty<\infty\).

⟨1⟩1. The adjoint of \(C_n\) is injective. Otherwise its kernel vector extended by zero solves the entire homogeneous deletion by range one. At a nonzero entry of maximal first coordinate, if this coordinate is nonnegative, the row one step to its right has just one nonzero term. It cannot be the deleted row. If the maximum is negative use a leftmost entry and the row to its left. Either case contradicts the unit hopping modulus. Thus
\[
 z_n=C_n^*(C_nC_n^*)^{-1}b,\qquad N_l-N_n=\|z_l-z_n\|^2\quad(l\ge n).
\]
Indeed \(z_n\) is orthogonal to the kernel and any larger solution satisfies those earlier rows. These finite functions are continuous in their data. If the minima stay bounded the solutions converge in norm. Their limit solves \((K^{(o)}-E)z=b\) row by row, and lies in the domain by rearrangement since the hopping is bounded. Conversely any such solution bounds every minimum, so the limit is the unique least-norm solution.

⟨1⟩2. The event of existence of that solution is zero-one at each fixed \(E\).

⟨2⟩1. Fix every nonroot variable except \(q_y\). The solution space for all rows except \(y\) is empty or complex affine, in a domain independent of the one changed variable. Its affine image
\[
 z\longmapsto (z_y,[(K^{(o)}-E)z]_y-q_y z_y-b_y)
\]
is independent of \(q_y\). The missing row asks if this image intersects the line \(v=-q_y u\) in \((u,v)\). A point away from zero works for at most one real value, a line avoiding zero works except possibly in its parallel direction, and a set containing zero works for all. Thus each measurable section is null or conull. Measurability follows from the countable minima in ⟨1⟩1.

⟨2⟩2. Refreshing one variable independently leaves the indicator unchanged almost surely. Iteration over a finite list preserves product law at each step. The new indicator is independent of the original list. Thus the original indicator is independent of every cylinder, hence of itself by the monotone class principle. This proves the zero-one assertion and Borel measurability of \(\mathcal C=\{E:\lim_n\widehat{\mathbb E}(1/N_n)=0\}\). Monotonicity and continuity of probability prove the positive-probability test. The product \(\prod_{j<k}(1-L_{2^j})=N_1/N_{2^k}\) has strictly positive factors. It has a positive limit iff the sum of the losses is finite, by \(x\le-\log(1-x)\le2x\) on \([0,1/2]\) and the necessity that factors tend to one.

⟨1⟩3. At deterministic \(E\) both \(K-E\) and \(K^{(o)}-E\) have almost surely trivial kernel. For the deletion, eliminate all sites except each remaining \(x\) at \(E+i\eta,\ \eta>0\). The inverse diagonal is \(1/(q_x-\zeta_x)\) with \(\Im\zeta_x\ge\eta\) by positivity of the inverse imaginary part. Its mean imaginary part is at most \(\pi W\) by the Poisson integral. Multiplying by \(\eta\) and taking the limit gives zero mean atomic mass, and intersecting over sites proves the claim. Measurability follows by open exhaustion on the core as in REVIEW58 A1. The full operator is covered by that item directly.

⟨2⟩1. A solution of \((K-E)g=\delta_o\) must then have nonzero root value, since otherwise the exterior would lie in the deletion kernel. Dividing by the root value gives a deletion solution. Conversely if \(N_\infty<\infty\), \(u=\delta_o+z_\infty\) satisfies
\[
 (K-E)u=(q_o-\zeta)\delta_o,\qquad \zeta=E+b^*z_\infty\in\mathbb R .
\]
Reality follows by pairing the deletion equation with \(z_\infty\). The one exceptional \(q_o=\zeta\) has conditional probability zero. The full inhomogeneous equation is solvable exactly at finite inverse-square integral, by spectral inversion off \(E\) and the domain identity \(a/(a-E)=1+E/(a-E)\). This proves the full-column assertion. Its minimum squared norm is the inverse-square integral, even in the presence of a kernel, by taking the solution perpendicular to that kernel.

⟨1⟩4. Transfer to the random spectral mark using the deletion event, which is independent of \(q_o\) at fixed exterior. By Tonelli and (1), its indicator equals \(\mathbf1_{\mathbb R\setminus\mathcal C}\) at \(\mu_o\)-almost every energy almost surely. Any visible atom gives a deletion solution by normalizing its projection column at \(o\). Conversely, at a finite \(N_\infty\) the displayed equation in ⟨2⟩1 gives either a visible eigenvector or a finite inverse-square integral. The latter holds on a \(\mu_o\)-null set for each sample. Indeed cover \([-j,j]\) by at most \(2+2j/s\) intervals of length \(s\). An interval meeting the set with integral at most \(j\) has mass at most \(js^2\). Send \(s\) down to zero and exhaust \(j\). Repeat by translation and intersect over sites. The site basis then gives the claimed equality of projections, simultaneously for all Borel restrictions.

⟨1⟩5. At marked atoms \(u/\sqrt{N_\infty}\) is the normalized eigenvector up to phase by simplicity, with root weight \(1/N_\infty\). Its exterior probability beyond \(n+1\) is at most \(\|z_\infty-z_n\|^2/N_\infty\). On the continuous part charge one, interpreting finite over infinite as zero. Integrate and use \(1-\prod_j(1-L_{2^jn})\le\sum_j L_{2^jn}\) by finite products and monotone convergence. This gives (3). QED by ⟨1⟩1–5.

The classical zero-one mechanism is discussed by Aizenman and Warzel in [*Boosted Simon–Wolff Spectral Criterion and Resonant Delocalization*, Theorem 2.4 and §2.4](https://arxiv.org/pdf/1412.3681). I read the statement, zero-one proof passages and spectral dichotomy. Their theorem assumes a diagonal with trivial tail and continuous conditional single-site distributions and gives a zero-one law for Lebesgue almost every energy. This is attribution only. The affine argument here gives each deterministic energy in our product model, with the probability-one set allowed to depend on the energy.


## 2. A transmission threshold independent of size

Use \(r\ge2\) integer, \(Q_j=rj+\{0,\ldots,r-1\}^2\), \(X=Q_o\),
\[
 C=\bigcup_{2\le |j|_\infty\le4}Q_j,\qquad
 \Lambda=\bigcup_{|j|_\infty\le4}Q_j,\qquad \tau_*=1/(10r).
\]
In a finite graph with deterministic port set \(P\), let \(Y_P\) have columns \(\sqrt{\tau_*}\delta_x,\ x\in P\), and set
\[
 G_P=(K_{\rm vol}-E-iY_PY_P^*)^{-1},\qquad S=1+2iY_P^*G_PY_P .
\]
On the \(9r\) square \(\Lambda\) use open sides or the magnetic torus (three divides the period). Always include \(X,C\), with any subset of the eight remaining **whole** blocks at block radius one. For each of these 256 masks take the same physical Gaussian law. The block \(S_{XC}\) maps from \(C\) to \(X\). Define
\[
 U=\|S_{XC}\|_{\rm HS},\quad
 \mathcal H_r(E)=\max_P\mathbb E\min(6,310\sqrt U).
\]
A pass means \(\mathcal H_r(E)<10^{-5}\), with either choice of sides. In particular it suffices that
\[
     \max_P\mathbb P\{U>10^{-16}\}\le10^{-6}.                       \tag{4}
\]
Indeed \(310\cdot10^{-8}+6\cdot10^{-6}<10^{-5}\). This condition permits arbitrary responses on the exceptional samples up to the unitary bound \(r\). No inverse power of \(r\) occurs on either side.

The strategy of inserting absorbing ports comes from REPORT56 and the local OpenAI manuscript *Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder* (23 September 2026, introduction and passages on closing ports). The latter treats uniform disorder and real hopping. Neither it nor **el-test** (REVIEW56 §4 Statement 3, zero field) supplies a magnetic premise here. We derive the transfer for the iid Gaussian law. Relative to the two initial attempts the new step is the second bound in (5).

### Lemma 2. Two bounds for closing a unitary block

Write a unitary matrix on retained and closing ports as
\(\begin{pmatrix}D&L\\R'&B\end{pmatrix}\), and let \(L_1\) be a row restriction of \(L\). For any compatible deterministic \(R_1\), \(Z=(1-zB)^{-1}\), normalized circle measure \(dm(z)\),
\[
 \int\|L_1 Z R_1\|_{\rm HS}^{1/2}\,dm
 \le \min(42\|L_1\|_{\rm HS}^{1/2},1)\|R_1\|_{\rm HS}^{1/2}.          \tag{5}
\]
In the port realization, removing the closing absorption and shifting those real site energies together by \(\tau_* u\) gives the retained matrix \(D+zLZR'\) with \(z=(u+i)/(u-i)\).

⟨1⟩1. At fixed real \(E\) the undamped inverse exists almost surely by the nonzero product monomial in its determinant. A kernel vector after absorption must vanish on the ports by taking imaginary parts, contradicting undamped invertibility. Inverse subtraction gives
\[
 \Im G_P=G_P^*Y_PY_P^*G_P=G_PY_PY_P^*G_P^* .
\]
Expanding \(S^*S\) gives the identity, so \(S\) is unitary and \(\|Y_P^*G_PY_P\|\le1\). There is no transpose symmetry assumption. At each deterministic energy the integrands in \(\mathcal H_r\) are almost surely continuous there and bounded by six. Thus the finite maximum is continuous.

⟨2⟩1. For the closure, write \(Y'\) for the removed columns. The site matrix changes by \((u+i)Y'Y'^*\). The inverse update subtracts
\((u+i)G_PY'[1+(u+i)Y'^*G_PY']^{-1}Y'^*G_P\).
Insert \(Y'^*G_PY'=(B-1)/(2i)\) and the two off-diagonal blocks of \(S\) to obtain the stated formula. Only finitely many exceptional values need be omitted, since the determinant is nonzero at \(u=-i\). Likewise \(\det(1-zB)\) is nonzero at zero.

⟨1⟩2. The first estimate in (5) uses the Hilbert–Schmidt size of the return channel.

⟨2⟩1. In the disk,
\(2\Re Z-1=Z^*(1-|z|^2 B^*B)Z\ge0\).
For a nonzero vector \(a\), the real part of the analytic principal square root of \(\langle a,Za\rangle\) is at least \(|\langle a,Za\rangle|^{1/2}/\sqrt2\). Apply the harmonic mean formula on smaller circles and Fatou on the rational boundary values. The resulting integral of the modulus power is at most \(\sqrt2\|a\|\). For unit \(a,b'\), polarize with \(a+i^j b'\), \(j=0,1,2,3\), and use subadditivity after the square root to obtain
\(\int|\langle a,Z b'\rangle|^{1/2}dm\le8\).
Scaling gives the factor \(\|a\|^{1/2}\|b'\|^{1/2}\).

⟨2⟩2. For independent uniform sign vectors \(l,h\) and fixed complex matrix \(D'\), \(X'=l^*D'h\) satisfies \(\mathbb E|X'|^2=\|D'\|_{\rm HS}^2\) and \(\mathbb E|X'|^4\le9\|D'\|_{\rm HS}^4\). Indeed expansion of the fourth power of the norm of a signed sum of Hilbert vectors leaves terms with indices paired. The three pairings each cost at most the square of the sum of squared lengths by Cauchy–Schwarz. Apply first to the scalar sum conditional on \(h\), then to the column sum. Hölder gives
\[
 \mathbb E|X'|^2\le(\mathbb E|X'|^{1/2})^{4/7}
                       (\mathbb E|X'|^4)^{3/7}.
\]
Thus \(\|D'\|_{\rm HS}^{1/2}\le9^{3/4}\mathbb E|X'|^{1/2}\), including the zero case. Use \(D'=L_1ZR_1\) and the scalar bound with \(L_1^*l,R_1h\). Independence and the sign second moments give the first estimate since \(8\cdot9^{3/4}<42\).

⟨1⟩3. For the other estimate the lost norm telescopes. By column unitarity \(L_1^*L_1\le1-B^*B\), so
\[
 \sum_{j=0}^k\|L_1B^j R_1\|_{\rm HS}^2
       \le\|R_1\|_{\rm HS}^2-\|B^{k+1}R_1\|_{\rm HS}^2 .
\]
Expand \(Z\) on circles of radius less than one, apply Parseval, and use Fatou at the boundary. This bounds the integral of the squared norm by \(\|R_1\|_{\rm HS}^2\). Jensen gives the term with coefficient one, even when many singular directions return nearly without loss. QED by ⟨1⟩1–3.

### Theorem 3. A pass at one energy

Suppose \(\mathcal H_r(E)<10^{-5}\). On any large torus of period divisible by \(3r\) with at least 24 blocks on a side, write \(g=(K_{\rm tor}-E)^{-1}\), and \(d_{\rm tor}\) for the periodic maximum-norm site distance. For all sites,
\[
 \mathbb E|g_{xy}|^{1/8}\le 5r\,e^{-j/32},\qquad
 \mathbb E\sum_x e^{d_{\rm tor}(x,y)/(64r)} |g_{xy}|^{1/8}
       \le 200000r^3,                                              \tag{6}
\]
where \(j\) is the periodic maximum-norm block distance. In particular \(E\notin\mathcal C\).

⟨1⟩1. Fix any deterministic mask made of entire blocks on the large torus, containing \(X\) and a source block \(Y\) at distance at least six. Magnetic translation permits any target block to play the role of \(X\), since the period and flux make the translation phases consistent on the wraps. Denote the old transmission by \(S^{\rm old}_{XY}\). Fill every missing port in \(C\). In the resulting \(S\) write
\(U_b=\|S_{XC}\|_{\rm HS}, V_b=\|S_{CY}\|_{\rm HS}, D_b=\|S_{XY}\|_{\rm HS}\).

⟨2⟩1. Cutoff comparison uses a field \(F=G_P Y_H\) sourced at a port group \(H\), or its adjoint-resolvent version. If a real cutoff \(\chi\) changes across edges only with both endpoints in \(C\), with increments at most \(a\), then
\[
 [K_{\rm tor},\chi]F=Y_C D_1,\qquad
 \|D_1\|_{\rm HS}\le(4a/\tau_*)\|Y_C^*F\|_{\rm HS}.
\]
Indeed the intervening matrix on \(C\) has absolute row and column sums at most \(4a/\tau_*\). A correction by the inverse in any system agreeing on the retained region and changing edges costs at most \(\|D_1\|_{\rm HS}\) in absorbed output by Lemma 2. For fields and outputs at disjoint ports the factor two from \(S-1\) occurs on both sides.

⟨2⟩2. Let \(\varrho\) be site distance to \(X\), so \(C=\{r<\varrho\le4r\}\). Apply a cutoff one through \(2r\) and zero from \(3r\), linear in between, to fields from \(Y\). It kills the original source. Measuring the correction at \(X\) uses only \(Y_X^*G_PY_C\), with operator norm at most \(\min(1,U_b)/2\) by block unitarity. Hence
\[
 D_b/2\le(\min(1,U_b)/2)\,(4/(r\tau_*))(V_b/2),\quad
 D_b\le20\min(1,U_b)V_b .
\]

⟨1⟩2. Close just the newly inserted ports. For Haar \(z\), ignoring the null set of poles, Lemma 2 and the last bound give
\[
 \int\|S^{\rm closed}_{XY}\|_{\rm HS}^{1/2} dm
 \le\big(\sqrt{20}\min(1,\sqrt{U_b})+\min(42\sqrt{U_b},1)\big)\sqrt{V_b}
 \le\min(6,47\sqrt{U_b})\sqrt{V_b}.                                 \tag{7}
\]
The input to the closing group is a row restriction of \(S_{CY}\), and its output to \(X\) a column restriction of \(S_{XC}\). If no ports are new the direct estimate suffices.

⟨2⟩1. The circle average shifts the newly closed real energies by a common \(v'=\tau_* u\) of density \(\tau_*/[\pi(\tau_*^2+(v')^2)]\), by the fractional linear parametrization in Lemma 2. For \(k'\le81r^2\) shifted variables the ratio of the translated Gaussian density to the original at the output point is
\(\exp((v'\sum q_j-k'(v')^2/2)/\lambda^2)\).
On the half interval from zero to \(\pm\lambda/(9r)\) with sign making the linear term nonnegative, the ratio is at least \(e^{-1/2}\). The interval has Cauchy mass at least \(\lambda/(18\pi r\tau_*)\) since its length is at most \(\tau_*\). The product exceeds \(1/50\). Thus the expectation of the old half-power is bounded by 50 times the expectation of (7), with the original field used on its right. This is domination of nonnegative integrals, not a change of disorder law in the claim.

⟨1⟩3. Separate the two orientations by fresh fields.

⟨2⟩1. In the test square keep the field through \(\varrho\le3r\), with independent copies farther out. Use the same mask there, and the passing boundary convention. Let \(U_{\rm loc}\) be its \(XC\) norm. Cut its **adjoint** field from \(X\) as in ⟨1⟩1, step ⟨2⟩2. Correct in the filled torus. Since the adjoint output at \(C\) has norm \(U_{\rm loc}/2\) and the cutoff vanishes before either boundary convention matters,
\(U_b\le (1+4/(r\tau_*))U_{\rm loc}=41 U_{\rm loc}\).

⟨2⟩2. On another filled torus keep the field at \(\varrho>3r\) and take independent copies of the rest, independent also of the first copies. Call its \(CY\) norm \(V_{\rm ext}\). Cut the forward field from \(Y\) to zero through \(3r+1\), one from \(4r\), linearly between. Since \(r\ge2\), the slope is at most \(2/r\). Every changing edge has both ends in the shared region in \(C\). Correcting in the original torus gives \(V_b\le81 V_{\rm ext}\).

⟨2⟩3. Now \(U_{\rm loc},V_{\rm ext}\) are independent and \(V_{\rm ext}\) has the law of \(V_b\). Since \(47\sqrt{41}<310\), (7) gives
\[
 \mathbb E\|S^{\rm old}_{XY}\|_{\rm HS}^{1/2}
 \le 450\,\mathcal H_r(E)\,\mathbb E\sqrt{V_b}.
\]

⟨1⟩4. Let \(F_j\) be the largest expected half-power over whole-block masks and included pairs of blocks at distance at least \(j\), zero for an empty family. Unitarity gives \(F_j\le\sqrt r\). For \(j\ge6\), split the \(CY\) norm over the 72 blocks in \(C\) by subadditivity after taking the half-power. The resulting terms have separation at least \(j-4\), with admissible masks. Thus \(F_j\le72\cdot450\cdot10^{-5} F_{j-4}\le F_{j-4}/2\). Iteration yields \(F_j\le\sqrt r\,e^{-(j-5)/8}\) since \(\log2>1/2\).

⟨1⟩5. Recover the undamped entries. Compress \(g\) to \(P=X\cup Y\), or just \(X\) at block distance zero, calling the compression \(g_P\).

⟨2⟩1. Eliminate the other sites. Conditional on them and the centred differences on \(P\), \(g_P^{-1}\) is Hermitian plus a common real Gaussian shift of density at most \(\sqrt{|P|} W\). All required finite inverses exist almost surely by the determinant monomial. Union over eigenvalues and layer integration give
\[
 \mathbb P(\|g_P\|>t)\le\min(1,2 |P|^{3/2} W/t)\le\min(1,12r^3/t),
 \quad\mathbb E\|g_P\|^{1/2}\le2\sqrt{12r^3}<7r^{3/2}.
\]

⟨2⟩2. With just these ports \(S=2(1-i\tau_*g_P)^{-1}-1\) by the inverse update. For two distinct blocks let \(P_X\) project to the first group. Commuting gives
\[
 [P_X,g_P]=(1-i\tau_*g_P)[P_X,S](1-i\tau_*g_P)/(2i\tau_*).
\]
The two off-diagonal Hilbert–Schmidt norms of this **two-group** \(S\) agree by subtracting \(\|S_{XX}\|_{\rm HS}^2\) from its full row and column squared norms. The analogous equality for \(g_P\) follows from Hermiticity. Thus \(|g_{xy}|\le(5r)(1+\|g_P\|)^2\|S_{XY}\|_{\rm HS}\). Raise to \(1/8\) and apply Cauchy–Schwarz and Jensen, giving
\[
 \mathbb E|g_{xy}|^{1/8}
 \le (5r)^{1/8}(8r^{3/2})^{1/2}
          (\sqrt r\,e^{-(j-5)/8})^{1/4}
 \le5r\,e^{-j/32}.
\]
For \(j=0\) use ⟨2⟩1 and Jensen. Since \(d_{\rm tor}(x,y)\le r(j+1)\), at most \(8j\) blocks occur at distance \(j>0\), and \(1/(1-e^{-1/64})\le65\), summation costs at most \(5r^3 e^{1/64}(1+8\cdot65^2)\le200000r^3\).

⟨1⟩6. Couple such tori of increasing period to the plane on centred fundamental squares, extending the columns by zero. By Fatou the liminf of the weighted sums in (6) is almost surely finite. Along a subsequence realizing it, the column norms are bounded since \(\|g\delta_o\|^{1/8}\le\sum_x|g_{xo}|^{1/8}\). A weakly convergent subsequence solves each eventual local equation in the plane, and the equation places its limit in the multiplication domain. The full inhomogeneous equation is thus solvable almost surely at \(E\), so \(E\notin\mathcal C\) by Theorem 1. This uses no convergence of real torus inverses. QED by ⟨1⟩1–6.


## 3. From transmission to summable free losses

Here is the link between the two methods. A passing square gives a *dual* approximate solution as well as a bounded column. The dual solution controls the sum of all future losses with no conditioning by a spectral mark.

### Lemma 4. The neighbour shift

For every finite open square centred at the origin containing its four neighbours, and for every magnetic torus used in (6), the following holds at each deterministic energy off a null event. Eliminating the origin gives
\[
 1/g_{oo}=q_o-\zeta,\quad
 \zeta=E+b^*(K^{(o)}_{\rm vol}-E)^{-1}b,\qquad
 \mathbb P(|\zeta-E|>t\mid\text{outside and neighbour differences})
      \le\min(1,16W/t) .                                           \tag{8}
\]
Here the conditioning leaves the common neighbour mean free. In particular \(\mathbb E|g_{oo}|^{-1/2}\le20\) for \(|E|\le4\). On the plane, for Borel \(I\subset[-b_1,b_1]\), \(b_1>0\),
\[
  \tfrac12 W e^{-(b_1+32W)^2/(2\lambda^2)} |I|
      \le N(I)\le W|I|.                                           \tag{9}
\]
Thus full mass is equivalent to \(|\mathcal C|=0\). At every deterministic energy the expected full inverse-square integral is infinite.

⟨1⟩1. All required finite principal inverses exist almost surely by the product monomial. The neighbour site energies have arithmetic mean \(a\) independent of their centred differences, a Gaussian of variance \(\lambda^2/4\) and density at most \(2W\). Eliminate all sites except these four in the deletion. The remaining matrix is Hermitian plus \(a\) times identity. Thus \(\zeta-E=\sum_{i=1}^k c_i/(a-t_i)\) after diagonalization, with distinct real poles, \(c_i>0,\ \sum_i c_i=\|b\|^2=4,\ k\le4\). This is a quadratic form, so the residues are positive despite the phases.

⟨1⟩2. The set where this sum exceeds \(t>0\) has length \(4/t\). Indeed, to the right of each ordered pole up to the next pole or infinity the sum decreases from positive infinity to negative infinity or zero. The superlevel length there is the root of the equation at height \(t\) minus the pole. Clearing denominators, the sum of all these roots is \(\sum_i t_i+4/t\) from the coefficient below the leading degree. There is no positive part left of the first pole. Reflection and negation give the same length below \(-t\). This proves (8). Integrating the tail gives \(\mathbb E|\zeta-E|^{1/2}\le2\sqrt{16W}\). Add \(\sqrt{|E|}+\mathbb E\sqrt{|q_o|}\le3\) for the asserted negative moment.

⟨1⟩3. On a finite square the average over \(q_o\) of the root measure has density \(f(E)=W e^{-\zeta(E)^2/(2\lambda^2)}\) almost everywhere. At positive height the Schur expression gives a Poisson convolution of the Gaussian density evaluated at \(\Re\zeta\) with width \(\Im\zeta\ge\eta\). It is bounded by \(W\) and tends to \(f\) except at finitely many deletion poles. Test against a continuous compactly supported function. The Poisson kernels recover the averaged measure by their unit mass, vanishing tails and uniform continuity of the test, while dominated convergence on the test support gives the density.

⟨2⟩1. By (8) the event \(|\zeta-E|\le32W\) has probability at least half. Thus the finite averaged density is at least \(\tfrac12 W e^{-(|E|+32W)^2/(2\lambda^2)}\). Integrate against nonnegative continuous compact tests, use open convergence and regularity to get measure domination on the plane. The upper bound follows from (1). Equation (3) and exhaustion give the equivalence, and integrating \(|a-E|^{-2}\) against \(dN(a)\) by Tonelli gives infinity by (9) on a neighbourhood. QED by ⟨1⟩1–3.

### Theorem 5. A passing square pays for all later doublings

For every \(|E|\le4\) passing at side \(r\), every integer \(n\ge1\),
\[
 \begin{split}
 \widehat{\mathbb E}(1-N_n/N_\infty)&\le10^7r^3 e^{-n/(768r)},\\
 \widehat{\mathbb E}\sum_{j\ge0} L_{2^j}
       &\le 64\log(10^7r^3).
 \end{split}                                                     \tag{10}
\]
These estimates hold at the deterministic energy itself. They use no change of law of the exterior and no uniform bound on the number of nearby levels.

⟨1⟩1. First fix \(l>n\) and embed \(B_{l+1}\) strictly in a large torus as in (6). In that finite Hilbert space put
\[
 h'=g\delta_o,\quad v'=g^2\delta_o,\quad a'=g_{oo},\quad
 c'=v'(o)/a',\qquad w'=v'-c'h' .
\]
Then \(a'\ne0\) almost surely by (8), \(w'(o)=0\), and \((K_{\rm tor}-E)w'=h'-c'\delta_o\). Let \(V_n\) be the span of \(\delta_o\) and the columns \((K_{\rm tor}-E)\delta_x\) at \(0<|x|_\infty\le n\). Its orthogonal direct sum description is \(\mathbb C\delta_o\oplus\operatorname{ran}C_n^*\) after deleting the root in the second summand. The exterior of \(h'/a'\) solves the deletion equations through \(l\), since the full inverse has source \(\delta_o\). Therefore its full projection to \(V_n\) is \(\delta_o+z_n\), and
\[
  1-N_n/N_l\le \operatorname{dist}(h',V_n)^2/\|h'\|^2,\qquad
  N_l\le\|h'\|^2/|a'|^2.                                          \tag{11}
\]

⟨1⟩2. With \(\chi=\mathbf1_{B_n}\), the vector \(c'\delta_o+(K_{\rm tor}-E)\chi w'\) belongs to \(V_n\) because \(w'(o)=0\). Subtracting it leaves \((1-\chi)h'-[K_{\rm tor},\chi]w'\). Only columns of radius at least \(n\) occur in this commutator of norm at most four. Define
\[
 H_1=\sum_x e^{d_{\rm tor}(x,o)/(16r)}|h'(x)|,\quad
 H_2=\sum_x e^{d_{\rm tor}(x,o)/(16r)}|v'(x)|,\quad A'=1/|a'|.
\]
Using \(\|h'\|\ge|a'|\) and \(|c'|\le H_2 A'\) gives
\[
 \operatorname{dist}(h',V_n)/\|h'\|
    \le 9e^{-n/(16r)}(1+H_1)(1+H_2)(1+A')^2.                      \tag{12}
\]
The root subtraction avoids using the forbidden source row in the dual trial.

⟨1⟩3. We detail the uniform moments. By (6), \(\mathbb E|g_{xy}|^{1/8}\le6r e^{-d_{\rm tor}(x,y)/(32r)}\). The sum of \(e^{-d_{\rm tor}(x,y)/(128r)}\) in \(x\) is at most \(1+8(129r)^2\le140000r^2\) by counting the sites at each distance and \(1/(1-e^{-x})\le1+1/x\). Hence
\[
 \mathbb E H_1^{1/16}\le4\cdot10^5r^{5/2},\qquad
 \mathbb E H_2^{1/16}\le2\cdot10^{11}r^5 .
\]
Indeed use subadditivity and Jensen for \(H_1\). For \(H_2\) expand \(v'(x)=\sum_y g_{xy}g_{yo}\), use subadditivity and Cauchy–Schwarz on the two powers. Each factor costs \(\sqrt{6r}\) and leaves exponent at least \(1/(64r)-1/(256r)\ge1/(128r)\) after distributing the weight by the triangle inequality. The two sums cost at most \(6r(140000r^2)^2\).

⟨2⟩1. Bound the ratio in (11) by the \(1/48\) power of the right side of (12) since the unsquared ratio is at most one. Apply Hölder with three equal exponents and use \(\mathbb E(1+A')^{1/8}\le21\) by (8) and Jensen. The constant is at most
\[
 9^{1/48}\big[(4\cdot10^5+1)(2\cdot10^{11}+1)21\big]^{1/3}r^{5/2}
 \le10^7r^3 .
\]
Also \(\widehat{\mathbb E}N_l^{1/64}\le\mathbb E(H_1 A')^{1/32}\le10^7r^3\) by Cauchy–Schwarz. The left sides concern only the original finite rows and have the same distribution in every sufficiently large torus.

⟨1⟩4. Increase \(l\) by monotone convergence in both estimates. The first proves the first line of (10). Pointwise \(\sum_{j\ge0} L_{2^j}\le\log(N_\infty/N_1)\le\log N_\infty\) by finite products and \(-\log(1-x)\ge x\). Jensen applied to \(N_\infty^{1/64}\) proves the second. QED by ⟨1⟩1–4.


## 4. Exterior localization with a shared site budget

The first attempt A1 used a length-three comparison with equal quarters of a low site's budget, reaching \(3.32\). A2 used uniform clipping at the endpoint \(1+\sqrt3+.61>3.34\), with a simpler one-site input. A1's mechanism reaches farther into the bands and gives a smaller column bound. Here we retain the unused quarters by dividing only among actual high neighbours. We also use one-sided overflow. We combine the longer A2 trial column with A1's deletion of collisions in place of fixed-density packing.

### Theorem 6. A smaller uncertified energy region

Set \(s=2/3,\ w=.002,\ b_*=3.285,\ \gamma=(1+\sqrt3)/2\),
\[
 I_*=\{|E|\ge b_*\}\cup\{||E|-\gamma|\le.003\},\qquad
 J=\overline{\mathbb R\setminus I_*}.
\]
For every \(\eta\ne0\) and site \(y\),
\[
 \sum_x e^{w|x-y|_1}\mathbb E|G_{xy}(E+i\eta)|^s
 \le\begin{cases}
  400 & |E|\ge3.32,\\
  5000 & |E|\ge b_* \text{ otherwise},\\
  100000 & ||E|-\gamma|\le.003 .
 \end{cases}                                                     \tag{13}
\]
In particular \(\mathcal C\subset I_*^c\). This uses the clean data, internal gaps and the tilted tail list of **me-certificate**, REVIEW58 A4. Its computer-assisted qualification applies, including the referee's reliance on the author's integer programs for the tail list. We do not use its overflow constant.

⟨1⟩1. By checkerboard conjugation and negation, reversing the Gaussian field exchanges \(E+i\eta\) and \(-E-i\eta\) without changing entry moduli in law. Take \(E\ge b_*\). Put \(D=1+\sqrt3=\|K_0\|\), \(p(u)=u^3-6u\). In the dictionary gauge,
\[
 p(K_0)=-\sum_{d=\pm e_1,\pm e_2} S_{3d}
\]
with ordinary translations. Straight triples have product \(-1\) since \(3\phi\in2\pi\mathbb Z\). Two steps in a direction and one perpendicular cancel by \(1+e^{i\phi}+e^{2i\phi}=0\). To a nearest neighbour the three collinear paths, four other immediate backtracks and two detours give coefficient \(3+4+2\cos\phi=6\) times the one-step entry. This exhausts the cube. Write \(x\sim_3 j\) for the corresponding length-three edges. Then
\[
 \tfrac34(D-K_0)\ge a_0(4-p(K_0)),\quad a_0=.045,\qquad
 \langle h,(4-p(K_0))h\rangle=\sum_{\{x,j\}:x\sim_3 j}|h_x+h_j|^2
\]
by \(p(D)=4,\ p'(u)\le3D^2-6<50/3\) on the spectral interval and the edge expansion.

⟨1⟩2. Call \(j\) high if \(q_j>c_0=.5\). Define
\[
 \begin{split}
 u_x&=(c_0-q_x)_+,\quad
 k_{x,j}=1+\#\{y\sim_3 x:y\ne j,\ q_y>c_0\},\\
 r_j&=\sum_{x\sim_3 j}\frac{a_0u_x}{k_{x,j}a_0+u_x},\qquad
 V_c(j)=\min(q_j,c_0+r_j),\qquad D'_j=q_j-V_c(j).
 \end{split}
\]
Thus \(r_j\) is independent of \(q_j\), including on draws where \(j\) is low. This exclusion of \(j\) in the count matters in the overflow calculation.

⟨2⟩1. On a low-to-high edge \(x,j\) the count \(k_{x,j}\) equals the actual number of high neighbours of \(x\). Completing the square gives
\[
 a_0|h_x+h_j|^2+(u_x/k_{x,j})|h_x|^2
 \ge \frac{a_0u_x}{k_{x,j}a_0+u_x}|h_j|^2 .
\]
Thus the low budget is used at most once in total. High \(x\)'s contribute zero to \(r_j\). As \(V_c(j)-c_0\le r_j\) on high sites and equals \(-u_j\) on low sites, summation gives
\[
 E-K_0-V_c\ge (E-D-c_0)I+\tfrac14(D-K_0).                           \tag{14}
\]
Finitely supported truncation extends the form inequality to the multiplication domain of \(V_c\), which contains that of \(K\) since \(|V_c|\le|q|\). The clipped operator is self-adjoint on its own domain by bounded perturbation. Thus \(G_c=(K_0+V_c-E-i\eta)^{-1}\) satisfies \(G=G_c-G_cD'G\) on columns, and \(D'G\delta_y\in\ell^2\).

⟨1⟩3. We give deterministic estimates for the comparison inverse. Use the first row below for \(E\ge b_*\), the second for \(E\ge3.32\).
\[
 \begin{array}{c|c|c|c|c|c}
 k&g_0&u& d_0 & h_0 & K_c\\\hline
 .15&.022&2.82&5.54&13.7&210\\
 .17&.046&2.91&5&12.1&135
 \end{array}
\]

⟨2⟩1. For integer \(l\ge1\) fold \(|x-j|_1\) by taking its distance \(d(x)\) to \(2l\mathbb Z\). Conjugate \(E+i\eta-K_0-V_c\) by \(e^{kd}\) on the left and its inverse on the right, bounded invertible diagonal operators preserving the domain. Each hopping edge has increment \(\pm1\), so the real part of the conjugated hopping is \(\cosh(k)K_0\), independently of phase. By (14) the real part of the whole operator dominates \(C_0=g_0 I+(D-K_0)/4\). Indeed \(D<2.7321\) and \(\cosh k<1.01128,1.01449\), respectively, by summing to degree four and bounding the rest by twice the degree-six term. Substitution gives \(E-c_0-D\cosh k>g_0\).

⟨2⟩2. Since \(D<u\le D+4g_0\), the diagonal of \(C_0^{-1}\) is bounded by four times that of
\[
 (u-K_0)^{-1}=(u^2+uK_0+K_0^2-6)(p(u)-p(K_0))^{-1}.
\]
The second factor preserves each translate of \(3\mathbb Z^2\), on which the compression of the first factor is \((u^2-2)I\) by the four returns. The geometric series of the second factor has vanishing odd diagonal terms by bipartiteness, and the diagonal of \(p(K_0)^{2m}\) is at most \(4\cdot4^{2m-2}\) for \(m\ge1\) by the squared column norm four and operator norm at most four. Hence
\[
 \langle j,C_0^{-1}j\rangle\le\frac{4(u^2-2)}{p(u)}
                   \left(1+\frac4{p(u)^2-16}\right)<d_0
\]
by rational substitution in both rows.

⟨2⟩3. With \(h=-e^{kd}G_c\delta_j\), the conjugated equation has right side \(\delta_j\). Then
\(\langle h,C_0 h\rangle\le\Re\langle h,\delta_j\rangle
\le\langle h,C_0 h\rangle^{1/2}d_0^{1/2}\).
Thus \(\|h\|^2\le d_0/g_0\). Remove the fold by Fatou and use Hölder with exponents \(3,3/2\) to obtain
\[
 \sum_x e^{w|x-j|_1}|G_c(x,j)|^s
 \le(d_0/g_0)^{1/3}\left(\frac{e^{k-w/s}+1}{e^{k-w/s}-1}\right)^{4/3}
 <(d_0 h_0^4/g_0)^{1/3}<K_c .                                    \tag{15}
\]
The ratio bound follows by the positive exponential series through degree three.

⟨1⟩4. We need an overflow estimate for **one** Gaussian tail. With \(A_0=5c_0=5/2,\ A'\ge A_0,\ z'\in\mathbb C\), it is
\[
 \frac{\mathbb E (v-A')_+^s |v-z'|^{-s}}{\mathbb E |v-z'|^{-s}}
 \le M e^{-(A')^2/2}(A')^{-1/3}
 \left[2.56+\frac{s(3.32+1.28)}{(A')^2}+\frac1{(A')^{2s}}\right].    \tag{16}
\]

⟨2⟩1. Jensen bounds the denominator from below by \((1+|z'|^2)^{-s/2}\). For \(v=A'+x/A',\ x>0\), bound \(\sqrt{1+|z'|^2}\le |v-z'|+\sqrt{1+v^2}\). The density times Jacobian is at most \(M e^{-(A')^2/2-x}/A'\). Subadditivity after raising to \(s\) and \(\int x^se^{-x}dx\le1\) on the positive half-line by Jensen give the last term of the bracket from the nonsingular part, using \(1+s-1/3=2s\).

⟨2⟩2. For the other term use \(\sqrt{1+v^2}\le A'+(x+1/2)/A'\), \((1+t)^s\le1+st\) for \(t\ge0\), and \(|v-z'|=|x-A'(z'-A')|/A'\). The measures with densities \(x^je^{-x}\) on \(x>0\) for \(j=s,1+s\) have masses \(m_j\le1,1+s\) respectively by Jensen and integration by parts. Their densities are at most \(D_j=(j/e)^j\). Integrating \(\min(m_j,2D_j a)\,s a^{-1-s}da\) over \(a>0\) bounds the integral of \(|x-b'|^{-s}\) for every complex \(b'\) by \((2D_j)^s m_j^{1-s}/(1-s)\). The latter is below \(2.56,3.32\), respectively, by \(e>2.718\) and raising to the ninth power. This proves (16).

⟨2⟩3. Conditional on the exterior of \(j\), \(G_{jy}\) has constant numerator over \(\lambda v_j-\zeta_j\) by Schur elimination, so a zero numerator causes no problem. Apply (16) with \(A'=A_0+5r_j\), using \(D'_j=(q_j-c_0-r_j)_+\). After multiplication by \(\lambda^s\) the right side is at most \(.0149 e^{-5A_0 r_j}\). Indeed \(\lambda^s<.342,\ M<.399,\ A_0^{-1/3}<.737,\ A_0^{-2s}<.295,\ e^{-A_0^2/2}<.044\), the last by summing the positive exponential through degree fifteen. Thus
\[
 \mathbb E|D'_jG_{jy}|^s\le .0149\,\mathbb E[e^{-5A_0r_j}|G_{jy}|^s].
\]

⟨1⟩5. Tilt by \(|G_{jy}|^s\) divided by its mean when positive, which is finite at fixed nonzero height. Schur elimination at any site gives the resolvent entry as a constant plus an inverse affine function with constant numerator. Its conditional tilted law is therefore proportional to \(e^{-v^2/2}|c_1v+c_2|^s/|v-z'|^s\). An identically zero numerator has zero tilted probability. By REVIEW58 A4 take \(p_3=100\) and the upper percentages for \(|v|>i/8,\ i=4,\dots,20\),
\[
 (p_i)=(93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17).
\]

⟨2⟩1. The four counts \(k_{x,j}\) depend only on sites outside the four neighbours \(x\sim_3 j\), since that graph has no triangles. For fixed count \(k\), lower bound \(u_x\) by \((.5-.2|v_x|)_+\). The resulting exponential factor is nondecreasing in \(|v_x|\). Round up to cut points \(i/8\), using one above \(20/8\). The conditional expectation of the factor is bounded by
\[
 \beta_k=\frac{p_{20}}{100}+
 \sum_{i=4}^{20}\frac{p_{i-1}-p_i}{100}
       \left(\sum_{m=0}^5\frac{t_{k,i}^{\,m}}{m!}\right)^{-1},
 \qquad t_{k,i}=\frac{5A_0a_0(.5-i/40)}{k a_0+.5-i/40}.
\]
Indeed the dominating step distribution has these tail probabilities, and the truncated positive exponential is a lower bound. For a short rational check substitute \(t_{k,i}=45(20-i)/[16(9k+5(20-i))]\), giving \(1000\beta_k<723,761,788,809\) in order. Removing the four factors by successive conditioning bounds the tilted expectation by that of \(\prod_{x\sim_3 j}\beta_{k_{x,j}}\).

⟨2⟩2. The remaining counts can share sites. Hölder with four equal exponents costs at most the maximum of the four expectations of \(\beta_{k_{x,j}}^4\). For each count the three high indicators have conditional probabilities at most \(p_{20}/100=.17\) even given *all* other sites. For an increasing function of them, integrate the last variable first and bound it by an independent Bernoulli of that parameter, retaining monotonicity in the others. Iterate. With \((b_1,b_2,b_3,b_4)=(.723,.761,.788,.809)\), an increasing majorant, this gives
\[
 \mathbb E_{\rm tilt} e^{-5A_0r_j}
 \le\sum_{h=0}^3{3\choose h}.17^h .83^{3-h} b_{1+h}^4<.304.
\]
There is no independence assumption under the tilt. Consequently
\(\mathbb E|D'_jG_{jy}|^s\le .0149\cdot.304\,\mathbb E|G_{jy}|^s\).

⟨1⟩6. Absorb the remainder.

⟨2⟩1. At each \(\eta\ne0\) the unweighted full column has a finite deterministic upper bound for its sum of \(s\)-powers. Fold as in ⟨1⟩3 with exponent \(k'=\log(1+|\eta|/8)\). The hopping changes in norm by at most \(4(e^{k'}-1)=|\eta|/2\) by row and column sums. Thus the new inverse has norm at most \(2/|\eta|\) by the Neumann series. Fatou and Hölder as in (15) at zero final weight prove the assertion.

⟨2⟩2. In \(G=G_c-G_cD'G\) the intermediate entry sum converges absolutely by Cauchy–Schwarz. Raise to power \(s\) by subadditivity, use weights \(e^{w\min(|x-y|_1,l)}\) and sum. The truncated distance through \(j\) costs at most \(|x-j|_1+\min(|j-y|_1,l)\). Use (15) **before** averaging the remaining product. Tonelli and ⟨1⟩5 give for the finite truncated expectation
\[
 Z_l\le K_c+K_c\cdot.0149\cdot.304\, Z_l.
\]
The resulting bound is below \(5000,400\) in the two rows respectively. Monotone convergence removes \(l\). Internal gaps use REVIEW58 A4 directly. Finally \(\|G\delta_y\|^s\le\sum_x|G_{xy}|^s\), so monotone convergence in the inverse-square spectral integral as \(\eta\downarrow0\) proves finiteness almost surely at each such \(E\). Apply Theorem 1. QED by ⟨1⟩1–6.


### Corollary 7. A larger certified atomic mass

Write \(Q(t)=\int_t^\infty M e^{-v^2/2}\,dv\), and set
\[
 q_*=2[Q(8.5)-112e^{-49}],\qquad
 C_*=(20 M\lambda^{-1/3}\cdot100000+1)(1+8/w)^2.
\]
Then
\[
 \begin{split}
 N(I_*)&\ge q_*>e^{-39},\qquad d_{\rm c}(\mathbb R)\le1-q_*,\\
 P_R(\infty)&\le D_R(J)+C_*e^{-(R+1)/2000}
              \le1-q_*+C_*e^{-(R+1)/2000}.                         \tag{17}
 \end{split}
\]
In particular \(\Pi_{oo}\ge q_*/(2m_{R_q})\) at \(R_q=\lceil2000\log(2C_*/q_*)\rceil\). The previous **mw-weight**, REVIEW58 A17, subtraction was \(Q(5(2+\sqrt3))<e^{-170}\) by Gaussian Chernoff. The two initial attempts gave \(2[Q(8.86)-60e^{-54}]\) and \(Q(9)/16\). The present ceiling still permits almost all the spectral mass to be continuous.

⟨1⟩1. On a centre \(j\) use the magnetic translates of
\[
 \psi=[1+aK_0+c(K_0^2-4)+f p(K_0)]\delta_o,
 \qquad a=2/5,\quad c=1/8,\quad f=1/26.
\]
The four vectors before their scalar factors have disjoint supports at Manhattan radii \(0,1,2,3\) and entries there of modulus one, on \(1,4,8,4\) sites respectively. For radius two the four returns cancel, the axial entries have one path and the two corner paths have resultant modulus \(|1+e^{i\phi}|=1\). For radius three use Theorem 6 step ⟨1⟩1.

⟨2⟩1. Only successive radii couple. Applying \(K_0\) to \(K_0\delta_o\) gives the second-radius vector plus \(4\delta_o\), and applying it to \((K_0^2-4)\delta_o\) gives the third-radius vector plus \(2K_0\delta_o\). Hence
\[
 U_2=\|\psi\|^2=1+4a^2+8c^2+4f^2,\quad U_4=\sum_x|\psi_x|^4=1+4a^4+8c^4+4f^4,
 \quad U_K=\langle\psi,K_0\psi\rangle=8a+16ac+8cf .
\]
The random part of the quadratic form is centred Gaussian of variance \(\lambda^2 U_4\). Success means a quotient above \(b_*\), of probability \(Q(t_*)\), where
\[
 t_*=\frac{5(b_*U_2-U_K)}{\sqrt{U_4}}
    =\frac{12026049}{1352000\sqrt{U_4}}\in(8.4,8.5)
\]
by squaring. For the other tail reverse the odd terms, negate the quotient and use Gaussian symmetry.

⟨1⟩2. In a large open square consider all centres with their radius-three balls inside it, separately for each sign. The correlation between the standardized random parts at two different centres is at most \(.43\). In the scalar product of the two squared-modulus profiles, the central contributions cost at most \(2a^2\), the off-centre parts at most \(U_4-1\) by Cauchy–Schwarz. Their sum is below \(.43\) and the denominator is \(U_4\ge1\). Two successes require the sum of the standardized normals, of variance at most \(2(1+.43)\), to exceed \(2t_*\). Gaussian Chernoff bounds the joint probability by \(e^{-8.4^2/1.43}<e^{-49}\).

⟨2⟩1. Keep each success with no other success within Manhattan distance seven. At most \(\sum_{k=1}^7 4k=112\) competitors occur. The retention probability is at least \(Q(8.5)-112e^{-49}\), without any independence of successes. Retained supports are disjoint and joined by no hopping edge. Every nonzero vector in their span therefore has signed Rayleigh quotient above \(b_*\), so the dimension lower bounds the corresponding eigenvalue count by min-max. Take expectations by linearity and add the two sign estimates.

⟨2⟩2. Normalized expected counts converge to the plane site measure on the two tails. Indeed, for any sequence of sites tending in distance from the open boundary to infinity, recenter the boxes and correct phases by magnetic translation. Couple to the same plane field. The operators extended by exterior diagonal agree eventually on every core vector, giving strong resolvent convergence on the dense image of the core under \(K-i\) and then everywhere by the uniform resolvent bound as in **me-spectral**, REVIEW58 A1. Site measures converge weakly since they are probabilities and converge on continuous compact tests. The endpoints have zero site mass almost surely by (1). Bounded convergence now gives convergence in expectation along every such sequence, hence uniformly as boundary distance increases by the sequential criterion. Discarding any fixed boundary layer has vanishing normalized cost. The proportion of eligible centres also tends to one. This proves \(N(I_*)\ge q_*\).

⟨2⟩3. Integration by parts gives \(Q(t)\ge M e^{-t^2/2} t/(1+t^2)\) for \(t>0\) by bounding the remainder by \(Q(t)/t^2\). At \(t=8.5\), \(.398\,t\sum_{k=0}^6(39-t^2/2)^k/k!>.7(1+t^2)\) and \(112 e^{-10}<.01\) by \(e>2.7\). Hence \(q_*>e^{-39}\).

⟨1⟩3. On \(I_*\) the measure is purely atomic almost surely by (13) and **me-moments**, REVIEW58 A3. Each squared atomic matrix entry costs at most its modulus. For \(d=|x-o|_1,\ H=5e^{wd/2}\), that item bounds the expected variation of \(\omega_{xo}\) on \(I_*\cap[-H,H]\) by \(4HM\lambda^{-1/3}\cdot100000 e^{-wd}\). On the complement of \([-H,H]\), Cauchy–Schwarz on spectral partitions and then in disorder bounds the mean variation by the mean one-site mass there. This is at most \((4+\lambda^2)/H^2\) by \(\mathbb E\|K\delta_o\|^2=4+\lambda^2\). Sum outside \(B_R\), retaining \(e^{-w(R+1)/4}\) and using \(\sum_x e^{-w|x|_1/4}\le(1+8/w)^2\) by integral comparison. This gives the exponential term in (17). Endpoint overlaps have zero mass by (1). Charge at most \(1-q_*\) elsewhere. Theorem 1 proves the deficit statement. Finally positivity of the projections and Cauchy–Schwarz over atoms and disorder give \(\Pi_{xo}\le\sqrt{\Pi_{oo}\Pi_{xx}}=\Pi_{oo}\) by covariance. At \(R_q\) at least \(q_*/2\) is inside \(B_{R_q}\). Summing proves the return bound. QED by ⟨1⟩1–3.


## 5. Changing the energy cover

Let \(t(E)\) be the first \(r\ge2\) passing the strict test of §2, minimizing over both boundary conventions. Write \(\inf\varnothing=\infty\),
\[
 \mathcal B_m=\{E\in J:t(E)>m\},\qquad \mathcal B_\infty=\bigcap_{m\ge2}\mathcal B_m,
 \qquad h_n=\lfloor\sqrt n\rfloor\quad(n\ge4).
\]
The three components \(J_i\) of \(J\) are the closed intervals
\[
 [-b_*,-\gamma-.003],\qquad[-\gamma+.003,\gamma-.003],\qquad
 [\gamma+.003,b_*].
\]
The sets \(\mathcal B_m\) are compact by continuity in Lemma 2. Integrals below use Lebesgue measure unless the mark is displayed.

### Theorem 8. Escape, summability and missed energies

At the benchmark \(\mathcal C\subset\mathcal B_\infty\), and for all integers \(m\ge2,\ n\ge1\),
\[
 \begin{split}
 P_{n+1}(\infty)
 &\le C_* e^{-(n+2)/2000}
 + W\left[10^7 |J|m^3 e^{-n/(768m)}
    +\min\left\{|\mathcal B_m|,\ {}
           \sum_{j\ge0}\int_{\mathcal B_m}\widehat{\mathbb E}L_{2^jn}\,dE
              \right\}\right],\\
 \int_J\widehat{\mathbb E} L_n\,dE
 &\le 10^7 |J|m^3 e^{-n/(768m)}
           +\int_{\mathcal B_m}\widehat{\mathbb E} L_n\,dE .        \tag{18}
 \end{split}
\]
On \(J\setminus\mathcal B_\infty\), the sum of expected dyadic losses is finite at **every** energy. Without any bound on \(t\), the contribution of the covered sets \(\{t\le h_n\}\) to the dyadic loss integrals is summable. More precisely, for each fixed field and energy let
\[
 S_k=\sum_{j=2}^k\mathbf1_{\mathcal B_{h_{2^j}}}(E)L_{2^j}.
\]
For \(E\in J\),
\[
 \mathbf1_{\mathcal C}(E)
     =\lim_{u\to\infty}\lim_{k\to\infty}\widehat{\mathbb P}(S_k>u),
 \qquad
 d_{\rm c}(\mathbb R)=\lim_{u\to\infty}\lim_{k\to\infty}
                         \mathfrak m_J\{S_k>u\}.                   \tag{19}
\]
In particular tightness of these increasing partial sums in the product of energy and exterior disorder suffices for full mass. For a power it suffices to bound the integrals on the right of the second line of (18) at \(m=h_n\) by a power at dyadic sizes. Theorem 14 below also proves necessity of some power there.

⟨1⟩1. By Theorems 1, 3 and 6, \(\mathcal C\) lies in the intersection. Apply (10) on each Borel piece of \(J\) of first passing side \(r\le m\). The right side in (10) increases in \(r\), so there is no extra factor counting sizes. On \(\mathcal B_m\) charge one or the sum of losses by (3). Equations (1), (3) and (17) give (18), using \(L_n\le1-N_n/N_\infty\) for the second bound.

⟨1⟩2. Theorem 5 proves pointwise summability in expectation at finite \(t\), even giving
\[
 \int_{\{E\in J:t(E)\le m\}}\sum_{j\ge0}\widehat{\mathbb E} L_{2^j}\,dE
       \le 64\int_{\{E\in J:t(E)\le m\}}\log(10^7 t(E)^3)\,dE.
\]
At moving \(m=h_n\) the covered integral is at most \(10^7 |J| n^{3/2} e^{-\sqrt n/768}\), bounded for any \(b>0\) by \(10^7 |J|[768(2b+3)/e]^{2b+3} n^{-b}\) by maximization. It is summable on dyadic sizes without a logarithmic moment hypothesis.

⟨1⟩3. For each fixed \(E\in J\setminus\mathcal B_\infty\) only finitely many indicators in \(S_k\) are nonzero and \(E\notin\mathcal C\). At \(E\in\mathcal B_\infty\) all are one. Theorem 1 identifies divergence with \(N_\infty=\infty\), up to a null set at fixed \(E\). Monotonicity then gives the first identity in (19). By Tonelli and (1) the equivalence with \(\mathbf1_{\mathcal C}\) holds also at the mark. Monotone convergence in \(k\) followed by continuity of finite measure from above in \(u\) gives the second identity. The product-measure tightness assertion follows from (9), (19) and bounded convergence. For a power sum the second bound of (18) on the successive dyadic sizes and apply (1), (3), (17), increasing the constant for non-dyadic radii by monotonicity. QED by ⟨1⟩1–3.

### Corollary 9. There is a genuine obstruction to a uniform cover

In each \(J_i\) there is an \(e_i\in\mathcal B_\infty\). At each such point, and at every \(E\in\mathcal C\), for each \(r\ge2\) **each** boundary convention admits a mask with \(\mathbb P(U>10^{-16})>10^{-6}\). The mask can depend on size, energy and boundary. For the more restrictive pass \(\mathcal H_r<5\cdot10^{-6}\), the missed portion of each \(J_i\) through \(m\) has length at least \(10^{-8}/m\).

⟨1⟩1. If all of \(J_i\) were covered, compactness of \(J_i\) and openness of strict passes would give a finite subcover with maximal side \(m\). The proof of (18) restricted to \(J_i\) gives exponential escape there. Its extension to the corresponding interval with outer endpoint \(2+\sqrt3\) in **mk-third**, REVIEW58 A10, adds only energies in \(I_*\), also exponentially bounded by the proof of (17). For the central interval there is nothing to add. The result contradicts the individual lower bound \(1/(35000\max(R,55000)^2)\) for that interval by **mk-escape**, REVIEW58 A9(iii), and **mk-third**, REVIEW58 A10, upon multiplication by \(R^2\) and passage to infinity. Thus a missed point exists, and (4) gives the probability statement.

⟨1⟩2. For a fixed mask the capped response is a measurable function bounded by six of \(81r^2\) shifted variables \(q_x-E\). Differentiating the translated product density in \(L^1\) along the common shift costs at most \(9r/\lambda\) by Cauchy–Schwarz on the normal score \(\sum q_x/\lambda^2\). The derivative follows directly by integrating the smooth density derivative on each finite shift segment and applying Fubini, since its \(L^1\) norm is constant. Thus each expectation and the finite maximum are \(270r\)-Lipschitz. Throughout \(|E-e_i|\le10^{-8}/m\), every size through \(m\) has \(\mathcal H_r(E)\ge10^{-5}-270\cdot10^{-8}>5\cdot10^{-6}\) for either convention. Intersecting with \(J_i\) retains at least the radius in length, including at an endpoint. QED by ⟨1⟩1–2.

Neither a missed point nor a whole interval missed through a finite size proves presence of continuous spectrum. Formula (19) keeps the infinite defect. It does not interchange the two limits.


## 6. Exact continuous mass from two positive heights

For \(0<\epsilon<\eta\le1\) set
\[
 k_\eta(t)=\frac{\eta^2}{t^2+\eta^2},\qquad
 A_\eta(E)=\int k_\eta(a-E)\,\mu_o(da)=\eta\Im G_{oo}(E+i\eta),\quad
 A_0(E)=\mu_o(\{E\}),
\]
\[
 Z_\eta=\mathbb E\int(1-A_0/A_\eta)\,d\mu_o,\qquad
 Y_{\eta,\epsilon}=\mathbb E\int(1-A_\epsilon/A_\eta)\,d\mu_o.        \tag{20}
\]
All integrals in (20) run over the **entire** line with unit weight. The marking measure uses the very same field as the ratio, including the root variable. The kernel integrals are Borel, \(0<A_\eta\le1\), and \(A_\eta\downarrow A_0\) by bounded convergence. For \(n\ge2\) take \(\Gamma_n=[-3n,3n-1]^2\cap\mathbb Z^2\), open or periodic. Define \(Y^{[n]}_{\eta,\epsilon}\) by using that square for every occurrence of the measure and resolvent. This is a finite sum at real eigenvalues inside an ordinary Gaussian expectation. The period is divisible by three.

The earlier A2 test used an energy weight and recovered a quantity between one half and one times the defect. To recover the defect itself while keeping the power comparison, we first prove a decaying determinant estimate. Its proof uses only a single additional application of the site equation.

### Lemma 10. An integrable two-site determinant bound

For an interval \(I'=[u-h,u+h]\), \(h>0\), two distinct sites \(o,x\), and \(P=\mathsf P_{I'}\), put \(b_\lambda=\pi/(2\lambda^2)=\pi^2 W^2\). Then
\[
 \mathbb E\det(P|_{\{o,x\}})
 \le 7 b_\lambda(2h)^2\frac{16}{16+u^2}.                            \tag{21}
\]
Here restriction means the two-by-two compression. We include the conditional argument behind **mk-escape**, REVIEW58 A9(i), to keep the large-potential event.

⟨1⟩1. Fix every site except the pair. At \(z=u+ih\), Schur elimination of the complement gives the compressed inverse \((Q-A)^{-1}\), with \(Q=\operatorname{diag}(q_o,q_x)\) and \(\Im A\ge hI\). Indeed the complement is self-adjoint on its multiplication domain, the off-diagonal coupling is bounded and the inverse there has nonnegative imaginary part. By spectral calculus \(P\le2h\Im G(z)\), and determinant is monotone on positive matrices by the variational ordering of both eigenvalues. If \(H=\Im A\), then
\[
 \det\Im(Q-A)^{-1}=\det H/|\det(Q-A)|^2.
\]

⟨2⟩1. At fixed \(q_x\) put \(a'=A_{11}+A_{12}(q_x-A_{22})^{-1}A_{21}\), \(v=(1,(q_x-A_{22})^{-1}A_{21})^t\). Then \(v^*Av=a'+q_x|v_2|^2\), so \(\Im a'=v^*Hv\ge\det H/H_{22}\) by completing the square. Factor \(\det(Q-A)=(q_x-A_{22})(q_o-a')\). Integrate the determinant of the inverse imaginary part first in \(q_o\), costing at most \(\pi H_{22}/|q_x-A_{22}|^2\), then in \(q_x\), giving at most \(\pi^2\) in all. These are integrals of the determinant of \(\Im((Q-A)^{-1})\).

⟨2⟩2. Bounding both Gaussian densities by \(W\) proves the bound \(b_\lambda(2h)^2\) without the decaying multiplier. On \(|q_o|>|u|/2\) it also gives the extra factor \(e^{-u^2/(8\lambda^2)}\) by bounding the first density on that event. This uses no conditional independence of the projection from either variable.

⟨1⟩2. Write \(w_y=P\delta_y\). The squared norm of \(w_o\wedge w_x\) is the compressed determinant by the Gram identity. On the other event \(|q_o|\le |u|/2\), use
\[
 (u-q_o)w_o=\sum_{y\sim o}(K_0)_{yo}w_y+(u-K)w_o.
\]
The last vector has norm at most \(h\) by the spectral restriction, and \(\|w_x\|\le1\). Wedge with \(w_x\), bound the squared sum of five vectors by five times the sum of squares and use \(|u-q_o|\ge |u|/2\). For the four resulting determinants use ⟨1⟩1 without any restriction on the potentials, with a zero term when \(y=x\). Hence for \(D'=\det(P|_{\{o,x\}})\),
\[
 u^2\mathbb E D'\le
  20[4 b_\lambda(2h)^2+h^2]+u^2 e^{-u^2/(8\lambda^2)} b_\lambda(2h)^2
 \le 82 b_\lambda(2h)^2 .
\]
Indeed \(b_\lambda>5\) and \(8\lambda^2/e<1\). Add \(16\mathbb E D'\le16 b_\lambda(2h)^2\) and use \(98<7\cdot16\). QED by ⟨1⟩1–2.

### Theorem 11. Comparison with spatial escape

For integers \(R\ge0\), \(0<\eta\le1\), put \(C_D=47250\pi^2\). Then
\[
 \begin{split}
 Z_\eta&\le8P_R(\infty)+ C_D m_R\eta,\\
 P_R(\infty)&\le C_*e^{-(R+1)/2000}+18Z_\eta+36\eta^{-1}e^{-(R+1)}
                       \qquad(\eta=24/(R+1)\le1),\\
 Y_{\eta,\eta/2}&\le Z_\eta\le\sum_{j\ge0}Y_{2^{-j}\eta,2^{-j-1}\eta},
 \qquad \lim_{\eta\downarrow0} Z_\eta=d_{\rm c}(\mathbb R).
 \end{split}                                                     \tag{22}
\]

⟨1⟩1. At a visible atom \(E\) write \(\psi=\psi_E\) for the normalized eigenvector, \(p=|\psi(o)|^2=A_0(E)>0\) by simplicity. Put \(\chi=\mathbf1_{B_R},\ q=\|\chi\psi\|^2,\ t_E=1-q\). With the positive contraction \(Q_E=k_\eta(K-E)-\mathsf P_{\{E\}}\), write \(v_{E,x}=\overline{\psi(x)}\delta_o-\overline{\psi(o)}\delta_x\). Then \(Q_E\psi=0,\ b_E=\langle o|Q_E|o\rangle=A_\eta(E)-p\) and
\[
 p(1-p/A_\eta(E))\le 8p t_E+
        4\sum_{x\in B_R}\langle v_{E,x},Q_E v_{E,x}\rangle .          \tag{23}
\]

⟨2⟩1. For \(q<1/2\) charge \(p\le2pt_E\). Otherwise
\(\sum_{x\in B_R}\psi(x)v_{E,x}=q\delta_o-\overline{\psi(o)}\chi\psi\).
Apply \(Q_E^{1/2}\), use the triangle inequality and Cauchy–Schwarz. This gives
\[
 q\sqrt{b_E}\le
 \sqrt{q\sum_{x\in B_R}\langle v_{E,x},Q_E v_{E,x}\rangle}+\sqrt{pt_E},
\]
since \(Q_E^{1/2}\chi\psi=-Q_E^{1/2}(1-\chi)\psi\). Squaring with factor two and dividing by \(q^2\) proves (23) as \(p b_E/(p+b_E)\le b_E\).

⟨1⟩2. For fixed \(x\ne o,\ s'>0\), define
\(H_x(s')=\mathbb E\sum_{E\ {\rm visible}}
\langle v_{E,x},\mathsf P_{[E-s',E+s']}v_{E,x}\rangle\).
We claim \(H_x(s')\le1890 b_\lambda s'\).

⟨2⟩1. For a fixed spectral interval \(I'\) with projection \(P\), the sum over visible atoms \(E\in I'\) of \(\langle v_{E,x},P v_{E,x}\rangle\) is at most \(2\det(P|_{\{o,x\}})\). Indeed extend the eigenvectors to an orthonormal basis of the range of \(P\), adding nonnegative terms formed by the same two coordinates of each basis vector. Expansion and Parseval give \(2(P_{oo}P_{xx}-|P_{ox}|^2)\). The expression is zero for \(x=o\). These sums are measurable, for instance by enumerating the positive jumps of \(\mu_o\) via rational quantiles without repetition and taking the normalized projection column. The choice of phase cancels.

⟨2⟩2. For \(0<s'\le1\) partition the line into half-open grid cells of length \(s'\) anchored at zero. Enlarge each cell by \(s'\) on both sides including endpoints. On a given cell the projection in \(H_x\) is dominated by that of the enlarged interval. Use ⟨2⟩1 and (21) at length \(3s'\). The sum of \(16/(16+u^2)\) at the enlarged interval centres is at most
\(2+(1/s')\int_{\mathbb R}16/(16+u^2)\,du=2+4\pi/s'\le15/s'\)
by monotonicity on each half-line. Thus the bound is \(2\cdot7 b_\lambda (3s')^2\,15/s'\). For \(s'>1\) use \(\sum_E\|v_{E,x}\|^2\le2\) by Bessel.

⟨2⟩3. Use
\[
 k_\eta(a-E)=\int_0^\infty
    \frac{2\eta^2 s'}{((s')^2+\eta^2)^2}
       \mathbf1_{\{|a-E|\le s'\}}\,ds'.
\]
Drop the subtracted projection in \(Q_E\), apply Tonelli and integrate the layer bound times \(s'\) by parts. This gives
\[
 \mathbb E\sum_{E\ {\rm visible}}\langle v_{E,x},Q_E v_{E,x}\rangle
 \le 1890 b_\lambda\int_0^\infty k_\eta(s')\,ds'
 =945\pi b_\lambda\eta .
\]
Sum (23) over atoms and take expectations. The first charge costs at most eight times the atomic escape. The continuous charge is its full mass and is included in the same factor eight. The other terms cost at most \(4\cdot945\pi b_\lambda m_R\eta=C_D m_R\eta\), proving the first line.

⟨1⟩3. For the upper bound on escape suppose \(R+1\ge24\). At \(s'\in J\) put
\[
 h_{s'}(a)=\frac{1}{1-e^{-1}}\int_0^1 e^{-v} e^{-i(a-s')v/\eta}\,dv,
 \qquad \eta=24/(R+1).
\]
Then \(h_{s'}(s')=1\) and
\[
 \sqrt{k_\eta(a-s')}\le |h_{s'}(a)|
 =\sqrt{k_\eta(a-s')}\,\frac{|1-e^{-1-i(a-s')/\eta}|}{1-e^{-1}}
 \le3\sqrt{k_\eta(a-s')}.
\]

⟨2⟩1. For \(0\le t\le(R+1)/24\), expand \(e^{-itK}\delta_o\) in the interaction picture of the real diagonal. The conjugated hopping is strongly continuous, of norm at most four, and has range one. Iterating its integral equation gives norm bounds \((4t)^j/j!\) from the ordered simplex, with remainder at order \(j-1\) bounded by the same expression by unitarity. The equation follows by differentiation on the common domain and density. Terms of order \(j<R+1\) vanish outside \(B_R\), where the total norm is at most
\[
 e^{-(R+1)}\sum_{j\ge0}(4et)^j/j!\le e^{-(R+1)/2}
\]
since \(e<3\). Integrating with the positive normalized weight in \(h_{s'}\) gives squared exterior norm at most \(e^{-(R+1)}\) for \(h_{s'}(K)\delta_o\).

⟨2⟩2. At an atom \(s'\) the last vector has squared norm \(V\ge A_\eta(s')\) and \(0\le V-p\le9(A_\eta(s')-p)\). Project \(\psi_{s'}\) onto its span. The squared remainder is \(1-p/V\le9(1-p/A_\eta(s'))\) and the squared exterior contribution of the projection is at most \(e^{-(R+1)}/A_\eta(s')\). Use the squared triangle inequality with factor two. The first charge, integrated over \(J\), is at most \(18Z_\eta\), also covering continuous mass since its loss is one. Partition \([-4,4]\) into at most \(9/\eta\) intervals of length at most \(\eta\). Within each interval of positive mass, \(A_\eta\) is at least half the interval mass. Thus \(\int_J A_\eta^{-1}d\mu_o\le18/\eta\) samplewise, even with infinitely many atoms. Add (17) to prove the second line.

⟨1⟩4. The decreasing positive \(A_{2^{-j}\eta}\) have limit \(A_0\). Their successive ratios telescope in products, giving the last line's inequalities as in (3). At a visible atom the limiting loss is zero, while at a non-atom it is one for every height. Bounded convergence against the same random measure and then over disorder gives the stated limit. QED by ⟨1⟩1–4.


### Theorem 12. Finite comparison with the same mark, at two positive heights

At every integer \(n\ge2\) take the square \(\Gamma_n\) as in (20). For every \(0<\epsilon<\eta\le1\),
\[
 \left|Y^{[n]}_{\eta,\epsilon}-Y_{\eta,\epsilon}\right|
       \le 256 e^{-n\epsilon/18}. \tag{24}
\]
The bound holds before disorder averaging under the common field coupling. In particular no regularity of the plane spectral measure in a sample, rate of convergence to its atoms, or match of the torus and plane spectra is used.

⟨1⟩1. We can suppose \(n\epsilon\ge18\log256\), otherwise the range \([0,1]\) suffices. Use the cutoff \(\chi(x)=\max(0,\min(1,2-|x|_\infty/n))\), read also as multiplication mapping the plane to the finite space. Put \(K_f=K_{\Gamma_n}\) with the chosen boundary rule and \(B=K_f\chi-\chi K\). It extends boundedly, independently of the diagonal, with norm at most \(4/n\). Its only contributing plane columns have radius at least \(n\). Indeed the hopping differences have absolute row and column sums at most \(4/n\), since the cutoff is \(1/n\)-Lipschitz and zero at all wrap sites. For \(G_f(z)=(K_f-z)^{-1}\), \(G(z)=(K-z)^{-1}\),
\[
 G_f(z)\delta_o-\chi G(z)\delta_o=-G_f(z)B G(z)\delta_o. \tag{25}
\]

⟨2⟩1. A relative spatial estimate holds uniformly in all diagonal values. For \(z=E+i t',\ 0<|t'|\le1\), put \(f=G(z)\delta_o\). Then
\[
 \|\mathbf1_{\{|x|_\infty\ge l\}}f\|\le2e^{-|t'|l/9}\|f\|.            \tag{26}
\]
Indeed conjugate by \(W_L=e^{k\min(|x|_\infty,L)}\), \(k=\log(1+|t'|/8)\ge |t'|/9\). The diagonal domain is preserved and the hopping changes by \(B_L\) of norm at most \(4(e^k-1)=|t'|/2\) by the absolute row and column sums. Since \(W_L\delta_o=\delta_o\), the equation \(W_L f=f-G(z) B_L W_L f\) implies \(\|W_L f\|\le2\|f\|\). Take \(L\ge l\).

⟨1⟩2. First keep the marking measure fixed and compare the integrands.

⟨2⟩1. For \(t'=\epsilon,\eta\), at \(z=E+i t'\), (26), (25) and the missing tail of \(\chi G\) bound the norm difference of the finite column extended by zero and the infinite column by
\[
  (2+8/(nt'))e^{-nt'/9}\|G(z)\delta_o\|
  \le 10 e^{-n\epsilon/9}\|G(z)\delta_o\| .
\]
Thus for \(e_1=e^{-n\epsilon/9}\), \(|A_{t'}^{[n]}/A_{t'}-1|\le25 e_1\) by squaring the norm comparison and \(e_1\le256^{-2}\). All denominators are positive for real energies.

⟨2⟩2. Since \(A_\epsilon/A_\eta\le1\), the absolute change of the ratio is at most \(50e_1/(1-25e_1)\le100e_1\). This handles the change of integrand against the finite probability measure uniformly in the field.

⟨1⟩3. Next change the marking measure for the **infinite** integrand \(g(E)=1-A_\epsilon(E)/A_\eta(E)\). Despite its dependence on the very same field, a deterministic contour estimate applies.

⟨2⟩1. Continue \(A_{t'}\) analytically by its defining kernel integral, not by the imaginary-part notation. For \(|\Im z|\le t'/2\), writing \(x=a-\Re z,\ y'=\Im z\), the complex denominator is \(x^2+(t')^2-(y')^2-2ix y'\). Its real part is at least \(3(x^2+(t')^2)/4\), and its modulus at most \(3(x^2+(t')^2)/2\) since \(2|xy'|\le(x^2+(t')^2)/2\). Hence
\[
 |A_{t'}(z)|\le(4/3)A_{t'}(\Re z),\qquad
 \Re A_{t'}(z)\ge A_{t'}(\Re z)/3.
\]
Analyticity for \(|\Im z|<t'\) follows by domination on compact substrips, and the denominator function has positive real part there. These inequalities imply \(|A_\epsilon(z)/A_\eta(z)|\le4\) on the strip \(|\Im z|\le\epsilon/2\). For \(L\ge4\) use the auxiliary cutoff \(\omega_L(z)=L^2/(L^2+z^2)\), of modulus at most \((4/3)\omega_L(\Re z)\) there by the same calculation with height \(L\). In particular \(|g_L(z)|=|\omega_L(z)g(z)|\le8\omega_L(\Re z)\).

⟨2⟩2. Apply the Cauchy formula for \(g_L(a)\) at each real \(a\) on the two horizontal lines at heights \(\pm\epsilon/2\), sending vertical sides to infinity first. The vertical integrals tend to zero by the quadratic decay just proved. Integrate the resulting formula against the difference of the two site measures. Fubini holds since the kernels have modulus at most \(2/\epsilon\) and \(\omega_L\) is integrable. The absolute difference of integrals is at most \(8/(2\pi)\) times the sum over both lines of the integrals of \(|(G_f-G)_{oo}|\).

⟨2⟩3. On either line write \(z=x\pm i\epsilon/2\). By (25) and (26),
\[
 |(G_f-G)_{oo}(z)|\le(8/n)e^{-n\epsilon/18}
        \|G_f(\bar z)\delta_o\|\,\|G(z)\delta_o\|.
\]
Each squared column norm integrates in \(x\) to \(2\pi/\epsilon\) by spectral calculus and Tonelli, since both site measures have mass one. Thus by Cauchy–Schwarz the marking error is at most \(128 e^{-n\epsilon/18}/(n\epsilon)\).

⟨1⟩4. The marking estimate is independent of \(L\). Send \(L\to\infty\) by bounded convergence on each real site measure to recover the unit weight. Combine the two errors, using \(n\epsilon\ge1\). All estimates were pathwise and uniform, so averaging gives (24). QED by ⟨1⟩1–4.

### Corollary 13. Exact finite readout, with and without a rate

Put \(\eta_j=2^{-j},\ n_j=\lceil144(j+1)2^j\rceil,\ y_j=Y^{[n_j]}_{\eta_j,\eta_j/2}\) for \(j\ge0\). For \(k>j\) use \(y_{j,k}=Y^{[n_k]}_{\eta_j,\eta_k}\). Then
\[
 \boxed{\quad d_{\rm c}(\mathbb R)=
    \lim_{j\to\infty}\lim_{k\to\infty}y_{j,k}
    =\lim_{j\to\infty}\sup_{k>j}y_{j,k}.\quad}                      \tag{27}
\]
A positive power bound \(P_R(\infty)=O((R+1)^{-a})\) for some \(a>0\) holds iff \(y_j=O(2^{-b j})\) for some \(b>0\). The forward implication gives \(b=a/(2+a)\). Conversely one can take \(a=\min(b,4/\log2)\). Also \(\sum_j y_j<\infty\) suffices for full mass.

⟨1⟩1. By (24) the comparison at \(k>j\) costs at most \(256e^{-8(k+1)}\). At fixed \(j\) the plane integrands increase to \(1-A_0/A_{\eta_j}\), so the inner limit exists and equals \(Z_{\eta_j}\). The supremum over \(k>j\) lies between this limit and \(Z_{\eta_j}+256e^{-8(j+2)}\). Apply (22) for (27). The error bound uses the lower height. Holding the square fixed and sending that height to zero would detect the atoms of a finite matrix instead.

⟨1⟩2. By (22) and (24),
\[
 y_j\le8P_R(\infty)+ C_D m_R 2^{-j}+256e^{-4(j+1)},\qquad
 Z_{\eta_j}\le\sum_{k\ge j}y_k+\frac{256e^{-4(j+1)}}{1-e^{-4}} .
\]
This proves the summability claim by (22). If \(P_R(\infty)\le C(R+1)^{-a}\), take \(R=\lfloor 2^{j/(2+a)}\rfloor\) in the first estimate. Then \(y_j\le(8C+9 C_D+256)2^{-aj/(2+a)}\) since \(2R+1\le3\cdot 2^{j/(2+a)}\).

⟨1⟩3. Conversely if \(y_j\le C'2^{-b j}\), for \(R+1\ge24\) take \(j=\lfloor\log_2((R+1)/24)\rfloor\). Then \(Z_{24/(R+1)}\le Z_{\eta_j}\) by monotonicity and \(2^{-j}<48/(R+1)\), giving
\[
 Z_{24/(R+1)}\le
 \frac{C'}{1-2^{-b}}\left(\frac{48}{R+1}\right)^b
 +\frac{256e^{-4}}{1-e^{-4}}\left(\frac{48}{R+1}\right)^{4/\log2}.
\]
Substitute into (22). Finite prefixes are covered by increasing constants, since all losses are bounded by one. This proves the claimed exponent without logarithmic loss. QED by ⟨1⟩1–3.


## 7. A converse on the moving missed sets

The free loss in (2) uses no root variable. Returning to it from a marked bound costs an exponent because the conditional Gaussian density can be very small near poles. For a common shift of the neighbours the degree of the loss is at most sixteen. Keeping the **four independent coordinates** gives partial degrees at most four. The proof below also uses the mass of the eigenvector on the annulus of a cutoff, improving the loss from the source equation.

### Theorem 14. Free losses and power bounds

For \(0<\theta<1/4\) put
\[
 D_\theta=1+\frac{416\theta}{1-4\theta},\quad
 u_0=(4D_{1/8}^4)^{-8},\qquad
 c_1=W e^{-(b_*+32W)^2/(2\lambda^2)},\qquad
 C_\theta=8^{1-\theta}D_\theta^4(4/(c_1u_0))^\theta .
\]
For \(1\le n<l\le\infty\), \(F_{n,l}=1-N_n/N_l\), we have
\[
 \int_J\widehat{\mathbb E} F_{n,l}\,dE
       \le C_\theta\mathfrak m_J(F_{n,l})^\theta .                 \tag{28}
\]
Write \(P_R=P_R(\infty)\). For dyadic \(n\ge8,\ 1\le R\le n/4\), \(0<\eta\le1,\ n\eta\ge32\),
\[
 \mathfrak m_J(F_{n,\infty})
 \le20P_R+2C_D m_R\eta+
               \frac{1024m_R}{(n\eta)^2}P_{\lfloor n/4\rfloor}.      \tag{29}
\]
A positive power bound on \(P_R\) is equivalent to a positive power bound at dyadic sizes on **either** of
\[
 \int_J\widehat{\mathbb E} L_n\,dE,\qquad
 \int_{\mathcal B_{h_n}}\widehat{\mathbb E} L_n\,dE.                 \tag{30}
\]
From (30) to escape the exponent is unchanged. From \(P_R\le C(R+1)^{-a},\ a>0\), either integral is \(O(n^{-\theta\min(a/3,a/(a+2))})\), for every \(\theta<1/4\) positive. In particular at \(a=2\) one gets every exponent below \(1/8\). The single-shift estimate in the first free-test attempt gave \(2a/[51(a+2)]\).

⟨1⟩1. Fix \(E\) and the site variables beyond the four neighbours. At finite \(l\), \(F_{n,l}=P/Q\) for two real polynomials of degree at most four **in each** of the four independent neighbour energies \(q_i\). Also \(Q>0,\ 0\le P\le Q\) everywhere on the real slice.

⟨2⟩1. Indeed
\[
 N_j=\frac{\det(C_j C_j^*+b b^*)}{\det(C_j C_j^*)}.
\]
This follows from Theorem 1 by the rank-one determinant identity, obtained by factoring out the positive definite Gram matrix. Each determinant is a sum of squares of absolute maximal minors of the row matrix with or without the appended column \(b\), by Cauchy–Binet. In either case only one row involves each \(q_i\), affinely. Hence each determinant has partial degrees at most two, and taking the ratio of \(N_n,N_l\) proves the stated degree. Positivity follows from the rank and monotonicity in Theorem 1.

⟨1⟩2. For a nonzero polynomial \(T\) in \(k\le4\) of these variables of partial degrees at most four, write \(m(T)\) for its largest absolute coefficient, and
\[
 A(T)=\frac{|T(q)|}{m(T)\prod_{i=1}^k(1+|q_i|)^4}.
\]
Then \(A(T)\le1\) by the binomial inequality on each coordinate and
\[
 \mathbb E A(T)^{-\theta}\le D_\theta^k.                            \tag{31}
\]

⟨2⟩1. In one variable factor with leading coefficient \(c\) and complex roots \(z_i\) repeated with multiplicity. Then \(m(T)\le |c|\prod_i(1+|z_i|)\). Thus \(A(T)\) is bounded below by the product of four factors \(|q-z_i|/[(1+|q|)(1+|z_i|)]\), padding by \(1/(1+|q|)\) when the degree is less than four. For \(\alpha=\arctan|q|,\ \beta=\arctan|z_i|\), including \(\beta=\pi/2\) for padding, each factor is at least \(\tfrac12\sin|\alpha-\beta|\ge|\alpha-\beta|/\pi\). This uses \(|q-z_i|\ge||q|-|z_i||\) and \((1+x)^2\le2(1+x^2)\). The density of \(\alpha\) is bounded by \(2W\) since \((1+x^2)e^{-x^2/(2\lambda^2)}\le1\). Hence for \(0<v\le1\),
\[
 \mathbb P(A(T)<v)\le4\cdot 4\pi W v^{1/4}\le104 v^{1/4}.
\]
Indeed at least one factor must be below \(v^{1/4}\). Layer integration over \(0<v<1\) gives \(1+104\theta/(1/4-\theta)=D_\theta\).

⟨2⟩2. For the induction, choose one coefficient polynomial \(T_i\) in the expansion in the last coordinate which contains a largest coefficient of \(T\). Thus \(m(T_i)=m(T)\). Outside the zero set of \(T_i\), the largest coefficient of the specialized one-variable polynomial is at least \(|T_i|\). Its normalized \(A\) times \(A(T_i)\) is at most \(A(T)\). The zero set has probability zero by the preceding induction assertion, starting with nonzero constants. Condition on the first \(k-1\) variables, use independence and the one-variable estimate, and apply the induction hypothesis to \(T_i\). This proves (31).

⟨1⟩3. Take a finite open \(B_j\) containing \(B_{l+1}\) and its site measure for the mark. Conditional on the sites outside the four neighbours and the root, the root-averaged density \(f=W e^{-\zeta^2/(2\lambda^2)}\) from Lemma 4 satisfies \(\mathbb P_{q}(f\ge c_1)\ge1/2\) for almost every such conditioning at fixed \(E\in J\). Indeed (8) holds conditionally even given the centred differences. All expectations in this step integrate the four neighbour energies.

⟨2⟩1. If \(P\) is identically zero the desired bound is immediate. Otherwise let \(r_1=m(P)/m(Q)>0\). Then \(r_1 A(P)\le F_{n,l}\le r_1/A(Q)\). By (31), \(\mathbb P_q(A(P)<u_0)\le1/4\) by Markov at exponent \(1/8\). Intersect with \(f\ge c_1\) and obtain \(\mathbb E_q f F_{n,l}\ge c_1 u_0 r_1/4\). Using the unit bound and (31) again gives
\[
 \mathbb E_q F_{n,l}\le\mathbb E_q F_{n,l}^{\theta}
 \le D_\theta^4(4/(c_1u_0))^\theta(\mathbb E_q f F_{n,l})^\theta .
\]
No lower bound on the density at every configuration has been imposed.

⟨2⟩2. Integrate over the other data and \(E\in J\) by Hölder with \(|J|\le8\). The weighted quantity is the finite marked one by Lemma 4, since the free loss does not involve the root. Now send \(j\to\infty\) **at fixed \(n,l\)**. Under the coupling \(F_{n,l}\) is the same bounded continuous function of \(E\) in all those integrals. The cut endpoints have zero plane site mass almost surely by (1). Open weak convergence and bounded convergence give (28) at finite \(l\). Increase \(l\) by monotone convergence on both sides. This proves (28).

⟨1⟩4. We prove (29) at a visible atom \(E\) of weight \(p>0\), choosing the phase so \(\psi(o)=\sqrt p\). Write \(F=F_{n,\infty}=1-pN_n\), \(T=\|\mathbf1_{B_{n/2-1}^c}\psi\|^2\), and use
\[
 u=\sqrt p(\delta_o+z_n),\quad
 \chi(x)=\max(0,\min(1,2-2|x|_\infty/n)),\quad v'=\chi u .
\]
At marked atoms \(\|u\|^2=1-F,\ \|\psi-u\|^2=F\) by the nested projection in Theorem 1. Thus the restriction of \(u\) to \(B_{n/2-1}^c\) has squared norm at most \(\min(1,2F+2T)\).

⟨2⟩1. The free equations hold on the support of \(\chi\) off the root, so
\[
 (K-E)v'=c\,\delta_o+r',\qquad r'=[K,\chi]u,\qquad
 \|r'\|^2\le (64/n^2)\min(1,2F+2T).
\]
Indeed changing edges have both ends at radius at least \(n/2\), and the absolute row and column sums are at most \(8/n\). The vectors are finitely supported. Pair with \(\psi\) to get \(|c|\sqrt p\le\sqrt T\|r'\|\), since \(r'\) is supported on the same annulus. The root and remainder are orthogonal. Consequently
\[
 \|(K-E)v'\|^2\le(64/n^2)(2F+2T+T/p).
\]

⟨2⟩2. Pair \((K-E+i\eta)^{-1}\delta_o\) with \((K-E-i\eta)v'\) using self-adjointness, and use \(\eta^2\|(K-E+i\eta)^{-1}\delta_o\|^2=A_\eta(E)\). Cauchy–Schwarz gives
\[
 p=|\langle\delta_o,v'\rangle|^2
 \le A_\eta(E)\left(1-F+\frac{64}{(n\eta)^2}(2F+2T+T/p)\right).
\]
Rearrange, multiply by \(p\), use \(128/(n\eta)^2\le1/8\), and enlarge constants to get
\[
 pF\le 2p(1-p/A_\eta(E))+\frac{512T}{(n\eta)^2}.                  \tag{32}
\]
This keeps the tail \(T\) even at very small \(p\).

⟨1⟩5. Charge one per unit marked mass in the continuous part and at atoms with \(\|\mathbf1_{B_R}\psi\|^2<1/2\), for total cost at most \(2P_R\). For the remaining atoms (32) applies. Their expected **unweighted** sum of \(T\)'s is at most \(2m_R P_{\lfloor n/4\rfloor-1}\) by summing inside masses and recentering each contributing site, with an endpoint refinement below.

⟨2⟩1. To retain exactly the radii in (29), take the cutoff with plateau through \(n/2+1\) and zero at \(n\) in place of the displayed \(\chi\), linear in between. Its slope is at most \( (8/3)/n\) for \(n\ge8\). Use \(T=\|\mathbf1_{B_{n/2}^c}\psi\|^2\) instead. Then the squared commutator constant \(64\) in ⟨1⟩4 becomes at most \((32/3)^2<114\). Thus the absorption coefficient \(228/(n\eta)^2\le228/1024<1/4\), and (32) still holds since \(3\cdot114/(1-1/4)<512\). All changing edges now have both ends strictly outside \(B_{n/2}\).

⟨2⟩2. For \(x\in B_R,\ R\le n/4\), sites outside \(B_{n/2}\) have distance from \(x\) strictly greater than \(\lfloor n/4\rfloor\). For each retained atom, \(T\le2\sum_{x\in B_R}|\psi(x)|^2 T\). Average and sum this inequality over atoms. At each \(x\) the contribution without the two is bounded by the atomic escape there at the translated radius, of expectation at most \(P_{\lfloor n/4\rfloor}\) by covariance. All sums are nonnegative. Thus (32) and the initial discarded charge give
\[
 \mathfrak m_J(F_{n,\infty})\le2P_R+2Z_\eta+
                      1024m_R P_{\lfloor n/4\rfloor}/(n\eta)^2 .
\]
Apply (22) and enlarge \(18\) to \(20\) to prove (29).

⟨1⟩6. If \(P_R\le C(R+1)^{-a}\), take \(\sigma=\min(1/3,1/(a+2))\), \(R=\lfloor n^\sigma\rfloor,\ \eta=32 n^{-\sigma(a+2)}\) for dyadic \(n\ge\max(8,32^{1/(\sigma(a+2))})\). Then \(1\le R\le n/4,\ 32\le n\eta,\ \eta\le1,\ m_R\le9n^{2\sigma}\). Since \(3\sigma(a+2)\le a+2\), the right side of (29) is at most
\[
 (20C+576C_D+9\cdot4^a C)n^{-a\sigma}.
\]
Use \(L_n\le F_{n,\infty}\) and (28) for both assertions of necessity. For a finite prefix each integral costs at most eight.

⟨2⟩1. Conversely suppose the second integral in (30) is bounded by \(C' n^{-b}\) at all dyadic \(n\ge4\), \(b>0\). By Theorem 8 the full integral satisfies this bound with
\(C''=C'+10^7|J|[768(2b+3)/e]^{2b+3}\).
If the full integral was given use \(C''=C'\). For \(R\ge5\) take the largest dyadic \(n\le R-1\). By (1), (3) and (17),
\[
 P_R(\infty)\le C_* e^{-(R+1)/2000}
       +\frac{W C''}{1-2^{-b}}\left(\frac2{R-1}\right)^b .          \tag{33}
\]
This proves both equivalences with the claimed exponents. QED by ⟨1⟩1–6.
