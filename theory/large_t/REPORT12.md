# Spatial decay of the half-plane probability at fixed disorder

## 1. Summary

1. **PROVED.** For every Gaussian square lattice with \(h=J/\sigma>0\) and every fixed \(\eta>0\), the actual full-lattice Abel probability has a spatial rate
   \[
   r_{\rm A}(h,\eta)=\lim_{d\to\infty}-d^{-1}\log Q_d^{\rm A}(\eta)
     =\sup_{n\ge1}-{2\over n}\log(D Z_n).
   \tag{1}
   \]
   The finite-length slab functional \(Z_n\) and interface constant \(D\) are specified in §3. The sequence \(D Z_n\) is submultiplicative. The rate is also the minimum over real energies of the spatial rate for the squared Green function at height \(\eta\), as in (9a). With \(a=\log(1+\eta/(8h))\), \(q=h^{-1}\sqrt{1+(2h+\eta)^2+\eta^2}\), the rate belongs to \([2a,2\operatorname{arsinh}(q/2)]\). This establishes the existence conclusion of `t-next` (a), including the simulable disorder range. In the compact positive log-time regime of `t-rate` (a), its error bound \(\ell^{-1/64}\) now applies to a single Abel rate.
2. **PROVED.** The function \(r_{\rm A}(h,\eta)\) is nondecreasing and concave in the width. Write \(r_{\rm A,0}(h)=\inf_{\eta>0} r_{\rm A}(h,\eta)\). At \(0<h\le1/11.85\),
   \[
   r_-(h)\le r_+(h)\le r_{\rm A,0}(h)
      \le 2\operatorname{arsinh}\!\left({\sqrt{1+4h^2}\over2h}\right).
   \tag{2}
   \]
   Equation (12) gives the finite-distance comparison with the plateau. Its dimension factor is polynomial in \(d\), and both additive errors can be made superexponential in \(d\) at each fixed \(h,\eta\).
3. **PROVED.** At \(\log\ell\ge10000\), put \(b_*=4Mh\ell\) and \(m=\lfloor\sqrt\ell/(100\log\ell)\rfloor\). Then
   \[
   -\log b_*-{20\log\ell\over m+2}
   \ \le\ r_-\ \le\ r_+\ \le\ r_{\rm A,0}
   \ \le\ -\log b_*+{16\over\sqrt\ell}.
   \tag{3}
   \]
   The width is at most \([2000(\log\ell)^2+16]/\sqrt\ell=o(\ell^{-k})\) for every \(k<1/2\), for example \(k=2/5\). Both endpoints improve on `b-bracket` in its proved range. Different lengths are appropriate for the square used to bound the population above and the strip used to bound it below.
4. **REFUTED (abstract implication).** Section 7 constructs monotone spatial tails with Abel rates \(2+2\eta\), recovery of each fixed-distance plateau at zero width, and plateau spatial envelopes 1 and 2. Thus taking the width limit in (1) needs an additional lattice estimate to identify a plateau rate.
5. **CONJECTURE (75% subjective).** At \(0<h\le e^{-6}\), the plateau envelopes agree. Their equality, and equality to \(r_{\rm A,0}\), remain open. The distance limit in (1) is taken before the width limit in (2). All PROVED labels above designate proofs in this report pending independent review.

## 2. Notation

We use the dictionary, including \(Q_d(\infty)\) for the plateau of \(x_1\ge d\), \(o=(0,0)\), and \(r_-,r_+\) for its spatial liminf and limsup. All evolutions below use dimensionless time \(u=\sigma t\) and the self-adjoint operator \(\widetilde H=\operatorname{diag}(v)-hA\). Restrictions have open boundary. The bounded hopping perturbation of the real diagonal is self-adjoint on the diagonal domain, also on each infinite strip or half-plane used below.

| Local notation | Meaning or dictionary convention |
|---|---|
| \(b_*\) | The dictionary base \(4Mh\ell\). |
| \(Q_d^{\rm A}(\eta)\) | \(2\eta\int_0^\infty e^{-2\eta u} Q_d(u/\sigma)\,du\), as in `t-rate`. |
| \(S_n,\mathcal T_n,P_n^{\rm slab}\) | The slab with \(n\) columns, its boundary-to-boundary resolvent block, and its Abel mass on its last column. A slab of \(n\) columns spans distance \(n-1\). |
| \(Z_n\) | A mixed norm of the slab resolvent at fixed width. The subscript counts columns, distinct from the soft step width indexed by disorder. |
| \(m,p\) in §5 | Auxiliary parameters of two separate local estimates, reselected from the proofs of REPORT10. Both are fixed as \(d\) grows. |

## 3. Fixed positive width

**Statement.** Equation (1) and the upper and lower bounds in Summary 1 hold at every \(h,\eta>0\).

⟨1⟩1. **Two norms of a single Green function.** Write \(S_n=[1,n]\times\mathbb Z\) with the horizontal interval restricted to integers. Identify every column with \(\ell^2(\mathbb Z)\). Write \(G_{j,k}\) for its column blocks at \(z=E+i\eta\), and set \(\mathcal T_n=G^{S_n}_{n,1}\). With \(d\nu=dE/(\pi\eta)\) put
\[
 \phi_n(y,E)=\eta\big(\mathbb E|\mathcal T_n(y,0)|^2\big)^{1/2},\quad
 b_n(y)=\max\{\|\phi_n(y,\cdot)\|_{L^\infty},\|\phi_n(y,\cdot)\|_{L^2(\nu)}\},
 \quad Z_n=\sum_y b_n(y).
 \tag{4}
\]
Set \(P_n^{\rm slab}=\sum_y\|\phi_n(y,\cdot)\|_2^2\), using \(\nu\) for every energy 2-norm. For any orthogonal site projection \(P\) and source \(e\) of norm one, Plancherel for the one-sided transform \(G(z)e=i\int_0^\infty e^{izu}e^{-iu\widetilde H}e\,du\) gives
\[
 \int\|\eta PG(E+i\eta)e\|^2d\nu
    =2\eta\int_0^\infty e^{-2\eta u}\|Pe^{-iu\widetilde H}e\|^2du .
 \tag{5}
\]
Tonelli passes through the disorder expectation. In particular \(P_n^{\rm slab}\le1\).

