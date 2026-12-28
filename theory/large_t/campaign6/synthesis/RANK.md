# Can a local channel count Hall transitions?

Working analytical chapter, unrefereed. All new statements below are derived here or explicitly conditional. No change of status to any recorded result.

## Summary

* **Refuted in a larger class.** On the scalar magnetic square lattice there are ergodic families with four isolated unit Hall jumps of signs \(+,-,-,+\), simple pure point spectrum in the sense of spectral type, exponential dynamical localisation off the four energies, a priori velocity bounds and a common site scaling law for any prescribed \(0<a<2\). They have identical one-point spectral data and four independent, strictly positive, square-invariant spectral fingerprints. The plateau ranks are \(1,4,4,8\). Version G even has the benchmark iid Gaussian diagonal, with compensating random hoppings. Version B clips that diagonal and has uniformly bounded velocity operators. Both have long bonds.
* **A false positive even with distinct time scales.** The limiting forms can have rank four, two independent axes in each checkerboard parity, matching generalised spectra, positive reconstructed states and two different dilations of the same profile. The unique states inferred from the response can still be wrong at all four energies. The failure occurs in the joint distribution of the endpoint labels. The energy-resolved marginals are correct.
* **Derived here at the benchmark.** With deterministic Landau hopping and independent additive Gaussian potential, (17) lower-bounds the full finite Choi matrix of an energy-restricted atomic tail. Equation (20) compares the site and coherent packet responses at one time, with an explicit cubic interval-width error in addition to an arbitrarily small linear allowance. These estimates leave signed bilinear rank open.
* **Conditional identification.** Theorem 2 recovers states from limiting response data. Spectral identification needs a separate check. The variance test (23) is sufficient with its other hypotheses, yet (25) shows it can fail even with the true formula. The centred estimate (26) remains open at the benchmark. No example here disproves the fixed-model conjecture.

## 1. What the response can identify

Use the plane, hopping units and notation of the campaign plan. Thus \(P=|o\rangle\langle o|\), \(T_x|y\rangle=e^{i\phi x_1y_2}|x+y\rangle\), \(\phi=2\pi/3\), \(B_x=T_xBT_x^*\), \(|x|=\|x\|_\infty\), and
\[
 L_{R,u}(B,C)=\sum_{|x|>R}\mathbb E\operatorname{Tr}(B_x U_u C U_u^*),
 \qquad U_u=e^{-iuK}.
\]
At \(u=\infty\) use the sum of these pairings with \(U_u\) replaced in both places by the **same** singleton spectral projection, over all atoms. The atomic site tail excludes the continuous mass. This convention is the averaged pinching of **mt-channel**, REVIEW58 §6 A15, at the benchmark \(K=-A_\phi+V/5\). No moving-radius convergence is taken from A15. Work over the real space \(\mathcal V\) of Hermitian local matrices, extended by complex bilinearity. Write \(\Gamma|y\rangle=(-1)^{y_1+y_2}|y\rangle,\ \theta C=\Gamma C\Gamma\). A state in this chapter is a positive functional on \(\mathcal V\), invariant under magnetic translations, with \(f(P)=1\). Its representing kernel need not be trace class.

**Lemma 1 (symmetry and the cutoff).** The benchmark response obeys
\[
 L_{R,u}(B,C)=L_{R,-u}(C,B)=L_{R,u}(\theta C,\theta B),
 \qquad L_{R,u}(gB,gC)=L_{R,\det(g)u}(B,C).                 \tag{1}
\]
Take \(-\infty=\infty\) here. The real action \(g\) for each signed coordinate permutation is specified below. The normalised spectral readings are individually \(g\)-invariant and \(\theta\) reflects their energy intervals. For any stationary law the first equality in (1) holds, and the checkerboard equality needs only invariance in law under \(K\mapsto-\Gamma K\Gamma\).

For \(b_R=L_{R,u}(P,P)\) and indices in \(B_k\), a mask change of modulus at most one supported on \(R-d<|x|\le R+d\) changes a matrix-unit pairing by at most \(b_{R-d-2k}-b_{R+d+2k}\) at that same time. In particular a scaled limit with vanishing scaled shells of each fixed width is separately translation invariant.

⟨1⟩1. Magnetic translations commute with the hopping by substitution on the horizontal and vertical bonds. Their products differ from translations by scalar phases. Diagonal multiplication is self-adjoint on its natural domain, with finitely supported core, and hopping is bounded by 4 by row and column sums. The resolvent is measurable by diagonal truncation and strong convergence on the core, hence so are the spectral measures by spectral inversion. Atom pairings are integrals on the diagonal of products of matrix spectral measures, measurable by approximation first on rectangles and polarisation. Each matrix spectral measure between unit vectors has variation at most one by projection orthogonality and Cauchy–Schwarz.

* ⟨2⟩1. A pairing of matrix units sums products of two entries of \(T_x^*U_u\), one conjugated. The sum of squares for each entry over \(x\) is at most one by column norms, also after summing over atomic projections. For a restricted mask each expected square sum is the site probability in that mask shifted by a displacement of length at most \(2k\), by covariance. Cauchy–Schwarz proves absolute convergence and the shell bound. Translation of one probe changes the displacement cutoff by that translation up to sign, proving the last assertion.
* ⟨2⟩2. On finite probe sets the matrix formed by summing the outer products of the vectorised rectangles of \(T_x^*U_u\) is positive. Its pairing with \(B\otimes C^{\mathsf T}\), in output–input order, is precisely \(L_{R,u}\) by expansion. This proves positivity on positive probes. At the plateau simple atoms make each rectangle of rank at most one. Simplicity at the benchmark is **me-moments**, REVIEW58 A3. This product structure does not require \(L_{R,\infty}(C,C)\ge0\) on signed probes.

⟨1⟩2. Trace adjunction and translation by \(-x\) interchange the two arguments and reverse time, with the atomic pinching self-adjoint. The cutoff is inversion symmetric. On the diagonal domain \(\Gamma K(V)\Gamma=-K(-V)\) and \(\Gamma T_x\Gamma=(-1)^{x_1+x_2}T_x\). The symmetric Gaussian law therefore gives the checkerboard equality and the interval reflection. At real times the two mixed parity blocks are negative transposes. Only at the plateau does this reasoning force them to vanish without an extra symmetry hypothesis.

⟨1⟩3. Put \(\epsilon=\det g\) and \(q_g(y)=\phi[(gy)_1(gy)_2-\epsilon y_1y_2]/2\). Use \(W_g|y\rangle=e^{iq_g(y)}|gy\rangle\), conjugating scalars when \(\epsilon=-1\), and \(gC=W_gCW_g^{-1}\).

* ⟨2⟩1. The bond exponent \(\phi(y_1z_2-y_2z_1)/2\) from \(y\) to \(z\) is preserved under the permutation with this scalar convention by the determinant rule. Changing basis by \(e^{i\phi y_1y_2/2}\) gives the Landau phases and precisely \(W_g\). Polarisation gives \(W_g T_x=e^{iq_g(x)}T_{gx}W_g\).
* ⟨2⟩2. The potential is permuted, preserving its law. The orientation-reversing maps conjugate the sign of \(i\) in the propagator. Traces of Hermitian pairings are real, and the square cutoff is fixed, proving (1) and the spectral assertion. A simultaneous gauge change of the operator, translations and probes leaves every pairing unchanged by unitary conjugation. QED by ⟨1⟩1–3.


**Theorem 2 (inverse for four states).** Write \(G,H_s\) for separately translation-invariant candidate plateau and positive-time limits, with the exchange and checkerboard rules (1), \(H_\infty=G\). For square-invariant states impose also the quotient condition below. Seek independent states \(f_{i,\pm}\), \(f_{i,-}=f_{i,+}\circ\theta\), and weights \(w_i>0\) such that, including infinity,
\[
 H_s=\sum_{i=1}^2 w_i h_i(s)(f_{i,+}^{\,2}+f_{i,-}^{\,2}),\qquad h_i(\infty)=1. \tag{2}
\]
Squares denote bilinear tensor squares. The following conditions together are necessary and sufficient.

1. \(G\) is symmetric positive semidefinite on all of \(\mathcal V\) with rank four. Every \(H_s\) is symmetric and annihilates \(\ker G\) on both sides. On the quotient with metric \(G\), the maps \(D_s\) defined by \(G(D_s[B],[C])=H_s(B,C)\) commute.
2. The two checkerboard eigenspaces of this quotient have dimension two each and matching **joint** eigenvalue functions \(h_i\), including multiplicities. Require any desired shape or sign of these functions separately. For individual square invariance require \([gC]=[C]\) for all \(g,C\).
3. There are paired \(G\)-orthonormal joint eigenbases \(v_i^+,v_i^-\) of the even and odd spaces, matched by profile, such that with \(e_i(C)=G(v_i^+,[C])\), \(o_i(C)=G(v_i^-,[C])\),
\[
 d_i=e_i(P)>0,\qquad e_i(C)\ge |o_i(C)|\quad(C\ge0).
\]
Then every solution is given by
\[
 w_i=d_i^2/2,\qquad f_{i,\pm}=(e_i\pm o_i)/d_i.                  \tag{3}
\]
For distinct profiles the only ambiguities are pair order and swaps within pairs. In this case with \(h_1(s_*)\ne h_2(s_*)\) the last test is equivalent to strict positivity at \((P,P)\) and nonnegativity on every pair of positive probes of each of the two differences
\[
 J_1=\frac{H_{s_*}-h_2(s_*)G}{h_1(s_*)-h_2(s_*)},
 \qquad J_2=G-J_1.                                               \tag{4}
\]
The rank here is the supremum of finite-test ranks, independent of any choice of anchors.

⟨1⟩1. If (2) holds the map \(C\mapsto(\sqrt{w_i}f_{i,\pm}(C))_{i,\pm}\) is onto \(\mathbb R^4\), since a proper image has a nonzero annihilating row. It has Gram form \(G\). The \(D_s\) in these coordinates are diagonal. The involution interchanges each pair. The unit sum and difference axes give precisely conditions 2 and 3. Individual square invariance is equivalent to the trivial action on the quotient because the four coordinates separate it.

⟨1⟩2. Conversely the quadratic discriminant inequality gives a genuine inner product after division by the nullspace. Its dimension equals the rank since finite independent rows can be tested on a dual list by the same annihilator argument. By symmetry and (1), the checkerboard involution is an isometry commuting with every \(D_s\). The commuting self-adjoint maps diagonalise simultaneously in each parity by splitting with a nonscalar member and proceeding in smaller dimensions until all restrictions are scalar. This works even for an uncountable family.

* ⟨2⟩1. Expanding in the bases gives \(H_s=\sum_i h_i(s)(e_i^2+o_i^2)\). The odd coordinates vanish at \(P\), so (3) gives normalised, positive, independent functionals related by \(\theta\). Translation differences lie in \(\ker G\), giving individual invariance. Expanding the two squares gives (2).
* ⟨2⟩2. Distinct functions fix both sets of eigenlines. The positive site overlap fixes each even sign, and the odd sign exchanges partners. If the functions coincide, every choice of the two orthonormal bases satisfying condition 3 is allowed. At a separating time (4) isolates each \(e_i^2+o_i^2\). Testing it at \((P,C)\) and \((C,\theta C)\) gives \(d_i e_i(C)\) and \(e_i(C)^2-o_i(C)^2\). With the site overlap oriented positively these give condition 3. Conversely (3) makes the two differences positive on positive probes.

⟨1⟩3. Some exact practical tests follow.

* ⟨2⟩1. For a symmetric positive semidefinite \(G\) and a nonsingular four-anchor matrix \(A=(G(C_i,C_j))\), rank four is equivalent to \(G(C,C)=r(C)^t A^{-1}r(C)\) for every \(C\), \(r_i(C)=G(C_i,C)\). The difference is the squared norm off the anchor span by orthogonal projection. The pencils on restricted lists measure orthogonal compressions, as is seen by testing \(D_s\) only on that span. A nonzero minor alone is a lower rank test.
* ⟨2⟩2. In dimension two per parity, if the operators commute, compare the spectra at one separating time, at each other time and at their sums. The two assignments of other eigenvalues \(a_1,a_2\) to separating eigenvalues \(b_1,b_2\) change the trace of the square of the sum by \(2(b_1-b_2)(a_1-a_2)\). Hence these comparisons fix the joint matching. If no time separates on either side all operators are scalar on their respective sides. A common profile with two time scales additionally requires \(h_2(s)=h_1(cs)\), \(c>0\), and \(h_1(s)\to1\). Two distinct such ratios force a nontrivial multiplicative period and hence the constant 1 by iteration.

