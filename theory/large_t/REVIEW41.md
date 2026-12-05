# Referee report on REPORT41

## Verdicts

| Summary item | Verdict | Finding |
|---|---|---|
| 1. Physical first crossing and exponent | **CORRECT** | The strict lower bound holds from the closed-form onset (14). The upper bound and its distance tests come from `q-crossing` (c). |
| 2. Both early hypotheses of `tp-criteria` | **CORRECT** | The true Abel and cell fractions themselves tend to zero uniformly over the two stated width ranges. Their normalisation is the physical boxed plateau. |
| 3. Contacted transmission and deterministic cuts | **CORRECT** | The first-moment estimate is uniform over the closed upper half-plane. The clipped product holds in every finite open strip with the indicated column separation. |
| 4. Jointly tested transfer and Abel rate gain | **CORRECT AFTER REPAIR** | The block estimate holds with its printed constants. The rate proof below gives the ordinary-to-Abel cut calculation at the claimed constant. |
| 5. Exterior-square obstruction | **CORRECT AFTER REPAIR** | The quotient identity and the unrestricted-flag counterexample hold. The proof below also realises the obstruction with an actual eigenstate marked at two physical ports. |
| 6. Sharp two-sided square-root scale | **NOT PROVED** | This is stated as a conjecture. The present denominator and block count leave the logarithmic losses. |

I used the node statements and their repairs as the authority for the inputs. The direct proof inputs `s-energy`, `q-rate`, `q-gap`, `q-crossing`, `q-confinement`, `q-reduction`, `tp-energy`, `tp-criteria`, `q-abel` and `q-ladder` are all accepted in `dag.md`. `tp-current` and `tp-abel` are accepted and identify the comparators in `tp-criteria`. The estimates here use their positivity. `tp-open` and `q-open` describe the prior state of the problem.

## Notation

Fix an integer \(W\ge2\), \(h>0\), and the open strip with independent standard Gaussian site potentials. Use the dictionary's \(\sigma\)-units, \(S=\sigma T\), and \(JT=hS\). In this review \(\mathcal H\) is the report's positive block threshold \(H\), \(j(d,\mathcal H)\) is its integer \(J(d,H)\), and \(\zeta=2\eta\) is the dimensionless exponential time rate. The marked-energy resolvent has height \(\zeta\). The energy-integrated Plancherel resolvent for the same average has height \(\eta\). Use \(\mathcal B_d=[-d^2,d^2]\times[1,W]\), \(P_{\rm box}\), \(b_j(x)\), \(N\), and the target \(x_1\ge d\) of `tp-criteria`. All launch and landing rows are allowed.

## Proof audit

### ⟨1⟩1. Mean transmission, §3.1

On the band, `q-rate` (a) and proof steps ⟨1⟩13–14 use real symplectic transfer products \(g\). The eigenvalues of \(g^tg\) are paired reciprocally, with top \(W\) singular values \(e^{x_1}\ge\cdots\ge e^{x_W}\ge1\). The ideal contacts give \(\|t\|=1/\cosh x_W\le2e^{-x_W}\). For a real invariant flag, first choose the Lagrangian \(L\), then its unit normal \(e\) to the passive hyperplane in \(L\), modulo sign. The quotient stretch is the height of \(ge\) above that hyperplane's image. Its reciprocal is \(\|(g|_L)^{-*}e\|\), since \((g|_L)^{-*}e\) is normal to the image and has dot product one with \(ge\). By min–max the least singular value of \(g|_L\) is at most \(e^{x_W}\). Project on the corresponding input singular direction in this reciprocal norm. The expected modulus of that coordinate of \(e\) is at least its second moment \(1/W\). Thus the Haar mean \(\mathsf B_0(g)\) of the inverse quotient stretch is at least \(e^{-x_W}/W\). At \(|E|\le K_0\) the expectation of \(\mathsf B_0(g)\) is \(\int \mathcal V_E^m1\,d\omega\le R_s\lambda(E)^m\), by majorising \(1\) by \(e_E/\min e_E\) and using `q-rate` (7). This gives \(2WR_s\Lambda^m\).

For \(|E|\ge K_0\) and positive height \(y\), let \(F_i=\mathbb E |R^{LR}_{ij}(E+iy)|^{3/4}\). The Schur complement represents that row entry as a numerator independent of \(v_i\) divided by \(v_i\) minus a complex shift. It allows a deterministic imaginary contact on the diagonal, including a double contact on a one-column slab. By `s-energy` (b) the conditional tilted mass on \(|v_i|\le 5\) is at least \(1-20e^{-25/4}>24/25\). One can check the latter comparison by truncating the positive exponential series at degree 12 to get \(e^{25/4}>500\). On this event the modulus of the row diagonal is at least \(K_0-5\). If the numerator vanishes the same inequality holds with zero on the left. The row equation and subadditivity at \(s=3/4\) therefore give
\[
K_t F_i\le \mathbf1_{i=j}+h^s\sum_{l\sim i}F_l,\qquad
K_t=(24/25)(K_0-5)^s.
\]
All loaded inverse norms are at most \(1/y\) by the imaginary part of their quadratic forms. The iterated remainder at depth \(a\) is bounded by \(q_0^a y^{-s}\), where \(q_0=4h^s/K_t\). The point-source walk needs at least \(m-1\) steps between the two end columns, giving \(q_0^{m-1}/[K_t(1-q_0)]\). The expression for \(K_0\) in `q-rate` gives \(K_t>8h^sD_0\), \(D_0=4+W/h\), so \(q_0<1/(2D_0)\le\Lambda/2\). At zero height the contacted inverse exists for every real sample by the end-column imaginary-part test and recurrence of `q-rate` step ⟨1⟩13. Fatou gives the same bound there by taking \(y\downarrow0\) at fixed \(m,E\). The real scattering matrix is unitary, hence every transmission entry has modulus at most one. Sum its entrywise \(s\)-powers, bounding the matrix norm by this sum, and use \(q_0^{m-1}\le\Lambda^{m-1}\). This gives the second term of \(C_T\) in (2), including \(m=1\).

