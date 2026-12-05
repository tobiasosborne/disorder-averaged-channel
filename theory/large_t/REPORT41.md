# Early physical crossings on a Gaussian strip

## 1. Summary

1. **PROVED.** For every fixed open width \(W\ge2\), \(h=J/\sigma>0\), launch row and \(0<f<1\), the physical first crossing satisfies
   \[
   2H_-(d)<\log(JT_f(d))\le \log h+34H_+(d)
   \tag{1}
   \]
   eventually. Here \(H_-^2=d/(1000kB_\nu\log\mathsf A_d)\) is exactly the scale of `q-gap`, and the upper bound is the existing `q-crossing` (c). In particular the limit of \(\log\log(JT_f)/\log d\) is \(1/2\), including at width two. Equations (11)–(14) give finite lower-bound tests and an explicit sufficient onset. The factor 2 buys room for the energy-cell estimate below.
2. **PROVED.** Both early hypotheses of `tp-criteria`, (3) and (5) there, hold. The true boxed Abel fraction is uniformly at most \(D_d(2H_-)\) for \(2\eta\ge h e^{-2H_-}\), where (9) gives \(D_d(2H_-)\to0\). The cell fraction at all cell widths \(w\ge h e^{-H_-}\) is at most \(4[eD_d(2H_-)+N e^{-H_-}]/\pi\). This proves the excess estimates by bounding their positive terms directly.
3. **PROVED.** A block of \(m\) Gaussian columns with ideal contacts has mean transmission norm at most \(C_T\Lambda^m\) at **every** complex energy in the closed upper half-plane, with \(C_T\) in (2). For arbitrary environments the full resolvent between the two ports obeys the simultaneous, clipped product bound (4).
4. **PROVED.** Under real absolute-mark integration, \(k_s+k j_H\) fresh columns carrying one clipped transmission cost at most \(\Lambda^{k_s+k j_H}/2\) in the ground-state norm when \(H\ge H_c\), \(2\eta\ge he^{-H}\). Equations (2), (3), (6) specify every constant. The same columns carry the real mark and the positive-width test. This gives a strict Abel rate gain (15), of order at least \(1/(1+\log^2(h/(2\eta)))\) as \(\eta\downarrow0\).
5. **REFUTED.** On a two-row ladder a bounded marked quotient trajectory permits exponential growth of the unnormalized exterior-square norm. Formula (16) gives the compensating passive-line stretch explicitly.
6. **CONJECTURE** (subjective probability 75%). At every fixed \(W,h,f\), the factors \(1/\sqrt{\log d}\) and \(\sqrt{\log d}\) in the two sides of (1) can both be removed. Neither sharp bound is proved here. Sections 5 and 6 give the remaining normalization problem and a sufficient test for the sharp lower bound.

These are author proof states. A referee of a different model is to check the report, in particular the change of measure in §3.3 and the physical row in §3.4.

## 2. Notation and constants

The Hamiltonian is \(\widetilde H=\operatorname{diag}(v)-hA\) in the dictionary's \(\sigma\)-units, with independent standard Gaussians. The finite box, \(N=(2d^2+1)W\), \(P_{\rm box}\), and \(\mathcal C_d(w)\) are those of `tp-criteria`. All matrix norms below are Euclidean operator norms. \(b_j(x)=u_j(o)u_j(x)\) for real normalized eigenvectors. All estimates are uniform in the two port rows.

| Local notation | Relation to the dictionary and nodes |
|---|---|
| \(\zeta=2\eta\) | Dimensionless exponential time rate. The Green entry **evaluated at a marked eigenvalue** uses height \(\zeta\). The Plancherel energy density of the same Abel average uses height \(\eta\). |
| \(t_I(z)\) | The forward transmission matrix of an isolated longitudinal interval \(I=[a,b]\), with the two ideal contacts of `q-rate`, proof step 13. Its norm equals \(2h\|R^{LR}_{ba}(z)\|\). |
| \(S_I\) | Log stretch of the real marked unit line across \(I\) in the two-dimensional quotient of `q-rate`. The time horizon is written \(S=\sigma T\). |
| \(H,\,m_H,\,b_H\) | Test height, number of tested columns, and total number of columns including an unrestricted initial segment. The subscript on \(b_H\) distinguishes this length from a spectral mark. |

