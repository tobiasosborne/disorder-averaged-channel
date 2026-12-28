# Moments at individual times on the magnetic plane

**Research draft, unrefereed.** The benchmark is the infinite square lattice with flux \(2\pi/3\), hopping time \(u=Jt\), and \(K=-A_\phi+\lambda V\) with iid standard Gaussian diagonal \(V\) and \(\lambda=1/5\). No periodic approximation or assumption of sample reciprocity is made.

## Executive status

* **Derived here.** Ordinary averages from zero, positive resolvent averages and individual times have equivalent exact positive moment powers, with the constants in (4). A cut inequality also compares all upper bounds at a fixed scale. Both statements allow continuous spectrum.
* **Conditional on a spatial bound alone.** Any positive upper power on full plateau escape gives polynomial convergence at every site, uniformly in the site, and a logarithmic lower bound for the individual-time second moment. Matching spatial powers identify the entire subcritical regime, the order at the critical index and explicit power constraints above it. The exponents in the convergence estimate are very small.
* **Open.** The benchmark spatial upper power, a sharp time exponent and an individual-time critical coefficient have not been established. A shifted interval estimate used for restrictions on candidate exponents is explicitly separated from the proofs here.

The scope of campaign 5 inputs is REVIEW58 §6 as specified by PENDING5. We use **me-spectral** (A1) for the covariant trace per site \(\mathcal T\), averaged site bound \(W=M/\lambda\), \(M=1/\sqrt{2\pi}\), plane restriction limits and plateau identities. Write \(\mathsf P_I=\mathbf1_I(K)\), \(\mu_o(I)=\langle o|\mathsf P_I|o\rangle\), \(\Pi_{xo}=\mathbb E\sum_E|\mathsf P_{\{E\}}(x,o)|^2\), with the sum over atoms. All unbounded moment sums below have nonnegative terms. Use \(m_{q,N}(u)=\sum_xN(x)^qp^u(x)\) for \(q>0\), \(m_q=m_{q,Y}\), and \(P_{d-1}(\infty)=H_Z(d-1,\infty)\) for integer \(d\ge1\). At finite time we use \(H_Z(d-1,u)\) directly.

## 1. A moving cut

Use \(K=K_\phi\) in hopping units, \(U(u)=e^{-iuK}\) on the plane, \(p^u(x)=p_{u/J}(x)\), \(Z(x)=|x|_\infty\), \(Y(x)=|x|_2\). For \(N=Z,Y\) define
\[
 H_N(r,u)=\sum_{N(x)>r}p^u(x),\qquad
 H_N(r,\infty)=1-\sum_{N(x)\le r}\Pi_{xo},\qquad r\ge0.
\]
Thus a continuous part counts in the last expression. Use \(\mathcal O_{b,L}f=L^{-1}\int_b^{b+L} f(v)\,dv\), \(\mathcal A_L f=\int_0^\infty e^{-v/L} f(v)\,dv/L\) for real \(b\) and \(L>0\). For a nonnegative function, the operations may take infinite values. All inequalities in this section apply at arbitrary flux and positive Gaussian disorder. The plane covariance and plateau mean used here are **me-spectral**, REVIEW58 §6 A1. No finite-volume dynamics enter.

**Theorem 1 (cut inequality).** For \(r\ge0\), real \(v,u\) and \(N=Z,Y\), put \(c_Z=3,c_Y=4\). Then
\[
 \sqrt{H_N(c_N r,u)}
 \le \sqrt{H_N(r,v)}+3\sqrt{H_N(r,v-u)}.                    \tag{1}
\]
Consequently, for every \(L>0\) and \(b\in\mathbb R\),
\[
 \sup_{|u|\le L/2} H_N(c_N r,u)
 \le 32\mathcal O_{b,L} H_N(r,\cdot),\qquad
 \sup_{u\in\mathbb R} H_N(c_N r,u)\le16 H_N(r,\infty).        \tag{2}
\]
The first bound with \(b=0\) also holds with \(32 e\mathcal A_L\) in place of \(32\mathcal O_{0,L}\). At \(r=0\) one can use the same constants.

⟨1⟩1. All matrix products below are well defined.

⟨2⟩1. The real diagonal is self-adjoint on its multiplication domain. The hopping has operator norm at most four by the row and column sums. Thus the sum is self-adjoint there, and its exponential is a strongly continuous unitary group. Entries are measurable by open restrictions and strong resolvent convergence in A1, hence jointly measurable by continuity in time. Tonelli applies to all nonnegative sums below.

⟨2⟩2. Covariance and stationarity of the Gaussian field give \(\mathbb E|U(w)_{xy}|^2=p^w(x-y)\). Taking adjoints and summing over the symmetric set \(N(x)>r\) yields \(H_N(r,-w)=H_N(r,w)\). This step only changes the sign of the displacement after averaging.