For each sample \(2hR^{LR}_{m1}(z)\) is analytic in the open upper half-plane and continuous on its closure, with no poles there, and tends to zero as \(|z|\to\infty\). Entrywise, integration against \([(t-z)^{-1}-(t-\bar z)^{-1}]/(2\pi i)\) on the real axis yields the value at \(z\) by closing the contour in the upper half-plane. This kernel is the nonnegative Poisson kernel of integral one. The norm and the disorder expectation are thus bounded by the Poisson average of the real-axis expected norms. The summed constant \(C_T\) bounds that average for every \(z\), with no continuity modulus in \(E\) required.

### ⟨1⟩2. Deterministic resolvent, §3.2

Each exact cut has off-diagonal coupling \(-hI\). Across the cut before \(a\) the decoupled right inverse multiplies the full inverse on the left, while at the cut after \(b\) within that right interval the decoupled interval inverse multiplies the full right inverse on the right. This gives (5) with the factors in the printed order. For the left load \(-ihP_a\), the inverse identity gives \(R^I_{ba}=R^L_{ba}(I-ihR^I_{aa})\). For the right load \(-ihP_b\) it gives \(R^L_{ba}=(I-ihR^L_{bb})R^{LR}_{ba}\). These two formulas also hold for \(a=b\). The three dissipative inverse bounds cost respectively \(1/\zeta\), \(1+h/\zeta\), \(1+h/\zeta\), and \(\|t_I\|=2h\|R^{LR}_{ba}\|\). Apply the resulting cut inequality only at intervals with tested multiplier below one, in decreasing column order. Between two intervals at least one unused column ensures that the preceding target \(a-1\) is strictly beyond the next interval. The final inverse block costs \(1/\zeta\), and the port entries are compressions. This proves (4) simultaneously for every permitted set of intervals and real exterior sample.

### ⟨1⟩3. Block contraction, §3.3

At each deterministic real \(E\) on the band, let \(P=\mathcal V_E\), with \(Pe_E=\lambda(E)e_E\). Let \(S_I\) be the endpoint log stretch of the tested \(m_{\mathcal H}\) columns. It is the sum of the increments used in the imaginary-tilt kernel of `q-gap` proof steps ⟨1⟩1–2. In particular it is precisely the endpoint argument of that Fourier calculation. The restriction \(|S_I|\le4\mathcal H\) is majorised by \(4\operatorname{sinc}^2(S_I/(8\mathcal H))\). The triangular Fourier density of the squared sinc has maximum \(4\mathcal H\) and support \([-1/(4\mathcal H),1/(4\mathcal H)]\). Including the multiplier four, `q-gap` bounds the restricted kernel in ground-state norm by
\[
\lambda(E)^{m_{\mathcal H}}16\mathcal H\int_{\mathbb R}e^{-j_{\mathcal H}a_0v_\nu t^2/4}\,dt
=\lambda(E)^{m_{\mathcal H}}32\mathcal H\sqrt{\frac{\pi}{j_{\mathcal H}a_0v_\nu}}
\le\tfrac18\lambda(E)^{m_{\mathcal H}}.
\]
Here \(a_0v_\nu>0\) and \(j_{\mathcal H}\) is `q-gap` (1). Discarding \(L_I\le1\) and applying the prefix costs \(\lambda(E)^{k_s}\) on \(e_E\).

For the remaining event first apply the smoothing bound \(P^{k_s}\mathsf H\le B_s\int\mathsf H\,d\omega\) from `q-rate` (7) to the nonnegative continuation. Its test word is fresh and independent of the prefix. Now hold the entire tested word and each input passive plane fixed. If \(b\) is the induced area map, \(S=\log\|be_\theta\|\) and \(\phi=b\cdot\theta\), the outgoing angle has Jacobian \(e^{-2S}\). The inverse stretch at \(\phi\) has logarithm \(-S\), and \(e^{-S}d\theta=e^{S}d\phi\). The two singular values of \(b\) and \(b^{-1}\) agree as unordered pairs, so the pushforward of the finite measure \(e^{-S}d\theta/\pi\) by \(S\) is symmetric. Both tails together therefore cost at most \(2e^{-4\mathcal H}\). In this calculation \(L_I(E,\zeta)\) is fixed because it depends on the word and the deterministic complex energy alone. The terminal \(e_E\) is bounded by \(\max e_E\).

For \(\zeta\ge he^{-\mathcal H}\), the cut bound gives \(L_I\le 2e^{3\mathcal H}\|t_I(E+i\zeta)\|\). After angular integration use the unweighted word expectation from ⟨1⟩1, and then divide by \(\Lambda^{k_s+m_{\mathcal H}}e_E\). The large-displacement part is at most
\[
4 B_sR_sD_{\mathrm c}^{k_s}C_T e^{-\mathcal H}\le1/4
\]
by `q-rate` (7), \(\Lambda\ge D_{\mathrm c}^{-1}\), and \(\mathcal H\ge H_c\). The total is at most \(3/8\) in this normalisation, so the claimed \(1/2\) holds. The averaging order is essential. The proof treats \(L_I\) and the real product as functions of the same word throughout.