Use \(K_0,\Lambda,D_{\rm c},B_s,R_s,k_s,k\) of `q-rate` (4)–(8), \(C_3,\mathsf a_*,\mathsf F_{\rm poly},\mathsf A_d\) of `q-crossing` (a),(c), and \(a_0,v_\nu,B_\nu,j_H\) of `q-gap` (1). In particular \(k_s\) and the eigenfunction ratio \(R_s\) are uniform on the real band. Put
\[
 s=3/4,\quad K_t=.96(K_0-5)^s,\quad q_0=4h^s/K_t<\Lambda/2,
 \quad C_T=2W R_s+\frac{W^2(2h)^s}{\Lambda K_t(1-q_0)}.
 \tag{2}
\]
For \(H\ge1\) set
\[
 j_H=\left\lceil\frac{2^{16}\pi(1+H)^2}{a_0v_\nu}\right\rceil,
 \quad m_H=k j_H,\quad b_H=k_s+m_H,\quad
 H_c=\max\{1,\log(16B_sR_sD_{\rm c}^{k_s} C_T)\}.
 \tag{3}
\]
The width dependence is through these formulas and the quoted `q` constants, including the smoothing of a word in dimension \(W(2W+1)\). No choice of a particular band maximizer is required for the new block estimates.

## 3. Proofs

### 3.1. Mean transmission of a fresh block

**Statement.** For \(m\ge1\), at all \(z\) with \(\Im z\ge0\), one has \(\mathbb E\|t_{[1,m]}(z)\|\le C_T\Lambda^m\).

⟨1⟩1. On the real band this follows from a first moment, including when the spectator channels expand exponentially. For a fixed real transfer product \(g\) with expanding singular values \(e^{x_1}\ge\cdots\ge e^{x_W}\ge1\), its largest transmission singular value is \(1/\cosh x_W\le2e^{-x_W}\) by `q-rate`, proof step 13. Let \(B_0(g)\) be its mean inverse quotient stretch over invariant flags. The flag first chooses a Lagrangian \(L\), then a uniform normal \(e\) to a hyperplane of \(L\). The inverse stretch is \(\|(g|_L)^{-*} e\|\), in orthonormal frames, by the volume formula in `q-rate`, step 14. The least stretch on any such \(L\) is at most \(e^{x_W}\) by the singular-value min-max principle. Projecting on its least-stretch input direction gives \(B_0(g)\ge e^{-x_W}/W\), since the mean absolute coordinate is at least the mean squared coordinate \(1/W\). Further, \(\mathbb E B_0(g)=\int\mathcal V_E^m1\,d\omega\le R_s\lambda(E)^m\), by the positive eigenfunction. This proves the first summand in (2).

⟨1⟩2. Outside the band work first at height \(y>0\), with contacts \(-ihI\) on the end columns, counted twice for one column. Fix a source site \(j\) and put \(F_i=\mathbb E|R^{LR}_{ij}|^s\). The scalar Schur formula in \(v_i\) is a numerator independent of \(v_i\) divided by \(v_i-\xi\). By `s-energy` (b) the conditional law tilted by that power puts mass at least \(1-20e^{-25/4}>.96\) on \(|v_i|\le5\). On this event the modulus of the row diagonal \(v_i-E-i(y+\text{contact strength})\) is at least \(|E|-5\). The row equation and subadditivity at \(s=3/4\) thus give \(K_t F_i\le\mathbf1_{i=j}+h^s\sum_{l\sim i}F_l\). Iterate this positive inequality. The remainder after \(p\) steps is at most \(q_0^p y^{-s}\), and the walk from the first to the last column needs at least \(m-1\) steps. This gives \(F_i\le q_0^{m-1}/[K_t(1-q_0)]\) there. The real contacted inverse exists because a null vector has zero end amplitudes by taking imaginary parts and then vanishes by the column equations. Fatou gives the same bound at height zero. The real contact matrix is contractive (`q-rate`, step 13), so every transmission entry has modulus at most one. Bound its norm by the sum of its entrywise \(s\)-powers and use \(q_0^{m-1}\le\Lambda^{m}/\Lambda\). This gives the second summand of (2).