⟨1⟩4. If the spectral states of PLAN exist and give its formula, opposite energies have equal weights and equal profiles. Indeed Lemma 1 exchanges the states by \(\theta\), the claimed forms are symmetric, and the independent squared coordinates have unique coefficients by the surjectivity in step 1. Thus (2) is necessary. To identify the spectral states, the values in (3) must additionally agree in some paired order with their spectral readings. It suffices to compare the units \(E_{zo}=|z\rangle\langle o|\) by complex extension, since \(E_{ij}=e^{-i\phi j_1(i_2-j_2)}(E_{i-j,o})_j\). Error at most \(\delta\) on a support's difference set costs at most \(\delta\sum_{ij}|C_{ij}|\) there. QED by ⟨1⟩1–4.

**The missing information.** Suppose normalised symmetric energy contributions \(G_j\) have both marginals \(f_j\), meaning \(G_j(P,C)=f_j(C)\) with \(f_j(P)=1\). Then
\[
 G_j=f_j^2+\mathcal C_j,\qquad
 \mathcal C_j(B,C)=G_j(B-f_j(B)P,C-f_j(C)P).                       \tag{5}
\]
Thus identification at prescribed weights requires precisely cancellation of the weighted centred errors, and separate identification requires each to vanish. If all \(G_j\) are positive semidefinite on signed probes, rank equals the number of independent \(f_j\) (dimension of their span) iff all \(\mathcal C_j\) vanish quadratically on \(\bigcap_j\ker f_j\).

⟨1⟩1. Expand to get (5). Under the extra positivity each pullback \(\mathcal C_j\) is positive semidefinite. With strictly positive weights the kernel of the sum is then the intersection of the marginal kernels and the centred kernels, by testing the quadratic values and using the discriminant inequality. The common marginal kernel has codimension the dimension of the marginal span, and passage to any proper subspace increases that codimension. This proves the rank criterion. QED.


## 2. A stronger obstruction on the scalar lattice

**Theorem 3 (construction, proved in §§2–6).** Fix \(0<a<2\), \(L=24\), \(w_*=L^{a-2}\), and energies \(e_j=(-3,-1,1,3)_j\), \(1\le j\le4\). Choose \(D_1=D_4=1\), \(D_2=D_3=2\), or set all four scales equal to one. There are four laws on \(\ell^2(\mathbb Z^2)\), in each of two versions.

* Version G has exactly independent \(N(0,1/25)\) diagonal entries. The hoppings depend on the diagonals. Version B clips the diagonal entries to \([-1,1]\) and has uniformly bounded velocity operators. Both versions have an a priori ballistic second-moment bound for deterministic launches, and a samplewise bound linear in time on the displacement norm up to a fixed cell width.
* Each law is ergodic for the magnetic translations, invariant under \(K\mapsto-\Gamma K\Gamma\), has no nontrivial common deterministic reducing subspace, and has simple pure point type with full plateau mass. There is exponential dynamical localisation locally off exactly the four indicated energies, with Hall jumps \(+1,-1,-1,+1\). There is no spectral mass at any fixed deterministic energy.
* Within a version at fixed scales the four laws have the same averaged spectral projection measure, the same four independent normalised spectral fingerprints \(f_j\), the same site-to-site plateau probabilities and the same finite-time exterior site probabilities beyond a cell. In particular all \(f_j\) are square invariant and strictly positive on nonzero positive probes. The full limiting forms are square invariant. We do **not** assert square invariance of the microscopic laws, whose long transfers run along columns.
* The site limits are \(w_*\sum_j F(D_j s)\), with \(F(\infty)=1\) and \(F(s)\to1\). The instantaneous limits are taken at \(u=sR^2\) for each \(s>0\), separately from the atomic limits. Every jump has this same scalar weight, and the two normalised endpoint marginals of each jump agree with \(f_j\). With equal scales the plateau and all positive-time limiting ranks can be **one, four or eight**. With the two distinct scales, one rank-four law obeys (2) with the true fingerprints and a second passes the same inverse tests with a unique, incorrect set of states. A rank-eight law still exists. The site second moment has a common positive asymptotic coefficient on \(u^{1-a/2}\).

These are single scalar lattice operators driven by Gaussian random variables. They have long bonds, a random cell structure and a subspace of topologically trivial resonances. They are outside the additive, deterministic-hopping model even in version G.

### 2.1 Label tables