### ⟨1⟩4. Physical Abel average in the box, §3.4

For real eigenvectors the exact finite-box expansion integrates each cosine to \(\zeta^2/[(E_j-E_k)^2+\zeta^2]\). For the resolvent convention \((\widetilde H-z)^{-1}\), the imaginary part of its \(k\)-th eigenvalue term at \(z=E_j+i\zeta\) is \(\zeta/[(E_j-E_k)^2+\zeta^2]\). This verifies (10), as in `q-reduction` proof step ⟨1⟩1 with its rate parameter renamed \(\zeta\). In the part of (10) with \(|E_j|>K_0\), restrict the first time amplitude to these levels and leave the second full. At each time and landing their squared moduli are bounded by \(N\) times the corresponding sums of squared marks. Cauchy–Schwarz in the exponential time law, disorder and the sum over landings bounds the absolute value of this group's signed contribution by \(N\sqrt{U_d^{\rm tail}P_{\rm box}}\). The unnormalised off-band squared mass is bounded by \(U_d^{\rm tail}\) of (8) by `tp-energy` (c). This is its estimate for this very box and squared-mark law. The floor hypotheses and \(d-1\ge k_s\) used below are sufficient also for the off-band calculation in that node, which comes from `q-rate` step ⟨1⟩11 independently of its in-band requirement \(d\ge k_s+2\).

For an in-band landing \(x_1=n\) use the clipped product on the interior intervals of (6) in (10). The upper bound is a sum of the positive marks \(|b_j(x)|P_I(E_j)\), with \(P_I(E)=\prod_I L_I(E,\zeta)\). For fixed off-port data this is a bounded measurable energy test. The change of variable for \(v_x\) in `q-rate` (a), proof steps ⟨1⟩1–2, cancels \(|u_j(x)|^2\) and evaluates the test at the integration energy \(E\). The remaining integration at \(v_o=h\tan\theta\) gives (1) of that node with the same test. Thus \(P_I(E)\) depends on the same fresh interior words in the positive angular pullback. Neither integration assigns an independent copy of the potentials to the positive-height factor. Null charts may be assigned the value zero, using `q-rate` (a) and its proof steps ⟨1⟩1–3. Conditioning on the exteriors and both passive endpoint columns leaves all \(n-1\) interior Gaussian columns independent.

Use \(\lfloor(n-1-k_s)/b_{\mathcal H}\rfloor\) tested blocks starting at the left of the interior, then untested columns, reserving the last \(k_s\) for terminal smoothing. The left input function, transported by the left port chart, has normalised angular \(L^2\) norm \(\mathsf a_*=(1/(2\sqrt\pi h\pi))^{1/2}\). The right terminal field pulls back the right port function by the join and chart and has fibre \(L^2\) norm at most \(\mathsf a_*\) on every plane, by `q-rate` step ⟨1⟩3. Use \(L^1(\omega)\le\mathsf a_*\) and (7) to smooth it to at most \(B_s\mathsf a_*\). Majorise by \(B_s\mathsf a_*e_E/\min e_E\), iterate (6) and the unrestricted kernel on the remaining columns, and pair against the left input. Its integral is at most \(\mathsf a_*\). The power \(\Lambda^{n-1-k_s}\) is bounded by \(D_{\mathrm c}^{k_s}\Lambda^{n-1}\), and \(\max e_E/\min e_E\le R_s\). Including \(h\pi\) from changing to normalised angle gives at most
\[
h\pi\mathsf a_*^2C_3\Lambda^{n-1}\,2^{-\lfloor(n-1-k_s)/b_{\mathcal H}\rfloor}
\]
for the tested absolute-mark density at a single landing. Here \(C_3=(1+B_s)R_sD_{\mathrm c}^{k_s}\) covers all constants. Integrate over band length \(2K_0\), use at most \(W\) landings per column, and sum the geometric series for \(n\ge d\). Together with the off-band rows this gives the undivided estimate
\[
Q^{\mathrm A}_{\rm box}(\eta)\le C_A\Lambda^{d-1}2^{-j(d,\mathcal H)}+N\sqrt{U_d^{\rm tail}P_{\rm box}},\qquad
C_A=\frac{2K_0Wh\pi\mathsf a_*^2C_3}{1-\Lambda}.
\tag{R1}
\]
This is uniform in the indicated height and all rows. Dividing by \(P_{\rm box}\ge\mathsf F_{\rm poly}\) from `q-crossing` (a) gives (9).

### ⟨1⟩5. The two hypotheses and the first crossing, §3.5

Let \(H_-=\sqrt{d/(1000kB_\nu\log\mathsf A_d)}\) with the exact constants of `q-gap` (1) and `q-crossing` (c). Set \(\mathcal H=2H_-\) and \(S_{\max}=e^{2H_-}/h\). Under (11), \((1+\mathcal H)^2\le4\mathcal H^2\) and the ceiling cost is at most \(\mathcal H^2\), giving \(j_{\mathcal H}\le B_\nu\mathcal H^2\). The extra prefix satisfies \(k_s\le kB_\nu H_-^2\). Thus \(b_{\mathcal H}\le5kB_\nu H_-^2\), so \(j(d,\mathcal H)\ge100\log\mathsf A_d-1\). Consequently the first term of \(D_d(2H_-)\) is at most \(2C_A\mathsf A_d^{1-100\log 2}\). The second tends to zero by the polynomial floor, \(q_0<\Lambda/2\), and the Gaussian energy allowance. These estimates are valid simultaneously for all \(2\eta\ge h e^{-2H_-}\), a range which includes \(\eta\ge (h/2)e^{-H_-}\) as in `tp-criteria` (5). That equation takes the positive part after subtracting the integrated frozen fraction \(\mathbb E_{\rm mark}[(1+(\eta/c(E_j))^2)^{-1/2}]\) at the same \(\eta\). This is nonnegative, so the very supremum \(\mathrm{Ex}_d\) of (5) is at most \(D_d(2H_-)\).

