# Hall changes and energy-resolved escape on the magnetic plane

Campaign 6, Hall chapter. All new derivations are working drafts, unrefereed.

## What is counted

* **Derived here.** The two strip indices are \(+1,-1\) in order of increasing energy. Their increments from and back to the trivial exterior are \(+1,-2,+1\). The absolute variation on regular cuts is a positive multiple of four or infinity. Three disjoint regions must contain exceptions. Four exceptional points, if there are exactly four, would have signs \(+1,-1,-1,+1\).
* **Derived here.** An index change of magnitude \(k\) between the certified cuts costs \(k/(250\max(R,55000)^2)\) in plateau escape. In particular \(P_R(\infty)\ge 2/(125\max(R,55000)^2)\). Four disjoint energy sectors retain quantitative bounds even if both central changes occur at zero. The general variation bound uses a separate radius limit at fixed cuts.
* **Derived here.** At the stated coupling, exponential regularity for mean spectral total variation, for the mean time supremum and for plateau escape agrees with the pointwise fractional-moment condition. It is equivalent to passing a single finite-square probability test or a single shrinking-window plateau test in §7. The local second-moment regular set contains this open set. The five-site conditional mean spectral measure also has an explicit positive density lower bound everywhere in the sense of (7.9).
* **Conditional.** The one-sided current test and an independent finite Gaussian box test below give sufficient conditions for splitting. No pass in the middle is asserted. An upper bound on variation and exclusion of extended or inactive exceptional components are independent issues.
* **Refuted with scope.** One pinching supports all finite multiples of four as Hall variations with only isolated unit jumps, and also supports infinite variation. They have nonlocal hopping. The four-point statement and the scaling conjecture for the specified nearest-neighbour operator remain **open**.

The signed zero calculation follows [B1 §1](../proofs/B1.md) with the independent determinant check of [B2 §5](../proofs/B2.md). Sections 2–3 develop the local moment criterion. Section 4 uses a weighted frame calculation in place of the rotation in B1 §4. The distinction between transport regions and jumps, and the finite test, use B2 §§1–8 and 12. The auxiliary construction extends B1 §§7–9 to all variations, including infinity, on one family of rays. All arguments used from the two drafts are given below.

### Setting and inputs

Use hopping units, \(K=-A_\phi+\lambda V\) on \(\ell^2(\mathbb Z^2)\), \(\phi=2\pi/3,\ \lambda=1/5\). Forward hopping entries of \(K\) are \(-1,-e^{i\phi x_1}\) and \(V=\operatorname{diag}(v_x)\) with independent standard real Gaussians of density \(\rho(t)=Me^{-t^2/2}\), \(M=1/\sqrt{2\pi}\). The real multiplication operator on its maximal domain is self-adjoint by scalar inversion off the real axis. The hopping is a bounded self-adjoint perturbation of norm at most four by row and column sums. Write \(\mathsf P_I=\mathbf1_I(K)\), \(\omega_{xy}(I)=\mathsf P_I(x,y)\), \(\mu_y=\omega_{yy}\), \(\mathcal T(B)=\mathbb E B(o,o)\), \(B_R=\{|x|_\infty\le R\}\) and
\[
 \Pi_I(x,o)=\mathbb E\sum_{e\in I}|\mathsf P_{\{e\}}(x,o)|^2,\quad
 D_R(I)=\mathcal T(\mathsf P_I)-\sum_{x\in B_R}\Pi_I(x,o),\quad P_R(\infty)=D_R(\mathbb R).
\]
The sum is over atoms. All radii are nonnegative integers unless specified. The plane comes first. This escape includes missing atomic mass.

The following inputs are the statements of [REVIEW58 §6](../../REVIEW58.md) within [PENDING5](../../../../consolidation/audit/PENDING5.md). All later A-numbers refer to this list.

* `me-spectral` A1 gives strong resolvent convergence of open squares, cyclicity on bounded covariant kernels, and \(\mathbb E\mu_y(I)\le W_0|I|\) with \(W_0=M/\lambda=5/\sqrt{2\pi}<2\). It gives the site time-mean formula. For the individual-time interpretation at fixed radius one may use `mt-gaplaw` A13, unnecessary for the inequalities.
* `me-gap` A2 and `me-certificate` A4 give for every \(y\) and \(\eta\ne0\)
\[
 \sum_x e^{w|x-y|_1}\mathbb E|(K-E-i\eta)^{-1}_{xy}|^{2/3}\le B.
 \tag{0.1}
\]
The parameters and clean bands used below are those of A2, A4. A4 is computer-assisted, subject to the verification limits of REVIEW58 §0.
* `me-moments` A3 gives the cut envelope \((B+4)e^{-w|x-y|_1}\) in mean absolute value at any cut satisfying (0.1), \(B\ge1,\ 0<w\le1/10\). On a bounded interval \(I\) with the estimate uniform and \(\lambda>0\), it gives pure point type there and \(\mathbb E|\omega_{xy}|(I)\le 2M\lambda^{-1/3}|I|B e^{-w|x-y|_1}\). At positive coupling the atoms are almost surely simple without a localisation hypothesis.
* `mk-marker` A5 supplies the integer formula, orthogonal additivity and equality with the clean cut along the uniform certified coupling path in the exponential case. Its extension in §2 is proved here.


## 1. The oriented index

Write \(g=(1+\sqrt3)/2,\ \epsilon=3/1000,\ b=2+\sqrt3\), \(P(E)=\mathsf P_{(-\infty,E]}\). Put \(C(E)=\mathfrak c(P(E))\) where the dictionary envelope holds. Write \(T_a|x\rangle=e^{i\phi a_1x_2}|a+x\rangle\) for the dictionary magnetic translations. No inference uses a spectral gap of \(K\).

**Proposition 1.** On the entire closed strips \(|E+g|\le\epsilon\) and \(|E-g|\le\epsilon\) the values of \(C\) are respectively \(+1\) and \(-1\). On \(|E|\ge b\) the value is zero. On the three closed intervals
\[
 I_-=[-b,-g-\epsilon],\qquad I_0=[-g+\epsilon,g-\epsilon],\qquad I_+=[g+\epsilon,b]
\]
the markers of the interval projections are \(1,-2,1\), respectively. The same holds for any \(0<\lambda\le201/1000\). Inputs are `me-spectral` A1, `me-gap` A2, `me-moments` A3, `me-certificate` A4 and `mk-marker` A5.

⟨1⟩1. It suffices to calculate the clean lower strip.

⟨2⟩1. On either strip A4 gives the fractional-moment estimate with \(w=1/500,\ B=100000\) for the full path from zero. On the exterior the distance to the clean spectrum is at least one by A4, so A2 gives \(w=1/500,\ B=18000\). By A3 the envelopes of the cuts have prefactors \(B+4\). By A5 the markers equal their clean values at each cut. The exterior clean projections are \(0,1\), both of marker zero.

⟨2⟩2. Let \(\Gamma|x\rangle=(-1)^{x_1+x_2}|x\rangle\). Then \(K(-v)=-\Gamma K(v)\Gamma\), since every hop crosses parity and diagonal multiplication commutes with \(\Gamma\). The multiplication domain \(\{\psi:\sum_x |v_x\psi_x|^2<\infty\}\) at positive coupling is invariant under both operations, and the hopping has norm at most four by the row and column sums. For each fixed \(E\), A1 gives \(\mathbb E\mu_y(\{E\})=0\) at every \(y\). Positivity and the countable basis give \(\mathsf P_{\{E\}}=0\) almost surely. Thus
\[
 P(-E;-v)=1-\Gamma P(E;v)\Gamma \quad\text{almost surely}.
\]
The same identity holds for clean cuts in gaps. Functional calculus here is measurable by open restrictions and A1, or by bounded continuous approximation of the half-line indicator.

⟨2⟩3. The law of \(-v\) equals that of \(v\). The diagonal phases cancel in every closed product of the absolutely convergent A5 marker series. The conjugated projection is covariant since translating \(\Gamma\) only introduces a scalar sign. A5 additivity with the complement now gives \(C(-E)=-C(E)\) wherever either cut has the envelope, with the envelope on the reflected cut following from the identity. For a bounded interval between two such deterministic cuts A1 permits either endpoint convention. The interval projection is the difference of the nested cuts, with summed envelopes. A5 additivity gives the difference of the indices. These statements require no common exceptional null set for all real cuts.

⟨1⟩2. The clean lower cut reduces to the curvature of a line over a two-torus.

⟨2⟩1. Write \(x=(3n+r,m)\), \(0\le r\le2\). Use \(\widehat\psi_r(k,l)=\sum_{n,m}e^{-i(nk+ml)}\psi(3n+r,m)\) with normalized Haar measure on \(0\le k,l\le2\pi\). This is unitary by the Fourier orthonormal basis, first on finite sequences and then by completion. The shift from \(r=2\) into \(r=0\) carries \(e^{-ik}\), and a forward vertical hop carries \(e^{-il+i\phi r}\). Thus the clean fibre is
\[
 L(k,l)=\begin{pmatrix}d_0&-1&-e^{-ik}\\ -1&d_1&-1\\-e^{ik}&-1&d_2\end{pmatrix},
 \qquad d_r=-2\cos(l-2\pi r/3).
\]
Its projection \(p\) below the lower strip is smooth and periodic by a fixed contour around the lowest A4 band. Indeed every fibre spectral point belongs to the plane spectrum by testing its eigenvector on shrinking momentum balls and using continuity. Hence the clean separation from the strip holds uniformly. The projection rank is constant by integer continuity and is one at \((\pi,\pi)\) by the eigenvalues \(-2,1-\sqrt3,1+\sqrt3\) there (the trace is zero and \(\operatorname{tr}L^2=12\), with lowest eigenvector \((0,1,1)^t\)).

⟨2⟩2. For \(D=\operatorname{diag}(0,1,2)\) the two commutators become \(3i p_k+[D,p]\) and \(i p_l\). This follows on smooth periodic vectors from the coordinate actions \(3i\partial_k+D,\ i\partial_l\), and the resulting multipliers are bounded. The trace per site is \(1/3\) times the Haar average of the matrix trace because the three diagonal cell entries in real space are equal by magnetic covariance. The product in the marker is covariant since only coordinate differences occur. In range and kernel blocks of \(p\), \(p_l\) has zero diagonal blocks by differentiating \(p^2=p\). The upper and lower off-diagonal blocks of \([D,p]\) are \(-D_{12},D_{21}\), so
\(\operatorname{tr}p[[D,p],p_l]=-\partial_l\operatorname{tr}(Dp)\). This term integrates to zero. The remaining factor is \(2\pi i(3i)i/(3(2\pi)^2)=1/(2\pi i)\). The desired marker is therefore
\[
 \frac1{2\pi i}\int_{\mathbb T^2}\operatorname{tr}p[p_k,p_l]\,dk\,dl
\]
with orientation \(dk\wedge dl\).

⟨1⟩3. The projection of the first basis vector \(e^{(0)}=(1,0,0)^t\) vanishes exactly at \((\pi,\pi)\).

⟨2⟩1. There must then be a lowest eigenvector \((0,1,z)^t\), since if the second component also vanished the first row would force all components zero. The equations give \(z=-e^{ik}\) and \(\mathcal E=d_1-z=d_2-1/z\) for the real eigenvalue \(\mathcal E\). Thus \(z=\pm1\), \(d_1=d_2\) and \(l=0\) or \(\pi\).

⟨2⟩2. At \(l=0\), \(d_1=1\) gives only \(0,2\), outside the lowest band \([-1-\sqrt3,-2]\). At \(l=\pi\), \(d_1=-1\) gives \(-2\) only for \(z=1\), hence \(k=\pi\), and gives zero otherwise. The vector at that point was exhibited in ⟨1⟩2.

⟨1⟩4. The winding contributed to the marker by this zero is \(+1\).

⟨2⟩1. Near the point use the smooth eigenvector \(w=(w_0,1,w_2)^t\) obtained by projecting the second basis vector and dividing by its second entry, which equals \(1/2\) at the point. In coordinates \(k=\pi+\alpha',\ l=\pi+\beta'\), the differential of the eigenvalue at the point vanishes. Indeed differentiation of the eigenvector equation and multiplication on the left by \(w^*\) gives \(d\mathcal E=w^*(dL)w/\|w\|^2\), zero because the wrap term touches \(w_0=0\) and \(d_1',d_2'\) are \(\sqrt3,-\sqrt3\). The first two rows to first order give
\[
 4\,dw_0+dw_2=i\,d\alpha',\qquad dw_0+dw_2=\sqrt3\,d\beta'.
\]
Thus \(w_0=(i\alpha'-\sqrt3\,\beta')/3+o(\sqrt{\alpha'^2+\beta'^2})\). The linear part has positive real Jacobian \(\sqrt3/9\) and norm at least one third of the radius. On every sufficiently small positively oriented circle the straight homotopy to the linear part misses zero by differentiability. Replacing \(\sqrt3\) continuously by \(1\) now gives \(i(\alpha'+i\beta')/3\) and winding \(+1\).