⟨1⟩3. For each sample the matrix \(2h R^{LR}_{m1}(z)\) is a bounded rational analytic matrix on the upper half-plane, continuous on the real line and vanishing at infinity. Its phase convention has no effect on its norm. Each entry equals the Poisson extension of its real-axis boundary values. Indeed, writing the kernel as \([(t-z)^{-1}-(t-\bar z)^{-1}]/(2\pi i)\) and closing the contour above gives precisely the value at \(z\). The triangle inequality, positivity of the Poisson kernel and Tonelli now give a Poisson average of the **unweighted** real-energy expected norms. Steps 1–2 bound that average by \(C_T\Lambda^m\). In particular this extension uses the global maximum \(\Lambda\), even when the real mark is at another energy.

### 3.2. A deterministic test inside the resolvent at a marked energy

**Statement.** In any finite open strip let \(o_1=0<x_1=n\), \(z=E+i\zeta\), \(\zeta>0\). For any collection of interior intervals separated by at least one unused column,
\[
 \zeta|G_{xo}(z)|\le\prod_I L_I(E,\zeta),\qquad
 L_I=\min\!\left(1,\frac{h}{2\zeta}(1+h/\zeta)^2\|t_I(E+i\zeta)\|\right).
 \tag{4}
\]

⟨1⟩1. For \(I=[a,b]\), \(0<a\le b<n\), write \(R^I\) for the bare isolated interval and \(R^{\ge a}\) for the box to the right of the cut just before \(a\). The two resolvent identities at the cuts give, in whole-column coordinates, for any target column \(y>b\),
\[
 G_{y0}=hR^{\ge a}_{ya}G_{a-1,0}
       =h^2R^{\ge a}_{y,b+1}R^I_{ba}G_{a-1,0}.
 \tag{5}
\]
The first formula has the decoupled inverse on its left, and the second uses the decoupled inverse on its right inside \(R^{\ge a}\). Only one longitudinal coupling \(-hI\) crosses each cut. The first factor in the last product has norm at most \(1/\zeta\).

⟨1⟩2. Write \(R^L,R^{LR}\) for the isolated inverse after adding the left contact and then both contacts. Twice using the rank-\(W\) resolvent identity gives
\[
 R^I_{ba}=(I-ihR^L_{bb})R^{LR}_{ba}(I-ihR^I_{aa}).
\]
Each exterior factor costs at most \(1+h/\zeta\), since the loaded inverses remain dissipative. Substitute in (5). Use the resulting inequality at precisely those blocks whose multiplier is below one, from right to left. At the next cut the new target column is \(a-1\), still strictly past that next interval. The final untested column entry has norm at most \(1/\zeta\). Compression to the chosen port rows proves (4). Selection of intervals here is deterministic given their matrices and introduces no union bound.

### 3.3. Contraction of the jointly tested real transfer

**Statement.** Let \(V=\mathcal V_E\) be the real positive kernel at \(|E|\le K_0\) with positive eigenfunction \(e_E\). In \(b_H\) consecutive fresh columns leave the first \(k_s\) free. In the following \(m_H\) columns multiply the real path integrand by \(L_I(E,\zeta)\) of (4). Call this nonnegative block kernel \(K\). For \(H\ge H_c\) and \(\zeta\ge he^{-H}\),
\[
 K e_E\le \tfrac12\Lambda^{b_H} e_E .
 \tag{6}
\]

⟨1⟩1. On \(|S_I|\le4H\) drop \(L_I\le1\). On the tested \(m_H\) columns the resulting kernel evaluated at \(e_E\) is at most \(\lambda(E)^{m_H} e_E/8\), uniformly in the initial flag. Indeed the **endpoint** Fourier estimate in `q-gap`, proof step 2, majorizes this indicator by \(4\operatorname{sinc}^2(S_I/(8H))\). Its precise multiplier bound after division by the ground-state kernel normalization is \(32H\sqrt{\pi/(j_Ha_0v_\nu)}\le1/8\). Only the endpoint displacement is used. Applying \(V^{k_s}\) contributes \(\lambda(E)^{k_s}\).