For \(S\le S_{\max}\), retain \(u\le S\) in the Abel clock of mean \(S\) to get \(\bar p_{\rm box}(S)/P_{\rm box}\le eD_d(2H_-)\). For (3) use the exact offset-averaged cell statistic in `tp-criteria` (1) and (2), with all signed terms retained. Set \(l(u)=\min(1,4/(wu)^2)\) and \(B(u)=\int_0^u p_{\rm box}(v)\,dv/P_{\rm box}\). For \(u\le S_{\max}\), \(B(u)\le eD_d(2H_-)u\). Integration by parts with the nonincreasing \(l\) gives
\[
\int_0^{S_{\max}} l\,dB\le eD_d(2H_-)\Big[S_{\max}l(S_{\max})-\int_0^{S_{\max}}u\,dl(u)\Big]
=eD_d(2H_-)\int_0^{S_{\max}}l\,du.
\]
The integral of \(l\) on \([0,\infty)\) is \(4/w\). The instantaneous Cauchy–Schwarz bound \(p_{\rm box}\le NP_{\rm box}\) gives a tail after multiplication by \(w/\pi\) of at most \(4N/(\pi wS_{\max})\). For every \(w\ge h e^{-H_-}\), \(wS_{\max}\ge e^{H_-}\). This yields (12), and \(Ne^{-H_-}\to0\) by the polynomial floor and the bound on \(H_-\) below. Since the squared-mark probability in `tp-criteria` (3) is nonnegative, the estimate applies to the positive part and supremum exactly as printed. The positive current may be defined as zero at exceptional levels, which have zero squared-mark mass by `tp-current` (b). The estimates of the two excesses do not require the static tail inequalities of `tp-current` (c). When using the finite implication from `tp-criteria` (b) itself, retain its separate static tests. The stronger lower crossing follows directly as follows.

Apply `q-confinement` (2) and (5) with \(m_0=W\), the full-width box of longitudinal radius \(d^2\), and the projection on \(x_1\ge d\) extended by zero for the box. Throughout \(0<S\le S_{\max}\), the normalized full numerator is bounded by the boxed one plus \(f_1P_{\rm box}\) using the report's \(8hS_{\max}\) allowance for the available \(4hS\) cut bound. The full plateau is at least \((1-f_2)P_{\rm box}\). The ratio is at most \((eD_d(2H_-)+f_1)/(1-f_2)\). When this is below \(f\) and \(f_2<1\), every time through the horizon has fraction below \(f\). By continuity and the existence statement of `q-confinement` (e), \(T_f>S_{\max}/\sigma\) and \(\log(JT_f)>2H_-\).

**Audit of the explicit onset.** Fix the maximizer used in `q-crossing` (a) for its floor. For clarity, one can take the following closed-form \(a,p\) in the report's monomial prescription. The constants \(D_1,\mathsf p_{\mathrm S},\mathsf s_\nu,\mathsf a_p,p_W,t_0,B_0,D_p,\epsilon_W,D_W\) below all have the meanings of `q-crossing` (a). Put
\[
\begin{aligned}
c_p&=4(2D_1+3)/\mathsf p_{\mathrm S}^2, &
 c_{\rm abs}&=12c_p/(\mathsf a_p^2\mathsf s_\nu^2p_W),\\
c_{\rm cut}&=2+\big[2(4k+3)\mathsf a_*^2C_3^2D_Wc_{\rm abs}\big]^{1/\epsilon_W}, &
 c_B&=e^{B_0/t_0}\big[8R_s c_p/\mathsf p_{\mathrm S}\big]^{1/t_0},\\
c_{\rm lift}&=(1+c_{\rm cut})e^{3B_0+1}c_B, &
 c_{\rm den}&=4k+3+2h^2[192(1+M)W]^2,\\
c_F&=\frac{24D_p^2 e^{2B_0+1}\sqrt{3W}\, c_{\rm abs}c_{\rm lift}^2c_{\rm den}}{2e^{-1/2}h\pi}\Lambda^{-(4k+1)}, &
p&=7+6/\epsilon_W+4/t_0,\qquad a=3+3W+c_F.
\end{aligned}
\]
In fact \(m\le X=d+1\), \(n_{\rm floor}+1\le (4k+3)X\), \(N\le3WX^2\), and \(0\le n_{\rm floor}-d\le4k+1\). In succession \(p_m^{-1}\le c_pX\), \(\mathsf b_{\rm abs}^{-1}\le c_{\rm abs}X^2\), \(\mathsf b_{\rm cut}^{-1}\le c_{\rm cut}X^{3/\epsilon_W}\), \(e^{B_m}\le c_B X^{2/t_0}\), and \(K_{\rm lift}\le c_{\rm lift}X^{3/\epsilon_W+2/t_0}\). The factor \(n_{\rm floor}+1+2h^2D_{\rm ext}^2\) is at most \(c_{\rm den}X^4\), and \(\sqrt N\le\sqrt{3W}X\). Once the exponential powers in the floor cancel, these inequalities give \(\Lambda^{d-1}/\mathsf F_{\rm poly}\le c_F X^p\), hence \(\mathsf A_d\le aX^p\). This confirms the prescription and its width and coupling dependence through the accepted constants. A choice of maximizer enters only through that floor, and the same choice must be used for \(\mathsf A_d,H_-\) and \(H_+\).

