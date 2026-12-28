# One local functional per energy, uniformly in time and sharp radius

Campaign 6. Analytical synthesis of D1, D2 and the scalar transfer argument. Working chapter, unrefereed. No change of status to the record.

## 1. Statement and inputs

**Derived here, unrefereed.** There is a common sharp-window argument for the instantaneous channel and the atomic plateau. It uses positive matrices dominated by a narrow spectral projection, including the pullback of a detector on a *moving lattice line*. The latter eliminates the spatial boundary error at **every** radius. A scalar diagnostic involving only open finite squares is equivalent to the local input below. The unconditioned phase-uniform transfer bound is \(17D_m(I)\) at distance \(3m\).

**Conditional.** Under the local input alone, within a shrinking energy interval there is a uniform \(o(\text{interval length})\) replacement of both local probes by their ordinary spectral functionals. This includes arbitrary spectral subselections, arbitrary individual times and arbitrary square radii. Distinct energies have negligible interference even at individual times. A single additional scalar tightness input transfers this conclusion to the whole response for every \(a>0\). There is no continuity assumption in time or radius and no assumption on conditional independence, on the full random commutant or on a common scaling profile.

**Open.** Neither input at the proposed critical energies is proved here. Convergence of scalar sector weights, identification of the energies and independence of their ordinary functionals are separate questions. The result gives no unconditional rank count.

### Plane and conventions

Use the infinite plane and hopping units. Put \(q_x=\lambda v_x\), with independent standard real Gaussian \(v_x\), \(\lambda=1/5\), \(\phi=2\pi/3\), \(K=K_0+\operatorname{diag}q\), \(K_0=-A_\phi\). The forward horizontal and vertical entries of \(A_\phi\) are \(1,e^{i\phi x_1}\) from \(x\), with conjugate reverse entries. Write
\[
 |x|=\|x\|_\infty,\quad B_R=\{x:|x|\le R\},\quad
 T_y|x\rangle=e^{i\phi y_1x_2}|x+y\rangle,\quad
 (S_yq)_x=q_{y+x}.
\]
Thus \(K(S_yq)=T_y^*K(q)T_y\). Scalar phases of translation products disappear in conjugations. Use \(A,B\) for local deterministic probes, \(B_x=T_xBT_x^*\), \(m_A=\sum_{i,j}|A_{ij}|\) and similarly \(m_B\). All formulas are complex bilinear, real on Hermitian probes when the channel preserves adjoints. Put \(P_o=|o\rangle\langle o|\), \(P_I=\mathbf1_I(K)\), \(P_{\{t\}}\) for sample atoms, \(\mu_o(I)=P_I(o,o)\), \(G(z)=(K-z)^{-1}\), \(N(I)=\mathbb E\mu_o(I)\). The density of \(q_o\) is \(p(t)=W\exp(-t^2/(2\lambda^2))\), \(W=(\sqrt{2\pi}\lambda)^{-1}\).

The recorded inputs are me-spectral (REVIEW58 §6 A1, covariance, cyclic trace per site \(\tau(C)=\mathbb E C_{oo}\), conditional spectral averaging \(\mathbb E_{q_o}\mu_o(I)\le W|I|\)), me-moments (A3, simplicity), and mt-channel (A15, local plateau and full-mass equivalence). The proof of the all-times bound adapts mw-short (A18) directly. No unrecorded result is used as a premise. The operator domain is that of the real diagonal since \(\|K_0\|\le4\) by row and column sums. Truncation makes finite vectors a core, also after deletions. Resolvents are measurable by convergence of open restrictions on this core and the uniform nonreal resolvent bound applied on the dense image of the core. Spectral calculus then gives measurable projection entries. For atomic sums take a convex mixture of site spectral measures with every coefficient positive. Enumerate its jumps using quantiles at rationals strictly within the jumps, testing by interval limits and deleting repeats. Singleton entries are jointly measurable by shrinking intervals. All open finite squares below have the induced bonds.

### Sharp tests

For bounded Borel filters \(g,h\), let
\[
 C_R(g,h;B,A)=\sum_{|x|>R}\mathbb E\operatorname{Tr}
       (B_x g(K) A h(K)^*),\qquad S_R(g)=C_R(g,g;P_o,P_o).
\]
In subscripts \(S_R\) with a real argument denotes a tail, distinct from the field shift \(S_y\) with a lattice vector. At time \(u\) take \(g=h=g_u\), \(g_u(t)=e^{-iut}\). For the plateau use
\[
 C_R^{\rm p}(\psi;B,A)=\sum_{|x|>R}\mathbb E\sum_t
        \psi(t)\operatorname{Tr}(B_xP_{\{t\}} A P_{\{t\}}),\qquad
 S_R^{\rm p}(I)=C_R^{\rm p}(\mathbf1_I;P_o,P_o).
\]
Here \(\psi\) may be a bounded Borel weight. The scalar escape
\[
 D_R(I)=S_R^{\rm p}(I)+\tau(P_I(1-P_{\rm pp}))
\]
includes the continuous defect. Negative test radii include all sites. The spectral filters in the statements are deterministic. Bounds on individual columns also hold for measurable covariant contractions with the indicated spectral support.

### Hypotheses in one place

Fix a finite list of distinct prescribed real energies \(e_i\), \(1\le i\le b\). Write \(I_i(s)=[e_i-s,e_i+s]\).

**(L) Local spectral test.** At each \(e=e_i\), in the original product law, require
\[
 G_{oo}(e+i\eta)\ \longrightarrow\text{a finite real random variable in probability},
 \qquad
 \Pr\!\left\{\int |t-e|^{-2}\,d\mu_o(t)=\infty\right\}>0 .           \tag{1}
\]
The probability is then one. An equivalent scalar test on finite squares is given below. A sufficient condition for the first clause is \(\int |t-e|^{-1}d\mu_o(t)<\infty\) almost surely, by dominated convergence. This is a fixed-energy assertion.

**(T) Scalar energy tightness.** Only for the passage to the whole channel, take \(a>0\), \(\delta_R=R^{-a}\), \(O_R(L)=\mathbb R\setminus\bigcup_i I_i(L\delta_R)\), and require
\[
 \lim_{L\to\infty}\limsup_{R\to\infty}
       \delta_R^{-1}D_R(O_R(L))=0 .                                \tag{2}
\]
All large-radius limits use integer \(R\). This same single scalar input serves at every clock. For the atomic response alone one can replace \(D_R\) by \(S_R^{\rm p}\), leaving the defect undecided.

### Main conclusions

Define the ordinary functional
\[
 f_i(A)=\lim_{s\downarrow0}\frac{\mathbb E\operatorname{Tr}(A P_{I_i(s)})}
                                    {N(I_i(s))}.                  \tag{3}
\]
Under (L) the limit exists, \(f_i\) is positive and \(f_i(P_o)=1\). Uniformly for \(R\ge0\), \(|g|\le\mathbf1_{I_i(s)}\), \(|h|\le\mathbf1_{I_j(s)}\), and \(|\psi|\le\mathbf1_{I_i(s)}\), the following errors are \(o(s)\) as \(s\downarrow0\):
\[
 \begin{split}
 C_R(g,h;B,A)&-\mathbf1_{i=j} f_i(A)f_i(B)\, C_R(g,h;P_o,P_o),\\
 C_R^{\rm p}(\psi;B,A)&- f_i(A)f_i(B)\, C_R^{\rm p}(\psi;P_o,P_o).
 \end{split}                                                       \tag{4}
\]
The second statement is convergence in total variation of the energy error on the interval. The first is a uniform test against products of filters. No joint total-variation claim in two energy variables is needed.

Under (L) and (T), partition the energy line into fixed Borel sectors \(V_i\) each containing a neighbourhood of its own \(e_i\). For any \(|g|\le1\) set \(s_{i,R}(g)=S_R(g\mathbf1_{V_i})\). Use \(s_{i,R}({\rm p})=S_R^{\rm p}(V_i)\) and \(C_R({\rm p};B,A)=C_R^{\rm p}(1;B,A)\), writing \(C_R(g;B,A)=C_R(g,g;B,A)\). Then
\[
 C_R(c;B,A)=\sum_{i=1}^{b}s_{i,R}(c) f_i(B) f_i(A)+o(\delta_R)        \tag{5}
\]
uniformly over \(c={\rm p}\) and all the stated \(g\), including any sequence \(u_R\) in \(g_{u_R}\). It therefore holds after averaging against any deterministic probability laws of the times. The weights are nonnegative, \(O(\delta_R)\) and independent of the sector choice up to \(o(\delta_R)\). If at any specified observation rule their scaled limits exist, the limiting rank is the dimension of the span of the \(f_i\) with positive limiting weights. These are implications of (4), proved in §7. The hypotheses do not presume the scalar limits.


## 2. Recovering a complex column from the scalar resolvent

Write \(K^{(F)}\) for deletion of a finite set \(F\), including the empty deletion. At the root the off-diagonal column of \(K\) is \(-b_o\). For \(z=e+i\eta\) put
\[
 w(z)=(K^{(o)}-z)^{-1}b_o,\qquad
 \zeta(z)=z+b_o^*w(z),\qquad G_{\cdot o}(z)=\frac{(1,w(z))}{q_o-\zeta(z)} .
                                                                    \tag{6}
\]
These are Schur identities on the diagonal domain. In particular \(\Im\zeta=\eta(1+\|w\|^2)\).

**Lemma 1 (tightness and the spread test).** In any deletion, for the resolvent \(J\) compressed to any \(n\ge1\) retained sites,
\[
 \mathbb E\sqrt{\|J\|}\le \frac{8\sqrt2\,n^{9/4}}{\sqrt\lambda}
 \qquad(\eta>0).                                                    \tag{7}
\]
The event \(X_2(e)=\int |t-e|^{-2}\,d\mu_o(t)=\infty\) has probability zero or one.

*Proof.*