⟨1⟩2. **A summable bound uniform in energy and in the realized interface.** If \(w(x)\) is bounded real, is zero at the source, and changes by at most \(a=\log(1+\eta/(8h))\) across any edge, conjugation by \(e^w\) changes the Hamiltonian by an operator of norm at most \(4h(e^a-1)=\eta/2\). Both absolute row and column sums of the difference obey this bound. The diagonal commutes with the weight. The interaction-picture integral inequality for the perturbed evolution gives \(\|e^w e^{-iu\widetilde H} e^{-w}\|\le e^{\eta u/2}\) (iteration bounds the term of order \(j\) by \((\eta u/2)^j/j!\)). Thus the weighted resolvent applied to the source has norm at most \(2/\eta\), by integration, and its normalized energy 2-norm at most \(\sqrt2\), by (5) with the weight included. Truncate a distance weight at any integer and increase that integer, using monotone convergence for squared norms. Using vertical distance gives \(b_n(y)\le2e^{-a|y|}\). Using distance from the origin gives \(Q_d^{\rm A}(\eta)\le2e^{-2ad}\). These arguments hold on arbitrary induced graphs.

⟨1⟩3. **Joining slabs costs one summable interface.** Put
\[
 D={h\over\eta}\left(1+{2h\over\eta}{1+e^{-a}\over1-e^{-a}}\right).
 \tag{6}
\]
Then \(Z_{i+j}\le D Z_iZ_j\) for every \(i,j\ge1\). Indeed, cut the joined slab into left and right slabs with neighboring boundary columns \(c,c+1\), where \(c=i\). Denote their boundary-to-boundary blocks by \(T_L,T_R\) in left-to-right transmission order. Expanding the resolvent of the joined slab against the disconnected one on the left gives \(\mathcal T_{i+j}=hT_R G_{c,1}\). Expanding on the right in the latter block gives
\[
 \mathcal T_{i+j}=hT_R(I+hG_{c,c+1})T_L .
 \tag{7}
\]
For normalized factors \(\eta T_R,\eta T_L\), the middle kernel is bounded in absolute value by the deterministic convolution kernel
\(k(v)=(h/\eta)[\mathbf1_{v=0}+(2h/\eta)e^{-a|v|}]\), by ⟨1⟩2. At fixed \(E\), Minkowski in disorder gives
\(\phi_{i+j}(y,E)\le\sum_{v,w} \phi_j(y-v,E) k(v-w) \phi_i(w,E)\).
Here the two squared moments factor because the outer blocks are in disjoint slabs, and vertical translation invariance centers the right block. The random middle block has already been bounded pointwise. Absolute convergence follows from ⟨1⟩2. For each product of the two remaining functions both its energy sup norm and its energy 2-norm are bounded by the product of their mixed norms (use one sup norm in the 2-norm estimate). The triangle inequality and summation over \(y\) give the assertion since \(\sum k=D\).

⟨1⟩4. **An exponential floor on the slab mass.** Define
\[
 q=h^{-1}\sqrt{1+(2h+\eta)^2+\eta^2},\qquad
 K=(q+\sqrt{q^2+4})/2,\qquad c_0=\min\{1,\sqrt{2/\pi}\,\eta/h\}.
\]
Then \(\sqrt{P_n^{\rm slab}}\ge c_0 K^{-n}\). For \(|E|\le\eta\), start column vectors \(u_0=0,u_1=\delta_0\), and generate \(u_{j+1}=h^{-1}(V_j-hA_{\rm vert}-z)u_j-u_{j-1}\), through column \(n\). Each vector is finitely supported. The input \(u_j\) is independent of \(V_j\) at step \(j\), since it uses columns strictly to the left. The conditional expectation of the squared norm of \((V_j-hA_{\rm vert}-z)u_j\) is \(\|u_j\|^2+\|(hA_{\rm vert}+z)u_j\|^2\le h^2 q^2\|u_j\|^2\), by zero mean, unit variance and \(\|A_{\rm vert}\|\le2\). Minkowski and \(K^2=qK+1\) give \(\|u_{j+1}\|_{L^2(\mathbb P;\ell^2)}\le K^j\) inductively. Applying the slab Hamiltonian minus \(z\) to \((u_1,\ldots,u_n)\) gives a source only on the last column, equal to \(h u_{n+1}\). Hence \(1=\sum_y G^{S_n}_{1,n}(0,y)h u_{n+1}(y)\). Transpose symmetry (the operator is real symmetric) and Cauchy–Schwarz in space and disorder give \(\sum_y\mathbb E|\mathcal T_n(y,0)|^2\ge h^{-2}K^{-2n}\). Integrating just \([-\eta,\eta]\) in (4) proves the floor.