Use \(L_0,B_1,C_D,C_*\) of REPORT41 (13) with such \(a,p\). The elementary bound \(\log X\le\sqrt X\) and \(d\ge X/2\) give \(H_-\ge X^{1/4}/L_0\). Also \(H_-\le\sqrt d\), since \(k\ge1\), \(B_\nu\ge1\) and \(\mathsf A_d\ge d+2\). At \(d\ge d_0\) of (14), the size tests (11) follow from \(d\ge W,4k+4,2k_s+4\), \(n_{\rm floor}\ge d\), and \(H_-\ge B_1\). With \(\mathsf F_{\rm poly}^{-1}\le aX^p\Lambda^{-d}\), the value \(d\ge 2\log(2/\Lambda)\) and \(K_0>4h\) give
\[
e^{-(K_0+d-4h)^2/2}\le e^{-d^2/2}\le(\Lambda/2)^d,
\qquad U_d^{\rm tail}/\mathsf F_{\rm poly}\le a C_D X^{p+1}2^{-d}.
\]
The test \(d\ge 8[2+\log(2/\Lambda)]/\beta\) gives \(\Lambda^{-d}e^{-\beta d^2/8}\le2^{-d}\) and \(\Lambda^{-d}e^{2\sqrt d-\beta d^2/2}\le2^{-d}\), since \(2\sqrt d\le2d\). The bound \(\log X\le\sqrt{2d}\) implies \(X^{p+3}\le2^{d/4}\) at \(d\ge32(p+3)^2/(\log2)^2\). Here \(p+3\ge(p+5)/2\), the degree of the term with \(N\sqrt{U_d^{\rm tail}/\mathsf F_{\rm poly}}\). Finally \(2^{-d/4}\le X^{-1}\) at \(d\ge64\), by evaluation at 64 and differentiation. Using \(\mathsf A_d\ge X\) in the band term gives \(eD_d(2H_-)+f_1+f_2\le C_*/X\), as claimed. At \(X>4C_*/f\) the crossing test holds with room, since \(f_2<f/4\) and \((f/4)/(1-f/4)<f\). The cell tail is bounded explicitly by \(3WX^2e^{-X^{1/4}/L_0}\). These bounds establish a persistent lower onset and effective error estimates, with no assertion that (14) also gives the upper onset. For the upper side use `q-crossing` (c), and its finite tests in proof steps ⟨1⟩8 and ⟨1⟩10–11 with \(\mathcal H=H_+\). At the lower onset one may take \(2/[1000kB_\nu(p+\log a/\log2)]^{1/2}\) as the coefficient of \(\sqrt{d/\log(d+1)}\), since \(\log\mathsf A_d\le(p+\log a/\log2)\log X\). Together with \(H_+=O_{W,h}(\sqrt{d\log(d+1)})\) this proves the claimed limit of \(\log\log(JT_f)/\log d\).

### ⟨1⟩6. Positive-height spatial rate, §3.6

Hold \(\eta>0\) and \(\mathcal H=\max(H_c,\log(h/(2\eta)))\) fixed. The \(d\)-th root of \(P_{\rm box}\) tends to \(\Lambda\) by `q-rate` (4) and the static error of `q-confinement` (5), which is superexponential in \(d\) for \(L=d^2\). In (R1), \(j(d,\mathcal H)/d\to1/b_{\mathcal H}\) and \(N^{1/d}\to1\). The limsup of the \(d\)-th root on the right is bounded by \(\max(\Lambda 2^{-1/b_{\mathcal H}},\sqrt{q_0\Lambda})\).

**Replacement for §3.6 step ⟨1⟩2.** The dynamic estimate in `q-confinement` (5) is an estimate on *ordinary windows*. For any bounded instantaneous expected population \(p\) and \(\bar p(S)=S^{-1}\int_0^S p(u)\,du\), Fubini gives
\[
\zeta\int_0^\infty e^{-\zeta u}p(u)\,du
=\zeta^2\int_0^\infty S e^{-\zeta S}\bar p(S)\,dS.
\]
Apply this to the box and full strip and use (5) in the right-hand integral. Since \(\zeta^2\int_0^\infty S^2e^{-\zeta S}dS=2/\zeta=1/\eta\), their Abel difference is at most \((4h/\eta)\sqrt Ue^{-\beta d^2/2}\). It is superexponential at fixed \(\eta\). By the existence of the full rate from `q-abel` (b), this proves (15) with its printed constant. For \(\eta\le(h/2)e^{-H_c}\), use \(j_{\mathcal H}\le B_\nu\mathcal H^2\) to obtain the explicit bound
\[
r_W^{\mathrm A}(h,\eta)-r_W(h)\ge
\frac{\min\{\log 2/(k_s+kB_\nu),\,\tfrac12\log(\Lambda/q_0)\}}{1+\log^2(h/(2\eta))}.
\]
The rate limit was taken at each fixed \(\eta\). The moving-height result in ⟨1⟩5 used the separate uniform finite-box estimate (R1).

### ⟨1⟩7. Exterior-square obstruction, §3.7

