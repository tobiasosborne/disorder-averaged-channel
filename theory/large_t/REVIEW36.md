# Referee report for REPORT36

## Verdicts

| Item | Verdict | Finding |
|---|---|---|
| 1. Finite-distance bound and enclosure | **CORRECT** | The new central-energy contraction is at most \(4/9\). The unrounded Abel floor gives the proposed right endpoint. |
| 2. Joining bound | **CORRECT** | The original-square ratio has the stated prefactor and linear loss. |
| 3. Conditional coupling scale | **CORRECT** | Both tails, the entropy bound, and the conditional weighted estimate hold. |
| 4. Exterior-integral criterion | **CORRECT** as a conditional implication | The joining conclusion and rate follow from (5.5). The mass bound (5.5) is **NOT PROVED**, even at doubling. |
| 5. Density-cap inference | **CORRECT** refutation | A one-site exterior pole on each original square gives the required probability and leaves the fresh-site law Gaussian. |
| 6. Entropy controlled by the Schur norm | **CORRECT AFTER REPAIR** | The bounded-norm obstruction holds on an open set. Section 6 below supplies the quantitative response estimate throughout that set and completes the entropy calculation. |
| 7. Reverse quarter-moment comparison | **CORRECT** refutation | The detuned rectangle gives a uniform band bound strictly below \(r_-\). |
| 8. Square-root joining | **NOT PROVED** | This is the author's conjecture. |

## 1. Finite-distance estimate

All energies and widths are in \(\sigma\)-units. I use \(Q_d=Q_d(\infty)\), \(L=\log\ell\), \(m=\lfloor\ell/40\rfloor\), \(s_0=1-\ell^{-2}\), \(\delta=12\ell^{-3/2}\), \(s=1-\delta\), and \(b_*=4Mh\ell\), as in the report. The temporary symbols in §6 below refer to the rectangle only.

⟨1⟩1. **The clipped blocks and the bad moment.** The sets \(T_j\) are the intersections of the sup-norm and 1-norm constraints in the report. One lattice step increases each norm by at most one. A point of \(T_m\) with 1-norm at most \(m\) can leave \(T_m\) only from an axial tip, in the axial outward direction. A surviving length-\(m\) walk from the centre to a tip is unique and straight. A non-tip exit starts at 1-distance at least \(m+1\).

At a tip, apply `jc-enclosure` steps 2–3 to the square of radius \(m\) clipped by the deterministic ambient graph intersected with \(T_m\). Deleting sites can only remove paths from the path counts of those steps. At a non-tip apply `b-inputs` (a) at \(1-\ell^{-1}\), with scalar cost at most \(2\ell\) and \(h^{1-\ell^{-1}}=eh\). The bound is \(4\ell(8e\ell h)^{m+1}\) since \(8e\ell h<1/2\). Both the event and its enlargement can be taken to be the full space. The exponent switch in `jc-enclosure` step 1 has no endpoint condition. Its scale has \(N\le(2m+1)^2\le\ell^2\) and \(\ell(m+1)\le\ell^2/16\). With the long-path bound above, its multiplier \(100\ell^2 e^{16(m+1)}\) and additive error \(\ell^{14}e^{-2\ell(m+1)}\), divided by \(b_*^m\), give at most
\[
 \ell^{10}e^{19(m+1)}e^{-\ell+2L}+\ell^{14}e^{-\ell(m+1)}.
\]
These are two of the terms bounded in `jc-enclosure` (4), which proves (3.1) also at non-tips. Thus this step uses the wide-radius switch already audited in that node, whose scope includes deterministic clipping. The wide radius is justified by `jc-enclosure` step 1.

For \(p=s/s_0\), \(0<p<1\), \(p\ge0.99\), and
\[
 1-p=\frac{12\ell^{-3/2}-\ell^{-2}}{1-\ell^{-2}}\le13\ell^{-3/2}.
\]
Also \(h<b_*<1\). Jensen on \(|G_{0u}|^{s_0}\mathbf 1_{\rm bad}\) gives (3.2). The numerical comparison follows from \(13/(40\cdot3000)-0.99/300<-1/400\), since \(\sqrt\ell>3000\).

⟨1⟩2. **The terminal integral.** The comparison in `jc-enclosure` step 3 bounds the sum of the absolute logarithmic costs of the density, Jacobian, and \(\Delta_m\), so its factor 2 applies with \(|\Delta_m|^s\), and its image still lies in \(|w_i|\le\ell\). The log chart in `b-upper` step 6 gives the same Jacobian \(h^m|\prod_i r_i|\) and cofactor \(|\prod_i r_i|^{-1}|w_m-E-h/r_m|^{-1}\). The cutoffs on the first \(m\) potentials give \(|r_i+1/r_{i-1}|\le2\ell/h\), with the reciprocal omitted at \(i=1\), because \(\ell+2\le2\ell\). Bounding their Gaussian densities by \(M\), the sign sum and comparison cost give the prefactor \(2(2Mh)^m\), keeping the last density in \(H\). Splitting at one gives \(H\le1+2M/\delta\le1/\delta\) since \(2M<4/5\) and \(\delta<1/5\). For \(y<-D\), the pole shift has modulus greater than \(4\ell\) and \(|w_m-E|\le\ell+2\le2\ell\). Hence \(H(y)\le(2/h)^s e^{sy}\) and its weighted tail is at most \((2/h)^s e^{-D}=2^s h^{1-s}/(4\ell)\le1\).

