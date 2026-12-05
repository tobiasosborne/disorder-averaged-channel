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