For a unit generator \(v\) of a passive line \(\mathsf F\) and a minimal unit representative \(e\) in its symplectic quotient, projection of \(ge\) orthogonally to the complement of \(g\mathsf F\) in \((g\mathsf F)^\omega\) gives its minimal output representative. The parallelogram area \(\|gv\wedge ge\|\) is its norm times \(\|gv\|\). This is (16). In the transverse symmetric/antisymmetric basis the Gaussian diagonal has off-diagonal entry \((v_{i1}-v_{i2})/2\), which is almost surely nonzero. The equal-row example of `q-ladder` (a) with a free input flag can use the expanding antisymmetric unit eigenvector and any symmetric unit representative. The sixth powers in the symmetric channel are the identity. At every multiple of six the numerator is \(r^n\), \(r=(3+\sqrt5)/2\), and the quotient stretch is one.

**Physical-port version of the counterexample.** The free input flag in the preceding example need not be the flag of an open port. For each \(n=6j\), \(j\ge1\), take a width-two rectangle with columns \(0,\ldots,n+1\), both potentials equal to \(E+2h\) in every column, and mark row 1 in columns \(0\) and \(n+1\). Write \(s_+=(1,1)/\sqrt2\) and \(s_-=(1,-1)/\sqrt2\) in the transverse coordinate. In the two channels the real column matrices at energy \(E\) are respectively
\[
A_+=\begin{pmatrix}1&-1\\1&0\end{pmatrix},\qquad
A_-=\begin{pmatrix}3&-1\\1&0\end{pmatrix}.
\]
There is a symmetric eigenstate at \(E\), with unnormalised pair \(y_0=(s_+,s_+)\) and ghost amplitude zero at column \(-1\). After propagation through \(n\) interior columns the pair is again \((s_+,s_+)\), so the last open equation holds with zero ghost at \(n+2\). Both marked amplitudes are nonzero. In the symmetric channel the simple longitudinal eigenvalues are \(E+h-2h\cos(\pi k/(n+3))\), \(1\le k\le n+2\). The antisymmetric eigenvalues are \(E+3h-2h\cos(\pi k/(n+3))>E\), so the marked eigenvalue is simple.

By the chart in `q-rate` proof step ⟨1⟩2, the actual initial passive generator is \(v_0=((2I-A_\perp)e_2,e_2)\), of norm \(\sqrt6\), with \(e_2=(0,1)\). In the two-channel pair coordinates it is \(((1,1),-(3,1))/\sqrt2\), and the eigenstate pair is \(((1,1),0)\). At step \(i\in[0,n]\) let \(w_i^+=A_+^i(1,1)^t\), \(w_i^-=A_-^i(3,1)^t\). The symplectic orthogonality of the marked pair to the passive line follows at step zero from these coordinates and is preserved by transfer. Its Euclidean quotient-projection norm is
\[
\frac{\|w_i^+\|\,\|w_i^-\|}{\sqrt{\|w_i^+\|^2+\|w_i^-\|^2}}.
\]
The six values of \(w_i^+\) cycle with norms in \([1,\sqrt2]\), and the two positive coordinates of \(w_i^-\) are nondecreasing by the recurrence \((a,b)\mapsto(3a-b,a)\) on \(a>b>0\). In particular \(\|w_i^-\|\ge\sqrt{10}\). The initial projection has norm \(\sqrt{5/3}\). After input unit normalisation the quotient trajectory lies in \([1/\sqrt2,\sqrt{6/5}]\), with terminal quotient norm at least one because \(w_n^+=w_0^+\). The right passive generator has two-channel coordinates \(((1,1),-(1,3))/\sqrt2\). Its symplectic pairing with the transported left line is nonzero, since if \(w_n^-=(a,b)^t\), the antisymmetric contribution is proportional to \(3a-b>0\) and the symmetric contribution is zero. In particular the physical join exists at this mark.

The covector \((1,-1/r)\) on the antisymmetric channel is a left eigenvector of \(A_-\) for \(r\) and evaluates to \(r\) on \((3,1)^t\). Thus \(\|g(v_0/\sqrt6)\|\ge r^{n+1}/\sqrt{12(1+r^{-2})}\). By (16) the unnormalised exterior-square numerator is at least this large. This is exponential growth along a bounded quotient trajectory of an actual two-port mark. Simplicity and the nonzero join ensure continuity of the marked eigenvalue, passive line and quotient projections near the displayed potentials. For each fixed length, slightly relaxing the bounds for the continued simple mark, for example to quotient norms in \([1/2,2]\) and half the exterior-square lower bound, gives an open Gaussian positive-probability neighborhood. The two physical ports can therefore be used in the obstruction.

## Checks

From the project root I ran both commands with one numerical thread at low priority.

```sh
nice -n 10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 theory/large_t/scratch41/check41.py
nice -n 10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 theory/large_t/review41_scratch/check_review41.py
```

The author's exact check reproduced the two cuts, both contact-removal identities, the two real transmission singular values, and the Fourier bound. The independent script compares an exact rational complex Liouville solve on a width-two rectangle with the marked-energy spectral row sum, checks the angular Jacobian and inverse-map relation in a singular-vector basis, and checks the bounds on the Fourier majorant, cell kernel, tilted Gaussian coefficient and ordinary-to-Abel cut constant. It also reproduces the passive-line projection bounds and the transversality at the terminal cuts in the deterministic ladder example through 120 interior columns. These are identity and constant checks. The analytic proofs establish the distance limits.

## Novelty and remaining issue

This gives the first lower physical crossing bound of this order at fixed open width \(W\ge2\) in the project record. The prior physical lower bound in `q-confinement` (e) was ballistic in \(JT\). `q-gap` and `tp-current` concern the squared-mark law. `q-reduction` and `tp-criteria` gave conditional routes, and `q-crossing` (c) supplied the late bound. `ch-crossing` and `ch-profile` address width one. The new estimate combines a contacted transmission bound and a real absolute-mark block test before integrating either port out of the signed Abel row. The two early criteria are now proved for the exact box and height ranges in (3) and (5).