⟨1⟩2. On the complementary event, smooth the input **before** drawing the tested columns. By `q-rate` (7), the prefix \(V^{k_s}\) tested on a nonnegative function is bounded by \(B_s\) times its invariant-flag integral. Bound the outgoing eigenfunction by its maximum. For each fixed tested word and each initial passive plane the input line is now uniform. Its two-dimensional quotient product \(b\) has determinant one in orthonormal frames. With \(S=\log\|b e_\theta\|\), the law \(e^{-S}d\theta/\pi\) of \(S\) is symmetric. The outgoing angle has Jacobian \(e^{-2S}\), the inverse product has log stretch \(-S\) there and its singular values are the same unordered pair as those of \(b\). Thus
\[
 \int_{|S|>4H} e^{-S}\,d\theta/\pi
    =2\int_{S>4H}e^{-S}\,d\theta/\pi\le2e^{-4H}.
 \tag{7}
\]
The test \(L_I\) depends on the word and \(z\) alone. It can be held fixed in this angular integral, even though its correlation with the real product can be arbitrary.

⟨1⟩3. For \(h/\zeta\le e^H\), (4) gives \(L_I\le2e^{3H}\|t_I\|\). Now average the unweighted word by §3.1. The large-displacement part of \(K e_E\), divided by \(\Lambda^{b_H}e_E\), is at most \(4 B_s R_s D_{\rm c}^{k_s} C_T e^{-H}\le1/4\), using \(\Lambda\ge D_{\rm c}^{-1}\). The small-displacement part is at most \(1/8\) in the same normalization. Their sum proves (6). In particular there is no replacement of the true width-dependent quantity by a frozen current in this argument.

### 3.4. From tested blocks to the physical Abel window

**Statement.** For \(d-1\ge k_s\), put
\[
 J(d,H)=\left\lfloor\frac{d-1-k_s}{b_H}\right\rfloor,\quad
 C_A=\frac{2K_0Wh\pi\mathsf a_*^2 C_3}{1-\Lambda},\quad
 U_d^{\rm tail}=\frac{2dM q_0^d}{1-q_0}+2e^{-(K_0+d-4h)^2/2}.
 \tag{8}
\]
Assume the floor hypotheses in §3.5. Uniformly for \(H\ge H_c\), \(2\eta\ge he^{-H}\),
\[
 \frac{Q^{\rm A}_{\rm box}(\eta)}{P_{\rm box}}
 \le D_d(H):=
 C_A\frac{\Lambda^{d-1}}{\mathsf F_{\rm poly}}\,2^{-J(d,H)}
 +N\sqrt{U_d^{\rm tail}/\mathsf F_{\rm poly}} .
 \tag{9}
\]

⟨1⟩1. Expand the finite-box time probability in eigenvectors and integrate each cosine at exponential time rate \(\zeta=2\eta\). This gives the signed row identity of `q-reduction`, proof step 1,
\[
 Q^{\rm A}_{\rm box}(\eta)
 =\mathbb E\sum_{x,j} b_j(x)\,\zeta\,\Im G_{xo}(E_j+i\zeta).
 \tag{10}
\]
Indeed the \(k\)-th term on the right has the second factor \(b_k\zeta^2/[(E_k-E_j)^2+\zeta^2]\). The sum over \(x\) is over the target. For \(|E_j|>K_0\) the squared mass is at most \(U_d^{\rm tail}\) by `tp-energy` (c). The absolute contribution of all such time rows after integration is at most \(N\sqrt{U_d^{\rm tail}P_{\rm box}}\). For each time and landing, split the two amplitude factors, restricting just one to those rows. The square of each factor is at most \(N\) times the corresponding sum of squared marks. Apply Cauchy–Schwarz after summing and averaging.