Write \(k=0,\ldots,7\) in three bits, \(\oplus\) for bitwise addition modulo two, \(k'=k\oplus1,\ j'=5-j\). Put \(c(k)=(1,4,2,3,1,4,2,3)_k\) indexed from zero, \(p_k=1/8\), and define vectors
\[
 r_j(k)=p_k[1+(\mathbf1_{c(k)=j}-1/4)/4],\quad
 z_j=r_j-p,\qquad t_j=(r_j-r_{j'})/2 .
\]
For each of four laws use the indicated conditional table of endpoint labels at energy index \(j\), with \(W=\frac14\sum_j W_j\).
\[
\begin{array}{c|c}
 \text{law}& W_j\\ \hline
 \mathrm{I}&pp^t+pz_j^t+z_jp^t\\
 \mathrm{II}&r_jr_j^t\\
 \mathrm{III}&r_jr_j^t+t_jt_j^t\\
 \mathrm{IV}&\operatorname{diag}(r_j)
\end{array}                                                       \tag{6}
\]

**Lemma 4.** On the lattice of cells there is a stationary vertical pairing of the eight labels per cell. At a uniformly sampled incident label, ordered from that end, the labels and energy index have distribution \(W_j(k,l)/4\), independent of the column's uniform variable \(U\in(0,1)\). The distance in cells is \(N=\lfloor U^{-1/a}\rfloor\). At every cell the eight incident centre energies \(e_j+\varepsilon U/4\) sum to zero. The signs \(\varepsilon\) are fair on each pair, with the dependence specified below. The labelled columns are independent and identically distributed.

⟨1⟩1. The tables are symmetric with both marginals \(r_j\), and \(W_{j'}(k',l')=W_j(k,l)\). Indeed the \(r_j\) have sum one over labels, average \(p\) over \(j\), and the \(z_j,t_j\) have zero sum over labels. Nonnegativity in I follows from \(z_j(k)/p_k\ge-1/16\). In III use \(|t_j(k)|\le p_k/8\) and \(r_j(k)\ge15p_k/16\). Thus \(8W\) is doubly stochastic and commutes with the fixed-point-free involution \(k\mapsto k'\).

⟨1⟩2. In each column draw \(U\) and a uniform offset modulo \(2N\). Pair rows at offset plus \(2Nh+i\) and \(2Nh+i+N\), \(h\in\mathbb Z,\ 0\le i<N\). These partition the rows and the offset gives vertical stationarity. Independently on each matched pair of rows choose a permutation \(\pi\) commuting with the involution such that \(\Pr(\pi(k)=l)=8W(k,l)\).

* ⟨2⟩1. To justify this draw, collapse the two-element orbits. Each block of \(8W\) is \(\left(\begin{smallmatrix}b&c\\c&b\end{smallmatrix}\right)\), giving doubly stochastic orbit matrix with entries \(b+c\). Such a matrix is a mixture of permutations. Indeed any set of \(h\) rows meets at least \(h\) columns in the positive support by the sum bound. A maximal-cardinality partial matching leaving an unmatched row would reach an unmatched column by alternating paths, or else the reachable rows, including the initial row, outnumber all their neighbouring columns. The first case augments the matching and the second contradicts the sum bound. Subtract the smallest entry on a perfect matching times that permutation, normalise the remainder if nonzero, and iterate, decreasing the number of positive entries.
* ⟨2⟩2. For each assigned block choose the parallel or crossed matching with probabilities \(b/(b+c),c/(b+c)\), using only positive blocks. This gives the required permutation. The quoted arguments are finite sampling rules.

⟨1⟩3. Match lower \(k\) to upper \(l=\pi(k)\). For one member of each orbit of matched edges draw \(j\) with probabilities \(W_j(k,l)/(4W(k,l))\) and a fair \(\varepsilon\), independently. Give its partner edge \(j'\) and \(-\varepsilon\). Step 1 makes the prescribed probabilities correct on both edges. At the upper end symmetry of each table reverses the order. The cancellation of centre energies holds at both cells. All operations are independent between columns. All uniform, finite and sign draws in the construction are obtained by applying the Gaussian distribution function and inverse distribution rules to fresh independent standard normals unless a dependence is specified. QED by ⟨1⟩1–3.

### 2.2 The twelve active directions in a cell

Use cells \(Ln+\{0,\ldots,L-1\}^2\) for \(n\in\mathbb Z^2\), before randomising the origin. Cell translations are ordinary translations since \(3\mid L\). For \(0\le i<8\) take the constant unit vector \(a_i\) on the three sites \((3i,6r)\), \(0\le r\le2\). For \(8\le i<12\) take the constant unit vector on \((3(i-8),1+6r)\). These disjoint triples lie in the cell. The first eight directions in packet coordinates are
\[
 h_k=8^{-1/2}\sum_{i=0}^7 (-1)^{k\cdot i}a_i
 \qquad(0\le k<8),
\]
where the dot product is binary. They are orthonormal by character summation and \(\Gamma h_k=h_{k'}\). The other four directions are \(b_1=(a_8+a_9)/\sqrt2,\ b_2=(a_{10}+a_{11})/\sqrt2,\ \Gamma b_1,\Gamma b_2\), an orthonormal set by opposite parities within each pair.

On each matched packet pair in increasing row order put
\[
 (e_j+\varepsilon U/4)1_2+
       \frac{\eta\beta D_j}{L^2}U^{2/a}
       \begin{pmatrix}0&1\\1&0\end{pmatrix},                         \tag{7}
\]
where the \(\eta\) are independent fair signs and the \(\beta\) independent uniforms on \([a/64,a/32]\), separately for **every** edge. The two eigenvalues have distances in \([3U/16,5U/16]\) from \(e_j\), using \(D_j\le2\), \(2/a>1\), \(L=24\). Both eigenvectors have modulus \(1/\sqrt{48}\) on the union of the two 24-site supports. Each diagonal entry on the first eight **triple** directions \(a_i\) is exactly zero by the centre cancellation of Lemma 4 and \(|\langle h_k,a_i\rangle|^2=1/8\). The independent splittings keep simple eigenvalues even for paired centre energies.


## 3. Topological spectrum and velocity

We give details of the four remaining directions. A single discontinuous choice of Bloch eigenvector would give no exponential localisation off the designated energies.

**Lemma 5 (successive folding).** On \((b_1,b_2)\) there are two orthogonal periodic rank-one projections, with unit frames of twists \(m=1,-1\). Here the cell Fourier transform uses \(e^{-2\pi i(n_1s+n_2v)}\) without internal coordinate phases. Twist means
\[
 b(s+1,v)=z b(s,v),\quad z=e^{2\pi i m v},\qquad b(s,v+1)=b(s,v).
\]
Each line splits on doubling either cell side into a periodic unit column and a residual frame of the same twist on the doubled cell. In the complex rectangle \(0\le\Re s,\Re v\le1,\ |\Im s|,|\Im v|\le w=10^{-9}\), initial column norms are at most 100. A doubling increases the bound by at most \(10^4\).

⟨1⟩1. Write \(A_m(s,v)=\sum_{d\in\mathbb Z} e^{-16(s-d)^2}e^{2\pi i m d v}\), \(a^\#(s,v)=\overline{a(\bar s,\bar v)}\), and \(H_m=A_m A_m^\#+A_m(s+1/2,v) A_m^\#(s+1/2,v)\). The series converges normally on complex compact sets, and shifting \(d\) gives the twist. The function \(H_m\) has periods \(1/2,1\).

* ⟨2⟩1. On the real plane one of \(s,s+1/2\) is within \(1/4\) of an integer. In that series the largest term is at least \(e^{-1}\) in modulus and the rest total at most \(2e^{-9}/(1-e^{-16})\), by summing \(2e^{-16(j-1/4)^2}\) for \(j\ge1\). So \(H_m\ge1/9\).
* ⟨2⟩2. On \(-1\le\Re s\le3\), \(|\Im s|,|\Im v|\le1/100\), each scalar \(A_m,A_m^\#\) has modulus below 10. Grouping by distance from the nearest integer to \(\Re s\) bounds it by \(e^{.0016+6\pi/100}(1+2\sum_{j\ge1}e^{-4j+2\pi j/100})<10\). The partial derivatives of \(H_m\) in the desired rectangle are at most \(200/(1/200)=40000\) by Cauchy's formula. Moving in both imaginary directions costs at most \(80000w\), so \(\Re H_m>1/10\) throughout the strip by periodicity. Use the principal root.
* ⟨2⟩3. Take \(b=(A_1(s,v),A_1(s+1/2,v))^t/\sqrt{H_1}\) in the two directions and the companion \((-b_2^\#,b_1^\#)^t\) in component notation. Their twists are opposite, their analytic norms at most \(\sqrt{2000}<100\), and they are orthonormal on the real plane.

⟨1⟩2. Double horizontally. For \(S=2s\), use the folding map
\[
 \mathcal D_s(A,B)=\big((A+B)/2,\ e^{2\pi i s}(A-B)/2\big)^t .
\]
This follows by splitting a Fourier sum into even and odd sites. Its squared norm on real arguments is half the two squared norms added, exactly compensating \(dS=2ds\). Put \(d=\sqrt2 A_{-m}/\sqrt{H_{-m}}\), \(h(s,v)=e^{2\pi i s}d^\#(s+1/2,v)\). Subscripts \(0,1\) now indicate evaluation at \(s,s+1/2\). The two new columns are
\[
 \mathcal D_s(b_0d_0,b_1d_1),\qquad
 \mathcal D_s(b_0h_0,z^{-1}b_1h_1).
\]
* ⟨2⟩1. On real arguments \(|d_0|^2+|d_1|^2=2\), and \((h_0,z^{-1}h_1)=e^{2\pi i s}(\bar d_1,-\bar d_0)\), using the inverse twist of \(d\). Hence these columns span precisely the two folded lines, orthonormally. Upon \(s\mapsto s+1/2\) the first input pair is swapped and the second is swapped and multiplied by \(z\). The folding phase changes sign, giving the required laws in \(S,v\).
* ⟨2⟩2. In the rectangle for \(S,v\), \(|d_0|,|d_1|\le50\). The expression for the second scalar pair extends by reflection to \(e^{2\pi i s}(d_1^\#,-d_0^\#)\). All old frame arguments stay within their rectangle. Since \(|e^{2\pi i s}|<2\), both folded norms are bounded by 300 times the previous bound.

⟨1⟩3. For vertical doubling use \(b'(v,s)=e^{-2\pi i msv}b(s,v)\) with first-coordinate twist \(-m\), periodic in the second coordinate. Apply step 2, restore order, and multiply the residual column by \(e^{2\pi i msV}\) for \(V=2v\). This restores twist \(m\) in \(s,V\). The extra factors each cost less than 2 in norm. Each periodic column generates an orthonormal basis of its line by inverse transform and translates, since the Fourier characters are an orthonormal basis of scalar \(L^2\). QED by ⟨1⟩1–3.

### 3.1 Assigning energies

Use these two lines for \(j=1,2\), and their checkerboard images in reverse order for \(j=3,4\). Denote the whole-line projections by \(P^{(j)}\). On the first two recursively double horizontally then vertically on the residual alone. Cycle \(n\ge1\) produces periodic families with periods \((2^n,2^{n-1})\) and \((2^n,2^n)\) in original cells. Translate the families and the residual at cycle \(n\) by a common uniform cell offset \(a_n\) modulo \(2^n\) in both coordinates, with \(a_n\bmod 2^{n-1}=a_{n-1}\), using independent fair bits for the successive digits. Use the checkerboard images of these families on the last two lines. Assign independent eigenvalues to all retained vectors,
\[
 e_j+\varsigma_j 2^{-n\zeta}Z,\qquad
 \zeta=1+a/2,\quad \varsigma=(+1,+1,-1,-1),\quad
 Z\ {\rm uniform\ on}\ [1/8,1/4].                                \tag{8}
\]
Use independent marks at every possible cell centre, level, family and line, taking those on the selected grids. These marks and the offsets are independent of (7). For site averages apply a common uniform translation by \(T_b,\ b\in\{0,\ldots,L-1\}^2\) after all operations, including the cell operations of §4.

**Lemma 6 (resolution and small tails).** The retained vectors resolve the four lines almost surely. The contribution per site of any one line to its \(\epsilon\)-window is at most \(4(8\epsilon)^{2/\zeta}/L^2\). For any spectral multiplier of modulus at most one on the four lines, the expected site probability outside \(B_R\) is \(o(R^{-a})\) uniformly in the multiplier. This includes the atomic square sum. The estimates remain valid after arbitrary unitary changes inside each cell and the final magnetic translation, provided the uniform origin is independent.

⟨1⟩1. The offset increments preserve the preceding residual subspace by its cell periods. The decreasing residual per line has one unit of trace per enlarged cell by integrating its unit-column projection. Averaging the nested offsets and the physical origin gives expected diagonal \(1/(L^2 4^n)\) at each site. A cell unitary preserves each cell trace, so the same averaging applies afterwards. The limit projection is zero by positivity of the diagonal and countability of the sites. For (8) to contribute, \(2^{-n\zeta}\le8\epsilon\) is necessary. For the least such \(n\ge1\) the total trace density from that level on is \(4^{1-n}/L^2\), giving the bound.

⟨1⟩2. Put
\[
 D_n=100\cdot10^{8n},\quad \gamma_n=2\pi w/(L2^n),\quad
 S(c)=((1+e^{-c})/(1-e^{-c}))^2,\quad H_n=8n(2D_n)^2 S(\gamma_n/2).
\]
Every retained vector through level \(n\), centred at the lower left corner \(c\) of its own period cell, satisfies \(|\psi(x)|\le2D_n e^{-\gamma_n|x-c|_1}\). Shifting both Fourier contours to imaginary parts \(\pm w\) gives a norm bound \(D_n e^{-2\pi w|l|_1}\) on its coefficients in the period cell of index \(l\), and \(|x-c|_1\le L2^n(|l|_1+2)\). The coefficient norm survives all stated changes. At most \(8n\) vectors have the same centre. Extracting half the exponent in the product of two bounds and summing the rest over centres gives a bound \(H_n e^{-\gamma_n|x-y|_1/2}\) on the sum of absolute products, since \(S(c)=\sum_x e^{-c|x|_1}\).

⟨1⟩3. Split through level \(n\) and above it. The expected squared tail is bounded by
\[
 2H_n^2 S(\gamma_n/2)e^{-\gamma_n R/2}+\frac8{L^2\,4^n}.              \tag{9}
\]
For the first part square the absolute-product bound and sum. For the second use orthogonality and step 1. This also covers the atom sum, where no cross terms are needed. Take \(n=\lfloor\theta_0\log_2 R\rfloor\) with \(\theta_0=(2+a)/4\) for large \(R\). The first term decays faster than any power since \(S(c)\le(1+2/c)^2\) and \(\gamma_n R\ge(2\pi w/L)R^{1-\theta_0}\). The second is at most \(32R^{-2\theta_0}/L^2\), and \(2\theta_0>a\). QED by ⟨1⟩1–3.


## 4. Prescribing the physical diagonal

Call the operator of (7)–(8) on the twelve triple directions \(K_{\rm a}\), extended by zero on the orthogonal complement. Its norm is at most 4. Independently draw at **each physical site** \(g_y=v_y/5\) for standard normal \(v_y\) in G, or clip this value to \([-1,1]\) in B. The following completion has this diagonal exactly, without changing any active eigenpair.

**Lemma 7 (completion and symmetries).** The following operations give the two claimed ergodic versions, with the same active spectrum. The complement is confined to single cells with energies outside \((-6,6)\), simple and with no fixed atoms. The checkerboard law holds and each family has trivial deterministic reducing projections.

⟨1⟩1. On a triple with constant unit direction \(a_i\) let \(b=\langle a_i,K_{\rm a}a_i\rangle\) in that cell, \(d_l=g_l-b/3\) for its three sites. Use the real symmetric matrix \(R_0\) with diagonal \(d_l\) and off-diagonal entries \((d_k-d_l-d_m)/2\) at \(l,m\) with \(k\) the third index. The row sums vanish. Let \(J\) be the real skew matrix for cross product with the constant unit vector. Add on this triple
\[
 R_0+i\sigma_0(6+\|R_0\|+Y)J ,
\]
where \(\sigma_0\) is a fair sign and \(Y\) uniform on \((0,1)\). On the remaining sites of the cell, taken in lexicographic consecutive pairs (there are \(L^2-36\) sites), use the two diagonal values \(g_l,g_m\) and real off-diagonal \(\sigma_0(6+\max(|g_l|,|g_m|)+Y)\). Use independent new variables on each block.

* ⟨2⟩1. Each triple addition kills its constant vector and supplies the diagonal correction. On the orthogonal plane \(iJ\) has eigenvalues \(1,-1\). The two eigenvalues there are half the trace of \(R_0\) plus or minus the square root of the squared half-difference of its two plane eigenvalues plus \((6+\|R_0\|+Y)^2\), by using a real orthonormal eigenbasis. The pair formula uses \(g_l,g_m\) and its off-diagonal in the same way. Thus each block has one eigenvalue above 6 and one below \(-6\), with continuous distributions conditional on everything except its own \(Y\).
* ⟨2⟩2. The complement norm in a cell with \(m_0=\max |g_l|\) is at most \(8m_0+18\), since \(\|R_0\|\le4(m_0+4/3)\) by the row sums of absolute values. The unbounded direct sum has the self-adjoint domain of vectors with square-summable images in the complement blocks and an unrestricted active component. Finitely supported vectors form a core by truncating the complement in cells and approximating on the bounded active subspace. All matrix elements and projections are measurable by countable expansions in the specified bases, or by the two-dimensional spectral formulas. Simplicity and absence of fixed atoms for the whole operator follow by countability, conditioning on the independent \(Y\)'s, then the independent \(Z\)'s in (8) and \(\beta\)'s in (7). Each pair has a nonzero splitting. The basis is complete by Lemma 6, so the site plateau has full mass by summing the squared column norms of the singleton projections.

⟨1⟩2. Independently in each cell conjugate the whole operator there and on incident bonds by a cell unitary \(M_c\) with the following law.
* With probability \(1/2\) take a uniform geometrical symmetry of the square cell, as an ordinary site permutation about its centre multiplied by an independent fair scalar sign.
* Otherwise take a uniform permutation of **all** the cell sites followed by independent fair site signs.

Then apply the independent uniform magnetic origin shift of §3. These signed permutations preserve the joint iid diagonal law. In particular version G has exactly the benchmark diagonal distribution. The **off-diagonal** entries depend on this field. In both versions the unitary changes act simultaneously on all components of the operator.

⟨1⟩3. The law before these operations is invariant under negative checkerboard conjugation. Each matched pair goes to its partner under \(k\mapsto k'\) with its centre energy negated, by the mirrored assignments. The \(\beta\)'s permute, the \(\eta\)'s change sign and permute, and \(D_{j'}=D_j\). The lines and the \(Z\)'s interchange under \(j\mapsto j'\) by (8). Thus each triple diagonal \(b\) changes to \(-b\), since \(\Gamma\) is scalar on the triple. Send \(g_l\) to \(-g_l\) and flip the necessary fair signs in the completion. This implements the full operation without changing the law.

* ⟨2⟩1. On the permutation-and-sign branch \(M_c\mapsto\Gamma M_c\Gamma\) preserves the site-sign law. On the geometrical branch, each signed permutation of coordinate axes preserves parity modulo two, and the translation bringing it about the cell centre changes parity by a constant. The extra scalar sign is absorbed by the independent fair scalar sign in that cell. Thus \(\Gamma M_c\Gamma\) has exactly the same joint law. The final origin translation commutes with \(\theta\) on operators. This proves checkerboard invariance.

⟨1⟩4. Cell translations act on coordinates by ordinary shifts, preserve the column laws and translate the nested offsets. The full action shifts the uniform origin modulo \(L\) with the cell carry acting on the cell data. Projective phases cancel on operators. Hence the law is magnetically covariant.

* ⟨2⟩1. At fixed physical origin the data other than the nested offset are iid columns, including the marks for all possible centres. To see ergodicity let \(F_0\) be a bounded cell-invariant variable. Approximate it within \(\delta\) in \(L^2\) by a cylinder on finitely many columns and offset bits through level \(k\), using density of the increasing finite-coordinate sigma algebras. A sufficiently large horizontal shift by a multiple of \(2^k\) preserves those bits and gives conditionally independent copies of the cylinder given the offset. Their \(L^2\) distance is at most \(2\delta\), so its expected conditional variance is at most \(2\delta^2\). Thus \(F_0\) is within \((1+\sqrt2)\delta\) of the offset functions. Let \(\delta\downarrow0\).
* ⟨2⟩2. Conditional expectations of an invariant offset function on each finite level are constant by transitivity of the two translations on that quotient. Their \(L^2\) convergence gives constancy. Finally unit translations act transitively on the physical origins. This proves ergodicity, including for the operator as a factor of the data.

⟨1⟩5. A deterministic reducing projection must commute almost surely with every singleton projection. In a cell on the permutation-and-sign branch, flipping any one of its site signs preserves the law conditional on the branch. Intersect the full-measure events for these countably many involutions. An eigenvector of (7) and a copy flipped on one of its sites there are eigenvectors of the reducing projection with inner product \(1-2/48\ne0\). They have the same eigenvalue, so their difference gives that eigenvalue on the coordinate vector. Any two given physical neighbours can fall in the same cell and in the same randomly permuted packet support there with positive probability. The resulting equality for their coordinate vectors is deterministic. Connectivity forces the projection to be zero or the identity. QED by ⟨1⟩1–5.

### 4.1 A priori velocity bounds

**Proposition 8.** For either coordinate \(X_i\), let \(Y_i\) be its lower-left cell coordinate, so that \(\|X_i-Y_i\|\le L\). Define
\[
 r=2^{1-\zeta}<1,\quad
 C_v=\frac1{8L}+\frac{24\cdot10^4 L}{2\pi w}
 +4L\left[\left(1+\frac{\mathrm e(1+\log100)}{\pi w}\right)
            \frac r{1-r}+
        \frac{8\mathrm e\log10}{\pi w}\frac r{(1-r)^2}\right].
\]
The commutator with \(Y_i\) on the finitely supported core extends with norm at most \(C_v\). In B, \(\|[X_i,K]\|\le C_v+52L\). In both versions,
\[
 \|[X_i,U_u]\|\le C_v|u|+2L,\qquad
 \left(\mathbb E\|[X_i,U_u]\psi\|^2\right)^{1/2}
 \le [C_v+2L(4+\sqrt{128 L^2/25+648})]\, |u|\,\|\psi\| .            \tag{10}
\]
The latter is for deterministic \(\psi\). In particular the site second moment is bounded by twice the squared coefficient times \(u^2\).

⟨1⟩1. It suffices to estimate the active part before the cell changes, which commute with \(Y_i\). The complement acts within cells. For (7) the only cost is at most \(LN\beta D_j U^{2/a}/L^2\le1/(8L)\), since \(N\le U^{-1/a}\). On the four lines write the operator as \(\sum_j e_j P^{(j)}\) plus the shifts of (8). Each whole-line projection has periodic analytic fibre \(bb^*\) using reflection for the row, of norm at most \(10^4\) on the strip by Lemma 5. The same holds for the checkerboard images since \(\Gamma\) acts inside the cell. Cauchy's formula at radius \(w/2\) and \(Y_i=(iL/(2\pi))\partial_i\) on cell transforms give the second term of \(C_v\), using \(\sum_j|e_j|\le12\).

⟨1⟩2. For one retained family at cycle \(n\), let \(W_n\) map its coefficient lattice isometrically to the vectors and \(Z_i'\) multiply by their centre coordinate. Then
\[
 \|Y_iW_n-W_n Z_i'\|\le L2^n
       \left[1+\frac{\mathrm e(1+\log D_n)}{\pi w}\right].             \tag{11}
\]
* ⟨2⟩1. In either Fourier coordinate the periodic unit column \(b'\) of that family has norm at most \(D_n^{|t|/w}\) at imaginary part \(t\), keeping the other coordinate real. For the upper half-strip apply the maximum principle to the scalar product with any unit vector times \(\exp(i z\log(D_n)/w)\) in that variable. Its modulus is periodic, and bounded by one on the two horizontal edges. Any larger maximum on a vertical seam would be an interior maximum by periodic extension. Use the opposite sign on the lower half. Cauchy's formula at radius \(w/[2(1+\log D_n)]\) gives derivative norm at most \(2\mathrm e(1+\log D_n)/w\).
* ⟨2⟩2. On period-cell coordinates the difference in (11) consists of the derivative of the column times the period length divided by \(2\pi\), and the internal position bounded by \(L2^n\). The centre translation cancels. This proves (11) first on finite sequences, then on the multiplication domain by closure.

⟨1⟩3. A diagonal shift on the coefficient lattice commutes with \(Z_i'\) and has norm at most \(2^{-n\zeta}/4\). Its conjugation by \(W_n\) therefore costs at most twice this norm times (11), by expanding the commutator and taking the adjoint of the difference. There are eight families per cycle. The geometric series and its first moment give the last term of \(C_v\). The shift series and its commutator both converge in norm. On finite sequences the identities hold as forms and yield vectors in the coordinate domain by testing all coordinate entries. Truncation on the coordinate domain and closedness extend the identity. This proves the claimed active bound without using an unbounded norm for the random diagonal.

⟨1⟩4. In B the whole operator has norm at most 26 by Lemma 7, giving the stated \(X_i\) bound. For either version, exponentiate the bounded active operator, whose commutator bound integrates by Duhamel to \(C_v|u|\) for \(Y_i\). The complementary correction to the unitary acts inside cells and commutes with \(Y_i\), even in G. The bounded difference \(X_i-Y_i\) gives \(2L\) directly. These imply preservation of the coordinate domain by the propagator.

* ⟨2⟩1. For the mean-square estimate commute \(X_i-Y_i\) with \(U_u-1\). The active difference has norm at most \(4|u|\). On the complement in each cell the difference has norm at most \(|u|(8m_0+18)\). Conditional on the grid, \(\mathbb E m_0^2\le L^2/25\). For a deterministic vector, sum over cells bounding each projected norm by its full cell norm, before expectation. The same reasoning applies to \((X_i-Y_i)\psi\), deterministic given the grid. Minkowski gives the second inequality of (10). Apply it at \(o\) in both coordinates. QED by ⟨1⟩1–4.


## 5. Hall calculation

**Proposition 9.** For both versions, at each cut \(E\notin\{e_j\}\) the Fermi projection has a uniform exponential envelope and
\[
 2\pi i\,\mathcal T\big(P_E[[X_1,P_E],[X_2,P_E]]\big)
       =\sum_{j:e_j<E} m_j,\quad m=(1,-1,-1,1),
 \qquad P_E=\mathbf1_{(-\infty,E)}(K).                            \tag{12}
\]
Every set at positive distance from the four energies has exponential dynamical localisation, in the stronger sense of a uniform bound on the total variation of the spectral kernel there.

⟨1⟩1. Let \(\delta>0\) be that distance. A contributing packet has \(N\le (5/(16\delta))^{1/a}\), so all its entries are within physical Manhattan distance
\(l_\delta=2L+L(5/(16\delta))^{1/a}\). The complement also has range at most \(2L\) in its spectral projections. On the four lines only levels through \(n=\max(1,\lceil\log_2(1/(4\delta))\rceil)\) can occur by (8). Thus an envelope for total variation is
\[
 (e^{\gamma_n l_\delta/2}+H_n)e^{-\gamma_n|x-y|_1/2}
\]
by Lemma 6 and the bound one on the sum of absolute products for the other orthonormal vectors. It bounds every restricted propagator.

⟨1⟩2. We record three facts about the marker, proving them for this probability space. For exponentially bounded covariant kernels all products used below have absolutely summable entries including the coordinate differences. Indeed every polynomial in a displacement is summable against its exponential envelope, as seen by differentiating \(S(c)\). The expected diagonal trace \(\mathcal T\) is cyclic by translating the intermediate site to zero. This applies also to the random grid as part of the shifted data.

* ⟨2⟩1. The marker is additive for orthogonal projections \(P_1,P_2\) of this kind. Write \(\partial_i P=[X_i,P]\), \(P_3=1-P_1-P_2\). In the trace for \(P_1\) close the product on the right by \(P_1\) and insert \(P_2+P_3\) between the derivatives since \(P_1(\partial_iP_1)P_1=0\). The ordered term through \(P_2\) becomes \(\mathcal T(P_1(\partial_1P_2)P_2(\partial_2P_2)P_1)\) by differentiating both zero products. By cyclicity it cancels the opposite order through \(P_1\) in the \(P_2\) marker. The terms through \(P_3\) give the curvature of the sum because \(P_1(\partial_iP_2)P_3=P_2(\partial_iP_1)P_3=0\), and mixed end blocks have zero trace.
* ⟨2⟩2. A projection \(P_0\) spanned by covariantly labelled orthonormal vectors \(\psi_i\), up to phases and relabelling, with uniformly exponential envelopes about their centres \(c_i\) and uniformly bounded count per centre has zero marker. The projection kernel is exponentially bounded by the convolution proof of Lemma 6. For \(Y=P_0[\partial_1P_0,\partial_2P_0]P_0\), insert the basis on the left and translate each centre to zero to obtain
\[
 \mathcal T(Y)=\mathbb E\sum_{i:c_i=o}\langle\psi_i,Y\psi_i\rangle .
\]
The initial sum is absolutely summable using \(|\psi_i(o)|\|Y\|\) and the centre bound. On a centred vector the matrix element is
\[
 \sum_l\big(\langle\psi_i,X_1\psi_l\rangle\langle\psi_l,X_2\psi_i\rangle
                -(1\leftrightarrow2)\big).
\]
Indeed \(P_0(\partial_jP_0)=-P_0 X_j(1-P_0)\), and the terms through the identity cancel by commutation of coordinates. The vectors and the exponentially bounded kernels here preserve the required coordinate domains on exponentially decaying tests. The last absolute sum is bounded by \(2\|X_1\psi_i\|\|X_2\psi_i\|\) by Bessel, uniformly at the origin. Exchange \(i,l\) and translate the new first centre to zero. Off-diagonal coordinate entries are unchanged up to cancelling phases by orthogonality, and diagonal summands are zero. The same expected sum equals its negative.
* ⟨2⟩3. Unitary changes within cells preserve the whole-line markers. To see this compute first with \(Y_i\) in place of \(X_i\). For any projection \(P_0\) as above in the sense of an exponential kernel, and \(D_i=X_i-Y_i\), cross terms vanish. Indeed block multiplication relative to \(P_0,1-P_0\) gives
\[
 \mathcal T(P_0[[D_i,P_0],[Y_j,P_0]])=-\mathcal T(D_i[Y_j,P_0])=0.
\]
The final equality holds since \(D_i\) is diagonal and the commutator has zero diagonal. The same calculation with \(D_j\) in place of \(Y_j\) applies to the purely internal term. Now the cell unitaries commute with the \(Y_i\), so they cancel by cyclicity. This argument uses only bounded commutators and bounded \(D_i\), with no separate trace of the unbounded coordinates.

⟨1⟩3. Before cell changes, one whole line of Lemma 5 has analytic periodic projection \(P_0=bb^*\) with the reflected analytic row, so its physical kernel is exponentially bounded by contour shift. Averaging the origin gives the ordinary cell trace divided by \(L^2\), since all cell residues appear equally and the magnetic translation phases cancel in diagonal products. For \(Y_i\) the two coordinates on the cell transform are \(iL/(2\pi)\) times the two derivatives. The factors \(L^2\) cancel, leaving
\[
 \frac1{2\pi i}\int_{[0,1]^2}\operatorname{tr}P_0[\partial_s P_0,\partial_v P_0]\,ds\,dv
 =\frac1{2\pi i}\int_{[0,1]^2}
 \{\partial_s(b^*\partial_v b)-\partial_v(b^*\partial_s b)\}\,ds\,dv=m .
\]
For the middle identity, expansion of \(bb^*\) gives the antisymmetric derivative product through \(1-bb^*\). The subtracted scalar products cancel by \(b^*b=1\), and the mixed derivatives on the right cancel. The horizontal-edge terms vanish by \(v\)-periodicity. The difference of the \(b^*\partial_v b\) values at \(s=1,0\) is \(2\pi i m\) by the twist. This checks both sign and normalisation in the magnetic dictionary. The two checkerboard images retain their signs because the coordinates commute with \(\Gamma\).

⟨1⟩4. To form \(P_E\), include the actual cell-confined complement below the cut, the whole lines with \(e_j<E\), and both packet vectors of each pair with \(e_j<E\). The last starting subspace is spanned by the individual packet endpoints, hence has zero marker. The complement also has zero marker by step 2.2, selecting the cell eigenvectors measurably by normalising their first nonzero projected coordinate. Each addition or removal to correct the starting subspace involves only eigenvectors with distance at least \(\delta=\min_j|E-e_j|\) from their own centre energy. These have the uniform vector envelopes of step 1 and Lemma 6, with at most \(L^2+16+8n\) vectors per centre, centring matched pairs at their lower row. More explicitly take exponent \(\gamma_n\) and prefactor \(2D_n+e^{\gamma_n l_\delta}\). Thus the correction subspaces separately have zero marker by step 2.2. Their kernels are exponentially bounded, so the remainder on removal is too. Apply additivity on the remainder and removed projection, then on the additions. This proves (12). QED by ⟨1⟩1–4.


## 6. The limiting forms and their ranks

Let \(M_c\) have the complete distribution of Lemma 7, including the scalar sign. Define
\[
 g_k(C)=\sum_{y\in\mathbb Z^2}\mathbb E_{M_c}
          \langle T_y M_c h_k,C T_y M_c h_k\rangle,\quad
 f_j=\sum_k r_j(k)g_k,\qquad
 F(s)=2\int_0^1\mathbb E_\beta\sin^2(s\beta v^{2/a})\,dv,\quad F(\infty)=1 .
                                                                    \tag{13}
\]

**Lemma 10 (observability and the one-point data).** The eight \(g_k\) are independent square-invariant states and \(g_k\circ\theta=g_{k'}\). Each dominates \(\frac12\operatorname{Tr}\) on positive probes. The \(f_j\) are independent and are precisely the four spectral fingerprints. Within a version the averaged projection measures agree for every Borel energy set across all four laws and obey the full magnetic square symmetry.

⟨1⟩1. Only finitely many translated cells meet a fixed support. Normalisation at \(P\) follows by summing the squared entries of one unit vector. Reindexing cancels every translation cocycle. The random signed-permutation branch kills distinct-site entries and gives exactly the trace functional. On the other branch the \(h_k\) are real on \(3\mathbb Z^2\) and \(e^{iq_g(y)}=1\) there. The geometrical cell permutations therefore give the full magnetic square orbit up to translations and scalar phases, since translating such a packet multiplies its entries by a common phase. Averaging over the orbit gives square invariance. The checkerboard identity follows by the sign-law transformation in Lemma 7 and \(\Gamma h_k=h_{k'}\).

⟨1⟩2. On \(|o\rangle\langle (3d,0)|,\ 1\le d\le7\), the \(k\)-dependent part of \(g_k\) is
\[
 \frac1{32}\sum_{i=0}^{7-d}(-1)^{k\cdot(i\oplus(i+d))}.
\]
Indeed the geometry branch preserving the horizontal axis has total probability \(1/4\). Each of the three rows contributes \(1/24\) times the sign, independent of reflection by reindexing. Rotating the axis gives a term independent of \(k\) because both sites must then use the same \(i\). All displacement phases cancel for this horizontal entry. Since \(i\oplus(i+d)\ge d\) as integers and \(i=0\) gives equality, after removing constants these rows are triangular in the seven nonconstant binary characters. Together with \(P\) they span the eight characters, orthogonal by summation on the binary cube. This proves independence also on real Hermitian probes by taking Hermitian parts. The \(r_j\) are independent since summing \(\sum_j u_j r_j=0\) in \(k\) gives \(\sum_j u_j=0\), after which evaluating each class gives \(u_j=0\). The claims for the \(f_j\) follow.

⟨1⟩3. In the packet spectral measure the off-diagonal entries between the two cells vanish after averaging \(\eta\). Each diagonal endpoint weight is the mean of the two eigenvalue indicators, independent of the labels conditional on \(j,U,\varepsilon,\beta\). The incident first-label marginal at fixed \(j\) is \(r_j\). With one cell origin per \(L^2\) sites, the contribution on \([e_j-\epsilon,e_j+\epsilon]\), \(0<\epsilon<1/2\), tested at \(C\), is
\[
 \frac{8}{4L^2} b_{j,\epsilon}\,f_j(C),\quad
 b_{j,\epsilon}=\mathbb E\frac12\sum_\pm
 \mathbf1_{\{|\varepsilon U/4\pm\beta D_j U^{2/a}/L^2|\le\epsilon\}} .
\]
Here \(\min(1,16\epsilon/5)\le b_{j,\epsilon}\le16\epsilon/3\) by (7). For any Borel set take the sum over \(j\) and test membership of the two actual eigenvalues instead. This proves equality of the packet averages. The four-line part has identical law. The completion uses only the triple diagonals \(b\), zero on the packet directions by Lemma 4, and otherwise determined by (8), so it too has the same law. It is absent from the small intervals. Lemma 6 bounds the remaining line contribution in absolute value by \(4(8\epsilon)^{2/\zeta}\sum_{xy}|C_{xy}|/L^2\) by positivity and stationarity of its diagonal. Since \(2/\zeta>1\), division by the site reading gives exactly the limits (13).

⟨1⟩4. Fix a Borel set. The averaged projection kernel is an ordinary real square-invariant convolution kernel supported on displacements in \(3\mathbb Z^2\).

* ⟨2⟩1. Independent cell signs kill all off-cell entries, including on the branch with independent site signs. The latter branch also kills all distinct-site entries within a cell. On the geometric branch the completion pairs have zero mean off-diagonal by their fair coupling sign, which acts by conjugation by \(\operatorname{diag}(1,-1)\). Within each other block all sites are congruent modulo three in both coordinates, including each triple, the union of the packet triples, and separately the union of the four line triples. Thus only displacements in \(3\mathbb Z^2\) survive, and magnetic origin shifts act there as ordinary shifts.
* ⟨2⟩2. The origin average gives the expected sum of the within-cell entries at a fixed displacement divided by \(L^2\), by cell stationarity. Uniform geometrical permutations make this sum invariant under every signed coordinate permutation. Inversion and Hermiticity then make it real. For signed coordinate permutations \(q_g(y)\) is either zero or \(\pm\phi y_1y_2\), with phase constant on congruence classes modulo three. Thus the magnetic phases cancel, and complex conjugation under reflections also preserves the average. QED by ⟨1⟩1–4.

**Proposition 11 (response).** At \(u=sR^2,\ s>0\), or separately at the plateau, one has
\[
 \lim_{R\to\infty}R^a L_{R,u}(B,C)
   =w_*\sum_{j=1}^4 F(D_js)\sum_{k,l}W_j(k,l)g_l(B)g_k(C).         \tag{14}
\]
Restricting both legs to \((e_j-1/2,e_j+1/2)\) keeps exactly the indicated summand. In fact for the exterior transfer probabilities from the site to any site at distance greater than \(L-1\), all four laws agree before limits. At the plateau this holds at every distance.

⟨1⟩1. For fixed probe support in \(B_b\) and \(R>4b+4L\), the complement never connects the two supports. In the packet propagator only transfers across a matched pair can connect them. At most one direction per pair contributes because \(LN>R-2b-L>2b+L\). The amplitude in the packet basis is
\[
 -i\eta\,e^{-iu(e_j+\varepsilon U/4)}\sin(u\beta D_j U^{2/a}/L^2).
\]
Distinct transfer amplitudes and the four-line term have zero cross contributions by the independent centred \(\eta\)'s. At the plateau simplicity removes cross terms, and the two atomic squared transfers total \(1/2\). The sum of products is absolutely integrable by Lemma 1. The four-line contribution for a matrix-unit pair is bounded by the geometric mean of two site tails from (9) at radius \(R-2b\), by translation and Cauchy–Schwarz. This is \(o(R^{-a})\), also for a restriction to one band.

⟨1⟩2. A source cell at \(y\) has probability \(L^{-2}\) and eight labels. The partner cell is at \(y'=y\pm(0,LN)\). At fixed label pair the two cell unitaries are independent because \(N\ge1\). Upon replacing the cutoff by \(LN>R\), the unrestricted sum of the partner quadratic forms with the translated output test gives \(g_l(B)\) by the cocycle and reindexing \(y'-x\). The source sum gives \(g_k(C)\). In this replacement the summand being extended is the **transfer square alone**.

* ⟨2⟩1. For each nonzero term \(\big||x|-LN\big|\le d=2b+2L\). For integral \(b\), each of the counts of possible source origins and appropriate output shifts is at most \((2b+L)^2\). Thus the absolute error is bounded by
\[
 \frac8{L^2}(2b+L)^4\|B\|\|C\|\Pr(|LN-R|\le d).
\]
For \(R>d+L\) the last probability is at most \(a(2d/L+2)((R-d)/L-1)^{-a-1}\), by the telescoping law \(\Pr(N\ge n)=n^{-a}\). The error vanishes after scaling.
* ⟨2⟩2. For the modified cutoff integrate over \(0<U<(\lfloor R/L\rfloor+1)^{-a}\). With \(v=(R/L)^a U\) the upper endpoint tends to 1 and the sine argument becomes \(s\beta D_j v^{2/a}\). The factors are \(8/L^2\), \(1/4\) for the energy index, \(L^a\) from scaling, and \(F(D_js)/2\) from the integral. This proves (14) with \(w_*=L^{a-2}\), including the plateau by the constant \(1/2\). The profile is positive for \(s>0\) by the continuous \(\beta\) interval. It tends to one by integrating the cosine of twice the argument on that interval for each \(v>0\), then using dominated convergence. It tends to zero as \(s\downarrow0\), so the two unequal dilations are distinct by the iteration argument of Theorem 2.

⟨1⟩3. At distinct cells the site factors have moduli independent of the packet label because the support and moduli are the same for every \(k\) within each cell. Thus site transfer probabilities agree exactly in the stated range even before scaling. At the plateau a transfer between two sites in the same cell also uses just the squared moduli of single-atom components. The same completion and four-line laws then give equality at all distances. At any fixed sites the individual-time limit equals the atomic sum. Indeed the double spectral expansion has absolute sum at most one by Cauchy–Schwarz. Off-diagonal phases from distinct active atoms average to zero by integration in an independent \(Z\) or \(\beta\), including opposite splittings of the same pair. If a complement atom occurs, integrate in its own \(Y\) first. Its two possible eigenvalues are smooth functions of \(Y\) with strictly nonzero derivative of opposite signs by Lemma 7. So is their difference in the same block. Substitution gives Fourier transforms of integrable densities even for the \(Y\)-dependent bounded projector entries. Dominated convergence on the sample and countable index space applies by the absolute sum bound. Full mass then yields fixed-radius site convergence by subtraction on the finite inside square.

⟨1⟩4. There is no neighbourhood of \(e_j\) on which exponential dynamical localisation holds. For sufficiently large \(N\) both packet eigenvalues at that index belong to the neighbourhood. Their site plateau contributes the positive coefficient \(w_*\) in the scaled tail by step 2. A uniform exponential bound on expected absolute restricted propagator entries would bound expected squares too. Ordinary time averaging at fixed sites selects the energy diagonal by bounded convergence on the product spectral measure. Summing the resulting exponential envelope contradicts the positive scaled contribution. Together with Proposition 9 this proves exactly four exceptional energies. QED by ⟨1⟩1–4.


### 6.1 Computing the ranks

**Corollary 12.** At the plateau the four ranks in the order I–IV are \(1,4,4,8\). The rank-four laws with distinct clocks have the same eigenvalue functions and the same true spectral fingerprints. Only II gives those fingerprints in (2). In III the **unique** inverse is a different set of four states.

⟨1⟩1. By Lemma 10 the evaluation map to the eight \(g_k\) coordinates is onto. Thus the rank is the matrix rank in (14). At each energy the mixed term with \(P\) gives the true \(f_j\) on the other leg by the marginals of (6). In I the total plateau matrix without its scalar prefactor is \(4pp^t\) by \(\sum_j z_j=0\). With equal clocks the time matrices are proportional. Each individual index in I has an indefinite matrix, since the coefficient matrix on \(p,z_j\) has determinant \(-1\). With different clocks the total in I has rank two and is indefinite whenever the dilates have different values, by the same argument with \(\sum_j F(D_js) z_j\ne0\), which follows from independence of the \(r_j\).

⟨1⟩2. In II the response is exactly the claimed sum of squares. In III set \(E_j=(f_j+f_{j'})/2,\ O_j=(f_j-f_{j'})/2\) for \(j=1,2\). The sum of the two matrices of a reflected pair, as a form, is
\[
 2E_j^2+4O_j^2=(E_j+\sqrt2\,O_j)^2+(E_j-\sqrt2\,O_j)^2.
\]
These four reconstructed functions are independent by invertible sum and difference within each pair. They are states since the coefficients on \(g_k\) sum to one and are at least \(p_k(15/16-\sqrt2/8)>0\). They are individually square invariant and interchanged by \(\theta\) in pairs. Hence the test of Theorem 2 passes. With distinct clocks it fixes these states uniquely, up to the listed permutations. None equals any true state by independence of the \(f_j\) and the displayed nontrivial combinations. Even at equal clocks a diagonal representation by the *true* states fails. The site marginal forces each weight to be \(w_*\), giving law II, yet the strictly nonzero sum of the added odd squares distinguishes III.

⟨1⟩3. In IV all diagonal entries are positive for every \(s>0\) and the plateau. The rank is eight with four dimensions per parity, since \(k\mapsto k'\) exchanges four pairs. Here even each energy term is positive semidefinite on signed probes. The functions in each reflected label pair have equal time-to-plateau ratios by \(r_{j'}(k')=r_j(k)\). These pencils therefore have matching parity spectra too. All the displayed limiting forms respect (1), with transposes at negative time, and are separately translation invariant by Lemma 10. Positivity on positive probes follows termwise by (6). The necessary monotonicity of \(s^{a/2}H_s\) in the positive matrix order of Lemma 1 also holds. Substituting \(v'=s^{a/2}v\) in (13) gives an increasing upper limit and nonnegative integrand, and every product of two states has a positive representing tensor matrix. QED by ⟨1⟩1–3.

### 6.2 Second moment

**Proposition 13.** For the Euclidean site moment of each construction,
\[
 \lim_{u\to+\infty} u^{-(2-a)/2}
 \sum_x |x|_2^2\mathbb E|U_u(x,o)|^2
 = 2\sum_{j=1}^4\int_0^\infty v^{-2/a}\,
          \mathbb E_\beta\sin^2(\beta D_j v^{2/a}/L^2)\,dv
 \ \in(0,\infty).                                                 \tag{15}
\]
The absence of finite range matters. For fixed \(u\ne0\) the moments of order \(q\ge a+4\) are infinite.

⟨1⟩1. The source cell contributes at most \(2L^2\). Away from that cell the squared transfer and four-line contributions add after expectation as in Proposition 11. For the latter subtract \(\sum_j e^{-iue_j}P^{(j)}\), with the cell changes understood. This operator has kernel bounded by \(8\cdot10^4 e^{-\gamma_0 |x-y|_1}\) by the strip bound and contour argument of Lemma 6. The remainder on level \(l\) has multiplier of modulus at most \(\min(2,|u|2^{-l\zeta})\). Squaring the sum of the subtracted part, the remainder through \(n\), and the rest, the tail bound becomes
\[
 3(8\cdot10^4)^2 S(\gamma_0)e^{-\gamma_0 R}
 +12 H_n^2 S(\gamma_n/2)e^{-\gamma_n R/2}
 +\frac{12}{L^2}4^{-n}\min(4,u^2 2^{-2n\zeta}) .
\]
Use the residual trace from Lemma 6 for the last term.

* ⟨2⟩1. Set \(\theta_1=(1+\zeta(2-a)/8)^{-1}\), \(n=\lfloor\theta_1\log_2 R\rfloor\) when \(R\ge2^{1/\theta_1}\). The first two terms are integrable against \(4R\,dR\) uniformly in \(u\) by the same explicit polynomial and exponential bounds as in (9). The last is at most \(48\cdot4^\zeta L^{-2}\min(R^{-2\theta_1},u^2 R^{-(2+2\zeta)\theta_1})\).
* ⟨2⟩2. By Tonelli and \(|x|_2^2\le2|x|^2\) integrate against \(4R\,dR\). Splitting the minimum at \(R=u^{1/(\theta_1\zeta)}\) costs at most
\[
 \frac{192\cdot4^\zeta}{L^2}
 \left(\frac1{2-2\theta_1}+\frac1{(2+2\zeta)\theta_1-2}\right)
 u^{(2-2\theta_1)/(\theta_1\zeta)} .
\]
Both denominators are positive, and the exponent \((2-a)/4\) is strictly subleading. Bounded radii contribute a uniform constant by the partial propagator norm.

⟨1⟩2. For the packet transfer the source probability per energy index is \(8/(4L^2)\) by the origin average. Each endpoint distribution is supported within its cell. Every Euclidean distance of the two endpoints differs from \(LN\) by at most \(\sqrt2 L\). Substitute \(v=u^{a/2}U\). At each fixed \(v>0\), the squared distance divided by \(u\) tends uniformly in the internal positions to \(L^2 v^{-2/a}\). Before the site factor, a majorant after scaling is
\[
 (1+\sqrt2)^2 L^2 v^{-2/a}
 \min\big(1,(a/(16L^2))^2 v^{4/a}\big).
\]
It is integrable since \(a<2\). Dominated convergence gives (15), with positive integral by the continuous \(\beta\) interval. For small enough \(U\) at fixed nonzero \(u\), distances are at least \(L U^{-1/a}/4\), and the sine squared is at least \((4/\pi^2)u^2(a/(64L^2))^2 U^{4/a}\) by concavity on \([0,\pi/2]\) and symmetry. The weighted integral diverges at zero for \(q\ge a+4\). QED by ⟨1⟩1–2.

**Proof of Theorem 3.**

⟨1⟩1. Lemmas 4–7 give the laws, diagonal, ergodicity and spectral type. Proposition 8 gives the two velocity estimates.

⟨1⟩2. Proposition 9 and Proposition 11 step 4 give the signed Hall jumps and exact exceptional set. Lemma 10 gives the common one-point data and independent spectral states.

⟨1⟩3. Proposition 11 gives the site and coherent limits. Corollary 12 computes the ranks and gives the false identification. Proposition 13 gives the common site second moment. QED by ⟨1⟩1–3.


## 7. A Gaussian restriction on the entire local response matrix

Return to **exactly** \(K=K_0+\lambda V,\ K_0=-A_\phi,\ \lambda=1/5\), with independent standard real Gaussian \(v_y\). We combine the rectangle representation with a local reconstruction that is uniform over the packet direction. This is a different rank from bilinear rank. For example the product of two faithful states has a positive definite rectangle on every finite support and bilinear rank one.

Fix integer \(b\ge1\), \(S=B_b\), \(d=|S|\), and a bounded energy range \([-B,B]\). At a simple atom with unit vector \(\psi_E\) write
\[
 a_y=|\psi_E(y)|^2,\qquad \chi_y=(T_y^*\psi_E)|_S,\qquad
 Q_R(I)=\mathbb E\sum_{E\in I}\sum_{|x|>R}a_o a_x.
\]
Use **me-moments**, REVIEW58 A3, for simplicity. All sums here are atomic. One may enumerate atoms by quantiles of a positive summable mixture of the site measures, taking every rational strictly inside a jump, discarding repetitions and normalising the first nonzero projected site column. This is measurable by rational cuts and shrinking intervals. Write \(Z_R^I\) for the matrix in Lemma 1 at the plateau, restricted to atoms in \(I\) and to \(S\) on both sides. Its quadratic form at a vectorised complex matrix \(F\) is
\[
 \langle F,Z_R^I F\rangle
   =\mathbb E\sum_{E\in I}\sum_{|x|>R}|\chi_x^* F\chi_o|^2,            \tag{16}
\]
by the rank-one rectangle \(\chi_x\chi_o^*\). In particular this covers arbitrary linear combinations of transfer entries.

**Theorem 14 (uniform matrix lower bound).** Put \(M=1/\sqrt{2\pi}\), \(M_0=M/\lambda\). For any \(\alpha>0\) there are explicit constants \(l,m,K_*\) below with \(l,m\) depending only on \(b\), such that for every Borel \(I\subset[-B,B]\) and \(R\ge0\),
\[
 \boxed{\quad Z_R^I\ \ge\
    \frac{[Q_{R+2l}(I)-\alpha|I|/2]_+}{4m^2K_*^4}\,1_{d^2} .\quad}     \tag{17}
\]
In particular if \(Q_{R+2l}(I_R)\ge \alpha |I_R|>0\), **every** direction on this support captures at least \(1/(8m^2K_*^4)\) times the shifted site tail. No full-mass assumption is used. Outside this regime (17) can be zero.

### 7.1 Local equations

Let \(r=2d,\ k=2(r+1),\ l=16bk^2,\ n=l^2,\ m=(2l+1)^2,\ m'=(2l+2b+1)^2\). The following proof gives all constants, using finite iterations only. Set
\[
 \delta=\min(1/2,\alpha/(8M_0)),\quad \eta=\sqrt{\delta/(18m')},\quad
 H=1+B+\lambda\sqrt{2m/\delta},\quad A=n\,n!\,H^n,\quad D=\sqrt n\,2^n H^n .
\]
Start \(u_0=d^{-1/2}\), \(u_{j+1}=u_j^n/(2n\,n!)\) for \(0\le j<d\), and set \(\tau_0=u_d^n/2,\ J=2^{3n}\). For \(0\le j\le J\) put
\[
 s_j=\frac{\delta\,\tau_j^{r+1}}{2^{r+2}(1+4M_0)^{nk}}
           \left(\frac{\eta}{4A\sqrt m}\right)^r,\quad
 \rho_j=\frac{\eta s_j}{A\sqrt m},\quad
 \tau_{j+1}=\frac{\eta s_j}{2D},\qquad K_*=A/s_J.                   \tag{18}
\]
All sequences decrease and are strictly positive. The large constants are for an analytic comparison only.

⟨1⟩1. We first establish this deterministic implication outside a bad event \(\mathcal B(E)\), at each fixed \(E\in[-B,B]\). The event depends on finitely many potentials **other than \(v_o\)**, is measurable jointly with \(E\), and has probability at most \(\delta\). For every local solution of \((K-E)\psi=0\) on \(B_l\) and simultaneously every unit vector \(f\) supported on \(S\),
\[
 |\psi(o)|\le
 K_*\Big(\sum_{z\in B_l}|\langle T_z f,\psi\rangle|^2\Big)^{1/2}
       +3\eta\|\mathbf1_{B_{l+b}}\psi\| .                           \tag{19}
\]
To begin, fix one such \(f\). In the box \(\Lambda=\{0,\ldots,l-1\}^2\) use the interior \(D_0=\{b,\ldots,l-1-b\}^2\), \(N=|D_0|\). Form \(W\) with the \(N\) fixed rows \((T_z f)^*\), \(z\in D_0\), and allow the equation rows
\[
 R_y=K_0(y,\cdot)+t_y\langle y|,\qquad y\in D_0 ,
\]
where the \(t_y\) are independent indeterminates. All rows fit in \(\Lambda\).

* ⟨2⟩1. Some \(N\)-column determinant of \(W\) has modulus at least \(\tau_0\). At least one entry of \(f\) has modulus \(\ge u_0\), so among the \(d\) intervals \([u_{j+1},u_j)\) one contains no entry modulus. Discard entries below \(u_j\). With the remaining lexicographically last site \(h\) use columns \(z+h\) in the order of the rows. The truncated matrix is triangular by lexicographic translation and its determinant modulus is at least \(u_j^N\). Each original entry differs by at most \(u_{j+1}\), and all moduli are at most one. The determinant cost is at most \(N!N u_{j+1}\le u_j^n/2\) by telescoping the products. This gives the bound.
* ⟨2⟩2. Consider all square minors containing every fixed row and any subset of equation rows, with any column set. They are multiaffine polynomials in the \(t_y\). Counting row sets, column sets and monomials gives at most \(2^{3n}\) coefficients. Thus some interval \([\tau_{j+1},\tau_j)\), \(0\le j\le J\), misses all coefficient moduli. Take the first such \(j\). Call a minor large if some coefficient has modulus at least \(\tau_j\). In every other minor all coefficients have modulus below \(\tau_{j+1}\).

⟨1⟩2. Find a common pivot \(i\) and \(k\) independent sets of equation variables, all excluding \(i\).

* ⟨2⟩1. Colour \(D_0\) independently uniformly with \(k\) colours. For one colour declare \(i\) essential if allowing its row in addition to the other rows of that colour raises the maximum number of equation rows in a large minor. The maximum exists by step 1.1. At most \(n-N\) sites **of that colour** are essential, since they must all occur in any maximising minor using that colour. Essentiality of \(i\) for that colour is independent of its own colour, by testing with and without its row. Hence the expected number of essential sites for that colour, including other colours, is at most \(k(n-N)\). The expected size of the union over colours is at most \(k^2(n-N)\le4bk^2 l=l^2/4<N\). Choose a colouring and a pivot \(i\) outside that union. Ties in finite choices may be broken lexicographically.
* ⟨2⟩2. For each colour choose a maximising large minor \(\Delta\) without \(i\). Appending row \(R_i\) and any extra column gives a minor with all coefficients below \(\tau_{j+1}\). Its coefficients of \(t_i\) show the same bound after appending the coordinate row \(\langle i|\) instead. If the original minor uses all columns no appended columns are needed. Translate \(i\) to \(o\) by the magnetic translation. It permutes columns and multiplies rows and columns by unit phases, renaming indeterminates since \(K_0\) commutes with the translations. All coefficient moduli and conclusions are unchanged. The shifted boxes fit in \(B_l\), and the \(k\) minors use disjoint equation variables excluding the origin.

⟨1⟩3. Put \(t_y=\lambda v_y-E\) on the translated rows. First exclude the event \(\max_{y\in B_l\setminus\{o\}}|v_y|>\sqrt{2m/\delta}\), of probability at most \(\delta/2\) by the second moments and a union bound, simultaneously for all choices of \(f\). On its complement, \(|t_y|\le H\). For this one \(f\), additionally exclude the event that **all** its chosen minors have modulus below \(s_j\) and the clipping bounds hold on their own variables.

* ⟨2⟩1. For a chosen minor pick a monomial of highest degree among those with coefficient at least \(\tau_j\) in modulus. Condition on the variables outside the monomial within the minor, requiring their clipping bounds. The coefficient of the selected product in the remaining variables has modulus at least \(\tau_j-2^n H^n\tau_{j+1}\ge\tau_j/2\), since all proper supersets have small coefficients.
* ⟨2⟩2. Each real \(t_y\) has density bounded by \(M_0\). For a nonzero complex \(a_1\) and arbitrary complex \(a_2\), \(\mathbb E|a_1 t_y+a_2|^{-1/2}\le(1+4M_0)|a_1|^{-1/2}\) by projecting the root onto the real axis, integrating at distance below one, then bounding the rest by one after division by \(|a_1|^{-1/2}\). Successive integration of the selected variables passes to their coefficients, using extended integrals at zero coefficients. It costs at most \((1+4M_0)^n(2/\tau_j)^{1/2}\). Dropping clipping on the variables being integrated only enlarges the bound. Markov's inequality and independence of the \(k\) disjoint sets now give extra bad probability at most
\[
 (1+4M_0)^{nk}(2s_j/\tau_j)^{k/2}
       \le \frac{\delta}{2^{r+1}}\rho_j^r .
\]
The last inequality uses \(k/2=r+1\) and (18). All events refer to fixed energy and to the Gaussian variables off the pivot.

⟨1⟩4. On the good event solve on the columns of a minor of modulus \(\ge s_j\) to represent \(\langle o|\) by its rows. The coefficient vector has Euclidean norm at most \(A/s_j\) by the determinant expansion and Cramer's rule. On every omitted column the error is the appended coordinate determinant divided by the original determinant by elimination. Its absolute value is at most \(2^n H^n\tau_{j+1}/s_j\), so the entire error row has norm at most \(\eta/2\). Equation rows vanish on a solution. This proves (19) for the selected direction with \(A/s_j\) and \(\eta/2\) replacing \(K_*,3\eta\).

* ⟨2⟩1. To obtain simultaneity, classify every unit vector \(f\) by its first empty coefficient interval in step 1.2. In increasing order of \(j\) pack open Euclidean balls of radius \(\rho_j\) centred on that class, disjoint from all earlier balls and each other, until no further ball of that class can be added. This terminates in finitely many choices since the radii have a positive minimum and the balls lie in the radius-two ball of real dimension \(r\). Fix any such deterministic choices, independently of the potentials and energy.
* ⟨2⟩2. The sum of the \(r\)-th powers of the radii is at most \(2^r\) by volume. Exclude the union of the extra bad events of the chosen centres, of probability at most \(\delta/2\). With the common clipping exclusion this defines \(\mathcal B(E)\). Any unchosen vector is within \(2\rho_j\) of a centre of at least its own radius by the packing order. Using the centre's estimate changes the norm of the packet readings by at most \(2\rho_j\sqrt m\|\mathbf1_{B_{l+b}}\psi\|\), by Cauchy–Schwarz. After multiplication by \(A/s_j\) this costs \(2\eta\) times that local norm. This proves (19), since \(A/s_j\le K_*\).

### 7.2 From one-site averaging to the two-endpoint matrix

⟨1⟩5. For a fixed atom put \(G_y=\sum_{z\in B_l}\chi_{y+z}\chi_{y+z}^*\). Let \(\mathcal B_y\) be the translated bad event with pivot \(y\). Step 4 applied to the translated eigenvector and all unit \(f\), with the translation phases cancelling in squares, gives
\[
 G_y\ge \frac{[a_y-h_y]_+}{2K_*^2}1_d,\qquad
 h_y=18\eta^2\|\mathbf1_{y+B_{l+b}}\psi_E\|^2+\mathbf1_{\mathcal B_y(E)}a_y .
\]
Indeed square (19) using twice the sum of squares. On the bad event the lower bound is zero. By conditional spectral averaging in \(v_o\), **me-spectral**, REVIEW58 A1,
\[
 \mathbb E\sum_{E\in I} h_o
 \le M_0 |I|(18\eta^2m'+\delta)=2M_0\delta |I|.
\]
For the first term use stationarity and the full spectral measure to bound the atomic part. For the second, the conditional mean of the full site measure is dominated by \(M_0\,dE\) simultaneously on all Borel sets, by first taking a countable interval generator and extending by regularity. It therefore applies to the jointly measurable indicator depending only on the other variables and \(E\). This is where omitting the pivot equation is essential.

⟨1⟩6. Sum \(\operatorname{tr}(G_x F G_o F^*)\) over \(|x|>R+2l\), atoms in \(I\), and expectation. Expanding the two sums in \(G\) and translating the initial centre to zero gives at most \(m^2\langle F,Z_R^I F\rangle\) by (16) and the triangle inequality for the changed separation. On the other hand each term dominates
\[
 \frac{\|F\|_{\rm HS}^2}{4K_*^4}
       (a_o a_x-h_o a_x-a_o h_x)
\]
by the two matrix lower bounds and positivity. Each error after summation costs at most \(\mathbb E\sum_{E\in I} h_o\), using \(\sum_x a_x=1\) and translation and reversal for the second. All rearrangements on nonnegative terms use Tonelli. The total loss is at most \(4M_0\delta |I|\le\alpha |I|/2\). Positivity restores the positive part in (17). QED by ⟨1⟩1–6.


### 7.3 Instantaneous comparison on one short energy interval

**Corollary 15.** For any interval \(I\subset[-B,B]\) of length \(h\) and any \(u\in\mathbb R\), use \(D_u=U_u\mathsf P_I\) on both legs. Write \(q_R^{g,f}\) for the corresponding response on local unit packets \(P_g,P_f\) in \(S\), and \(q_R=q_R^{o,o}\) for the site. Keep \(l,m\) as in Theorem 14, and set
\[
 A_1=2m K_*(\alpha)^2,\qquad
 A_2=2m K_*\big(\alpha/(A_1d)\big)^2
\]
where the argument selects the tolerance in (18). Uniformly over these packets and times,
\[
 q_{R+2l}\ \le\ A_1 A_2 q_R^{g,f}
       +\frac{\alpha h}{2}+\frac{M_0 h^3}{4}(A_1+A_1d A_2).           \tag{20}
\]
Thus on shrinking intervals carrying site response at least \(\alpha h\) at the shifted radius, there is a uniform positive lower bound \(q_R^{g,f}\ge\alpha h/(4A_1 A_2)\) when \(M_0h^2(A_1+A_1 d A_2)\le\alpha\). No time average occurs here.

⟨1⟩1. At the deterministic midpoint \(c\) the proof of (19) applies to any \(v\in\operatorname{Dom}K\) if its packet square sum under the radical is augmented by \(\sum_{z\in B_l}|((K-c)v)(z)|^2\). Indeed keep the equation-row terms in the same coefficient vector in step 4, before Cauchy–Schwarz. This does not change \(K_*\) or the packing error. Upon squaring, use twice the sum of squares plus the bad-event term \(\mathbf1_{\mathcal B(c)}|v(o)|^2\) as in step 5.

⟨1⟩2. Take \(v=D_u f\), sum the translated inequalities over \(|x|>R+l\) at pivot \(x\), then take expectation. The range of \(D_u\) is in the domain since \(I\) is bounded. Write \(d_f\) for the number of sites in the support of \(f\), and use a tolerance \(\beta_0\) in (18). For \(A'=2mK_*(\beta_0)^2\) this gives
\[
 q_{R+l}^{o,f}\le A' q_R^{g,f}+
        d_f\big(\beta_0 h/4 + M_0 A' h^3/4\big).
\]

* ⟨2⟩1. The packet sum costs at most \(m q_R^{g,f}\) before its factor \(2K_*^2\). The equation sum costs at most \(m h^2\mathbb E\|\mathsf P_I f\|^2/4\) by spectral calculus, with \(\mathbb E\|\mathsf P_I f\|^2\le d_f M_0 h\) by the trace bound on the support. The local norm error costs at most \(18\eta^2 m' d_f M_0 h\).
* ⟨2⟩2. For the bad-event sum use \(|(D_u f)(x)|^2\le\sum_{y\in\operatorname{supp}f}|D_u(x,y)|^2\), extend \(x\) to the plane and translate \(x\) to zero. For each \(y\) this gives \(\mathbb E\mathbf1_{\mathcal B(c)}\|D_u^*|o\rangle\|^2=\mathbb E\mathbf1_{\mathcal B(c)}\mu_o(I)\le\delta M_0h\), by the unused Gaussian. Together both errors cost at most \(2\delta d_f M_0 h\le\beta_0 d_f h/4\).

⟨1⟩3. First use the last inequality of step 2 for the reversed propagator with site input at radius \(R+l\), tolerance \(\alpha\), and output \(f\). Trace adjunction and reversal of \(x\) turn this into \(q_{R+l}^{o,f}\) for the original propagator. Then apply step 2 at radius \(R\) with tolerance \(\alpha/(A_1d)\). This yields (20) and the stated lower bound. QED by ⟨1⟩1–3.

**Scope.** These estimates use independent variables in actual nearest-neighbour eigenvalue equations. Version G of Theorem 3 has the right diagonal law but its equation rows also depend on the neighbouring variables through the hopping. The proof of (19) does not transfer. Conversely a positive definite \(Z_R^I\) does not certify high bilinear rank, and (20) does not give a lower bound for a coherent sum of amplitudes from several separated intervals.


## 8. An identification route and a test of its necessity

There are two different questions about the inverse (3). Does the response have that decomposition? Are its states the actual energy fingerprints? The following estimate addresses the second question without taking independence of the two ends as an input.

Write \(\|C\|_e=\sum_{ij}|C_{ij}|\), \(b(C)=2\sum_{ij}|i|_1|C_{ij}|\), \(Q(C)=\sum_x C_x\). Each matrix unit sums to a phased shift of norm one, so the sum converges strongly and \(\|Q(C)\|\le\|C\|_e\), also for sums over arbitrary displacement subsets. For an energy interval \(I\) with \(\mu_I=\mathcal T(\mathsf P_I)>0\) put
\[
 f_I(C)=\frac{\mathbb E\operatorname{Tr}(C\mathsf P_I)}{\mu_I},
 \quad X=Q(C)-f_I(C)1,\quad X_w=\int_0^T w(v)U_v X U_v^*\,dv,\quad
 V_I(C)=\mathcal T(\mathsf P_I X_w^*X_w),                             \tag{21}
\]
where \(w\) is a probability density symmetric about \(T/2\), supported in \([0,T]\). Each spectral reading is a state with \(|f_I(C)|\le\|C\|_e\) by positivity and unit site diagonals.

**Lemma 16 (one averaged operator).** At the actual benchmark let \(C^\Lambda=N^{-2}\sum_{y\in\Lambda} C_y\), \(\Lambda=\{0,\ldots,N-1\}^2\). For any norm-one bounded test \(Y\) the modulus of
\[
 \int w(v)\mathbb E\operatorname{Tr}
 Y U_{u+v}\mathsf P_I [C^\Lambda-f_I(C)P^\Lambda]\mathsf P_I U_{u+v}^*\,dv
\]
is bounded, at every \(u\), by
\[
 \mathcal E_I(C)=\sqrt{\mu_I V_I(C)}
                +\frac{\mu_I}{N}\big(b(C)+8T\|X\|\big).              \tag{22}
\]
The bound holds for reversed times and for the restricted atomic map. Replacing \(f_I(C)\) by a real constant \(c\) in (21) increases \(V_I(C)\) by exactly \(\mu_I(c-f_I(C))^2\).

⟨1⟩1. By covariance \(\mathcal T(\mathsf P_I Q(C))=\mathbb E\operatorname{Tr}(C\mathsf P_I)\). On \(E_{ij}\) only the translate by \(-j\) acts on \(|o\rangle\) in \(Q(E_{ij})\), cancelling the translated projection phase in expectation. The trace per site is cyclic on bounded covariant operators by translation and Cauchy–Schwarz on the expected row and column sums of squares, as in **me-spectral**, REVIEW58 A1. Thus \(\mathcal T(\mathsf P_I X_w)=0\), proving the minimisation identity by expansion. Reversing \(v\) conjugates the average by \(U_{-T}\) by symmetry of \(w\), leaving the variance unchanged.

⟨1⟩2. Bound the expected trace norm after the \(v\)-average and projections, discarding the outer \(U_u\). The averages of bounded operators are strong integrals by strong continuity. Those involving finite-rank factors are trace-norm integrals by approximation and boundedness. Replace the bracket by \(N^{-2}M_\Lambda X\), where \(M_\Lambda\) is multiplication by the square indicator. For \(E_{ij}\) the translate conditions \(y\in\Lambda\) and \(i+y\in\Lambda\) differ on at most \(2N|i|_1\) indices. Each projected evolved unit has expected trace norm at most \(\mu_I\) by Cauchy–Schwarz on its two projected site norms. The \(P\) term is exact. This costs the first boundary term in (22).

⟨1⟩3. Move \(M_\Lambda\) past \(U_v\). The commutator \([K,M_\Lambda]\) has \(8N\) directed boundary bonds of modulus one. Duhamel follows by differentiating \(U_{v-t} M_\Lambda U_t\) on the diagonal domain and extending by boundedness. For a bond \(|x\rangle\langle y|\) the two projected vector norms in the trace norm product are \(\|\mathsf P_I U_{v-t}\delta_x\|\) and \(\|\mathsf P_I U_v X^*U_t^*\delta_y\|\). Their expected squares are \(\mu_I\) and \(\mathcal T(\mathsf P_I X^*X)\le\mu_I\|X\|^2\), respectively, by cyclicity and the covariance of \(Q(C)\). Integration over at most \(T\) and division by \(N^2\) give the second boundary term.

⟨1⟩4. Factor the remainder as \(N^{-2}(\mathsf P_I M_\Lambda)(M_\Lambda X_w\mathsf P_I)\). The expected squared Hilbert–Schmidt norms of the two factors inside parentheses are \(N^2\mu_I,N^2 V_I(C)\) by summing site diagonals and cyclicity. Cauchy–Schwarz and the trace norm product bound give (22). For the atomic version apply the sample pinching to the projected averaged operator. It contracts trace norm because each finite sum of block trace norms is bounded by the initial norm by duality against the direct sum of the polar tests. The series thus converges in trace norm, and every time phase cancels on each block. This proves both versions. QED by ⟨1⟩1–4.

**Theorem 17 (conditional spectral identification).** Take integer \(R\to\infty\) and four shrinking intervals \(I_{j,R}\) centred at prescribed \(-E_2,-E_1,E_1,E_2\), \(0<E_1<E_2\), equal widths within each reflected pair, nested in \(R\), and \(R^a|I_{j,R}\setminus I_{j,R+1}|\to0\). For the plateau and one positive time ratio \(s_0\) make the following assumptions, with \(0<a<2\).

* At time use \(u=s_0R^2+v\), where \(v\) is a sum of \(k_0\) independent uniforms on \([0,T/k_0]\) with density \(w\) for the sum, \(1\le T\le s_0R\), \(R^a/T^{k_0}\to0\), \(k_0\) fixed. At the plateau use the same \(w\) only in (21). Use \(N=N_R\to\infty,\ N=o(R)\). Denote by \(L_R^j\) the restricted response, time-averaged as indicated or atomically pinched on \(I_{j,R}\). Write \(b_R^j=L_R^j(P,P)\).
* Assume \(R^a b_R^j\) have finite limits at both observations, positive at the plateau. The two time-to-plateau ratios for the two reflected pairs differ. Assume each restricted site shell \(R-3N<|x|\le R+3N\) has mass \(o(R^{-a})\). Assume the site response with both legs restricted to the complement of the four intervals beyond \(R-3N\) is \(o(R^{-a})\). Hold the intervals and clock fixed when changing the radius for these tests.
* For every interval, writing \(I=I_{j,R}\), suppose
\[
 R^a\mu_I(1+T)/N\longrightarrow0,\qquad
 R^{2a}\mu_I V_I(C)\longrightarrow0
 \quad\text{for each fixed Hermitian local }C .                     \tag{23}
\]
* The two total scaled responses converge entrywise on all fixed probes and the plateau has a nonzero four-by-four minor. For the time observation one may instead assume convergence of the instantaneous scaled response along **all real radii** at \(s_0\).

Then the ordinary shrinking-interval ratios of PLAN exist at **all four designated energies**, are independent, and are precisely the inverse states (3) up to paired order. The same states give the formula at any additional time satisfying the corresponding scalar, separation and fluctuation hypotheses, with the time limit interpreted as above. Existence of a common dilated profile is an additional scalar test.

⟨1⟩1. Separate the bands. At the plateau the cross terms are absent. In the time average, for each pair of ordered intervals separated by at least \(\Delta>0\) the cross term on a pair of matrix units has modulus at most \((2k_0/(T\Delta))^{k_0}\), independent of volume. A fixed \(\Delta\) exists for all sufficiently large \(R\).

* ⟨2⟩1. If \(I\) is below \(c\) and \(J\) above \(c+\Delta\), for bounded \(Y\) the weak integral
\[
 Z=\int_0^\infty e^{t(K-c)}\mathsf P_I Y\mathsf P_J e^{-t(K-c)}\,dt
\]
has norm at most \(\|Y\|/\Delta\) by the restricted spectral bounds. Differentiating matrix elements on domain vectors and integrating gives \(KZ-ZK=-\mathsf P_I Y\mathsf P_J\) as forms. Therefore averaging the conjugated block over time length \(T/k_0\) costs at most \(2k_0\|Y\|/(T\Delta)\) by integration of the conjugated \(Z\) derivative. The average remains in the same block, so repeat \(k_0\) times. Reverse order follows by adjoints. The test \(Y=\sum_{|x|>R}B_x\) has norm at most one for a unit, and the input unit has trace norm one. Summing the twelve ordered cross estimates gives \(o(R^{-a})\).
* ⟨2⟩2. Removing the complement costs \(o(R^{-a})\) by Cauchy–Schwarz between its own site tails and each retained site tail, including their bounded shifts, under the averaging probability. The hypotheses bound the former by \(o(R^{-a})\) and the latter by \(O(R^{-a})\). Absolute summation is as in Lemma 1. This proves the total is \(\sum_j L_R^j+o(R^{-a})\) on each fixed pair.

⟨1⟩2. In \(L_R^j(B,C)\) replace \(B,C\) by \(B^\Lambda,C^\Lambda\). Their relative shift is at most \(N\) and the fixed supports are eventually of radius smaller than \(N\). Lemma 1's mask bound for the restricted rectangle and the shell hypothesis give \(o(R^{-a})\). Lemma 16 now replaces \(C^\Lambda\) by \(f_I(C)P^\Lambda\) and \(B^\Lambda\) by \(f_I(B)P^\Lambda\), with total error at most
\(\|B\|_e\mathcal E_I(C)+|f_I(C)|\mathcal E_I(B)\).
Indeed the other leg has test norm at most its entry norm, and swapping the legs reverses time by trace adjunction and covariance. The errors vanish at the scaled order by (23), since \(\|X\|\le2\|C\|_e\). Undo the site averaging by the same shell estimate. Hence at both observations
\[
 L_R(B,C)=\sum_j b_R^j f_{I_{j,R}}(B) f_{I_{j,R}}(C)+o(R^{-a}).         \tag{24}
\]

⟨1⟩3. For the real-radius instantaneous hypothesis put \(R'=\sqrt{R^2+v/s_0}\). For integer \(R\), \(0\le v\le T\), one has \(R\le R'<R+1\), so the cutoff is exactly unchanged. Convergence on the entire real ray gives convergence of the averaged full left side after scaling since \(R'/R\to1\) uniformly. This identifies the instantaneous **limit**. It makes no equality assertion between an individual filtered response and its average.

⟨1⟩4. By positivity and unit diagonals every spectral ratio is bounded by one on matrix units. Extract along any subsequence further joint limits of the four states by countability. The nonzero minor forces the four resulting states to be independent by (24). Opposite intervals have \(\theta\)-related states and identical scalar responses even before limits by adjunction and checkerboard symmetry with reflected energy. Thus Theorem 2 at the separating time fixes the unordered four states. Each labelled sequence has accumulation points in this finite set.

* ⟨2⟩1. For nested intervals \(I'\subset I\) of positive mass, additivity and the entry bound give
\[
 |f_I(C)-f_{I'}(C)|\le 2\|C\|_e\,M_0|I\setminus I'|/\mu_I .
\]
Here **me-spectral**, REVIEW58 A1, bounds the mass of the difference. The denominator is eventually bounded below by the restricted atomic tail \(b_R^j\) at the plateau, hence by a positive constant times \(R^{-a}\). Therefore consecutive increments tend to zero in the metric of entry convergence, for example the sum of the absolute unit discrepancies truncated at one with weights \(2^{-h}\) on an enumeration \(h\ge1\).
* ⟨2⟩2. In a compact metric space a sequence with finitely many accumulation points and vanishing increments converges. Eventually it lies in the union of balls of radii less than a quarter of the minimum separation, and increments are too small to jump between these balls. A singleton accumulation set needs no separation argument. Compactness here follows by the same diagonal extraction and closure of positivity. Finally bracket every intermediate radius by two successive chosen radii. Its mass is positive by inclusion of the smaller interval, and the same inequality gives convergence over the entire continuum of radii.

⟨1⟩5. Substituting these labelled limits into (24) proves the stated identification. At any further qualifying time (24) and bounded scaled site coefficients supply the same states, with the same real-radius interpretation if instantaneous convergence is given. QED by ⟨1⟩1–5.


**Proposition 18 (a sufficient fluctuation test can reject the correct answer).** In all four constructions, for \(C=(|o\rangle\langle(21,0)|+|(21,0)\rangle\langle o|)/2\), \(I=[e_j-\epsilon,e_j+\epsilon]\), and **any** choices of averaging probabilities in (21),
\[
 \liminf_{\epsilon\downarrow0}\ \frac{V_I(C)}{\mu_I}
       \ge \frac7{65536}.                                         \tag{25}
\]
This includes law II with the true rank-four formula. The assertion concerns the variance test itself. It does not assert the remaining size and shell conditions of Theorem 17.

⟨1⟩1. By cyclicity the variance is \(\mathcal T(X_w\mathsf P_I X_w^*)\). Expand this diagonal in the complete eigenbasis, a nonnegative sum. For the packet vectors assign half the term to each of their two cell origins, translate each origin to zero, then sum over the translated site. This counts half of \(\|X_w\psi_E\|^2\) per incident packet eigenvector at the origin when \(E\in I\), after expectation. Indeed the assignment is translation covariant up to phases, and Tonelli applies. The squared norm dominates \(|\langle\psi_E,X\psi_E\rangle|^2\) since time conjugation does not change the eigenvector diagonal. Discard all nonpacket terms.

⟨1⟩2. The operator \(Q(C)\) is the half-sum of ordinary horizontal shifts by \(\pm21\), so it has no entries between the two cells of a vertical pair. For \(k=l\), conditional on the packet variables the mean over the cell changes of its expectation in either eigenvector is \(g_k(C)=(-1)^{k\cdot7}/32\) by Lemma 10, with no vertical term at \(d=7\). The eigenvalues are unaffected by the cell changes. Jensen's inequality thus gives squared lower bound \((g_k(C)-f_I(C))^2\). The random origin does not affect the test because \(Q(C)\) is invariant under the magnetic translations.

⟨1⟩3. Each \(W_j(k,k)\) in (6) is at least \(7/512\). Since the signs of \(g_k(C)\) are balanced, for any real \(c\)
\[
 \sum_k W_j(k,k)(g_k(C)-c)^2\ge(7/512)\,8/32^2=7/65536.
\]
The two halves of the eigenvalue indicators contribute exactly the factor \(b_{j,\epsilon}\) of Lemma 10. Consequently the variance is at least \((2/L^2)b_{j,\epsilon}\cdot7/65536\), while \(\mu_I=(2/L^2)b_{j,\epsilon}+o(\epsilon)\) and \(b_{j,\epsilon}\ge16\epsilon/5\) for small \(\epsilon\). This proves (25). QED by ⟨1⟩1–3.

## 9. Status and the remaining estimate

**Unconditional at the benchmark, unrefereed.** Lemma 1, (17), (20) and (22) hold without full mass, with the atomic and instantaneous quantities distinguished. Formula (17) controls the entire local matrix including non-product directions. Formula (20) applies at a single time after restriction to one energy interval. Neither implies a lower bound for a signed bilinear eigenvalue. The benchmark has no random hopping. Substituting its Gaussian diagonal into the auxiliary construction without the compensating off-diagonal terms would destroy the construction.

**What fails in the larger class.** Compared with **mw-obstruction**, REVIEW58 A16, Theorem 3 holds the full one-point measure, the isolated simple jumps, the leading time profile and the one-leg marks fixed while changing rank. It gives up the clean Hofstadter projections. The leading forms obey the magnetic square action in Lemma 1 even though the microscopic law is anisotropic. Projection of the carrier to scalar lattice sites leaves no common deterministic reduction. These facts do not put the example in a universality class defined by a specific microscopic locality or mixing hypothesis. In particular (10) is a velocity bound, not a finite-range propagation estimate. The high moments in Proposition 13 distinguish the constructions from nearest-neighbour hopping.

**The smallest rank question after the scalar and one-leg inputs.** At the plateau, given positive scalar tails \(q_{j,R}=Q_R(I_{j,R})\), the correct two normalised marginal limits \(f_j\), and negligible remainder, the remaining per-energy estimate is
\[
 |L^{I_{j,R}}_{R,\infty}(C-f_j(C)P,C-f_j(C)P)|=o(q_{j,R})
 \qquad\text{for each fixed Hermitian local }C .                     \tag{26}
\]
Here the restriction is to atoms in the indicated interval. Symmetry and polarisation give all mixed centred terms, so (5) gives the precise necessity and sufficiency for separate identification. For the total form only the weighted cancellation is needed. Law I shows how information can be lost, IV how an additional shared mark can survive, and III how even an apparently unique reconstruction can fail spectral identification. The last condition in (23) offers a stronger one-operator route, conditional on the other size, clock and separation hypotheses. By linearity and the column norm triangle inequality it suffices there to use the real and imaginary Hermitian parts of \(E_{zo}\) for each fixed displacement \(z\), since \(Q\) and \(f_I\) are translation invariant. Proposition 18 warns against treating that route as necessary. The actual scalar tails, (26), and the corresponding instantaneous signed control remain open.