Strictness of \(r_W^{\mathrm A}(h,\eta)>r_W(h)\) at every \(\eta>0\) already follows from the accepted results. Extend the concave function of `q-abel` (c) to zero by `q-rate` (11). The bound \(r_W^{\mathrm A}(h,eta)\ge2\log(1+\eta/(8h))\) in `q-abel` (b) makes it unbounded, so the secant from zero to any sufficiently large height lies strictly above \(r_W(h)\) at each intervening positive height. Monotonicity then gives strictness beyond that height. This prior argument gives a lower bound linear in small \(\eta\), by taking the endpoint of the secant fixed. The new contribution of (15) is the explicit lower bound of order at least \((1+\log^2(h/(2\eta)))^{-1}\) near zero. The exterior-square identity spells out the passive-line denominator. The example strengthens the full-product obstruction in `q-ladder` (a) to this particular exterior-square numerator, including on physical port flags.

At \(\mathcal H=c\sqrt d\), the tested block length in (3) grows linearly with \(d\). The bounded number of contractions in (9) gives only a constant gain against the loss from the exact-base polynomial floor. The sufficient test \(\mathcal I_d(c)\) in the report's §6 would overcome this if it satisfied its stated margin. Indeed (10) would bound the normalized Abel fraction by \(\mathcal I_d(c)+N\sqrt{U_d^{\rm tail}/\mathsf F_{\rm poly}}\) uniformly through the corresponding early horizon, and the tail and both cut errors vanish there at fixed \(W,h\). The margin is an additional unproved estimate. The sharp two-sided \(\sqrt d\) bounds and the profile hypothesis (4) of `tp-criteria` remain open. The estimates here are at fixed \(W,h\), with a lower crossing onset depending also on \(f\) and uniform over the finitely many launch rows. The block estimate is uniform over the real band, all initial flags and the indicated positive heights, and the deterministic cut estimate is independent of the exterior and volume. The normalized estimates use the prescribed \(d^2\) box. They give no quantified growing-width or disorder-uniform asymptotic.

## Statements eligible for acceptance

The common hypotheses are an open strip of fixed integer width \(W\ge2\) with independent standard Gaussian site potentials, any fixed \(h>0\), and arbitrary launch and landing rows. Use the constants and units in the notation above. The following are the final statements.

1. **Physical lower first crossing.** Let \(0<f<1\) and set \(H_-=\sqrt{d/(1000kB_\nu\log\mathsf A_d)}\), \(\mathsf A_d=2+d+N+\Lambda^{d-1}/\mathsf F_{\rm poly}\). Set \(\mathcal H=2H_-\) and \(S_{\max}=e^{2H_-}/h\). With the confinement constants \(\beta,U,C\) of `q-confinement` (2), (5) for \(m_0=W\), define
   \[
   f_1=8hS_{\max}\sqrt U e^{-\beta d^2/2}/\mathsf F_{\rm poly},\qquad
   f_2=C e^{-\beta d^2/8}/\mathsf F_{\rm poly}.
   \]
   For every integer \(d\ge2\) with \(d^2\ge W,\ d^2\ge n_{\rm floor}+1,\ n_{\rm floor}-1\ge2k_s,\ d-1-k_s\ge d/2,\ H_-\ge1,\ 2H_-\ge H_c,\ k_s\le kB_\nu H_-^2\), use \(D_d\) in statement 2. If \(f_2<1\) and \((eD_d(2H_-)+f_1)/(1-f_2)<f\), the full ordinary plateau fraction is below \(f\) for all \(0<S\le S_{\max}\), so \(\log(JT_f(d))>2H_-\). A sufficient persistent lower onset is REPORT41 (13)–(14), with \(a,p\) as specified at ⟨1⟩5 above. Combining with `q-crossing` (c), eventually
   \[
   2H_-(d)<\log(JT_f(d))\le\log h+34H_+(d),\qquad
   \lim_{d\to\infty}\frac{\log\log(JT_f(d))}{\log d}=\frac12 .
   \]
   The bounds hold uniformly in the launch row. Inputs in addition to statement 2 are `q-gap` (1), `q-crossing` (a), (c) and `q-confinement` (d), (e).

2. **Boxed Abel and cell bounds.** In \(\mathcal B_d=[-d^2,d^2]\times[1,W]\), let \(N=(2d^2+1)W\). For \(d\ge2\), \(d-1\ge k_s\), and the floor conditions \(d^2\ge n_{\rm floor}+1,\ n_{\rm floor}-1\ge2k_s\) of `q-crossing` (a), define
   \[
   \begin{aligned}
   j(d,\mathcal H)&=\left\lfloor\frac{d-1-k_s}{b_{\mathcal H}}\right\rfloor,&
   U_d^{\rm tail}&=\frac{2dMq_0^d}{1-q_0}+2e^{-(K_0+d-4h)^2/2},\\
   D_d(\mathcal H)&=\frac{2K_0Wh\pi\mathsf a_*^2C_3}{1-\Lambda}\frac{\Lambda^{d-1}}{\mathsf F_{\rm poly}}2^{-j(d,\mathcal H)}
   +N\sqrt{U_d^{\rm tail}/\mathsf F_{\rm poly}}.
   \end{aligned}
   \]
   For every \(\mathcal H\ge H_c\), \(Q^{\mathrm A}_{\rm box}(\eta)/P_{\rm box}\le D_d(\mathcal H)\) uniformly in \(2\eta\ge h e^{-\mathcal H}\). The undivided bound is (R1). Under the distance tests in statement 1, \(D_d(2H_-)\to0\) as \(d\to\infty\) at fixed \(W,h\), and
   \[
   \mathrm{Ex}_d\le D_d(2H_-),\qquad
   \varepsilon_d\le\sup_{w\ge h e^{-H_-}}\mathcal C_d(w)\le(4/\pi)[eD_d(2H_-)+Ne^{-H_-}].
   \]
   Here \(\varepsilon_d\) and \(\mathrm{Ex}_d\) are exactly the positive-part suprema of `tp-criteria` (3) and (5), using its barred-time, energy-cell and mark conventions. Both tend to zero. Inputs are statement 3, the block-contraction part of statement 4, `q-rate` (a), (7) and proof steps ⟨1⟩3 and ⟨1⟩11, `q-reduction` proof step ⟨1⟩1, `q-crossing` (a), `q-gap` (1), `tp-energy` (c) and `tp-criteria` (1)–(3), (5).