⟨1⟩5. **The mixed norm and the square root of the mass differ only polynomially in length.** Put \(s_n=n\log K+\log(1/c_0)+1\), \(Y_n=\lceil s_n/a\rceil\), \(N_n=2Y_n+1\), and
\[
 L_n^{\rm cmp}=(1+\sqrt{s_n/2})\sqrt{N_n}+N_n+4/(1-e^{-a}).
\]
Then \(\sqrt{P_n^{\rm slab}}\le Z_n\le L_n^{\rm cmp}\sqrt{P_n^{\rm slab}}\). For the nontrivial inequality, split the Laplace transform in (5) at \(u=s_n/\eta\). Cauchy–Schwarz on the first piece, followed by (5), bounds its normalized disorder 2-norm by \(\sqrt{s_n/2}\,\|\phi_n(y,\cdot)\|_2\), uniformly in \(E\). On the second piece use unitarity to bound it by \(e^{-s_n}\). Thus on \(|y|\le Y_n\), sum \(b_n(y)\le(1+\sqrt{s_n/2})\|\phi_n(y,\cdot)\|_2+e^{-s_n}\) and use Cauchy–Schwarz on these \(N_n\) sites. Outside use the geometric tail of ⟨1⟩2. Both \(e^{-s_n}\) and \(e^{-aY_n}\) are at most \(\sqrt{P_n^{\rm slab}}\) by ⟨1⟩4. The first inequality follows from the sequence 1-norm dominating its 2-norm. In particular \(n^{-1}\log L_n^{\rm cmp}\to0\) at each fixed \(h,\eta\).