⟨1⟩1. Fix all other variables and the differences of the \(n\) variables from their mean \(v\). By Gaussian orthogonality the latter is independent, of standard deviation \(\sigma'=\lambda/\sqrt n\). Schur elimination gives \(J=(vI+D)^{-1}\), \(\Im D\le-\eta I\), where \(\Im D=(D-D^*)/(2i)\). Indeed the subtracted exterior term is a compression by the hopping of a resolvent of positive imaginary part.

- ⟨2⟩1. For a fixed nonzero vector \(a\), \(F(v)=a^*Ja\) has positive imaginary part on the closed lower half-plane by the inverse identity. There \(\Re\sqrt{-iF}\ge\sqrt{|F|/2}\), using the square root with positive real part. Its value at \(-i\sigma'\) is at most \(\|a\|/\sqrt{\sigma'}\) by the inverse norm bound. This positive harmonic function dominates in the mean its boundary values integrated against \(\sigma'/[\pi(t^2+\sigma'^2)]\). Indeed map the disk by \(z\mapsto-i\sigma'(1+z)/(1-z)\), apply the mean value formula on circles and Fatou's lemma, with the displayed density from the boundary change of variables.
- ⟨2⟩2. The Gaussian density divided by this Poisson density is at most \(2\pi(2\pi)^{-1/2}\exp(-1/2)<2\), by maximizing \((1+x^2)\exp(-x^2/2)\). Thus \(\mathbb E_v\sqrt{|F|}\le 2\sqrt2\|a\|/\sqrt{\sigma'}\). Polarize with the four vectors \(\delta_i+i^k\delta_j\), \(0\le k<4\), where \(i\) in the power denotes the imaginary unit. Each coefficient has modulus \(1/4\) and each vector norm is at most two. Subadditivity of the square root and \(\sqrt{\|J\|}\le\sum_{x,y}\sqrt{|J_{xy}|}\) give (7).

⟨1⟩2. By spectral calculus \(X_2=\lim_{\eta\downarrow0}\Im G_{oo}(e+i\eta)/\eta\), and \(X_2<\infty\) exactly when \(\delta_o\in\operatorname{Ran}(K-e)\). In fact existence of a preimage gives the integral bound by its squared norm, and conversely apply the inverse spectral multiplier to \(\delta_o\). The image belongs to the domain since \(t/(t-e)=1+e/(t-e)\).

- ⟨2⟩1. Vary just \(q_j=t\), writing \(L_t=K(t)-e\). If at any value a solution of \(L_t v=\delta_o\) has \(v_j=0\) it works for all values. Otherwise two solutions \(v,w\) at distinct \(t,r\) give \(L_r(v-w)=(r-t)v_j\delta_j\). With \(b'=(v-w)/((r-t)v_j)\),
\[
 L_c\left(w-\frac{(c-r)w_j b'}{1+(c-r)b'_j}\right)=\delta_o
\]
except possibly at one value. The domains coincide under this bounded change.
- ⟨2⟩2. Thus the set of working values has at most one element or omits at most one. Under independent resampling of that site the event is unchanged almost surely. Resample any finite set one at a time, keeping the product law at each step. The replaced indicator is independent of the old values on the set. Hence the original indicator is independent of all cylinder events and by a monotone class argument of itself.

⟨1⟩3. QED by ⟨1⟩1–2.

**Lemma 2 (interior determination).** Let \(C=B_l\), \(l\ge2\), and \(F\) be the sites outside \(C\) adjacent to it. Two Hermitian matrices on \(C\cup F\) agree on every row or column touching \(C\), with the prescribed hoppings there and arbitrary fixed real diagonals. If their inverses after adding the same free real diagonal have identical diagonals almost everywhere in the added variables, then the inverses agree on \(C\times C\) almost everywhere.

*Proof.* All determinants with independent diagonal variables have top coefficient one. A nonzero polynomial has a null real zero set by induction in the variables using the finite root count and Fubini, also for complex coefficients by taking squared modulus.

⟨1⟩1. For the two determinant polynomials the logarithmic derivatives (derivative divided by determinant) agree by the inverse diagonal formula. Their ratio is constant on an open ball of regular points, hence identically constant by polynomial uniqueness. The top coefficients give equality. Extracting the product of the variables outside any chosen subset gives equal principal determinants on that subset, retaining the inside variables. In particular diagonals and corresponding entry moduli agree. Each \(i\in F\) has just one anchor \(a(i)\) in \(C\). Make these links one by a common diagonal unitary on \(F\). Write \(B,B'\) locally for the resulting fixed exterior blocks and \(L\) for the variable interior inverse.

⟨1⟩2. For distinct anchors \(a,b\), the values of \(L_{ab}\) do not lie in a real affine line.

- ⟨2⟩1. Their closure includes zero by sending the common diagonal to infinity. Sending variables off any subset to infinity gives the restricted inverse wherever invertible by Schur elimination. If both coordinates differ, use two monotone shortest paths differing by interchange of consecutive perpendicular steps. Each is induced. Its endpoint cofactor is the product of successive hopping entries up to sign by the triangular minor, and the denominator is real. The two products have nonreal ratio by the plaquette phase. This excludes a line through zero.
- ⟨2⟩2. For aligned anchors use the straight path, then include two further sites forming a plaquette on the first bond on a side inside \(C\). If the inverse entries were on the straight path line, every coefficient of the numerator polynomial in the actual diagonals would lie on that line by taking the perpendicular real projection. At zero diagonal the cofactor expansion consists of simple endpoint paths with disjoint cycles on the remaining vertices, by reading the permutation with one row and one column missing. There are exactly two possible paths, the straight one and the one taking the three-bond detour. The straight one leaves a two-cycle of real product. The detour visits every vertex and contributes its product with sign, of nonreal ratio to the straight path. Thus the constant coefficient contradicts the line condition, also for adjacent anchors.

⟨1⟩3. Keep \(C\) and two exterior sites and take the Schur determinant after eliminating \(C\). The diagonal terms agree, so
\[
 |B_{ij}-L_{a(i),a(j)}|=|B'_{ij}-L_{a(i),a(j)}|.
\]
For distinct anchors the perpendicular bisector alternative is excluded by ⟨1⟩2. At a shared corner anchor the available \(L_{aa}\) include at least two different real values, by isolating the site in the limit. The two entries are equal or conjugate.

⟨1⟩4. Suppose a shared-anchor pair \(i,j\) has distinct conjugate entries. There are just two such sites at that anchor. For any third exterior site \(k\) compare the three-site Schur determinants. Equal diagonals and pair moduli leave equality of the real parts of the triangle products. Since the \(ij\) factor changes by a nonzero purely imaginary amount,
\[
 \Im[(B_{jk}-v)\overline{(B_{ik}-v)}]=0,\qquad v=L_{a(i),a(k)} .
\]
This is a real affine equation in \(v\) with zero linear part only if \(B_{jk}=B_{ik}\). Thus the two rows agree outside the pair by ⟨1⟩2, also in the other matrix. Eliminating the pair with real diagonals \(c,d\) and edge \(z\) gives a correction depending on that edge through \((c+d-2\Re z)/(cd-|z|^2)\), by sandwiching the two-by-two inverse between the all-ones vectors. Conjugating this edge leaves the inverse on the remaining sites unchanged almost everywhere. Change all such disjoint pairs successively. These changes preserve the equal-row property of the other pairs.

⟨1⟩5. The matrices now coincide and the interior compression was unchanged. QED by ⟨1⟩1–4.

**Lemma 3 (pointwise reconstruction).** At a fixed real \(e\), the first clause of (1) implies entrywise convergence in probability of the plane resolvent and all finite deletions to finite Hermitian matrices of entries. In particular \(w_x(e+i\eta)\to u_x\) at each nonroot site in exterior probability, with \(u_o=1\) by convention, and \(Z=e+b_o^*u_{\ne o}\) is real. The limiting entries need not form a bounded operator. Under (L), \(\sum_x |u_x|^2=\infty\) almost surely.

*Proof.* Use Lemmas 1–2.

⟨1⟩1. Keep \(C\cup F\) as in Lemma 2. Its compressed resolvent is \((\operatorname{diag}q_{C\cup F}+H_\eta)^{-1}\) with \(H_\eta\) independent of these variables. It differs from \((K_0)_{C\cup F}-(e+i\eta)I\) only in the \(F\) block. It is tight since the exterior term is a compression of the deleted resolvent on the finite outer neighbours sandwiched by hoppings of norm at most four, to which (7) applies. If \(D_\eta=\operatorname{diag}q_{C\cup F}+H_\eta\), then
\[
 -\Im H_\eta=D_\eta^*(\Im D_\eta^{-1})D_\eta .
\]
The latter tends to zero in probability by tightness and the bound of the norm of the positive middle matrix by the sum of its diagonal entries, each tending to zero by stationarity and (1).

⟨1⟩2. For two fixed matrices \(H,H'\), define \(d_1\) by adding the same independent Gaussian diagonal to both and averaging the minimum of one and the sum of absolute differences of inverse diagonal entries. Let \(d_2\) use the entries of the inverses in \(C\times C\) instead. Both are continuous by the top monomial argument and bounded convergence. Since each plane diagonal converges in probability, \(\mathbb E d_1(H_\eta,H_{\eta'})\to0\) as both heights decrease to zero, by independence from the common diagonal. The same holds for \(d_2\). Indeed on each compact norm ball a sequence with \(d_1\), both heights and both imaginary-part norms tending to zero can only have cluster pairs of the structure in Lemma 2 with equal inverse diagonals almost everywhere. Their \(d_2\) vanishes. Compactness, tightness, ⟨1⟩1 and Markov's inequality give the assertion. Thus all entries on \(C\) are Cauchy in probability in the original field. Choose a subsequence with successive differences exceeding \(2^{-k}\) with probability at most \(2^{-k}\), obtaining a finite limit almost surely and then in probability along the whole family by the Cauchy criterion. Exhaust by squares. Positivity of the imaginary part and its vanishing diagonals give a Hermitian limit by the two-by-two inequality.

⟨1⟩3. For any finite deletion \(J\), the inverse of the finite compression \(G_{JJ}\) is tight by the Schur formula and (7) on its outside neighbours. Its limiting compression must be invertible almost surely since a zero smallest singular value would force arbitrarily large inverse norms with probability bounded away from zero. The identity
\[
 G^{(J)}_{xy}=G_{xy}-G_{xJ}G_{JJ}^{-1}G_{Jy}\qquad(x,y\notin J)
\]
therefore gives convergence in probability, and Hermitian limits for the deletions. Exterior-measurable versions follow by almost sure subsequences. Apply this at \(o\) to obtain the asserted \(u,Z\). The original \(q_o-Z\) is nonzero almost surely by independence and the continuous density.

⟨1⟩4. On a common almost surely converging subsequence, (6) gives the full limiting column \(u/(q_o-Z)\). At finite \(X_2(e)\) spectral dominated convergence gives strong column convergence, hence square summability of \(u\). Conversely, the coordinate equations give \((K-e)u=(q_o-Z)\delta_o\) entrywise by the finite hopping range. If \(u\in\ell^2\), the equation puts the diagonal term in \(\ell^2\), so this is a domain solution and \(X_2(e)<\infty\) by Lemma 1. Its zero-one conclusion proves divergence under (L), also for the exterior law. QED by ⟨1⟩1–4.


## 3. The law at a prescribed energy and dominated matrix limits

In this section assume only the **first** clause of (1). Set \(I(s)=[e-s,e+s]\), \(M_s=P_{I(s)}/(2s)\), \(m_s=M_s(o,o)\). Use \(\mathbb P_*\) for the original exterior law off \(o\). On that exterior define the full field \(\Theta=(Z,q_{\ne o})\) and the finite measure
\[
 d\nu=p(Z)\,d\mathbb P_*,\qquad n=\nu(1)\in(0,W].
\]
Also regard \(\nu\) as a measure on the full field by insertion of the root. Its exterior marginal is equivalent to product measure. Field tests below can be arbitrary bounded functions of the exterior and bounded continuous cylinder functions of the full field, as specified. The vector \(u\) is computed from the actual exterior.

**Lemma 4 (local matrix law).** For every \(x\), \(0<|u_x|<\infty\) almost surely. With \(r_x=|u_x|^2\),
\[
 \int r_x\,d\nu=n,\qquad
 \lim_{s\downarrow0}\mathbb E[M_s(x,y) l(q)]
    =\int u_x\bar u_y l(\Theta)\,d\nu                               \tag{8}
\]
for bounded continuous cylinder \(l\). Thus (3) exists with \(nf_e(A)=\int u^* A u\,d\nu\), using finite sums on the probe support. The functional is strictly positive on every nonzero positive local probe and \(|f_e(A)|\le m_A\). The laws \(\nu_i\) for distinct energies meeting the first clause of (1) are mutually singular on the full field.

*Proof.* Use Lemma 3 and A1.

⟨1⟩1. A finite resampling identity gives nonvanishing. Keep any finite square \(U\) containing \(o,x\) and all their neighbours in its interior, and write \(J=U\setminus\{o\}\). For exterior \(q_{U^c}\) fixed, the limiting column on \(J\) is
\[
 u_J=D_J^{-1}b_o,\qquad
 D_J=(K_0)_J+\operatorname{diag}q_J-e-L^*G^{(U)}(e+i0)L ,
\]
where \(L\) is the coupling from \(J\) into \(U^c\). This follows by Schur elimination in the deletion of \(o\), convergence in probability of the indicated finite entries and invertibility of the limiting finite matrix almost surely by the full diagonal monomial. The exterior solution at a fixed site outside \(U\) uses the corresponding row of \(-G^{(U)}(e+i0)L D_J^{-1}b_o\). These identities hold jointly over countably many sites.

- ⟨2⟩1. For \(x\ne o\) choose a shortest path from \(o\) to \(x\), taking \(U\) large enough for the entire path to be internal. The Cramer numerator at \(x\) has a coefficient of modulus one on the product of all nonpath diagonal variables and no path variables. Selecting those diagonal terms leaves just the path after removal of \(o\), with the last column replaced by the source. There are no chords and the source touches only the first remaining vertex. Expansion there gives the product of the successive bonds up to sign, with the empty minor one. Hence the numerator is nonzero almost surely. The root is one by definition.
- ⟨2⟩2. For each fixed exterior off a single nonroot site \(j\), outside a null set of these exteriors, all the \(u_x\) are ratios of affine polynomials of \(q_j\) with the same nonzero affine denominator. Indeed take \(U\) containing \(j\) in the preceding identities. Every determinant or adjugate entry is affine in that variable. The denominator is not identically zero for almost every retained choice by Fubini. All statements here are modulo Lebesgue null sets in \(q_j\).

⟨1⟩2. The conditional measures at the root satisfy
\[
 \mathbb E_{q_o}m_s\longrightarrow p(Z)\quad\text{in }L^1(\mathbb P_*),
 \qquad
 \mathbb E[m_s|l(q)-l(\Theta)|]\longrightarrow0.                    \tag{9}
\]
In particular the exterior marginal of \(d\gamma_s=m_s\,d\mathbb P\) is bounded by \(W\,d\mathbb P_*\).

- ⟨2⟩1. By A1 the conditional root measure has density bounded by \(W\). For any fixed \(c>0\) its Poisson smoothing at \(e+ics\) equals
\((P_{\Im\zeta(e+ics)}*p)(\Re\zeta(e+ics))\), \(P_a(t)=a/[\pi(t^2+a^2)]\), by (6). This converges to \(p(Z)\) in probability and in \(L^1\) by the bound \(W\), Lemma 3 and uniform continuity of \(p\).
- ⟨2⟩2. In the variable \((t-e)/s\), the symmetric averaging kernel \(\mathbf1_{[-1,1]}/2\) is in the \(L^1\) closed span of the \(P_c\). Indeed the span closure contains \((1+x^2)^{-k}\) for \(k\ge1\) by taking differences in \(c^2\) at one of \((c^2+x^2)^{-1}\). The derivative of order \(j\) is bounded near one by \(j!(1/2+x^2)^{-1-j}\), giving \(L^1\) convergence by iterated integration of derivatives. For even continuous compactly supported \(h\), approximate \((1+x^2)h(x)\) uniformly as a continuous function of \((1+x^2)^{-1}\in[0,1]\) by polynomials, then divide by \(1+x^2\). Approximate the indicator by even continuous cutoffs in \(L^1\). Since integrals of these test kernels in the rescaled conditional density cost at most \(W\) times their \(L^1\) norms, the first assertion in (9) follows.
- ⟨2⟩3. Spectral calculus gives \(0\le M_s\le\Im G(e+is)\). When \(|\Re\zeta(e+is)-Z|\le d/2\), the conditional \(m_s\)-mass of \(|q_o-Z|>d\) is at most \(4\Im\zeta(e+is)/d^2\) by (6). It is always at most \(W\). Thus its mean tends to zero for fixed \(d>0\). On the complementary event use \(W\) times the supremum of \(|l(q)-l(\Theta)|\) over that root interval after conditional integration. Send \(s\downarrow0\) and then \(d\downarrow0\), using continuity in the root and bounded convergence. This proves (9).

⟨1⟩3. For the row \(a_x=\langle x|-u_x\langle o|\), put \(d_s(x)=a_x M_s a_x^*\). For fixed \(x\),
\[
 \frac{d_s(x)}{m_s}\to0 \quad\text{in }\gamma_s\text{-measure}.          \tag{10}
\]
A ratio at zero denominator is set to zero under this measure. For the root the claim is immediate. Otherwise the Schur row identity is \(G_{x\cdot}=w_xG_{o\cdot}+(0,G^{(o)}_{x\cdot})\). With all resolvents at \(e+is\), \(\Im G=s GG^*\) gives
\[
 D_s(x):=\Im G^{(o)}_{xx}\le2\Im G_{xx}+2|w_x|^2\Im G_{oo},\qquad
 d_s(x)\le 2D_s(x)+2|w_x-u_x|^2\Im G_{oo}.
\]
The first term \(D_s(x)\) is exterior measurable and tends to zero in probability by Lemma 3. For any \(a>0\), splitting the second inequality and using \(\mathbb E_{q_o}\Im G_{oo}\le\pi W\) yields
\[
 \gamma_s\{d_s(x)>a m_s\}
 \le\mathbb E_*\min(W,4D_s(x)/a)
       +\mathbb E_*\min(W,4\pi W |w_x-u_x|^2/a)\to0 .
\]
This bound uses convergence in probability of the deleted quantities only.

⟨1⟩4. No mass in any fixed diagonal is lost through an unobserved root. For \(t_s(x)=M_s(x,x)/m_s\), the inequality \(|\sqrt{t_s(x)}-|u_x||\le\sqrt{d_s(x)/m_s}\) on \(m_s>0\) follows from the reverse triangle inequality. Hence \(t_s(x)\to r_x\) in \(\gamma_s\)-measure since the exterior coordinates are tight under the bound in (9).

- ⟨2⟩1. Covariance and translation give
\[
 \mathbb E[M_s(x,x)\mathbf1_{M_s(x,x)>T m_s}]
       =\gamma_s\{t_s(-x)<1/T\}.
\]
Its upper limit is at most \(W\mathbb P_*\{r_{-x}\le2/T\}\), tending to zero by ⟨1⟩1. This includes the mass where the original root is zero. Integrating \(\min(t_s(x),T)\) against \(\gamma_s\), then using (9) with this bounded limiting exterior test and letting \(T\to\infty\), gives \(\int r_x\,d\nu=n\), since \(\mathbb E M_s(x,x)=\mathbb E m_s\to n\).
- ⟨2⟩2. On \(m_s>0\), expansion around the root and positive form Cauchy–Schwarz bound
\[
 |M_s(x,y)/m_s-u_x\bar u_y|
 \le |u_x|\sqrt{d_s(y)/m_s}+|u_y|\sqrt{d_s(x)/m_s}
             +\sqrt{d_s(x)d_s(y)}/m_s .
\]
This tends to zero in \(\gamma_s\)-measure. Clip the ratio to a disk of radius \(T\); the resulting bounded difference from the clipped target tends to zero in \(L^1(\gamma_s)\). The original clipping error and the \(m_s=0\) contribution vanish in the iterated limit by \(|M_s(x,y)|\le(M_s(x,x)+M_s(y,y))/2\) and ⟨2⟩1 (use convexity of the positive part above \(T\)). For the clipped limiting exterior test use (9) to replace \(l(q)\) and the root density. Finally \(|u_x\bar u_y|\le(r_x+r_y)/2\) is \(\nu\)-integrable, so removal of this clipping gives (8).

⟨1⟩5. Formula (8) gives the claimed functional on finite supports, normalized at every site and bounded by \(m_A\) by Cauchy–Schwarz. For a nonzero finite vector \(a\), translate a nonzero coordinate to \(o\) by a magnetic translation, which preserves the averaged spectral ratio. Choose \(U\) containing the resulting support. Multiplying \(a^*u\) of the translated packet by \(\det D_J\) gives a polynomial with full diagonal monomial coefficient \(\bar a_o\ne0\), since each other term uses the adjugate. Thus the limiting squared pairing has strictly positive integral. Spectral decomposition of positive probes proves strict positivity.

⟨1⟩6. To compare two energies, keep the four neighbours in the deletion of \(o\) and vary their common mean \(v\) with differences and remaining exterior fixed. At energy \(e\) the retuned value has the form \(e+b_o^*(vI+D_e)^{-1}b_o\), with \(D_e\) Hermitian and independent of \(v\), by Lemma 3 for the deletion of root and neighbours followed by the finite Schur formula. The determinant has leading coefficient one, so this is valid almost surely. For distinct energies the two rational functions have distinct limits as \(v\to+\infty\). They coincide at most finitely often off the poles. The independent Gaussian law of \(v\) gives coincidence probability zero. The two graph measures are therefore mutually singular by their absolute continuity on the same exterior. QED by ⟨1⟩1–6.

### Compression by a spectral window

**Lemma 5 (domination).** Write \(d\Gamma_e^{xy}=u_x\bar u_y\,d\nu\). For any sequence \(s\downarrow0\) and any measurable random \(0\le Q_s\le M_s\), not necessarily covariant, one can extract a subsequence and a measurable \(0\le h\le1\) such that for every \(x,y\) and bounded continuous cylinder test \(l\),
\[
 \mathbb E[Q_s(x,y)l(q)]\longrightarrow \int l(\Theta) h(\Theta)\,d\Gamma_e^{xy}.
                                                                    \tag{11}
\]
Countably many choices can be handled on one subsequence. If a countable sum of positive \(Q_s\)'s is at most \(M_s\), their labels \(h\) sum to at most one. For a pair of different energies satisfying the first clause of (1), every random contraction \(T_s\) satisfies
\[
 \mathbb E |(P_{I_i(s)}T_s P_{I_j(s)})(x,y)|=o(s)\qquad(i\ne j)          \tag{12}
\]
uniformly in the contraction, for each fixed pair of sites.

*Proof.* Use Lemma 4.

⟨1⟩1. Work with the matrix-valued measures \(\mathbb E[\mathbf1_{dq}Q_s]\). Compactify the countable product of real lines with endpoints at infinity in each coordinate. It is compact metrizable. The variations of entries on each event are bounded by half the sum of the two corresponding diagonal measures of \(M_s\) by positivity and partitions. All masses are at most \(W\). By extraction on a countable uniformly dense continuous family and representation of positive functionals by finite measures, all entries have simultaneous subsequential weak limits on this compactification. By (8) the dominating measures converge to \(\Gamma_e\) there, since continuous cylinder tests are uniformly dense by compactness. In particular no mass at the added endpoints is possible. Convergence extends to bounded continuous cylinder tests on the original space by cutoff in their finitely many coordinates, using the limiting diagonal measures to bound the omitted tails. The same proof gives simultaneous extraction for countably many families.

⟨1⟩2. In each finite site block inequalities of positive measures pass to the limit by continuous nonnegative tests against a dense countable family of vectors. Radon–Nikodym derivatives with respect to \(\nu\) are therefore matrices between zero and \(uu^*\) on a common full set. A positive matrix below a rank-one matrix annihilates its orthogonal complement by Cauchy–Schwarz. Thus the density equals \(h uu^*\), with \(h\) consistently its \(oo\) entry on all blocks containing \(o\). Finite sum bounds pass the same way, hence so does the countable sum bound by monotonicity.

⟨1⟩3. The absolute entry in (12) divided by \(2s\) is at most \(\sqrt{M_{i,s}(x,x)M_{j,s}(y,y)}\) by Cauchy–Schwarz, where \(M_{i,s}\) uses the corresponding energy. Its measures are tight by the arithmetic mean bound. In any extracted limit, integration against each nonnegative continuous test is bounded by the geometric mean of the corresponding limiting diagonal integrals, by Cauchy–Schwarz. This bound extends to Borel sets by regularity (approximate indicators in the sum of the three finite measures). The limit is thus absolutely continuous with respect to both diagonal measures, which are mutually singular by Lemma 4. Every such limit is zero. A sequence violating uniformity would contradict this extraction. QED by ⟨1⟩1–3.


## 4. Invariant labels and tilted compressions

**Lemma 6 (rerooting).** Under the first clause of (1),
\[
 (S_x)_*(r_x\nu)=\nu,\qquad r_{x+y}=r_x(r_y\circ S_x)
       \quad\nu\text{-almost surely}.                              \tag{13}
\]
Let \(H\) be the whole lattice or the kernel in \(\mathbb Z^2\) of a primitive integer linear form, hence an infinite cyclic line in the latter case. Then \(\sum_{x\in H}r_x\) is either finite almost surely or infinite almost surely. In the infinite case every bounded measurable label invariant modulo \(\nu\) under \(S_x,\ x\in H\), is constant modulo \(\nu\). Under (L) the infinite case holds for the whole lattice.

*Proof.* Use Lemmas 3–4.

⟨1⟩1. Stationarity gives \(\mathbb E[M_s(x,x)l(S_x q)]=\mathbb E[m_s l(q)]\). Pass to (8). Cylinder tests determine finite measures, giving the first equality of (13). Since \(r_x>0\) each shift preserves the measure class. Push forward twice by this equality and use uniqueness of densities to obtain the second. Intersect all countably many full sets, including their translates. In particular \((S_x)_*\nu=r_{-x}\nu\).

⟨1⟩2. The summability event for \(H\) is measurable in the exterior. Vary one nonroot coordinate as in Lemma 4 ⟨1⟩1. If summability holds at two distinct regular values, then the family of affine numerators on \(H\) is square summable at both values, hence at all values by linear interpolation. Otherwise it holds only on a null set. Equivalence of the exterior marginal to product measure and the finite-replacement argument of Lemma 1 give the dichotomy. Lemma 3 proves the last assertion of the statement.

⟨1⟩3. Suppose \(\sum_H r_x=\infty\). Use boxes \(D_L=[-L,L]^d\cap\mathbb Z^d\) in the group coordinates of \(H\) (\(d=1\) or \(2\)), and normalize \(\nu\) to a probability \(\nu^\circ\). For \(F\ge0\) define
\[
 A_LF=\frac{\sum_{x\in D_L}r_x\,F\circ S_x}{\sum_{x\in D_L}r_x}.
\]
Then \(\int A_LF\,d\nu^\circ\le 2^d\int F\,d\nu^\circ\). Indeed, after (13) in each term, the multiplier of \(F\) in the integral is
\[
 \sum_{z\in D_L}\frac{r_z}{\sum_{y\in z+D_L}r_y}.
\]
Here \(z=-x\), using the cocycle to transform the denominator. Partition each coordinate interval into \([-L,0]\) and \([1,L]\). For \(z\) in one product piece the denominator contains that piece's entire mass. Each piece thus contributes at most one.

⟨1⟩4. It suffices to treat the indicator \(F\) of an invariant event by taking rational level sets of real and imaginary parts. Fix a nonroot coordinate \(j\).

- ⟨2⟩1. Choose cylinder functions \(0\le g_k\le1\) approximating \(F\) in \(L^1(\nu^\circ)\) within \(2^{-k}\), by the monotone class theorem for the cylinder algebra. In the numerator of \(A_Lg_k\) drop every shift for which the translated test uses \(o\) or \(j\). There are finitely many for fixed \(k\). The dropped relative weight has integral tending to zero by the divergent denominator and dominated convergence. Choose \(L=L_k\) so this cost is at most \(2^{-k}\).
- ⟨2⟩2. Since \(A_L F=F\), the resulting functions differ from \(F\) by at most \((1+2^d)2^{-k}\) in \(L^1\), hence converge almost surely by summability. After substituting the retuned root, fix almost every exterior except \(t=q_j\), using equivalence and Fubini. The retained cylinder values are independent of \(t\), precisely because the retuned root too was excluded. By Lemma 4 ⟨1⟩1 the common squared denominator cancels from each weighted average. It becomes a ratio \(P_k(t)/Q_k(t)\) of real polynomials of degree at most two with \(0\le P_k\le Q_k\) and \(Q_k\) nonzero. The denominator includes the contribution of the root weight one before cancellation.
- ⟨2⟩3. Normalize both polynomials by the supremum of \(Q_k\) on \([-1,1]\). The resulting pairs belong to a compact ball in the finite-dimensional supremum norm. On a convergent subsequence the denominator limit \(Q\) has norm one. Outside its finite zero set the limit is \(P/Q\). Since the limit is an indicator almost everywhere, the polynomial \(P(P-Q)\) vanishes identically. Hence \(P=0\) or \(P=Q\). This proves constancy in \(t\) almost everywhere for almost every choice of the other exterior coordinates. No choice of subsequence across exteriors is integrated.

⟨1⟩5. The retuned indicator on the product exterior is unchanged almost surely by each one-coordinate resampling. As in Lemma 1 it is constant almost surely, and equivalence transfers this to \(\nu\). QED by ⟨1⟩1–4.

**Proposition 7 (compression).** Under (L) every covariant positive matrix of measures dominated by \(\Gamma_e\) is a constant multiple of \(\Gamma_e\). Moreover, let \(c\) be a deterministic finite-range covariant operator and \(D_k=\exp(i k\cdot X)\) the diagonal position phase. Write
\[
 \alpha_i(c)=n_i^{-1}\sum_z c(o,z)\Gamma_i^{zo}(\Omega),\qquad
 P_i=P_{I_i(s)},\qquad P_i^k=D_k^*P_iD_k ,
\]
where \(\Omega\) is the field space, \(\Gamma_i=\Gamma_{e_i}\) and \(n_i=\nu_i(1)\). Then
\[
 \big\|P_i^k\big(c-\mathbf1_{i=j}\alpha_i(c)1\big) P_j\big\|_2^2=o(s)
       \quad(s\downarrow0,\ k\to0),\qquad \|T\|_2^2=\tau(T^*T).         \tag{14}
\]
In the cross case this holds uniformly in all \(k\). If \(c=\sum_y T_y A T_y^*\), then \(\alpha_i(c)=f_i(A)\). There is no restriction on the ratio of \(|k|\) to \(s\).

*Proof.* Use A1 and Lemmas 4–6.

⟨1⟩1. The matrix \(\Gamma_e\) inherits covariance from (8), meaning that shifting fields and indices simultaneously gives magnetic conjugation. In a dominated covariant matrix the density is \(h uu^*\) by Lemma 5 ⟨1⟩2. The diagonal covariance relation gives \((S_x)_*(r_x h\nu)=h\nu\). By (13) this means \(h\circ S_{-x}=h\) modulo \(\nu\), so \(h\) is constant by Lemma 6. The deterministic lift of a matrix unit is a single shift times diagonal phases, with strong convergence of the partial sums by the square-summable vector tails. Its norm is one. Thus \(\|c\|\le m_A\) for the stated lift. Translating the finitely many contributions to \(\tau(cP_i)\) from the root row back to the original sites gives \(\mathbb E\operatorname{Tr}(A P_i)\), with magnetic phases cancelling. Apply (8) to obtain the equality of coefficients.

⟨1⟩2. For any covariant contraction \(T_s\) the matrix of operators
\[
 \begin{pmatrix}P_i^k&P_i^k T_sP_j\\ P_j T_s^*P_i^k&P_j\end{pmatrix}
\]
is positive by bounding the absolute cross term by twice the product of the projected vector norms. Divide by \(2s\) and take entry measures as in Lemma 5, which works on the doubled indices by diagonal domination. As \(k\to0\) the diagonal blocks converge to \(\Gamma_i,\Gamma_j\) since the fixed-entry phases tend to one. The off-diagonal limit \(B'\) is covariant, since twisting by position phases preserves covariance. For \(i=j\), testing equal vectors with relative phases \(1,-1,i,-i\) gives \(-\Gamma_i\le\Re B',\Im B'\le\Gamma_i\) in operator order on each event. Adding \(\Gamma_i\), halving and applying ⟨1⟩1 shows \(B'\) is a scalar multiple of \(\Gamma_i\). For \(i\ne j\) the absolute entries divided by \(2s\) tend to zero in mean by (12), also with arbitrary twist by the same diagonal bound.

⟨1⟩3. Take \(d=c-\mathbf1_{i=j}\alpha_i(c)1\), \(T_s=d/\|d\|\) when \(d\ne0\). By cyclicity the left side in (14) is \(\tau(d^*P_i^k d P_j)\). After division by \(2s\) only finitely many entries of the off-diagonal block measures are tested. Every extracted limit is zero by ⟨1⟩2, since \(\lim_s\tau(d^*P_i)/(2s)=0\) in the diagonal case by centering and cyclicity. This proves joint convergence by contradiction on sequences. The same holds for a norm-continuous lift \(c(k)\) tending to \(c\), by the bound \(\|(c(k)-c)P_j\|_2\le\|c(k)-c\|\sqrt{2sW}\). QED by ⟨1⟩1–3.

The next argument works before spatial Fourier transformation. It removes the need to approximate a discontinuous square cutoff by smooth masks, even for arbitrarily fast clocks.


## 5. A moving-line estimate for both clocks

For this section and §6 let \(\mathcal V=(V_\alpha)\) be a measurable countable family of random operators such that
\[
 \sum_\alpha V_\alpha^*V_\alpha\le P_{I(s)},\qquad
 \sum_\alpha V_\alpha V_\alpha^*\le P_{I(s)}.                         \tag{15}
\]
Require covariance of the family under translation of the field and magnetic conjugation, allowing permutations of the labels. Only the sums are used. Positive sums are taken strongly, justified by the increasing bounded quadratic forms. Both bounds also hold for the adjoint family. In particular every \(V_\alpha=P_{I(s)}V_\alpha P_{I(s)}\) by testing the complementary subspace. Examples are \(V=g(K)\) for any \(|g|\le\mathbf1_{I(s)}\), and the family \(\sqrt{\psi(t)}P_{\{t\}}\) at sample atoms for \(0\le\psi\le\mathbf1_{I(s)}\). These satisfy (15) by functional calculus and orthogonality. Denote by
\[
 \pi_{\mathcal V}(x)=\mathbb E\sum_\alpha|V_\alpha(x,o)|^2
\]
the site masses, of sum at most \(N(I(s))\le2sW\).

**Theorem 8 (uniform sharp shells).** Under (L) at \(e\), for each fixed primitive nonzero integer linear form \(p_1\) on the lattice,
\[
 \sup_{\mathcal V}\sup_{j\in\mathbb Z}
       \sum_{p_1(x)=j}\pi_{\mathcal V}(x)=o(s).
                                                                    \tag{16}
\]
In particular, for every fixed integer \(k\ge1\),
\[
 \sup_{\mathcal V}\sup_{R\ge0}
       \sum_{R-k<|x|\le R+k}\pi_{\mathcal V}(x)=o(s).                  \tag{17}
\]
No pure point hypothesis or regularity of the scaled radial distribution enters these assertions.

*Proof.* Use Lemmas 5–6. Allow an arbitrary sequence \(s\downarrow0\), families \(\mathcal V_s\) and moving line indices \(j_s\).

⟨1⟩1. With \(D_m\) in this proof only denoting multiplication by \(\mathbf1_{\{p_1(x)=m\}}\), form the positive pullbacks
\[
 Q_s^{(l)}=\frac1{2s}\sum_\alpha V_\alpha^* D_{j_s+l} V_\alpha ,
       \qquad l\in\mathbb Z .
\]
They sum to at most \(M_s\) by (15) and nonnegative summation. Lemma 5 gives simultaneous limits (11) on a subsequence, with \(h_l\ge0\), \(\sum_l h_l\le1\). Translation gives the exact comparison
\[
 \mathbb E[ Q_s^{(l)}(y,y)\,g(S_yq)]
        =\mathbb E[ Q_s^{(l-p_1(y))}(o,o)\,g(q)] .
\]
Indeed \(T_y^*D_mT_y=D_{m-p_1(y)}\) and the permutations in the sum do not matter. Passing to the limit on bounded continuous cylinder tests and using (13) gives
\[
 h_l\circ S_{-y}=h_{l-p_1(y)},\qquad
 h_0\circ S_y=h_{p_1(y)}                                           \tag{18}
\]
on a common full set. In particular \(h_0\) is invariant along \(H=\ker p_1\). The moving index has disappeared from (18).

⟨1⟩2. If \(\sum_{y\in H} r_y=\infty\) almost surely, \(h_0\) is constant by Lemma 6. Every integer is in the image of \(p_1\), so by (18) all \(h_l\) have that constant value. Their sum is bounded by one, hence the value is zero.

⟨1⟩3. Otherwise Lemma 6 gives \(\sum_{y\in H} r_y<\infty\) almost surely. Put \(v_l=\sum_{p_1(y)=l}r_y\). Every \(v_l\) is positive and finite by the cocycle, shift equivalence and countability. In fact \(v_0\circ S_y=v_{p_1(y)}/r_y\). For \(F=h_0/v_0\), (18) yields
\[
 \sum_{y\in\mathbb Z^2}F(S_y\Theta)
       =\sum_l h_l(\Theta)\sum_{p_1(y)=l}\frac{r_y(\Theta)}{v_l(\Theta)}
       =\sum_l h_l(\Theta)\le1 .
\]
Integration by Tonelli gives \(\int F\sum_y r_{-y}\,d\nu\le n\) by (13). The sum diverges almost surely under (L), so \(F=0\) and \(h_0=0\).

⟨1⟩4. Along the extracted subsequence the mass of the chosen line divided by \(2s\) tends to \(\int h_0\,d\nu=0\) by (11). A sequence witnessing failure of (16) would contradict this. In (17) at least one absolute coordinate is in \((R-k,R+k]\). For each coordinate there are at most \(4k+2\) possible signed values. Sum (16) for the two coordinate directions with these factors. QED by ⟨1⟩1–3.

**Scope of the improvement.** The line itself may drift to infinity arbitrarily quickly. Its pullback for \(V=e^{-iuK}P_{I(s)}\) is \(V^*D_m V\), which need not be diagonal in energy. Applying the estimate only to pinched eigenvectors would give no such conclusion at individual times.

## 6. Sharp factorisation and arbitrary selections

For a fixed family as in (15) write
\[
 C_R(\mathcal V;B,A)
     =\sum_{|x|>R}\mathbb E\sum_\alpha\operatorname{Tr}(B_x V_\alpha A V_\alpha^*).
\]
We use the following elementary estimates also for spectral complements. For a matrix unit, the translate sum \(\sum_{x\in U}B_x\) on any site set \(U\) is a partial shift with phases and is a contraction. Finite exhaustions converge strongly by the vector tails, so the sum for any \(B\) has norm at most \(m_B\). For \(B\ge0\) the sum is positive. For probes supported on \(B_d\), replacing the two occurrences of the family in the response by \(\mathcal V,\mathcal W\) with common labels gives the bound
\[
 m_A m_B
 \left(\sum_{|x|>R-2d}\pi_{\mathcal V}(x)\right)^{1/2}
 \left(\sum_{|x|>R-2d}\pi_{\mathcal W}(x)\right)^{1/2} .                \tag{19}
\]
Indeed for \(A=|i\rangle\langle j|\), \(B=|l\rangle\langle m|\), the entries in the trace have moduli \(|V_\alpha(x+m,i)|\) and \(|W_\alpha(x+l,j)|\). Apply Cauchy–Schwarz over sites, labels and field, translating each column origin to \(o\) by covariance. The two displacements differ from \(x\) by at most \(2d\). Sum the absolute coefficients. This proves absolute convergence also before taking sample expectation, almost surely, and works with any extra weights bounded by one in modulus. The same proof on a shell enlarges both edges by \(2d\).

**Theorem 9 (uniform replacement).** Under (L), for any fixed \(A,B\),
\[
 \sup_{\mathcal V,R\ge0}
 |C_R(\mathcal V;B,A)-f_e(A)f_e(B)C_R(\mathcal V;P_o,P_o)|=o(s)        \tag{20}
\]
for the families (15). In addition the mixed-interval bound in (4) for \(i\ne j\) holds for **any** two covariant families on common labels satisfying (15) at the respective energies. The mixed sum uses \(V_\alpha A W_\alpha^*\). Equation (4) follows with exactly the same spectral hypothesis for both clocks.

*Proof.* Use Lemmas 4–6 and Theorem 8.

⟨1⟩1. For a positive \(B\) with \(m_B\le1\) form
\[
 B^{>R}=\sum_{|x|>R}B_x,\qquad
 Q_s=\frac1{2s}\sum_\alpha V_\alpha^* B^{>R} V_\alpha .
\]
This gives \(0\le Q_s\le M_s\) and
\(\mathbb E\operatorname{Tr}(A Q_s)=C_R(\mathcal V;B,A)/(2s)\) by the convergence just proved. The detector depends on the origin, so this is not a covariant operator identity.

- ⟨2⟩1. Along arbitrary choices of \(s,R,\mathcal V\) with \(s\downarrow0\), extract the limit (11) with label \(h\). For fixed \(y\),
\[
 \left|\mathbb E[Q_s(y,y)l(S_yq)-Q_s(o,o)l(q)]\right|
 \le\frac{\|l\|_\infty m_B}{2s}
   \sum_{R-|y|-d<|x|\le R+|y|+d}\pi_{\mathcal V}(x).
\]
Translate by \(-y\). The two detector sums now differ only where the indicators \(\mathbf1_{|x+y|>R}\) and \(\mathbf1_{|x|>R}\) differ. On this shell use the matrix-unit proof of (19) with the other probe \(P_o\), requiring only the enlargement \(d\). The bound vanishes by (17), also at bounded \(R\).
- ⟨2⟩2. It follows that \((S_y)_*(r_yh\nu)=h\nu\), so \(h\) is constant by (13) and Lemma 6. Consequently along this subsequence
\[
 \frac{ C_R(\mathcal V;B,A)-f_e(A) C_R(\mathcal V;B,P_o)}{2s}
     \longrightarrow0
\]
by (8) and (11). The subsequence principle proves uniformity. Scaling and decomposing the Hermitian real and imaginary parts into positive and negative spectral parts proves the same for fixed arbitrary \(B\).

⟨1⟩2. The exact reversal is
\[
 C_R(\mathcal V;B,A)=C_R(\mathcal V^*;A,B).
\]
Cycle the finite-rank trace and translate by \(-x\) in expectation. The probes become \(A_{-x},B\) and the reversed operator family is the adjoint family, with phases cancelling. Relabel \(-x\) as \(x\) by symmetry of the square and use (19). Both bounds in (15) ensure that ⟨1⟩1 applies to the reversed family. Centering the second probe in this way proves (20). This identity changes \(u\) to \(-u\) for the time propagator and makes no sample reciprocity assumption.

⟨1⟩3. For the mixed intervals set \(Z=\sum_\alpha W_\alpha^* B^{>R}V_\alpha\). In the direct sum indexed by the labels, the two column maps \(\xi\mapsto(V_\alpha\xi)_\alpha\), \(\xi\mapsto(W_\alpha\xi)_\alpha\) are contractions by (15). Thus \(Z=P_{I_j(s)} Z P_{I_i(s)}\) and \(\|Z\|\le m_B\), with measurable entries by absolutely convergent scalar pairings. By (12), \(\mathbb E\operatorname{Tr}(A Z)=o(s)\) uniformly over all choices. Only the first clause of (1) at both energies was needed here.

⟨1⟩4. To get (4) in the same interval for \(g,h\), use polarization of the response, linear in the first filter and conjugate linear in the second. For \(\omega\in\{1,i,-1,-i\}\), multiply the quadratic response for \((g+\omega h)/2\) by \(\omega\) and sum. The two pure terms and the opposite cross term cancel, while the required cross term has coefficient one. This holds also for the site expression, and the four filters meet (15). For the plateau decompose any \(\psi\) into the positive and negative parts of its real and imaginary components and apply (20) to the corresponding atom families. The complex energy errors are finite measures by (19) applied to the full family. The supremum over Borel \(|\psi|\le1\) on the interval is their total variation by the polar decomposition of a finite complex measure. QED by ⟨1⟩1–3.


**Corollary 10 (what can be selected at the other end).** Under (L), sample \(q,\alpha,x\) with mass \(d\mathbb P(q)\,\mathbf1_{|x|>R}|V_\alpha(x,o)|^2\), using counting measure for the last two variables. Call this measure \(\mathfrak m\), of mass at most \(2sW\). Use the two rooted marks
\[
 Z_{\rm in}=\left(q,\left(\overline{V_\alpha(x,y)/V_\alpha(x,o)}\right)_y\right),
 \quad
 Z_{\rm out}=\left(S_x q,\left((T_x^*V_\alpha)(y,o)/V_\alpha(x,o)\right)_y\right).
\]
Zero denominators are null. For an atom family these are the two configurations and the complex eigenvector ratios in the corresponding magnetic frames. Let \(\bar l=\int l(\Theta,u)\,d\nu/n\) for any bounded continuous cylinder function \(l\) of such marks. Then
\[
 \int (l(Z_{\rm in})-\bar l)\,H_{\alpha,x}(q)\,d\mathfrak m=o(s)        \tag{21}
\]
uniformly over \(R,\mathcal V\) and all measurable \(|H_{\alpha,x}|\le1\) covariantly attached to the output site and label. Precisely, after translating the field by \(S_y\) and the site to \(x-y\), the relabelled weight must be the same. In the atomic case this allows any function of \(S_xq,t,T_x^*P_{\{t\}}T_x\), even changing with \(s,R\). Supplying the displacement separately would change the assertion. For any sequence with \(\liminf\mathfrak m(1)/s>0\), after normalization the two marks converge jointly on any fixed finite list of coordinates to independent copies with law \((\Theta,u)_*(\nu/n)\).

*Proof.* Use Lemmas 4–6 and Theorems 8–9.

⟨1⟩1. By decomposition take \(0\le H\le1\). Use in the proof of Theorem 9 the label-dependent diagonal detector with entry \(\mathbf1_{|x|>R}H_{\alpha,x}(q)\) in place of \(B^{>R}\) for each \(\alpha\). This gives \(0\le Q_s\le M_s\), and the root measure \(Q_s(o,o)d\mathbb P\) is the field marginal of \(H\,d\mathfrak m/(2s)\). Translation leaves all weights attached to the same output under relabelling. The only change is the square indicator. The comparison in ⟨1⟩1 of Theorem 9 with \(d=0,m_B=1\) therefore holds. By (17), (11) and Lemma 6, every sequence admits a subsequence on which this marginal converges on bounded continuous cylinder tests to a constant multiple of \(\nu\).

- ⟨2⟩1. The conclusion extends to bounded measurable exterior tests because the exterior marginals are bounded by \(W\,d\mathbb P_*\) for every \(s\) and likewise in the limit. Approximate a bounded exterior test in product \(L^1\) by continuous cylinder functions, using first the cylinder algebra and then regularity in finite dimensions.
- ⟨2⟩2. In \(d\mathfrak m/(2s)\) the field \(q\) can be replaced in finite coordinates by \(\Theta\) with difference tending to zero in measure by (9) and its proof. For the input ratio at \(y\), the sum over \(\alpha,x\) at fixed field of its squared error from \(u_y\) with these weights is bounded by \(d_s(y)\) of (10). Indeed drop the square restriction and use \(\sum V_\alpha^*V_\alpha\le P_{I(s)}\) on the vector \(\delta_y-\bar u_y\delta_o\), omitting zero-weight terms. For error exceeding \(a>0\) the scaled mass is at most \(\gamma_s\{d_s(y)>b' m_s\}+W b'/a^2\) for any \(b'>0\). Use (10) and then let \(b'\downarrow0\).
- ⟨2⟩3. The finitely many target coordinates are tight by exterior domination. Restrict them to a compact box, apply uniform continuity on the box enlarged by one and ⟨2⟩2, then let the box grow. Replacing \(l(Z_{\rm in})\) by \(l(\Theta,u)\) thus costs \(o(s)\) even in integrated absolute value before weighting by \(H\). The latter is a bounded exterior test, so the centered integral tends to zero after division by \(2s\) by ⟨2⟩1 on the extracted subsequence. This proves uniform (21) by contradiction on sequences.

⟨1⟩2. Reverse the family and translate by \(-x\) as in Theorem 9. In the new frame the input ratio is the output ratio above. Indeed \(V_\alpha\) becomes \(T_x^* V_\alpha T_x\), the reversed operator is its adjoint and \(T_x\delta_{-x}\) is a phase times \(\delta_o\). This phase cancels from the ratio. The weight modulus and radius are unchanged. Thus the output mark can likewise be replaced in fixed continuous cylinder tests by the limiting mark evaluated on the rerooted exterior, in integrated absolute error \(o(s)\). This replacement is an allowed output weight in (21). Use (21) with this weight and its reversed marginal version with weight one to obtain the product limit for every pair of fixed cylinder tests after normalization by \(\mathfrak m(1)\). The marginals are tight by the preceding approximation and the lower bound on \(\mathfrak m(1)/s\). On compact boxes approximate a continuous test by sums of products by piecewise multilinear interpolation on a grid, extending by clamping coordinates to the box to keep the supremum bound. Then enlarge the boxes. This proves the claimed finite-coordinate convergence. QED by ⟨1⟩1–2.


## 7. A single tightness input for the whole channel

**Lemma 11 (unconditional transfer from scalar escape).** For every Borel \(I\), \(|g|\le\mathbf1_I\), integers \(m,h\ge1\),
\[
 S_{(2+h)m}(g)\le [\,1+(2+2/h)^2\,]D_m(I).                         \tag{22}
\]
In particular the coefficient at \(3m\) is \(17\).

*Proof.* This is a square truncation of the label operator in the strip argument of mw-short, REVIEW58 A18. Use A1.

⟨1⟩1. On the countable labels \((y,t)\) for atoms in \(I\), set \(Y_{x,(y,t)}=P_{\{t\}}(x,y)\). Then \(YY^*=P_I P_{\rm pp}\) by spectral orthogonality and strong summation. The product \(Y D Y^*\), with \(D\) multiplying the labels by \(g(t)\), is the atomic part of \(g(K)\). The matrices transform by magnetic translations on sites and site labels and permutations of the atoms, so the resulting site products are covariant. All entries are measurable by countable expansions.

⟨1⟩2. In each displacement coordinate truncate by
\[
 b(n)=\frac{1}{hm}\sum_{a=0}^{hm-1}\mathbf1_{[-m,(1+h)m-1]}(n+a).
\]
It is one through \(|n|=m\), zero from \((1+h)m\), and takes values in \([0,1]\). Its Fourier series has normalized \(L^1\) norm at most \(\sqrt{1+2/h}\) by Parseval and Cauchy–Schwarz on the two interval sums. Let \(Y'\) use the product of these multipliers in the two coordinates and \(Y''\) the sharp square cutoff at displacement \(m\).

- ⟨2⟩1. Fourier inversion realizes \(Y'\) as an integral of diagonal phase conjugations on the site and site-label coordinates. Thus \(\|Y'\|\le1+2/h\). The sharp multiplier likewise has finite Fourier norm at every fixed \(m\). Both discarded matrices have expected squared row norm at \(o\) at most \(S_m^{\rm p}(I)\) by the unit bound on the multiplier errors and Hermitian symmetry of the projections.
- ⟨2⟩2. Decompose
\[
 Y D Y^*=(Y-Y')D Y^*+Y'D(Y-Y'')^*+Y'D(Y'')^* .
\]
The last product vanishes beyond displacement \((2+h)m\). The first has expected squared root row norm at most \(S_m^{\rm p}(I)\) by contraction, and its expected squared root column norm is the same by stationarity and summation. The second has expected squared root column norm at most \((1+2/h)^2 S_m^{\rm p}(I)\) by applying the norm bound of \(Y'\).

⟨1⟩3. Minkowski on the random columns gives an exterior norm bound \((2+2/h)\sqrt{S_m^{\rm p}(I)}\). The continuous part adds at most \(\sqrt{\tau(P_I(1-P_{\rm pp}))}\) by spectral calculus. Apply Cauchy–Schwarz on these two terms. QED by ⟨1⟩1–2.

**Theorem 12 (common transfer and rank).** Under the inputs in §1, (5) holds with the uniformities and rank assertion there. If \(s_{i,R}(c)\) in (5) is first computed using \(I_i(L\delta_R)\) instead of \(V_i\), the same conclusion holds in the sense of first \(\limsup_R\) of scaled absolute errors and then \(L\to\infty\).

*Proof.* Use Lemma 11, Theorem 9 and A1, A15. Fix probe supports in \(B_d\).

⟨1⟩1. Put \(m=\lfloor R/4\rfloor\) and \(d_R(L)=D_m(O_R(L))/\delta_R\). For all sufficiently large \(R\), \(m\ge R/5\) and \(O_R(L)\subset O_m(L/5^a)\). Indeed \((L/5^a)m^{-a}\le L R^{-a}\). Hence
\[
 \lim_{L\to\infty}\limsup_R d_R(L)=0
\]
by (2) and \(\delta_m/\delta_R\le5^a\). Choose a fixed \(L_*\) with \(d_R(L_*)\le2\) eventually. By additivity and the site bound
\[
 D_m(\mathbb R)\le C_*\delta_R,\qquad C_*=2+2bWL_* .                \tag{23}
\]
The continuous defect is bounded by the left side for every \(m\), so it is zero. Full mass follows, with the channel interpretation of A15. In the atomic-only variant use \(S_m^{\rm p}\) everywhere in this step and make no full-mass inference.

⟨1⟩2. At \(R-2d\ge3m\), every restriction of \(g\) has exterior column norm in mean square at most \(\sqrt{17 C_*\delta_R}\), meaning the square root of the mean squared column norm on that exterior. For the restriction to any subset of \(O_R(L)\) the bound improves to \(\sqrt{17d_R(L)\delta_R}\) by (22). Both bounds also hold for the family of projections at the plateau, directly from \(S_m^{\rm p}\). For the atomic-only variant these last bounds use only the variant of (23).

- ⟨2⟩1. To omit \(O_R(L)\) from both sides of any full or sector response, telescope one side at a time and use (19). At the plateau use the same labels, extending a removed atom by zero. The cost divided by \(\delta_R\) is bounded by
\[
                 34\,m_A m_B\sqrt{C_*d_R(L)}.                      \tag{24}
\]
The fixed \(C_*\) in this estimate is independent of the growing multiplier \(L\). Bounding the retained norm only by the square root of the window mass would introduce an uncontrolled \(\sqrt L\) factor.
- ⟨2⟩2. For each fixed \(L\), the \(b\) windows eventually lie inside their respective sectors. On the retained spectrum expand the time response into its \(b^2\) pairs of windows. The cross terms cost \(o(L\delta_R)\) each by (4) and the diagonal replacements have the same error. At the plateau there are only the \(b\) diagonal terms by construction. Thus the scaled error of the retained formula tends to zero at fixed \(L\), uniformly in the chosen filter.

⟨1⟩3. Return from the window site weights to the sector site weights by (24) with the site probes and \(|f_i(A)|\le m_A\). The limsup of the scaled absolute error is at most \(34(1+b)m_A m_B\sqrt{C_*}\limsup_R\sqrt{d_R(L)}\). Send \(L\to\infty\). This proves (5), the iterated variant and independence of the sector choice to the stated order, since two fixed choices contain the same smaller windows eventually. Nonnegativity is immediate and (23) and ⟨1⟩2 bound every scaled weight by \(17C_*\). Uniformity in \(g\) gives uniformity in \(u\) and the same bounds after integration over arbitrary deterministic time laws, using absolute convergence from (19). No identification of a time mean with a joint large-radius limit is required.

⟨1⟩4. If the scaled weights have limits \(w'_i\), the limit on Hermitian probes is the Euclidean scalar product of the images under
\(A\mapsto(\sqrt{w'_i} f_i(A))_{i:w'_i>0}\). Its rank equals the dimension of that image, equivalently the dimension of the span of the indicated real functionals. Choose a basis of the image from the images of finitely many local probes. Their union of supports is finite and their Gram matrix has the stated rank, which is an upper bound for every probe list. In particular four independent functionals and four positive weights would give rank four. At \(u=s'R^2\) insert the corresponding scalar weights, and at the plateau insert its own scalar weights. No assumption relating their values was made. QED by ⟨1⟩1–3.


## 8. An equivalent test using only real energies on finite squares

Use \(Y_\eta=(1+iG_{oo}(e+i\eta))/(1-iG_{oo}(e+i\eta))\), and \(Y_\eta^N\) from the open restriction to \(B_N\). At \(\eta=0\) use the ordinary finite inverse at the prescribed real energy wherever defined. Let
\[
 b_0=\lambda^2/128=1/3200,\quad \beta=b_0/32=1/102400,\qquad
 \epsilon_{m,N}=\frac{1024}{b_0}\left(\frac{m+1}{N+1}\right)^\beta.
\]

**Lemma 13 (unconditional annulus estimate).** For every real \(e\), integers \(m\ge0,\ N\ge8(m+1)\), and \(\eta>0\), with arbitrary real core and exterior held fixed,
\[
 \left|\mathbb E_{B_N\setminus B_m}(Y_\eta-Y_\eta^N)\right|
              \le \epsilon_{m,N}.                                 \tag{25}
\]
The expectation integrates just the Gaussian variables in the annulus. This estimate concerns the analytic transform itself.

*Proof.*

⟨1⟩1. By the rank-one inverse formula \(Y_\eta=1+2i\mathcal G_{oo}\) for \(\mathcal G=(K-e-i\eta-iP_o)^{-1}\), also on the square. In the annulus move each \(q_x\) down by \(ia_x\), where \(a_x=b_0/(1+|x|)\), and put \(a_x=0\) elsewhere.

- ⟨2⟩1. All intermediate denominators and their adjoints have norm lower bound \(\eta\) on their domains by imaginary parts. Thus the closed denominators are injective with closed and dense range and inverse norm at most \(1/\eta\). All perturbations are bounded and the inverse is holomorphic locally by its geometric series. Integrate along rectangles one variable at a time. Gaussian decay makes the vertical sides vanish at fixed \(\eta\). Fubini applies since there are finitely many variables and finite absolute Gaussian costs.
- ⟨2⟩2. The absolute density cost is
\[
 \exp\left(\sum_x a_x^2/(2\lambda^2)\right)
 \le ((N+1)/(m+1))^{4b_0^2/\lambda^2}
 =((N+1)/(m+1))^\beta ,
\]
using \(8j\) sites at radius \(j\ge1\) and \(j/(j+1)^2\le\log(1+1/j)\).

⟨1⟩2. After shifting write \(D(x)=\eta+a_x+\mathbf1_{x=o}\), let \(G'\) be either shifted inverse and put
\[
 f(x)=\max\{1,(1+\min(|x|,N))/(m+2)\}^{\beta}.
\]
Then \(\|D^{1/2}f^{\pm1}G'f^{\mp1}D^{1/2}\|\le2\).

- ⟨2⟩1. Sandwich the denominator by \(D^{-1/2}\). The result is a self-adjoint operator minus \(iI\) since the diagonal is real before subtraction and the hopping is bounded at fixed \(\eta\). These bounded invertible diagonal multipliers preserve the diagonal domain. The inverse norm is at most one.
- ⟨2⟩2. A change of \(f\) across adjacent radii \(j,j+1\) requires \(a_x\ge b_0/(j+2)\) at both sites. Either weight ratio differs from one by at most \(2\beta/(j+1)\) since \(\exp t-1\le2t\) for \(0\le t\le1\). The normalized perturbation per edge is at most \(4\beta/b_0=1/8\), thus of operator norm at most \(1/2\) by row and column sums. The inverse bound follows by the geometric series. The weight is constant at the unshifted edges of the core and exterior.

⟨1⟩3. Let \(\chi\) multiply from square to plane by one through radius \(N/2\), zero from \(3N/4\) on and linear between, with extension by zero. The shifted denominators \(L_{\rm pl},L_{\rm sq}\) satisfy
\(\|L_{\rm pl}\chi-\chi L_{\rm sq}\|\le16/N\)
by cancellation of all diagonal terms, the slope \(4/N\), and four edges per row and column. The nonzero entries have both radii between \(N/3\) and \(N\) since \(N\ge8\). Inserting the two inverses gives \(\chi G'_{\rm sq}-G'_{\rm pl}\chi\), the difference at the root up to sign. By ⟨1⟩2 each incident row or column on this shell has norm at most
\[
 2\sqrt{(N+1)/b_0}\,(3(m+2)/(N+1))^\beta
\]
using opposite weight conjugations, \(D(o)\ge1\) and the shell lower bounds for \(f,D\). Including the factor two from \(Y_\eta\) and the density cost, the difference of the annular means is at most
\[
 \frac{128(N+1)}{N b_0}\,6^{2\beta}
              ((m+1)/(N+1))^\beta \le\epsilon_{m,N}.
\]
QED by ⟨1⟩1–2 and the cutoff calculation.

**Theorem 14 (finite test).** Sample \(q,q'\) with the same variables on \(B_m\) and independent Gaussian exteriors given this common core. Define
\[
 d_{m,N}(e)=\tfrac12\mathbb E|Y_0^N(q)-Y_0^N(q')|^2,\qquad
 l_m(e)=\inf_{\operatorname{supp}v\subset B_m,\ v_o=1}\|(K-e)v\|^2 .
\]
The latter norm includes all bonds leaving \(B_m\), hence uses only the adjacent layer in addition to the square. For \(N_m=8(m+1)^2\), or any \(N_m/(m+1)\to\infty\), (L) at \(e\) is equivalent to
\[
             d_{m,N_m}(e)+\mathbb E\frac{l_m(e)}{1+l_m(e)}
                  \longrightarrow0 .                              \tag{26}
\]
Unconditionally there are decreasing \(d_m(e)\in[0,1]\) with \(|d_{m,N}-d_m|\le2\epsilon_{m,N}\) in the range of (25). The two terms in (26) have limits, at most one of which can be positive.

*Proof.* Use Lemmas 1 and 13.

⟨1⟩1. Let \(\mathcal F_m\) be the field sigma algebra on \(B_m\). The Cayley transforms are bounded by one by positivity of the resolvent imaginary part. For fixed \(N\) the finite determinant is nonzero almost surely at \(e\) by the full diagonal monomial. Thus \(Y_\eta^N\to Y_0^N\) in \(L^2\), with \(|Y_0^N|=1\). For fixed \(m\), (25) shows that \(\mathbb E[Y_\eta\mid\mathcal F_m]\) is Cauchy in \(L^2\) as \(\eta\downarrow0\), by approximation at arbitrarily large fixed \(N\). Its limit \(b_m\) satisfies \(\|b_m-\mathbb E[Y_0^N\mid\mathcal F_m]\|_2\le\epsilon_{m,N}\), where the norm here is in probability space.

⟨1⟩2. By the tower property the successive increments of \(b_m\) are orthogonal with sum of squared norms bounded by one. Hence \(b_m\to b_\infty\) in \(L^2\), with \(|b_\infty|\le1\) almost surely. Testing against the dense union of finite-coordinate \(L^2\) spaces gives \(Y_\eta\rightharpoonup b_\infty\) weakly in \(L^2\). Conditional independence gives \(d_{m,N}=1-\|\mathbb E[Y_0^N\mid\mathcal F_m]\|_2^2\). The assertion about \(d_m=1-\|b_m\|_2^2\) follows by the difference of squares. The first limit in (26) is \(1-\|b_\infty\|_2^2\).

⟨1⟩3. Finite real convergence in probability of \(G_{oo}\) gives a unimodular limit for the bounded Cayley transforms in \(L^2\), so this difference vanishes. Conversely if it vanishes the weak limit has norm one and the transforms converge strongly by expanding the norm of the difference. The limit has modulus one almost surely. The value \(-1\) has zero probability because \(\Pr\{|G_{oo}|>a\}\le2W/a\) by (6) and integration at the root, while \(|Y_\eta+1|\ge2/(1+a)\) on the complement. First pass to the probability limit using the smaller threshold \(1/(1+a)\), then increase \(a\). Thus \((Y_\eta-1)/(i(Y_\eta+1))\) converges in probability to a finite real variable.

⟨1⟩4. The measurable infima \(l_m\) decrease, by inclusion and approximation using rational real and imaginary parts. Their limit is positive exactly when \(\delta_o\in\operatorname{Ran}(K-e)\).

- ⟨2⟩1. If \((K-e)b'=\delta_o\), then \(1\le\|b'\|\|(K-e)v\|\) on every trial vector by self-adjointness.
- ⟨2⟩2. If the limit is \(c>0\), then \(|v_o|\le c^{-1/2}\|(K-e)v\|\) on all finite vectors by scaling. The functional \((K-e)v\mapsto v_o\) is well defined and bounded there. Extend to its closure by continuity and by zero on the orthogonal complement. Riesz representation yields \(\langle b',(K-e)v\rangle=v_o\), using the inner product linear in the second variable. Finite vectors form a core, so this holds on the full domain. Self-adjointness gives \((K-e)b'=\delta_o\).

⟨1⟩5. By Lemma 1 and bounded convergence the second limit in (26) is zero exactly for the second clause of (1). If it is positive the inverse-square moment is finite almost surely by the zero-one assertion. This implies absolute inverse-first-moment integrability by Cauchy–Schwarz, so the first limit is zero. QED by ⟨1⟩1–4.


## 9. Further results at a prescribed energy

These results are independent of the transfer proof. They separate a diffuse column from a summable one without assuming a real boundary value, and give a restriction on a positive sector weight at an individual clock. Neither uses a time average.

For fixed real \(e\) put \(I(s)=[e-s,e+s]\), \(D=K^{(o)}-e\) on the exterior, and
\[
 \xi(J)=\langle b_o,\mathbf1_J(D)b_o\rangle,\qquad
 \rho=1+\int |x|^{-2}\,d\xi(x),\qquad X_p(e)=\int |t-e|^{-p}d\mu_o(t).
\]
Here \(\rho\) is local to this section. On \(\rho<\infty\) put \(u=(1,D^{-1}b_o)\), \(Z=e+b_o^*D^{-1}b_o\), so \(\|u\|^2=\rho\).

**Theorem 15 (sharp return dichotomy, unconditional).** At every deterministic \(e\),
\[
 \lim_{s\downarrow0}\frac{\mathbb E[\mu_o(I(s))^2]}{2s}
        =\mathbb E_*\left[\mathbf1_{\{\rho<\infty\}}\frac{p(Z)}{\rho}\right].
                                                                    \tag{27}
\]
The right side is zero exactly when the second clause of (1) holds. In this case even without the first clause, \(\sup_x\pi_\mathcal V(x)=o(s)\) uniformly over (15). In the other case, writing \(U_s=P_{I(s)}\) and \(\psi=u/\sqrt\rho\),
\[
 \begin{split}
 \lim_{s\downarrow0}\frac{\mathbb E|U_s(x,o)|^2}{2s}
     &=\mathbb E_*\!\left[p(Z)|\psi_x|^2\right],\\
 \lim_{s\downarrow0}\frac{\|U_s c U_s\|_2^2}{2s}
     &=\mathbb E_*\!\left[p(Z)|\langle\psi,c\psi\rangle|^2\right]           \tag{28}
 \end{split}
\]
for every deterministic bounded covariant \(c\). The first convergence in (28) holds in \(\ell^1\) over \(x\). In particular (27) concerns the square of the *whole* window's site mass, without first discarding unequal-energy terms.

*Proof.* Use Lemma 1, (6), A1 and elementary spectral calculus.

⟨1⟩1. Almost surely \(D\) has zero kernel. Indeed the Schur formula in any deletion at any remaining site gives mean diagonal imaginary resolvent at most \(\pi W\) by integrating the scalar Poisson denominator. Multiplying by the height and sending it to zero excludes expected singleton mass, then intersect over the sites. If \(\rho<\infty\), \(D^{-1}b_o\) exists by spectral calculus and \(u/(q_o-Z)\) solves the full root equation for \(q_o\ne Z\). Conversely any solution of the full root equation has nonzero root coordinate (else its exterior belongs to the kernel of \(D\) and the vector is zero). Its exterior divided by that coordinate solves \(Dw=b_o\). Thus \(\rho<\infty\) and \(X_2(e)<\infty\) coincide almost surely. By Lemma 1 the two alternatives have probabilities zero and one in one order or the other.

⟨1⟩2. On \(\rho=\infty\), uniformly in \(q_o\),
\[
 \mu_o(I(s))\le2s\Im G_{oo}(e+is)
 \le 2\bigg(1+\int \frac{d\xi(x)}{x^2+s^2}\bigg)^{-1}\longrightarrow0
\]
by (6). Since \(\mathbb E_{q_o}\mu_o(I(s))\le2sW\), dominated convergence proves the zero limit. Moreover pointwise
\[
 \sum_\alpha |V_\alpha(x,o)|^2
       \le U_s(x,x) U_s(o,o)
\]
by testing \(V_\alpha\delta_o\) against \(U_s\delta_x\) and using (15). Cauchy–Schwarz and stationarity bound its expectation by \(\mathbb E\mu_o(I(s))^2\), as claimed.

⟨1⟩3. Fix a regular exterior, meaning \(\rho<\infty\) and \(\ker D=0\). Denote by \(K(t,s)\) the full operator at root \(q_o=Z+st\), and \(P(t,s)=\mathbf1_{I(s)}(K(t,s))\). We claim
\[
 P(t,s)\longrightarrow \mathbf1_{|t|<\rho}\,|\psi\rangle\langle\psi|
                  \quad\text{strongly for every }|t|\ne\rho .            \tag{29}
\]

- ⟨2⟩1. The kernel of \(K(0,0)-e\) is spanned by \(u\), by the exterior equation and injectivity. On its orthogonal complement the projection tends strongly to zero, since
\(\|P(t,s)(K(0,0)-e)v\|\le s(1+|t|)\|v\|\)
on the common domain and the range is dense in that complement.
- ⟨2⟩2. Fix \(T\ge1\) with \(|t|\le T\), put \(C=2(T+1)\), \(b_< =\mathbf1_{[-Cs,Cs]}(D)b_o\), \(b_>=b_o-b_<\), \(\xi_s=\|b_<\|^2\). Then \(\xi_s=o(s^2)\) by inverse-square integrability and
\(\left|\int_{|x|\le Cs}x^{-1}d\xi\right|\le Cs\int_{|x|\le Cs}x^{-2}d\xi=o(s)\).
For \(|d|\le(T+1)s\) write
\[
 F_s(d)=d+\int_{|x|>Cs}\frac{d\xi(x)}{x-d}-\int x^{-1}d\xi(x).
\]
It has \(F_s(0)=o(s)\) and \(1\le F_s'(d)\le4\rho\). The derivative tends to \(\rho\) uniformly on this domain by dominated convergence of the supremum of the integrand error, bounded by \(5/x^2\). Thus for all small \(s\) there is a unique \(d=d_s(t)\) in this domain with \(F_s(d)=st\), and \(d/s\to t/\rho\) uniformly for \(|t|\le T\).
- ⟨2⟩3. Use the approximate eigenvector
\[
 u_s(t)=(1,(D-d_s(t))^{-1} b_>),\qquad
 (K(t,s)-e-d_s(t))u_s(t)=(0,-b_<).                                  \tag{30}
\]
The inverse uses only the indicated high part where \(|x-d|\ge|x|/2\); the root equation holds by construction. The vectors lie in the domain and converge uniformly in this range of \(t\) to \(u\) by domination with \(9/x^2\) for the squared error. The residual norm is \(o(s)\). If \(|t|<\rho\), the approximate energy is inside the window at distance at least \(s(1-|t|/\rho)/2\) from its boundary eventually. If \(|t|>\rho\), it is outside at distance at least \(s(|t|/\rho-1)/2\). By the spectral theorem the component on the wrong side is bounded by the residual norm divided by this distance. Together with ⟨2⟩1 this proves (29).

⟨1⟩4. Integrate with the exact change \(q_o=Z+st\). For any quantity bounded in modulus by a fixed constant times \(\mu_o(I(s))\), this change divided by \(2s\) uses the weight \(\tfrac12 p(Z+st)\,dt\). For each regular exterior it admits an integrable majorant independent of \(s\). Indeed
\[
 |\Re\zeta(e+is)-Z|\le s(\rho-1),\qquad
  s\le\Im\zeta(e+is)\le s\rho
\]
by the resolvent identity in the exterior spectral measure. Thus \(\mu_o(I(s))\le1\) for all \(t\) and it is at most \(8\rho/t^2\) for \(|t|>2\rho\) by the first inequality of ⟨1⟩2. After integration in \(t\), A1 gives the uniform bound \(W\) times the fixed constant, independent of the exterior.

- ⟨2⟩1. By (29), the integrands for (27) and the first line of (28) at \(|t|<\rho\) have unweighted limits \(1/\rho^2\) and \(|\psi_x|^2/\rho\) respectively, and vanish outside. For the second line of (28) use \(\|P(t,s)cP(t,s)\delta_o\|^2\), bounded by \(\|c\|^2\mu_o(I(s))\). Its limit inside is \(|\langle\psi,c\psi\rangle|^2/\rho\). The interval length \(2\rho\) gives the displayed answers by dominated convergence first in \(t\), then over the exterior.
- ⟨2⟩2. The same calculation for \(\mu_o(I(s))\) itself gives \(N(I(s))/(2s)\to\mathbb E_*p(Z)\), which equals the sum of the limiting first-line entries by Tonelli. The entries are nonnegative, so convergence on finite sets and equality of the limiting total masses give \(\ell^1\) convergence. The right side in (27) is strictly positive in this case by positivity of the Gaussian density.

⟨1⟩5. QED by ⟨1⟩1–4.


**Theorem 16 (an inverse-moment obstruction for individual clocks).** Fix \(e\), \(\kappa\ge1\). If \(X_{1+\kappa}(e)<\infty\) almost surely, then at any diverging radii \(R_s\) and fixed \(C_0>0\),
\[
 \sup_{|v|\le C_0 s^{-\kappa}}
     \frac{S_{R_s}(g_v\mathbf1_{I(s)})}{2s}\longrightarrow0.            \tag{31}
\]
In fact it suffices to have \(\rho<\infty\) and \(\xi([-Cs,Cs])=o(s^{1+\kappa})\) almost surely for each fixed \(C>0\). At \(\kappa=1\) regularity alone suffices. Under (T), if a sector \(i\) has \(\limsup_R R^a S_R(g_{u_R}\mathbf1_{V_i})>0\) at \(|u_R|\le C'R^2\), then necessarily
\[
       \Pr\{ X_{\max(2,1+2/a)}(e_i)=\infty\}>0 .                      \tag{32}
\]
The implication uses no part of (L). It is restricted to the indicated times and gives no such inference from the plateau alone.

*Proof.* Use Lemma 1, (6), Theorem 15 and the scalar estimates of Theorem 12.

⟨1⟩1. We first justify the sufficient single-site condition. For \(p=1+\kappa\ge2\) suppose \(X_p(e)<\infty\). Set \(k=\lfloor p/2\rfloor\), \(\alpha=p-2k\in[0,2)\). The full and deleted operators at \(e\) are injective almost surely by the fixed-energy site averaging argument. Put \(v_j=(K-e)^{-j}\delta_o\), \(1\le j\le k\), \(v_0=\delta_o\). These inverse vectors exist by spectral calculus, and \((v_1)_o\ne0\) by Theorem 15 ⟨1⟩1.

- ⟨2⟩1. The nonroot parts \(v_j^*\) in this paragraph only will be denoted instead by \(w_j=v_j|_{\{o\}^c}\) to avoid any adjoint convention. They satisfy
\[
 D w_j=w_{j-1}+(v_j)_o b_o,\qquad
 w_j=\sum_{l=1}^j (v_l)_o D^{-(j-l+1)} b_o .
\]
For \(j=1\) the equation gives \(D^{-1}b_o\). Inductively the right side of the equation for \(Dw_j\) is in \(\operatorname{Ran}D\), and all terms other than its highest inverse power already have known preimages. The coefficient of that power is \((v_1)_o\ne0\). Subtracting the known terms gives existence of \(D^{-j}b_o\), proving the expansion and \(\int |x|^{-2k}\,d\xi(x)<\infty\).
- ⟨2⟩2. If \(\alpha>0\), the deletion formula at \(z=e+i\eta\) gives
\[
 (D-i\eta)^{-1}w_k
 =\left[G(z)v_k-G(z)\delta_o\,\frac{(G(z)v_k)_o}{G_{oo}(z)}\right]_{\{o\}^c}.
\]
The numerator of the fraction has modulus at most \(X_{k+1}(e)<\infty\), while \(G_{oo}\to(v_1)_o\ne0\). Integrate squared norms on \(0<\eta<1\) against \(\eta^{1-\alpha}\,d\eta\). The right side has finite integral by \(X_p<\infty\). Indeed for \(0<|x|\le1\) the scalar integral
\[
 \int_0^1\frac{\eta^{1-\alpha}}{x^2+\eta^2}\,d\eta
\]
lies between \(|x|^{-\alpha}/[2(2-\alpha)]\) and \((1/(2-\alpha)+1/\alpha)|x|^{-\alpha}\) by scaling and splitting at \(|x|\). For \(|x|>1\) it is at most \(1/(2-\alpha)\). The multiplier estimate near zero in height suffices since the resolvents are bounded off that height. Tonelli and the lower bound thus give the finite inverse \(\alpha\)-moment for \(w_k\) under \(D\). In its expansion the lower inverse powers already have this moment by \(2(k-1)+\alpha\le2k\). Subtract them in the weighted Hilbert norm to conclude \(\int |x|^{-p}d\xi(x)<\infty\).
- ⟨2⟩3. This implies \(\xi([-Cs,Cs])=o(s^p)\) for every fixed \(C\), by restricting the integrable inverse moment to the shrinking set. All these conditions on the deletion depend on the exterior only. For the proof below use just these small-mass bounds and regularity, taking countably many integer \(C\) if necessary.

⟨1⟩2. Keep the notation \(T,C,d,u_s(t),b_<,\xi_s\) from Theorem 15 ⟨1⟩3 and work at a fixed such exterior. A direct bound by \(|v|\sqrt{\xi_s}\) from (30) loses a power when \(\kappa>1\). Instead set \(\eta=s^\kappa/C_0\), and write
\[
 f(z)=\int_{|x|\le Cs}\frac{d\xi(x)}{x-z},\qquad
 A(z)=Z+st-e-z-\int_{|x|>Cs}\frac{d\xi(x)}{x-z}.
\]
Here \(z=d+i\eta\) is measured relative to \(e\), \(d=d_s(t)\), and \(A(d)=0\). By \(|x-d|\ge |x|/2\) on the high part,
\[
 |A(z)|\le4\rho\eta,\qquad \Im A(z)\le-\eta,\qquad \Im f(z)\ge0.
\]

- ⟨2⟩1. Regard \(b_<\) as extended by zero at the root. The scalar resolvent paired with it is
\[
 \langle b_<,(K(t,s)-e-z)^{-1}b_<\rangle
       = f(z)+\frac{f(z)^2}{A(z)-f(z)}
       = \frac{f(z)A(z)}{A(z)-f(z)} .
\]
This follows from the Schur inverse, since both exterior mixed pairings with \(b_o\) reduce to \(f\) by orthogonal spectral restriction. There is no complex conjugation of this second factor. The modulus is at most \(4\rho|f(z)|\).
- ⟨2⟩2. For \(|v|\le1/\eta\), \(|e^{-ivx}-1|^2\le\min(4,x^2/\eta^2)\le5x^2/(x^2+\eta^2)\). Apply the spectral theorem to \(K(t,s)-e-d\) on \(u_s(t)\) and insert its residual (30). The supremum over those \(v\) of
\(\|(e^{-iv(K(t,s)-e-d)}-1)u_s(t)\|^2\)
is at most \(5/\eta\) times the imaginary part of the preceding pairing, hence at most \(20\rho |f(d+i\eta)|/\eta\).

⟨1⟩3. The root integration gains the required power. The nonnegative harmonic function \(\Re\sqrt{-i f(z+i\eta)}\) on the upper half-plane dominates \(\sqrt{|f(z+i\eta)|/2}\) and at \(is\) is at most \(\sqrt{\xi_s/s}\). For zero low measure take the zero function. The disk argument of Lemma 1, reflected to the upper half-plane, therefore gives
\[
 \int_{|d|\le(T+1)s}|f(d+i\eta)|^{1/2}\,dd
 \le\sqrt2\,\pi[1+(T+1)^2]\,s\sqrt{\xi_s/s}.
\]
Use \(dt=F_s'(d)\,dd/s\le4\rho\,dd/s\). Thus the integral on \([-T,T]\) of the supremum of the **norm** in ⟨1⟩2 is at most
\[
 4\sqrt{40}\,\pi\,\rho^{3/2}[1+(T+1)^2]\sqrt{\xi_s/(s\eta)}
     \longrightarrow0.                                             \tag{33}
\]
All time suprema are measurable by continuity and a countable dense set. The possible large exterior-dependent \(\rho\) is held fixed in this step.

⟨1⟩4. By (29), \(P(t,s)\delta_o\) differs in norm from
\(\mathbf1_{|t|<\rho}\,u_s(t)/\rho\) by a quantity tending to zero for almost every \(t\). This difference is bounded on \([-T,T]\) for all small \(s\) since \(u_s(t)\to u\) uniformly there. By unitarity the error remains the same after evolution. On the approximating vector use (33) to replace evolution by the scalar phase \(e^{-iv(e+d)}\) in integrated norm, uniformly in the indicated times. Its spatial tail tends to zero uniformly in \(t\) by the uniform vector convergence and \(u\in\ell^2\). Thus the integral over the compact interval of the supremum of the evolved exterior norm tends to zero. The actual norm is at most one, so this also holds for its square. Outside \([-T,T]\) bound the squared norm by \(\mu_o(I(s))\) and use the integrable majorant in Theorem 15 ⟨1⟩4, first taking \(T>2\rho\), then increasing \(T\). Integrating the supremum of squared exterior norms against \(p(Z+st)/2\) is bounded by \(W\) for each exterior by A1. Dominated convergence over exteriors proves (31).

⟨1⟩5. For (32) take \(\kappa=\max(1,2/a)\), \(s=L R^{-a}\), \(L\) fixed. Then \(|u_R|\le C'L^\kappa s^{-\kappa}\). If the asserted probability were zero, (31) would give \(S_R(g_{u_R}\mathbf1_{I_i(s)})=o(\delta_R)\) for every fixed \(L\). The scalar complement estimate (24) allows replacement by \(V_i\) after \(L\to\infty\), contradicting the positive limsup. QED by ⟨1⟩1–4.


**Corollary 17 (sharpness of the second local clause).** Fix \(e\) satisfying the real-limit clause of (1). The following conditions are equivalent.

1. \(X_2(e)=\infty\) with positive probability.
2. \(\mathbb E[\mu_o(I(s))^2]=o(s)\).
3. The shell estimate (17) holds even just for the family consisting of \(U_s=P_{I(s)}\) and the single shell \(R=0,k=1\).
4. The diagonal replacement (20) holds even just at \(R=0\) for \(V=U_s\), \(A=P_o\) and every \(B=|y\rangle\langle y|\).
5. For some complex scalar \(c_0\),
\[
                   \|U_s(K_0-c_0)U_s\|_2^2=o(s).                    \tag{34}
\]

In this case the full conclusions of Proposition 7 and Theorems 8–9 hold. Thus a single kinetic compression detects exactly the extra spread needed for these simultaneous sharp tests once the real limit is given. This is a necessity statement for **uniform** tests including bounded radii. It supplies no necessity of (L) for the leading response at diverging radii alone.

*Proof.* Use Lemmas 1, 3–4, Proposition 7 and Theorems 8, 9 and 15.

⟨1⟩1. By (27) and Lemma 1, 1 and 2 are equivalent. By (17), (20) and (14), 1 implies 3, 4 and 5, with \(c_0=\alpha_e(K_0)\) in 5. The indicated shell contains the root, whose contribution is exactly \(\mathbb E\mu_o(I(s))^2\), so 3 implies 2.

⟨1⟩2. Suppose 1 fails. By (28) the values \(a_y=\lim_{s\downarrow0}\mathbb E|U_s(y,o)|^2/(2s)\) are summable and \(a_o>0\). For the probes in 4, the exact response is \(N(I(s))-\mathbb E|U_s(y,o)|^2\), since the excluded translate is \(x=o\). The ordinary functional equals one on every site projection by stationarity. Hence 4 would force every \(a_y=a_o\), a contradiction.

⟨1⟩3. Continue to suppose 1 fails. We show that \(\langle\psi,K_0\psi\rangle\) is nonconstant under \(p(Z)\,d\mathbb P_*\).

- ⟨2⟩1. Almost surely all plane site sources lie in \(\operatorname{Ran}(K-e)\) by translation and countability. For any fixed finite deletion \(J\), the same holds at the remaining sites for \(K^{(J)}-e\). Indeed the resolvent columns with finite sources converge strongly by inverse-square integrability. Along a common almost surely converging subsequence the compressed inverse in the deletion formula of Lemma 3 ⟨1⟩3 tends to a finite matrix. Thus each deleted column converges in norm there by the same formula. The squared norms increase to the deleted inverse-square moments as the height decreases, proving finiteness. Injectivity follows as in Theorem 15.
- ⟨2⟩2. Take \(J\) to be the root and its four neighbours \(N_0\). Write \(D'=K^{(J)}-e\), \(L=K_{J^c,N_0}\) and \(b=b_o|_{N_0}\). Fix the field off \(J\) and the differences on \(N_0\) from their mean \(v\). By ⟨2⟩1 the map \(D'^{-1}L\) into the exterior Hilbert space is well defined and bounded almost surely, since \(L\) has finite support. Eliminating the exterior in \(Du_{\ne o}=b_o\) gives
\[
 u_{N_0}=(vI+H)^{-1} b,\qquad
 u_{J^c}=-D'^{-1}L(vI+H)^{-1}b,\qquad
 H=K_{N_0,N_0}-vI-eI-L^*D'^{-1}L.
\]
The matrix \(H\) is Hermitian and independent of \(v\), and the formulas hold for almost every \(v\) by Fubini, the full diagonal degree and independence of the Gaussian mean.
- ⟨2⟩3. For each such choice of the held variables, the displayed expressions define vectors off finitely many poles, with \(u_o=1\), \(u_{N_0}=v^{-1}b+O(v^{-2})\) and \(\|u_{\ne o}\|=O(1/|v|)\) as \(v\to+\infty\), by the geometric series. The kinetic root column is \(-b_o\), its diagonal is zero and \(\|b\|^2=4\). Hence
\[
 \langle\psi,K_0\psi\rangle
   =\frac{-2\Re b^*u_{N_0}
           +\langle u_{\ne o},(K_0)_{\ne o,\ne o}u_{\ne o}\rangle}
          {1+\|u_{\ne o}\|^2}
   =-8/v+O(v^{-2}).
\]
This continuous function on the final pole-free half-line tends to zero and is eventually strictly negative. It cannot be constant almost everywhere in the Gaussian mean. The density \(p(Z)\) is strictly positive, so nonconstancy holds under the stated measure.

⟨1⟩4. Formula (28) with \(c=K_0-c_0\) therefore gives a strictly positive limit after division by \(2s\) for every \(c_0\), contradicting 5. This proves all equivalences. QED by ⟨1⟩1–3.