⟨1⟩2. Let \(n=\lfloor r\rfloor\), \(S=\{0,\ldots,n\}^2\), \(S'=\{x:\operatorname{dist}_N(x,S)\le r\}\subset S+[-n,n]^2\) on the lattice, and \(S''=\{x:\operatorname{dist}_N(x,S)\le 2r\}\). Write \(\chi\) for coordinate projections, and use the Hilbert norm \(\|B\|_{(S)}^2=|S|^{-1}\mathbb E\|B\|_{\rm HS}^2\) for random finite-rank operators in this proof.

⟨2⟩1. For \(y\in S\), \(N(x-y)>c_N r\) implies \(x\notin S''\), since \(\operatorname{diam}_N(S)\le(c_N-2)r\). Thus \(H_N(c_Nr,u)\le\|\chi_{(S'')^c}U(u)\chi_S\|_{(S)}^2\) by step 1.

⟨2⟩2. Split \(U(u)=U(u-v)(\chi_{(S')^c}+\chi_{S'})U(v)\). The first term with the exterior and launch projections has norm at most \(\|\chi_{(S')^c}U(v)\chi_S\|_{(S)}\le\sqrt{H_N(r,v)}\) by contraction and the fact that leaving \(S'\) from \(S\) requires \(N\)-distance greater than \(r\).

⟨2⟩3. For the other term drop the right contraction \(U(v)\chi_S\) in Hilbert–Schmidt norm. Each site of \(S'\) lies at \(N\)-distance at most \(r\) from \(S\), so reaching \((S'')^c\) from it costs \(N\)-distance greater than \(r\). The squared norm is at most \((3n+1)^2 H_N(r,u-v)/(n+1)^2\le9H_N(r,v-u)\) by step 1.

⟨2⟩4. The triangle inequality and steps 2.1–2.3 give (1). Dependence of both factors on all the potentials does not affect the contraction bounds.

⟨1⟩3. Integrate (1) with \(v\) uniform on \([b,b+L]\cap([b,b+L]+u)\), of length \(L-|u|\) when \(|u|<L\). Both arguments on the right are in the original interval. Cauchy–Schwarz bounds the right side by \(4\sqrt{L\mathcal O_{b,L}H_N(r,\cdot)/(L-|u|)}\). Squaring gives the first assertion of (2). For each fixed \(u\) use \(b=0\) and send \(L\to\infty\) before the supremum. The ratio tends to one and the mean tends to \(H_N(r,\infty)\) by A1 on the finite inner ball and total probability one. On \([0,L]\) the Abel density is at least \(1/(eL)\).

⟨1⟩4. QED by steps 1–3.


**Lemma 2 (finite moments).** For \(q>0\) and either norm,
\[
 H_N(r,u)\le e^{8e|u|-2r},\qquad
 m_{q,N}(u)=\int_0^\infty q r^{q-1}H_N(r,u)\,dr
 \le (8e|u|)^q+\Gamma(1+q).                                  \tag{3}
\]

⟨1⟩1. In the interaction picture of the diagonal the hopping is strongly continuous, of norm at most four, with unit-modulus bonds. Iterated Duhamel expansion converges in vector norm since order \(j\) costs at most \((4|u|)^j/j!\) by simplex integration. A path reaching \(N>r\) has \(j>r\). Counting at most \(4^j\) paths and inserting \(e^{j-r}\) bounds the absolute column sum there by \(e^{4e|u|-r}\). Its square bounds the sum of squares.

⟨1⟩2. Integrate \(N^q=\int_0^N q r^{q-1}dr\) and apply Tonelli. Use one up to \(8e|u|\) and \(e^{-r}\) beyond. The exponential bound also makes all moments continuous by uniform tail truncation on compact time intervals and strong continuity. QED by ⟨1⟩1–2.

## 2. Removing the time average for every positive moment power

Take \(N\) to be either distance above. For \(u>0\), \(L>0\), \(q>0\) define the following positive spectral tests in hopping units, with \(G_{xo}(z)=\langle x|(K-z)^{-1}|o\rangle\),
\[
 \mathcal B_L(w)=\frac1{2\pi L}\int_{\mathbb R}
  \mathbb E\sum_x w(x)|G_{xo}(E+i/(2L))|^2\,dE ,\qquad w\ge0 .
\]
Here only deterministic weights are used. The result below does not assume a plateau law.

**Theorem 3 (exact Tauberian transfer).** For \(q,\beta>0\) and \(0\le c<\infty\), the following three limits are equivalent.
\[
 \frac{m_{q,N}(u)}{u^\beta}\to c,\qquad
 \frac{\mathcal O_{0,L}m_{q,N}}{L^\beta}\to\frac{c}{1+\beta},\qquad
 \frac{\mathcal B_L(N^q)}{L^\beta}\to c\,\Gamma(1+\beta).
                                                                    \tag{4}
\]
The same equivalence holds for finiteness of the three upper limits. For \(q=2\), \(N=Y\), \(0<a<2\), \(\beta=1-a/2\), this identifies the Euclidean prefactor by a single integrated resolvent test, including any component missed by fixed diffusive scales.

⟨1⟩1. We have \(\mathcal B_L(w)=\mathcal A_L[\sum_x w(x)p^{\cdot}(x)]\). Indeed the resolvent at height \(1/(2L)\) equals \(i\int_0^\infty e^{iuE-u/(2L)}U(u)du\) on vectors by scalar spectral integration. Every entry of the time integrand without its oscillation is in \(L^1\cap L^2\), so Plancherel with Lebesgue frequency and factor \(1/(2\pi)\), followed by Tonelli, gives the identity, also for unbounded nonnegative weights. Formula (3) gives finiteness for polynomial weights. If the first limit holds, substitute \(u=Ls\) in the two means. The bound \(m_{q,N}(u)\le C(1+|u|^\beta)\) follows from the limit, symmetry and (3). Dominated convergence gives the factors \(\int_0^1 s^\beta ds\) and \(\int_0^\infty e^{-s}s^\beta ds\). The same majorant proves the forward upper-limit implications.

⟨1⟩2. Boundedness of either averaged ratio implies \(m_{q,N}(u)\le C(1+|u|^\beta)\) for some finite \(C\). Explicitly if either ratio is at most \(C_1\) for \(L\ge L_1\), (2) and (3) give \(m_{q,N}(u)\le32 e c_N^q C_1(2|u|)^\beta\) for \(2|u|\ge L_1\). On the complementary set use \((4eL_1)^q+\Gamma(1+q)\) by (3).

⟨1⟩3. A cut with unequal distances gives, for \(0<\delta\le1\),
\[
 \sqrt{H_N((1+3\delta)r,u)}\le\sqrt{H_N(r,v)}
            +(1+2/\delta)\sqrt{H_N(\delta r,u-v)}.                \tag{5}
\]
Use the proof of (1) with launch square of side \(\lfloor\delta r\rfloor+1\), intermediate set its \(N\)-neighbourhood of radius \(r\), final set its neighbourhood of radius \((1+\delta)r\). The launch diameter is at most \(2\delta r\), and the ratio of side lengths for the containing intermediate square to the launch square is at most \(1+2/\delta\), including \(r=0\). Applying the triangle inequality in \(L^2(qr^{q-1}dr)\) gives
\[
 \sqrt{m_{q,N}(u)}
 \le(1+3\delta)^{q/2}\Big(\sqrt{m_{q,N}(v)}
       +(1+2/\delta)\delta^{-q/2}\sqrt{m_{q,N}(u-v)}\Big).        \tag{6}
\]
There is no fixed loss in the coefficient of the first term as \(\delta\downarrow0\).

⟨1⟩4. On \([0,A_0]\) the functions \(f_L(s)=L^{-\beta/2}\sqrt{m_{q,N}(Ls)}\) with \(L\ge1\) are bounded by \(\sqrt{C(1+A_0^\beta)}\). For \(s,s'\) in that interval the absolute difference is at most
\[
 ((1+3\delta)^{q/2}-1)\sqrt{C(1+A_0^\beta)}
 +(1+3\delta)^{q/2}(1+2/\delta)\delta^{-q/2}
          \sqrt{C(L^{-\beta}+|s-s'|^\beta)}
\]
by applying (6) in both directions. First choose \(\delta\) small, then \(L\) large and the distance small. Along any sequence \(L\to\infty\), diagonal extraction at rational points and finite rational nets on compact intervals now give a subsequence converging uniformly on compact sets to a continuous nonnegative \(f\). Indeed the displayed bound makes the subsequence uniformly Cauchy there and tends to zero in the prescribed order. Each finite-time moment is continuous by (3) on compact sets and entrywise continuity.

⟨1⟩5. The ordinary limit in (4), applied at lengths \(sL\), gives \(\int_0^s f(v)^2dv=c s^{1+\beta}/(1+\beta)\). Differentiation gives \(f(s)^2=cs^\beta\). With the resolvent limit instead, apply step 1 at length \(L/n\) for each positive integer \(n\). Dominated convergence using step 2 gives
\[
 \int_0^\infty e^{-ns}(f(s)^2-cs^\beta)ds=0 .
\]
Setting \(z=e^{-s}\) gives every polynomial moment of the integrable density \(f(-\log z)^2-c(-\log z)^\beta\) equal to zero on \((0,1)\). Uniform polynomial approximation of continuous functions on \([0,1]\) and uniqueness of finite signed measures imply zero almost everywhere, and continuity gives equality everywhere in \(s\). Thus every original sequence has a subsequence giving the same value at one. This proves the first limit. QED by steps 1–5.


## 3. The unresolved return mass

Write \(b=\pi/(2\lambda^2)\) and \(Z_1(s)=\mathbb E(\mu_o\otimes\mu_o)\{0<|E-E'|\le s\}\) in hopping units. The following proof saves a growing energy cutoff by applying the Hamiltonian once on a pair of sites.

**Lemma 4 (derived here).** Suppose the plane has full plateau mass, equivalently pure point spectrum almost surely by **mt-channel** (A15). For integers \(r\ge1\) and \(0<s\le1\),
\[
 Z_1(s)\le2 P_{r-1}(\infty)+ C_Z r^2s,\qquad
 C_Z=1458b(4+\pi)(1+(4+\lambda)^2).                              \tag{7}
\]
The following auxiliary bound needs no mass assumption. For any bounded interval \(I\) at distance \(D\) from zero and any two distinct sites,
\[
 \mathbb E\det(\mathsf P_I|_{\{x,y\}})
 \le b |I|^2\,\frac{1+(4+\lambda)^2}{1+D^2}.                     \tag{8}
\]

⟨1⟩1. A conditional flat-integral estimate holds in finite volume. In this step site energies are \(q_z=\lambda v_z\) with density \(W\exp[-q_z^2/(2\lambda^2)]\). Fix all except \(q_x,q_y\). For \(a=|I|>0\) take \(z\) at the midpoint plus \(ia/2\). Then
\[
 \int_{\mathbb R^2}\det(\mathsf P_I|_{\{x,y\}})\,dq_x\,dq_y\le\pi^2 a^2.
\]

⟨2⟩1. Scalar comparison gives \(\mathsf P_I\le a\Im(K-z)^{-1}\), where the imaginary part is the Hermitian one. Compress and compare ordered eigenvalues. The compressed resolvent by Schur complementation is \(G_2=(\operatorname{diag}(q_x,q_y)-Z)^{-1}\) with \(Y=\Im Z\ge(\Im z)1\), independent of the two variables, since the deleted resolvent has positive imaginary part. Thus \(\det\Im G_2=\det Y/|\det(\operatorname{diag}(q_x,q_y)-Z)|^2\) by the inverse identity.

⟨2⟩2. The second pole \(z_*=Z_{22}+ Z_{21}(q_x-Z_{11})^{-1}Z_{12}\) has imaginary part equal to the \(Y\)-form on \(((q_x-Z_{11})^{-1}Z_{12},1)\), by multiplication. Its lower bound is \(\det Y/Y_{11}\) by minimising over the first component. Integration in \(q_y\) hence leaves at most \(\pi Y_{11}/|q_x-Z_{11}|^2\) for the determinant of the imaginary part. Integration in \(q_x\) gives \(\pi^2\). This rederives the flat estimate underlying mk-escape (A9(i)).


⟨1⟩2. Prove (8) first in finite volume.

⟨2⟩1. The flat bound and \(\pi^2 W^2=b\) give the bound \(b a^2\) before the energy weight, as in **mk-escape** (A9(i)). With the additional factor \(q_x^2\) or \(q_y^2\) the bound is \(\lambda^2 b a^2\), since \(\sup_{q\in\mathbb R} q^2 e^{-q^2/(2\lambda^2)}=2\lambda^2/e\le\lambda^2\). The spectral projections are kept inside the integrals.

⟨2⟩2. On antisymmetric tensors put \(e_{xy}=\delta_x\wedge\delta_y\) of norm one, \(Q=\mathsf P_I\wedge\mathsf P_I\) the restricted tensor product, and \(L=K\otimes1+1\otimes K\) restricted to this space. Thus \(\|Q e_{xy}\|^2\) is the compressed determinant. Since \(I\) is an interval, the absolute value of each sum of two energies therein is at least \(2D\). By commutation,
\[
 2D\,(\mathbb E\|Qe_{xy}\|^2)^{1/2}
 \le(\mathbb E\|QL e_{xy}\|^2)^{1/2}\le(8+2\lambda)\sqrt b\,a .
\]
Indeed \(L e_{xy}\) has the two diagonal contributions \(q_x,q_y\) and at most eight hops of modulus one to other pairs, with collisions zero. Apply the triangle inequality in mean square and ⟨2⟩1 at each final pair. Squaring after division by two and adding the unweighted bound gives (8). Zero-length intervals have zero site mass almost surely by A1. At all fixed endpoints the same fact gives almost sure convergence of compressed projections on increasing open squares by A1. Bounded convergence of determinants proves (8) on the plane.

⟨1⟩3. By **me-moments** (A3) there are simple atoms with normalised eigenvectors \(f\), energies \(E_f\), intensities \(m_f(y)=|f(y)|^2\) and launch weights \(p_f=m_f(o)\). Measurably enumerate the atoms at rational quantiles strictly inside the jumps of a positive weighted sum of all site measures with summable weights of sum one. Test jumps by shrinking intervals, discard repetitions and normalise the first nonzero site column in a fixed ordering. The phases cancel in all ensuing sums.

⟨2⟩1. Take a tile \(C'=\{0,\ldots,r-1\}^2\), \(S=C'+[-r,r]^2\) on the lattice. Write \(s_f=\|\chi_S f\|^2\), \(a_{fg}=s_f s_g-|\langle\chi_S f,\chi_S g\rangle|^2\ge0\). For any \(y\in C'\), \(f\) and any subset of the other eigenvectors,
\[
 \sum_g m_g(y)\le2(1-s_f)+2\sum_g a_{fg}.
\]
For \(s_f<1/2\) use completeness. Otherwise use \(m_g(y)\le s_g\) and \(\sum_{g\ne f}|\langle\chi_S f,\chi_S g\rangle|^2=s_f(1-s_f)\) by Parseval, then divide by \(s_f\ge1/2\).

⟨2⟩2. Use the other vectors within gap \(s\), multiply by \(m_f(y)\), sum over \(f\), average over the tile and take expectation. Covariance gives \(Z_1(s)\) on the left. The first cost is at most \(2P_{r-1}(\infty)\) since leaving \(S\) from \(y\) requires sup distance at least \(r\). The averaged multiplier of the second sum is at most \(r^{-2}\) since each \(f\) is a unit vector.

⟨2⟩3. Use a fixed half-open energy grid of width \(s\), enlarging each cell by \(s\) on both sides to a closed interval \(I\). Each contributing pair lies together in the interval for the first energy. On each enlarged interval,
\[
 \sum_{f,g:\ E_f,E_g\in I}a_{fg}
 =(\operatorname{Tr}T)^2-\operatorname{Tr}(T^2)
 =\sum_{x\ne y\in S}\det(\mathsf P_I|_{\{x,y\}}),\qquad
 T=\chi_S\mathsf P_I\chi_S .
\]
Expand in the two bases. Both double series converge absolutely by \(\sum_{E_f\in I}s_f\le |S|\). For \(E\) in the original cell the distance \(D\) is at least \((|E|-2s)_+\). Consequently \(\sum_I s/(1+D^2)\le\int_{\mathbb R}(1+(|E|-2s)_+^2)^{-1}dE=4s+\pi\). By (8) and Tonelli the second cost is at most
\[
 2r^{-2}(9r^2)^2 b(3s)^2(1+(4+\lambda)^2)(4+\pi)/s=C_Z r^2s.
\]

⟨1⟩4. QED by ⟨1⟩1–3. The spectral grid and the spatial pairs used in (8) are deterministic.

## 4. Random diagonal perturbations and effective dephasing

A difficulty with removing a window is that an upper bound on the density away from zero gives no uniform Fourier decay. Here a small independent perturbation of each potential produces phase rotations on the atoms. The cost of **mixing** eigenspaces is controlled by the unresolved *return* gap measure. The cost of **distinguishing** two atoms is controlled by the differences of their intensity profiles.

Use \(m_f(y)=|f(y)|^2\) for a normalised atom, and \(p_f=m_f(o)\). The norm \(\|\cdot\|_{\mathcal T,2}\) of a random covariant operator is the root mean square of its launch column, with expectation over all fields present. It obeys both multiplication inequalities with the uniform operator norm by me-spectral (A1), also for product fields by the identical shift argument. Write \(\Pi(\cdot,o)\) and \(p_t(\cdot)\) for the corresponding vectors of probabilities.

**Lemma 5 (derived here).** Suppose the plane has full mass. Take \(u>0\), \(0<\gamma\le\lambda u\), \(B'>0\), \(0<\eta\le1\). Let \((w_y)\) be an independent iid standard Gaussian field and \(g_f=\sum_y m_f(y)w_y\). There is a unitary \(U'\) with the law of \(U(u)\) such that, writing
\[
 U_{\rm ph}=\sum_f e^{-iuE_f-i\gamma g_f}\mathsf P_{\{E_f\}},
\]
one has
\[
 \|U'-U_{\rm ph}\|_{\mathcal T,2}\le
 \mathcal E=\frac{\gamma^2}{\lambda u}
 +\frac{2\sqrt3\gamma}{B'}
 +\gamma\sqrt{Z_1(\eta)}
 +\frac{2\gamma(1+\gamma B')}{u\eta}.                          \tag{9}
\]
Here \(Z_1\) refers to energies in hopping units. Conditional on the original field, the averaged phase of an ordered pair \((f,g)\) under the extra field is
\[
 e^{-iu(E_f-E_g)}\exp[-\gamma^2\|m_f-m_g\|_{\ell^2}^2/2].
\]

⟨1⟩1. By mt-channel (A15) the spectrum is pure point almost surely and me-moments (A3) gives simplicity. Enumeration is as in Lemma 4. Conditional absolute convergence of the scalar sums for all atoms holds by \(\mathbb E_w\sum_y m_f(y)|w_y|=\mathbb E|w_o|<\infty\) and countability. The phase formula follows by the finite Gaussian characteristic function and the \(\ell^2\) convergence of coefficients. The spectral sums defining unitaries converge strongly by orthogonality and completeness. Covariance holds because only the unordered atoms enter.

⟨1⟩2. Take \(U'\) from the field \((1-\theta^2)^{1/2}v+\theta w\), \(\theta=\gamma/(\lambda u)\). Its law is exact. Put \(D=\operatorname{diag}(\max(-B',\min(w_y,B')))\), and compare with \(e^{-iu(K+\gamma D/u)}\).

⟨2⟩1. For two covariant diagonal perturbations differing by a diagonal \(A'\) of finite root second moment, the propagators differ in \(\|\cdot\|_{\mathcal T,2}\) by at most \(u\|A'\|_{\mathcal T,2}\). With bounded difference this follows by Duhamel and invariance under unitary multiplication. Otherwise truncate the difference first, use strong resolvent convergence on the common finite-vector core, hence convergence of the unitary groups at fixed time, and bounded convergence of squared column errors. The strong resolvent argument applies to the actual diagonal multiplication domains since finitely supported vectors form cores for all real diagonals plus bounded hopping.

⟨2⟩2. The cost is thus at most \(u\lambda\theta^2+\sqrt3\gamma/B'\), by \(1-\sqrt{1-\theta^2}\le\theta^2\) and \(\mathbb E[w_o^2\mathbf1_{|w_o|>B'}]\le3/(B')^2\).

⟨1⟩3. Define \(D_0=\sum_f\langle f,Df\rangle\mathsf P_{\{E_f\}}\), bounded by \(B'\). Replacing \(e^{-iuK-i\gamma D_0}\) by \(U_{\rm ph}\) costs at most \(\sqrt3\gamma/B'\). Indeed expand the squared launch norm in the basis, use the Lipschitz bound for the phase and Jensen with weights \(m_f\). Conditional expectation over \(w\) gives at most \(3\gamma^2/(B')^2\) after summing the launch weights.

⟨1⟩4. In the trace Hilbert space split \(D-D_0\) by energy difference into the parts \(0<|\omega|\le\eta\) and \(|\omega|>\eta\). The respective squared norms are at most \(Z_1(\eta)\) and one.

⟨2⟩1. For clarity, for every bounded covariant kernel \(T'\) the trace Hilbert norm squared equals
\[
 \mathbb E\sum_f p_f\|T'f\|^2
   =\mathbb E\sum_{f,g} p_f |\langle g,T'f\rangle|^2 .
\]
Send \(\overline{f(x)}((T')^*T'f)(x)m_f(y)\) from \(x\) to \(y\), summed over atoms. At fixed \(y\) the sum of absolute values over senders and atoms is at most \(\|T'\|^2\) by Cauchy–Schwarz and \(\sum_f m_f(y)=1\). Translation gives the same integrability for the sent sum. Completeness gives the diagonal of \((T')^*T'\) on summing first over recipients and atoms. The received sum gives the first expression. Apply Parseval.

⟨2⟩2. Left and right spectral multiplications commute and in this isometry act by multiplication by the corresponding energy indicators. Hence every bounded Borel energy-pair multiplier acts in the completion, first for rectangles and then by bounded pointwise limits and the monotone class theorem. In particular \(D_0\) is the diagonal part by simplicity. All multiplications by bounded covariant kernels used below extend by continuity.

⟨2⟩3. Conditional on \(K\), independence and centring give
\[
 \mathbb E_w |\langle g,Df\rangle|^2
 =\mathbb E[D_{oo}^2]\sum_y m_g(y)m_f(y),\qquad \mathbb E[D_{oo}^2]\le1.
\]
The series is absolutely convergent by Cauchy–Schwarz before taking expectations. Substituting into ⟨2⟩1 with any pair indicator, translate the summand at \(y\) to the origin and sum the translated \(p_f\) over all \(y\), giving one. This leaves the corresponding pair probability of \(\mathbb E(\mu_o\otimes\mu_o)=\Gamma_1\), with order immaterial for the two symmetric gap sets. Tonelli is applicable throughout. This proves the claimed norms.

⟨1⟩5. In rescaled time \(v\in[0,1]\), set
\[
 D(v)=e^{iuvK}D e^{-iuvK},\quad
 Y(v)=e^{iuvK}e^{-iv(uK+\gamma D)},\quad Y_0(v)=e^{-iv\gamma D_0}.
\]
The interaction equations have generators \(-i\gamma D(v)\) and \(-i\gamma D_0\) by bounded perturbation. Thus the difference at one, up to left multiplication by a unitary and a factor of modulus \(\gamma\), is
\[
 \int_0^1 Y(v)^* [D(v)-D_0] Y_0(v)\,dv .
\]

⟨2⟩1. The near part costs at most \(\sqrt{Z_1(\eta)}\) before the factor. The far part of \(D(v)\) has a primitive \(L(v)\) with multiplier \(e^{iuv\omega}/(iu\omega)\) on \(|\omega|>\eta\) applied to \(D\) (left energy minus right). Its trace Hilbert norm is at most \(1/(u\eta)\), with Hilbert derivative equal to the far part by dominated convergence.

⟨2⟩2. Integrate by parts on \(Y(v)^*L(v)Y_0(v)\). The endpoint terms cost \(2/(u\eta)\) and the two derivative terms together at most \(2\gamma B'/(u\eta)\). To justify this product rule, the unitaries and their adjoints are strongly continuously differentiable in each sample with derivative norm bounded by \(\gamma B'\) by the interaction equations. Difference quotients converge on bounded covariant kernels in trace Hilbert norm by column convergence and dominated convergence on the left, and by adjunction on the right. The uniform derivative bound extends the statement by density to the completion, also giving continuity of the derivative there. The ordinary Hilbert-space product rule now follows by subtracting one factor at a time.

⟨1⟩6. QED by the triangle inequality using ⟨1⟩2, ⟨1⟩3 and ⟨1⟩5, and the conditional calculation in ⟨1⟩1.

**Lemma 6 (derived here, transfer of the marked witness).** Suppose full mass. Take \(h=1/\lambda\), \(b_p=10^{12}\), \(n\ge n_0=\max(2^{56},4h,1/h)\) integral and \(C_p=2^{60}(1+h^2)\). For the witness rectangle in REPORT58 §8A \(\mathscr B\) of 322 columns and 1284 rows containing the launch,
\[
 \mathbb E\sum_{f,g}p_fp_g\,\mathbf1\!\left\{
 |E_f-E_g|>\lambda/n,\quad
 \max_{i\in\mathscr B}\left|\frac{m_f(i)}{p_f}-\frac{m_g(i)}{p_g}\right|<n^{-b_p}
 \right\}\le C_p/n .                                           \tag{10}
\]
Terms of weight zero are omitted. The finite-square premise used here is precisely mt-gaplaw, REPORT58 §8A ⟨1⟩2 (REVIEW58 §6 A13 and the explicit audit of the cuts, net and field event in §2, §8A ⟨1⟩2). The bound on a gap density in A13 by itself would not imply (10).

⟨1⟩1. On a sufficiently large open square sample a normalised eigenvector with its launch probability, and mark the energy and the ratios \(r_i=f(i)/f(o)\) at the finitely many indicated sites. Independently sample a second such mark conditional on the same field. Eigenvalues are simple almost surely by the discriminant polynomial, nonzero at widely separated diagonal values. In units \(K/\lambda\) the finite-square witness just cited bounds the mass of the event in (10) by \(C_p/n\), since it even includes equality at the cutoffs. The conversion of its energy threshold is \(\lambda/n\) in the units of (10).

⟨1⟩2. We verify the passage of the marks to plane atoms. Fix a sample with strong resolvent convergence, simple pure point spectrum and simple finite spectra. The first marked laws are tight since the energy marginals converge weakly and the marked second moment of each \(r_i\) is at most one by completeness. The atoms below need no isolation in the spectrum. Fix an atom \(f\) with \(p_f>0\), and an interval \(I'\) about \(E_f\) whose endpoints are continuity points for all site measures in this sample. For \(c_i=f(i)/f(o)\), the marked integral of \(\mathbf1_{I'}|r_i-c_i|^2\) in a square is at most
\[
 \sum_{E_j\in I'} |f_j(i)-c_i f_j(o)|^2
  = \|\mathsf P_{I'}^{\rm sq}(\delta_i-\overline{c_i}\delta_o)\|^2.
\]
This allows even zero launch weights. The right side converges by strong resolvent convergence. Shrink the intervals to \(E_f\) with continuity endpoints. The plane limit tends to zero by simplicity and cancellation on \(f\).

⟨1⟩3. It follows that the marked law converges weakly to the plane marked law. Indeed take finitely many atoms carrying launch mass at least \(1-\epsilon\), choose the intervals disjoint and small enough that the previous bounds summed over their finite list and sites are below any chosen tolerance in upper limit. Their limiting energy masses exceed the designated masses by at most \(\epsilon\) in total. Chebyshev's inequality gives convergence on bounded continuous tests by continuity at the finitely many marked points and then letting \(\epsilon\) and the tolerance tend to zero. This argument uses full mass for the exhaustion. The conditional two-mark laws converge as products of weakly convergent probabilities, by compact approximation with finite sums of separated continuous tests. Bounded convergence then gives the averaged two-mark convergence.

⟨1⟩4. The event in (10) is open in the two-mark variables. Its mass is bounded by the lower limit of the finite masses by the open-set inequality. QED by ⟨1⟩1–3.

## 5. A polynomial all-time consequence of a spatial upper power

**Theorem 7 (derived here, conditional on spatial decay only).** At the benchmark, assume \(P_{r-1}(\infty)\le C r^{-a}\) for all integers \(r\ge1\), \(C\ge1\), \(0<a\le2\). Equivalently a bound starting at a fixed radius suffices after increasing \(C\). Define
\[
 \begin{split}
 \kappa&=a/(2+a),\qquad H_*=2C+4C_Z,\\
 A_0&=b_p+8+4/a,\qquad
 A_1=(2A_0+4)/\kappa,\qquad A_2=A_1+3A_0+4,\\
 C_0&=2(5+2\sqrt3+\sqrt{H_*}+4)
                +H_*+C_p+2(C+16)+1 .
 \end{split}
\]
For every integer \(n\ge2^{56}\) and **every** \(|u|\ge n^{A_2}\),
\[
 \sup_x |p_{u/J}(x)-\Pi_{xo}|\le C_0 n^{-\kappa}.                 \tag{11}
\]
In particular a genuine spatial power below two forces a positive lower power of the instantaneous second moment, even if the dynamical exponent fails to exist. The exponents in (11) are very small. No dynamic hypothesis or assumption of a rate for the convergence of an averaged spectral density enters.

⟨1⟩1. The spatial bound forces full mass by me-spectral (A1), since the projection onto the continuous subspace has expected root mass at most \(Cr^{-a}\) for every \(r\). For \(0<s\le1\), set \(r=\lceil s^{-1/(2+a)}\rceil\) in (7), so
\[
 Z_1(s)\le H_* s^\kappa.                                          \tag{12}
\]

⟨1⟩2. Set \(\gamma=n^{A_0}\), \(B'=\gamma n^2\), \(\eta=n^{-A_1}\). For positive \(u\) in the stated range \(\gamma\le\lambda u\). In (9) the first term is at most \(5n^{-2}\), the second \(2\sqrt3 n^{-2}\), the third at most \(\sqrt{H_*}n^{-2}\) by (12), and the last at most \(4n^{-2}\) since \(1+\gamma B'\le2\gamma^2 n^2\). The change in any averaged probability from replacing \(U'\) with \(U_{\rm ph}\) is at most \(2\mathcal E\), by the unit column norms and Cauchy–Schwarz. For negative times take the adjoints, using the trace norm of order two invariant under adjunction. This does not exchange the launch and the observation in a sample identity.

⟨1⟩3. For the averaged phase unitary the diagonal contribution to the probability is exactly \(\Pi_{xo}\). The absolute error from the other terms is at most
\[
 \mathbb E\sum_{f\ne g}p_f p_g
       \exp[-\gamma^2\|m_f-m_g\|_{\ell^2}^2/2].                   \tag{13}
\]
Indeed at \(x\) the amplitude series is absolutely summable by Cauchy–Schwarz and completeness, with sum of absolute values at most one. After the conditional Gaussian average the absolute weight is \(\sqrt{p_fp_gm_f(x)m_g(x)}\) times the damping factor. Bound it by the arithmetic mean of the products at the two sites. The expected two sums coincide by translation since the damping factor is translation invariant. Absolute convergence justifies all exchanges.

⟨1⟩4. Bound (13) by dividing its pairs into classes.

⟨2⟩1. The pairs with \(0<|E_f-E_g|\le\lambda/n\) cost at most \(H_* n^{-\kappa}\) by (12) and simplicity. Among the others those satisfying the intensity constraint in (10) cost at most \(C_p/n\).

⟨2⟩2. Put \(\tau'=n^{-2-2/a}\), \(r=\lceil n^{1/a}\rceil\). At one root,
\[
 \mathbb E\sum_{p_f<\tau'}p_f
 \le P_{r-1}(\infty)+\tau' |B_{r-1}|
 \le (C+16)/n.
\]
Split each unit mass into its part outside and inside the ball. Outside use the plateau. Inside replace \(p_f\) by \(\tau'\) and use completeness. The ball contains at most \(4r^2\le16n^{2/a}\) sites. Either small root weight thus costs at most \(2(C+16)/n\) in (13).

⟨2⟩3. On the remainder \(p_f,p_g\ge\tau'\). By subtracting the two ratios, their maximum intensity difference in (10) is at most \(2(\tau')^{-2}\|m_f-m_g\|_{\ell^2}\). Thus the damping is at most \(\exp[-\gamma^2(\tau')^4 n^{-2b_p}/8]=\exp[-n^8/8]\le1/n\). All original weights sum to at most one.

⟨1⟩5. QED for (11) by ⟨1⟩1–4, since \(0<\kappa\le1\). The moment consequence is quantified next.


## 6. The critical index and the time exponent

**Corollary 8 (individual times).** Under Theorem 7, let the lower bound be \(P_{d-1}(\infty)\ge c d^{-b'}\) for \(d\ge1\), \(0<c\le1,\ a\le b'\le2\). At the benchmark one can always use \(b'=2,\ c=3/(35000\cdot55000^2)\) by **mk-third** (A10), including its computer-assisted gap inputs. For a real \(u\) put
\[
 n=\lfloor |u|^{1/A_2}\rfloor,\quad
 D=\left\lfloor(c/(8C_0))^{1/(2+b')}n^{\kappa/(2+b')}\right\rfloor,
 \quad C_U=16\cdot3^a C,\quad N_u=\lceil8e(1+|u|)\rceil .
\]
When \(n\ge2^{56}\), \(D\ge1\), for \(q>0,\ k=\lceil q\rceil,\ c_q=\max(1,q)2^{|q-1|}\),
\[
 \frac{c\min(1,q)}2\sum_{d=1}^D d^{q-b'-1}
 \le m_q(u)\le
 2^{q/2}\left(C_U c_q\sum_{d=1}^{N_u}d^{q-a-1}
            +\frac{2^k k!}{e^{1/2}-1}\right).                       \tag{14}
\]
The upper bound is valid for all \(u\). In particular **any** positive upper power forces
\[
 m_2(u)\ge\frac{c}{2}\left(\frac{\kappa}{4A_2}\log |u|-
        \frac{\kappa}4\log 2-\frac14\log(8C_0/c)\right)             \tag{15}
\]
in the stated range with \(b'=2\) and its benchmark constant. For \(q<a\) the moment converges to the positive finite plateau sum. With \(b'=a\) the critical moment has order \(\log |u|\), and for \(q>a\) the lower and upper individual-time powers are bounded below by \(\kappa(q-a)/((2+a)A_2)\) and above by \(q-a\), respectively. Here the powers are the liminf and limsup of \(\log m_q(u)/\log |u|\).

⟨1⟩1. On \(1\le d\le D\) summing (11) over the inner square costs \(4d^2 C_0 n^{-\kappa}\le(c/2)d^{-b'}\), so \(H_Z(d-1,u)\ge(c/2)d^{-b'}\). In the other direction, apply (2) at \(r=(d-1)/3\). Since \(\lfloor(d-1)/3\rfloor+1\ge d/3\), \(H_Z(d-1,u)\le C_U d^{-a}\).

⟨1⟩2. The weights in the discrete tail formula for \(Z^q\) are \(d^q-(d-1)^q\) by telescoping and Tonelli. They lie between \(\min(1,q)d^{q-1}\) and \(c_qd^{q-1}\), by integration on \([d-1,d]\) for \(d\ge2\) and direct evaluation at one (for \(q\ge1\) use \((1-1/d)^q\le1-1/d\) on the lower side). For \(d>N_u\) the path count of Lemma 2 with \(j\ge d\) gives \(H_Z(d-1,u)\le e^{-d}\). Use \(d^q\le d^k\le2^k k! e^{d/2}\) in that tail. Now \(Z\le Y\le\sqrt2 Z\) gives (14).

⟨1⟩3. For \(q<a\) the expected Euclidean moment outside sup radius \(l\in\mathbb N\) is at most
\(2^{q/2} C_U(l^q(l+1)^{-a}+c_q\sum_{d>l} d^{q-a-1})\)
by splitting the telescoping sum at \(l\). This tends to zero uniformly and (11) handles the finite remainder. Positivity follows by full mass and A10.

⟨1⟩4. The harmonic sums to index \(l\) lie between \(\log(l+1)\) and \(1+\log l\). Use \(n\ge |u|^{1/A_2}/2\) to get (15) and the critical order. For \(p>0\), \(\sum_{d=1}^l d^{p-1}\) is at least \(2^{-1-\max(p-1,0)}l^p\) from the last half and at most \((1+1/p)l^p\) by monotonicity or the integral estimate. Each floor of a real number at least one retains at least half the argument. This proves the claimed powers. QED by ⟨1⟩1–4.

**Proposition 9 (clock restrictions).** The following window input is an explicit separate dependency. It suffices that for every \(\varepsilon>0\) there exist \(R_\varepsilon\) and \(c_\varepsilon>0\) with
\[
 \mathcal O_{0,L}H_Z(R,\cdot)\ge c_\varepsilon/R^2
 \quad(R\in\mathbb N,\ R\ge R_\varepsilon,\ L\ge R^{2+\varepsilon}).  \tag{W}
\]
For \(q>2\) it gives ordinary and Abel lower powers at least \((q-2)/2\) and the same lower bound for the individual-time **upper** power. In particular if \(0<a\le2\) and the powers \((q-a)/z\) with one \(z>0\) hold for an unbounded sequence of moment orders, then \(1\le z\le2\). Even without (W), the lower restriction \(z\ge1\) holds. Without (W) the recorded **mt-windows** (A12) suffices for \(z\le6\).

⟨1⟩1. Take \(R=\lfloor L^{1/(2+\varepsilon)}\rfloor\) above the indicated threshold. The ordinary mean is at least \(c_\varepsilon R^{q-2}\ge 2^{2-q} c_\varepsilon L^{(q-2)/(2+\varepsilon)}\), since \(Y\ge Z\). The Abel mean costs at most a factor \(e\) on this lower side. Send \(\varepsilon\downarrow0\) after taking the lower powers. If the individual-time upper power were smaller, bound \(m_q\) by a constant times \(1+u^\beta\) with \(\beta>0\) strictly between the two powers and integrate for a contradiction.

⟨1⟩2. An actual power \((q-a)/z\) therefore gives \(z\le2(q-a)/(q-2)\) when \(q>2\). By (3) the upper power is at most \(q\) at individual times and in both means, giving \(z\ge(q-a)/q\). Send \(q\to\infty\) along the sequence. With A12 use \(R=\lfloor (L/L_w)^{1/6}\rfloor\) and its lower bound \(c/(4R^2)\) for \(R\ge R_*\), in the notation of that item. This replaces two by six in the upper restriction. QED by ⟨1⟩1–2. No equality \(z=2\) follows from these restrictions.

## 7. A profile and its missing far tail

Use a candidate exponent \(z\ge1\) and a spatial upper power
\[
 H_N(r,\infty)\le C r^{-a}\quad(r>0),\qquad C\ge1,\quad0<a\le2.    \tag{P}
\]
Either choice of distance implies the other version with loss at most \(2^{a/2}\). For \(Z\) the integer convention in Theorem 7 implies (P) by \(\lfloor r\rfloor+1\ge r\), and (P) gives that convention after increasing the constant by at most \(2^a\). By (2) all instantaneous tails are at most \(C_*r^{-a}\), \(C_*=16 c_N^a C\).

**Theorem 10.** Under (P), for bounded nonnegative continuous \(f\) on \((0,\infty)\) with \(f(0+)=0\), the individual-time profile
\[
 R^a H_N(R,sR^z)\longrightarrow f(s)\quad(s>0,\ R\to\infty)         \tag{J}
\]
is equivalent to
\[
 R^a\mathcal B_{sR^z}(\mathbf1_{N>R})\longrightarrow
               \int_0^\infty e^{-v}f(sv)\,dv,\qquad s=1/n,\ n\in\mathbb N_{>0}.       \tag{16}
\]
Radii are real. Convergence in (J) is locally uniform in positive \(s\). For \(q>a\), put \(\beta=(q-a)/z\) and \(h_{q,N}(d,u)=\sum_{N(x)>d}N(x)^qp^u(x)\). The following condition is equivalent to its ordinary and Abel versions, replacing \(h_{q,N}(D L^{1/z},L)\) by its mean in the second argument at length \(L\) from zero,
\[
 \lim_{D\to\infty}\limsup_{L\to\infty}L^{-\beta} h_{q,N}(D L^{1/z},L)=0.              \tag{17}
\]
With (J) these conditions are also equivalent to the following **finite** identity,
\[
 \lim_{u\to\infty}u^{-\beta}m_{q,N}(u)=q\int_0^\infty r^{q-a-1}f(r^{-z})\,dr
                     =\frac qz\int_0^\infty s^{-1-\beta}f(s)\,ds .      \tag{18}
\]
A bound \(\mathcal B_L(N^{q'})\le C' L^{(q'-a)/z}\) for all large \(L\) and any \(q'>q\) suffices for (17).

⟨1⟩1. Write \(b_R(s)=R^a H_N(R,R^z s)\le C_*\). Theorem 3 ⟨1⟩1 and dominated convergence prove (16) from (J). Conversely, after dividing the tests at \(1/n\) by \(n\), the substitution \(y=e^{-s}\) gives convergence against \(y^{n-1}\) for the functions \(b_R(-\log y)\) on \((0,1)\). Polynomial approximation and the common bound extend this to every \(L^1(0,1)\) test. Thus integrals on bounded intervals in \(s\) converge, since the inverse Jacobian stays bounded there. Changing the radius to \(d'R\), \(d'>0\), gives the limit \((d')^{-a} f(s/(d')^z)\) under the original normalisation and time scale. Boundedness permits moving endpoints converging to finite limits.

⟨1⟩2. Take \(s_R\to s>0\). Use (5) with \(u=s_R R^z\), \(v=v'R^z\), \(v'\) uniform in \([s_R,s_R+\epsilon]\), and \(r=d'R\) with \(d'=(1+3\delta)^{-1}\). Multiply by \(R^{a/2}\) and take the normalised \(L^2\) norm. By ⟨1⟩1 and symmetry of the tails the limsup of \(\sqrt{b_R(s_R)}\) is at most
\[
 \left(\epsilon^{-1}\int_s^{s+\epsilon}(d')^{-a} f(v'/(d')^z)\,dv'\right)^{1/2}
 +(1+2/\delta)\left(\epsilon^{-1}\int_0^\epsilon
       (\delta d')^{-a} f(v'/(\delta d')^z)\,dv'\right)^{1/2}.
\]
For the lower bound swap the times in (5) and use \(r=R\). The liminf is at least the first term with \(d'=1+3\delta\) minus the second with \(d'=1\). Let \(\epsilon\downarrow0\) for each fixed \(\delta\), then \(\delta\downarrow0\). The second terms vanish by \(f(0+)=0\), and continuity gives \(\sqrt{f(s)}\) from the first terms. Sequential compactness proves the asserted uniformity.

⟨1⟩3. For the tail transfer,
\[
 h_{q,N}(d,u)=d^q H_N(d,u)+\int_d^\infty q r^{q-1}H_N(r,u)dr
\]
by Tonelli. Formula (2) gives \(h_{q,N}(c_N d,u)\le32e c_N^q\mathcal W_{2u} h_{q,N}(d,\cdot)\) for \(u>0\), with either mean from zero. This proves the implication to (17) after rescaling \(D\) by \(1/(c_N2^{1/z})\) and the upper bound by \(32e c_N^q 2^\beta\).

⟨2⟩1. Conversely choose \(D_0\) with a finite limsup in (17). Then \(m_{q,N}(u)\le C''(1+u^\beta)\) for \(u\ge0\), by the assumed tail at \(D_0\), the bound \(q C_* (D_0 u^{1/z})^{q-a}/(q-a)\) on the truncated moment from (3), and (3) on bounded times. For either mean substitute \(u=Ls\). For \(L\ge1\) the normalised integrands are bounded by \(C''(1+s^\beta)\) times the mean density, and at fixed \(s>0\) the limsup before the density is at most \(s^\beta\) times the limsup in (17) at \(D/s^{1/z}\). Use the limsup form of dominated convergence along arbitrary sequences of \(L\), then dominated convergence as \(D\to\infty\).

⟨2⟩2. The higher-order assumption bounds the normalised Abel tail by \(C'D^{q-q'}\) since \(N^{q-q'}\le(DL^{1/z})^{q-q'}\) on it.

⟨1⟩4. For fixed \(D\), integrate (3) to \(D u^{1/z}\) and rescale the radius by \(u^{1/z}\). By (J) with base radius \(r u^{1/z}\) the truncated moment divided by \(u^\beta\) tends to the first integral in (18) cut at \(D\), dominated by \(qC_* r^{q-a-1}\). The difference from the full quantity is nonnegative and at most the normalised tail in (17). Conversely the latter tail is at most \((1-2^{-q})^{-1}\) times the difference with truncation at \(D/2\), by evaluating on the strict tail. This proves both directions, with finiteness by ⟨1⟩3 under (17). Substitute \(s=r^{-z}\) for the second equality. QED by ⟨1⟩1–4.

A square profile determines a Euclidean coefficient only up to the bounds obtained by multiplying (18) by one and by \(2^{q/2}\), since \(Z\le Y\le\sqrt2 Z\). The ambiguity for general square-symmetric laws is exact. On each nonzero integer square radius put its given mass uniformly on four axial sites or on four corners. This preserves the square tails and multiplies the Euclidean moment by \(2^{q/2}\). This geometric example makes no Hamiltonian realisation claim.

**Theorem 11 (two bounded observations).** Take \(0<a<2,\ z\ge1,\ \beta=(2-a)/z\). For \(L\ge1\) and nonnegative integers \(m\) define
\[
 k_m=2^{-m}L^{-1/z},\quad M_L=\lceil 2\log_2 L\rceil,\quad
 D_L(k)=\tfrac12\sum_{j=1}^2\mathcal B_L(1-\cos(kx_j)),\quad
 Q_m(L)=L^{a/z}4^m D_L(k_m).
\]
Under (P), condition (17) at \(q=2\) for either norm is equivalent to
\[
 \boxed{\quad\lim_{m\to\infty}\limsup_{L\to\infty}
                (Q_{M_L}(L)-Q_m(L))=0.\quad}                       \tag{19}
\]
If also \(d_m=\lim_{L\to\infty}Q_m(L)\) exists finitely for all \(m\ge1\), then
\[
 d_*=\lim_m d_m<\infty,\qquad
 \lim_{u\to\infty}u^{-\beta}m_2(u)=\frac{4d_*}{\Gamma(1+\beta)}.     \tag{20}
\]
One positive \(d_m\) ensures positivity. This implication from (19) and the fixed-\(m\) limits needs no spatial power or profile.

⟨1⟩1. The scalar inequalities \(1-\cos(2t)\le4(1-\cos t)\) and \(0\le t^2/2-(1-\cos t)\le t^4/24\) follow from double-angle and Taylor's formula. Hence \(Q_m\) increases with \(m\). With \(y=Y(x)L^{-1/z}\) put
\[
 E_m(x)= y^2/4-\tfrac{4^m}{2}\sum_{j=1}^2(1-\cos(k_m x_j)).
\]
Then \(0\le E_m\le\min(y^2/4,4^{-m}y^4/48)\) and \(E_m\ge y^2/8\) for \(y\ge4\cdot2^m\) by bounding each cosine deficit by two. By (3) and Theorem 3 ⟨1⟩1,
\[
 0\le L^{a/z}\mathcal B_L(E_{M_L})
 \le \frac{24((8e)^4+1)}{48} L^{(a-4)/z}\longrightarrow0 ,
\]
using \(4^{-M_L}\le L^{-4}\). Thus (19) is equivalent to the vanishing double limit of \(L^{a/z}\mathcal B_L(E_m)\), since this is \(\tfrac14 L^{-\beta}\mathcal B_L(Y^2)-Q_m(L)\).

⟨1⟩2. The lower bound on \(E_m\) gives the Abel version of (17) by monotonicity of the thresholds. For the converse use (17) on \(y>D\) and the bound \(4^{-m}y^4/48\) otherwise. With the constant \(C_*\) for \(Y\), the latter contributes at most \(4^{-m}4 C_*D^{4-a}/(48(4-a))\) by the truncated tail integral. First send \(m\to\infty\) at fixed \(D\), then \(D\to\infty\). Use Theorem 10 and the two norm inequalities, which compare the weighted tails with a threshold change by at most \(\sqrt2\).

⟨1⟩3. With the fixed-\(m\) limits and (19), ⟨1⟩1 at one sufficiently large \(m\) bounds the limsup of \(\tfrac14 L^{-\beta}\mathcal B_L(Y^2)\). The sequence \(d_m\) is nondecreasing and bounded by that limsup. Sending \(m\to\infty\) in the error bound now proves convergence of the full quantity to \(d_*\). Apply (4) with \(\beta>0\). QED by ⟨1⟩1–3.

## 8. The exact critical coefficient in mean square

There is a further Tauberian conclusion at exponent zero. It applies to the Euclidean moment, using positivity in time and an integral of isotropic spatial tests. The conclusion allows the exceptional times in Theorem 10.

**Theorem 12.** At any flux and positive Gaussian disorder let \(0<a\le2\). If
\[
              \mathcal B_L(Y^a)/\log L\longrightarrow c_a
                      \quad(0\le c_a<\infty),                       \tag{21}
\]
then for each finite \(K_1\ge0\),
\[
 \sup_{|b|\le K_1 L}\frac1L\int_b^{b+L}
     \left|\frac{m_{a,Y}(u)}{\log L}-c_a\right|^2du\longrightarrow0.       \tag{22}
\]
For arbitrary \(b\) the same convergence holds for the **negative part** of the difference, uniformly in \(b\). In particular at \(b=0\) the ordinary logarithmic coefficient is exactly \(c_a\). Conversely the latter ordinary limit implies (21).

For \(a<2\), a sufficient set of inputs for (21) with \(c_a=a A_Y/z\) is the Euclidean version of (P), \(H_Y(r,\infty)\sim A_Y r^{-a}\), (J) for \(Y\) with \(f(\infty)=A_Y\), and one bound \(\mathcal B_L(Y^q)\le C_q' L^{(q-a)/z}\) for all large \(L\) and some \(q>a\). In this last implication (J) can be replaced by (16) at the indicated countable scales. No translation modulus such as (25) is required for (22).

⟨1⟩1. For \(a<2\) we construct a positive measure \(\nu\) on \((0,\infty)\) with
\[
 m_{a,Y}(u)=\int(1-\cos(u\omega))\,d\nu(\omega),\qquad
 \mathcal B_L(Y^a)=\int \vartheta(L\omega)\,d\nu(\omega),\quad
 \vartheta(y)=\frac{y^2}{1+y^2}.                                             \tag{23}
\]
⟨2⟩1. For \(k\in\mathbb R^2\) take the unitary group on the trace Hilbert space
\[
 T_k(u)B=e^{ik\cdot X} U(u)e^{-ik\cdot X}B U(u)^* .
\]
The spatial phase increments are translation invariant. Unitarity follows from cyclicity A1. Sample strong continuity and dominated convergence on the launch column give strong continuity there for bounded \(B\), then by density in the completion. Its correlation at \(1\) is \(\sum_x e^{ik\cdot x}p^u(x)\) by cyclically placing \(U(u)^*\) first. By the spectral theorem for strongly continuous unitary groups at the unit vector \(1\), the real part of its correlation is the cosine transform of a probability on absolute frequencies \([0,\infty)\). Equivalently, on the full line use the scalar spectral measure of the self-adjoint group generator and fold by absolute value. Measurability in \(k\) follows by testing the full measure against smooth compactly supported functions via Fourier inversion. Their transforms are integrable by twice integrating by parts, and the correlations are continuous in \(k\) by the absolutely convergent site sum. Continuous approximation and a monotone class argument extend this to Borel sets.

⟨2⟩2. Average these probabilities against the centred Gaussian law on \(k\) of covariance \(2r^{-2}\) times the identity, restrict to \((0,\infty)\), and call the result \(\nu_r\). By the Gaussian characteristic function and step 1.1 the nonnegative observable
\[
 H_r^\circ(u):=\sum_x(1-e^{-Y(x)^2/r^2})p^u(x)
       =\int(1-\cos(u\omega))d\nu_r(\omega)
\]
has Abel mean \(\int \vartheta(L\omega)d\nu_r\), increasing in \(L\), by direct integration. The family is measurable in \(r>0\) by the explicit Gaussian density. Put \(d_a=\Gamma(1-a/2)\). By the substitution \(v=y^2/r^2\) and integration by parts with vanishing boundary terms since \(0<a<2\),
\[
 y^a=\frac a{d_a}\int_0^\infty r^{a-1}(1-e^{-y^2/r^2})dr\quad(y\ge0).
\]
Integrate \(\nu_r\) against \(a r^{a-1}dr/d_a\) to get \(\nu\). Tonelli gives (23), with finite right side at every finite time and length by (3). In particular \(\int \min(1,\omega^2)d\nu\le2\mathcal B_1(Y^a)<\infty\).

⟨2⟩3. At \(a=2\), let \(C_j=i[K,X_j]\) be the bounded bond current of norm at most two and let \(\mathcal J\) be the sum of the two spectral measures on \(C_j\) of the strongly continuous conjugation group \(B\mapsto U(v)^* B U(v)\), folded onto \([0,\infty)\). This group is unitary and strongly continuous as in ⟨2⟩1. The bond formula gives
\[
 U(u)^*[X_j,U(u)]=\int_0^u U(v)^* C_j U(v)\,dv .
\]
Indeed \(e^{i\theta X_j} K e^{-i\theta X_j}\) has the same diagonal domain and norm-differentiable hopping with derivative \(-C_j\) at zero. Differentiate its unitary by bounded Duhamel and compare entries. Taking squared trace Hilbert norms and summing yields
\[
 m_2(u)=\mathcal J(\{0\})u^2+
 \int_{(0,\infty)}(1-\cos(u\omega))\,2\omega^{-2}d\mathcal J(\omega).
\]
Under (21) the nonnegative quadratic term must vanish, since its Abel mean is \(2\mathcal J(\{0\})L^2\). Thus (23) holds with \(d\nu=2\omega^{-2}d\mathcal J\) off zero. Direct integration yields the Abel identity, using Tonelli. The ordinary-to-Abel direction below uses only positivity of the moment and (3), so it too covers this endpoint.

⟨1⟩2. Assume (21) and write \(B(L)=\mathcal B_L(Y^a)\). We record the spectral consequences,
\[
 \begin{split}
 \int_{\omega<1/L}(L\omega)^2d\nu &= o(\log L),\\
 N_L:=\nu([1/L,\infty))&=c_a\log L+o(\log L),\\
 \sup_{x\ge1/L}\nu([x,3x])&=o(\log L).
 \end{split}                                                        \tag{24}
\]
Indeed \(\vartheta(2y)-\vartheta(y)=3y^2/((1+4y^2)(1+y^2))\) dominates \(3y^2/10\) for \(0\le y\le1\), and \(3(1-\vartheta(y))/5\) for \(y\ge1\). Its integral at \(y=L\omega\) equals \(B(2L)-B(L)=o(\log L)\), proving the first two claims by comparison. For \(1\le y\le3\) the difference is at least \(3/370\), so \(\nu([x,3x])\le(370/3)(B(2/x)-B(1/x))\). Uniformly for \(1/x\le L\) the latter difference divided by \(\log L\) tends to zero. To see this, above a fixed sufficiently large argument \(t'\) use \(B(2t')-B(t')\le\epsilon\log t'\), and below it use monotonicity and finiteness of \(B\). Send \(\epsilon\) to zero. This proves (24).

⟨1⟩3. The high-frequency cosine term
\(F_L(u)=\int_{[1/L,\infty)}\cos(u\omega)d\nu\)
has \(\mathcal O_{b,L}|F_L|^2=o((\log L)^2)\) uniformly in \(b\).

⟨2⟩1. Bound its square by the modulus squared of the corresponding complex exponential integral. Expanding and integrating in time is allowed since \(N_L\) is finite. For pairs with \(|\omega-\omega'|>D/L\), \(D\ge1\) fixed, the absolute value of the mean exponential is at most \(2/D\). These pairs cost at most \(2N_L^2/D\).

⟨2⟩2. For the other pairs and \(\omega\ge2D/L\), \(\omega'\in[\omega/2,3\omega/2]\). For smaller \(\omega\) one has \(\omega'\in[1/L,3D/L]\), covered by \(1+\lceil\log_3(3D)\rceil\) intervals of the form in (24). Thus close pairs cost \(N_L o(\log L)\) for each fixed \(D\). Divide by \((\log L)^2\), send \(L\) to infinity, then send \(D\) to infinity.

⟨1⟩4. The omitted low-frequency term in (23) is nonnegative, and if \(|u|\le(K_1+1)L\) it is at most \((K_1+1)^2/2\) times the first integral in (24). Thus (24) and step 3 give (22) by the triangle inequality in the normalised \(L^2\) space. For any start the nonnegative term can only reduce the negative part. Cauchy–Schwarz gives the ordinary conclusion. Conversely if \(M_0(v)=\int_0^v m_{a,Y}(u)du\sim c_a v\log v\) in the sense of the ratio to \(v\log v\) tending to \(c_a\), then \(B(L)=\int_0^\infty e^{-s}M_0(Ls)ds/L\) by Tonelli. The ordinary assumption and (3) give \(M_0(v)\le C' v(1+\log(1+v))\) for a finite constant. For \(L\ge e\) and after dividing by \(\log L\), dominate by \(C'e^{-s}s(3+s)\) and apply dominated convergence, using \(\int se^{-s}ds=1\) on the positive half-line. This treats \(c_a=0\) as well.

⟨1⟩5. We verify the sufficient inputs for \(a<2\).

⟨2⟩1. By full mass and A1, \(\lim_{L\to\infty}\mathcal A_L H_r^\circ=\sum_x(1-e^{-Y(x)^2/r^2})\Pi_{xo}=:P_r^\circ\) for each fixed \(r\). Indeed convergence on every finite set and unit total masses let one exhaust the plane. Since the Abel mean increases by step 1.2, it is bounded by \(P_r^\circ\). The formula
\[
 H_r^\circ(u)=\int_0^\infty 2w e^{-w^2}H_Y(wr,u)dw
\]
follows by integrating the indicator for each site. Thus \(r^a P_r^\circ\to A_Y d_a\) by dominated convergence using (P) and \(\int_0^\infty2w^{1-a}e^{-w^2}dw=d_a\). Similarly for any fixed \(s>0\)
\[
 r^a\mathcal A_{sr^z}H_r^\circ\longrightarrow
 \int_0^\infty 2w^{1-a}e^{-w^2}\int_0^\infty e^{-v} f(sv/w^z)dv\,dw
 \longrightarrow A_Y d_a\quad(s\to\infty).
\]
The first limit uses (J) at radius \(wr\), using Theorem 10 if starting from (16),, dominated by the uniform upper bound after (P). The second uses boundedness and the limit of the profile at infinity.

⟨2⟩2. Fix \(\epsilon>0\). Choose \(s\ge1\) sufficiently large and then \(r_0\ge1\) sufficiently large. Step 5.1 and monotonicity imply \(r^a\mathcal A_L H_r^\circ\in[A_Y d_a-\epsilon,A_Y d_a+\epsilon]\) whenever \(r_0\le r\le(L/s)^{1/z}\). The upper bound holds also to \(L^{1/z}\). The integral below \(r_0\) with weight \(ar^{a-1}/d_a\) costs at most \(r_0^a/d_a\).

⟨2⟩3. Put \(q'=\min(q,2)>a\). For \(r>L^{1/z}\), use \(1-e^{-y^2/r^2}\le(y/r)^{q'}\). By the uniform tail bound after (P), the \(q'\)-moment below \(L^{1/z}\) is at most \(q'C_*L^{(q'-a)/z}/(q'-a)\), and above it use \(Y^{q'}\le L^{(q'-q)/z}Y^q\). Taking the Abel mean gives a bound for the weighted integral over \(r>L^{1/z}\) of
\[
 \frac{a}{d_a(q'-a)}\left(\frac{q'C_*}{q'-a}+C_q'\right).
\]
It is independent of \(L\) for all sufficiently large \(L\). Step 5.2 therefore traps the liminf and limsup of \(B(L)/\log L\) between \(a(A_Yd_a\mp\epsilon)/(zd_a)\). Send \(\epsilon\downarrow0\).

⟨1⟩6. QED by steps 1–5. This proof uses Euclidean radial tests. No rotation invariance beyond the explicitly stated inputs was imposed on the magnetic model.

## 9. Individual times without a spatial hypothesis

Here is a different lower bound on the actual plane. Its scale is determined by the change of a single positive integral under Gaussian smoothing in **energy difference**. It applies even with a plateau defect. Two versions are useful. A difference at adjacent energy resolutions certifies an entire dyadic block of times. Replacing it by a difference from the limiting value certifies **all later times**. The formula gives an unconditionally diverging function, with a model-dependent rate. We do not obtain a prescribed elementary function of time as a lower bound.

Use the three intervals of **mk-third** (A10) including the computer-assisted **me-certificate** (A4), and **mt-windows** (A12). In the notation of A12 write \(\mathcal B\) for their total length and
\[
 R_*=55000,\quad c_w=3/3125000,\quad
 A_w=141b\mathcal B+6M/\lambda,\quad L_w=256A_w/(\pi c_w^2),\quad
 R_j=2^j R_*\quad(j\ge0),\qquad L_R=L_w R^6 .
\]
Use the real even integrable site densities \(\psi_{xo}\) in **mt-gaplaw** (A13) in disorder units. Write \(\operatorname{sinc} y=\sin(y)/y\) with value one at zero. In hopping units set
\[
 \begin{split}
 g_R(\omega)&=(1-\operatorname{sinc}(L_R\omega))\,
             \lambda^{-1}\sum_{Z(x)\le R}\psi_{xo}(\omega/\lambda),\\
 \vartheta_*&=1/(b_p+2),\qquad p=1+\vartheta_*/12,\qquad
 J_R(h)=\int_{\mathbb R}|g_R*\gamma_h|^p\,d\omega,\\
 S(h)&=\sum_{j\ge0}R_j^{-4}J_{R_j}(h),\qquad
 K_* =4\sqrt{800/(p(p-1))}.
 \end{split}                                                        \tag{25}
\]
Here \(\gamma_h\) is the centred Gaussian of standard deviation \(h\ge0\), with \(\gamma_0=\delta_0\). The signed densities are summed **before** the absolute value. No assertion that a sharp spatial cutoff has a positive gap measure is used.

**Theorem 13 (derived here, unconditional).** The function \(S(h)\) increases to the finite \(S(0)\) as \(h\downarrow0\). For any integer \(\ell\ge0\) take either row of
\[
\begin{array}{c|c}
\text{times certified}& D\\ \hline
 2^\ell\le |u|\le 2^{\ell+1}
     &S(2^{-\ell-1})-S(2^{-\ell})\\
 |u|\ge 2^\ell
     &S(0)-S(2^{-\ell}) .
\end{array}                                                         \tag{26}
\]
In each row \(D>0\). Set
\[
 B(D)=\left(\frac{c_w}{8K_*}\right)^{1/5}D^{-1/10},
 \qquad j(D)=\left\lfloor\log_2(B(D)/R_*)\right\rfloor .
\]
For every indicated time, simultaneously for all \(0\le j\le j(D)\) and all \(q>0\),
\[
 \begin{split}
 H_Z(R_j,u)&\ge c_w/(8R_j^2),\\
 m_{q,Z}(u)&\ge\frac{c_w(1-2^{-q})}{8}
                  \sum_{j=0}^{j(D)} R_j^{q-2}.                     \tag{27}
 \end{split}
\]
An empty sum is zero. In particular \(m_2(u)\ge(3c_w/32)\max(0,1+j(D))\), and for \(q>2\), \(B(D)\ge R_*\), one has \(m_q(u)\ge(c_w/8)(B(D)/2)^{q-2}\). These bounds diverge in both rows as \(\ell\to\infty\). The second row is monotone. The first uses only positive smoothing widths and its sequence of \(D\)'s is summable. Proposition 14 below describes finite approximation without knowing a plateau entry.

⟨1⟩1. A shifted interval removes the zero frequency while retaining a uniform lower bound.

⟨2⟩1. By A13, with \(\widehat g(u)=\int e^{-iu\omega}g(\omega)d\omega\),
\[
 \widehat g_R(u)=\mathcal O_{u-L_R,2L_R}H_Z(R,\cdot)-H_Z(R,u).
                                                                    \tag{28}
\]
Indeed escape is one minus the inner probability, so subtracting the instantaneous value from the mean gives the sign in (25). Integrate each of the finitely many absolutely integrable Fourier representations. A12 gives the first term at least \(c_w/(4R^2)\) for every \(R=R_j\). There is no estimate on the speed of convergence to a spatial plateau in this step.

⟨2⟩2. The A13 domination of the site densities by the mean of the two root gap laws, translated to hopping units, gives
\[
 \|g_R\|_1\le18 R^2,\qquad
 \int (1+\omega^2)|g_R*\gamma_h|\,d\omega\le200 R^2
                  \quad(0\le h\le1).                                \tag{29}
\]
In fact the two expected root gap laws coincide by translation. Each is a probability with second moment at most \(2\mathbb E\|K\delta_o\|^2=2(4+\lambda^2)\) by expanding the squared difference for two independent draws conditional on the field. The multiplier in (25) is between zero and two. The ball contains at most \(9R^2\) sites. Convolving the variation bound adds at most \(h^2\) to the second moment per unit mass, so the coefficient is at most \(18(2+2(4+\lambda^2))<200\).

⟨1⟩2. The near-zero cutoff in (25) makes an \(L^p\) bound available **without** (7).

⟨2⟩1. Write \(n_0=2^{56}\), \(h_{\rm dis}=1/\lambda=5,\ C_p=2^{60}(1+h_{\rm dis}^2)\) and
\[
 B_*=9\left(\lambda L_w+2C_p+
       (8\cdot10^6 M^2/\lambda)(2n_0)^{b_p+1}\right).
\]
For any Borel set \(F\) of length \(0<v\le1\), apply A13 with \(n=n_0\lceil v^{-\vartheta_*}\rceil\). Inside \(|\omega|<\lambda/n\), \(1-\operatorname{sinc}(L_R\omega)\le L_R|\omega|\) by integrating \(1-\cos\) and using its Lipschitz bound. Outside use A13 with length \(v/\lambda\) in disorder units. Thus
\[
 \int_F |g_R|\le9 R^2\left(\lambda L_R/n+2C_p/n+
        (8\cdot10^6 M^2/\lambda)n^{b_p+1}v\right)
          \le B_* R^8 v^{\vartheta_*}.
\]
Here \(1-(b_p+1)\vartheta_*=\vartheta_*\). Null sets cost zero by absolute continuity. No lower bound on any root weight was used.

⟨2⟩2. For \(T=18R^{2+6/\vartheta_*}\), Tonelli gives
\[
 J_R(0)=(p-1)\int_0^\infty y^{p-2}
                       \int_{\{|g_R|>y\}} |g_R|\,d\omega\,dy
 \le 18R^2 T^{p-1}+
       \frac{B_*R^8(18R^2)^{\vartheta_*}}{11}T^{p-1-\vartheta_*}.
\]
For \(y\le T\) use (29). Above \(T\) use the length bound \(18R^2/y\le1\), ⟨2⟩1 and \((p-1)/(\vartheta_*+1-p)=1/11\). Both powers of \(R\) on the right are \(2+(2+6/\vartheta_*)(p-1)\le3\). Hence for \(C_*=18^p+B_*18^{p-1}/11\), local to this proof,
\[
 J_R(h)\le C_*R^3,\qquad S(h)\le2C_*/R_* .
\]
Indeed convolution with a probability contracts \(L^p\) by Jensen and Tonelli. Gaussian variances add, so \(J_R\) is nonincreasing in \(h\). Approximation in \(L^p\) by continuous compactly supported functions proves convergence at zero by translation continuity, followed by dominated convergence in the series.

⟨1⟩3. Quantify the loss under smoothing. Let \(0\le h_0<h_1\le1\), \(\sigma=\sqrt{h_1^2-h_0^2}\), \(f=g_R*\gamma_{h_0}\). In the product measure \(dx\,d\gamma_\sigma(y)\) put \(a'=f(x-y)\), \(b'=(f*\gamma_\sigma)(x)\) and \(w=|a'|+|b'|\).

⟨2⟩1. For real \(a',b'\), the tangent remainder of \(|\cdot|^p\) at \(b'\) is at least
\[
 \frac{p(p-1)}2\,\frac{|a'-b'|^2}{w^{2-p}},
\]
with zero when \(w=0\). Indeed integrate the second derivative \(p(p-1)|t|^{p-2}\) with the linear Taylor weight on the segment. This derivative is locally integrable even across zero since \(p>1\), and is bounded below there by \(p(p-1)w^{p-2}\) almost everywhere. The linear term integrates to zero by the conditional mean, with absolute integrability by Hölder. The integrated remainder is \(J_R(h_0)-J_R(h_1)\).

⟨2⟩2. By (29) applied to the absolute majorant \(|g_R|*\gamma_{h_1}\), \(\iint(1+x^2)w\le400 R^2\). For \(r'=2-p\in[1/2,1)\), Hölder bounds
\[
 \iint w^{r'}\le (400R^2)^{r'}
        \left(\int_{\mathbb R}(1+x^2)^{-r'/(1-r')}\,dx\right)^{1-r'}
 \le400 R^2
\]
since the last integral is at most \(\pi\). Cauchy–Schwarz with ⟨2⟩1 therefore gives
\[
 \begin{split}
 e^{-h_0^2u^2/2}(1-e^{-\sigma^2u^2})|\widehat g_R(u)|
 &=\left|\iint e^{-iu(x-y)}(a'-b')\,dx\,d\gamma_\sigma(y)\right|\\
 &\le \sqrt{\frac{800}{p(p-1)}}\, R
          \sqrt{J_R(h_0)-J_R(h_1)}.                               \tag{30}
 \end{split}
\]
For the equality, the first transform is \(\widehat f(u)\), the second is \(\widehat f(u)\) times two Gaussian factors. Both are absolutely integrable by (29).

⟨1⟩4. In the first row of (26) set \(h_0=2^{-\ell-1},h_1=2^{-\ell}\). Then \(h_0|u|\in[1/2,1]\), so the coefficient on the left of (30) is at least \(e^{-1/2}(1-e^{-3/4})>1/4\). In the second row set \(h_0=0,h_1=2^{-\ell}\), giving at least \(1-e^{-1}>1/4\). All summands in \(D\) are nonnegative, so \(J_R(h_0)-J_R(h_1)\le R^4D\) at each listed radius. Consequently
\[
 |\widehat g_R(u)|\le K_* R^3\sqrt D .
\]
For \(R\le B(D)\) this is at most \(c_w/(8R^2)\). By (28) this proves the first inequality of (27). If \(D=0\), the same proof would give the lower bound at every listed radius at a fixed finite time, contradicting (3) as \(R\to\infty\).

⟨1⟩5. For each displacement,
\[
 Z^q\ge (1-2^{-q})\sum_{j\ge0} R_j^q\mathbf1_{\{Z>R_j\}}
\]
by telescoping the geometric progression up to the last strict threshold. Sum against \(p^u\) and use ⟨1⟩4. At \(q>2\) one can instead use the largest available radius alone, which exceeds \(B(D)/2\). The first sequence of differences in (26) telescopes, and the second tends monotonically to zero by ⟨1⟩2. QED by ⟨1⟩1–5.