3. **Contacted first moment and simultaneous deterministic test.** On an isolated fresh interval \(I\) of \(m\ge1\) columns use the ideal contact of strength \(-ihI_W\) at each end, twice for a single column. Write \(\|t_I(z)\|=2h\|R^{LR}_{ba}(z)\|\) for \(I=[a,b]\). For all \(\Im z\ge0\),
   \[
   \mathbb E\|t_I(z)\|\le C_T\Lambda^m,\qquad
   C_T=2W R_s+\frac{W^2(2h)^{3/4}}{\Lambda K_t(1-q_0)},\quad
   K_t=\tfrac{24}{25}(K_0-5)^{3/4},\quad q_0=4h^{3/4}/K_t<\Lambda/2.
   \]
   On any finite real open strip, for columns \(0<x_1=n\) separated by any family of strictly interior intervals with at least one unused column between neighbors, and all \(E\in\mathbb R,\zeta>0\),
   \[
   \zeta|G_{xo}(E+i\zeta)|\le\prod_I L_I(E,\zeta),\qquad
   L_I(E,\zeta)=\min\!\left(1,\frac{h}{2\zeta}(1+h/\zeta)^2\|t_I(E+i\zeta)\|\right).
   \]
   This is independent of the exterior potentials and box length. Inputs for the first moment are `q-rate` (a)–(c) and proof steps ⟨1⟩13–14, and `s-energy` (b). The deterministic inequality uses the two resolvent identities in ⟨1⟩2 above.

4. **Block contraction and rate gain.** For \(\mathcal H\ge H_c=\max(1,\log(16B_sR_sD_{\mathrm c}^{k_s}C_T))\), use
   \[
   j_{\mathcal H}=\left\lceil\frac{2^{16}\pi(1+\mathcal H)^2}{a_0v_\nu}\right\rceil,
   \qquad m_{\mathcal H}=k j_{\mathcal H},\qquad b_{\mathcal H}=k_s+m_{\mathcal H}.
   \]
   At any deterministic \(|E|\le K_0\) consider the positive real absolute-mark kernel for \(b_{\mathcal H}\) fresh columns, with the first \(k_s\) columns unrestricted and the final \(m_{\mathcal H}\) multiplied by \(L_I(E,\zeta)\) from the very same word. For every \(\zeta\ge h e^{-\mathcal H}\), this kernel \(K\) obeys \(K e_E\le\tfrac12\Lambda^{b_{\mathcal H}}e_E\) at every input flag. The inputs are statement 3, `q-rate` (a)–(c) and proof step ⟨1⟩4, and `q-gap` proof steps ⟨1⟩1–2. Consequently for every fixed \(\eta>0\), using \(\mathcal H=\max(H_c,\log(h/(2\eta)))\),
   \[
   r_W^{\mathrm A}(h,\eta)-r_W(h)
   \ge\min\{(\log2)/b_{\mathcal H},\tfrac12\log(\Lambda/q_0)\}>0.
   \]
   For \(\eta\le(h/2)e^{-H_c}\) a lower bound is \(\min\{\log2/(k_s+kB_\nu),\tfrac12\log(\Lambda/q_0)\}/(1+\log^2(h/(2\eta)))\). The rate proof also uses (R1), `q-rate` (4), `q-confinement` (5) and `q-abel` (b).

5. **Exterior-square identity and obstruction at width two.** For \(g\in\operatorname{Sp}(4,\mathbb R)\), a unit generator \(v\) of the real passive line \(\mathsf F\), and a minimal unit representative \(e\) in \(\mathsf F^\omega\cap\mathsf F^\perp\),
   \[
   \|g^{[\mathsf F]}e\|=\| (\wedge^2 g)(v\wedge e)\|/\|gv\|.
   \]
   There are physical marked eigenstates on open width-two ladders with \(n+2\) columns for every \(n=6j\), \(j\ge1\), and arbitrary \(E\in\mathbb R,h>0\), obtained by taking all potentials \(E+2h\) and both ports on row 1 at the ends. Their unit-input quotient norms across the \(n\) interior columns lie in \([1/\sqrt2,\sqrt{6/5}]\), while the unnormalised exterior-square numerator at the last cut is at least \(r^{n+1}/\sqrt{12(1+r^{-2})}\), where \(r=(3+\sqrt5)/2\). The relaxed bounds \([1/2,2]\) and half this numerator lower bound hold for the continued marked level with positive Gaussian probability at each fixed length. Thus bounded physical quotient trajectories do not imply any polynomial upper bound in length on the unnormalised exterior-square norm. Inputs are `q-rate` (a) and proof step ⟨1⟩2 for the port flag, and `q-ladder` (a) for the two real channel matrices.
