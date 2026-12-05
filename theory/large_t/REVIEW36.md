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
These are two of the terms bounded in `jc-enclosure` (4), which proves (3.1) also at non-tips. Thus this step uses the wide-radius switch already audited in that node, whose scope includes deterministic clipping. It does not apply the narrower radius in the statement of `r-switch`.

For \(p=s/s_0\), \(0<p<1\), \(p\ge0.99\), and
\[
 1-p=\frac{12\ell^{-3/2}-\ell^{-2}}{1-\ell^{-2}}\le13\ell^{-3/2}.
\]
Also \(h<b_*<1\). Jensen on \(|G_{0u}|^{s_0}\mathbf 1_{\rm bad}\) gives (3.2). The numerical comparison follows from \(13/(40\cdot3000)-0.99/300<-1/400\), since \(\sqrt\ell>3000\).

⟨1⟩2. **The terminal integral.** The comparison in `jc-enclosure` step 3 bounds the sum of the absolute logarithmic costs of the density, Jacobian, and \(\Delta_m\), so its factor 2 applies with \(|\Delta_m|^s\), and its image still lies in \(|w_i|\le\ell\). The log chart in `b-upper` step 6 gives the same Jacobian \(h^m|\prod_i r_i|\) and cofactor \(|\prod_i r_i|^{-1}|w_m-E-h/r_m|^{-1}\). The cutoffs on the first \(m\) potentials give \(|r_i+1/r_{i-1}|\le2\ell/h\), with the reciprocal omitted at \(i=1\), because \(\ell+2\le2\ell\). Bounding their Gaussian densities by \(M\), the sign sum and comparison cost give the prefactor \(2(2Mh)^m\); the last density remains in \(H\). Splitting at one gives \(H\le1+2M/\delta\le1/\delta\) since \(2M<4/5\) and \(\delta<1/5\). For \(y<-D\), the pole shift has modulus greater than \(4\ell\) and \(|w_m-E|\le\ell+2\le2\ell\). Hence \(H(y)\le(2/h)^s e^{sy}\) and its weighted tail is at most \((2/h)^s e^{-D}=2^s h^{1-s}/(4\ell)\le1\).

⟨1⟩3. **Pairing and first-cut cost.** A nonterminal negative escape or a positive escape forces a pair with a negative log followed by a positive log, because a magnitude greater than \(4\ell/h\) can cancel only a magnitude greater than \(2\ell/h\) with opposite sign. The first log cannot positively escape. Each pair is disjoint from the other pairs by the signs of its logs. With \(\beta=2\ell/h\), each branch of the pair region has one of the two magnitudes larger than \(2\beta\) and their difference at most \(\beta\). The log-area on each branch is bounded by \(\int_2^\infty \log((x+1)/(x-1))\,dx/x\le \int_2^\infty4\,dx/x^2=2\). The ratio belongs to \([1/2,2]\), so the integrand's log weight is at most 2. The allowance 16 per pair in (3.3) is valid. In a paired terminal coordinate also charge \(\delta^{-1}\) for \(H\); an unpaired terminal coordinate costs at most \(\delta^{-1}g_f+1\). For \(j\) pairs, integrating the remaining free coordinates costs at most \(g_f^{m-2j}\delta^{-1}(1+\delta/g_f)\) and the starts have at most \(\binom mj\) choices. This proves the first inequality of (3.3) upon summing and dividing by \(b_*^m\).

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

⟨1⟩1. **Abel endpoint.** The first inequality of `r-floor` (2) uses the bracket base, \(c_-\) of (1), and the fixed width \(\eta=\tfrac12 e^{-10\ell^{3/2}}\). Its step 4 bounds the loss in that base by the report's expression. The \(1/\ell\) here covers the remaining deletion, Gaussian-density, minor/gradient, and height terms after the explicit shell loss \(647\ell^{-3/2}\). On the present range \(L>16\), \(8L/\ell<1/50000\) and \(\sqrt\ell>3000\). Using \(-\log(1-z)\le z/(1-z)\), the loss multiplied by \(\ell\) is at most \(8.01 L+647/3000+1.01+1<9 L\). Therefore the first Abel floor gives \(Q_d^{\rm A}(\eta)\ge c_-e^{-\theta_+d}\), \(\theta_+=-\log b_*+9L/\ell\). The limit at this particular fixed positive width exists by `a-abel-rate` (d). The applicable parts of `a-width` (a,d) give \(r_-\le r_+\le r_0^{\rm A}\le r^{\rm A}(h,\eta)\), because \(h<20/237\). The upper bound on the plateau gives \(\theta\le r_-\). The width is \(41L/[40(m+2)]+9L/\ell<50L/\ell\). No distance-dependent Abel width is used.

⟨1⟩2. **Joining and the source of the exponential cost.** For all \(d\ge1\), `y-certified` (c,d) gives \(Q_d\ge Q_d^{\rm A}(\eta)/(128d^2)\) because \(h\) lies in its certified range. In the unchanged original squares, `sr-window` (d) at \(bn\ge n_1\) gives \(\int_Iq_{bn}\ge Q_{bn}/4\); part (e) at \(n\ge n_1\) gives \(\int_I q_n^b\le2v_n^{b-1}Q_n^b\). The denominator is positive. Inserting the sharpened floor at \(bn\) and (3.5) at \(n\) gives (4.1), since \(4\cdot2\cdot128=1024\). The power is of the annealed density at common energy. At fixed \(h\), the logarithmic cost of the other factors is \(O_h(\log n)\). In particular the cost from this bound divided by \(n\) tends to \(b(\theta_+-\theta)>0\); each tail supremum in `jc-criterion` (1) is then bounded below by a positive constant. The argument compares two different one-length exponents and has no seam-row sum.

## 3. Conditional coupling and weighted criterion

⟨1⟩1. **Affine comparison.** At \(p_0=1/8\), factoring out \(|a|\ge|b|\) and splitting at distance one gives \(1+2M/(1-p_0)<2\). In the other nonconstant case, set \(z=|b/a|>1\) and normalise by \(|b|^{-p_0}\). Outside distance \(z/2\) of the pole the integrand is at most \(2^{p_0}\). Inside, the absolute value of the Gaussian argument is at least \(z/2\); the integrated power times the density bound is at most \(2Mze^{-z^2/8}/(1-p_0)<2\), since the maximum of \(ze^{-z^2/8}\) is \(2e^{-1/2}\). Thus the constant 4 is valid. Nonzero constants also satisfy the inequality.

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

For the actual mark, use the probability reference \(dE/4\) times the uniform row and Gaussian law; its density is \(4W/Z\le4M^2/Z\). If the separately hypothesised lower bound \(Z\ge e^{-An^\alpha}\int_I q_n^b\) holds, `sr-window` (e) gives \(\int_Iq_n^b\ge4^{1-2b}Q_n^b\). With the floor already checked, this gives exactly the cap \(4M^2 4^{2b-1}(128n^2/c_-)^b e^{bn\theta_++An^\alpha}\) at \(n\ge n_1\). The two bounds on the joined mass in (4.1) and `sr-resampling` are both lower bounds on that mass, so they supply no lower bound for \(Z\) by comparison.