⟨1⟩3. **Pairing and first-cut cost.** A nonterminal negative escape or a positive escape forces a pair with a negative log followed by a positive log, because a magnitude greater than \(4\ell/h\) can cancel only a magnitude greater than \(2\ell/h\) with opposite sign. The first log cannot positively escape. Each pair is disjoint from the other pairs by the signs of its logs. With \(\beta=2\ell/h\), each branch of the pair region has one of the two magnitudes larger than \(2\beta\) and their difference at most \(\beta\). The log-area on each branch is bounded by \(\int_2^\infty \log((x+1)/(x-1))\,dx/x\le \int_2^\infty4\,dx/x^2=2\). The ratio belongs to \([1/2,2]\), so the integrand's log weight is at most 2. The allowance 16 per pair in (3.3) is valid. A paired terminal coordinate also costs \(\delta^{-1}\) for \(H\). An unpaired terminal coordinate costs at most \(\delta^{-1}g_f+1\). For \(j\) pairs, integrating the remaining free coordinates costs at most \(g_f^{m-2j}\delta^{-1}(1+\delta/g_f)\) and the starts have at most \(\binom mj\) choices. This proves the first inequality of (3.3) upon summing and dividing by \(b_*^m\).

The series bound \(\sinh x/x\le e^{x^2/6}\) follows from \((2k+1)!\ge6^k k!\). Since \(D=\ell+L+\log4\), \(D/\ell\le1.000002\) by monotonicity of \(\log(4\ell)/\ell\) and its endpoint value. Then \(g_f\ge2\ell\) and
\[
 \log\left[\frac{g_f}{2\ell}(1+16/g_f^2)\right]
 \le \frac{L+\log4}{\ell}+\frac{24(1.000002)^2}{\ell}+\frac4{\ell^2}
 \le \frac{L+26}{\ell}.
\]
Here \((\delta D)^2/6=24(D/\ell)^2/\ell\). Since \(1+\delta/g_f<1.001\) and \(2.002 e^{26/40}<3.9\), the four good tips cost at most \(15.6\delta^{-1}\ell^{1/40}b_*^m\). All bad contributions cost at most \(4(2m+1)^2e^{-\ell/400} b_*^m<0.4 b_*^m\). Indeed \(4(2m+1)^2\le\ell^2\) and \(2L+1<\ell/400\) on this range. As \(\delta^{-1}\ell^{1/40}\ge1\), the first-cut constant 16 follows.

⟨1⟩4. **Second cut and its weight.** The horizontal coordinate of the outside endpoint can be at most \(m+2\), relative to the source. It equals \(m+2\) solely for rightward edges from \((m+1,y)\) with \(|y|\le1\). Every other edge has displacement at most \(m+1\) and there are at most \(4(2m+3)^2\) of them. With \(\theta=-\log b_*-41L/[40(m+2)]\), we have
\(\theta>\ell-L-1-41L/\ell>\ell/2\), using \(m+2>\ell/40\), \(\log(4M)<1\), and the decreasing logarithmic ratios on \([10^7,\infty)\). In particular \(4(2m+3)^2e^{-\theta}<1\), so the weighted second-cut sum is bounded by \(4e^{\theta(m+2)}\). These counts permit missing vertices and edges.

⟨1⟩5. **The induction.** The two elementary resolvent identities of `b-upper` steps 8–9 give the two-cut product on any nested sets with every inner-block neighbour in the outer block. In fact the first identity writes \(G^\Omega_{xy}=h\sum_{u,u'}G^{\rm in}_{xu}G^\Omega_{u'y}\), and the second writes \(G^\Omega_{u'y}=h\sum_{w,w'}G^\Omega_{u'w}G^{\rm out}_{w'y}\). The two middle sites are outside the inner block and inside the outer block. Conditional on the rest and the difference at distinct middle sites, their independent common mean shifts the two-site real symmetric Schur matrix by a scalar. Its density has supremum \(\sqrt2M\), so the spectral resolution and subadditivity give \(2(1+2\sqrt2 M/\delta)\le2.4/\delta\), since \(2\delta+4/\sqrt\pi<2.4\). Coincident sites use one original Gaussian denominator. This proof works at the report's \(s\) and all the present \(\ell\). The inner and outer entries use independent Gaussian sets after applying this uniform bound, and neither uses a middle potential.