⟨2⟩2. On the disk take \(s=w/\|w\|\) and on the punctured torus take \(s'=pe^{(0)}/\|pe^{(0)}\|\). On their overlap \(s'=s\,\overline{w_0}/|w_0|\). For either unit frame \(h'\), \(p=h'h'^*\) implies
\[
 \operatorname{tr}p[p_k,p_l]
 =(\partial_k h')^*(1-p)\partial_l h'-(\partial_l h')^*(1-p)\partial_k h'
 =\partial_k(h'^*\partial_l h')-\partial_l(h'^*\partial_k h').
\]
The two contributions of \(p\) cancel since \(h'^*\partial_jh'\) are imaginary scalars. Apply Stokes on the disk and on its torus complement. The circle carries the disk orientation for the difference \(s^*ds-s'^*ds'\). This equals \(-\zeta^{-1}d\zeta\) for \(\zeta=\overline{w_0}/|w_0|\), of winding \(-1\). The integral divided by \(2\pi i\) is \(+1\), fixing the sign without a choice of solution to a congruence.

⟨2⟩3. An independent sign check uses \(z=e^{-ik}\) and the cyclic determinant. Expanding along the constant first column and using \(d_2-d_1=2\sqrt3\sin l\) gives
\[
 \det[e^{(0)},Le^{(0)},L^2e^{(0)}]=\bar z(2\sqrt3\sin l+2i\sin k).
\]
Its linearization at the zero has Jacobian \(-4\sqrt3\), hence winding \(-1\) by the same small-circle argument. In a smooth local orthonormal eigenbasis its factors are the frame determinant, the Vandermonde of the three distinct local levels and the three overlaps of the unit eigenvectors with \(e^{(0)}\), conjugate linear in the eigenvectors. The other overlaps are nonzero there by the uniqueness of the possible zero-first-coordinate vector in ⟨1⟩3. Shrinking the disk makes those factors nonzero throughout. They contribute zero winding by contraction. Thus the lowest overlap indeed winds \(-1\), matching the complementary section in ⟨2⟩2.

⟨1⟩5. **QED.** Steps ⟨1⟩2–4 evaluate the clean index. Step ⟨1⟩1 transfers it and subtracts the endpoint values in increasing energy order.

## 2. A larger domain for the integer

The next steps place the changes of the integer on a possibly much smaller set than the failure set for exponential dynamical localisation. They also allow a single unregularised spectral window as a test for splitting. The arguments below give the needed second-moment index extension directly, in the spirit of the flux insertion proof of `mk-marker` A5. A5 itself only supplies the exponential case.

For a bounded covariant kernel \(B\) let
\[
 \|B\|_2^2=\mathcal T(B^*B),\qquad
 \mathcal D(B)=\sum_{x\in\mathbb Z^2}|x|_2^2\,\mathbb E|B(x,o)|^2.
\]
Use \(X_j|x\rangle=x_j|x\rangle\), \(j=1,2\), and \((\partial_jB)(x,y)=(x_j-y_j)B(x,y)\) for the kernel commutator \([X_j,B]\). The marker convention is \(2\pi i\mathcal T(P[\partial_1P,\partial_2P])\). Write \(\langle B,C'\rangle_2=\mathcal T(B^*C')\), linear in the second argument. Here and below a bounded random operator has an almost sure deterministic norm bound. The completion in \(\|\cdot\|_2\) is the Hilbert space of covariant columns in mean square. Indeed any such column specifies a kernel by translation with the prescribed phases, and truncation in displacements and in absolute entry size gives bounded kernels by row and column sums. The same norm is obtained from the row by translation. The adjoint thus extends isometrically, and left and right multiplication by bounded covariant operators extend with their operator bounds by positivity and cyclicity (A1). Trace pairings of two square-integrable factors with bounded factors inserted can be cycled by bounded approximation and Cauchy–Schwarz.

**Lemma 2.** For a covariant projection \(P\) on the iid plane with \(\mathcal D(P)<\infty\), put \(B_j=(\partial_jP)P\) using the mean-square derivatives and set
\[
 c_2(P)=4\pi\,\Im\langle B_1,B_2\rangle_2 .
\]
This extends the dictionary marker, is integral and additive on orthogonal projections of finite \(\mathcal D\), and satisfies
\[
 |c_2(P)|\le \pi\mathcal D(P),\qquad
 \|B_1\pm iB_2\|_2^2=\tfrac12\big(\mathcal D(P)\mp c_2(P)/\pi\big).
 \tag{2.1}
\]
Input is `me-spectral` A1 for cyclicity and the iid shift. The Schatten argument includes the details needed beyond A5.

⟨1⟩1. Mean-square calculus gives the stated formulas and additivity.

⟨2⟩1. For a finite-\(\mathcal D\) kernel the derivative at zero of \(e^{it'X_j}B e^{-it'X_j}\) in mean square is \(i\partial_jB\), by the displacement formula and dominated convergence. Uniformly operator-bounded kernels tending to zero in mean square tend to zero when multiplied on either side by any fixed square-integrable kernel, by approximation of that kernel by bounded ones. Applying this to the product difference quotient proves the product rule. In particular \(\partial_jP=B_j-B_j^*\), with \(B_j=(1-P)B_jP\). Thus \(\mathcal D(P)=2\sum_j\|B_j\|_2^2\) by block orthogonality. Expanding the commutator in \(2\pi i\mathcal T(P[\partial_1P,\partial_2P])\) gives \(2\pi i(-\langle B_1,B_2\rangle_2+\langle B_2,B_1\rangle_2)\). Expanding the two squares gives (2.1).

⟨2⟩2. For orthogonal \(P,Q\) split the output of each \(B_j\) between the other projection and \(1-P-Q\). In the other projection block \(Q(\partial_j P)P\) and \(P(\partial_j Q)Q\) are adjoints, by differentiating \(QP=0\) and using skew adjoints. Their imaginary pairings cancel by cyclicity. The remaining blocks sum to \((\partial_j(P+Q))(P+Q)\) and have orthogonal inputs. This gives additivity, including cancellation with the complement.

⟨1⟩2. We prove an estimate for a diagonal phase \(\varpi_a(x)=(x-a)/|x-a|_2\) in complex coordinates, \(a\in(0,1)^2\). For any bounded covariant \(B\) of norm at most \(L\) with \(\mathcal D(B)<\infty\),
\[
 \big(\mathbb E\|[\varpi_a,B]\|_{\mathcal S^3}^3\big)^{1/3}
 \le C_{\rm ph}\,(L\mathcal D(B))^{1/3},\quad
 C_{\rm ph}=2(1024)^{1/3}\frac{2^{-4/3}}{1-2^{-2/3}}
 +3\cdot49(16\cdot32^3\cdot3)^{1/3}\frac{2}{1-2^{-1/3}} .
 \tag{2.2}
\]
Here \(\mathcal S^3\) denotes the ordinary Schatten norm of order three in a sample. The estimate is uniform over the displayed phase centres.

⟨2⟩1. Partition sites into shells \(S_k\) of maximum norm in \([2^k,2^{k+1})\), \(k\ge0\), adding zero to \(S_0\). Their sizes are bounded by \(16\cdot 2^{2k}\). Set \(a_z=\mathbb E|B(z,o)|^2\). In each finite rectangular block \(T'\) of the commutator use \(\|T'\|_{\mathcal S^3}^3\le\|T'\|_{\rm op}\|T'\|_{\mathcal S^2}^2\), by singular values. For disjoint row sets and disjoint column sets the cubes add, since the blocks act as an orthogonal direct sum.

⟨2⟩2. For shell pairs \(k,k-h'\), \(h'\ge2\) fixed, each block has norm at most \(2L\), and its mean Hilbert–Schmidt square is at most
\(4\cdot16\cdot2^{2(k-h')}\sum_{2^{k-1}\le|z|_\infty<2^{k+2}}a_z\).
This follows by fixing the site in the smaller shell and summing displacements, using covariance. For each nonzero \(z\), summing \(2^{2k}\) over the indicated \(k\) costs at most \(16|z|_\infty^2/3\), by the geometric series. Thus the expected cube summed over \(k\) is at most \(1024\,L\,2^{-2h'}\mathcal D(B)\), since \(2\cdot4\cdot16\cdot16/3<1024\). Reversing row and column shells uses the same bound. Summing cube roots by Minkowski gives the first term of (2.2).

⟨2⟩3. It remains to take rows in \(S_k\) and columns in \(S_{k+\delta'}\), \(\delta'\in\{-1,0,1\}\), omitting nonexistent shells. For a displacement \(x-y\ne0\) partition by dyadic boxes of side \(m=2^j\) with index \(\lfloor x/m\rfloor\) componentwise. Use the largest \(j\ge0\) for which the two indices have maximum distance at least two, or take \(j=0\) if none exists. The parent indices then have distance at most one. For each fixed \(j\) this selects whole box pairs with index difference in \([-3,3]^2\), excluding the diagonal at \(j=0\). Indeed at \(j\ge1\) require index distance at least two and parent distance at most one, and at \(j=0\) require only distinct sites and parent distance at most one. Once adjacent, boxes remain adjacent or equal upon taking parents. Thus \(m\le|x-y|_\infty<4m\), including the singleton case. Since \(|x-y|_\infty<6\cdot2^k\), \(j-k\le2\).

⟨3⟩1. On a nonempty selected rectangle intersected with the shells, subtract the phase at one fixed row site \(x'\) from both diagonal phase multipliers. For \(k\ge1\), \(|x'-a|_2\ge 2^{k-1}\), and every row site is within \(\sqrt2\,m\) of \(x'\), every column site within \(4\sqrt2\,m\). The phase difference is bounded by twice that distance divided by \(|x'-a|_2\), by the triangle inequality for the two radii. For \(k=0\) use the bound two. The sum of the two suprema thus costs at most \(4(1+4)\sqrt2\,m/2^k\) for \(k\ge1\). The block norm is therefore at most \(32L\,m/2^k\), and individual entries are bounded by \(32(m/2^k)|B(x,y)|\).

⟨3⟩2. Fix \(\delta'\), a box offset and \(d'=j-k\le2\). The rectangles have disjoint rows and disjoint columns both within each shell pair and across \(k\). The expected cube at scale \(k\), summed over the boxes of that pair, is at most
\[
 16\cdot32^3 L\,2^{d'}\,2^{2j}\sum_{2^j\le |z|_\infty<4\cdot2^j}a_z .
\]
This follows from ⟨3⟩1 and the row count in ⟨2⟩1. The sum over \(k\) replaces the last two factors by at most \(3\mathcal D(B)\), since any displacement occurs for at most three \(j\)'s and \(2^{2j}\le|z|_2^2\). Take cube roots, sum over three shell offsets, at most 49 box offsets and all \(d'\le2\). The last geometric sum is \(2^{2/3}/(1-2^{-1/3})\). This gives the second term of (2.2).

⟨2⟩4. Each direct sum just used converges in \(L^3(\mathcal S^3)\) by the summed cubes. Minkowski gives convergence of their total in the same space. Equality with the commutator follows entry by entry, the diagonal being zero. All bounds and finite rectangle constructions are measurable also in \(a\).

⟨1⟩3. For finite-range bounded covariant self-adjoint \(B\) put \(D_a(B)=B-\varpi_a B \varpi_a^*\). We have
\[
 \int_{(0,1)^2}\mathbb E\operatorname{Tr}D_a(B)^3\,d^2a
 =2\pi i\,\mathcal T\big(B[\partial_1 B,\partial_2 B]\big).
 \tag{2.3}
\]

⟨2⟩1. Cyclic products of three entries in the trace acquire the factor \(\prod_{j'=0}^2(1-u_{j'}\bar u_{j'+1})\) with \(u_{j'}=\varpi_a(x_{j'})\), indices cyclic. Translating the first vertex to zero removes all magnetic phases in the averaged product. Summing its translates tiles the plane of \(a\). There are finitely many relative vertex pairs \(x,y\), and for each the phase product is absolutely integrable. Indeed if \(r'=1+|x|_2+|y|_2\), for \(|a|_2>2r'\) each difference is bounded by \(4r'/|a|_2\), and elsewhere by two. This also justifies expanding the trace, since the finite-range product has finite inner sums and the trace-class property follows from (2.2).

⟨2⟩2. For vertices \(0,x,y\) write \(r_j=|a-x_j|_2\). Expanding the phase product and using \(\nabla r_j=-u_j\) gives the two-form \(2i\sum_j dr_j\wedge dr_{j+1}\) after multiplication by \(da_1\wedge da_2\). Integrate by Stokes with primitive \(2i\sum_j r_j\,dr_{j+1}\) on a large disk punctured at the vertices. Small circles have vanishing contributions by bounded radii and unit gradients. On the outer circle \(a=L'n(\theta)\), \(n=(\cos\theta,\sin\theta)\), subtract \(L'\) from each primitive coefficient since each \(dr_{j+1}\) integrates to zero. Rationalising \(r_j-L'\) and differentiating \(r_j\) gives uniform limits \(-n\cdot x_j,-n'\cdot x_j\) for that coefficient and its derivative. The limiting integral is \(2\pi i(x_1y_2-x_2y_1)\) since \(\int(n\cdot x)(n'\cdot y)d\theta=\pi(x_1y_2-x_2y_1)\). This holds also for coinciding vertices, when both sides vanish. Multiplication by the averaged loop and summation gives (2.3) by the entry formula for the commutators.

⟨1⟩4. Equation (2.3) extends to the stated projection, and its left side is an integer.

⟨2⟩1. Multiply \(P(x,y)\) by \(\prod_{j=1}^2(1-|x_j-y_j|/n)_+\), obtaining \(P_n\). These are self-adjoint contractions since the multiplier is an average of diagonal phase conjugations against the two product Fejér densities (in one variable \(n^{-1}|\sum_{j=0}^{n-1}e^{ij\theta}|^2\) relative to Haar measure). They converge in mean square and in both derivatives by dominated convergence. Thus the right side converges by ⟨1⟩1. By (2.2) with \(B=P_n-P,\ L=2\), the left side converges since
\[
 |\operatorname{Tr}(U^3-W^3)|
 \le\|U-W\|_{\mathcal S^3}\big(\|U\|_{\mathcal S^3}^2+
 \|U\|_{\mathcal S^3}\|W\|_{\mathcal S^3}+\|W\|_{\mathcal S^3}^2\big)
\]
by telescoping and Schatten Hölder, followed by Hölder in disorder and phase centre.

⟨2⟩2. Fix one phase centre \(a_0\) in the unit square. Almost surely \(D_{a_0}(P)\) belongs to \(\mathcal S^3\). On that event \(D_a(P)\) varies continuously in \(\mathcal S^3\) for all \(a\in\mathbb R^2\setminus\mathbb Z^2\). Indeed \(\varpi_a-\varpi_{a_0}\) is diagonal of cube-summable entries, continuously so on compact subsets by the bound \(2|a-a_0|_2/|x-a_0|_2\) and continuity of each entry. Expand the difference of the conjugations using this fact and norm continuity of the phases there.

⟨2⟩3. With \(Q=\varpi_a P \varpi_a^*\), the operator \(P+Q-1\) anticommutes with \(P-Q\) and has square \(1-(P-Q)^2\). Thus eigenvalues of the compact self-adjoint difference in \((-1,1)\setminus\{0\}\) pair with their negatives including multiplicity. Its norm is at most one by the projection bounds in form order. The trace of its cube is the difference of the finite endpoint multiplicities. By ⟨2⟩1–2 and path connectedness off the lattice it is a single integer in each such sample. Translating the field only translates the phase centre and conjugates by a magnetic translation. The integer is therefore shift invariant and deterministic by independence. Explicitly every level event can be approximated in probability by cylinder events, independent of distant translates of themselves, so its probability equals its square. Measurability follows by finite compressions in the Schatten norm. The integral of the integer in (2.3) is this same integer.

⟨1⟩5. **QED.** The product calculation in ⟨1⟩1 and the index evaluation in ⟨1⟩2–4 give all claims.

## 3. Where the Hall variation must live

For Borel \(I\) define the positive measure and its closed local divergence set
\[
 \mathcal V(I)=\sum_{n=0}^\infty(2n+1)D_n(I),\qquad
 S=\{e:\ \mathcal V((e-r,e+r))=\infty\ \text{for every }r>0\}.
 \tag{3.1}
\]
Here \(D_n\) is the dictionary escape at the plateau including all continuous mass. This set probes local integrability of an actual second moment, independently of any proposed critical exponent. Write \(S_{\exp}\) for the complement of the union of open intervals \(I\) on which \(\mathbb E|\omega_{xy}|(I)\le C'e^{-w'|x-y|_1}\) for all \(x,y\), some finite \(C'\) and \(w'>0\), with total variation on the left. The same inclusion below holds if exponential localisation is defined using \(\mathbb E\sup_u|\langle x|e^{-iuK}\mathsf P_I|y\rangle|\).

**Proposition 3.** \(S\subset S_{\exp}\subset I_-\cup I_0\cup I_+\). Both sets are compact and reflection invariant. On \(\mathbb R\setminus S\), \(P(E)\) has finite \(\mathcal D\), and \(C_2(E)=c_2(P(E))\) is locally constant and odd. More precisely, for any Borel \(I\) of finite \(\mathcal V\),
\[
 \mathcal D(\mathsf P_I)\le \sum_x |x|_2^2\Pi_I(x,o)\le 2\mathcal V(I),
 \qquad c_2(\mathsf P_I)=0 .
 \tag{3.2}
\]
For \(a'<E<b'\) with \(\mathcal V([a',b'])<\infty\),
\[
 \mathcal D(P(E))^{1/2}\le \frac{2}{b'-a'}+\sqrt{2\mathcal V([a',b'])}.
 \tag{3.3}
\]
Consequently each of the three windows contains a point of \(S\), with each neighbourhood carrying either positive continuous mass in expectation or infinite atomic displacement second moment. Each individual deterministic point has \(\mathcal V\)-mass zero. Inputs are Proposition 1, Lemma 2, `me-spectral` A1, `me-gap` A2, `me-moments` A3, `me-certificate` A4. The centred-eigenvector method develops the argument of `mt-moment` A11 locally.

⟨1⟩1. We first verify the measure statements.

⟨2⟩1. By A1 and Parseval on the eigenprojections,
\[
 D_n(I)=\mathcal T(\mathsf P_I(1-\mathsf P_{\rm pp}))
        +\sum_{|x|_\infty>n}\Pi_I(x,o).
\]
The two terms are positive measures. The atoms may be listed measurably by choosing a scalar spectral measure \(\sum_y b_y\mu_y\) with deterministic strictly positive weights summing to one, taking its quantiles at all rational levels in \((0,1)\), retaining values with a positive point mass and removing repetitions. Every atom contains a rational strictly inside its jump. The quantiles are measurable by rational cuts, and the projections at those random energies are measurable by shrinking rational intervals containing them, or by integrating the indicator of the measurable equality of the spectral variable and the listed value. The listing order does not enter the sums. Tonelli and \(\sum_{n<k}(2n+1)=k^2\) now give (3.1) as a measure. It is infinite for positive continuous mass, and otherwise is \(\sum_x |x|_\infty^2\Pi_I(x,o)\). By A1 every fixed singleton has zero mass. If \(\mathcal V(I)<\infty\), the covariant positive projection onto the continuous part of \(I\) has zero diagonal expectation at every site and vanishes almost surely.

⟨2⟩2. On a bounded interval with either exponential estimate, the expected squared norm outside radius \(n\) of the filtered evolving site column is at most \(\sum_{|x|_\infty>n}C'e^{-w'|x|_1}\) for every \(u\), using the contraction bound and, for the first definition, total variation. The ordinary time average of its squared norm inside the ball tends to \(\sum_{|x|_\infty\le n}\Pi_I(x,o)\). Indeed for each entry integrate the exponential difference phase against the product of the filtered complex spectral measure and its conjugate. Its total variation is at most one by spectral Cauchy–Schwarz. Time averaging tends boundedly to the indicator of equal energies, and the diagonal measure is the sum of atom products by Fubini. Taking expectations by domination proves the assertion. Subtract from the time-independent expected total squared norm \(\mathcal T(\mathsf P_I)\). Thus \(\mathcal V(I)\le C'\sum_x |x|_\infty^2e^{-w'|x|_1}<\infty\). For the time-supremum definition on an unbounded interval the identical argument works on that interval itself. Supremums in time are measurable by continuity and rational times.

⟨2⟩3. This proves \(S\subset S_{\exp}\) for both definitions. A2–A4 on open subintervals of the certified strips and exterior give the stated enclosure by the total variation bound in A3. Each set is closed by definition and bounded by the enclosure. Reflection invariance follows from Proposition 1 ⟨1⟩1, applied to all Borel projections under energy reflection, and from time reversal \(u\mapsto-u\) when taking the time supremum. This uses sign reversal of the field of site variables in law and no sample reciprocity.

⟨1⟩2. Suppose \(\mathcal V(I)<\infty\). We construct square-integrable derivatives of \(Q=\mathsf P_I\).

⟨2⟩1. By A3 the eigenvalues are almost surely simple. For each eigenvalue in \(I\) choose a measurable normalized eigenvector \(f\) from a nonzero projection column, with arbitrary phase. Centre it at the lexicographically first maximum of \(|f|\), denoted \(a(f)\). The maximum exists with finitely many ties since only finitely many entries exceed half the positive supremum. The centre is measurable by countably many comparisons and translates with the realization. For a nonnegative translation-covariant quantity sent from \(x\) to \(y\), the expected total sent from zero equals the expected total received there, by translating each summand by \(-y\) and Tonelli. The identity also applies to complex summands after absolute integrability is proved.

⟨2⟩2. Send from \(x\) to \(a(f)\) the quantity \(\sum_y |x-y|_2^2|f(x)|^2|f(y)|^2\), for each \(f\). The expected outgoing sum is \(m_I=\sum_y |y|_2^2\Pi_I(y,o)\le 2\mathcal V(I)\) by ⟨1⟩1. Thus the incoming sum is finite almost surely at every centre. For every listed \(f\) the double sum is finite, hence by fixing one \(x\) of positive mass, \(f\in\operatorname{Dom}X_j\) for both coordinates. Write \(b_j(f)=\langle f,X_j f\rangle,\ g_{jf}=(X_j-b_j(f))f\). Expanding the double sum gives
\[
 2\mathbb E\sum_{a(f)=o}\sum_j\|g_{jf}\|^2=m_I .
\]

⟨2⟩3. Define \(Y_j(x,y)=\sum_f g_{jf}(x)\overline{f(y)}\). Sending \(|g_{jf}(x)|^2\) from \(x\) to \(a(f)\) gives \(\mathbb E\sum_f |g_{jf}(o)|^2=\mathbb E\sum_{a(f)=o}\|g_{jf}\|^2\). The summands are covariant since the means shift by the translation. Simultaneously for all rows, Cauchy–Schwarz with \(\sum_f|f(y)|^2\le1\) gives absolute entry convergence, and Parseval gives the row norm squared \(\sum_f |g_{jf}(x)|^2\). The kernel is covariant since phases cancel in each eigenvector product up to the site gauge. It belongs to the mean-square space, \(Y_j=Y_j Q\) by row expansion, and \(2\sum_j\|Y_j\|_2^2=m_I\). Right multiplication here agrees with row multiplication by the bounded projection, by mean-square approximation and the row norm formula.

⟨2⟩4. Subtracting the adjoint entry cancels \(b_j(f)\), giving \(\partial_jQ=Y_j-Y_j^*\). In particular \((\partial_jQ)Q=(1-Q)Y_j\), by the off-diagonal identity of Lemma 2 and \(Y_j=Y_j Q\). Thus \(\mathcal D(Q)\le2\sum_j\|Y_j\|_2^2=m_I\), giving the bound of (3.2).

⟨1⟩3. The marker of \(Q\) vanishes. For a Borel partition of \(I\) into cells \(I_j\), orthogonal additivity applies to every finite grouping by ⟨1⟩2. Use the finite nonatomic measure \(m_{I\cap\,\cdot\,}\) on the line. It has no point masses by A1, hence its cumulative function is continuous with limits zero and \(m_I\). If \(m_I>0\), partition by quantiles into \(1+\lfloor\pi m_I\rfloor\) intervals of equal mass, intersecting them with \(I\). Each has \(m_{I_j}<1/\pi\). If \(m_I=0\) use the single cell \(I\). By (2.1) the absolute integer for each cell is less than one, hence zero. Summing proves (3.2), without imposing bounds on the position of a random centre.

⟨1⟩4. We give the cut estimate (3.3) and deduce local constancy.

⟨2⟩1. Let \(f_0\) equal one up to \(a'\), zero from \(b'\) onwards and linear between. For \(K_{t'}=e^{it'X_j}K e^{-it'X_j}\),
\[
 \|f_0(K_{t'})-f_0(K)\|_2\le (b'-a')^{-1}\|K_{t'}-K\|_2.
\]
To see this approximate both operators by the same real scalar finite-step rounding, truncating first to \([-N,N]\) and using mesh \(1/N\). For the rounded operators the squared difference of the functions is the sum of \(|f_0(s)-f_0(t'')|^2\) weighted by \(\mathcal T(P_s' P_{t''}'')\), with the two sets of spectral projections. The weights are nonnegative by cyclicity and compression. The analogous sum with \(|s-t''|^2\) is the squared difference of the rounded operators. The Lipschitz bound follows term by term. Both roundings converge in mean square by the spectral theorem and \(\mathbb E\|K\delta_o\|^2=4+\lambda^2\), unchanged by the gauge. The bounded functions converge likewise. The gauges preserve covariance because they commute with magnetic shifts up to scalar phases, and preserve the multiplication domain.

⟨2⟩2. The two changed bonds in the origin column give \(\|K_{t'}-K\|_2^2=2|e^{it'}-1|^2\). Fatou on the displacement difference quotients gives \(\mathcal D(f_0(K))^{1/2}\le2/(b'-a')\). Also \(f_0(K)\) is the average of \(P(s)\) for \(a'\le s\le b'\) by scalar integration. For every such \(s\) the difference \(P(E)-P(s)\) is up to sign an interval projection in \([a',b']\) with \(\mathcal D\) bounded by \(2\mathcal V([a',b'])\) by (3.2). Jensen entrywise followed by Tonelli gives the same bound on \(\mathcal D(P(E)-f_0(K))\). The triangle inequality gives (3.3).

⟨2⟩3. Each point off \(S\) has such a neighbourhood by shrinking the defining interval. For two cuts within it the difference projection has zero marker by (3.2), so Lemma 2 gives local constancy. The proof of oddness in Proposition 1 applies with (2.1), since conjugation by \(\Gamma\) commutes with the derivations and preserves trace per site. This proves the claimed properties of \(C_2\).

⟨1⟩5. **QED.** The sets and singleton statements follow from ⟨1⟩1, (3.2)–(3.3) from ⟨1⟩2–4. A closed window disjoint from \(S\) would have a constant integer by connectedness, contradicting Proposition 1 at its endpoints. Equation (3.1) and ⟨1⟩1 give the alternative in each neighbourhood.

## 4. A quantitative price for each unit of index

This section needs the algebra in Lemma 2 ⟨1⟩1 for any covariant trace and integrality only where rounding to a nonzero integer is stated. The key is to measure the curvature of an approximate frame with a function of its squared singular values. A direct subtraction of curvatures can lose a power of the approximation error. A trace cancellation below leaves the **square** of that error.

**Theorem 4.** Let \(I\) be Borel, \(P=\mathsf P_I\) with \(\mathcal D(P)<\infty\), \(c=c_2(P)\), and let \(m,n\ge1\) be integers. Define
\[
 \begin{split}
 \alpha_*&=\big((13/9)(6-3\log 3)\big)^{1/4},\quad
 \beta_* =4\alpha_*/\pi,\qquad d_m=\sqrt{D_m(I)},\\
 \Delta_n&=2\max_{j=1,2}\left(\sum_x (|x_j|-n)_+^2\mathbb E|P(x,o)|^2\right)^{1/2},\\
 p_{n,m}&=(n/\sqrt3)d_m+\Delta_n,\qquad
 q_{n,m}=\sqrt{\beta_*^2m^2+n^2/4}\,d_m+\alpha_*^2\Delta_n .
 \end{split}
\]
Then
\[
 |c|\le 4\pi\big(p_{n,m}^2+6q_{n,m}^2\big),\qquad
 \liminf_{m\to\infty}m^2D_m(I)\ge \frac{|c|}{24\pi\beta_*^2}.
 \tag{4.1}
\]
For \(P\) of envelope \(200008 e^{-|x-y|_1/500}\) in mean absolute value, and \(c\) an integer,
\[
 D_R(I)\ge \frac{|c|}{250\max(R,55000)^2}.
 \tag{4.2}
\]
In particular this applies between any two certified cuts of §1. The proof uses A1, A3 for the spectral data. In the general tracial bound (4.1) it is enough to have simple measurable atoms, covariance, and a cyclic trace per site. The label choice is adapted from `mk-escape` (REVIEW58 A9, REPORT58 §6A step 5). It gives a bound proportional to the magnitude of the index.


⟨1⟩1. We prepare an isometry on labels for the atomic part of \(P\).

⟨2⟩1. Fix \(m\). Use the measurable simple eigenvectors of §3 in \(I\), without a moment assumption. This time centre each \(f\) at a maximiser \(a_m(f)\) of the mass in a translated \(B_m\), taking the lexicographically first tie. The ball masses tend to zero at infinity and some are positive. At each centre their sum over vectors with that centre is at most \(|B_m|\) by Bessel. Retain up to \(N\ge1\) vectors there, ordered by decreasing ball mass and then increasing energy. Every vector has finite place in this order since every positive threshold leaves finitely many candidates. The selection is covariant and measurable by countable comparisons.

⟨2⟩2. Give each site \(N\) labels, with the magnetic translation and coordinate of that site. Let \(Q\) project onto the occupied labels and \(W\) have the retained unit vectors as its occupied columns, zero elsewhere, acting from labels to sites. Choose the first nonzero site of the centred ball in lexicographic order as pivot. Use the normalized eigenprojection column at that pivot multiplied by the product of bond phases from centre to pivot, first horizontal then vertical. Under translation the column acquires the inverse translation phase at the pivot in addition to the translating unitary. The path product acquires the pivot phase divided by the centre phase by covariance of each edge. This gives covariance with the label convention. Simplicity and orthogonality give \(W^*W=Q,\ PW=W\).

⟨2⟩3. Extend \(W\) by zero and \(P,Q\) by zero on the opposite sector. On the enlarged space use the sum over internal indices in the trace per site, without division by their number. Cyclicity follows by the row-column calculation of A1 summed over those finite indices, and all mean-square calculus of Lemma 2 ⟨1⟩1 applies. Let \(\mathcal E_W\) be the mean sum over labels at zero of the squared column tails outside \(B_m\). Sending \(|f(y)|^2\) from \(y\) to \(a_m(f)\) as in §3 gives
\[
 \mathcal T(Q)\uparrow \mathcal T(P\mathsf P_{\rm pp})\quad(N\to\infty),\qquad
 \mathcal E_W\le\sum_{|x|_\infty>m}\Pi_I(x,o).
\]
For the second bound the chosen tail of each vector is no larger than the average over centres \(y\) weighted by \(|f(y)|^2\). Send each weighted tail to the chosen centre, dropping retention in this positive upper bound. These transports only involve countable nonnegative sums.

⟨1⟩2. We construct two displacement multipliers. The first truncates \(W\) to \(A'\) without changing its entries at distances through \(m\). The second approximates each \(\nabla_jP\), where \(\nabla_j=i\partial_j\) is the star derivation of the coordinate phase action. We show
\[
 \begin{split}
 &A'=A'Q,\quad \|A'-W\|_2^2\le\mathcal E_W,\quad
 \|A'\|_{\rm op}\le\alpha_*^2,\quad \|\nabla_jA'\|_{\rm op}\le\beta_*m,\\
 &\nabla_jP=Z_j+E_j,\qquad
 \|Z_j\|_{\rm op}\le n/2,\quad\|E_j\|_2\le\Delta_n.
 \end{split}
 \tag{4.3}
\]

⟨2⟩1. Use the even function \(t(v')=1\) for \(|v'|\le1\), \(t(v')=(3/|v'|-1)/2\) for \(1<|v'|<3\), and zero for \(|v'|\ge3\). Multiply the entry of \(W\) with displacement \(z\) by \(t(z_1/m)t(z_2/m)\). The support, diagonal label restriction and error claims follow since \(0\le t\le1\). For its operator norm use the real-line Fourier transform \(\widehat t(\xi)=\int e^{-i\xi v'}t(v')\,dv'\). Put \(U=\int t^2=6-3\log 3\) and \(V'=\int (t')^2=13/9\), by direct integration on the two linear or reciprocal pieces. The continuous piecewise differentiable function has the indicated weak derivative. By Cauchy–Schwarz with weight \(\gamma^2+\xi^2\), Plancherel, and \(\gamma=\sqrt{V'/U}\),
\[
 \left(\int|\widehat t(\xi)|\,\frac{d\xi}{2\pi}\right)^2
 \le\frac{\gamma^2 U+V'}{2\gamma}=\sqrt{UV'}.
\]
Fourier inversion represents each coordinate multiplier as an integral of diagonal phase conjugations at angles \(\xi/m\), first on entries and then by bounded forms. The product costs at most \(\alpha_*^2\).

⟨2⟩2. For a differentiated coordinate the exact discrete multiplier before the factor \(i\) is
\[
 k\,t(k/m)=m\left[\left(1-|k-m|/(2m)\right)_+-\left(1-|k+m|/(2m)\right)_+\right].
\]
Its convolution kernel in the angle variable has modulus \(2m|\sin(m\theta)|F_{2m}(\theta)\), where \(F_m(\theta)=m^{-1}|\sum_{j=0}^{m-1}e^{ij\theta}|^2\). The Haar integral is \(4m/\pi\), since averaging \(F_{2m}\) over the \(2m\) shifts by \(\pi/m\) leaves only its constant term one and does not change \(|\sin(m\theta)|\). Combining with the other factor gives (4.3). Phase differentiability in operator norm for \(A'\) follows also from its finite number of displacement diagonals.

⟨2⟩3. Let \(\psi\) be the odd triangular wave of period four equal to \(v'\) on \([-1,1]\) and \(2-v'\) on \([1,3]\). Its series is
\[
 \psi(v')=\frac8{\pi^2}\sum_{l\ge0}\frac{(-1)^l}{(2l+1)^2}
       \sin((2l+1)\pi v'/2).
\]
Integrating the two linear pieces on \([0,2]\) against \(\sin(k\pi v'/2)\) gives \(8\sin(k\pi/2)/(k\pi)^2\) by parts. Absolute convergence and Fourier uniqueness give the identity. Evaluating at one gives absolute coefficient sum one. Take \(Z_j\) to have multiplier \(in\psi((x_j-y_j)/n)\) on \(P\). Each sine multiplier costs at most one by the difference of two phase conjugations divided by \(2i\). The multiplier kills the identity, so use \(P-1/2\) on the physical space, of operator norm \(1/2\). Thus \(\|Z_j\|_{\rm op}\le n/2\). Since \(\psi\) is 1-Lipschitz and agrees with the identity through absolute argument one, \(|v'-\psi(v')|\le2(|v'|-1)_+\). This proves the final bound.

⟨1⟩3. Let \(Y=PA'Q\), \(T'=Y^*Y\) on the label corner \(Q\), \(S'=YY^*\) on the physical corner \(P\). The identities of those corners are \(Q,P\), respectively, including when a corner has zero trace. Write
\[
 h(s)=(1-\sqrt{s})_+^2,\qquad
 g_1(s)=6\int_0^s h(t')\,dt',\qquad
 \varepsilon^2=\mathcal E_W+\mathcal T(P)-\mathcal T(Q).
\]
Separate the two errors
\[
 u_1^2=\|W-Y\|_2^2+\mathcal T(P)-\mathcal T(Q),\qquad
 u_2^2=\|(1-P)A'\|_2^2,\qquad u_1,u_2\ge0.
\]
Then \(u_1^2+u_2^2\le\varepsilon^2\) by the orthogonal decomposition of \(W-A'\) and (4.3). We have \(0\le g_1\le1\) on \([0,\infty)\), \(g_1=1\) from one on, and
\[
 \mathcal T(h(T'))\le u_1^2,\quad
 \mathcal T(h(S'))\le u_1^2,\qquad
 0\le P-g_1(S')\le(4/3) h(S').
 \tag{4.4}
\]

⟨2⟩1. The trace difference is nonnegative since \(W^*W=Q,\ WW^*\le P\). With \(Y=U'|Y|\) the polar decomposition, \(\Re\mathcal T(W^*Y)\le\mathcal T(|Y|)\) by the contraction \(W^*U'\) and positivity applied after sandwiching by \(|Y|^{1/2}\). The partial isometry is covariant and measurable by strong approximation by \(Y(T'+\eta Q)^{-1/2}\) in the label corner for \(\eta\downarrow0\). Therefore
\[
 \mathcal T(h(T'))\le\mathcal T((Q-|Y|)^2)\le\|W-Y\|_2^2
 \le\|W-A'\|_2^2.
\]
Cyclicity gives equal traces of positive integer powers of \(S'\) and \(T'\). Uniform polynomial approximation on a common compact spectral interval then gives \(\mathcal T(h(S'))-\mathcal T(h(T'))=h(0)\mathcal T(P-Q)\), proving the first two bounds.

⟨2⟩2. For \(0\le z\le1\), direct integration gives \(1-g_1(z^2)=(1-z)^3(1+3z)\). The coefficient \((1-z)(1+3z)\le4/3\) by completing the square. Above one the residual vanishes. This proves the last assertion of (4.4).


⟨1⟩4. We derive the cancellation used for the part of the index weighted by \(g_1(S')\). Put \(A_j'=P\nabla_jY\) and \(\mathcal F_P=P[\nabla_1P,\nabla_2P]P\). Then
\[
 \left|\mathcal T(g_1(S')\mathcal F_P)\right|
 \le 2\sqrt{H_1 H_2},\qquad
 H_j=3\big(\|A_j'\sqrt{h(T')}\|_2^2+\|\sqrt{h(S')} A_j'\|_2^2\big).
 \tag{4.5}
\]
All terms with two square-integrable derivatives denote trace pairings as in §2. In particular no second derivative of \(P\) will be needed.

⟨2⟩1. For a real polynomial \(f\) take \(g_f(s)=s f(s)\). For compatible finite-second-moment kernels \(B,C'\) the trace
\(\mathcal T((\nabla_1 B)(\nabla_2 C')-(\nabla_2B)(\nabla_1C'))\)
is zero by the displacement formula, since the two opposite displacements in every term give the same product in the two orders. The sums are absolutely integrable by Cauchy–Schwarz. Apply this with \(B=f(T')Y^*,\ C'=Y\), admissible by (4.3) and the product rule. Insert \(1=P+(1-P)\) between the derivatives on the physical space. Since \(Y=PY\), the complement term is
\(\mathcal T(f(T')Y^*\mathcal F_P Y)=\mathcal T(g_f(S')\mathcal F_P)\).
The remaining term has the opposite sign, and is the difference of the following expression and its copy with \(1,2\) exchanged,
\[
 \mathcal T\left(f(T')(A_1')^*A_2'
  + Df_{T'}[(A_1')^*Y+Y^*A_1']\,Y^*A_2'\right).
 \tag{4.6}
\]
Here \(Df_{T'}[B]\) is linear in \(f\), equals zero for constants and for \(s^l\) is \(\sum_{a'=0}^{l-1}(T')^{a'}B(T')^{l-1-a'}\). This is the ordinary product rule, since \(\nabla_1T'=(A_1')^*Y+Y^*A_1'\). Label differentiations of the corner identity \(Q\) vanish.

⟨2⟩2. The trace pairing \(\mathcal T(Df_{T'}[B]C')\) is symmetric in \(B,C'\), by cycling and reversing the sum index in every monomial. Thus the term of (4.6) with input \(Y^*A_1'\) cancels **exactly** upon antisymmetrisation. For \(f(s)=s^l\) the remaining terms, using \(Y(T')^aY^*=(S')^{a+1}\), are
\[
 \sum_{a'=0}^{l}\mathcal T\big((T')^{a'}(A_1')^*(S')^{l-a'}A_2'\big)
 =\langle A_1',\,g_f^{[1]}(L_{S'},R_{T'})A_2'\rangle_2 .
\]
Here \(L_{S'}\) and \(R_{T'}\) denote multiplication on the left and right on the Hilbert space of mean-square physical-by-label kernels \(Z=PZQ\), with zero powers interpreted in the respective corners. The divided difference \(g^{[1]}(s,t')\) equals \((g(s)-g(t'))/(s-t')\) off the diagonal and \(g'(s)\) on it. Its polynomial for \(g_f(s)=s^{l+1}\) is precisely the sum displayed. This proves the identity by linearity.

⟨2⟩3. Joint continuous functions of the two commuting positive multipliers may be taken by norm approximation using spectral partitions of each on \([0,\alpha_*^4]\). In detail the maps \(Z\mapsto \mathsf P_{U}(S') Z\mathsf P_{V''}(T')\) for disjoint partition rectangles are orthogonal projections on this Hilbert space, by cyclicity. Step multipliers therefore preserve pointwise order and have norms at most their suprema. Uniform approximation passes these properties and multiplication to continuous functions. Choose real polynomials converging uniformly to \(6h\) there and integrate them from zero, obtaining \(g_f\to g_1\) uniformly with \(g_f'\to g_1'\) uniformly. The divided differences converge uniformly too, as averages of the derivatives along line segments. Thus (4.6) after cancellation passes to the limit. No differentiation of \(h\) at zero is involved.

⟨2⟩4. The function \(h\) is convex on the nonnegative axis by its increasing derivative \(1-1/\sqrt{s}\) up to one and its constant continuation. Integrate the chord bound along a segment to obtain
\[
 0\le g_1^{[1]}(s,t')\le 3\big(h(s)+h(t')\big)
\]
including equal arguments. The limiting divided-difference operator is positive and its quadratic form on \(A_j'\) is at most \(H_j\). Cauchy–Schwarz for this form bounds each of the two remaining traces by \(\sqrt{H_1H_2}\). This proves (4.5).

⟨1⟩5. We estimate the two curvature terms.

⟨2⟩1. For \(D'=P-g_1(S')\), (4.3)–(4.4) give
\[
 \|\sqrt{D'}\,\nabla_jP\|_2
 \le(n/2)\sqrt{\mathcal T(D')}+\Delta_n
 \le (n/\sqrt3)\varepsilon+\Delta_n=:p'.
\]
Here \(0\le D'\le P\), and \(\nabla_jP\) is self-adjoint. Cycling and Cauchy–Schwarz bound \(|\mathcal T(D'\mathcal F_P)|\) by \(2(p')^2\).

⟨2⟩2. The projected derivative is
\[
 A_j'=P\nabla_j A'+P(\nabla_jP)(1-P)A'
\]
since \(A'=A'Q\) and \(P(\nabla_jP)P=0\). Multiply on the left by \(\sqrt{h(S')}\) or on the right by \(\sqrt{h(T')}\). For the first summand the mean-square norm after weighting is at most \(\beta_*m u_1\) by (4.3)–(4.4). For the second use the contraction bound on either weight and
\[
 \|P(\nabla_jP)(1-P)A'\|_2
 \le(n/2)\|(1-P)(A'-W)\|_2+\Delta_n\|A'\|_{\rm op}
 \le(n/2)u_2+\alpha_*^2\Delta_n .
\]
By Cauchy–Schwarz, \(\beta_*m u_1+(n/2)u_2\le\sqrt{\beta_*^2m^2+n^2/4}\,\varepsilon\). Thus \(H_j\le6(q')^2\) with \(q'=\sqrt{\beta_*^2m^2+n^2/4}\,\varepsilon+\alpha_*^2\Delta_n\). Combining (4.5) with ⟨2⟩1 gives
\[
 |c|=2\pi|\mathcal T(\mathcal F_P)|\le4\pi((p')^2+6(q')^2).
\]
The sign before taking absolute values is \(c=-2\pi i\mathcal T(\mathcal F_P)\), because each star derivation contributes an \(i\) relative to the dictionary.

⟨2⟩3. For fixed \(m,n\) let \(N\to\infty\) in the upper bound. By ⟨1⟩1,
\(\limsup_N\varepsilon^2\le\mathcal T(P(1-\mathsf P_{\rm pp}))+\sum_{|x|_\infty>m}\Pi_I(x,o)=D_m(I)\).
Only the scalar bound is passed to the limit. This proves the first inequality of (4.1). On a subsequence realizing a finite liminf of \(m^2D_m(I)\), take \(n=\lfloor\sqrt m\rfloor\). Then \(n d_m\to0\) while \(\Delta_n\to0\) by dominated convergence and \(\mathcal D(P)<\infty\). The second inequality follows, with the case of infinite liminf immediate.


⟨1⟩6. The certified envelope gives (4.2).

⟨2⟩1. With \(z=e^{-1/500}\), use the two coordinates separately and \(|P(x,o)|^2\le |P(x,o)|\). For either differentiated coordinate this gives
\[
 \Delta_n^2\le 4\cdot200008\cdot 2z^n
 \frac{z(1+z)}{(1-z)^3}\frac{1+z}{1-z}
 \le32\cdot200008\cdot501^4 e^{-n/500}.
\]
Here \((1-z)^{-1}\le501\) follows from \(e^{1/500}\ge1+1/500\). Take \(n=30000\). Then \(\Delta_n<1/16000\), since \(32\cdot200008\cdot501^4(1000/2718)^{60}<(1/16000)^2\) and \(e>2718/1000\) by its series.

⟨2⟩2. The bounds \(\alpha_*<1406/1000,\ \alpha_*^2<2,\ \beta_*<1791/1000,\ 24\pi\beta_*^2<242\) use \(\log 3\ge 2\sum_{j=0}^8 2^{-(2j+1)}/(2j+1)>10986/10000\) by integrating the geometric series, and \(3.14159<\pi<3.14160\). For the latter, the tangent addition formula gives \(\pi/4=4\arctan(1/5)-\arctan(1/239)\) with both sides in \((0,\pi/2)\). Sum each alternating arctangent series through degree 11 and bound the error by the term of degree 13.

⟨2⟩3. If \(k=|c|\ge1,\ m\ge55000\) and \(m^2D_m(I)\le k/250\), (4.1) would require
\[
 \begin{split}
 \sqrt{250/k}\,p_{n,m}&\le(578/1000)(6/11)+16/16000<317/1000,\\
 \sqrt{250/k}\,q_{n,m}&\le\sqrt{(1791/1000)^2+(3/11)^2}+32/16000<1814/1000,\\
 250&\le (88/7)\left[(317/1000)^2+6(1814/1000)^2\right]<250.
 \end{split}
\]
The contradiction gives (4.2). For smaller radii use monotonicity of \(D_R\). For zero marker use nonnegativity.

⟨1⟩7. **QED.** The trace cancellation of ⟨1⟩4 and the bounds of ⟨1⟩1–3 give the general estimate in ⟨1⟩5. Step ⟨1⟩6 specialises it.

**Corollary 4A.** With \(N_R=\max(R,55000)\), the four intervals
\(I_-,[-g+\epsilon,0],[0,g-\epsilon],I_+\)
each carry
\[
 D_R\ \ge\ \frac{1}{250N_R^2},\qquad
 P_R(\infty)\ge\frac{2}{125N_R^2}.
 \tag{4.7}
\]
They retain at least \(1/(500N_R^2)\) each after omitting the open symmetric interval of radius \(1/(1000N_R^2)\) about zero. This improves the coefficient \(3/35000\) of `mk-third` (REVIEW58 A10) at the same onset. For integers \(L\ge55000\) one also has
\[
 \sum_{R=0}^L (2R+1) P_R(\infty)
 \ge \big(1+2\log((L+1)/55000)\big)\cdot 2/125 .
\]

⟨1⟩1. Proposition 1 gives the interval envelopes by summing two cut bounds and gives magnitudes \(1,2,1\). Apply (4.2). For Borel \(V'\), \(D_R(-V')=D_R(V')\) by the checkerboard conjugation applied to the full and atomic spectral projections, using invariance of the site law. Also \(D_R\le W_0\,dE\) by A1 in the sense of measures. Thus the halves of the central window have equal weights and no common atom. This halves the magnitude-two lower bound. The deletion costs at most \(2/(1000N_R^2)\) per half. It misses the outer intervals.

⟨1⟩2. **QED.** Add the four estimates before deletion. For the moment sum, the weights below 55000 sum to \(55000^2\), and from 55000 to \(L\) use \(\sum 1/R\ge \log((L+1)/55000)\). These are four sectors of compulsory escape. The argument assigns no marker to either central half without additional control at zero.

## 5. Signed changes, components and isolated points

Use \(\Omega=\mathbb R\setminus S\). The statements below also hold with \(\Omega=\mathbb R\setminus S_{\exp}\) for either exponential definition, using that smaller open set throughout. Define
\[
 V_{\rm Hall}(\Omega)=
 \sup_{k\ge1,\ t_0'<\dots<t_k'\ {\rm in}\ \Omega}
 \sum_{j=1}^k|C_2(t_j')-C_2(t_{j-1}')|.
\]
For a closed component \([l,r]\) of \(\Omega^c\), possibly \(l=r\), call an upward crossing witnessed if there are regular cuts \(a_j\uparrow l,\ b_j\downarrow r\) on the exterior sides with \(C_2(b_j)-C_2(a_j)\ge1\) for all \(j\). A downward crossing uses \(\le-1\). This only asserts inequalities on selected brackets. A jump requires definite one-sided limiting integers on \(\Omega\). An isolated exceptional point has such limits by local constancy on the two adjacent intervals.

**Theorem 5.** At the benchmark the following assertions hold.

1. With regular anchors \(-b-1,-g,g,b+1\), the net changes are \(+1,-2,+1\). Each outer window contains an upward crossing, and the two can be chosen to be reflections. In the middle window either there are reflected downward crossings in two distinct components separated by a regular cut, or there is a reflection-invariant component containing zero with symmetric brackets of changes \(\le-2\). The alternatives need not be exclusive when further changes are present.
2. \(V_{\rm Hall}(\Omega)\) belongs to \(4\mathbb N\cup\{\infty\}\), with minimum 4, and
\[
 \liminf_{R\to\infty}R^2 P_R(\infty)
 \ \ge\ \frac{V_{\rm Hall}(\Omega)}{24\pi\beta_*^2}.
 \tag{5.1}
\]
If the variation is finite, all changes on \(\Omega\) are a finite list of jumps across components, possibly of positive length. Their absolute sizes sum to the variation. Reflected jumps have the **same** sign and size. A reflection-invariant jump is even. Extra variation beyond four costs at least four more units.
3. At variation four there is exactly one active component in each outer window, of jump \(+1\). In the middle there are either two reflected active components of jumps \(-1,-1\) or one invariant active component of jump \(-2\). Here active means a nonzero jump. The two-component case is equivalent at this variation to existence of a middle regular cut with value zero. No bound on silent exceptional components follows from this accounting.
4. If the exceptional set is finite with nonzero jumps of unit modulus at every point, it has at least four points. Its size is a multiple of four. Four exceptional points alone already imply the signed list \(+1,-1,-1,+1\), without assuming activity, simplicity of jumps or minimal variation. Three points alone imply \(+1,-2,+1\), the middle point necessarily zero.

Inputs are Propositions 1 and 3, Theorem 4, and `me-spectral` A1.

⟨1⟩1. The four anchors are regular by A2–A4 as used in Proposition 3, and Proposition 1 gives \(0,1,-1,0\). Insertions in that ordered list preserve the sum of signed changes in each bracket by telescoping. In the first bracket take the infimum \(r\) of regular cuts with value at least one, and then the supremum \(l\) of regular cuts strictly below \(r\) within that bracket. The anchors have regular neighbourhoods with their own values, so both infimum and supremum are interior to the bracket. No regular cut can be \(r\) by local constancy and the defining infimum. If \(l<r\), \(l\) is likewise irregular by openness. There is no regular cut between them, while there are regular cuts approaching from the left with value at most zero and from the right with value at least one. These give the required component and witnesses inside the outer window by the enclosure in Proposition 3. Oddness reflects this upward crossing to the other outer window.

⟨1⟩2. If there is a regular \(z\in(-g,0]\) with \(C_2(z)\le0\), take the first passage from values at least one to values at most zero between \(-g\) and \(z\), by the same infimum and supremum with the inequalities reversed. Regularity of \(z\) places this entire component strictly below zero. Its reflection gives the second downward crossing, with the same signed increments by oddness. Otherwise zero is irregular since a regular zero has index zero. Put \(r=\inf(\Omega\cap(0,g])\). Then \([-r,r]\) is a component of the exceptional set by reflection, openness and the definition of the infimum. Every regular \(s\) with \(r<s\le g\) satisfies \(C_2(-s)\ge1\), so the change on \([-s,s]\) is \(-2C_2(-s)\le-2\). Such \(s\) decrease to \(r\) by the definition and regularity of \(g\). This proves the alternatives including the case \(r=0\).

⟨1⟩3. Each finite regular partition in the supremum yields disjoint half-open spectral windows of finite \(\mathcal D\) by Proposition 3 and the triangle inequality. By Lemma 2 their indices are the differences of the cut indices. Summing (4.1) over that **fixed** finite list, with positive remainders discarded by A1, gives (5.1) after taking the supremum. In particular unbounded variation forces the full scaled escape to tend to infinity. There is no interchange of an energy mesh with the radius limit.

⟨2⟩1. By refinement the supremum can be taken over symmetric partitions containing the anchors, with endpoints in the zero exterior. Include zero if regular. Let the sampled values on the negative side be \(0=d_0,d_1,\ldots,d_h\), including the value at zero as the last term if sampled. The sum of absolute changes is
\[
 2\left(\sum_{j=1}^h |d_j-d_{j-1}|+|d_h|\right),
\]
since the remaining central change in the absence of a zero sample is from \(d_h\) to \(-d_h\). Modulo two the inner sum including \(|d_h|\) is \(d_h+d_h=0\). Thus every such variation is divisible by four. The anchors force at least four.

⟨1⟩4. Suppose the variation is finite. The integer supremum is attained. Among maximising partitions containing the anchors with endpoints in the exterior choose one with the largest count of nonzero increments, possible since each costs at least one. Consider any adjacent pair of cuts in that partition.

⟨2⟩1. Equal values force constancy at every intervening regular cut by maximality. For different values \(u',v'\), any intervening regular value outside the closed interval with these endpoints increases the variation on insertion. A strictly intermediate value increases the number of nonzero increments without decreasing variation. Thus only \(u'\) and \(v'\) occur. A return to \(u'\) after an occurrence of \(v'\) between those cuts would increase variation on inserting the two cuts. Hence all \(u'\)'s precede all \(v'\)'s.

⟨2⟩2. The supremum of the first group and infimum of the second bound one closed exceptional component as in ⟨1⟩1. The one-sided values there exist on \(\Omega\), so the jump is \(v'-u'\). The constant intervening pieces contain no changes. Outside the extreme anchors the values are zero. This yields exactly the claimed finite list on the regular set, without assigning values inside nondegenerate exceptional components. At reflected endpoints the order and the sign of the individual values both reverse, preserving the jump. Across an invariant component the values are \(d,-d\) for some integer \(d\), giving jump \(-2d\).

⟨1⟩5. At variation four, equality in the triangle inequality on each anchor bracket requires all nonzero increments in that bracket to have its net sign. The outer net changes each cost exactly one. The middle cost two can be spent on a single \(-2\), necessarily invariant, or two \(-1\)'s interchanged by reflection. Between two distinct exceptional components some regular cut exists by maximal connectedness. Its value in the latter case is zero, whereas a single \(-2\) admits only \(1,-1\) there. This gives the characterization.

⟨1⟩6. **QED.** Parts 1–3 follow from ⟨1⟩1–5. For a finite exceptional set the complementary intervals have constant values. If every jump has unit modulus its cardinality equals the variation. For three or four exceptional points, the two reflected outer windows must have equal positive counts and the central window at least one. The only counts are \(1,1,1\) and \(1,2,1\). A singleton central point is zero, two must be a nonzero reflected pair with equal increments. The signed sums give the specified lists.

## 6. A local obstruction to an unsplit central transition

The following tests use a single symmetric window, or currents with both energies arbitrarily close to zero. They do not assume localisation at zero. Put \(s_0=g-\epsilon\), \(Q_s=\mathsf P_{[-s,s]}\) and \(M=(2\pi)^{-1/2}\).

**Proposition 6.** If the only middle exceptional component is the point zero, then for **every** \(0<s<s_0\),
\[
 \begin{split}
 C_2(-s)&=1,\quad c_2(Q_s)=-2,\quad
 \mathcal D(Q_s)\ge 2/\pi,\qquad
 \liminf_{m\to\infty}m^2D_m([-s,s])\ge 1/(12\pi\beta_*^2),\\
 \sum_{|x|_2>L'} |x|_2^2\mathbb E|Q_s(x,o)|^2
 &\ge 2/\pi-10Ms(L')^2\qquad (L'\ge0).
 \end{split}
 \tag{6.1}
\]
In fact all the lower bounds hold at **any** regular \(s\) with \(C_2(-s)\ne0\), replacing \(2\) by \(2|C_2(-s)|\) in the marker-magnitude bounds. Violation of any displayed **lower bound** in (6.1) at even one \(s\) forces at least four distinct exceptional points. Such a violation at a regular \(s\) forces two separate downward crossings as in Theorem 5. There is also a one-sided test.

Let \(J_j=i[K,X_j]\), \(J_\pm=J_1\pm iJ_2\), and define positive measures by
\[
 \mathcal J_\pm(U\times V')=\|\mathsf P_U J_\pm\mathsf P_{V'}\|_2^2 .
\]
For \(s<\Lambda\) let
\[
 L_\pm(s,\Lambda)=
 \int_{\{s<x\le\Lambda,\ |y|\le s\}}\frac{d\mathcal J_\pm(x,y)}{(x-y)^2}.
\]
These are defined even at irregular \(s\), allowing infinity. At regular \(0<s<s_0\) they are finite and
\[
 \left|L_+(s,\Lambda)-L_-(s,\Lambda)-\frac{C_2(-s)}{\pi}\right|
 \le\frac{80Ms}{(\Lambda-s)^2}.
 \tag{6.2}
\]
In particular a **single positive** estimate
\[
 L_+(s,s+16\sqrt s)<1/\pi-1/8
 \tag{6.3}
\]
would force at least four exceptional points, and at a regular \(s\) two separate downward crossings. The integral is a local current correlation in the trace per site. It uses no signed continuation of the Hall staircase into the exceptional set. Inputs are Lemma 2, Proposition 3, Theorems 4–5 and `me-spectral` A1.

⟨1⟩1. On a regular symmetric pair, \(c_2(Q_s)=C_2(s)-C_2(-s)=-2C_2(-s)\) by Lemma 2, endpoint nullity and oddness. If zero is the only middle exception, constancy from the lower strip gives \(C_2(-s)=1\). Equations (2.1) and (4.1) give the first lower bounds. The contribution at \(|x|_2\le L'\) is at most \((L')^2\mathcal T(Q_s)\le10Ms(L')^2\) by column Parseval and A1. At a regular \(s\) a violated bound for unit index forces \(C_2(-s)=0\) by integrality. Then Theorem 5 ⟨1⟩2 applies. At an irregular \(s\) both \(s\) and \(-s\) are exceptional in the middle, distinct from the outer witnesses. The latter conclusion concerns points only.

⟨1⟩2. We construct the two current measures and compute the circular components.

⟨2⟩1. On finitely supported vectors the diagonal potential drops out and \(J_j\) is the difference of the two opposite unitary hops times a unit scalar, so extends self-adjointly with norm at most two. Hence \(\|J_\pm\|_{\rm op}\le4\). Left and right multiplication by spectral projections on the mean-square Hilbert space of §2 are commuting orthogonal projections. They are strongly countably additive there, first on bounded kernels by domination by the squared operator bound times the trace of the spectral tail, then by density. The joint spectral resolution acts on rectangles by \(B\mapsto\mathsf P_U B\mathsf P_{V'}\). For detail, finite sums of products of continuous functions of the left and right variables on the compactified line have joint multiplier norm bounded by the supremum of their sum of products on the square, by approximating both variables by common finite partitions and using orthogonality on the rectangles. Uniform density and the scalar Riesz representation theorem on vector pairings give measures, with the original marginals and no mass at infinity. Bounded pointwise approximation gives the Borel calculus by the monotone class theorem, using squared norms of multiplier differences against the vector measures for strong convergence. Taking the two vector measures on \(J_\pm\) gives the displayed formula. Their second marginals are bounded by \(16\mathcal T(\mathsf P_{V'})\) on each \(V'\) by the norm bound. Under \(v\mapsto-v\), \(\Gamma J_\pm\Gamma=-J_\pm\) and both spectral variables reflect, so the measures are invariant under \((x,y)\mapsto(-x,-y)\) without exchanging the circular signs.

⟨2⟩2. For a regular pair set \(B_\pm=((\partial_1\pm i\partial_2)Q_s)Q_s\). In the joint resolution they are supported on \(\{|x|>s, |y|\le s\}\) by the projection rule. With \(R'=(K-i)^{-1}\), differentiating its gauge orbit by the resolvent identity gives \(\partial_j R'=-iR'J_jR'\) in operator norm. Indeed the change of \(K\) is bounded and norm differentiable after subtraction of its invariant diagonal, with unchanged multiplication domain. Differentiate \([R',Q_s]=0\) in mean square and multiply on the right by \(Q_s\). This gives
\[
 [R',B_\pm]=i(1-Q_s)R'J_\pm R'Q_s.
\]
For \(r(x)=(x-i)^{-1}\), \(r(x)-r(y)=-(x-y)r(x)r(y)\). Divide the joint identity on \(|x|,|y|\le n,\ |x-y|\ge1/n\), where the multipliers are boundedly invertible on the support. The coefficient from \(J_\pm\) to \(B_\pm\) is \(-i/(x-y)\). Increasing these sets exhausts the support, with no energy diagonal in it. Thus monotone convergence gives
\[
 \|B_\pm\|_2^2
 =\int_{\{|x|>s,\ |y|\le s\}}\frac{d\mathcal J_\pm(x,y)}{(x-y)^2}
 =2L_\pm(s,\infty).
\]

⟨1⟩3. **QED.** The difference \(\|B_+\|_2^2-\|B_-\|_2^2\) is \(-c_2(Q_s)/\pi=2C_2(-s)/\pi\) by (2.1). On \(|x|>\Lambda,\ |y|\le s\) the inverse squared gap is at most \((\Lambda-s)^{-2}\), and each positive measure has mass at most \(16\cdot10Ms\) there. Half of this cost bounds the error for each sign by reflection, and the difference of two nonnegative errors has modulus at most their maximum. This gives (6.2). With \(\Lambda=s+16\sqrt s\) the upper error is \(80M/256<1/8\) since \(M<2/5\). If (6.3) holds and \(s\) is regular, then \(C_2(-s)<1\), hence \(C_2(-s)\le0\), sufficient by Theorem 5 ⟨1⟩2. If \(s\) is irregular apply ⟨1⟩1. This also proves the assertions concerning (6.1).

**What remains in this test.** The two-coordinate marginal upper bound used in ⟨1⟩2 does not control (6.3) near \(x=y=s\). Even a constant joint density on \(s<x<s+\eta,\ s-\eta<y<s\) gives \(\int_0^\eta\int_0^\eta(u'+v')^{-2}du'\,dv'=\infty\), by performing the inner integration. Truncating the inverse gap would therefore need a separate upper bound on the omitted part. A2–A4 supply no such estimate at an interior central energy. At a regular cut (6.3) tests the circular component with the sign required for a negative jump. Merely evaluating the odd index at a regular energy zero would give zero. Its regularity itself needs proof.


## 7. A finite Gaussian test for a central interval

To force separation it would suffice to find an interval about zero regular even for the local second moment of §3. Here is an independent criterion for the stronger exponential regularity, using homogeneous solutions in finite squares as in B2. It also distinguishes a failure of that regularity from an individual Hall jump. In this section \(B\) is a scale ratio, \(G(z)=(K-z)^{-1}\), superscripts denote open restrictions, and \(p_n(E;B)\) is a probability unrelated to a time-dependent population.


Use \(\chi_S\) for restriction or the corresponding coordinate projection, with zero extension where needed. For integer \(n\ge1\) set
\[
 L_n=B_{4n},\qquad C_n'=B_n,\qquad
 X_n(E)=\max\{\|\chi_{C_n'}v\|\colon \|v\|_{\ell^2(L_n)}=1,\
        (K-E)v=0\text{ on } B_{4n-1}\}.
\]
The trial vector \(v\) in this display is unrelated to the site variables. Zero extension gives the same interior equations as any extension. All translations of this statistic use the actual field. The unit sphere in the kernel is compact and nonempty by the row count. The statistic is measurable, for instance the kernel projection of the constraint matrix \(D\) is the pointwise limit of \((1+jD^*D)^{-1}\). Its law is translation invariant by magnetic covariance. The test only sees the shifted site energies on \(L_n\).

Fix any multiple \(B\) of 64 at least \(2^{16}\). Define
\[
 \theta_n(B)=\frac19(Bn)^{-65536/B},\quad
 A_B=(10B)^4,\quad p_B=\frac1{4A_B},\qquad
 p_n(E;B)=\Pr\{X_n(E)>\theta_n(B)\}.
\]
Here and below \(B\) without a subscript is a scale ratio. With fixed \(B\) the threshold can have arbitrarily small positive power and \(p_B\) is constant in \(n\). With \(B\) proportional to \(\log(2n)\) the threshold can instead be bounded below by an absolute positive constant.

**Lemma 7A (one enlargement).** Let \(N=Bn\). Except on an event of probability at most
\[
 A_B p_n(E;B)^2+1000N^{-198},
 \tag{7.1}
\]
both \(X_N(E)\le N^{-500}\) and \(\|(K^{L_N}-E)^{-1}\|\le N^{200}\) hold. Here the last matrix has open boundary. In particular (7.1) bounds \(p_N(E;B)\).

⟨1⟩1. On any finite induced square \(S\) the real inverse exists almost surely for fixed \(E\). Its determinant before inversion has a nonzero leading product monomial in independent continuous variables. As in A1, conditioning at a site writes the diagonal resolvent at \(E'+i\eta\), \(\eta>0\), as \((\lambda v_x-\zeta)^{-1}\) with \(\Im\zeta\ge\eta\). Integrating its imaginary part divided by \(\pi\) costs at most \(W_0\) by the unit mass of the Poisson kernel. Testing against continuous compactly supported functions and letting \(\eta\downarrow0\) gives the mean site bound \(W_0\,dE'\) by bounded convergence on spectral measures. This proof includes deterministic Hermitian boundary changes. Thus a spectral distance smaller than \(N^{-200}\) costs at most \(2W_0|S|N^{-200}\) in probability by taking the trace. Exclude this event on \(L_N\) and on the two squares of radii \(7N/4,11N/4\). The sum costs at most \(3\cdot4(9N)^2 N^{-200}<1000N^{-198}\).

⟨1⟩2. Consider the two families of grid centres \(z\in n\mathbb Z^2\) of radii \(|z|_\infty\) in \([3N/2,2N]\) and \([5N/2,3N]\), respectively. A centre fails if its translate of \(X_n\) exceeds \(\theta_n\).

⟨2⟩1. Any two test boxes from opposite families are disjoint since \(N/2>8n\). Their failures are independent. There are at most \((6B+1)^2\) centres per family.
⟨2⟩2. A union bound over opposite pairs gives probability at most \(A_Bp_n^2\) that both families contain a failure. No independence within a family is used.

⟨1⟩3. Suppose one family is free of failures. Let \(r\) be its midpoint radius, \(7N/4\) or \(11N/4\), and \(v\) any normalised trial solution for \(X_N\).

⟨2⟩1. Write \(m_z=\|\chi_{z+B_n}v\|\). At every centre of that family \(m_z\le9\theta_n\max_{z'}m_{z'}\), the maximum over grid centres within \(4n\) of \(z\). Indeed \(z+B_{4n}\) is inside \(L_N\), the restricted vector solves the required interior equations, and 81 of the smaller squares cover the larger one. The zero restriction also satisfies the inequality.
⟨2⟩2. For every site of radius \(r+1\), pick a grid centre within \(n\). Its radius is within \(2n\) of \(r\). For \(k=B/32\) successive applications, the radii stay within \(2n+4nk<N/4\) of \(r\). Terminal masses are at most one. Every such site has amplitude at most
\[
 (9\theta_n)^k=N^{-2048}.
\]
⟨2⟩3. Restrict the equation to \(B_r\). Its only source is the coupling to the layer of radius \(r+1\), of norm at most \(4\cdot9N N^{-2048}\) by the hopping norm and the number of sites. By step 1 the inverse costs at most \(N^{200}\). Since \(B_N\subset B_r\), the core norm is at most \(36 N^{201-2048}\le N^{-500}\).

⟨1⟩4. The choices in steps 1–2 work simultaneously for every trial vector. Since \(\theta_N\ge1/(9BN)\ge1/(9N^2)>N^{-500}\), steps 1–3 prove the lemma. **QED.**

**Lemma 7B (passage to a small real inverse).** If \(p_n(E;B)<p_B\) throughout a set \(J'\), there is a single size \(m\ge2^{16}\) such that at every \(E\in J'\)
\[
 \max_{|y|_\infty=4m}\mathbb E|G^{L_m}_{oy}(E)|^{3/4}\le m^{-30}.
 \tag{7.2}
\]
One may take \(m=B^jn\) for any \(j\ge1\) with \(2^j\ge160\log_2(B^jn)\).

⟨1⟩1. Put \(n_j=B^jn\) and \(x_j=2A_B p_{n_j}(E;B)\). Lemma 7A gives
\[
 x_{j+1}\le\frac{x_j^2}{2}+2000A_B n_{j+1}^{-198}
 \le\max(x_j^2,n_{j+1}^{-160}).
\]
Here \(4000(10B)^4\le n_{j+1}^{38}\). Thus for \(j\ge1\), \(x_j\le\max(2^{-2^j},n_j^{-160})\), since \(x_0<1/2\) and \(n_j^2\ge n_{j+1}\) for \(j\ge1\). This estimate also bounds \(2A_B\) times the probability of the entire exception in Lemma 7A at the last enlargement. The specified \(j\) exists since \(\log_2 n_j\) is affine in \(j\).

⟨1⟩2. On the good event the column at \(y\) solves the interior equation and has norm at most \(m^{200}\), whence \(|G^{L_m}_{oy}(E)|\le m^{-300}\). On the exception use the following uniform estimate, also valid on any deterministic finite Hermitian hopping graph here and conditional on all but the endpoint variables,
\[
 \Pr\{|G_{xy}(E)|>s\}\le\min(1,16/s),\qquad
 \mathbb E[|G_{xy}(E)|^{3/4}\mathbf1_D]\le 64\,\Pr(D)^{1/4}.
 \tag{7.3}
\]

⟨2⟩1. Delete the endpoints, using the determinant argument of Lemma 7A. For distinct sites, condition also on their difference. The Schur complement is a fixed Hermitian two by two matrix plus the independent common mean of the two site energies, of density at most \(\sqrt2 W_0\). An inverse norm greater than \(s\) requires a mean in two intervals of length \(2/s\). For coincident sites use a single interval and density \(W_0\).
⟨2⟩2. Integrate \((3/4)s^{-1/4}\min(\Pr(D),16/s)\) over positive \(s\), splitting at \(16/\Pr(D)\) when the probability is positive. This gives \(4\cdot16^{3/4}\Pr(D)^{1/4}\), within the stated bound. Conditional versions use the corresponding conditional probability.

⟨1⟩3. Combining steps 1–2 costs \(m^{-225}+64m^{-40}\le m^{-30}\), proving (7.2). **QED.**

**Lemma 7C.** In \(B_l\), \(l\ge1\), permit an open square or opposite sides joined by unit-modulus bonds with any fixed phases. Write
\[
 F_l'(E)=\max_{|y|_\infty=l}\mathbb E |G^{B_l}_{oy}(E)|^{3/4}.
\]
If \(10^6 l^3 F_l'(E)^{1/3}<1/2\), then (0.1) holds uniformly on a neighbourhood of \(E\). The same conclusion holds if (7.2) holds there or just at \(E\).

⟨1⟩1. On every deterministic finite graph as in Lemma 7B, the conditional \(3/4\) moment given the variables off the endpoints is bounded by 32 at real energies, by the calculation in (7.3) with the sharper constant \(4\cdot16^{3/4}\). It is bounded by 32 at nonreal energies as well.

⟨2⟩1. For a fixed finite graph and field, any entry \(f\) of the inverse is a rational function with only simple poles on the real axis after cancellation, by the finite spectral theorem. For \(0<p<1\), \(|f(E'+i\eta)|^p\) is bounded by the Poisson integral of \(|f(s)|^p\) at height \(\eta>0\). Indeed use the sub-mean inequality on disks of radii tending to one after mapping the unit disk by \(z\mapsto E'+i\eta(1+z)/(1-z)\). The sub-mean inequality follows by applying the ordinary circular mean inequality to \((|f|^2+\varepsilon')^{p/2}\), whose Laplacian is nonnegative by differentiation, then taking \(\varepsilon'\downarrow0\). Boundary poles of the composed rational function are simple, with integrable majorants constant times angular distance to the pole to power \(-p\), uniformly for radii at least \(1/2\). The point at infinity is removable. The boundary change of variables gives density \(\eta/(\pi((s-E')^2+\eta^2))\). Conjugation of the argument gives the lower half-plane version.
⟨2⟩2. Apply this inequality and Tonelli with the endpoints free. At almost every real \(s\) the fixed complementary inverse exists, which suffices for (7.3). This proves the conditional bound. At real energies \(F_l'\) is continuous by almost sure continuity at each fixed \(E\) and uniform integrability from the weak tail in (7.3). By the same Poisson bound, the strict hypothesis therefore persists on some rectangle \(|E'-E|<r_0,\ 0<|\eta|\le\eta_0\). Indeed choose a real interval of radius \(2r_0\) on which the strict inequality holds with slack, then the exterior Poisson mass is at most \(2|\eta|/(\pi r_0)\), with integrand bounded in mean by 32. Denote the maximum of the finite \(3/4\) moments at \(z=E'+i\eta\) by \(F_l'(z)\). The bound holds with the same threshold for the reverse entries by adjunction and the two signs of the height.

⟨1⟩2. Write \(p=1/4\) in this proof. For a finite resolvent entry \(f\), at any site \(j\),
\[
 \mathbb E_{v_j}|\lambda v_j|^p |f|^p\le100\,\mathbb E_{v_j}|f|^p .
 \tag{7.4}
\]
Indeed, at nonreal energy, single-site Schur inversion makes \(f\), up to a scalar, \((a'v_j+b')/(v_j-c')\) with \(\max(|a'|,|b'|)=1\), or zero. Constant functions are included. After multiplying the moments by \((1+|c'|)^p\), the unweighted one is at least \(\rho(1)5^{-p}>1/10\). On \([-1,1]\) the numerator has modulus at least \(1/5\) on a set of length at least one, since for \(|a'|<1/2\) it is at least \(1/2\), and otherwise the bad interval has length at most \(4/5\). For the weighted one use \(\lambda<1\), \((1+|c'|)/|v_j-c'|\le1+(1+|v_j|)/|v_j-c'|\), and \(3p\le1\). This gives at most
\[
 \mathbb E(1+|v_j|)(1+|v_j-c'|^{-p})\le 2(1+\sqrt{1+4M})<6
\]
by Cauchy–Schwarz and integration within distance one of \(\Re c'\). This proves (7.4).

⟨1⟩3. Take a much larger finite open square and write \(G'\) for its resolvent at \(z\) in the rectangle. Suppose \(x+B_{l+1}=S^+\) fits there, \(S=x+B_l\) and \(|x-y|_\infty>l\). Translate the test boundary rule with the magnetic gauge at \(x\).

⟨2⟩1. Restrict the column at \(y\) to \(S\) and invert with that rule. The modulus of \(G'_{xy}\) is bounded by a sum of at most \(8(2l+1)\) terms \(|G^S_{xa}G'_{vy}|\) for \(a\) on the rim and \(v\in S^+\). Each outward link and each directed wrap link contributes at most one term. Here \(v\) denotes a site.
⟨2⟩2. Resample every potential in \(S^+\) independently, writing a hat for the new field and full inverse. The entry \(G'_{vy}\) equals
\[
 \widehat G'_{vy}+\sum_{j\in S^+}G'_{vj}\lambda(\widehat v_j-v_j)\widehat G'_{jy}.
\]
Use subadditivity at power \(p\). The first term after multiplication by the test entry and taking power \(p\) costs at most \(F_l'(z)^{1/3}\mathbb E|G'_{vy}|^p\). For each summand, condition on the exterior and fresh variables. Hölder with exponents \(3,3,3\) over the old variables in \(S^+\) costs at most
\[
 F_l'(z)^{1/3}32^{1/3}\big(1+|\lambda\widehat v_j|^p\big)|\widehat G'_{jy}|^p .
\]
Step 1 applies since both endpoints \(v,j\) of the old inverse are free. The old site moment of order \(3p\) costs at most one by the second moment.
⟨2⟩3. Use (7.4) in the fresh field. Since \(8(2l+1)[1+(2l+3)^2\,32^{1/3}\cdot101]\le10^6l^3\), we have
\[
 \mathbb E |G'_{xy}|^p\le \tfrac12\max_{v\in S^+}\mathbb E|G'_{vy}|^p.
\]
Only the original open full square appears on the right in law.

⟨1⟩4. Starting at the origin with target \(y\), iterate \(\lfloor |y|_\infty/(l+1)\rfloor\) times in any centred square of radius at least \(|y|_\infty\). Before each step the centre moved at most \(l+1\) per previous step, so the collar fits and the target is outside the test square. The terminal \(p\) moment is at most \(32^{1/3}\) by step 1. Hölder interpolation at \(2/3=(1/6)(1/4)+(5/6)(3/4)\) gives a bound \(32\cdot 2^{-\lfloor |y|_\infty/(l+1)\rfloor/6}\). Take the plane limit by A1 and Fatou, and use adjunction at the opposite height for the column.

⟨1⟩5. For \(|\eta|\ge\eta_0\) conjugate by \(e^{k\min(|x|_1,j)}\) with \(k=\log(1+\eta_0/8)\). The diagonal domain is preserved and the hopping difference has norm at most \(4(e^k-1)\) by row and column sums. The Neumann series and \(j\to\infty\) bound the column entries by \((2/\eta_0)e^{-k|x|_1}\). Thus take
\[
 w=\min(.1,k/3,\log(2)/(24(l+1))),\quad
 C'=(64+(2/\eta_0)^{2/3})(1+2/w)^2.
\]
Indeed \(|y|_\infty\ge |y|_1/2\), and \(\sum_{j\in\mathbb Z} e^{-w|j|}\le1+2/w\). Finally (7.2) implies the strict hypothesis at \(l=4m\), since \(64\cdot10^6m^{-7}<1/2\) for \(m\ge2^{16}\). Steps 1–5 prove the small-inverse criterion and its implication from (7.2). **QED.**

**Theorem 7D.** Set \(r_n=\lfloor(n-1)/2\rfloor\) and define
\[
 \begin{split}
 B(n)&=2^{22}\lceil\log(2n)\rceil,\quad
 a_n=\sqrt{p_{2^{16}}/2}\,(10B(n))^{-2},\qquad
 J_n(E)=[E-433/n,E+433/n],\\
 b_n&=\frac{a_n^2\lambda}{9e\cdot 2\cdot10^9\cdot 27^4 n^3}.
 \end{split}
\]
Here \(p_{2^{16}}\) with no energy argument denotes the threshold \(1/(4(10\cdot2^{16})^4)\). At fixed \(E\) the following properties are equivalent.

1. \(E\notin S_{\exp}\) for mean total variation.
2. There is a neighbourhood with exponential decay of the expected supremum in time of the filtered entries as in §3.
3. For some open interval \(I\ni E\), \(D_R(I)\le C e^{-wR}\) for all \(R\), with \(C,w>0\).
4. At some \(n\ge1\), \(D_{r_n}(J_n(E))< b_n\).
5. At some \(n,B\), \(p_n(E;B)<p_B\).
6. Equation (0.1) holds at \(E\) with some \(B'\ge1,\ 0<w\le 1/10\), writing \(B'\) for its right side.

In particular the exceptional points lie in the **interiors** of the three windows for both exponential definitions and for \(S\). A pass of item 4 or 5 at zero forces at least four distinct exceptional points for all three definitions. No inference here identifies \(S\) with \(S_{\exp}\).

⟨1⟩1. Item 1 implies 2 by absolute variation and 2 implies 3 by the time-mean calculation of Proposition 3 ⟨1⟩1. For example factor the exponential bound in half and sum the remaining geometric series to get the tail prefactor \(C'(1+4/w')^2\) at rate \(w'/2\). Item 3 implies 4 eventually, since \(J_n(E)\subset I\) eventually and the threshold is a positive constant times \(n^{-3}\lceil\log(2n)\rceil^{-4}\). Item 5 gives (0.1) **uniformly** on a neighbourhood by Lemmas 7B–7C, hence items 6 and 1 by A3.

⟨1⟩2. The contrapositive for item 5 uses the following direct transmission estimate. Fix \(n,B\), \(\theta=\theta_n(B)\), and let \(p_n(s;B)\ge p_*>0\) at a real \(s\). Define
\[
 Y_n=B_{3n}\setminus B_{2n-1},\qquad
 \eta=p_*\,\theta^2/(5000 n^2).
\]
For every Borel \(J'\supset[s-16/(n\theta),s+16/(n\theta)]\), with probability at least \(p_*/2\),
\[
 \|\chi_{B_n}G(s+i\eta)\mathsf P_{J'}\chi_{Y_n}\|_{\rm op}\ \ge\ n\theta/16 .
 \tag{7.5}
\]

⟨2⟩1. By A1 and the spectral theorem the mean square Hilbert–Schmidt norm of \(\eta G(s+i\eta)\chi_{B_{3n}}\) is at most \(49 n^2 W_0\pi\eta\), integrating the kernel \(\eta^2/((t'-s)^2+\eta^2)\). The chance of a norm above \(\theta/2\) is at most \(196 W_0\pi p_*/5000<p_*/2\) by Markov. Intersect the complementary event with \(X_n(s)>\theta\) without assuming independence.

⟨2⟩2. For a witnessing unit solution \(v\), put \(q(x)=\min(1,(3n-|x|_\infty)_+/n)\). Then \((K-s)qv=[K,q]v\) since \(q\) vanishes outside the interior equations and all vectors have finite support. Its right side is supported in \(Y_n\) and has norm at most \(4/n\) by row and column sums. Invert \((K-s-i\eta)qv=[K,q]v-i\eta qv\) in the plane. On \(B_n\) the norm of \(qv\) exceeds \(\theta\), and the last term after inversion costs at most \(\theta/2\) by ⟨2⟩1. The unfiltered block norm is therefore at least \(n\theta/8\). Removing the spectrum outside \(J'\) costs at most \(n\theta/16\) by spectral calculus, giving (7.5).

⟨1⟩3. Suppose item 5 fails at \(E\). Then \(p_n(E;B(n))\ge a_n\).

⟨2⟩1. For \(N=B(n)n\) the failure gives \(p_N(E;2^{16})\ge p_{2^{16}}\). Since \(N^{-500}<\theta_N(2^{16})\), Lemma 7A bounds this probability by \((10B(n))^4 p_n(E;B(n))^2+1000N^{-198}\). The second term is at most \(p_{2^{16}}/2\) since \(N\ge2^{16}\). Solve for the probability. Also \(\log(B(n)n)\le64\lceil\log(2n)\rceil\) by the displayed choice of \(B(n)\), giving \(\theta=\theta_n(B(n))\ge1/(9e)>1/27\).

⟨2⟩2. Apply (7.5) without filtering at \(s=E\) and \(p_*=a_n\). The sum of the \(2/3\) powers of the block entries dominates the operator norm to that power by the Hilbert–Schmidt norm. All displacements have maximum norm at least \(n\). With item 6, the expectation of the sum would be at most \(9n^2 B'e^{-wn}\) by covariance and adjunction at the opposite height, whereas it is at least \((a_n/2)(n/432)^{2/3}\). This fails for large \(n\), proving \(6\Rightarrow5\).

⟨2⟩3. For the probability at nearby energies write \(u'=(8n+1)(s-E)/\lambda,\ Z=(8n+1)^{-1}\sum_{x\in L_n}v_x\), a standard normal, and \(D=\{X_n(E)>\theta\}\). Translation of the product Gaussian density, including unused variables in the square, gives
\[
 p_n(s;B(n))=\mathbb E[\mathbf1_D\exp(-u'Z-(u')^2/2)] .
 \tag{7.6}
\]
Choose the sign of \(s-E\) so that \(-u'\mathbb E[Z\mid D]\ge0\). Throughout the one-sided interval \(U\) of length \(\lambda/(9n)\) in this direction, \(|u'|\le1\). Jensen conditional on \(D\) gives probability at least \(p_*=e^{-1/2}a_n\). The filter \(J_n(E)\) contains the enlargement of \(U\) required in (7.5) since \(16/\theta<432\). Both the direction and the common height in (7.5) are deterministic.

⟨1⟩4. We pass from the block estimate to the plateau **without** dividing by a random eigenvalue spacing. For bounded Borel \(f\), and finite site sets \(A'',B''\) at maximum-norm distance greater than \(2r\),
\[
 \mathbb E\|\chi_{A''} f(K)\chi_{B''}\|_{\rm HS}^2
 \le 4(|A''|+|B''|)\int|f(e')|^2\,D_r(de').
 \tag{7.7}
\]

⟨2⟩1. For a simple eigenvector \(v\), let \(S'\) be the \(r\)-neighbourhood of \(A''\) and divide the vectors into those with \(\|\chi_{S'}v\|^2<1/2\) and the rest. Use the measurable listing of §3. Put the continuous space with the first class. These two reducing spaces give projections \(P_1',P_2'\). The squared triangle inequality and dropping the right restriction on the first piece and the left on the second give the bound
\[
 2\sum_{x\in A''}\langle x|P_1'|f|^2(K)|x\rangle
 +2\sum_{y\in B''}\langle y|P_2'|f|^2(K)|y\rangle
\]
before averaging. For launches in \(A''\) each first-class atom has at least half its mass beyond \(r\), and for launches in \(B''\) the same holds for second-class atoms by distance. Twice the exterior weight times the launch weight thus majorises the launch weight for each indicated atom. The continuous part counts in full. Apply A3 simplicity, Tonelli and covariance at each launch after this majorisation to get (7.7).

⟨2⟩2. Take \(f(e')=\mathbf1_{J_n(E)}(e')/(e'-s-i\eta)\). Apply (7.7) with \(A''=B_n,\ B''=Y_n,\ r=r_n\), since the distance is at least \(n>2r_n\) and the two sizes sum to at most \(58n^2\). Equation (7.5) bounds the mean Hilbert–Schmidt square below by \(p_*n^2\theta^2/512\) throughout \(U\). Integrate in \(s\) and bound the squared kernel integral by \(\pi/\eta\) by Tonelli. The result is
\[
 D_{r_n}(J_n(E))\ge
 \frac{|U|p_*\theta^2\eta}{512\cdot232\pi}
 \ge \frac{|U|p_*^2\theta^4}{2\cdot10^9 n^2}\ge b_n,
\]
since \(5000\cdot512\cdot232\pi<2\cdot10^9\). This contradicts item 4 for every \(n\) and proves \(4\Rightarrow5\).

⟨1⟩5. **QED.** The implications in ⟨1⟩1, ⟨1⟩3 and ⟨1⟩4 give equivalence. By A2 and A4 item 6 holds throughout the closed strips and exterior including their endpoints, so those points are regular in all three senses. At zero regularity forces \(C_2(0)=0\), hence two separate downward crossings by Theorem 5.


**Corollary 7E (separation and volume tests).** The following statements concern the benchmark.

1. If \(p=p_n(0;B)<p_B\), put \(z_p>0\) such that \(2\bar\Phi(z_p)=p\), where \(\bar\Phi\) is the standard normal upper tail. Then \(p>0\), and
\[
  \operatorname{dist}(0,S_{\exp})\ge\frac{\lambda}{8n+1}\,u_p,\qquad
  \bar\Phi(z_p-u_p)+\bar\Phi(z_p+u_p)=p_B,\quad u_p>0 .
  \tag{7.8}
\]
This is the sharp upper comparison for the shifted probability given only the probability and evenness of the event. If \(s>433/n\) and \(D_{r_n}([-s,s])< b_n\), then \(\operatorname{dist}(0,S_{\exp})\ge s-433/n\). Each separation applies also to \(S\).
2. For a compact interval \(I\) inside a bounded open interval \(J'\), and \(433/n<\operatorname{dist}(I,\mathbb R\setminus J')\), the maximum number of points of \(S_{\exp}\cap I\) at pairwise distances \(>866/n\) is at most \(D_{r_n}(J')/b_n\). In particular if \(D_R(J')\le C(1+R)^{-q}\) with \(q>2\), the upper box dimension of a nonempty \(S_{\exp}\cap I\) is at most \(3-q\) and \(S_{\exp}\cap I\) is empty for \(q>3\). On such an interval \(J'\) the Hall index is constant even with regularity defined by finite local second moment, and almost every energy in Lebesgue measure is exponentially regular. More generally, if every point off \(S\) has such a neighbourhood for some \(q>2\) depending on the point, the two variations of Theorem 5 agree.
3. At each point of \(S_{\exp}\), arbitrarily many disjoint shrinking filters can each give a polynomial lower bound for escape. Thus counting transport detections at that threshold cannot count Hall jumps.

⟨1⟩1. Formula (7.6) holds for each \(B\), with the corresponding threshold. At reference energy zero the event is even under simultaneous sign reversal by the checkerboard transformation of the homogeneous equation, preserving both norms. Its translated probability equals the integral of
\(L(Z)=e^{-u^2/2}\cosh(uZ)\)
on the event, \(u=(8n+1)s/\lambda\). If its original probability were zero, the test would pass at every energy by absolute continuity, contradicting Theorems 5 and 7D. For the set \(D'=\{|Z|\ge z_p\}\) of the same probability as the event \(D\),
\((\mathbf1_D-\mathbf1_{D'})(L(Z)-L(z_p))\le0\)
pointwise by monotonicity in \(|Z|\). Integration bounds the probability by the integral on \(D'\), equal by completing squares to the left side in the equation for \(u_p\) with \(u\) substituted. Equality occurs for \(D'\) within the class of even events. On \(u>0\) the bound increases strictly from \(p\) to one since its derivative is \(\rho(z_p-u)-\rho(z_p+u)>0\). This proves (7.8) by item 5 of Theorem 7D throughout the indicated open interval. The second separation follows from item 4 because every \(J_n(E)\) for \(|E|\le s-433/n\) is contained in the tested interval. Both separation tests give a central regular interval with zero index by oddness.

⟨1⟩2. The filters \(J_n(E)\) around the separated points are disjoint subsets of \(J'\). Add item 4 of Theorem 7D in contrapositive form. If the upper estimate holds, then the packing number is bounded by
\[
 \frac{2^q C\,9e\cdot 2\cdot10^9\cdot27^4}{\lambda}
 \frac{n^{3-q}}{a_n^2}
\]
since \(1+r_n\ge n/2\). This tends to zero for \(q>3\). A maximal separated list covers the set by intervals of radius \(866/n\). The definition by the limsup of the logarithm of the covering number divided by \(\log n\) gives the dimension claim, since \(a_n^{-2}\) grows as a fourth power of \(\lceil\log(2n)\rceil\). Radii between these consecutive radii give the same upper bound by monotonicity. The covering length tends to zero for \(q>2\). Exhaust \(J'\) by compact subintervals for the measure claim. Also \(\mathcal V(J')<\infty\) by summing \(R^{1-q}\) and including the finite initial terms. Proposition 3 gives constancy. Under the last hypothesis exponential regular cuts are dense off \(S\), so any finite list off \(S\) can be replaced in order by exponential regular cuts in the same constant neighbourhoods. The reverse inequality on variations follows from \(S\subset S_{\exp}\).

⟨1⟩3. Fix \(E\in S_{\exp}\), a positive integer \(j_0\) and \(n\ge1\). Take
\[
 U_{j,\pm}=E\pm[1100j,1100j+1]/n,\quad
 J_{j,\pm}=E\pm[1100j-500,1100j+501]/n,\qquad 1\le j\le j_0 .
\]
They give \(2j_0\) disjoint \(J\)'s. At every centre \(s\) in the \(U\)'s, (7.6) gives \(p_n(s;B(n))\ge p_*=a_n^2 e^{-(45(1100j_0+1))^2}\). In fact \(p_n(E;B(n))\ge a_n\) by Theorem 7D ⟨1⟩3, and Cauchy–Schwarz with the likelihood and its inverse bounds the translated probability below by the square of the original probability times \(e^{-(u')^2}\). Each filter admits the enlargement in (7.5) since \(16/\theta<432\). Thus ⟨1⟩4 of Theorem 7D gives
\[
 D_{r_n}(J_{j,\pm})\ge
 \frac{a_n^4 e^{-2(45(1100j_0+1))^2}}{2\cdot10^9\cdot27^4 n^3}.
\]
For \(j_0=\lfloor\sqrt{\log n}/10^5\rfloor\ge1\) the exponential factor is at least \(1/n\) since \(2(45\cdot1101/10^5)^2<1\). All these intervals approach that one point. No assertion about local maxima is involved.

⟨1⟩4. **QED.** The Gaussian rearrangement in ⟨1⟩1 separates hypotheses about zero from the packing and multiple detections in ⟨1⟩2–3. One cannot read four critical energies from four disjoint filters alone.

**Corollary 7F (nested covers and signed counts).** There are two separate sequences of finite interval covers decreasing to \(S_{\exp}\). One uses only finite-square probabilities. The other uses only the energy-resolved plateau. In either construction the sum of absolute changes across the components increases weakly to \(V_{\rm Hall}(\mathbb R\setminus S_{\exp})\). The signed changes require regular cut markers as additional data. In particular at finite variation this count eventually stabilises exactly, with no claimed a priori stopping time.

⟨1⟩1. Start with the union of the three closed windows. For the first construction intersect successively with
\[
  \{E:p_n(E;B(n))\ge p_{B(n)}/2\},\quad n=1,2,\ldots .
\]
Each retains \(S_{\exp}\) in its interior by Theorem 7D. The probability is real analytic by (7.6), using the integrable majorant \(e^{C|Z|+C^2/2}\) on complex disks \(|u'|\le C\) to integrate the power series. It cannot be identically the threshold because \(S_{\exp}\) is nonempty and gives strictly higher values. Zeros of the difference from the threshold are isolated by the first nonzero Taylor coefficient and continuation on the line. There are finitely many in the compact windows. Hence every intersection through step \(n\) is a finite union of compact intervals, allowing singletons. At every exponential regular point the probability is eventually below threshold. Indeed in Theorem 7D ⟨1⟩3 ⟨2⟩2 replace \(a_n\) by \(p_{B(n)}/2\) on any subsequence with the reverse inequality. The same comparison contradicts item 6 since this threshold is a constant times \(\lceil\log(2n)\rceil^{-4}\).

⟨1⟩2. For the second construction at step \(n\) intersect with the union of the closed grid intervals \([j/n,(j+1)/n]\) meeting the windows for which
\[
 D_{r_n}([(j-433)/n,(j+434)/n])\ \ge\ b_n .
\]
Every cell containing any exceptional point qualifies by Theorem 7D item 4. At grid boundaries this includes both adjacent cells, and all exceptional points are interior to the initial windows. Conversely if \(E\) is regular, every enlarged cell corresponding to a cell containing it eventually lies within its neighbourhood from item 3. Exponential decay beats \(b_n\), excluding \(E\). This proves the claimed intersection in both constructions.

⟨1⟩3. **QED.** The endpoints of all components after any step are exponentially regular, as \(S_{\exp}\) lies strictly inside the covers. Form the sum of absolute differences of endpoint markers of those components. The intervening gaps have constant marker by Proposition 3, including the endpoints by local constancy. Hence the sum equals the variation on the complement of the interior of the cover. Indeed its ordered endpoints realise that variation and adding more points there gives only repeats. These complements increase and exhaust the regular set. Every finite regular partition appears after finitely many steps, proving the limit and, by integrality, eventual equality for finite variation. The two sequences need not agree at any fixed step. The construction uses all preceding tests to remove false detections of the kind in Corollary 7E.

**Proposition 7G (spectral weight even conditional on the exterior).** Write \(\mathscr F_x\) for the variables outside \(x\) and its four nearest neighbours. For every fixed \(T>0\) the conditional mean site measure obeys, almost surely,
\[
  2\bar\Phi(40/T)\,W_0 e^{-25(|s|+T)^2/2}\,ds
 \ \le\ \mathbb E[\mu_x(ds)\mid\mathscr F_x]\ \le\ W_0\,ds .
 \tag{7.9}
\]
One can replace the lower density by
\[
 W_0\,\mathbb E_Z e^{-25(|s|+40/|Z|)^2/2}
 \ \ge\ W_0\exp\!\left(-\tfrac{25}2(1+\delta)s^2-200\sqrt{1+1/\delta}\right)
 \quad(\delta>0),
 \tag{7.10}
\]
where \(Z\) is standard normal. The continuous lower density on the left has value \(W_0e^{-200}\) at zero. In particular the entire real line is the almost sure spectrum. This strengthens the spectral support observation in [B1 §10](../proofs/B1.md). The bound is on a conditional **mean** and allows singular sample measures.

⟨1⟩1. Work first on any finite open square containing the five sites. Denote by \(h\) the column of couplings from \(x\) to the neighbours, of squared norm four, extended by zeros when needed. Write \(K'\) for the deletion of \(x\) and \(z=s+i\eta,\ \eta>0\). The diagonal inverse is
\[
  (\lambda v_x-z-\Sigma(z))^{-1},\qquad \Sigma(z)=h^*(K'-z)^{-1}h .
\]
Condition on all sites except \(x\). The conditional mean spectral measure in this square has density, almost everywhere,
\[
   W_0\exp(-25(s+\Sigma(s))^2/2).
\]
Indeed the imaginary part divided by \(\pi\), averaged over \(\lambda v_x\), is the convolution of the site density with the Poisson kernel of width \(\eta+\Im\Sigma(z)\) evaluated at \(s+\Re\Sigma(z)\). It is bounded by \(W_0\). At every energy outside the finite spectrum of \(K'\) this width tends to zero and the centre has the displayed real limit. Test against a continuous compactly supported function. On the measure side convolution by the Poisson kernel of width \(\eta\) converges to the test function boundedly, by splitting at any fixed positive radius. On the density side use the uniform upper bound and dominated convergence. This gives the identity without a random change of spectral variables.

⟨1⟩2. Fix the variables outside the five sites and the centred deviations of the four neighbour potentials from their mean \(w\), taking the potentials in hopping units. Then \(w\) is independent Gaussian of standard deviation \(\lambda/2=1/10\), by orthogonal decomposition. For real \(s\) off the finite spectrum of the deletion of all five sites, Schur inversion onto the neighbours gives
\[
   \Sigma(s)=\sum_{\nu=1}^d \frac{a_\nu}{w-t_\nu},
   \quad t_1<\cdots<t_d,\quad a_\nu>0,\quad\sum_\nu a_\nu=4 .
\]
Indeed the reduced neighbour matrix is \(w\) times the identity plus a fixed Hermitian matrix, and the residues are the squared norms of the projections of \(h\) onto its eigenspaces. Discard zero residues. For each such \(s\) the finite exceptional choices of \(w\) have probability zero.

⟨2⟩1. For \(F(w)=\sum_\nu a_\nu/(w-t_\nu)\), the Lebesgue length of \(\{F>T\}\) is \(4/T\). On each interval to the right of a pole up to the next pole or infinity, \(F\) decreases strictly from infinity to minus infinity or zero. Hence the lengths sum to \(\sum_\nu(r_\nu-t_\nu)\) where the \(r_\nu\) solve \(F=T\). These are all the roots of
\[
  T\prod_\nu(w-t_\nu)-\sum_\nu a_\nu\prod_{\mu\ne\nu}(w-t_\mu)=0 .
\]
The coefficient of degree \(d-1\) gives the length by the sum of roots. Reflecting \(w\) and the poles gives length \(4/T\) also for \(\{F<-T\}\).

⟨2⟩2. The Gaussian probability of a set of length \(8/T\) is bounded by that of \([-4/T,4/T]\). Subtract the density at \(4/T\) before integrating the difference of the two indicators, which makes the difference of integrals nonpositive by monotonicity in \(|w|\). Thus the probability of \(|\Sigma(s)|\le T\) is at least \(2\bar\Phi(40/T)\). On this event the density from ⟨1⟩1 is at least \(W_0 e^{-25(|s|+T)^2/2}\). Integrate in the centred deviations and in \(s\) by Tonelli, discarding the finite exceptional spectra as in ⟨1⟩1. This proves both inequalities conditional on the exterior, uniformly in the square.

⟨2⟩3. The preceding distribution bound holds for every \(T>0\). Its right side is \(\Pr(40/|Z|\le T)\). Hence \(|\Sigma(s)|\) has at least as large an expectation of any bounded decreasing nonnegative continuous function as \(40/|Z|\), by integrating the probabilities of its sublevel intervals in the argument of that function. Apply this to \(u\mapsto e^{-25(|s|+u)^2/2}\) and use \(|s+\Sigma(s)|\le |s|+|\Sigma(s)|\). This gives the first expression in (7.10) by the same averaging as in ⟨2⟩2. It also dominates the lower bound in (7.9) by restricting to \(40/|Z|\le T\).

⟨2⟩4. Use \((a+b)^2\le(1+\delta)a^2+(1+1/\delta)b^2\) and \(\mathbb E e^{-c^2/(2Z^2)}=e^{-c}\) for \(c>0\). For the latter, on \(u>0\) substitute \(v=u-c/u\) in the integral over the positive half-line with the doubled normal density. Then \(u^2+c^2/u^2=v^2+2c\) and \(du/dv=(1+v/\sqrt{v^2+4c})/2\). The odd term vanishes by symmetry, proving the formula. This proves (7.10), including equality of the stated value at zero by \(c=200\) and continuity by domination.

⟨1⟩3. **QED.** For a nonnegative continuous compactly supported test function multiply the finite inequalities by any indicator in \(\mathscr F_x\) and average. Independence includes unused exterior variables. Take increasing open squares by A1 and dominated convergence against the bounded test. Arbitrary exterior indicators give the conditional inequality almost surely. A countable uniformly dense family of such tests on each integer compact interval gives it simultaneously as a measure inequality by approximation and regularity, using the product conditional law on the five sites. For every rational open interval the averaged site mass is positive by (7.9), so nonvanishing of its spectral projection has positive probability. That event is invariant under every magnetic shift and has probability one by the iid argument of Lemma 2 ⟨1⟩4. Intersect over the countable basis of rational intervals. This proves full spectral support even in the certified strips.

## 8. What identical plateau data can conceal

**Scope.** We retain magnetic covariance at \(1/3\), ergodicity, statistical checkerboard reflection, simple pure point spectrum in the sense of a complete eigenbasis, finite mean-square hopping range and exponential localisation off a closed countable set, finite in all but one assignment. We give up the prescribed nearest-neighbour hopping and the additive iid potential. This is a test of inference from the remaining data. The construction also preserves the three clean spectral group projections at cuts \(\pm g\). All the assignments in Theorem 8B below use the same rays.

**Lemma 8A (one extraction).** From a periodic analytic projection fibre of constant rank \(d'\ge2\) one can extract a rank-one subprojection generated by orthonormal translates of an exponentially decaying vector. The residual is periodic analytic. The controls (8.1)–(8.4) below allow iteration even on a sequence of enlarging periods.

⟨1⟩1. We control displacements and derivatives. For an ordinary periodic projection \(P'\) of period \(L\) in each direction, use cells \(Lz+r\), \(r\in\{0,\dots,L-1\}^2\), and the Fourier convention of §1 in both cell variables. Let \(p(k)\) be its real-analytic periodic projection fibre of constant rank \(d'\). Put
\[
 H(p)=\left(\int\sum_{j=1}^2\|\partial_{k_j}p\|_{\rm HS}^2\right)^{1/2},
 \qquad
 \mathcal R_L(P')=L^{-2}\sum_r\sum_x |x-r|_2^2|P'(x,r)|^2,
\]
with normalized Haar integrals. Use \(H\) with the vector norm for vector sections. Parseval and the coordinate action in §1 give
\[
 \mathcal R_L(P')=L^{-2}\int\sum_j\|iL\partial_{k_j}p+[D_j',p]\|_{\rm HS}^2,
 \quad D_j'=\operatorname{diag}_r r_j,\qquad
 \left|\sqrt{\mathcal R_L(P')}-H(p)\right|\le 2\sqrt{2d'} .
 \tag{8.1}
\]
Indeed each commutator has Hilbert–Schmidt norm bounded by \(2L\sqrt{d'}\). The real-space formula shows that \(\mathcal R_L\) does not change upon enlarging the period by an integer factor.

⟨1⟩2. For \(d'\ge2\) choose a constant complex vector \(\zeta'\) with \(p(k)\zeta'\ne0\) everywhere. We make the choice with quantitative derivative control below. To verify availability take a vector with independent standard circular Gaussian entries of density \(\pi^{-1}e^{-|z|^2}\), formed from real Gaussians. At any fixed momentum the squared projected length is the sum of \(d'\) independent mean-one exponentials by unitary invariance. Its small-ball probability at radius \(a''\) is at most \((a'')^{2d'}/d'!\), by integrating the bounded joint density of their squares over the simplex. On \(\|\zeta'\|\le N\), a zero would imply projected length \(\le\sqrt2\,N L'/n\) at some point of a grid of mesh at most \(1/n\) with at most \((8n)^2\) points, \(L'\) the supremum of the differential norm of \(p\). Union bounding and letting \(n\to\infty\), then taking the union over integer \(N\), gives probability zero of a zero.

⟨1⟩3. Write \(h'=p\zeta'/\|p\zeta'\|,\ q=p-h'h'^*\). Both are real analytic and periodic almost surely. We verify
\[
 \mathbb E_{\zeta'} H(q)^2=H(p)^2,\qquad
 \mathbb E_{\zeta'} H(h')^2\le H(p)^2.
 \tag{8.2}
\]
At a fixed \(k,j\), set \(D'=(1-p)(\partial_{k_j}p)p\), \(a''=\|D'\|_{\rm HS}^2\). The derivative of \(p\) is \(D'+D'^*\), with squared norm \(2a''\). The length \(u'=\|p\zeta'\|\), the unit direction \(h'\) and \(z'=(1-p)\zeta'\) are independent at that momentum by Gaussian rotation invariance and polar coordinates. We have \(\mathbb E h'h'^*=p/d'\), \(\mathbb E z'z'^*=1-p\) and \(\mathbb E(1/(u')^2)=1/(d'-1)\) by the density \(t^{d'-1}e^{-t}/(d'-1)!\) of the sum of exponentials, obtained by convolution. Differentiating a vector divided by its norm removes the real radial component, so
\[
 \|\partial_{k_j}h'\|^2\le\|D'h'\|^2+\|D'^*z'\|^2/(u')^2 .
\]
The mean is at most \(a''/d'+a''/(d'-1)\le2a''\). For \(q\), its off-diagonal derivative from \(q\) to \(1-p\) is \(D'q\) by differentiating \(pq=q\). The block to \(h'h'^*\) has squared norm \(\|q\partial_{k_j} h'\|^2=\|qD'^*z'\|^2/(u')^2\), by differentiating \(qh'=0\). Their expected squared norms are \(a''(1-1/d')\) and \(a''(1-1/d')/(d'-1)\) respectively. These sum to \(a''\). The reverse blocks give the same total, while both diagonal blocks across \(q\) vanish. Integrating by Tonelli proves (8.2).

⟨1⟩4. Fix a deterministic zero-free choice at which
\[
 H(q)^2+\frac{H(h')^2}{1+H(p)}
 \le H(p)^2+\frac{H(p)^2}{1+H(p)} .
\]
Such a choice exists by (8.2), since a random variable strictly above the bound almost surely would have larger expectation. It gives \(H(q)\le H(p)+1,\ H(h')^2\le(1+H(p))^3\). The inverse transform \(w\) of \(h'\) has orthonormal translates by \(L\mathbb Z^2\) spanning the removed rank-one band, since multiplication by that unit section is an isometry of scalar \(L^2\) onto its range. Parseval applied to \(iL\partial_{k_j}+D_j'\) gives
\[
 L^{-2}\sum_x |x|_2^2 |w(x)|^2
 \le (H(h')+\sqrt2)^2\le 9(1+H(p))^3 .
 \tag{8.3}
\]
This construction reduces the fibre rank by one. By (8.1) the square root of the residual \(\mathcal R_L\) increases by at most \(1+4\sqrt{2d'}\), allowing for both changes of norm and the increase by one in \(H\).

⟨1⟩5. Each such translate family has an exponential envelope. In detail the periodic analytic functions extend to a complex strip about the real torus by local power series and compactness. Equivalently, starting with exponentially decaying kernels the fibre series is holomorphic there, and at each extraction division by the square root of the positive squared norm preserves a possibly smaller strip, using conjugation of the coefficients at conjugate arguments. Let \(n'\) be the smallest positive integer for which the vector extends holomorphically past \(|\Im k_j|\le1/n'\) with norm at most two on that strip, possible by continuity and unit real norm. Shifting each Fourier contour by \(1/n'\) with the appropriate sign bounds
\[
 |w(x)|\le 2e^{2/n'}\exp(-|x|_1/(Ln')) .
\]
This follows from \(|x|_1\le L|z|_1+2L\) in each cell \(Lz+r\). The residual kernel is exponentially bounded as well, by subtracting the translated rank-one sum. For a family with bound \(C'e^{-\beta |x|_1}\) about its anchors, the absolute product sum at \(x,y\) is bounded by
\[
 (C')^2\left(\frac{1+e^{-\beta/2}}{1-e^{-\beta/2}}\right)^2 e^{-\beta|x-y|_1/2}.
 \tag{8.4}
\]
Use the triangle inequality for half the exponent, drop the \(y\) factor in the remainder and sum over all possible lattice anchors. Thus all subsequent enlargements of the cell inherit analytic fibres by absolute convergence of the new Fourier series.

⟨1⟩6. **QED.** The choice in ⟨1⟩4 and the envelopes in ⟨1⟩5 give the extraction, with the estimates of ⟨1⟩1–5.

**Theorem 8B (one pinching, all variations).** There is **one** ergodic covariant ensemble of complete orthonormal rays with the following simultaneous assignments of energies.

* One gives just the three exceptional points \(-2g,0,2g\) with jumps \(+1,-2,+1\). Its projection at the cut zero has an exponential envelope and zero index.
* For every integer \(N\ge0\), another gives \(4+4N\) exceptional points, all active with unit jumps. For \(N=0\) they are \(-2g,-g/2,g/2,2g\), in order of signs \(+1,-1,-1,+1\).
* A further assignment gives infinitely many unit jumps and infinite variation. There are exactly two accumulation points and one-sided regular values fail to converge on the accumulating sides.

Here the two exponential definitions and \(S\) give the same indicated sets. Every assignment has the properties in the scope paragraph, the same density of states, strictly positive almost everywhere on the whole line, and the same cut markers as §1 on the two strips and exterior. All have identical sample pinching maps and identical limiting averaged channels on trace-class inputs, even for the individual-time limit. Their common plateau satisfies
\[
 \lim_{R\to\infty}R^2P_R^{\rm aux}(\infty)=\infty,\qquad
 P_R^{\rm aux}(\infty)=O\big((1+\log R)^{13/2}/R^2\big).
\]
The superscript refers only to these auxiliary operators. In particular neither finite variation nor the number of isolated active points is determined by these plateau data.

⟨1⟩1. We construct a fixed hierarchy of periodic projections at \(L_k=18\cdot3^k\), \(k\ge0\), before randomising its origin.

⟨2⟩1. Write \(P_{\rm lo},P_{\rm mid},P_{\rm hi}\) for the three exact clean band projections. They have exponential envelopes by §1 at zero coupling. Since \(\Gamma\) commutes with \(P_{\rm mid}\), split it into \(P_{\rm ev},P_{\rm od}=P_{\rm mid}(1\pm\Gamma)/2\), with the plus sign for even. Magnetic translations on \(L_k\mathbb Z^2\) are ordinary translations and preserve parity. Each clean band has diagonal \(1/3\) by magnetic covariance and the rank-one fibres. Thus the four periodic parent ranks at \(L_0\) are \(108,108,54,54\) in lower, upper, even, odd order. Indeed continuous fibre ranks are constant and their integrals equal the sum of the diagonals on one period cell.

⟨2⟩2. In the lower and even parents separately apply Lemma 8A until rank one remains. At each subsequent level enlarge the period by three in both directions. The residual rank becomes nine since its trace per site is unchanged. Again extract down to rank one. On the lower side keep every extracted translate family as rays. On the even side at each level \(j\) use the **first two** extracted unit sections as the columns of a two-frame \(Z_j\), keeping the other extracted families as rays. In the two-frame use the complementary line projections
\[
 q_+(k',l')=\tfrac12\begin{pmatrix}1+n_3&n_1-i n_2\\
   n_1+i n_2&1-n_3\end{pmatrix},\qquad q_-=1-q_+,\qquad
 n=\frac{a}{|a|_2},\qquad a=(\sin k',\sin l',-1+\cos k'+\cos l').
\]
Here \(k',l'\) denote cell momenta. We have \(|a|_2^2=1+2(1-\cos k')(1-\cos l')\ge1\). Direct multiplication gives analytic rank-one projections. Call their embeddings \(P_{j,\pm}\), of fibres \(Z_jq_\pm Z_j^*\). At each level \(k>j\) enlarge each of these two residual lines and extract eight translate families of rays down to rank one, with no further subdivisions in these branches. At \(k=j\) there are no rays yet from those two lines. All extractions use analytic fibres because the embedded projections also have exponential kernels. Indeed a bounded matrix extension of sup norm \(C'\) past a strip of half-width \(1/n'\) gives the bound \(C'e^{2/n'}\exp(-|x-y|_1/(L_j n'))\) by the contour argument of Lemma 8A.

⟨2⟩3. Assign to a periodic block its marker averaged over one period cell. Equivalently translate it by a uniform magnetic offset since the coordinate constants cancel and the diagonal curvature shifts. In the formula of §1 ⟨1⟩2 both coordinates now act by \(iL_j\partial+D'\) as in (8.1). Terms with one internal coordinate integrate to zero by the block identity of that step. The two-internal term has trace
\[
 -\operatorname{tr}pD_1'(1-p)D_2'p+
 \operatorname{tr}pD_2'(1-p)D_1'p=0
\]
by commutation of \(D_1',D_2'\) and vanishing trace of the compressed commutator. The derivative factors cancel the cell area, giving \(1/(2\pi i)\) times the unnormalised curvature integral. The section \(q_+(0,1)^t\), meaning projection of the constant second basis vector, has its sole zero at the north pole \((k',l')=(0,0)\), since the simultaneous sine zeros give last coordinates \(1,-1,-1,-3\) for \(a\). A unit frame there with positive first component is proportional to \((1,(n_1+i n_2)/(1+n_3))^t\) and its second component has linear part \((k'+il')/2\). Thus the overlap scalar on a small positively oriented circle has winding \(-1\), unchanged when embedding both frames by \(Z_j\). The boundary calculation of §1 ⟨1⟩4 gives marker \(+1\). The full two-frame span has zero marker by additivity applied to its two original globally framed lines, whose curvature integrals vanish by the exact differential in §1. Hence \(P_{j,-}\) has marker \(-1\). The even and odd projections have equal cell-averaged marker by a horizontal one-site translation, so each has marker \(-1\) by additivity and the clean value \(-2\). Translation and conjugation by \(\Gamma\) preserve each block marker, without complementing the block.

⟨2⟩4. Put \(d_k=(L_k/2,0)\), of odd parity. For the upper and odd parents take the rays at level \(k\) to be the \(T_{d_k}\Gamma\) images of their lower and even counterparts, respectively, including their branches. Indeed \(d_{k+1}-d_k=(L_k,0)\), so a single \(T_{d_k}\Gamma\) carries the whole prefix through \(k\) to its partner as a set of rays, with the indicated pairing of families. Translation by a multiple of an earlier period permutes that family, the magnetic cocycle is scalar, and shifts conjugate \(\Gamma\) into signed copies of itself. This also carries the two parents onto the required partners by clean spectral reflection and parity. Consequently distinct labelled rays are orthogonal, and the residual ranks are paired. Choose anchors at the lattice of translates for each family, translating the anchors together with the rays.

⟨1⟩2. We record uniform controls at each level. Set \(d=108,\ A=1+4\sqrt{2d}\), let \(D_0'\) be the maximum initial \(\sqrt{\mathcal R_{L_0}}\) of the four parents, and put
\[
 \delta_k=D_0'+1+2\sqrt{2d}+d A(k+1),\qquad \beta_k'=8\delta_k^{3/2}.
\]
All ranks before extraction are at most \(d\), and (8.1) shows \(1+H(p)\le\delta_k\) at each extraction on the two main sequences through level \(k\), using at most \(d\) extractions per sequence per level. By Lemma 8A,
\(H(Z_j)\le\sqrt2\,\delta_j^{3/2}\)
using the Hilbert–Schmidt norm. Also \(H(q_\pm)\le1\) since the two derivatives of \(a\) have unit norm, differentiating its normalization contracts them, and each differentiated matrix has squared Hilbert–Schmidt norm \(|\partial n|^2/2\). Thus
\[
 \sqrt{\mathcal R_{L_j}(P_{j,\pm})}
 \le 2\sqrt2\,\delta_j^{3/2}+1+2\sqrt2\le7\delta_j^{3/2}.
 \tag{8.5}
\]
Further extractions along each new branch increase this square root by at most \(dA\) per level. Applying (8.1) again gives \(1+H(p)\le\beta_k'\) at every extraction at level \(k\). Hence (8.3) bounds the anchor second moment per site by \(9(\beta_k')^3\) for every family. The partner has identical absolute moments. There are at most \(4d(k+1)\) translate families of rays at level \(k\), by counting the two main sequences, the \(2k\) previously born lines on the even side and their partners.

⟨1⟩3. Randomise the origin and introduce the common marks.

⟨2⟩1. Use a uniform \(a_0\bmod L_0\), then \(a_{k+1}=a_k+L_k u_k\) with independent uniform pairs \(u_k\in\{0,1,2\}^2\). At level \(k\) translate all the rays and anchors by \(T_{a_k}\), using the displacement only on anchors. These compatible offsets translate every finite prefix by its last offset. Each remaining rank-one residual per cell at level \(k\) now has expected diagonal \(1/L_k^2\) everywhere. There are \(4+4(k+1)\) such residuals including the newly born lines. The total residual projections decrease and the expected diagonals tend to zero. Monotonicity and countability give almost sure convergence of all these diagonals to zero simultaneously. They are the squared norms of residual columns, so strong convergence follows by density. This proves completeness and also exhaustion in each fixed branch. The translated lower and upper parents are unchanged. The translated even and odd parents can exchange by parity. Below, names of blocks refer to their translated versions.

⟨2⟩2. Assign independent standard Gaussian marks, independent also of the offsets, to the countably many rays, indexed by family, level and lattice anchor in the initial coordinates. Offsets can equally be sampled from other independent Gaussians by uniform quantiles. Translation adds the same displacement to all compatible offsets modulo their respective periods and transports marks along the induced bijections of rays. All prefixes have unchanged uniform law. Conditional product laws are unchanged, and the shifts compose on rays because the cocycle is scalar. Likewise conjugating the rays by \(\Gamma\) exchanges the partners after adding the compatible \(d_k\) to the offsets, since \(2d_k\) is a period. The induced permutation transports the independent marks. This gives invariance under the checkerboard operation with energy negation once the energy laws below are paired.


⟨2⟩3. The shift action on offsets and marks is ergodic. Approximate the indicator of an invariant event in \(L^2\) by a bounded cylinder function of an offset prefix and finitely many ray marks, all through level \(k\), by density for countable product coordinates. Translate this function along a sufficiently widely spaced arithmetic progression of multiples of \(L_k e_1\). These shifts preserve the offset prefix and send the indicated mark indices to disjoint sets, since they act on each lower period lattice by ordinary shifts of the anchors. Conditional on the entire offset sequence, the translates are independent, with a common conditional expectation depending only on the prefix. Their arithmetic averages converge to this conditional expectation in \(L^2\) by the variance formula. By invariance the averages approximate the indicator with no larger error than the original cylinder function. Hence the indicator is measurable with respect to the offsets alone. Its conditional expectation given any offset prefix is translation invariant on the finite uniform torus, hence constant by transitivity. Density of the finite prefix functions now proves that the indicator itself is constant. The operator law as a factor is therefore ergodic. This argument uses the sample space of offsets and marks, discarding any extra randomness used to generate them.

⟨1⟩4. We assign independent energies conditional on the geometry. Use the Gaussian distribution function of a ray's mark and the quantile of normalized length on the prescribed parameter or energy set. Use negatives of the same laws for the partner rays with their own marks. All endpoint choices in the distributions are immaterial.

⟨2⟩1. On the lower side put \(U_{-1}=(0,1)\) and let \(U_k\) be centred at \(1/2\) of length \(3/L_k^2\). At level \(k\) take the parameter \(u\) uniform on \(U_{k-1}\setminus U_k\) and energy
\[
 -g+\frac{g}{\log 2}\log u .
\]
The mean trace of this level equals one third the length of the parameter set by subtracting successive residuals. The total law in this parent is the pushforward of one third of uniform measure. The limiting energy is \(-2g\).

⟨2⟩2. On the even side set \(z=-g/2\). For \(N\in\{0,1,\ldots,\infty\}\) distinguish the pairs \(0\le j<N\). The three-point assignment distinguishes no pairs. Use \(N=0\) in its mass calculations. Allocate to the distinguished lines \(P_{j,+},P_{j,-}\), in that order, successive intervals in \((-g,0)\), each of length \(6g/L_j^2\), starting with \(j=0\) at
\[
 z-w_\infty,\qquad
 w_\infty=\sum_{j=0}^\infty12g/L_j^2=g/24 .
\]
Thus even for infinitely many pairs these intervals end at or below \(z\). Write \(z_{j,\pm}\) for the midpoints. In each allocated interval \(V_j'\) take concentric nested intervals of lengths \(6g/L_k^2\), \(k\ge j\), starting with the entire interval at \(k=j\). For the rays of its branch at level \(k>j\), use energy uniform on the part lost in passing from \(k-1\) to \(k\). The trace per site of these rays is \(1/L_{k-1}^2-1/L_k^2\), exactly the length lost divided by \(6g\). The limiting energy is \(z_{j,\pm}\).

⟨2⟩3. Group all the remaining even rays, including all undistinguished branches, by level. The mean mass of these rays **after** level \(k\) is
\[
 s_k=
 \frac{1+2\,\#\{0\le j\le k:j\ge N\}}{L_k^2}
       -\sum_{k<j<N}\frac{2}{L_j^2}.
 \tag{8.6}
\]
Indeed the main residual of rank one still contains every future distinguished pair. Subtract their full masses, then include the residuals of the already born undistinguished lines. The partition into rays is complete by ⟨1⟩3. In particular \(s_k\) decreases to zero, with
\(3/(4L_k^2)\le s_k\le(2k+3)/L_k^2\)
by the geometric tail. For the split assignments take intervals \(V_k=(z,z+6g s_k)\), and for the three-point assignment take \(V_k=(-6g s_k,0)\). They fit in the unallocated part since \(6g s_0\le g/18\). Use uniform energy on \(V_{k-1}\setminus V_k\) at \(k\ge1\), and at level zero on the whole unallocated part of \((-g,0)\) minus \(V_0\). Again the trace weights are precisely the lengths divided by \(6g\), including level zero because the total even mass is \(1/6\). The limiting energy of this group is \(z\) for the split assignments and zero for the three-point assignment. Null differences of windows have no rays, since any translate family contributes positive trace.

⟨2⟩4. Define the diagonal operator in this complete basis with domain of square-summable energy-weighted coefficients. Scalar resolvents give self-adjointness, and countable series give measurability of the projections. All eigenvalues are almost surely distinct, simultaneously for these countably many assignments, by conditional independence, densities and countability. The laws are covariant and symmetric under \(K_{\rm aux}\mapsto-\Gamma K_{\rm aux}\Gamma\) by ⟨1⟩3 since the rules agree within each family and reflect on its partner. They are ergodic factors of that action. The trace weights proved above give the same density in all cases,
\[
 \frac{1}{6g}\quad (|E|<g),\qquad
 \frac{\log 2}{3g}\,2^{1-|E|/g}\quad (|E|>g),
\]
the latter by inversion of the logarithm. This has finite second moment. By covariance and nonnegativity all site vectors almost surely belong to the domain. Every deterministic singleton has zero projection almost surely. By the energy ranges, the three group projections cut at \(-g,g\) are the exact clean ones.

⟨1⟩5. We verify the hopping and plateau estimates. The countably many distinguished blocks require control **before** estimating the displacements of the individual rays.

⟨2⟩1. Let \(K_*\) equal the limiting energies on the respective groups. For the even parent this is the common residual limit times the full parent, plus, in a split assignment, the corrections
\[
  \sum_{j<N,\ \sigma=\pm}(z_{j,\sigma}-z)P_{j,\sigma}.
\]
The analogous reflected expression holds for the partner. Since \(|z_{j,\sigma}-z|\le(27/2)g/L_j^2\) by the tail sum, this series converges absolutely in operator norm. In the square-root mean squared displacement norm its sum of norms is at most
\[
 189g\sum_{j\ge0}\delta_j^{3/2}/L_j^2<\infty
\]
by (8.5) and uniform offsets. Indeed the squared norm equals the cell average of (8.1) for each block. The triangle inequality and passage entrywise by Fatou give the same bound on the limit. The full parents have exponential envelopes, so \(K_*\) has finite expected squared hopping range.

⟨2⟩2. On a ray \(f\) at level \(k\) let \(\Delta_f\) be the actual energy minus its designated limiting energy. Uniformly conditional on the geometry,
\[
 \mathbb E|\Delta_f|^2\le16g^2 (k+1)^2\,9^{-2k}.
 \tag{8.7}
\]
For \(k\ge1\) the bound holds pointwise before squaring with \(4g(k+1)9^{-k}\). Indeed the remaining even group has deviations at most \(6g s_{k-1}\le 6g(2k+1)/L_{k-1}^2\), and distinguished lines at most \(3g/L_{k-1}^2\). On the lower side \(u\ge 11/24\), \(\log 2\ge2/3\) by convexity of \(1/x\) on \([1,2]\), so the derivative is bounded by \(4g\) and \(|u-1/2|\le3/(2L_{k-1}^2)\). Partners have the same bounds. At level zero the central deviations are bounded by \(g\). For the lower side integrate \(g^2(1+\log(u)/\log 2)^2\) over the unit interval to get \(g^2(1-2/\log 2+2/(\log 2)^2)\le(11/2)g^2\). Conditioning on length \(1-3/L_0^2\) costs at most \(12/11\).

⟨2⟩3. For each family at level \(k\) the expected sum per site of squared vector offsets about the anchor is \(L_k^{-2}\sum_x|x|_2^2|w(x)|^2\), by the uniform offset of the period lattice and unimodular phases. For the residual operator form the two kernels
\[
 Y_j'(x,y)=\sum_f \Delta_f (x_j-a'_j(f)) f(x)\overline{f(y)}
\]
where \(a'(f)\) is the translated anchor. At every site the row coefficients in the orthonormal basis are almost surely square summable, since the total expected squared norm of the two rows is bounded by
\[
 4d\cdot9\cdot16g^2\sum_{k\ge0}(k+1)^3(\beta_k')^3\,9^{-2k}<\infty
\]
by ⟨1⟩2 and (8.7). The series of entries converge absolutely by Cauchy–Schwarz. Subtracting the adjoint entry cancels the real anchors and gives \((x_j-y_j)(K_{\rm aux}-K_*)(x,y)\), using the site-vector domain. Expected row and column sums of squares agree by covariance, so the residual squared range is at most four times the displayed bound. Adding \(K_*\) preserves finiteness.

⟨2⟩4. For each family the atomic second displacement moment per site is bounded by \(18(\beta_k')^3\). Indeed averaging over the anchors gives \(L_k^{-2}\sum_{x,y}|x-y|_2^2 |w(x)|^2|w(y)|^2\), twice the summed spatial variance per site by expanding the square. Use the anchor in place of the mean and (8.3). For \(R\ge1,\ h=\lceil\log_3 R\rceil\), bound the tail through level \(h\) by its second moment divided by \(R^2\), then add all remaining mass from ⟨1⟩3. This gives
\[
 P_R^{\rm aux}(\infty)\le
 \frac{72 d(h+1)^2(\beta_h')^3+(4+4(h+1))/L_0^2}{R^2}.
\]
Since \(\delta_h\) is affine in \(h\), this proves the stated upper bound.

⟨1⟩6. We compute the exceptional sets and markers using only the covariant trace part of §§2–4.

⟨2⟩1. Let the list consist of the outer limits \(\pm2g\), the common residual central limit and its reflection, and every distinguished midpoint and its reflection. This is a closed set, since for \(N=\infty\) the midpoints can accumulate only at \(z,-z\), themselves on the list. Every compact interval disjoint from the list meets energies only of finitely many levels by the pointwise bound in ⟨1⟩5 ⟨2⟩2 for \(k\ge1\). Summing (8.4) over the finitely many families bounds the full spectral total variation exponentially on this interval. Both definitions of exponential regularity and the finite local second moment consequently hold there by the direct spectral expansion.

⟨2⟩2. Any covariant energy selection within finitely many levels gives an exponentially bounded projection by (8.4). Its escape \(D_R\) decays exponentially by the same estimate, using the sum of absolute products to dominate the sum of their squares and summing the exponential tail. Hence its marker vanishes by (4.1). To apply that argument one may use the explicit ray listing and use the fixed magnetic bond phases of §1 for the gauge choice on labels. The row-column identity for cyclicity follows by translation invariance and Cauchy–Schwarz as in Lemma 2. Simplicity, covariance, and finite \(\mathcal D\) have just been checked. Integrality on a general disorder space is unnecessary.

⟨2⟩3. At a cut off the list, include the full blocks whose limits have been passed, and add or remove the appropriate selections from finitely many levels. This is exact by the positive distance to the list and (8.7)'s pointwise bound for positive levels. The block sum is always a finite sum or difference of analytic blocks. Indeed on the negative central side, below \(z\) only finitely many distinguished midpoints have been passed, while above \(z\) the full even parent has been passed in a split assignment. For the reflected side use complements inside its parent. In the three-point assignment each whole parent is treated by its one limit. Thus the cut has an exponential envelope. The corrections have zero marker by ⟨2⟩2, using orthogonal additivity for removals from the included projection and additions from the excluded projection. Therefore the marker at each such cut is exactly that of the block sum.

⟨2⟩4. The outer jumps are \(+1,+1\). Every distinguished pair contributes \(+1,-1\) in that order on the negative side and in reverse order on the reflected side with the same individual signs. A finite number of such pairs removes total marker zero from the even parent, leaving \(-1\), and likewise in the partner. Thus the remaining jumps are \(-1,-1\) at \(z,-z\) or \(-2\) at zero. In the infinite assignment the alternating increments give two different regular values arbitrarily close on the accumulating sides, so there is no one-sided limit there. At zero in all assignments the cut is exactly the lower plus the translated even parent, with an exponential envelope and marker \(1-1=0\). The two strips and exterior meet no limits and have the asserted values by their order among the limits.

⟨2⟩5. Each isolated listed point belongs to \(S\). In any neighbourhood take regular endpoints close enough to bracket just that point. The marker of their interval equals the nonzero difference by additivity. Equation (4.1) forces a positive \(\liminf_m m^2 D_m\) on the interval, hence divergence of (3.1) by the harmonic series. Include the two accumulation points by closedness. Together with ⟨2⟩1 this proves equality of all three exceptional sets with the list. Arbitrarily many disjoint fixed brackets in the infinite assignment give an arbitrarily large lower bound on \(\liminf_R R^2P_R^{\rm aux}(\infty)\) by summing (4.1). This proves divergence for that assignment.

⟨1⟩7. We check the equality of limiting channels.


⟨2⟩1. For any one of these assignments the atomic pinching of a trace-class input \(A'\) is
\[
  \sum_f \langle f,A'f\rangle\,|f\rangle\langle f|.
\]
This series converges absolutely in trace norm, since for any finite sublist the sum of absolute diagonal entries is bounded by \(\|A'\|_1\) by testing against a contraction diagonal in those rays with matching phases. Simplicity and completeness identify the rays with the full atomic resolution in each assignment. The formula is identical for all of them on the common probability-one event, simultaneously for every input. Its expectation therefore gives the same whole plateau. For two fixed local probes the translation sum of the plateau pairings is also absolutely convergent. For a matrix unit on sites \(y,z\) and a trace-class output \(D'\), \(\sum_x |D'(x+y,x+z)|\le\|D'\|_1\) by testing finite subsums with a translated partial isometry carrying matching phases. A finite linear combination and the unimodular magnetic phases preserve finiteness. All the plateau bilinear forms at every radius agree.

⟨2⟩2. Condition on the rays and offsets. For fixed \(x,y,A'\), expansion of the entry of the conjugated operator in the rays has absolute coefficient sum at most
\[
 \left(\sum_{f,h}|f(x)|^2|h(y)|^2\right)^{1/2}
 \left(\sum_{f,h}|\langle f,A'h\rangle|^2\right)^{1/2}
 =\|A'\|_{\rm HS}.
\]
Each pair of distinct rays has independent conditional energies with integrable densities by the normalized length laws and the logarithmic change of variables. Their conditional difference-phase average tends to zero by the Riemann–Lebesgue lemma. Dominated convergence first over the rays and then in the geometry leaves precisely the common averaged pinching in each entry.

⟨2⟩3. On a positive input of trace \(t'\), all averaged outputs \(Y\) and their proposed limit are positive with trace \(t'\) by completeness. For finite site projection \(P'\), write \(e'=\operatorname{Tr}((1-P')Y)\). Factoring through \(Y^{1/2}\) and applying Hilbert–Schmidt Cauchy–Schwarz bounds the trace norm of each off-diagonal block by \(\sqrt{t'e'}\). Hence \(\|Y-P'YP'\|_1\le e'+2\sqrt{t'e'}\). Choose \(P'\) so the limiting tail trace is arbitrarily small. The finite blocks converge in trace norm by entry convergence and their tail traces converge by trace preservation. This proves trace-norm convergence on positive inputs, and decomposition of real and imaginary parts into positive and negative parts proves it on all trace-class inputs.

⟨1⟩8. **QED.** The common ray ensemble and laws were proved in ⟨1⟩1–4, the range and upper bound in ⟨1⟩5, and the exceptional sets and lower bound in ⟨1⟩6. Step ⟨1⟩7 transfers the divergence to every assignment through the identical pinching. Any rank statistic depending solely on the plateau pairings also agrees wherever defined. No existence of a rescaled nonzero response limit is asserted. Equality of finite-time channels and the nearest-neighbour scaling conjecture are outside the conclusion.

## 9. What would close the count

**Corollary 9 (two separate upper estimates).** For the benchmark let \(K_n'\) denote the cover after \(n\) intersections in **either** construction of Corollary 7F. Then exactly four exponentially exceptional energies is equivalent to the following pair of conditions.

1. Some finite-square test passes at zero.
2. For every integer \(r\ge1\) there is \(n\) such that \(K_n'\) can be covered by at most four intervals of length \(1/r\).

When both hold, the local second-moment exceptional set agrees with the exponential one and the four jumps in either convention are \(+1,-1,-1,+1\). Separately, a bound
\[
  \liminf_R R^2P_R(\infty)<\frac{8}{24\pi\beta_*^2}
  \tag{9.1}
\]
would force variation four under **all** the regularity definitions above. This last assertion gives a count of the variation, with the alternatives in Theorem 5, and by itself gives no upper bound on the number of silent points.

⟨1⟩1. If there are exactly four exponentially exceptional energies, Theorem 5 puts two reflected nonzero ones in the middle and excludes zero. Theorem 7D then gives condition 1. For fixed \(r\) surround the four points by open intervals of length \(1/r\). The compact decreasing covers eventually lie inside their union. Otherwise taking a convergent subsequence of missed points in the initial compact windows would give a point of the intersection outside the union. This proves condition 2.

⟨1⟩2. Conversely condition 2 excludes five distinct points in the intersection, by choosing \(1/r\) smaller than all their pairwise distances. Condition 1 places zero outside the exponential set by Theorem 7D, hence also outside \(S\). Theorem 5 gives two distinct reflected middle exceptions and two outer ones even for \(S\). Inclusion \(S\subset S_{\exp}\) proves equality and Theorem 5 fixes all signs.

⟨1⟩3. **QED.** The count follows from ⟨1⟩1–2. Under (9.1), (5.1) excludes eight or more units of variation. Divisibility and the four compulsory units in Theorem 5 leave exactly four.

### Adversarial checks and remaining estimate

* **Signs and quantisation.** The winding in §1 uses the overlap with a fixed basis vector, which is the conjugate of the corresponding frame entry. The cyclic determinant checks that reversal. In §2 the trace of a cube is integer sample by sample only after pairing the nonextreme eigenvalues. The phase-centre continuity and ergodicity steps are needed to pass to an integer average. In §4 the coordinate derivations each introduce an additional \(i\), and the pairing in (4.6) is bilinear in the two inputs to the trace identity. Its symmetry does not require the factors to commute. Orthogonality in the two error terms of (4.4) precedes their scalar estimates.
* **Scale and missing mass.** The lower bounds use all of \(D_R\), including continuous mass. Equation (4.2) is uniform only under the stated envelope and integrality. The separate extension (5.1) first fixes the cuts and then takes the radius limit. The pinching example in §8 in fact has divergent scaled escape even for its three-point assignment. No converse to (5.1) follows from that estimate. Four disjoint lower bounds after the deletion in Corollary 4A can occur with a single central jump, as the same argument applies with a suitable onset to the three-point assignment. In that assignment the compact strip cuts have exponential envelopes, the central halves agree by symmetry and the density near zero is \(1/(6g)<2\).
* **Finite tests.** The large-square passage uses disjointness only across the two grid families. The single-square inverse estimate resamples the whole collar. The plane transmission bound (7.5) uses the spectral theorem at positive height. Corollary 7F measures variation only with the extra cut markers. Stabilisation has no effective stopping bound here. The finer scale and single-sample statements in [B2 §§9–12A](../proofs/B2.md) remain separate draft arguments, with no such statements assumed in this chapter.
* **Possible failures.** A double change at zero survives even an exponentially bounded cut projection exactly at zero. Additional cancelling pairs survive both reflection and simple spectrum. Theorem 8B demonstrates these failures under its stated relaxed hopping assumptions. Extended exceptional intervals and silent points also remain unexcluded for the Gaussian model. Neither discreteness of this set nor a nonzero response rank per point follows from the integer calculation.

**Smallest outstanding estimate for the split.** At the stated Gaussian law it would suffice to prove the single finite-dimensional inequality
\[
  \Pr\!\left\{X_n(0)>\tfrac19(Bn)^{-65536/B}\right\}
    <\frac1{4(10B)^4}
  \quad\text{for one } n\ge1,\quad B\in64\mathbb N,\quad B\ge2^{16}.
\]
It is necessary for the four-point exponential statement by Corollary 9. No pass is proved. The current test (6.3) offers a separate sufficient estimate for four distinct points even without proving regularity at zero. The unbounded inverse gap there is the obstruction left by the marginal bounds. To obtain **exactly** four exponentially exceptional energies, the independent upper estimate in Corollary 9 item 2 would still be needed or would have to follow by another argument. All new claims remain unrefereed.
