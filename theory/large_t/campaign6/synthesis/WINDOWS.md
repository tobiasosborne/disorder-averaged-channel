# Shifted windows and current weight in a Hall band

Campaign 6 working synthesis. The derivations below are unrefereed and do not change the record.

## Scope and input

Work on the infinite plane in hopping units, with the dictionary conventions and the flux subscript suppressed on
\[
 K=-A_\phi+\lambda V,\quad \phi=2\pi/3,\quad \lambda=1/5,
 \qquad U(u)=e^{-iuK},\quad u=Jt .
\]
The diagonal variables are independent standard real Gaussians. Put \(b=2+\sqrt3\), \(g_0=(1+\sqrt3)/2\), \(\epsilon=.003\), and take **any one** of
\[
 I_-=[-b,-g_0-\epsilon],\quad I_0=[-g_0+\epsilon,g_0-\epsilon],
 \quad I_+=[g_0+\epsilon,b].
\]
Write \(P=\mathsf P_I\). By `mk-third` (REVIEW58 §6 A10), including the computer-assisted `me-certificate` (A4), \(\mathbb E|P(x,y)|\le200008 e^{-.002|x-y|_1}\). The absolute values of their markers are at least \(h_I=1,2,1\), respectively. This uses only the A10 triple \((c,-2c,c)\), \(|c|\ge1\). By `mk-marker` (A5),
\[
 \mathfrak c(P)=2\pi i\mathcal T(P[\partial_1P,\partial_2P]),\quad
 \partial_j B=[X_j,B],\quad \mathcal T(B)=\mathbb E B(o,o).
\]
We use `me-spectral` (A1) for the trace, spectral measurability and the site density bound \(W=5M<2\). The A-items refer to the referee list as specified by PENDING5. The multiplication domain of the real diagonal is a self-adjoint domain for \(K\), since hopping is bounded by four. Finite vectors form a core by truncation. All restrictions by site deletion below use the same argument. No spectral type in the three bands is assumed.

Use \(\|B\|_2^2=\mathcal T(B^*B)\) and \(\|B\|\) for operator norm. A site may carry an extra separable fibre with the unnormalised trace on that fibre. For a covariant rectangular operator, the squared order-two norm is the expected sum of squared entries in a root block column. It equals the corresponding row quantity by translation and Tonelli in fixed countable bases, since magnetic phases cancel. The same holds with a displacement cutoff, and with an independent uniform grid offset translated with the field. Thus left and right multiplication cost at most the respective operator norms by the column bound and adjunction. Cyclicity of products of two order-two factors follows by polarisation or Cauchy–Schwarz on the same entry sums. Trace norms and their product inequalities below may equivalently be obtained by duality against bounded contractions, using the polar decomposition and this Cauchy–Schwarz inequality.

## 1. Many sites on the plane