⟨1⟩2. At \(|E_j|\le K_0\), (4) majorizes each absolute row by \(|b_j|\prod L_I(E_j,\zeta)\). At fixed \(E\) these test functions depend only on interior potentials. The exact two-port change of variables `q-rate` (a) therefore represents this integrand by the **absolute-mark** transfer, with the multipliers on precisely the same words. Integration over either port does not move their arguments away from \(E\). From the launch end of the \(n-1\) interior columns use \(\lfloor(n-1-k_s)/b_H\rfloor\) blocks of §3.3, leaving at least \(k_s\) final columns to smooth the terminal field. There is at least one unused column between tested intervals.

⟨1⟩3. The terminal field has fibre \(L^2(d\theta/\pi)\) norm at most \(\mathsf a_*\) by unitarity of the join and port chart in `q-rate`, proof step 3. The last \(k_s\) unrestricted columns thus give the scalar bound \(B_s\mathsf a_*\) by (7) of that node and Cauchy–Schwarz. Bound this constant by \(B_s\mathsf a_* e_E/\min e_E\), apply the remaining untested column kernels and (6) to the tested kernels in pullback order, then use \(\max e_E/\min e_E\le R_s\). The left port density transported through its chart preserves its fibre \(L^2\) norm and its positive input has integral at most \(\mathsf a_*\). Including \(h\pi\) from the physical port integral, the tested band density per landing is bounded by
\[
 h\pi\mathsf a_*^2 C_3\,\Lambda^{n-1}\,
 2^{-\lfloor(n-1-k_s)/b_H\rfloor},
\]
since \(\Lambda^{-k_s}\le D_{\rm c}^{k_s}\) and \(C_3=(1+B_s)R_sD_{\rm c}^{k_s}\). This bound also holds conditional on the outside data, wherever the port charts are defined. The singular charts have zero measure as in `q-rate` (a). Integrate over band length \(2K_0\), sum \(W\) rows and the geometric series over \(n\ge d\), then add step 1. Dividing by \(P_{\rm box}\ge\mathsf F_{\rm poly}\) proves (9).

### 3.5. Both early criteria, effective crossing and exponent

**Statement.** Use \(L=d^2\), \(F=\mathsf F_{\rm poly}\), \(A=\mathsf A_d\), \(H_-=H_-(d)\) as in the cited nodes. With \(U,\beta,C\) from `q-confinement` (2),(5), take
\[
 \begin{gathered}
 H=2H_-,\quad S_{\max}=e^H/h,\quad
 f_1=8h S_{\max}\sqrt U e^{-\beta d^2/2}/F,\quad
 f_2=C e^{-\beta d^2/8}/F .\\[-2pt]
 d^2\ge W,\qquad d^2\ge n_{\rm floor}+1,\qquad n_{\rm floor}-1\ge2k_s,\quad
 d-1-k_s\ge d/2,\quad H_-\ge1,\quad 2H_-\ge H_c,\quad
 k_s\le k B_\nu H_-^2 .
 \tag{11}
 \end{gathered}
\]
Here \(n_{\rm floor}\) is \(n\) of `q-crossing` (a), and \(C\) is for \(m_0=W\). If also \(f_2<1\) and \((eD_d(H)+f_1)/(1-f_2)<f\), then \(\log(JT_f)>2H_-\).

⟨1⟩1. Under (11), \(j_H\le B_\nu H^2\) by `q-gap` (1) at \(H\ge1\). Hence \(b_H\le5k B_\nu H_-^2\), and \(J(d,H)\ge100\log A-1\). The band contribution to (9) is bounded by \(2 C_A A^{1-100\log 2}\). The second term tends to zero since \(N,\Lambda^{d-1}/F\) have polynomial growth, \(q_0<\Lambda/2\) and the other exponential is Gaussian in \(d\). In particular \(\mathrm{Ex}_d\le D_d(2H_-)\) in `tp-criteria` (5), since the subtracted frozen average is nonnegative.