In the susceptibility the factor left over from the outer sum based at \(w'\) is \(e^{\theta(w'_1-x_1)}\) exactly. Thus (3.4) follows from the first and second cut bounds and
\[
 \frac{2.4h^{2s}}{b_*^2}
 =\frac{2.4\pi}{8}e^{24/\sqrt\ell}\ell^{-2}<\ell^{-2},\qquad
 \delta^{-2}=\ell^3/144,\qquad
 (b_*e^\theta)^{m+2}=\ell^{-41/40}.
\]
Indeed \(24/\sqrt\ell<0.008\) and \(\pi<22/7\) suffice in the first inequality. The coefficient is at most \(64/144=4/9\). All local entries obey the same uniform moment bound, and their signed weights are at most \(e^{\theta(m+1)}\). The local cost is \(H_*/2\), so \(H_*/2+(4/9)H_*<H_*\) proves the bound for every finite induced graph by induction, including graphs with no nonlocal contribution.

⟨1⟩6. **Energy and volume.** Apply `b-inputs` (b) to the source-deleted graph, using \(s\) and the four source neighbours. For a neighbour \(i\) and a half-plane landing \(y\), \(y_1-i_1\ge d-1\), so the bound is \(4Mh^se^\theta H_*e^{-\theta d}\) on \(I\). Integration costs a factor 4. For \(|E|>2\), `sr-window` (a) is an integrated estimate on the same induced graph, with \(s_0\), \(j=\lfloor\ell/(100L)\rfloor\), \(\vartheta=-\log b_*+20L/\ell>\theta\), and precisely the report's \(B\). Thus (3.5) follows with \(C=16Mh^s e^\theta H_*+B\). By `b-inputs` (c), cutting at radius \(R_{\rm box}\to\infty\) with cutoff \(4h+\sqrt{R_{\rm box}}\) makes the static error tend to zero at fixed \(d,h\): the terms are \(4e^{-R_{\rm box}/2}\) and a fixed-\(h\) polynomial factor times \((8\sqrt h)^{R_{\rm box}/2}\). The passage is valid for the half-plane projection and the identities are for the plateau in each volume. The spatial liminf is taken after this passage.

## 2. Enclosure and the joining quotient

⟨1⟩1. **Abel endpoint.** The first inequality of `r-floor` (2) uses the bracket base, \(c_-\) of (1), and the fixed width \(\eta=\tfrac12 e^{-10\ell^{3/2}}\). Its step 4 bounds the loss in that base by the report's expression. The \(1/\ell\) here covers the remaining deletion, Gaussian-density, minor/gradient, and height terms after the explicit shell loss \(647\ell^{-3/2}\). On the present range \(L>16\), \(8L/\ell<1/50000\) and \(\sqrt\ell>3000\). Using \(-\log(1-z)\le z/(1-z)\), the loss multiplied by \(\ell\) is at most \(8.01 L+647/3000+1.01+1<9 L\). Therefore the first Abel floor gives \(Q_d^{\rm A}(\eta)\ge c_-e^{-\theta_+d}\), \(\theta_+=-\log b_*+9L/\ell\). The limit at this particular fixed positive width exists by `a-abel-rate` (d). The applicable parts of `a-width` (a,d) give \(r_-\le r_+\le r_0^{\rm A}\le r^{\rm A}(h,\eta)\), because \(h<20/237\). The upper bound on the plateau gives \(\theta\le r_-\). The width is \(41L/[40(m+2)]+9L/\ell<50L/\ell\). The distance limit uses the same positive width at every \(d\).

⟨1⟩2. **Joining and the source of the exponential cost.** For all \(d\ge1\), `y-certified` (c,d) gives \(Q_d\ge Q_d^{\rm A}(\eta)/(128d^2)\) because \(h\) lies in its certified range. In the unchanged original squares, `sr-window` (d) at \(bn\ge n_1\) gives \(\int_Iq_{bn}\ge Q_{bn}/4\). Part (e) at \(n\ge n_1\) gives \(\int_I q_n^b\le2v_n^{b-1}Q_n^b\). The denominator is positive. Inserting the sharpened floor at \(bn\) and (3.5) at \(n\) gives (4.1), since \(4\cdot2\cdot128=1024\). The power is of the annealed density at common energy. At fixed \(h\), the logarithmic cost of the other factors is \(O_h(\log n)\). In particular the cost from this bound divided by \(n\) tends to \(b(\theta_+-\theta)>0\), so each tail supremum in `jc-criterion` (1) is then bounded below by a positive constant. The coefficient comes from comparing the floor at \(bn\) with the upper bound at \(n\).

## 3. Conditional coupling and weighted criterion

⟨1⟩1. **Affine comparison.** At \(p_0=1/8\), factoring out \(|a|\ge|b|\) and splitting at distance one gives \(1+2M/(1-p_0)<2\). In the other nonconstant case, set \(z=|b/a|>1\) and normalise by \(|b|^{-p_0}\). Outside distance \(z/2\) of the pole the integrand is at most \(2^{p_0}\). Inside, the absolute value of the Gaussian argument is at least \(z/2\). The integrated power times the density bound is at most \(2Mze^{-z^2/8}/(1-p_0)<2\), since the maximum of \(ze^{-z^2/8}\) is \(2e^{-1/2}\). Thus the constant 4 is valid. Nonzero constants also satisfy the inequality.