**Lemma 1.** For a deterministic finite site set \(S\), an interval \(D\) of length \(w>0\), and \(Z=\operatorname{Tr}\chi_S\mathsf P_D\chi_S\), put \(q=\pi W w\,\#S\). For any integer \(p\ge1\),
\[
 \mathbb E Z^2\le q+q^2,\qquad
 \mathbb E[Z\mathbf1_{Z\ge 2p}]\le q^p/p^{p-1},
 \qquad \Pr(Z\ge2p)\le(q/p)^p .
 \tag{1}
\]
Here \(\chi_S\) denotes diagonal restriction. In particular these bounds concern a compression of the plane spectral projection. The middle estimate allows us to count trace on a bad event without losing half the power to Cauchy–Schwarz.

⟨1⟩1. On \(p\) distinct sites the expected determinant of the compressed \(\mathsf P_D\) is at most \((\pi Ww)^p\).

⟨2⟩1. At the midpoint plus \(iw/2\) write \(G=(K-z)^{-1}\). Spectral comparison gives \(\mathsf P_D\le w\Im G\). Determinants of positive finite matrices respect the order by eigenvalue monotonicity. For one selected site \(y\), \((\Im G)_{yy}>0\) by the inverse identity. Its conditional expectation is at most \(\pi W\). Indeed \(G_{yy}=(\lambda v_y-z')^{-1}\) with \(\Im z'\ge w/2\) independent of that site, by the Schur complement and positivity on the complement. Integrate the Cauchy kernel over the real site energy with density at most \(W\).

⟨2⟩2. The Schur complement in the **compressed imaginary part** at this diagonal is bounded above by the remaining compression of \(\Im G^{(y)}\), with site \(y\) deleted. For a vector \(f\) on the other selected sites minimise the form on \(f+a\delta_y\) over complex \(a\). Test at \(a=-(G f)_y/G_{yy}\). The output of \(G\) then vanishes at \(y\), so the remaining entries solve the deleted equation with source \(f\). Taking the imaginary part of the quadratic form gives exactly the claimed upper test, with no transposition symmetry required. Factor the determinant and integrate in \(v_y\) first. The deleted determinant is independent of it. Iterating down to the empty determinant gives step 1. No random set of sites is conditioned upon in this iteration.

⟨1⟩2. If the eigenvalues of the compression are \(t_i\in[0,1]\), the sum of products on ordered distinct \(p\)-tuples equals \(p!\) times the sum of its principal minors of order \(p\), by expanding the determinant of identity plus a scalar times the compression in both bases. Its expectation is at most \(q^p\). At \(p=1,2\) this gives \(\mathbb E Z^2\le q+q^2\) since \(\sum_i t_i^2\le Z\). If \(Z\ge 2p\), the sum of available eigenvalues after fewer than \(p\) choices is at least \(p\). Sum first over the last choice and iterate, leaving the first sum \(Z\). The ordered sum is therefore at least \(Zp^{p-1}\), also for \(p=1\). This proves both tail assertions, vacuously if \(\#S<2p\). QED by steps 1–2.

## 2. A carrier of finite area

Write
\[
 \Omega(A,B,C)=\mathcal T\big(A(\partial_1 B\,\partial_2 C-\partial_2 B\,\partial_1 C)\big),
 \qquad \Omega(A)=\Omega(A,A,A).
\]
For a single finite spatial block use the ordinary trace in place of \(\mathcal T\) and write \(\Omega_{\rm tr}\). The fibre can still be infinite dimensional.

**Lemma 2 (area bound).** Suppose \(0\le A\le1\) is trace class, supported on at most \(n\) spatial tiles of side \(R\), with arbitrary fibres over those sites. Suppose also that its spatial matrix vanishes for sup displacement greater than \(d'\), an integer at least \(R\). Then
\[
 |\Omega_{\rm tr}(A)|\le 1200 (d')^2\sqrt n\,\operatorname{Tr}(A-A^2).
 \tag{2}
\]
The estimate is insensitive to holes, disconnected spatial support and the diameter of that support. This replaces the squared diameter cost of putting all columns at a common anchor.

⟨1⟩1. We construct a bounded integral on oriented edges with the requisite circulation. The empty case is immediate. Surround each of the \(n\) tiles by the closed real square enlarged by \(4d'\) on all sides, taking a real square of side \(R\) to contain its lattice sites. Let \(S\) be their union, of area at most \(81n(d')^2\). For \(v^\perp=(-v_2,v_1)\) put
\[
 a(x)=\frac1\pi\int_S\frac{(x-z)^\perp}{|x-z|_2^2}\,dz,\qquad
 \alpha(x,y)=\int_{[x,y]} a\cdot dl .
\]
The segment is oriented from \(x\) to \(y\).

⟨2⟩1. The absolute integral is maximised for a disk of the same area about \(x\), by integrating the lengths in area of superlevel sets of \(1/|x-z|_2\). Thus \(|a|_2\le2\sqrt{|S|/\pi}\le11d'\sqrt n\), also bounding the absolute double integral per unit length. The field is measurable, the integral is finite, and \(\alpha\) is antisymmetric.

⟨2⟩2. On any triangle contained in \(S\), including degenerate ones,
\[
 \alpha(x,y)+\alpha(y,z')+\alpha(z',x)
   =(y-x)\wedge(z'-x),\quad v\wedge w=v_1w_2-v_2w_1 .
\]
Indeed interchange the line and area integrals by step 1.1. For a point \(z\) off the three sides the inner circulation before the factor \(1/\pi\) is zero outside and \(2\pi\) times the orientation inside. This follows by the planar curl formula, since the field has zero curl off \(z\), removing a small circle about \(z\) when inside and integrating its unit angular derivative. The three sides have zero area, and a degenerate loop cancels by line additivity. Integrating gives twice signed area, as asserted.

⟨1⟩2. The operator \(C(x,y)=\alpha(x,y)A(x,y)\) has norm at most \(400(d')^2\sqrt n\).

⟨2⟩1. Tile space now by side \(d'\). Only nine relative tile positions occur. Within any nonempty block choose \(c\) the corner of the row tile closest in each coordinate to the column tile when they differ, and either end when they agree. Then \(|x-c|_\infty,|y-c|_\infty\le d'\). For entries on the support of \(A\), the triangle through \(c\) lies inside the enlarged square about the original tile containing \(x\). Hence
\[
 \alpha(x,y)=\alpha(x,c)+\alpha(c,y)+(x-c)\wedge(y-c).
\]
The first two multipliers cost at most \(11\sqrt{2n}(d')^2\) each in operator norm, by row and column multiplication, and the wedge costs at most \(2(d')^2\) by two such products. The block of \(A\) has norm at most one. These bounds apply after restriction to the occupied sites of the original tiles.

⟨2⟩2. For each fixed displacement of tiles the blocks have disjoint row spaces and disjoint column spaces. Summing the nine norm bounds gives the assertion since \(9(22\sqrt2+2)<400\).

⟨1⟩3. Expand \(\Omega_{\rm tr}(A)\) on three sites \(x,y,z'\). The coefficient is \((y-z')\wedge(z'-x)=(y-x)\wedge(z'-x)\). All contributing triangles lie in \(S\) by the range. By step 1.2 and cyclicity each of the three edge terms gives the same trace, so \(\Omega_{\rm tr}(A)=3\operatorname{Tr}(CA^2)\). Antisymmetry gives \(\operatorname{Tr}(CA)=0\) by exchanging the two sites. Only finitely many sites and trace-class blocks occur, so the expansions and cyclic exchanges are valid even with the extra fibre. Positivity of \(A-A^2\) and step 2 now give (2). QED.

## 3. Comparing projections with two different kinds of error

We use the following elementary cutoffs. The displacement multiplier \(S_m\) is the product over coordinates of the trapezoid that equals one through distance \(m\), decreases linearly to zero at \(3m\), and vanishes thereafter. It acts on physical as well as rectangular fibre operators. Let \(f(x)\) be the cumulative distribution at \(x-1/2\) of four independent uniforms on \([-1/16,1/16]\). In particular \(0\le f\le1\), with values zero below \(1/4\) and one above \(3/4\).

**Lemma 3.** We have \(\|S_m A\|\le2\|A\|\), and any operator of spatial range \(m\) satisfies \(\|\partial_j A\|\le m\|A\|\). For a norm smooth self-adjoint family \(A\), each first derivative of \(f(A)\) has norm at most seven times that of the corresponding derivative of \(A\), in both operator norm and order two. Also \(\|f(A)-f(B)\|_2\le7\|A-B\|_2\) for bounded self-adjoint operators with order-two difference.

⟨1⟩1. In one coordinate, the trapezoid counts overlaps of centred consecutive sets of \(4m,2m\) points, divided by \(2m\), after integer translation. Both use half-integer points. Thus it is a Fourier coefficient of the product of their exponential sums, the second conjugated, divided by \(2m\). The normalised integral of the absolute product is at most \(\sqrt2\) by Cauchy–Schwarz and orthogonality. Average coordinate phase conjugations against the product kernel in both directions. The phases use the spatial coordinate on either side of any rectangular matrix. This proves the norm bound. For the derivative use the identity
\[
 x=\frac8{\pi^2}\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}
     \sin((2j+1)\pi x/2),\qquad |x|\le1 .
\]
These coefficients follow by integrating on the two linear pieces of the odd triangular wave of period four, reflected at one. Absolute convergence and Fourier uniqueness give the equality, and evaluation at one gives absolute coefficient sum one. Substitute coordinate difference divided by \(m\). Each sine multiplier costs at most one by the two phase conjugations. The zero-range case follows directly.

⟨1⟩2. The Fourier transform of \(f'\) is \(e^{-iv/2}\operatorname{sinc}(v/16)^4\), where \(\operatorname{sinc}(x)=\sin(x)/x\) with value one at zero. Its absolute integral divided by \(2\pi\) is at most \(16(1+1/3)/\pi<7\). Integrate Fourier inversion from zero to \(x\), obtaining the multiplier \((e^{ivx}-1)/(iv)\). Functional calculus gives the same formula on bounded self-adjoint operators. The Duhamel difference of the two exponentials costs \(|v|\|A-B\|_2\) in order two, and likewise in operator norm. Differentiating gives the derivative bounds, with the same argument under coordinate phases. Mixed derivatives through order three follow by dominated convergence since \((1+v^2)|\widehat{f'}(v)|\) is integrable. For derivatives in order two the same proof applies to products with at least one differentiated factor in order two. QED by steps 1–2.

Hereafter use an integer \(R\ge55000\). A spatial range always refers to sup distance. Write \(P_c=S_{6R}P\). Then
\[
 \|P_c-P\|_2,\ \|\partial_j(P_c-P)\|_2\le R^{-10}.
 \tag{3}
\]
Indeed the squares are at most \(4\cdot200008\sum_{a>6R}a^3 e^{-.002a}\le24\cdot200008(1-e^{-.001})^{-4}e^{-.006R}\), by counting one-norm shells and \(a^3\le6\binom{a+2}3\). Multiply by \(R^{20}\), decreasing on this range after the exponential factor, and use \(1-e^{-.001}>.0005\), \(e^{330}>10^{140}\) and \(55000^{20}<10^{95}\).

**Lemma 4 (smooth comparison).** Suppose \(D\) maps physical sites covariantly to a space of sites with a separable fibre, \(D^*D=P\), \(G=DD^*\). Suppose \(B\) is a rectangular operator of range \(3R\), norm at most two, and \(Y\) is positive on the target, of range \(6R\), norm at most four. All have finite order-two norm. Let \(w>0\), and assume
\[
 \begin{split}
 &B-D=E_1+E_2,\qquad Y-G=F_1+F_2,\\
 &\|E_1\|+\|F_1\|\le1/16,\qquad
 \sqrt2\|E_2\|_2+\|F_2\|_2+R^{-10}\le 30\sqrt w .
 \end{split}
 \tag{4}
\]
Then
\[
 |\mathfrak c(P)-2\pi i\Omega(f(Y))|
       \le 10^{-3}+ 2\cdot10^{14}R^2 w,\qquad
 \mathcal T(f(Y)-f(Y)^2)\le 10^4 w .
 \tag{5}
\]
If \(F_1=0\), put \(q(x)=[x(3-x)^2/4]^2\). In (5) one may instead use \(q(Y)\), of range \(36R\), with constants \(3\cdot10^{14},\ 15000\) in place of \(2\cdot10^{14},\ 10^4\).

⟨1⟩1. Rotate on the physical plus target space. For \(0\le\theta\le\pi/2\), abbreviate \(c'=\cos\theta,\ s'=\sin\theta\), and set
\[
 M_\theta=\begin{pmatrix}(c')^2 P_c&c's' B^*\\c's'B&(s')^2 Y\end{pmatrix},
 \qquad Z_\theta=f(M_\theta).
\]
Let \(N_\theta\) use \(P,D,G\) instead of \(P_c,B,Y\). It is a projection, being the product of the column \((c'P,s'D)^{\mathsf t}\) with its adjoint, using \(DP=D\). By (3)–(4) the difference from this projection is a sum of an operator of norm at most \(1/16\) and one of order-two norm at most \(30\sqrt w\). All blocks of \(M_\theta\) are smooth in coordinate phase because they have finitely many displacement diagonals.

⟨2⟩1. Let \(L_\theta=\mathbf1_{[1/4,3/4]}(M_\theta)\). It has finite trace since it is at most \(16M_\theta^2\). On its range the distances to zero and one are at least \(1/4\), whence
\[
 \|(M_\theta-N_\theta)L_\theta\|_2\ge\tfrac14\sqrt{\mathcal T(L_\theta)} .
\]
Indeed split the output with \(N_\theta\) and its complement. In the first squared trace cycle \((1-M_\theta)^2 L_\theta\) against \(N_\theta\), and in the second cycle \(M_\theta^2 L_\theta\) against its complement. Both products have the required lower bound by positivity. Subtract the operator-norm error, obtaining \(\sqrt{\mathcal T(L_\theta)}\le160\sqrt w\). Thus \(\mathcal T(Z_\theta-Z_\theta^2)\le6400 w\). This step keeps the order-two error separate from a small operator-norm error, irrespective of how much trace the latter carries.

⟨2⟩2. By Lemma 3, \(\|\dot M_\theta\|\le10\) and \(\|\partial_j M_\theta\|\le(36+6+24)R\), using the norm of the off-diagonal block pair. Therefore \(\|\dot Z_\theta\|\le70\), \(\|\partial_j Z_\theta\|\le462R\). All these derivatives are in order two by finite range before composition and Lemma 3 afterwards. The same holds for \(Z_\theta\) since \(f(0)=0\).

⟨1⟩2. Variation of the marker costs only the trace in the transition interval.

⟨2⟩1. The form \(\Omega(A,B,C)\) is cyclic for the smooth factors here. Integrate one derivative by parts in each term using invariance of the trace under phase conjugation and cyclicity. The mixed derivatives cancel since the two phases commute. All such products have at least two order-two factors, so the trace product rule follows by Cauchy–Schwarz. This gives
\[
 \frac{d}{d\theta}\Omega(Z_\theta)
     =3\Omega(\dot Z_\theta,Z_\theta,Z_\theta).
\]

⟨2⟩2. Each of the three differentiated factors in the last trace has zero compression to either one of the two spectral sets below \(1/4\) and above \(3/4\) of \(M_\theta\). Indeed the Duhamel derivative in Lemma 3 acts on the differentiated input by the divided difference of \(f\) under left and right multiplication by \(M_\theta\), with \(f'\) on coincident energies. This follows by the commuting spectral actions on the trace Hilbert space, first on the exponentials in that proof and then by absolute integration. To justify the actions, spectral projections act on either side by commuting orthogonal projections, strongly countably additive by dominated convergence on squared column sums for bounded order-two kernels, and by adjunction and completion. Both divided differences on the indicated squares vanish.

⟨2⟩3. Removing \(L_\theta\) in all three intervening positions therefore leaves zero trace, since a product of three off-diagonal matrices is off diagonal in the remaining two sectors. Telescope the insertion of \(1-L_\theta\) into those three positions. Each difference term contains \(L_\theta\), hence costs at most \(\mathcal T(L_\theta)70(462R)^2\) by cycling it to the front. There are two coordinate orders and the variation factor three. Integration and the marker factor give
\[
 2\pi|\Omega(f(Y))-\Omega(f(P_c))|
 \le 2\pi(\pi/2)\cdot18\cdot 70\cdot462^2\cdot160^2 R^2 w
 <2\cdot10^{14} R^2 w .
\]

⟨1⟩3. The starting endpoint costs less than \(10^{-3}\). By Lemma 3, \(\|f(P_c)-P\|_2\le7 R^{-10}\), \(\|\partial_j f(P_c)\|\le252 R\). Telescope the three factors of \(\Omega\) and use cyclicity to place each difference first. The same cyclic identity for \(P\) follows by replacing it with \(S_mP\) and taking \(m\to\infty\). The derivatives converge in order two by the envelope, and uniformly bounded undifferentiated factors converging in order two converge against a product of order-two factors by first approximating the latter by bounded factors. For either derivative of \(P\) in a telescoped term replace it by that of \(P_c\) with order-two error \(R^{-10}\), using (3). The other derivative has order-two norm at most \(253R\) in this physical sector, and the difference of the two positive contractions has norm at most one. Thus the marker error is at most \(12\pi[7R^{-10}(252R)^2+2R^{-10}\cdot253R]<10^{-3}\). This gives (5) with steps 1–2.

⟨1⟩4. If \(F_1=0\), then \(\|Y-G\|_2\le30\sqrt w\), so
\[
 \mathcal T\min(Y^2,(1-Y)^2)\le900 w .
\]
Use scalar functional calculus for the minimum. The inequality follows from the same split against \(G,1-G\) as in step 1.1. On \([0,4]\), \(a'=x(3-x)^2/4\) is nonnegative and \(1-a'=(1-x)^2(4-x)/4\ge0\). Hence \(0\le q\le1\) and both \(|q-f|,q(1-q)\) are at most \(16\min(x^2,(1-x)^2)\). Indeed on the central interval the majorant is at least one, at the lower end use \(q\le81x^2/16\), and at the upper end \(1-q\le2(1-x)^2\). Thus the trace defect and the trace norm of the difference from \(f(Y)\) cost at most \(14400w\) each. The polynomial has range \(36R\), and its derivatives have norm at most \(36R\) by Lemma 3, while those of \(f(Y)\) have norm at most \(168R\). A cyclic telescoping as before costs at most \(12\pi(168R)^2\cdot14400 w<10^{14}R^2w\). This proves the polynomial assertion. QED by steps 1–4.

## 4. Random components of the lifted band

Put \(R\ge55000\) and \(12\le p\le R\), both integers, and take a frequency scale parameter
\[
 T_0\ge T_{p,R}:=2^{43}pR^2(2^{140}p^3R^2)^{1/(p-1)} .
 \tag{6}
\]
Let \(a\) be any bounded real function supported in \([-1/2,1/2]\) with \(\int a^2=1\). For a real \(u_0\) define a map into sites with fibre \(L^2(\mathbb R,dz)\) by
\[
 (D\psi)(z)=a(z-T_0K)U(u_0)P\psi,\qquad G=DD^* .
\]
For any such rectangular map \(V'\) put
\[
 \mathcal B_R(V')=\mathbb E\sum_{|x|_\infty>R}\int |V'(x,z;o)|^2\,dz .
\]

**Theorem 5 (two leakage bounds).** For every covariant map \(D'\) of norm at most one with \(\|D'-D\|\le 2^{-16}\),
\[
 \mathcal B_R(D')\ge\frac{10^{-16} h_I}{pR^2}.
 \tag{7}
\]
For the exact lift there is the stronger bound
\[
 \mathcal B_R(D)\ge\frac{10^{-16} h_I}{\sqrt p\,R^2}.
 \tag{8}
\]
No uniform operator approximation to the evolution by a finite-range matrix is assumed.

⟨1⟩1. By spectral integration \(D^*D=P\), and \(G\) is the projection with kernel \(a(z-T_0 K)a(z'-T_0 K)P\). Indeed the first identity is the squared integral on vector spectral measures. The kernel identity follows by Fubini against compactly supported simple functions, then by bounded extension. Spectral calculus and separability give measurability. The kernel vanishes for \(|z-z'|>1\). For the support of the fibre only intervals \([j,j+1)\) meeting \(T_0 I+[-1/2,1/2]\) in positive length matter, at most \(3T_0+3\le5T_0\) since each \(|I|<3\).

⟨2⟩1. Use a uniform shifted tiling by squares of side \(6R\) and form vertices \(v\) consisting of a spatial tile and one of the unit frequency intervals. Use all integer frequency indices, and the sup metric in the three indices. Let \(L_v\) project onto the vertex and \(N_v\) onto its closed one-neighbourhood, including itself. The weight
\[
 a_v=\operatorname{Tr}L_vG L_v
   =\sum_{x\text{ in tile}}\int_I\left(\int_j^{j+1} a(z-T_0 E)^2\,dz\right)d\mu_x(E)
\]
is finite and at most \((6R)^2\) by the squared row norm of \(D\). The weights in parentheses sum to one on the band and vanish unless \(T_0 E\in[j-1/2,j+3/2]\). For sums of vertex or block traces per site, take the expectation with grid anchored at zero, sum over all frequency indices of that tile and divide by \((6R)^2\). This agrees with the trace convention by averaging the uniform offset and translating. One may charge terms at either end of a block by the same nonnegative transport.

⟨2⟩2. A vertex is active if \(a_v\ge 1/54\). Connect active vertices at distance at most three. For each connected component take its one-neighbourhood as a group. Distinct groups have distance at least two by the triangle inequality. Call a group good if the component has fewer than \(n=108p\) active vertices. Good groups contain at most \(27n\) vertices and have index diameter at most \(3(n-1)+2\le3n\). Call vertices in the other groups bad, and vertices in no group inactive exterior vertices. Denote the union projections of the last two classes by \(L_{\rm b},L_{\rm e}\). The group selection is covariant and measurable by finite path tests for at least \(n\) connected vertices, also in infinite components.

⟨1⟩2. The mean trace per site on bad vertices satisfies
\[
 \Delta=\mathcal T(L_{\rm b}G L_{\rm b})\le2^{-95}/(p R^2).
 \tag{9}
\]

⟨2⟩1. Fix a candidate vertex and the grid only. If it is bad, a connected set of exactly \(n\) active vertices grows from a vertex within distance one, by successive addition of neighbours. There are at most 27 choices of start. Traverse a spanning tree from this start, returning along each edge once, and pad by stationary steps to \(216p\) steps of sup length at most three. This also handles a start in an infinite component.

⟨2⟩2. For each fixed start, partition the *spatial tile indices* into coarse cells of side 648, using a fixed grid. In each of \(p\) stretches of 216 steps the path stays within the nine coarse cells about its starting cell. The next starting cell can be only one of these nine. There are at most \(9^p\) deterministic lists, covering for each list a spatial set \(S\) of at most \(9p(648\cdot6R)^2\) sites. Include the candidate tile, already covered since its distance from the start is at most one. For the frequency part take all indices within \(3n\) of the start, covering the candidate too. The full union of enlarged energy intervals has length at most \((6n+2)/T_0\le650p/T_0\). Denote its hull by \(D''\).

⟨2⟩3. For each such deterministic choice, put \(Z=\operatorname{Tr}\chi_S\mathsf P_{D''}\chi_S\). The sum of the \(n\) vertex traces is bounded above by \(Z\) by step 1.1, even for many vertices at the same spatial tile. Thus the event for this list requires \(Z\ge n/54=2p\), and on this event the candidate weight is also bounded by \(Z\). The trace-tail bound in (1), summed over the lists and starts **before** any stochastic conditioning on a successful path, gives
\[
 \mathbb E[a_v\mathbf1_{v\ {\rm bad}}]
 \le27p\left(2^{43}pR^2/T_0\right)^p .
\]
Indeed \(9\cdot7\cdot650\cdot9\cdot(648\cdot6)^2<2^{43}\) and \(\pi W<7\). This bound does not use independence of vertex weights. Sum over the at most \(5T_0\) nonzero candidate indices, divide by the tile area, and use (6):
\[
 \Delta\le4p(T_0/R^2)(2^{43}pR^2/T_0)^p
 \le 2^{45}p^2/(2^{140}p^3R^2)=2^{-95}/(pR^2).
\]
We use the last bound \(2^{-95}/(pR^2)\) in what follows.

⟨1⟩3. Set \(\delta=\|D'-D\|\), \(e_0=\mathcal B_R(D')\), \(B=S_R D'\). By Lemma 3, \(B\) has norm at most two and range \(3R\). Write
\[
 B-D=(D'-D)+(B-D').
\]
The first term costs \(\delta\) in operator norm and the second at most \(\sqrt{e_0}\) in order two by the displacement multiplier. In the rest of this proof a pair \((b_1,b_2)\) of bounds means the operator is written as a sum with those respective costs. Such pairs add, and multiplication by a bounded operator on either side scales each cost by its norm. In particular \(G-BB^*\) has bounds \((3\delta,3\sqrt{e_0})\) by telescoping.

⟨2⟩1. Put \(L=\sum_v(1-N_v)G L_v\), the far blocks of \(G\). It has bounds
\[
                 (90\delta,3\sqrt{e_0}).
\]
Indeed its blocks are exactly the part of \(G-BB^*\) with spatial index distance greater than one and frequency index distance at most one, by the respective ranges of the two operators. Retaining frequency distance at most one costs at most three in operator norm by summing three block diagonals. Removing the nine near spatial diagonals costs at most ten. In order two the combined deletion costs at most one, by summing squared entries in bases adapted to the grid. These operations are covariant under translation of the grid.

⟨2⟩2. The inactive exterior columns \(G L_{\rm e}\) have bounds \((1080\delta,9\sqrt{e_0})\). This assertion needs a bound on the **operator** contribution of the exterior, since an error small in operator norm can have excessive total trace. For an exterior vertex \(v\), \(N_v G N_v\) has trace at most \(27/54=1/2\), hence norm at most \(1/2\). Write \(C_v=(1-N_v G N_v)^{-1}\), norm at most two. The projection identity \(G^2=G\) gives
\[
 G L_v=L L_v+N_v C_v N_v G L L_v .
 \tag{10}
\]
Indeed the near part \(N_v G L_v\) equals \(N_v G N_v G L_v+N_v G L L_v\), and \(C_v\) commutes with \(N_v\). For an arbitrary bounded matrix \(L'\), the sum of the second terms with \(L'\) in place of \(L\) has norm at most \(2\sqrt{27}\|L'\|\). Its output pieces overlap at most 27 times, and the inputs \(L_v\) are disjoint, so Cauchy–Schwarz on the output at each vertex gives this claim and strong convergence on vectors. In order two the cost is at most two by disjoint input columns. Adding the first term proves the assertion, since \(1+2\sqrt{27}<12\). The random coefficients of (10) remain fixed when splitting \(L\) into its two errors.

⟨2⟩3. For each good group \(S'\) write \(L_{S'}\) for its vertex projection. Define the block compression \(\mathcal E(A)=\sum_{S'}L_{S'} A L_{S'}\), zero on the remaining vertices. It contracts both norms, by disjoint blocks and by squared entry sums. Write \(L_{\rm g}=1-L_{\rm b}-L_{\rm e}\). By (9), \(G L_{\rm b}\) costs \((0,\sqrt\Delta)\). Therefore
\[
 G-L_{\rm g}G L_{\rm g}
 \quad\text{costs}\quad (2160\delta,18\sqrt{e_0}+2\sqrt\Delta)
\]
by telescoping and adjunction. The difference \(L_{\rm g}G L_{\rm g}-\mathcal E(G)\) consists of far blocks between distinct good groups. Thus it equals \(L_{\rm g}L L_{\rm g}-\mathcal E(L)\), with bounds \((180\delta,3\sqrt{e_0})\), using disjoint entry deletion for the second cost. Consequently
\[
 Y=\mathcal E(BB^*)\quad\text{satisfies}\quad
 Y-G\quad\text{with bounds}\quad (2343\delta,24\sqrt{e_0}+2\sqrt\Delta).
 \tag{11}
\]
It is positive, of norm at most four, with spatial range \(6R\) because all the block projections commute with spatial coordinates. Its order-two norm is finite by contraction and the physical domain trace of \(B^*B\). The same facts ensure finite order-two norms of all the differences whose traces are used. The operator parts are also in order two when defined by subtraction in these decompositions.

⟨1⟩4. Apply Lemma 4 with \(w=e_0+\Delta+R^{-20}\). Indeed \(2344\delta\le2344\cdot2^{-16}<1/16\), and the sum of the coefficients in the second bound of (4) is less than 30. If \(D'=D\), the first parts of the error decompositions vanish. Good groups are finite sets of vertices. Their compressions of \(BB^*\) are trace class almost surely by the finite mean trace, first on each vertex and then by countable intersection. On each good group both \(f(Y)\) and \(q(Y)\) are trace class by the same observation and their scalar bounds by a constant times \(Y\). Their derivatives split into the same blocks. All traces per site can thus be computed by assigning each good group's trace to a representative vertex, for example the lexicographically first, and averaging per site. This follows by nonnegative transport for positive quantities. For the curvature, the absolute diagonal sum per site is integrable by two order-two derivatives and a bounded factor. Thus transport applies also to the signed traces.

⟨2⟩1. In a good group subtract its anchor coordinates from \(X_1,X_2\). On this group their moduli are at most \((3n+1)6R\le2000pR\). Put \(A=f(Y)\) there. The trace identity of Lemma 2 step 3 also holds for \(\alpha(x,y)=x\wedge y\) in the translated coordinates without any range requirement. Here the edge matrix is \(X_1 A X_2-X_2 A X_1=X_1[A,X_2]-X_2[A,X_1]\), with norm at most \(2\cdot2000pR\cdot168R\) by Lemma 3. Thus
\[
 2\pi|\Omega(f(Y))|\le
  2\pi\cdot3\cdot4000pR\cdot168R\cdot10^4 w .
\]
The trace defect is positive, and the sum over groups used (5).

⟨2⟩2. For the exact lift apply (2) to \(q(Y)\) on tiles of side \(6R\), with \(d'=36R\) and at most \(27n=2916p\) tiles. This gives
\[
 2\pi|\Omega(q(Y))|\le
 2\pi\cdot1200\cdot36^2 R^2\cdot54\sqrt p\cdot15000w .
\]
The gain here is geometric. An enclosing square for a chain of tiles could have area quadratic in the count.

⟨1⟩5. Combining with (5), both bounds read
\[
 h_I\le10^{-3}+10^{15} R^2 p^\gamma(e_0+\Delta+R^{-20}),
 \qquad \gamma=1\text{ in (7)},\quad \gamma=1/2\text{ in (8)}.
\]
Here \(10^{15}R^2p^\gamma(\Delta+R^{-20})\le10^{15}(2^{-95}+R^{-17})<10^{-3}\). Solving gives (7)–(8) with room. QED by steps 1–5.

## 5. Shifted ordinary windows

Put \(P_R^{I}(u)=\mathbb E\sum_{|x|_\infty>R}|(U(u)P)(x,o)|^2\), and write \(P_R(u/J)\) for the corresponding unfiltered escape. For \(\gamma\in\{1,1/2\}\) set
\[
 k_1(r)=16,\qquad k_{1/2}(r)=\lceil50+2\log_2 r\rceil,\qquad
 L_{p,r,\gamma}=32 k_\gamma(r) T_{p,r}.
\]

**Theorem 6 (shifted windows).** For \(R\ge55000\) and \(12\le p\le R\) integers, and **every real interval** \(\mathcal V\) of length \(L\), one has
\[
 \begin{array}{ll}
 L\ge L_{p,R,\gamma}:&
 \displaystyle\frac1L\int_{\mathcal V}P_R^{I}(u)\,du
       \ge \frac{10^{-16} h_I}{4p^\gamma R^2},\\[2mm]
 L\ge L_{p,5R,\gamma}:&
 \displaystyle\frac1L\int_{\mathcal V}P_R(u/J)\,du
       \ge \frac{10^{-19}}{p^\gamma R^2}.
 \end{array}
 \tag{12}
\]
For an exponential mean of scale \(L\) from any starting time in either direction divide the corresponding lower bound by \(e-1\).

⟨1⟩1. A fixed cutoff in time suffices for (7). For \(k=k_\gamma(R)\) let \(a\) be the convolution of \(\mathbf1_{[-1/4,1/4]}\) and \(k\) uniform probability densities on \([-1/(4k),1/(4k)]\), divided by the convolution's \(L^2\) norm. The unnormalised function has integral \(1/2\), support in \([-1/2,1/2]\), and hence norm at least \(1/2\). In the convention \(\widehat a(v)=\int e^{-ivx}a(x)dx\),
\[
 |\widehat a(v)|\le\min(1,4/|v|)\min(1,4k/|v|)^k,\qquad
 \int_{|v|>8k}|\widehat a(v)|^2\frac{dv}{2\pi}\le4^{-k}.
 \tag{13}
\]
Use the sinc factors and integrate \(16/v^2\) on this tail. The full integral is one by Plancherel.

⟨2⟩1. Take \(T_0=T_{p,R}\). The Fourier transform of \(D\) in the extra variable, using measure \(dv/(2\pi)\) on the output, is
\[
                \widehat a(v)U(u_0+T_0v)P .
\]
Fubini on finite complex spectral measures gives this sign from translation of the filter. Orthogonal restriction to \(|v|\le8k\) there, followed by inverse Fourier transform, gives a contraction \(D'\) with \(\|D-D'\|\le2^{-k}\). This uses the squared integral on arbitrary input vectors, uniformly over disorder. In particular (7) applies even at \(k=16\). Its left side is
\[
 \mathcal B_R(D')=\int_{|v|\le8k} P_R^{I}(u_0+T_0 v)|\widehat a(v)|^2\frac{dv}{2\pi}
\]
by Plancherel and Tonelli.

⟨2⟩2. In the case \(\gamma=1/2\) apply (8) to the full transform instead and subtract the tail cost \(4^{-k}\le 2^{-100} R^{-4}\), less than half the right side of (8) since \(p\le R\). Thus in either case the restricted integral is at least \(10^{-16} h_I/(2p^\gamma R^2)\) uniformly in \(u_0\). Average \(u_0\) over the middle half of \(\mathcal V\). For \(L\ge32kT_0\) the resulting time density has support in \(\mathcal V\), with maximum at most \(2/L\). This proves the first line of (12).

⟨1⟩2. To pass to the unfiltered launch let \(U_{\le R},P_{\le4R}\) retain only those displacements. The first operator has norm at most \((2R+1)^2\) by counting the bounded displacement diagonals. The product has range at most \(5R\), and
\[
 UP-U_{\le R}P_{\le4R}=(U-U_{\le R})P+U_{\le R}(P-P_{\le4R}).
\]
By the shell estimate of (3) with \(4R\) in place of \(6R\), the squared order-two norm of \(P-P_{\le4R}\) is at most \(R^{-14}\). Indeed \(55000^{14}<10^{67}\), \(e^{220}>10^{94}\) and the polynomial times exponential decreases from this onset. Consequently
\[
 P_{5R}^I(u)\le2P_R(u/J)+162R^{-10}.
\]
The last error is less than \(10^{-20}/(p^\gamma R^2)\) since \(p\le R\) and \(162\cdot55000^{-7}<10^{-20}\). Apply the first line at \(5R\), with the same \(p\), to get the second. There is no summation of probabilities of coherent packets.

⟨1⟩3. For the exponential density \(L^{-1}e^{-v/L}\) on \(v\ge0\), partition into intervals \([jL,(j+1)L]\) and use the minimum density on each after translation or reflection. Sum \(\sum_{j\ge0}e^{-j-1}=1/(e-1)\). QED by steps 1–3.

**Corollary 7 (loss trades).** With
\[
 p_R'=\lceil 200+4\log_2(5R)\rceil,\qquad C_*=2^{58},
\]
a sufficient site horizon in (12) is \(C_* R^2 p_R'\) at loss \(p_R'\), or \(C_* R^2(p_R')^2\) at loss \(\sqrt{p_R'}\), keeping the factor \(10^{-19}\). At **fixed** integer \(p\ge12\), the first horizon is exactly
\[
 C(p)R^{2+2/(p-1)},\qquad
 C(p)=512\cdot2^{43}\cdot25p\,(25\cdot2^{140}p^3)^{1/(p-1)} .
 \tag{14}
\]
In particular each fixed exponent strictly greater than two suffices without logarithmic loss of mass.

For \(q>2\), put \(p_L'=\lceil200+4\log_2(5L)\rceil\) for \(L\ge1\), and let \(a_1=1,\ a_{1/2}=2\). If \(Y_L=\sqrt{L/(C_*(p_L')^{a_\gamma})}\ge55000\) then
\[
 \frac1L\int_{\mathcal V}\sum_x |x|_2^q p_{u/J}(x)\,du
 \ge\frac{10^{-19} 2^{2-q}C_*^{-(q-2)/2} L^{(q-2)/2}}
           {(p_L')^{\gamma+a_\gamma(q-2)/2}} .
 \tag{15}
\]
Thus any common scaling with moment upper exponents \((q-a)/z\) for fixed finite \(a\), \(z>0\), along an unbounded sequence of positive orders requires \(z\le2\). This applies to ordinary means from zero, exponential means and uniform eventual instantaneous upper estimates.

⟨1⟩1. Write \(x=\log_2(5R)\). Then \(p_R'\le R\) at the onset and thereafter by differentiation of the continuous upper bound \(201+4x\). Also \(140+3\log_2(201+4x)+2x\le199+4x\), true at zero and preserved by the derivatives. In (6) at \(5R\) the root factor is therefore at most two. Use \(k_{1/2}(5R)\le p_R'\), \(512\cdot2^{44}\cdot25<2^{58}\), and (12). For fixed \(p\) substitution gives (14). Given \(\varepsilon>0\), take \(p=\max(12,1+\lceil4/\varepsilon\rceil)\), \(R\ge\max(55000,p,C(p)^{2/\varepsilon})\). This suffices at length \(R^{2+\varepsilon}\).

⟨1⟩2. Use \(R=\lfloor Y_L\rfloor\), so \(p_R'\le p_L'\). Multiply the site bound by \(R^q\), using \(R\ge Y_L/2\) on the remaining power \(q-2\). This proves (15), and the exponential version follows as in Theorem 6. All moments are finite at each time. In the interaction picture of the diagonal the hopping generator is strongly continuous, bounded by four and of range one. Iterating its integral equation gives terms bounded by \((4|u|)^n/n!\), by the ordered simplex volume, with the same bound on the remainder starting with a unitary factor. The integral equation follows on the common domain by differentiation, then on all vectors by density. Thus an entry at one-norm distance \(j\) is bounded by \(\sum_{n\ge j}(4|u|)^n/n!\le e^{4e|u|-j}\). Up to \(8e(1+|u|)\) use the total probability one, and beyond it use \(4\sum_{j\ge1}j^{q+1}e^{-j}<\infty\), giving polynomial growth sufficient also for exponential integration.

⟨1⟩3. The lower logarithmic growth exponent of the mean is at least \((q-2)/2\) since \(\log p_L'/\log L\to0\). An eventual instantaneous upper bound with a smaller positive exponent would give the same upper exponent in the ordinary mean by integration. Hence \((q-2)/2\le(q-a)/z\) along the stated sequence. Divide by \(q\) and take the limit to obtain \(z\le2\). QED.