⟨1⟩6. **Restoring the exterior on both sides preserves the rate.** Write \(B=1+(h/\eta)^2\). For all \(d\ge1\),
\[
 B^{-4}P_{d+1}^{\rm slab}\le Q_d^{\rm A}(\eta)\le B^5P_{d+1}^{\rm slab}.
 \tag{8}
\]
Use columns \(0,\ldots,d\). First attach the independent left lead. If \(U\) is the old diagonal block at column zero, \(U'\) the new one and \(g\) the detached lead's surface block, the new transmission from zero to \(d\) is the old transmission times \(I+h^2gU'\) on the right. The inverse factor is \(I-h^2gU\). Indeed the resolvent identity from each side gives \(U'=U+Uh^2gU'=U+U'h^2gU\). Multiplication in both orders verifies the inverse. The same first resolvent identity with the output at \(d\) gives the claimed transmission formula. Both factor and inverse have norm at most \(B\). Attach the right lead at \(d\) with the left lead already installed. Transpose the preceding calculation at the right boundary. It gives left multiplication with the same two norm bounds.

For a vertically covariant random column operator \(X\) at fixed \(E\), set \(j(X)^2=\mathbb E\sum_y|X(y,0)|^2\). Stationarity gives \(j(X^*)=j(X)\), since the mean of \(|X(0,y)|^2\) equals that of \(|X(-y,0)|^2\). Thus multiplication on either side by a covariant operator of uniform norm \(B\) costs at most \(B\) in \(j\), even with dependence. Left multiplication uses the sample norm inequality and right multiplication uses adjoints. This proves two-sided factors \(B^{\pm4}\) for squared norms after both attachments. Finally the part of the full resolvent column to the right of \(d\) is the detached right-lead resolvent times \(h\) times the column at \(d\), by the resolvent equation in the lead. Adding its squared norm costs at most another factor \(B\). Integrate by (5) to obtain (8).

⟨1⟩7. **Existence and formula.** The finite positive numbers \(D Z_n\) are submultiplicative by ⟨1⟩3. For any \(k\), write \(n=jk+r\), \(0\le r<k\). Then \(D Z_n\le(D Z_k)^j\max(1,\max_{1\le s<k}D Z_s)\), with the last maximum taken as one for \(k=1\) if empty. Dividing logs by \(n\) and taking the infimum over \(k\) proves \(\lim_n n^{-1}\log(D Z_n)=\inf_n n^{-1}\log(D Z_n)\). The slab floor bounds it below by \(-\log K\). Equations (8) and ⟨1⟩5 give (1), including the shift of one column. The horizontal bound of ⟨1⟩2 gives the lower rate \(2a\). As \(\log K=\operatorname{arsinh}(q/2)\), this proves Summary 1. In particular, if \(0<u_0\le\tau\le v_0\), \(B_0=20+2v_0+2/u_0\), \(\ell\ge\exp[(100B_0)^{1000}]\), `t-rate` (a) implies
\[
 |r_{\rm A}(h,he^{-\tau\ell})+\log b_*+\log\lambda(\tau)|\le\ell^{-1/64}.
 \tag{9}
\]


⟨1⟩8. **A minimizing real energy.** There is also a variational formula in which the squared Green functions in a slab are evaluated at a single energy. Define
\[
 W_n(E)=\sum_y\phi_n(y,E),\qquad
 \gamma_\eta(E)=\sup_{n\ge1}-{2\over n}\log[D W_n(E)] .
\]
Then
\[
 r_{\rm A}(h,\eta)=\min_{E\in\mathbb R}\gamma_\eta(E),\qquad
 \gamma_\eta(E)=\lim_{d\to\infty}-{1\over d}
 \log\!\left[\eta^2\mathbb E\sum_{x_1\ge d}|G_{xo}(E+i\eta)|^2\right].
 \tag{9a}
\]

⟨2⟩1. The pointwise convolution of ⟨1⟩3 gives \(W_{i+j}(E)\le D W_i(E)W_j(E)\). The column transfer argument of ⟨1⟩4 at an arbitrary fixed \(E\) gives \(\|\phi_n(\cdot,E)\|_{\ell^2}\ge(\eta/h)K_E^{-n}\), where \(K_E=(q_E+\sqrt{q_E^2+4})/2\) and \(q_E=h^{-1}\sqrt{1+(2h+|E|)^2+\eta^2}\). These follow by making just this replacement in the conditional expectation. For \(Y=\lceil[n\log K_E+\max(0,\log(h/\eta))+1]/a\rceil\), truncate the sum for \(W_n(E)\) at \(|y|\le Y\). Cauchy–Schwarz there and the geometric tail of ⟨1⟩2 give
\[
 \|\phi_n(\cdot,E)\|_{\ell^2}\le W_n(E)
 \le [\sqrt{2Y+1}+4/(1-e^{-a})]\|\phi_n(\cdot,E)\|_{\ell^2}.
\]
Thus Fekete's calculation in ⟨1⟩7 applies at that energy. The comparison in ⟨1⟩6 holds pointwise before energy integration, proving the second equality in (9a).

⟨2⟩2. Each \(W_n(E)\) is continuous and vanishes at both infinities. For continuity use the resolvent identity with the uniform norm bound \(1/\eta\) and the uniform summable tail from ⟨1⟩2. For vanishing, for each sample \(\|G(E+i\eta)e\|^2=\int |v-E-i\eta|^{-2}\,d\mu_e(v)\to0\) by domination with \(1/\eta^2\) against the probability spectral measure of the unit source. This also dominates after disorder integration. Truncation by the same uniform transverse tail gives the claim. Consequently \(\gamma_\eta\) is lower semicontinuous as a supremum of continuous functions, it is finite at each real energy by ⟨2⟩1, and its \(n=1\) term implies \(\gamma_\eta(E)\to\infty\) at infinity. Its minimum is attained.

⟨2⟩3. Since \(W_n(E)\le Z_n\), (1) gives \(r_{\rm A}\le\inf_E\gamma_\eta(E)\). For the converse fix \(\theta'<\min_E\gamma_\eta(E)\). Around each point of the compactified energy line (one point at infinity) there is a neighborhood and an integer \(m'\) on which \(D W_{m'}(E)< e^{-m'\theta'/2}\). At a finite energy this follows from the strict inequality and continuity, and at infinity take \(m'=1\). Choose finitely many such neighborhoods and let \(k\) be the product of their integer lengths. At each \(E\), \(k\) is a multiple of an applicable length. Pointwise submultiplication gives \(D W_k(E)\le e^{-k\theta'/2}\) on the whole line. Write \(n=jk+r\), \(1\le r\le k\). Then \(W_n(E)\le e^{-jk\theta'/2}W_r(E)\). The latter remainder is integrable in squared norm because \(\|W_r\|_{L^2(\nu)}\le Z_r\) by Minkowski and (4). In particular
\[
 \sqrt{P_n^{\rm slab}}\le\|W_n\|_{L^2(\nu)}
   \le e^{-jk\theta'/2}\max_{1\le r\le k} Z_r .
\]
Using (8) gives \(r_{\rm A}\ge\theta'\). Taking \(\theta'\) up to the minimum proves (9a). This compact-cover step avoids exchanging a pointwise spatial limit with an unbounded energy integral.

## 4. Comparison with the plateau

**Statement.** Equation (2) holds throughout the certified confinement range. In that range (12) also compares the two probabilities before taking spatial rates.

⟨1⟩1. **The zero-width limit after the distance limit exists.** For a fixed distance the unnormalized integral \(Q_d^{\rm A}(\eta)/(2\eta)\) is nonincreasing and log-convex in \(\eta>0\). The first assertion follows from positivity of the integrand in the time representation, the second from Hölder at \((1-s)\eta_1+s\eta_2\) with exponents \(1/(1-s),1/s\), \(0<s<1\). Take \(-d^{-1}\log\) and pass to (1). The factors \(2\eta\) have vanishing log cost per site. This gives monotonicity and concavity as stated, and existence of \(r_{\rm A,0}\) by nonnegativity. The explicit upper bound follows from the upper bound in §3 by continuity of its formula at zero.

⟨1⟩2. **The time-window error from an open square is explicit at fixed width.** Let \(B_L=[-L,L]^2\cap\mathbb Z^2\), \(L\ge d\), and use a superscript \(L\) on probabilities for this patch. Then
\[
 |Q_d^{\rm A}(\eta)-Q_d^{{\rm A},L}(\eta)|\le 32(h/\eta)e^{-aL}.
 \tag{10}
\]
Detach the exterior of the square and compare the two unitaries applied to the origin by Duhamel. With the detached evolution on the right, the cut hopping acts only on its inner boundary mass and has norm at most \(4h\). The weight argument of §3 ⟨1⟩2 with \(w=a\min(\|x\|_\infty,L)\) bounds that boundary norm by \(e^{-aL}e^{\eta u/2}\). Thus the state difference has norm at most \((8h/\eta)e^{-aL}e^{\eta u/2}\). Squared projection norms of two unit vectors differ by at most twice their distance. Integration against \(2\eta e^{-2\eta u}\) gives (10), since \(16\cdot4/3<32\).

⟨1⟩3. **The finite-volume Abel mass is bounded by the diagonal ensemble with a dimension factor.** In an \(N\)-site patch and for any site projection \(P\),
\[
 \|P e^{-iu\widetilde H}\delta_o\|^2
 \le N\sum_e\|P\,\mathbf1_{\{e\}}(\widetilde H)\delta_o\|^2 ,
 \tag{11}
\]
with a sum over distinct eigenvalues. Expand the vector in eigenprojections and apply Cauchy–Schwarz to the sum of at most \(N\) norms. The right-hand sum without \(N\) is the realized plateau since the Cesàro mean of each nonconstant phase tends to zero. This argument allows every spectral multiplicity.

⟨1⟩4. **Quantitative lattice comparison.** For \(h\le h_0=1/11.85\), use the last row of the checked node \(\mathtt{h\text{-}certificate}\) (4). In detail, set
\[
 s=6/7,\quad c=2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi,\quad
 \alpha=ch^s[1-(1-.5464)(h/h_0)^{2(1-s)}],\quad \Gamma_h=ch^s/\alpha,
\]
\[
 \theta_0=-\log(2.693851\,\alpha)>0,\quad S=4\cdot3^{51}/(1-e^{-\theta_0}),
 \quad K_L=4h+\sqrt{\theta_0 L},\quad C_h=3M+2h M e^{-1/2},
\]
\[
 \mathcal E_L=\left[4+2K_L C_h h^{s/2}S\sqrt{2\Gamma_h c(8L+4)}\right]e^{-\theta_0 L/2}.
\]
The static patch error for this projection is at most \(\mathcal E_L\) by \(\mathtt{h\text{-}spatial}\) (b), with \(\|\rho'\|_\infty=M e^{-1/2}\). From (10) and the Abel mean of (11),
\[
 Q_d^{\rm A}(\eta)\le (2L+1)^2\,[Q_d(\infty)+\mathcal E_L]
                           +32(h/\eta)e^{-aL}.
 \tag{12}
\]
Take \(L=d^2\). Both additive errors, including the dimension factor on the static error, have log divided by \(d\) tending to \(-\infty\). Equations (8) and §3 ⟨1⟩4 give a floor \(B^{-4}c_0^2 K^{-2(d+1)}\) on the left. Hence after moving the errors across, the right-hand plateau times \((2d^2+1)^2\) is at least \(Q_d^{\rm A}(\eta)(1-o(1))\). This proves \(r_+\le r_{\rm A}(h,\eta)\) for every fixed \(\eta>0\), hence (2). At the simulable endpoint \(1/h=11.85=237/20\), the enclosure in closed form is
\[
 -\tfrac12\log(.999887)\le r_-\le r_+\le r_{\rm A,0}
                 \le 2\operatorname{arsinh}(\sqrt{57769}/40).
\]
For its left end, the half-plane probability is bounded by the square escape \(P_{d-1}\), whose time-uniform bound in \(\mathtt{h\text{-}spatial}\) (c) gives at least \(\theta_0/2\) after taking the spatial liminf. The last row of \(\mathtt{h\text{-}certificate}\) (b) bounds \(e^{-\theta_0}\le.999887\).

## 5. A narrower bracket for the plateau

**Statement.** Equation (3) holds. We verify the length-dependent hypotheses of the estimates inside the accepted proofs; their published statements alone apply only at the lengths originally selected. Write \(x=\log\ell\ge10000\) throughout this section.

⟨1⟩1. **The real-energy square can be longer.** Take
\[
 m=\lfloor\sqrt\ell/(100x)\rfloor,\quad \delta=\ell^{-2},\quad s=1-\delta,\quad
 C=4\ell^2,\quad \alpha_0=e^{-\sqrt\ell}.
\]
Intersect the open lattice subgraph with a square of radius \(m\) centered at an occupied site. At any boundary landing of the geometric square, the real \(s\)-moment from the center is bounded by \(\ell^6 b_*^m\) uniformly in real energy. Here are the details for using the proof of \(\mathtt{b\text{-}upper}\) at this length.

⟨2⟩1. The inequalities used in discarding paths or bad configurations are
\[
 (m+1)\log(100\ell^3)<\sqrt\ell/10,\qquad
 N\le(2m+1)^2\le\ell,\qquad 4Ch^s<1/2 .
 \tag{13}
\]
Indeed \(m+3\le\sqrt\ell/(90x)\) because \(e^{x/2}\ge2700x\); \(\log(100\ell^3)\le4x\), and \(h^s=h e^{1/\ell}\). By \(\mathtt{b\text{-}inputs}\) (a), including its variance-two and off-path conditional versions as repaired in REVIEW10b, the three relative error bounds of \(\mathtt{b\text{-}upper}\) steps 1, 2 and 4 are
\[
 {2C(4Ch^s)^{m+1}\over b_*^m},\quad
 2^{N/2}e^{-\ell^2/16}\,{2C(4Ch^s)^m\over b_*^m},\quad
 2MN\alpha_0\,{C(Ch^s)^m\over b_*^m}.
\]
These cover, respectively, longer paths, a potential outside \([-\ell/2,\ell/2]\), and a sea site within \(\alpha_0\) of \(E\) on the length-\(m\) path. The path of length \(m\), if present, must be the unique straight one. Each term is at most \(e^{-\sqrt\ell/2}\): use \(4Ch^s/b_*\le 20\ell\), \(\log(2CN)\le4x\), \(\log(4Ch^s)\le-\ell+3x\), (13), and \(N\log2/2-\ell^2/16\le-\ell\). On the good potential cube at \(|E|>\ell\), \((4/\ell)(8h/\ell)^m\) bounds the absolute Green entry by the Neumann expansion. Its \(s\)-power is at most \(b_*^m\), since \((8h/\ell)^s/b_*=8^s e^{1/\ell}/(4M\ell^{1+s})<1\).

⟨2⟩2. The real-energy congruence in \(\mathtt{b\text{-}upper}\) step 5 applies on the remaining event. Its proof gives the initial error coefficient \(2h^2(8/\alpha_0)^{m+3}\) and amplification at most \([40(\ell+1)]^m\) from all shears. The log cost above \(2\log h\) is bounded by
\[
 \log2+(m+3)(\sqrt\ell+\log8)+m\log[40(\ell+1)]<\ell/2
\]
using \(m+3\le\sqrt\ell/(90x)\), \(\log[40(\ell+1)]\le2x\), \(3x\le\sqrt\ell\). Thus every error coefficient is at most \(h^{3/2}\). The triangular rescaling, inverse endpoint factor and density comparison of that same step cost at most 2: their total log is bounded by
\((4m(m+1)+2m)h^{3/2}+20(m+1)^2\ell(\ell+1)h^{3/2}\le50\ell^3 e^{-3\ell/2}<\log2\).
The diagonal displacement at most \(20(m+1)(\ell+1)h^{3/2}<\ell/2\) leaves the transformed cube inside \(|w_i|\le\ell\). The determinant and triangular change of variables used here are the identities of that step on a finite path of arbitrary length.

⟨2⟩3. For the resulting chain use \(\mathtt{b\text{-}upper}\) steps 6–7, the log-ratio integral before its last scalar estimate. With \(\mathcal D=\ell+\log(4\ell)\), \(g_0=2\mathcal D e^{\delta\mathcal D}\), the bound is \(C(2Mh)^m(1+\ell^2)g_0^m(1+16/g_0^2)^m\). It comes from grouping disjoint exceptional reciprocal pairs of adjacent ratios and integrating the last pole, so it holds for any number of steps. Dividing by \(C(1+\ell^2)b_*^m\) gives a factor at most \(\exp[m(5x/\ell+4/\ell^2)]<2\), by \(m\le\sqrt\ell/(100x)\). Including the congruence cost and the terms in ⟨2⟩1 gives the claimed box moment since \(4C(1+\ell^2)+4\le\ell^6\).

⟨1⟩2. **The two-cut boundary cost still fits into \(20\log\ell\).** With \(\theta=-\log b_*-20x/(m+2)>0\), the two real resolvent identities and conditional integration over the middle sites in \(\mathtt{b\text{-}upper}\) steps 8–9 have no length restriction. For the sum with weight \(e^{\theta|y_1-x_1|}\) (here \(x_1\) denotes the horizontal coordinate of the starting site), the exterior coefficient from the two boundaries is at most
\[
 [8(m+2)+4]^2 2C \ell^6 h^{2s} b_*^m e^{\theta(m+2)}
 \le \ell^{15} b_*^{m+2} e^{\theta(m+2)}=\ell^{-5}.
\]
Indeed \(8(m+2)+4\le12\sqrt\ell\), \(h^{2s}/b_*^2=e^{2/\ell}/(16M^2\ell^2)\le1\), and \(1152\ell^9\le\ell^{15}\). Inside the larger square the two-site prior bound costs at most \(2C\) per entry. Volume induction as in step 11 of that node therefore bounds the entire weighted susceptibility by \(H_*=4C(2m+3)^2e^{\theta(m+1)}\), since \(1/(1-\ell^{-5})\le2\). With \(K_d'=4h+\sqrt{2\theta d}\), \(\mathtt{b\text{-}inputs}\) (b) gives the finite-patch plateau bound \([8K_d' M h^s H_* e^\theta+2]e^{-\theta d}\). The factors are the four root neighbors, the length \(2K_d'\) of the energy window, the one-column shift from each neighbor and the root spectral tail. The static error of \(\mathtt{b\text{-}inputs}\) (c) vanishes on exhausting squares for each fixed \(d\) (use a cutoff growing like \(\sqrt L\) in the comparison). This proves the left side of (3).

⟨1⟩3. **The strip lower bound can use a taller amplitude walk.** We need a lower bound for the actual Abel mass at just one fixed, \(h\)-dependent width. Set
\[
 p=\ell^{1/4},\quad W=p\ell,\quad R_0=\lceil100p\rceil,\quad
 \zeta=e^{-10W},\quad \Delta=\ell-4\sqrt\ell,\quad
 \epsilon=e^{-\sqrt\ell/2},\quad t_*=\zeta+16h^2/\alpha_0,\quad
 g_*=32e^{-6W+\ell}.
\]
In any open square containing the whole \(2R_0\)-neighborhood of the segment, the proof of \(\mathtt{b\text{-}shell}\) gives the detuned-strip probability and a lower comparison for \(\mathbb E|G_{(d,0),o}(i\zeta)|^2\) with the separated island. Its only size check involving \(p\) is
\((4h/\zeta)(4h/\alpha_0)^{R_0-3}\le1\). Indeed \(\log(\alpha_0/(4h))\ge .9\ell\), \(R_0-3\ge90p\), so its log is at most \(\log(4h)+10W-81W<0\). The probability factor is \((1-2M\alpha_0)^{4R_0d+8R_0^2+4R_0}\); the squared-resolvent comparison costs \((1+t_*/\alpha_0)^{-2(2d+4R_0)}\), from even integration at the deleted shell sites. These bounds are uniform over all exterior potentials.

⟨2⟩1. In \(\mathtt{b\text{-}walk}\) (a)–(d), the sea corrections depend only on \(\alpha_0,h\) and the amplitude-increment cap \(\Delta\). The real potentials use only the increment cap. In its endpoint cofactor calculation the sole positive-width term in the error bound is proportional to \(\zeta\); decreasing the width preserves the bound. The Jacobian uses \(|u_{d+1}|\ge e^{-W}\), valid on the new height band. In part (e) the confined-walk factor is at least \(1-p^{-2}\) per step since \(\Delta/W\le1/p\) and \(\sin z/z\ge1-z^2/6\) for \(0\le z\le\pi/2\). In part (f) the relative error in the real gradient form again uses only \(\Delta\). The change of metric for the imaginary perturbation has singular values at most \(2(d+1)e^{2W}/(j\sqrt h)\) at index \(j\), using the new absolute height bound. This gives singular value errors \(g_*((d+1)/j)^2\), precisely the bound in that proof with \(32\zeta e^{4W}/h=g_*\). These checks justify reuse of the arbitrary-band algebra of the node with the changed parameters.

⟨2⟩2. More explicitly, multiply the two strip factors in ⟨1⟩3 by the following lower bounds from \(\mathtt{b\text{-}walk}\) (e),(f), the second one squared:
\[
 e^{-W}(1-\epsilon)^d[4Mh\Delta e^{-5e^{-8\sqrt\ell}}(1-p^{-2})]^{d+1},
 \qquad h^{-1}e^{-W}(1-\epsilon)^d e^{-(d+1)(\epsilon+\pi\sqrt{g_*})}.
\]
The product lower bounds the expected squared resolvent, since the deleted sites have been integrated before conditioning on the surviving island sea and integrating the segment. This step uses no lower bound for a product of two plateau masses. At fixed \(d,h\) the bound is independent of the square once it contains the strip. To pass to the lattice, the open-square operators, extended by the detached exterior, agree eventually on every finitely supported test vector with \(\widetilde H\). Such vectors are a core since they are a core for the diagonal and hopping is bounded. In particular their images under \(\widetilde H-i\zeta\) are dense; on those images the resolvents converge by the resolvent equation, and the uniform norm bound \(1/\zeta\) extends convergence to the whole space. Dominated convergence for the squared Green entry now passes the floor to the lattice.

⟨2⟩3. Cauchy–Schwarz against the probability density \(\zeta e^{-\zeta u}\) in the time transform gives
\[
 Q_d^{\rm A}(\zeta/2)\ \ge\ \zeta^2\mathbb E|G_{(d,0),o}(i\zeta)|^2 .
 \tag{14}
\]
With \(h\) fixed, take \(d\)-th roots of the preceding floor. The rate \(r_{\rm A}(h,\zeta/2)\) is bounded above by minus the logarithm of
\[
 b_*(1-2M\alpha_0)^{4R_0}(1+t_*/\alpha_0)^{-4}
 (\Delta/\ell)(1-p^{-2}) e^{-5e^{-8\sqrt\ell}}
 (1-\epsilon)^3e^{-2(\epsilon+\pi\sqrt{g_*})}.
 \tag{15}
\]
All \(d\)-independent factors disappear after taking roots, including \(\zeta^2\).

⟨1⟩4. **Evaluating the loss.** Set \(v=\sqrt\ell\). The negative log of the ratio in (15) to \(b_*\) is bounded by
\[
 16MR_0 e^{-v}+4t_*/\alpha_0+8/v+2/v+
 5e^{-8v}+8e^{-v/2}+2\pi\sqrt{g_*}.
\]
Here \(-\log(1-z)\le2z\) for \(0\le z\le1/2\), and \(p^{-2}=1/v\). Each of the five terms outside \(8/v+2/v\) is at most \(1/v\). In detail \(R_0\le101\sqrt v\), \(4t_*/\alpha_0\le4e^{-9\ell}+64e^{-\ell}\), \(2\pi\sqrt{g_*}\le 2\pi\sqrt{32}e^{-5\ell/2}\). The elementary bounds follow already from \(v\ge100\) using \(1616v^{3/2}e^{-v}\le1,\ 68v e^{-v^2}\le1,\ 8v e^{-v/2}\le1,\ 36v e^{-5v^2/2}\le1\), all decreasing on this interval. Also \(5v e^{-8v}\le1\). This gives \(r_{\rm A,0}\le r_{\rm A}(h,\zeta/2)\le-\log b_*+16/\sqrt\ell\). Combine §4 and ⟨1⟩2. Finally \(m+2>\sqrt\ell/(100\log\ell)\), so the width stated in Summary 3 follows.

## 6. Checks

1. **Interface algebra in exact arithmetic.** On an open \(6\times3\) rectangle, use \(h=1/3\), \(z=2/7+3i/5\) and diagonals \(v_{x,y}=(x^2-2xy+3y)/7\) starting at \(x=y=0\). The check of (7) uses all five vertical cuts, including one-column slabs. Both orders of multiplication of the inverse attachment factors and the transmission identity in §3 ⟨1⟩6 are checked at each of the two ends. Starting at the middle site of the first column, the reconstructed far-column source in §3 ⟨1⟩4 returns the prescribed first-column vector at all six lengths. The calculation uses exact matrices over the Gaussian rationals. These are checks of identities. The infinite-volume inequalities follow from the proofs above.

   From the project root run

   ~~~sh
   OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch12/check_slab.py
   ~~~

2. **Normalization.** A unit vector evolved by a scalar eigenvalue \(e\) gives \(\int\eta^2|e-E-i\eta|^{-2}\,dE/(\pi\eta)=1\) by the arctangent integral. Its time integral in (5) is \(2\eta\int_0^\infty e^{-2\eta u}du=1\). This checks the factor two in (14) when using width \(\zeta/2\).
3. **Boundary and exponent checks.** The transverse exponential kernel used in (7) has sum \(1+2\sum_{y\ge1}e^{-ay}=(1+e^{-a})/(1-e^{-a})\). Two lead attachments each cost \(B^2\) for the squared norm; the last exterior tail costs \(1+(h/\eta)^2=B\), yielding (8). Combining (4), (7) and (8) also gives the finite-distance bound on the actual Abel probabilities
   \[
    Q^{\rm A}_{i+j+1}(\eta)\le B^{13} D^2
       (L_{i+1}^{\rm cmp}L_{j+1}^{\rm cmp})^2 Q^{\rm A}_i(\eta)Q^{\rm A}_j(\eta),
       \qquad i,j\ge1.
   \]
   The shift counts the single joining edge. For the plateau bracket, at \(x=\log\ell\) the upper bound on the new width is \((2000x^2+16)e^{-x/2}\). Multiplication by \(\ell^{2/5}\) leaves \((2000x^2+16)e^{-x/10}\to0\). At the certified endpoint \(x=10000\) the formula is \((200000000016)e^{-5000}\).

## 7. What failed and what is there instead

The positive-width interface bound (6) deteriorates at zero width. At fixed \(h>0\), \(e^{-a}=8h/(8h+\eta)\), so (6) is exactly \(D=h/\eta+2(h/\eta)^2+32(h/\eta)^3\). The lead cost in (8) also diverges. Formula (12) supplies one direction of comparison after taking the spatial limit. The marked-row law of the conjectural node \(\mathtt{g\text{-}open}\) would concern time scales of the marks that carry the plateau. A comparison that controls these marks uniformly in distance could supply the reverse inequality. The other routes in \(\mathtt{w\text{-}gluing}\) and \(\mathtt{b\text{-}criteria}\) (c) require comparison of the actual plateau masses under joining. The conditional integrations on squares in §5 and the rare strip events that give (15) control different quantities. Their remaining linear-in-distance log discrepancy is quantified by (3).

**REFUTED (abstract implication).** Consider the assertion that fixed-width rate existence, a finite zero-width rate limit, monotonicity in distance, and Abel recovery of every fixed-distance plateau imply plateau rate existence. The following time tails satisfy all four hypotheses and have distinct plateau envelopes.

⟨1⟩1. Put \(N_0=0,\ N_j=2^{2^j}\) for \(j\ge1\). Give every integer \(n\in(N_{j-1},N_j]\) slope \(s(n)=1\) for odd \(j\), \(s(n)=2\) for even \(j\). The tails \(p_d=\exp[-\sum_{n=1}^d s(n)]\) are decreasing and belong to \([e^{-2d},e^{-d}]\). Their inverse spatial liminf and limsup are 1 and 2, respectively: at \(d=N_j\) the preceding blocks have relative length \(N_{j-1}/N_j\to0\).

⟨1⟩2. Take the time population at distance \(d\) equal to zero up to \(u=d\), to \(e^{-2d}\) on \([d,e^d)\), and to \(p_d\) thereafter. It is decreasing in distance at each time because reaching a later regime for a larger distance entails reaching at least that regime for every smaller distance, and both levels are decreasing. Its actual plateau and its fixed-\(d\) zero-width Abel limit equal \(p_d\). For each \(\eta>0\) the Abel integral is exactly \(e^{-(2+2\eta)d}+(p_d-e^{-2d})e^{-2\eta e^d}\). Its inverse spatial limit is \(2+2\eta\), tending to the upper plateau envelope 2. Thus even equality at the upper end of (2) between \(r_+\) and \(r_{\rm A,0}\) could coexist with oscillation. This example tests a logical inference about limits. Its tails are prescribed functions of time and distance.

The earlier fixed-distance window obstruction in \(\mathtt{w\text{-}gluing}\) concerns detours whose number grows with \(d\). In (7) the disjoint slabs have full vertical extent and include all such detours. The finite-width resolvent controls repeated crossings of their common interface. For context on finite-volume fractional-moment criteria, the external reading was the abstract of Aizenman, Schenker, Friedrich and Hundertmark, *Finite-Volume Fractional-Moment Criteria for Anderson Localization*, arXiv:math-ph/9910022. The real-energy estimate used in §5 comes specifically from the accepted project nodes named there. [Abstract](https://arxiv.org/abs/math-ph/9910022)

## 8. What to do next

1. **75% subjective odds for plateau rate existence at \(0<h\le e^{-6}\).** A sufficient next estimate using (1) is the following. For each fixed \(h\) in this range and each \(\varepsilon>0\), find a fixed width \(\eta(h,\varepsilon)>0\) and an explicit \(d_0(h,\varepsilon)\) such that \(Q_d(\infty)\le e^{\varepsilon d} Q_d^{\rm A}(\eta(h,\varepsilon))\) for all \(d\ge d_0\). It would imply \(r_-\ge r_{\rm A,0}-\varepsilon\) by (1), and then equality in (2) through \(r_{\rm A,0}\). This estimate would allow the fixed-width spatial decay to be strictly faster at each individual width. I give this particular comparison 55% subjective odds in that range.
2. **60% subjective odds for a width bound of order \((\log\ell)^2/\ell\) at sufficiently large \(\ell\).** At present (13) requires \(m\log\ell\) below the excluded sea log-detuning, while the shear estimate in §5 ⟨2⟩2 charges that detuning at every step of the straight segment. A local estimate on the actual bypass lengths along the segment could permit larger \(m\); a narrower strip increment loss would also be needed. Either refinement can be tested independently of interchange of the width and distance limits.