⟨1⟩2. For all \(0<S\le S_{\max}\), positivity gives \(\bar p_{\rm box}(S)\le e Q^{\rm A}_{\rm box}(1/(2S))\) by retaining times \(u\le S\). The full ordinary-window and plateau comparison in `q-confinement` (5) now yields the finite test after (11). The \(8hS_{\max}\) allowance bounds the ordinary cut at every shorter time. This proves a statement about the first crossing without assuming the fraction is monotone.

⟨1⟩3. The cell identity `tp-criteria` (2) uses the time kernel \((w/\pi)\operatorname{sinc}^2(wu/2)\). Majorize its squared sinc by \(l(u)=\min(1,4/(wu)^2)\). On \([0,S_{\max}]\) the primitive of \(p_{\rm box}/P_{\rm box}\) is at most \(eD_d(H)u\), so integration by parts against the decreasing \(l\) gives at most \(eD_d(H)\int_0^{S_{\max}} l\). The integral over all times of \(l\) is \(4/w\). Beyond \(S_{\max}\) the instantaneous bound \(p_{\rm box}\le NP_{\rm box}\) follows by Cauchy–Schwarz on the eigenfunction sum. Consequently
\[
 \sup_{w\ge h e^{-H_-}}\mathcal C_d(w)
 \le (4/\pi)\,[eD_d(2H_-)+N e^{-H_-}].
 \tag{12}
\]
Since \(H_-\) grows faster than \(\log N\), this proves (3) of `tp-criteria` by positivity of the subtracted probability. Neither proof requires pointwise comparison of currents or a sign assumption about a neighboring level.

⟨1⟩4. Here are closed-form coarse constants for a persistent onset, in addition to the smaller per-distance tests. Write \(X=d+1\). Obtain \(a,p\ge1\) with \(A\le aX^p\) by the following explicit monomial prescription applied to the displayed constants of `q-crossing` (a),(c). In the expression \(A=2+d+N+\Lambda^{d-1}/F\) first cancel exponential powers of \(\Lambda\) in the ratio using (1) there and replace \(\Lambda^{d-n_{\rm floor}}\) by \(\Lambda^{-(4k+1)}\). Use \(m\le X\), \(n_{\rm floor}+1\le(4k+3)X\), \(N\le3WX^2\), \(D_{\rm ext}=64(1+M)N\). Expand \(1/p_m\), \(1/\mathsf b_{\rm abs}\) by their displayed products, and replace \(1/\mathsf b_{\rm cut}\) by the sum of \(2\) and \([2(n_{\rm floor}+1)\mathsf a_*^2 C_3^2D_W/\mathsf b_{\rm abs}]^{1/\epsilon_W}\). Use \(e^{B_m}=e^{B_0/t_0}[8mR_s/(\mathsf p_{\rm S}p_m)]^{1/t_0}\). This leaves only sums, products and nonnegative powers of monomials with positive coefficients. For a sum take the sum of coefficients and maximum power, for a product multiply coefficients and add powers, and for \(r\)-th powers take the \(r\)-th power of the coefficient and multiply the exponent by \(r\). Enlarge both outputs to at least one. All quantities used here are explicitly defined by those two statements. Define
\[
 \begin{split}
 L_0&=\sqrt{2000kB_\nu(\log a+p)},\qquad
 B_1=\max(1,H_c,\sqrt{k_s/(kB_\nu)}),\\
 C_D&=2+2M/(1-q_0),\\
 C_*&=1+2e C_A+3eW\sqrt{aC_D}+8a\sqrt U+aC .
 \end{split}
 \tag{13}
\]
It suffices for the **lower** half of (1) to take every integer \(d\) at least
\[
 d_0=2+\left\lceil\max\left\{64,W,4k+4,2k_s+4,
 (L_0 B_1)^4,\ 8[2+\log(2/\Lambda)]/\beta,\
 2\log(2/\Lambda),\
 32(p+3)^2/(\log2)^2,\ 4C_*/f\right\}\right\rceil .
 \tag{14}
\]
Indeed \(\log A\le(\log a+p)\sqrt X\), \(d\ge X/2\), giving \(H_-\ge X^{1/4}/L_0\). Also \(H_-\le\sqrt d\). All size tests (11) follow, since \(d\le n_{\rm floor}\le d+4k+1\). For the three error terms use \(F^{-1}\le aX^p\Lambda^{-d}\). The Gaussian tail satisfies \(e^{-(K_0+d-4h)^2/2}\le (\Lambda/2)^d\) at (14), giving \(U_d^{\rm tail}/F\le a C_D X^{p+1}2^{-d}\). Both cut exponentials, even with \(e^{2\sqrt d}\) for the dynamic cut, cost at most \(2^{-d}\) after multiplication by \(\Lambda^{-d}\) at (14). Finally \(X^{p+3}\le2^{d/4}\) since \(\log X\le\sqrt{2d}\), and \(2^{-d/4}\le1/X\) for \(d\ge64\) by differentiation. Since \(A\ge X\), these estimates give \(eD_d(H)+f_1+f_2\le C_*/X\). The finite test follows for \(X>4C_*/f\). In particular the explicit constant in front of \(\sqrt{d/\log(d+1)}\) can be taken to be \(2/[1000kB_\nu(p+\log a/\log2)]^{1/2}\). Together with `q-crossing` (c) this proves the limit claimed in §1.