⟨1⟩2. **Coefficient norms and the two moments.** Fix a maximum-coefficient monomial. In each conditioned affine integral the coefficient polynomial retaining it has the selected coefficient and is nonzero almost surely. The latter follows by writing a nonzero polynomial in one variable and using Fubini with the zero sets of its coefficient polynomials, with constants as the base case. Following this choice through all \(k\) variables gives \(\mathbb E_e|P_1/c(P_1)|^{-1/8}\le4^k\). Orthogonality of square-free monomials under the Gaussian law and concavity give \(\mathbb E_e|P_1/c(P_1)|^{1/8}\le(2^k)^{1/16}<2\). Both arguments include \(k=0\). The two determinants in `jc-coupling` step 1 are monic multiaffine and their ratio equals \(g/h\) almost surely for each exterior where the Schur data exist. At each fixed deterministic energy the inverses of principal deletions exist off a null set. The moments of \(|g|/(h A_{\rm rat})\) of orders \(1/16\) and \(-1/16\) are at most \(\sqrt{2\cdot4^3}<12\) by Cauchy–Schwarz. This proves both inequalities (5.1) by Markov. When the port edge is a bridge, the neighbour sets of the ports lie in disjoint components of the deleted graph, so \(g=h\) and \(P=D_p\).

⟨1⟩3. **Conditional entropy.** The untilted conditional expectation of \(Y=\max(1,h A_{\rm rat}/|g|)^{1/16}\) is at most 13. For a conditional tilt density \(f\), Jensen gives \(\mathbb E_e f\log Y\le\mathbb E_e f\log f+\log\mathbb E_eY\). It applies first to bounded truncations of \(\log Y\), then by monotone convergence. Splitting the positive logarithm into the factor involving \(A_{\rm rat}\) and the one involving \(Y\) proves (5.2) with the conditioning and \(\mu\)-average of `jc-coupling` (b).

⟨1⟩4. **The capped weight.** The mark and row law agree with `jc-coupling` (c) and use only potentials of the doubly deleted graph. The quantities \(m_e,H_e\) can be taken measurable, for instance \(\{H_e>r\}=\{\mathbb P_e(W>r)>0\}\) for rational \(r\). On \(m_e>0\), take the threshold \(\epsilon=(m_e/(24H_e))^{16}\). The mark mass where \(|g|/h\le\epsilon A_{\rm rat}\) is bounded by \(12H_e\epsilon^{1/16}=m_e/2\). Multiplying the remaining mass by its minimum coupling yields (5.4) with prefactor \(h/(2\cdot24^{16})\). When \(m_e=0\) the convention gives zero.

For every row of the original square the left port has horizontal coordinate \(\lfloor bn/2\rfloor\), the source lies on the left of the cut and all landings are on the right, as required by `sr-resampling` (1). Its constant is \(1/(40\cdot16^4)\). With \(U=\|p\|^2,V=\|z\|^2\), \(UV/(U+V)\ge1/2\), since \(U,V\ge1\). The cap supplies \(e^{-17n^\alpha/8}\). This is exactly the estimate before tilting in `jc-coupling` step 7, with the remaining expectation \(\int \mathbb E_e(W|g|)\,d\lambda\) and prefactor \(e^{-17n^\alpha/8}/(80\cdot16^4)\). Fubini applies to the nonnegative functions, and the cap also bounds this remaining expectation by \(4M^2n^{\alpha/2}\). Substitution of (5.4) and the hypothesis (5.5) yields the printed joining prefactor and exponent. With
\[
 c_0=\log(160\cdot16^4\cdot24^{16}/h),\qquad
 U(n)=(A_1+17/8)n^\alpha+c_0,
\]
the dyadic sum of `jc-criterion` (1) equals
\((A_1+17/8) k^{\alpha-1}/[2(1-2^{\alpha-1})]+(c_0+\log2048)/k\) for \(k\ge n_*\ge n_0\), and tends to zero also for \(\alpha=0\). Hence that criterion applies to both scales and proves the stated conditional existence. The entropy estimate \(\log(H_e/m_e)\) follows immediately by integrating \(\log(W/m_e)\) against \(W/m_e\) where \(m_e>0\).

## 4. An exterior pole on each original square