### 3.6. A gap between the positive-width rate and the plateau rate

**Statement.** With \(H=\max\{H_c,\log(h/(2\eta))\}\), at every \(\eta>0\),
\[
 r^{\rm A}_W(h,\eta)-r_W(h)
 \ \ge\ \min\left\{\frac{\log2}{b_H},\frac12\log(\Lambda/q_0)\right\}>0 .
 \tag{15}
\]

⟨1⟩1. Hold \(\eta,H\) fixed and send \(d\) to infinity in the absolute, undivided estimate of §3.4. Its two terms are \(C_A\Lambda^{d-1}2^{-J(d,H)}\) and \(N\sqrt{U_d^{\rm tail}P_{\rm box}}\). The box plateau has \(d\)-th root tending to \(\Lambda\) because `q-rate` (4) gives the full-strip limit and `q-confinement` (5) gives a superexponentially small absolute difference at \(L=d^2\). The limsup of the \(d\)-th root of the sum is therefore at most \(\max\{\Lambda\,2^{-1/b_H},\sqrt{q_0\Lambda}\}\).

⟨1⟩2. Integrate the dynamic cut estimate of `q-confinement` (5) against exponential time of mean \(1/(2\eta)\). The absolute discrepancy is at most \(4h\sqrt U e^{-\beta d^2/2}/\eta\), also superexponential at fixed width parameter. The full Abel rate exists by `q-abel` (b). Taking negative logs gives (15). Equation (3) specifies the small-\(\eta\) dependence without interchanging an integrated limit with a pointwise width limit.

### 3.7. What the exterior square gives on the ladder

**Statement (PROVED / REFUTED).** At \(W=2\), for each input passive line \(F=\mathbb R v\) with \(\|v\|=1\), and each minimal unit representative \(e\in F^\omega\cap F^\perp\),
\[
 \|g^{[F]}e\|=\frac{\|(\wedge^2g)(v\wedge e)\|}{\|gv\|}.
 \tag{16}
\]
A polynomial bound on the unnormalized exterior-square norm from a bounded marked quotient trajectory fails even on arbitrarily long open ladders.

⟨1⟩1. A symplectic \(g\) maps \(F^\omega\) onto \((gF)^\omega\). Subtracting the orthogonal projection of \(ge\) on \(gv\) gives the minimal representative of its quotient class. Its norm times \(\|gv\|\) is the parallelogram area on the right, proving (16). When the two potentials are independent there is no fixed symmetric and antisymmetric decomposition because in the sum/difference basis the transverse potential has off-diagonal entry \((v_{i1}-v_{i2})/2\), nonzero almost surely. The line \(F\) moves with the columns.

⟨1⟩2. In the equal-row word \(v_{i1}=v_{i2}=E+2h\) of `q-ladder` (a), let \(v\) be the expanding antisymmetric unit eigenvector and \(e\) any symmetric unit pair. These vectors belong to orthogonal symplectic channels. For \(n=6j\) the symmetric block is the identity, while the other maps \(v\) to \(r^n v\), \(r=(3+\sqrt5)/2\). All intermediate marked quotient norms are bounded above and below by the maximum norm of the six powers of the symmetric matrix and its reciprocal. At \(n=6j\) the numerator of (16) is \(r^n\) and its quotient is one. Continuity gives positive-probability Gaussian neighborhoods for strictly relaxed bounds at each finite length. This refutes the proposed implication for raw minor norms of the product. It gives no obstruction to the normalized, word-averaged test in (7).

## 4. Checks

From the project root run

```sh
nice -n 10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 theory/large_t/scratch41/check41.py
```

The script checks the two successive geometric cut identities and the signed contact-removal factors on two interior intervals of a rational \(2\times14\) ladder. It also checks both real transmission singular values on the entire ladder. In detail the characteristic polynomial of \(4[g^tg+(g^tg)^{-1}+2I]^{-1}\) equals the square of that of \(t^*t\), because \(4/(e^{2x}+e^{-2x}+2)=1/\cosh^2 x\). Both polynomial coefficients and resolvent products are computed in exact arithmetic. The Fourier coefficient \(32/\sqrt{2^{16}}=1/8\) was reproduced independently. These are identity and constant checks. The distance claims use the analytic estimates, with no sampled asymptotics. Sources are the project nodes cited in the proofs and their source reports and referee records. No external literature input beyond those nodes is used.

## 5. What failed and what is there instead

The pole-free numerator in `tp-abel` (3) can increase from zero upon introducing a height, even at width two (`tp-ladder`). The exterior-square numerator in (16) can grow exponentially with bounded marked motion. The integrated physical Abel excess nevertheless tends to zero. Equation (10) locates the real transfer in the actual probability law, while (5) permits a positive-width test at the same random energy inside each spectral row. The angular symmetry (7) bounds both displacement tails by \(2e^{-4H}\), absorbing the factor \(2e^{3H}\) from the cuts and the contacts.

At \(H=c\sqrt d\), (9) gives only a bounded number of contractions as \(d\) grows, against the ratio \(\Lambda^{d-1}/\mathsf F_{\rm poly}\). Even a small threshold \(c>0\) leaves this mismatch in powers of distance. On the late side `q-crossing` prices large partial quotients with a Gaussian tail and pays the same polynomial normalization and a union over cuts. Neither estimate proves the sharp two-sided statement. The physical limit profile in `tp-criteria` (4), its scale, and uniformity as \(W\) grows remain open.

## 6. What to do next

For the lower bound at \(H=c\sqrt d\), the proof gives a test involving one real-energy integral of fresh block transmissions. Use the same block placement as in §3.4, and set
\[
 \mathcal I_d(c)=\sup_{\zeta\ge h e^{-c\sqrt d}}\frac{1}{P_{\rm box}}
 \mathbb E\sum_{x,j:\,|E_j|\le K_0}|b_j(x)|\prod_I L_I(E_j,\zeta).
\]
Here the test length is \(b_H\) at \(H=c\sqrt d\). If \(\mathcal I_d(c)\le f/e-\delta\) from a specified distance for some explicit \(c,\delta>0\), (10) and the tail and cut errors in §§3.4–3.5 give the sharp lower crossing once those errors sum to less than the margin. This sufficient test eliminates the full-box positive-width resolvent and its complex passive planes. What remains is the normalization of a product-weighted absolute-mark integral at a bounded number of macroscopic blocks. Configurations which give large absolute-mark weight but small squared-mark weight may force the use of (10) inside the angular integral. I put 35% on this test at the sharp scale and 75% on the sharp two-sided crossing itself.

For the upper bound an effective two-sided soft-boundary comparison would permit pricing the partial-quotient maximum in units of \(\sqrt d\) under physical squared marks. It must also pay for the isolation step `q-crossing` (7) for short level spacings. The auxiliary CLT of `tp-bridge` gives neither comparison. I put 45% on obtaining both using the two-sided passive lift on an open ladder. The existing \(O(\sqrt{d\log d})\) upper bound was used without modification.