⟨1⟩1. **Residue and probability.** In the square of radius \((bn)^2\), the sites \(i=u_1-(1,0)\), \(x=i-(1,0)\) lie in \(N_1,\mathsf F_0\), respectively, even in an outermost seam row and at \(bn=2\). Splitting \(\mathsf F_0=\{x\}\cup R\) gives
\[
 K_{ii}=E+c^\top G_Rc+\frac{(-h-{d'}^\top G_Rc)^2}{v_x-E-{d'}^\top G_Rd'}
\]
by block inversion with the direct \(-h\) hopping from \(i\) to \(x\). The union of the supports of \(c,d'\) has at most eight elements. The scalar averaging in §1 step 5 at exponent \(1/2\) gives an entry cost at most \(2(1+4\sqrt2 M)<7\). The union and Markov bounds thus give a failure probability at most \(448\sqrt{32h}<1/2\) for the entry cutoff \(1/(32h)\). On the retained event each bilinear correction is at most \(h/2\), which yields \(|k_0|,|\xi_x|\le3\), \(|\beta|\ge h/2\) in the report's notation. The interval for \(v_x-\xi_x\) has length \(h^2e^{-n}/32\) and its translate by \(\xi_x\) lies in \([-4,4]\). Independence costs at least its length times \(\rho(4)\). There \(K_{ii}\ge4e^n-3\ge e^n\). Multiplying by the retained probability proves (6.1), uniformly over all the stated parameters.

⟨1⟩2. **The exterior tilt.** Conditioning at each fixed \(E,\mathrm{row}\) on \(\{\log(1+\|K\|)\ge n\}\) gives the reciprocal-probability density bound \(64e^n/[h^2\rho(4)]\). The event involves only \(\mathsf F_0\), so the fresh variables retain the base Gaussian conditional law and \(D_{\rm loc}=0\). The log moment under this tilt is at least \(n\). This establishes the counterexample to the proposed inference from an exponential density cap.

For the actual mark, use the probability reference \(dE/4\) times the uniform row and Gaussian law. Its density is \(4W/Z\le4M^2/Z\). If the separately hypothesised lower bound \(Z\ge e^{-An^\alpha}\int_I q_n^b\) holds, `sr-window` (e) gives \(\int_Iq_n^b\ge4^{1-2b}Q_n^b\). With the floor already checked, this gives exactly the cap \(4M^2 4^{2b-1}(128n^2/c_-)^b e^{bn\theta_++An^\alpha}\) at \(n\ge n_1\). The two bounds on the joined mass in (4.1) and `sr-resampling` are both lower bounds on that mass, so they supply no lower bound for \(Z\) by comparison.


## 5. The quarter-moment rate

⟨1⟩1. **A finite-domain lower bound.** The two-row rectangle of \(n+1\) columns with its bottom endpoints obeys the precise horizontal-separation condition of `sr-quarter` (1). For each \(E\in I\), the Gaussian detuning interval \([E+1,E+2]\) has probability at least \(\rho(4)\). The event on the rectangle has probability at least \(\rho(4)^{2(n+1)}\). On it the inverse Neumann series in the hopping has nonnegative entries and converges, since the detunings are at least 1 and \(4h<1\). Retaining exactly the horizontal bottom path gives \(h^n/2^{n+1}\) as a lower bound for the Green entry. Taking the quarter power and the expectation yields the stated bound on \(F_n(E)\).

⟨1⟩2. **Limit and separation.** Apply `sr-quarter` (c) at this fixed \(h<1/64\) and fixed energy, then use the same bound for every \(E\in I\). It gives
\[
 \sup_{E\in I}\gamma(E)
 \le \frac{\ell}{4}+16+\log(2\pi)+\frac{\log 2}{4}<\frac\ell4+19.
\]
For the last inequality, \(\log(2\pi)<2\) by \(2\pi<44/7<e^2\), and \(\log2<1\). By §1, \(\theta>\ell/2>\ell/4+19\) and \(\theta\le r_-\). This rules out \(r_+\le\min_I\gamma\) for the specified exponent and domain supremum.

## 6. Full repair of the bounded-Schur-norm counterexample

Fix \(0<h\le1/8\) and \(E=0\) on the full open rectangle \(\{0,1,2\}\times\{0,1\}\). The ports \(u_1,u_2\) are the bottom sites in columns 0 and 1. The source is \(x=(0,1)\), the only fresh site. The detector is column 2. In the exterior, order the sites as \(y=(1,1)\), \(t'=(2,1)\), \(z'=(2,0)\), and let \(G_0\) be the inverse there. All conditional calculations use one standard Gaussian at \(x\) and the mark of (5.3) with cap \(|g|\le1\).

⟨1⟩1. **Centre and open set.** For \(u\ge16/h^4\), the three exterior potentials at the centre are \(1+h^2/u^2,\ u^2+h^2u,\ 1/u\). In elimination order \(z',t',y\), the pivots are \(1/u,u^2,1\). Back substitution gives
\[
 G_0 e_y=(1,h/u^2,h^2/u)^\top,\qquad
 (G_0)_{z'z'}=u+h^2u^2(1/u^2+h^2/u^4)=u+h^2+h^4/u^2.
\]
At general exterior values write
\[
 K=h^2(G_0)_{yy},\qquad b'=h^2[(G_0)_{yy}+(G_0)_{yz'}],\qquad
 s'=h^2(e_y+e_{z'})^\top G_0(e_y+e_{z'}).
\]
Take the open set where the inverse exists and
\[
 \tfrac12<(G_0)_{yy}<2,\qquad \|G_0e_y\|<2,\qquad
 h^2/2<b'<2h^2,\qquad |(G_0)_{z'y}|<1,\qquad (G_0)_{z'z'}>u/2.
\]
The centre satisfies all strict inequalities, so this set has positive Gaussian probability. Here \(h^2/2<\|K\|<2h^2\) and \(s'\ge h^2(u/2-3/2)\ge h^2u/3\), as \(u\ge9\). At the centre \(K=h^2\), \(h^2\le b'\le2h^2\), and \(s'\ge h^2u\).

⟨1⟩2. **Exact response and cap bounds.** With \(v\) the Gaussian at \(x\), let \(l=b'/(v-K)\). The off-diagonal blocks between \(x\) and the exterior are \(-h e_y\) and its transpose, while the two port sources on the deleted graph are \(h e_x\) and \(h(e_y+e_{z'})\). Solving these block equations gives the two deleted responses
\[
 w_1=(hl/b')(1,hG_0e_y),\qquad
 w_2=(l,hG_0[(1+l)e_y+e_{z'}]).
\]
Appending the fixed port components gives \(p,z\) of `sr-resampling`. The port shifts at \(E=0\) are \(h^2l/b'\) and \(s'+b'l\), and \(g=h(1+l)\). Thus the cap is exactly \(l_0\le l\le l_0+2/h\), with \(l_0=-1-1/h\), and \(|1+l|\le1/h\) throughout. In particular the \(y\) coordinate of the second response obeys
\[
 |(w_2)_y|\le h|(G_0)_{yz'}|+h|1+l||(G_0)_{yy}|<h+2<3
\]
on the open set. The \(z'\) coordinate satisfies \(|(w_2)_{z'}|\ge hu/2-1\ge hu/3\). These estimates use the cap on \(1+l\) directly in the response. Thus the squared norm off the detector is at most \(1+4/h^2+9\), counting the second port, \(x\), and \(y\). With \(u\ge16/h^4\), \((hu/3)^2\ge 1+4/h^2+9\) (multiply by \(h^6\) and use \(h\le1/8\)). The detector intensity ratio is at least \(1/2\). The source intensity ratio equals \([1+(b'/(hl))^2+h^2\|G_0e_y\|^2]^{-1}\), which is at least \(1/2\) whenever \(|l|\ge1/h\) because \(4h^4+4h^2<1\).

⟨1⟩3. **Conditional mean.** Let \(\Lambda=b'(s'+b'l_0)\), the \(d'\) of the report. Since \(|b'l_0|\le4h\), throughout the open set
\[
 \Lambda\ge \frac{h^2}{2}\left(\frac{h^2u}{3}-4h\right)\ge \frac{h^4u}{8}
\]
using \(u\ge48/h\), which follows from \(u\ge16/h^4\). At the centre the corresponding bound is \(\Lambda\ge h^4u/2\). Divide the mark by \(\rho(s'+b'l_0)>0\). Its second Gaussian density factor becomes \(e^{-\Lambda(l-l_0)-(b')^2(l-l_0)^2/2}\). On \([l_0,l_0+1/\Lambda]\), for \(\Lambda\ge256\) this factor is at least \(e^{-2}\) and \(1/h\le|l|\le2/h\). Also \(|h^2l/b'|\le4/h\), \(|K+b'/l|\le 2h^2+2h^3\le2\), and
\[
 \rho(K+b'/l)\,\frac{b'}{l^2}\ge \rho(2)h^4/8.
\]
This is the original local Gaussian mass per unit \(l\) on that interval. Both intensity ratios are at least \(1/2\) there by step 2. The normalised-by-\(\rho(s'+b'l_0)\) mean of the mark is consequently at least \(a'_h/\Lambda\), with \(a'_h=e^{-2}\rho(2)\rho(4/h)h^4/32\). At the centre, \(b'\ge h^2\) allows \(|h^2l/b'|\le2/h\) and Gaussian mass per unit \(l\) at least \(\rho(2)h^4/4\). This verifies the report's centre constant \(a_h=e^{-2}\rho(2)\rho(2/h)h^4/16\) as well.

⟨1⟩4. **Entropy.** Use \(a=a'_h\) on the open set and \(a=a_h\) at the centre. Set \(\Lambda_0(a)=\max\{256,4[\log(4M/a)]^2\}\) and assume \(\Lambda\ge\Lambda_0(a)\). On the part of the cap where \(l-l_0\ge1/\sqrt\Lambda\), the rescaled second density factor is at most \(e^{-\sqrt\Lambda}\), the first density is at most \(M\), and the intensities are at most one. Dividing by the rescaled mean from step 3 gives tilted probability at most \(M\Lambda e^{-\sqrt\Lambda}/a\le1/4\). The last inequality uses \(\log\Lambda\le\sqrt\Lambda/2\) for \(\Lambda\ge256\) and \(\sqrt\Lambda/2\ge\log(4M/a)\). Thus \([l_0,l_0+1/\sqrt\Lambda]\) has tilted probability \(p\ge3/4\). Its original Gaussian probability \(q\) is at most \(2Mh^4/\sqrt\Lambda\le1/\sqrt\Lambda\), since \(|l|\ge1/h\) on the interval. Integrating the relative entropy separately on this event and its complement by Jensen bounds it below by \(p\log(1/q)-\log2\), which is at least \(\tfrac14\log\Lambda-\log2\).

For \(u\ge\max\{16/h^4,8\Lambda_0(a'_h)/h^4\}\), this proves on the entire open set the lower bound \(\tfrac14\log(h^4u/8)-\log2\). The norm lies in a fixed bounded interval with positive lower endpoint. Consequently a locally bounded function of that norm alone cannot bound the conditional entropy, even almost surely over the exterior for this fixed graph and energy. At the explicit centres the norm equals \(h^2\) and \(u\ge\max\{16/h^4,2\Lambda_0(a_h)/h^4\}\) gives the same entropy estimate with \(\Lambda\ge h^4u/2\).

## 7. Dependency and novelty audit

The directly used node inputs `jc-enclosure`, `b-upper`, `b-inputs`, `sr-window`, `r-floor`, `a-abel-rate`, `a-width`, `y-certified`, `jc-coupling`, `sr-resampling`, `jc-criterion` and `sr-quarter` are each marked accepted in `dag.md`. The dependencies on `b-upper` are on the log chart, pairing, resolvent identities and scalar-mean proof, all verified at the new parameters above. The much higher disorder threshold of its original contraction is irrelevant to those steps. The existing `jc-window` is a comparison for the novelty claim. Its quotient proof has been reproduced with the new constants in §2. The sample-uniform floor obstruction of `jc-rectangle` and the single shared vertex of `jc-column` are comparisons only.

- The new enclosure improves both endpoints of `jc-enclosure` on the common disorder range, and shrinks its width bound from \(232L/\ell\) to \(50L/\ell\) (strict in both cases). The finite-distance prefactor has changed. The improvement in the joining estimate over `jc-window` (a) is its asymptotic linear-loss coefficient at fixed \(h\).
- The conditional coefficient scale retains the numerator of the coupling ratio, adding the two-sided conditional tail control and the weighted lower bound to the unconditional small-ball result of `jc-coupling`. The exterior integral is a new sufficient hypothesis for the same joining criterion.
- The pole obstruction tests generic exterior density caps on the original squares. The rectangle obstruction tests the conditional entropy of the actual capped mark and uses the Gaussian density at the second Schur shift. It is distinct from the conditional-coupling floor example of `jc-rectangle`. Neither example estimates its share of the original distant plateau.
- The quarter-moment separation is an explicit obstruction to reversing the particular one-sided comparison in `sr-quarter`. The bound is uniform over \(I\) at the exponent \(1/4\). The missing square-root joining estimate, (5.5), and equality with the zero-width Abel rate all remain open.

## 8. Deterministic checks

Both commands ran from the project root and passed.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch36/check.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/review36_scratch/check.py
```

The author script checks rational inequalities, finite cut geometry, and the centre's rectangle identities. The referee script independently bounds the exponential constants by rational Taylor brackets, checks the two-cut identity by exact rational inversion on a clipped two-dimensional patch, and checks both port shifts and the response bounds at a perturbed exterior with \(G_{yy}=3/2\). These are checks of constants and finite identities. The estimates and limits above use analytic bounds.

## 9. Statements that may enter the record as accepted

1. **Finite-distance plateau bound and spatial-rate enclosure.** Fix \(\ell=\log(1/h)\ge10^7\). Set \(L=\log\ell,\ m=\lfloor\ell/40\rfloor,\ b_*=4Mh\ell,\ \delta=12\ell^{-3/2},\ s=1-\delta\) and
   \[
     \theta=-\log b_*-\frac{41L}{40(m+2)},\qquad \theta_+=-\log b_*+\frac{9L}{\ell},\qquad
     H_*=\frac{4.8}{\delta}(2m+3)^2e^{\theta(m+1)},\qquad C=16Mh^s e^\theta H_*+B ,
   \]
   where \(B\) is the explicit exterior-energy constant of `sr-window` (a), equivalently the \(B\) in REPORT36 §3 step 6. At every integer \(d\ge1\), in finite open squares and on the plane, \(Q_d\le C(1+\sqrt d)e^{-\theta d}\). On the plane at this fixed \(h\),
   \[
    \theta\le r_-\le r_+\le r^{\rm A}_0\le\theta_+,\qquad \theta_+-\theta<50L/\ell.
   \]
   Inputs are `jc-enclosure` steps 1–3, `b-upper` steps 6–9, `b-inputs` (a–c), `sr-window` (a), `r-floor` (1), (2) and step 4, `a-abel-rate` (d), and `a-width` (a,d).

2. **Original-square joining with explicit linear loss.** With the preceding constants, \(I=[-2,2]\), \(v_n=1+2M(2n^2+1)\), \(n\ge n_1\) of `sr-window` (d), and \(b=2,3\),
   \[
    \frac{\int_I q_{bn}}{\int_I q_n^b}\ge
     \frac{c_-e^{-bn(\theta_+-\theta)}}{1024(bn)^2 v_n^{b-1} C^b(1+\sqrt n)^b},
   \]
   where \(q_k\) is the mark density on the original square of radius \(k^2\) with detector \(x_1\ge k\) and \(c_-\) is exactly `r-floor` (1). Inputs are the preceding result, the unrounded floor of `r-floor`, `y-certified` (c,d), and `sr-window` (d,e).

3. **Conditional scale and weighted lower bound.** In the adjacent-port setting of `jc-coupling`, for \(0<h\le1,\ |E|\le2\), at every exterior with the Schur data defined, let \(c\) be the maximum absolute monomial coefficient and
   \[
    A_{\rm rat}=\frac{c(\det[X+\beta_0\mathbf 1^\top])}{c(\det X)}
   \]
   on the \(k\le3\) fresh sites, with both polynomials equal to 1 if \(k=0\). Under the conditional base Gaussian law each of
   \[
    \mathbb P_e\bigl(|g|/h\le\epsilon A_{\rm rat}\bigr),\qquad
    \mathbb P_e\bigl(|g|/h\ge A_{\rm rat}/\epsilon\bigr)
   \]
   is at most \(12\epsilon^{1/16}\) for \(0<\epsilon<1\). For any absolutely continuous changed law of `jc-coupling` (b),
   \[
    \mathbb E_\mu\log^+(h/|g|)\le16D_{\rm loc}+16\log13+\mathbb E_\mu\log^+(1/A_{\rm rat}).
   \]
   For the capped mark \(W\) of `jc-coupling` (c), \(m_e=\mathbb E_e W,\ H_e=\operatorname{ess\,sup}_e W\),
   \[
    \mathbb E_e(W|g|)\ge\frac{h\,m_e A_{\rm rat}}{2\cdot24^{16}}(m_e/H_e)^{16},
   \]
   with right side zero on \(m_e=0\). Its conditional tilt entropy is at most \(\log(H_e/m_e)\) on \(m_e>0\). The earlier input is the setting and determinant identity of `jc-coupling`.

4. **Exterior-integral implication.** Fix \(\ell\ge10^7\), \(0\le\alpha<1\), and use the capped mark, uniform seam row, and exterior law of `jc-coupling` (c) with Lebesgue energy on \(I\). Suppose
   \[
    \int m_e A_{\rm rat}(m_e/H_e)^{16}\,d\lambda
      \ge e^{-A_1n^\alpha}\int_I q_n^b
   \]
   for some \(A_1\ge0\), \(n_*\ge n_0\) of `sr-window`, and every \(n\ge n_*\), \(b=2,3\). Here \(\lambda\) integrates the energy, row and exterior Gaussians, with zero integrand when \(m_e=0\). Then
   \[
    R_I(n,b)\ge\frac{h}{160\cdot16^4\cdot24^{16}}e^{-(A_1+17/8)n^\alpha},\qquad r_-=r_+ .
   \]
   Inputs are statement 3, `jc-coupling` (c) step 7, `sr-resampling` (1), and `jc-criterion` (a,b). The displayed mass bound is a hypothesis.

5. **Exterior density-cap obstruction on the original squares.** For fixed \(\ell\ge10^7\), \(b=2,3\), \(n\ge1\), every seam row of `jc-coupling` (c) and every \(E\in I\), the exterior Gaussian law gives
   \[
     \mathbb P(\log(1+\|K\|)\ge n)\ge h^2\rho(4)e^{-n}/64 .
   \]
   Conditioning this exterior law on the event separately at each energy and row gives density at most \(64e^n/[h^2\rho(4)]\), zero conditional fresh-site entropy, and tilted log moment at least \(n\). This concerns the constructed exterior tilt. The earlier node used is `jc-coupling` for the geometry and \(K\). The scalar proof from `b-upper` step 9 is reproduced at the exponent \(1/2\) in the audit.

6. **Bounded-norm obstruction to controlling conditional entropy.** For each fixed \(0<h\le1/8\) at \(E=0\), use the full six-site rectangle, ports, launch, detector and cap of §6. Put \(a'_h=e^{-2}\rho(2)\rho(4/h)h^4/32\) and \(d''_0=\max\{256,4[\log(4M/a'_h)]^2\}\). For every \(u\ge\max\{16/h^4,8d''_0/h^4\}\) there is the explicit positive-probability open set in §6 on which \(h^2/2<\|K\|<2h^2\) while the relative entropy of the actual conditional capped-mark law is at least \(\tfrac14\log(h^4u/8)-\log2\). No locally bounded function of \(\|K\|\) alone can bound this entropy uniformly over exteriors. Inputs are the mark definitions of `sr-resampling` and `jc-coupling`. The exterior inverse and the entropy estimate are proved in §6.

7. **Separation for the specified worst quarter moment.** At fixed \(\ell\ge10^7\) and \(I=[-2,2]\),
   \[
    \sup_{E\in I}\gamma(E)\le\ell/4+16+\log(2\pi)+(\log2)/4
      <\ell/4+19<\theta\le r_- .
   \]
   In particular the reverse comparison \(r_+\le\min_I\gamma\) is false. Inputs are `sr-quarter` (1), (c) and statement 1.

