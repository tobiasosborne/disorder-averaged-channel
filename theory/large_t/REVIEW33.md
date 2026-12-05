# Referee report on REPORT33

## Verdicts

| Summary item | Verdict | Scope |
|---|---|---|
| 1. Two-port current and its static scales | **CORRECT** | Deterministic off-spectrum current and two bond estimates, then a limit under the boxed annealed squared-mark law. |
| 2. Positive Abel width | **CORRECT** | Exact conditional Abel and static densities, a suppression bound on the complex solution plane, and a ladder obstruction to a pointwise comparison. |
| 3. Free shear | **CORRECT** | Real tilted quotient path law, uniformly in the stated band, length and starting flag. |
| 4. Scalar quotient walk | **CORRECT** | A local limit with an essential supremum in displacement, a triangular-window bridge for the unrestricted quotient path, and a separate energy concentration theorem for physical static marks. |
| 5. Energy-cell criteria | **CORRECT** as conditional implications | (13) and (14) are **NOT PROVED**. The cell identity and the two-energy approximation with deterministic error are proved. |

I checked the strip inputs against the accepted nodes, including the repairs in REVIEW21, and the chain conventions against the accepted chain nodes and REVIEW27b. The unconditional late physical estimate used here is the inherited one in *q-crossing*. The matching lower bound and removal of the logarithm for \(W\ge2\) remain open.

## (a) Two-port current and its two scales

**REPORT33 §3 ⟨1⟩1.** At any real \(E\notin\operatorname{spec}D\), the off-port equations have the two-dimensional solution space \(\operatorname{ran}X_E\), even if \(g_E=0\). The lift \(X_z=\binom{I_2}{-R_zV}\) depends only on the deleted matrix and deterministic hoppings. Sum \(u^t(\widetilde H-z)v-((\widetilde H-z)u)^tv\) over the left side of a separating cut. Internal edges cancel in pairs and diagonals cancel site by site. The remaining horizontal bonds give \(h(u_i^t v_{i+1}-u_{i+1}^t v_i)\) up to orientation. The same sum uses only the residual at \(o\). In the lifts of the two port unit vectors it yields \(-g_z\) up to sign. This proves conservation. A basis change multiplies the alternating form by its determinant. With \(X_zN_z^{-1/2}\) it gives \(c_z=|g_z|/\sqrt{\det N_z}\). The metric is Hermitian at complex \(z\) and the form stays bilinear. An orthonormal change of basis is unitary and changes only the phase. Both the solution space and the current are independent of \(v_o,v_x\) at fixed spectral argument.

If \(u_j\) is a real normalized eigenvector in that plane, complete it to an orthonormal pair \(u_j,v\). The operator norm of the alternating form on the two-column pair is \(h\) and the restriction of \(v\) has norm at most one. Thus \(c(E_j)\le h\|(u_j(i),u_j(i+1))\|\) at **each** separating bond.

**§3 ⟨1⟩2.** For a nonzero mark write \(p=u_j(o),r=u_j(x)\), \(a=(p^2+r^2)^{1/2}\). The unit vector \(w=(r\delta_o-p\delta_x)/a\) is orthogonal to \(u_j\). With simple spectrum, \(y=(\widetilde H-E_j)^\dagger w\) has \(0<\|y\|\le1/\Delta_j\) and satisfies \((\widetilde H-E_j)y=w\), \(y\perp u_j\). Both vectors solve the off-port equations. Test the cut identity with \(u_j,y/\|y\|\). Only \(p w_o/\|y\|\) survives on the left, so \(c(E_j)=|pr|/(a\|y\|)\ge |pr|\Delta_j\). At a zero mark the lower inequality is trivial whenever the current is defined. Simplicity follows from a nonzero discriminant polynomial, for instance along sufficiently separated diagonals. Conditional on \(D,v_x\), the deleted eigenvalues are fixed. One-site averaging in \(v_o\) gives zero expected root spectral mass of that finite set, and \(p^2r^2\le p^2\). This is the rank-one change of variables of *s-remainder* (c), as used by *q-rate* (a).

**§3 ⟨1⟩3.** In \(\mathcal B_d=[-d^2,d^2]\times[1,W]\), the probability of an event on \((v,x,j)\) is
\[
 \mathbb P_{\rm mark}(\mathcal A)
 =\frac{\mathbb E\sum_{x\in\mathcal B_d,\ x_1\ge d}\sum_j p^2r^2\,\mathbf1_{\mathcal A}}{P_{\rm box}},
 \qquad P_{\rm box}=\mathbb E\sum_{x_1\ge d}\sum_j p^2r^2 .
\]
This is exactly *q-gap*'s law, including its normalization outside the expectation and the sum over landing rows. Use \(N=(2d^2+1)W\), \(\mathsf F_{\rm poly}\) of *q-crossing* (1) and
\[
 \mathsf A_d=2+d+N+\Lambda^{d-1}/\mathsf F_{\rm poly},\qquad
 H_0=100\log\mathsf A_d,\qquad
 H_+=100H_0+\sqrt{32768(C_2+1)dH_0},\qquad
 H_-=\sqrt{d/(1000 k B_\nu\log\mathsf A_d)} .
\]
Here \(B_\nu=1+2^{18}\pi/(a_0v_\nu)\), with \(a_0,v_\nu,j_H\) as in *q-gap* (1). These are the two halves of REPORT21 (44), split in the nodes between *q-crossing* (3) and *q-gap* (1), (3).

- At \(\mathcal H=H_+\), *q-crossing* (6)–(8) and *q-gap* ⟨1⟩4 retain both \(|pr|\ge e^{-H_+}\) and \(\Delta_j>e^{-32H_+}\). The lower-current exception is bounded by \(e_d^+=D_{\rm bad}/\mathsf F_{\rm poly}\) at \((\mathcal H,H_0)=(H_+,100\log\mathsf A_d)\). Multiplication gives the exponent \(33H_+\).
- At \(H=H_-\), *q-gap* ⟨1⟩5, ⟨2⟩1–2 and ⟨1⟩6 retain a separating pair of norm at most \(e^{-2H}\). The quotient starts with norm \(\ge e^{-H/2}\), its upper relative excursion is \(\le H/2\), and range \(>4H\) forces a relative log height \(<-3H\). Lifting costs at most \(1+e^{H/10}\), and neither port can be on the small pair because both port moduli are \(\ge e^{-H/10}\). This part of the proof of the upper-gap bound gives \(c(E_j)\le he^{-2H}\).

For the upper-current exception write \(D_{\rm out}\) for the first four terms of *q-crossing* (8), through the distant landings. The report gives the normalized allowance
\[
 e_d^-=\frac{D_{\rm out}
 +2K_0W(d+1)h\pi\mathsf a_\ast^2 C_3\Lambda^{d-1}
 \left[(1+2MN)e^{-H/10}+(2d+1) C_3D_W e^{-\epsilon_W H/10}
             +2^{-\lfloor(d-1-k_s)/(k j_H)\rfloor}\right]}
 {\mathsf F_{\rm poly}},\qquad H=H_- .
\]
The three bracket terms are the small-mark and exterior-norm omissions, the union over at most \(2d+1\) cut tests with \(\epsilon_W=1/[16W^2(W+1)]\), and the killed-block bound after reserving \(k_s\) columns. The product \(2K_0W(d+1)\) counts the energy length times the possible near landings, and \(|pr|\le1\) permits the absolute-density allowances.

For finite-distance use, apply the floor tests \(d^2\ge n_{\rm floor}+1,\ n_{\rm floor}-1\ge2k_s\), with \(n_{\rm floor}\) from *q-crossing* (1). A common sufficient distance domain also takes \(d\ge 2k_s+1,\ d\ge k_s+2,\ d^2\ge W\) so the transversality, smoothing and box tests apply. For the lower side use \(\mathcal H,H_0\ge1,\ k_s\log V_d\le\mathcal H/2,\ \mathcal H/[16(C_2+1)d]\le1/2,\ e^{-32\mathcal H+H_0}\le1/2\), with \(V_d=4+(K_0+d)/h\). For the upper side require \(H\ge2,\ d-1-k_s\ge d/2,\ V_d+he^{H/10}\le e^{2H/5}\). The inherited quasimode test \(\sqrt2 h e^{-19H/10}<e^{-H}\) may be imposed as well, though the pair bound already suffices for the current. No time test enters either static bound.

At fixed \(W,h\), \(\mathsf A_d\ge d+2\) and \(\mathsf A_d\) has at most polynomial growth. In the *q-crossing* explicit-scale verification, the tilt exponent is at least \(256H_0\), and the isolating interval saves \(16H_+\) against a cost \(4H_+\) from \(Z^2\). These estimates give \(e_d^+\to0\). For \(e_d^-\), \(j_H\le B_\nu H^2\), so the range factor is at most \(2^{1-500\log\mathsf A_d}\), which beats the two factors \((d+1)\Lambda^{d-1}/\mathsf F_{\rm poly}\le \mathsf A_d^2\). The other terms decay by their exponential or Gaussian gains. Both conclusions concern the same annealed measure. For the power version take \(1/2<s_1<\min(1,\gamma)\) on the lower side and \(\alpha<\alpha_1<1/2\) on the upper side. The retained thresholds \(e^{-33d^{s_1}}\) and \(he^{-2d^{\alpha_1}}\) imply the requested strict thresholds eventually. The inherited omissions for these power choices beat every inverse power. The explicit scales only require the two errors to tend to zero.

## (b) Integrating both ports

**§4 ⟨1⟩1.** At \(z=E+i\eta\), \(\eta>0\), write \(A_z,B_z,g_z\) as in REPORT33 (2)–(4) and \(a=\Im A_z,\ b=\Im B_z,\ p=\Re g_z,\ c=\Im g_z\) locally. The imaginary part of the two-port self-energy including \(zI\) is \(\eta N_z\), by \(\Im R_z=\eta R_z^*R_z\). Consequently \(ab-c^2=\eta^2\det N_z>0\). The Green entry is \(g_z/[(v_o-A_z)(v_x-B_z)-g_z^2]\). At \(v_o=\Re A_z+t\), write \(U=B_z+g_z^2/(t-ia)\). The landing dependence is \((v_x-U)^{-1}\), with
\[
 (t^2+a^2)\Im U
 =b(t+pc/b)^2+(ab-c^2)(ab+p^2)/b .
\]
The right side is strictly positive, so integrating \(\rho(v_x)/|v_x-U|^2\) gives \(\pi(\operatorname{Pois}_{\Im U}*\rho)(\Re U)/\Im U\), with the Poisson kernel normalized to mass one. Completing the square in \(t\) produces the mass-one Cauchy variable of location \(-pc/b\) and scale \(\sqrt{(ab-c^2)(ab+p^2)}/b\). The remaining expectation is exactly \(w_z=\mathbb E_t[\rho(\Re A_z+t)(\operatorname{Pois}_{\Im U}*\rho)(\Re U)]\). The scalar prefactor after multiplying the site density by \(\eta/\pi\) is
\[
 \frac{\pi\eta |g_z|^2}{\sqrt{(ab-c^2)(ab+p^2)}}
 =\frac{\pi c_z^2}{\sqrt{c_z^2+\eta^2}},\qquad
 ab+p^2=ab-c^2+|g_z|^2 .
\]
This has value zero at \(g_z=0\). Both density factors in the expectation lie in \([0,M]\). The \(\eta/\pi\) normalization is the resolvent formula of *q-abel* (proof from *a-slab* (a)). With \(u=\sigma t_{\rm phys}\) the time density is \(2\eta e^{-2\eta u}\). The parameter in REPORT21 (43), also *q-reduction* (1), is the exponential rate and equals \(2\eta\) in this convention.

**§4 ⟨1⟩2.** At real \(E\notin\operatorname{spec}D\) and \(g=g_E\ne0\), fix the landing value to one. The source value is \(g/t\), \(t=v_o-A_E\), and the on-shell \(v_x\) is \(B_E+g^2/t\). Integrating the landing potential using *q-rate* (a) cancels \(u_j(x)^2\) with the real energy Jacobian. What remains is the normalized root square
\[
 g^2/\big[(N_E)_{22} t^2+2g(N_E)_{12}t+g^2(N_E)_{11}\big].
\]
Its flat integral is \(\pi |g|/\sqrt{\det N_E}=\pi c(E)\). The normalized kernel is Cauchy of location \(-g(N_E)_{12}/(N_E)_{22}\) and scale \(|g|\sqrt{\det N_E}/(N_E)_{22}=c(E)\det N_E/(N_E)_{22}\). Its expectation of \(\rho(A_E+t)\rho(B_E+g^2/t)\) is \(w_E\), proving the exact static density with \(0\le w_E\le M^2\). Poles are handled as density exceptions. The fixed-energy Gaussian nonvanishing assertion for \(g_E\) is *q-rate* ⟨1⟩1. The proof uses real rank-one integration directly.

**§4 ⟨1⟩3.** On the two-column, two-row open ladder with opposite-corner ports, the deleted sites are disconnected, their potentials \(1,-1\), and each has coupling \(-h\) to each port. Thus exactly
\[
 g_z=h^2[(1-z)^{-1}+(-1-z)^{-1}]=2h^2 z/(1-z^2).
\]
In particular \(c(0)=0\), and at \(z=i\eta\), \(g_z=2ih^2\eta/(1+\eta^2)\) and \(\det N_z=1+4h^2/(1+\eta^2)\). Hence \(c_{i\eta}>0\) at every \(h,\eta>0\). At each such fixed \(h,\eta\) and any finite \(C\), continuity away from the deleted real poles gives an open set of remaining potentials with \(c_{i\eta}>C c(0)\), of positive Gaussian probability. The refuted statement is a configuration-independent pointwise comparison, even with \(C\) allowed to depend on \(h,\eta\) for this geometry and energy. This example leaves comparisons after disorder or energy averaging, comparisons under physical squared-mark normalization, and large-distance/time estimates undecided.

**§4 ⟨1⟩4 and §8 ⟨1⟩1.** In the *frozen* density, replace \(c_z,w_z\) by \(c(E),w_E\) while keeping the explicit height factor. Its normalized integrated sum is \(\mathbb E_{\rm mark}(1+(\eta/c(E_j))^2)^{-1/2}\). It lies between
\[
 (1-e_d^+)/\sqrt{1+\eta^2e^{66H_+}}
 \quad\text{and}\quad e_d^-+he^{-2H_-}/\eta .
\]
This follows from (1) on the respective good sets. The actual Abel density needs the complex plane. If \(L_i\) is the restriction of \(X_zN_z^{-1/2}\) to the pair at cut \(i\), choose the domain right singular orthonormal basis. The current is at most \(h s_1(L_i)s_2(L_i)\). Both singular values are \(\le1\) because the full lift is an isometry. On the event \(\min_i s_2(L_i)\le e^{-H}\), the site density is therefore at most \(\pi M^2 h^2 e^{-2H}/\eta\). This is a pointwise bound on a complex-plane event. Finally \(|\det(D-zI)|^2=\det[(D-EI)^2+\eta^2 I]\), and the determinant lemma applied with \(V\) gives (16) with denominator \(\det[(D-EI)^2+\eta^2 I+VV^t]\). Each factor of this positive eigenvalue product increases with positive height. The numerator may grow from zero as above.

## (c) The real free shear

**§5 ⟨1⟩1–2.** On the entrance quotient take the transvection fixing \(e\) and sending \(e_\perp\) to \(e_\perp+t e\). The orthogonal complement of this real two-plane is symplectic, so the extension by the identity is symplectic. Right multiplication of the block by \(U_t\) preserves the outgoing passive plane and marked line, the marked stretch, and every subsequent marked height for a common suffix. The prefix and suffix quotient spaces and orthonormal frames can be held fixed in this variation. The right-coordinate derivative of the total matrix is \((Y_R g^{[\mathsf F]} e)(e_\perp^t Y_L)\). The column has length \(e^{S_m-S_i}\) and the row has length \(e^{-S_i}\). For the row, take the initial marked vector as first coordinate and use determinant one to compute the sole perpendicular coefficient. In the balanced coordinate the change to the block is \(t e' e_\perp^t\) with \(e'=g^{[\mathsf F]}e/e^{S_j-S_i}\). The norm of the resulting derivative is \(e^{S_m-S_i-S_j}\). This variation is in group space. A single column-diagonal perturbation changes the full output state along the perturbed row when the input row component is nonzero.

**§5 ⟨1⟩3.** Use \(k_s=kl,\ b_g=2D_{\rm g}+6,\ p=l/(l-1)\) of *q-rate* (6), and its Haar normalization by left translation of the Euclidean tangent metric. Let \(D_f=\|(1+\|g\|)^{b_g}f_k\|_p^l\). The proof of *q-rate* (7) gives the density majorant \(D_f(1+\|g\|)^{-b_g}\). Its ball-volume bound is \(\binom{4W^2}{D_{\rm g}}^{3/2}2^{4W^2+D_{\rm g}} t^{2D_{\rm g}}\) for \(t\ge1\). This makes \(B_{s,2}=D_f\int\|g\|^2(1+\|g\|)^{-b_g}dg\) finite on dyadic shells, with decay \(t^{-4}\). The report defines \(B_{s,2}\) using the inputs of (6). In *q-rate*, \(B_s\) uses the first norm power and a maximum with one.

Condition on a prefix. Change the integration variable \(g\) by right multiplication by \(U_t\) for each \(t\in[-1,1]\), then average in \(t\). Haar is right invariant by unimodularity. With \(\|U_t^{\pm1}\|\le2\), the transferred density costs \(2^{b_g}\) in the majorant. At any fixed unshifted \(g\), the suffix has the same conditional law for all \(t\). The ground-state block factor is at most \(R_sD_c^{k_s}\) since \(\max e_E/\min e_E\le R_s=B_s/L_s\) and \(\lambda(E)\ge1/D_c\), both exactly as in *q-rate* (7). The tilt of the block also has inverse stretch \(e^{S_i-S_j}\). Two successful parameters for the cap \(\|Y\|\le L\) differ by at most \(2L e^{2S_i-S_m}\), so their uniform probability is bounded by \(L e^{B-2H}e^{S_i-S_j}\) on \(S_m-S_i-S_j\ge2H-B\). This factor and the inverse-stretch weight together cost at most \(L e^{B-2H}\|g\|^2\), using \(\|(g^{[\mathsf F]})^{-1}\|\le\|g\|\). Integrating proves (5) with \(2^{b_g}B_{s,2}R_sD_c^{k_s}L e^{B-2H}\). No lower bound on an outgoing-data marginal is needed.

This is uniform in \(m\ge k_s\), \(0\le i\le m-k_s\), starting flag and \(|E|\le K_0\) at fixed \(W,h\). There are at most \(m\) block positions. With \(|S_m|,\max S_l\le b_0\), range \(\ge H\) forces \(\min S_l\le b_0-H\). A length-\(k_s\) block containing the minimum has both end heights at most \(b_0-H+k_s\log v_0\) when the one-step norm and inverse norm are \(\le v_0\). This gives \(B=3b_0+2k_s\log v_0\). The bound holds with \(L=1/\eta\) for every \(\eta>0\) as a cap on the *real* quotient matrix. The positive-width results use the complex plane in §4 and §8. The conditional implications use cell projections and the boxed static law. Neither use requires the asserted cap on physically relevant complex-width samples. The growth of the passive part in *q-ladder* is compatible with (5).

## (d) Fixed-energy auxiliary quotient law and energy selection

**§6 ⟨1⟩1. Uniform split and nonlattice property.** Group \(k\) columns under the *q-rate* ground-state transform. In (6) take \(b=\log2/3,\ a=b/2\), and set \(D_{\rm g}=W(2W+1)\). On the entrance quotient scale the marked vector by \(e^s\) and its perpendicular by \(e^{-s}\) with \(s\) uniform on \([-b,b]\). Extend by the identity on the symplectic complement. The image of \(\{\|g'\|\le e^{b/2}\}\) under right multiplication by this map is inside \(\mathcal D\) since \(e^{3b/2}<2\). The inverse map on tangent \(D_{\rm g}\)-volumes costs at most \(e^{D_{\rm g}b}\). The output flag of \(g'\) is preserved. Its displacement \(y'\) satisfies \(|y'|\le b/2\). The translate of the uniform law of \(s\) has density \(1/(2b)\) on \([-a,a]\), giving half of the uniform law there. Left compact invariance makes the retained flag marginal \(\omega\). The inverse stretch is \(\ge e^{-2b}\), and \(\lambda(E)^k e_E({\rm in})\le R_s\) by \(\lambda(E)\le1\) and the normalization \(\int e_Ed\omega=1\). This proves the claimed split with
\[
 \delta=\frac{c_{\min}\nu_0\{\|g\|\le e^{b/2}\}\,e^{-(D_{\rm g}+2)b}}{2R_s}>0 .
\]
The remaining mass is \(1-\delta\) from every flag. For the twisted grouped step \(P_{it}\) the split factor is \(\operatorname{sinc}(at)\) and the complementary norm is bounded by its mass. Hence \(\|P_{it}^m\|_\infty\le D(t)^m\), \(D(t)=1-\delta(1-|\operatorname{sinc}(at)|)\). Since \(|\sin u|<|u|\) for \(u\ne0\), this is a spectral-radius gap at every nonzero frequency, uniform outside each neighborhood of zero. It proves the required nonlattice property, including exclusion of a flag-dependent phase at nonzero frequency.

**§6 ⟨1⟩2. Variance and analytic constants.** The split gives the unique stationary probability \(\varpi\) and \(\|P_0^m-\Pi\|\le2(1-\delta)^m\), where \(\Pi f=\varpi(f)1\). The stretch and reciprocal are bounded by the product of column caps \(V_1=4+(K_0+\max_a|v_a|)/h\). The inverse-stretch tilt in the probability costs one extra power. This gives
\[
 \mathbb E_x e^{2|Y_1|}\le L_1=R_s(D_c\mathbb EV_1^3)^k,\qquad
 \|P_z-P_0\|_\infty\le L_1|z|\quad(|z|\le1).
\]
The second inequality uses \(|y|e^{|y|}\le e^{2|y|}\). The resolvent sum for \(P_0\) is bounded by \(4/\delta+8/(3\delta)<7/\delta\) on \(|w-1|=\delta/4\) and \(2/\delta+4/\delta<7/\delta\) on \(|w|=q_1=1-\delta/2\). The same majorant applies outside the two disks. For \(r=\delta/(100L_1)\), Neumann inversion gives \(8/\delta\) there. Resolvent subtraction and integration over the first circle give \(\|\Pi_z-\Pi\|\le14L_1|z|/\delta\), hence a rank-one projector. The eigenvalue lies in the first disk and its analytic log \(\chi(z)\) satisfies \(|\chi|\le1\). Integrating on the second circle gives the remainder \( (8/\delta)q_1^m\) of (9).

The \(k\)-step eigenvalue relative to the untilted one is the \(k\)-th power of the similarly normalized column eigenvalue for small real tilt. The column operator commutes with the grouped projection, with positive action on its strictly positive eigenvector. The Haar-start moment before the transform is even by the area-preserving angular Jacobian in *q-rate* (a), for each length and each starting passive plane after integration in its angle. By (9), its \(m\)-block growth rate is \(\lambda(E)^k e^{\chi(z)}\) for small real \(z\), with nonzero positive leading coefficient. This proves evenness of \(\chi\) and zero drift. Comparing \(|e^{\chi(it)}|\) to \(D(t)=1-\delta a^2t^2/6+O(t^4)\) gives the **proved** variance bound
\[
 0< v_0:=\delta a^2/3\le v_b:=\chi''(0)=k v(E)\le2/r^2 .
\]
The upper bound is Cauchy's estimate. \(v(E)\) is the curvature in the log-stretch tilt of the column pressure at zero tilt, a different derivative from the curvature in physical energy.

**§6 ⟨1⟩3 and ⟨1⟩6. Two local statements.** For the triangle \(\psi(y)=(1-|y|)_+\), \(\widehat\psi(t)=j(t)=\operatorname{sinc}^2(t/2)\) with integral \(2\pi\). For \(t_0=\min(r/2,v_0r^3/8,1)\) the Cauchy bound gives \(|\chi(it)+v_bt^2/2|\le2|t|^3/r^3\) and \(\Re\chi(it)\le-v_0t^2/4\) for \(|t|\le t_0\). In Fourier inversion split at \(t_0\). Interpolation of the exponents on the near part gives the cubic error \(2m|t|^3/r^3\), the projector error is \(14L_1|t|/\delta\), and the smoothing error is bounded by \(t^2\) since \(|1-j(t)|\le t^2\). The residual inner operator bound is \((8/\delta)q_1^m\). Outside, use \(j(t)D(t)^m\) for the kernel and \(e^{-mv_0t^2/2}\) for the Gaussian. Multiplying the sum of the two integrals by \(\sqrt m/(2\pi)\) reproduces the full error (10), denoted \(R_m\) below. It tends to zero by Gaussian rescaling and the sinc gap away from zero. The Gaussian term in (8) is \(e^{-y^2/(2mv_b)}\varpi(f)/\sqrt{2\pi v_b}\).

For the density statement reserve \(l=k_s/k\) grouped steps. The *q-rate* weighted Haar majorant also proves a joint upper density \(C_{\rm den}=R_sD_c^{k_s}e^{b_g+1}B_s/2\) against \(d\omega\,dy\) on this terminal block. In fact average the change of variables \(g\mapsto K g A_s\) over Haar compact \(K\) and \(s\) uniform on \([-1,1]\). The group weight grows by at most \(e^{b_g}\), the inverse stretch by at most \(e\) relative to \(\|g\|\), the twist is at zero, and the shifted height has density at most \(1/2\) while the flag is Haar. The ground-state factor is bounded by \(R_sD_c^{k_s}\). The remaining integral is at most \(B_s\) by *q-rate* (6).

In the first \(n=m-l\ge1\) steps the split choices are Bernoulli with fixed success probability \(\delta\). Markov's inequality for \(2^{-\#\mathrm{successes}}\) costs \(2^{\delta n/2}(1-\delta/2)^n\le e^{-\delta n/8}\) on fewer than \(\delta n/2\) successes. On that event the terminal density costs at most \(C_{\rm den}e^{-\delta n/8}\) using the reserved block. On the good event, conditioned on split choices, flags and residual displacements, the successful displacement variables are independent uniforms. For \(b_n=\lfloor\delta n/2\rfloor\ge3\), the derivative of their convolution density is bounded by
\[
 D_n=\frac{1}{\pi a^2}\left[\frac7{2b_n}
             +2q_u^{b_n}+\frac{2^{2-b_n}}{b_n-2}\right],
 \qquad q_u=\max_{1\le t\le2}|\operatorname{sinc}t| .
\]
Indeed Fourier differentiation costs \(1/(\pi a^2)\) times the integral of \(t|\operatorname{sinc}t|^{b_n}\) over \(t>0\). Use \(e^{-b_nt^2/7}\) through 1, the maximum \(q_u^{b_n}\) from 1 to 2 with \(\int_1^2 t\,dt\le2\), then \(t^{-b_n}\). Mixtures and terminal tests \(\|f\|_\infty\le1\) preserve the bound. Convolution with the triangular probability density changes the good density by at most \(D_n\) because its shifts have magnitude at most one. Bound both bad densities separately by the terminal-block estimate. Thus (8) for the density \(p_m(x,y;f)\) has error at most \(R_m+\sqrt m(D_n+2C_{\rm den}e^{-\delta n/8})\), tending uniformly to zero. This uses the essential supremum in \(y\) for each starting flag and bounded terminal test. Values of a density assigned arbitrarily at null displacements are outside the assertion.

**§6 ⟨1⟩4–5. The precise bridge law.** Let \(\mathbb P_{E,x}\) be the ground-state-transformed path law with starting flag \(x\) and zero initial height. For \(m\) grouped steps put \(U_j=S_{kj}\). Use the probability
\[
 \frac{\psi(U_m)\,d\mathbb P_{E,x}}{\mathbb E_{E,x}\psi(U_m)}
\]
on the interpolated path through \((j/m,U_j/\sqrt{m v_b})\). This is the entire pin. The terminal flag is averaged, and there is no physical squared-mark, exterior, passive-plane join, soft killing, or port weight in this probability.

For a fixed partition into intervals of lengths \(m_i\) with fractions \(l_i>0\), insert the shifted imaginary frequencies \(t+\xi_i/\sqrt{mv_b}\) into the chronological product and integrate against \(j(t)dt/(2\pi)\). At \(t=u/\sqrt{mv_b}\), (9) makes the bounded-\(u\) integrand tend to \(\exp[-\sum_i l_i(u+\xi_i)^2/2]\), since the projectors converge to the same \(\Pi\). The largest interval controls the tails. The sine series gives \(D(t)\le e^{-\delta a^2t^2/7}\) on \(|t|\le1\). Outside, use \(q=1-\delta+\delta\max(1/2,\max_{1\le |t|\le2/a}|\operatorname{sinc}(at)|)<1\) and integrability of \(j\). Completing the square after division by the pin mass yields the characteristic function \(\exp[-(\sum_i l_i\xi_i^2-(\sum_i l_i\xi_i)^2)/2]\).

For tightness, \(\int jD^p/(2\pi)\le C_J/\sqrt p\) with \(C_J=\sqrt{7\pi/(\delta a^2)}/(2\pi)+(2e|\log q|)^{-1/2}\), using the small-frequency Gaussian and the maximum of \(\sqrt p\,q^p\). For \(1\le l'\le m/2\), insert either real tilt \(\pm r/(2\sqrt{l'})\) on the increment of length \(l'\). For that operator power, evenness and Cauchy's bounds give \(|\chi(z)|\le2|z|^2/r^2\) at this tilt, so its norm is at most \((2+8/\delta)e^{1/2}\). At least one complementary interval has length \(\ge m/4\). It contributes at most \(2C_J/\sqrt m\) after Fourier integration. The pin mass is \(\ge1/(2\sqrt{2\pi m v_b})\) when (10) is below \(1/(2\sqrt{2\pi v_b})\). Summing the two tilt bounds gives \(C_p=8 C_J\sqrt{2\pi v_b}(2+8/\delta)e^{1/2}\) for the exponential moment of the absolute increment at tilt \(r/(2\sqrt{l'})\). Since \(u^4\le24e^u\) for \(u\ge0\), the normalized fourth moment is bounded by \(K(l'/m)^2\) with \(K=384 C_p/(r^4 v_b^2)\). Linear interpolation gives the printed \(10^4K|t-s|^2\), by dividing long mesh intervals into at most three complete pieces and two partial cells. At dyadic scale \(2^{-j}\) the union bound at threshold \(2^{-j/8}\) costs \(10^4K2^{-j/2}\). Summing the geometric tail and using the adjacent dyadic approximations proves tightness. The limit in \(C[0,1]\) is the standard Brownian bridge, hence its range converges to the law with CDF \(F\). This covers block endpoints with interpolation. The exact-displacement local limit for the unrestricted endpoint does not assert an exact-endpoint path bridge.

All the bounds in these steps are uniform in \(E\) on the rate band at fixed \(W,h\), and in the starting flag. The bridge convergence with the normalization \(\sqrt{m v_b(E)}\) has the same uniformity, including sequences of such energies, because the Gaussian tail bounds and the Taylor remainders for bounded normalized frequencies are uniform, and the pin-mass and moment tests can use \(v_0\le v_b\le2/r^2\). The constants depend on \(W,h\). There is no width- or disorder-uniform claim here.

**§6 ⟨1⟩7. Static energy selection.** Put \(D_\perp=\operatorname{diag}((-1)^a)\). In the column convention of *q-rate*, \(D_\perp A_\perp D_\perp=-A_\perp\) gives \(\mathsf T_{-E}(-v)=-C\mathsf T_E(v)C^{-1}\) with \(C=\operatorname{diag}(D_\perp,-D_\perp)\). The orthogonal antisymplectic map \(C\) preserves the quotient metrics under transport and the global sign leaves norms and unoriented flags unchanged. Gaussian symmetry conjugates the entire real tilted transfer, proving \(\lambda(E)=\lambda(-E)\) and \(v(E)=v(-E)\).

For analyticity of the untilted \(\lambda(E)\), changing energy by \(w\) in centered controls multiplies the \(kW\)-variable density by \(e^{-w\sum v_i-kWw^2/2}\). The column matrices in these controls stay real and fixed inside the kernel. For \(|w|\le1\) the derivative of this factor is bounded by \((|\sum v_i|+kW)e^{|\sum v_i|+kW/2}\). The Gaussian envelope is integrable against the product of column caps and the ground-state factor \(R_sD_c^k\). This gives \(L_E\) of §6 ⟨2⟩2 and a change of at most \(L_E|w|\). Use the same group certificate on an enlarged compact band when \(E\) is outside the rate band, as permitted by the control-density proof of *q-rate* (5)–(7). For \(|w|\le\min(1,\delta/[100(1+L_E)])\) the preceding contour estimates apply. The positive eigenfunction from the nearby projection for real \(w\) identifies the positive \(k\)-th root with the perturbed pressure. This proves real analyticity on the whole line.

The function is nonconstant. To verify the strict value away from the band, use the lower density argument of *q-rate* ⟨1⟩9–10 at \(E=K_0+2\), with just the shifts of magnitude at most \(1/\sqrt N\). All counted energies are outside the rate band. The density integrates with factor \(2e^{-1/2}/\sqrt N\). Use the subexponential factors and the order of limits (distance, cap, core length) from the fixed-core proof. Hence the lower distance-root bound for this high-energy boxed mass is \(\lambda(K_0+2)\). The upper bound from *q-rate* ⟨1⟩11 and *q-crossing* (8) on the same mass is
\[
 2dMq_0^d/(1-q_0)+2e^{-(K_0+d-4h)^2/2},\qquad
 q_0=4h^{3/4}/[.96(K_0-5)^{3/4}]<1/(2D_0),\quad D_0=4+W/h.
\]
Thus \(\lambda(K_0+2)\le q_0<\Lambda/2\), since \(\Lambda\ge1/D_0\). Isolated zeros of the nonconstant analytic function \(\lambda-\Lambda\) give finitely many maximizers in the compact band, in sign pairs with a possible zero. This argument uses a high-energy lower bound before taking distance roots and does not infer a pointwise upper bound solely from an integrated limit.

For any nonempty closed \(I\subset[-K_0,K_0]\), use the proof of *q-crossing* ⟨1⟩6 with \(\lambda(E)\) in place of its upper bound \(\Lambda\) in the eigenfunction comparison, valid when \(d\ge k_s+2\). The absolute-mark density is at most \(h\pi\mathsf a_\ast^2 C_3\lambda(E)^{n-1}\) at a landing in column \(n\), since \(\lambda(E)^{-k_s}\le D_c^{k_s}\). The squared density is bounded by it. The normalized mass on \(I\) is at most
\[
 \frac{2K_0 W h\pi\mathsf a_\ast^2 C_3}{(1-\Lambda)\mathsf F_{\rm poly}}
    (\max_{E\in I}\lambda(E))^{d-1}.
\]
The high-energy allowance divided by \(\mathsf F_{\rm poly}\) bounds the off-band mass. The polynomial floor implies concentration in every neighborhood of the maximizers for the same boxed annealed law as in (a). The proof gives equality of the tilt variances inside each sign pair and no comparison of the variances or limiting weights of different absolute maximizing energies. Concentration is at fixed \(W,h\), with no width- or disorder-uniform onset.

## (e) Energy-cell implications and the scalar integral test

**§7 ⟨1⟩1.** With the exact geometry and plateau in (a), let \(M_d(b)\) be the random-offset cell statistic (11). The normalized offset fraction for two energies to share a cell is \(\psi((E_j-E_k)/b)\). This holds for repeated energies as well. Expanding the quadratic projection gives the signed pair sum, including all diagonal terms. Fourier inversion of the triangle against the cosine gives the exact identity \(M_d(b)=b(\pi P_{\rm box})^{-1}\int_0^\infty \operatorname{sinc}^2(bu/2)p(u)\,du\). The function \(p(u)\) is the boxed expected target population. With \(S=\sigma T\), positivity and the lower bound of the kernel on \(0\le u\le S\) at \(b=1/S\) give \(\bar p(S)/P_{\rm box}\le \pi\, M_d(1/S)/\operatorname{sinc}^2(1/2)\).

**§7 ⟨1⟩2, lower-crossing criterion.** The exact and unproved hypothesis is
\[
 \varepsilon_d:=\sup_{b\ge he^{-H_-}}
        [M_d(b)-\mathbb P_{\rm mark}\{c(E_j)\ge b\}]_+\ \longrightarrow0 .
\tag{13}
\]
For \(S\le S_\ast=e^{H_-}/h\), the width \(1/S\) is in this range. On the good static upper-current event, \(c(E_j)\le h e^{-2H_-}< h e^{-H_-}\), so \(\mathbb P_{\rm mark}\{c(E_j)\ge1/S\}\le e_d^-\). The boxed fraction is bounded by \(\pi(\varepsilon_d+e_d^-)/\operatorname{sinc}^2(1/2)\). Put
\[
 a_1(S_\ast)=8h S_\ast\sqrt U\,e^{-\beta d^2/2}/\mathsf F_{\rm poly},
 \qquad a_2=C e^{-\beta d^2/8}/\mathsf F_{\rm poly}.
\]
The corresponding comparison of ordinary numerators in *q-confinement* (5) gives \(4hS_\ast\), so the report's factor \(8hS_\ast\) is a valid bound. The plateau comparison has exactly the stated \(C\). Use the longitudinal box, or in the certified range use the square prescription with \(d^2\ge W\). Dividing by the strip plateau gives the finite sufficient bound
\[
 \sup_{0<S\le S_\ast} f_{W,d}(S/\sigma)
 \le \frac{[\pi/\operatorname{sinc}^2(1/2)](\varepsilon_d+e_d^-)+a_1(S_\ast)}{1-a_2}
 \quad(a_2<1).
\]
Both comparison errors vanish at fixed \(W,h\) by the exact-base floor, since its reciprocal grows at most exponentially in \(d\) times a polynomial and the cut errors have quadratic exponents. Under (13) this proves \(\log(JT_f(d))\ge H_-\) for each fixed \(0<f<1\) and all large \(d\). In fact the finite test when the displayed bound is \(<f\) excludes a crossing at the horizon as well. Here \(H_-\asymp_{W,h}\sqrt{d/\log(d+1)}\). The comparison applies through the entire early interval.

The alternative Abel criterion in the same step is also valid. It assumes that the positive part of the excess of the true integrated Abel density over the frozen one, divided by \(P_{\rm box}\), tends to zero uniformly for widths \(\eta\ge(h/2)e^{-H_-}\). The frozen upper bound is at most \(e_d^-+2e^{-H_-}\) there. Positivity gives \(\bar p(S)\le e Q^{\rm A}_{\rm box}(1/(2S))\), as in *q-confinement* (8), and the same cut comparison finishes. The excess bound is the hypothesis of this criterion. Equation (1) controls the frozen quantity.

**§7 ⟨1⟩3–4, profile criterion.** The exact and unproved hypothesis at a proposed \(s>0\) is
\[
 \epsilon_d(s):=\sup_{b>0}
   \left|M_d(b)-F\!\left(\frac{\log(h/b)}{s\sqrt d}\right)\right|\ \longrightarrow0 .
\tag{14}
\]
Set \(L=s\sqrt d\). Integrating by parts twice gives \(K(t)=\int_0^\infty yK''(y)(1-t/y)_+\,dy\) for \(K(t)=1/(1+t^2)\). The weight has mass one and total variation at most two because \(K''(y)=(-2+6y^2)/(1+y^2)^3\) and the integral with \(-2\) replaced by \(+2\) is two. The boxed normalized Abel value \(A_d(b)\) at rate \(b\) therefore equals \(\int yK''(y)M_d(by)\,dy\). It differs from \(F(\log(h/b)/L)\) by at most
\[
 e_A=2\epsilon_d(s)+\int_0^\infty |yK''(y)|\,\omega_F(|\log y|/L)\,dy ,
\]
where \(\omega_F\) is the modulus of continuity of the CDF on the whole real line. Dominated convergence gives \(e_A\to0\) under (14).

For ordinary time the measure \(p(-S\log t)\,dt/P_{\rm box}\) on \(0<t<1\) has \(j\)-th moment \(A_d((j+1)/S)/(j+1)\), by substitution. Its mass is at most \(1+e_A\). The reference \(F(\log(hS)/L)\,dt\) has moment differences bounded by \([e_A+\omega_F(\log(j+1)/L)]/(j+1)\). Integrate \(g(t)=t^{-1}\mathbf1_{[e^{-1},1]}(t)\) to recover the ordinary fraction. If \(0<\zeta\le e^{-1}/2\), the two ramps on either side of \(e^{-1}\) multiplied by \(1/\max(t,e^{-1}-\zeta)\) have norm \(\le2e\), Lipschitz bound \(D_\zeta=2e/\zeta+4e^2\), and integral gap \(\le4e\zeta\). The degree-\(n\) Bernstein polynomials have sup errors \(\le D_\zeta/(2\sqrt n)\) by binomial variance and monomial coefficient sum \(\le2e3^n\) by expansion. Hence the uniform box error is at most the right hand side of (15),
\[
 D=4e\zeta+(2+e_A)D_\zeta/(2\sqrt n)
            +2e3^n[e_A+\omega_F(\log(n+1)/L)] .
\]
Choose small \(\zeta\), then large fixed \(n\), then let \(d\to\infty\).

Through \(S_u=e^{Lu}/h\) at fixed \(u>0\) the full-strip fraction differs from its proposed profile by at most \((D+a_1(S_u)+a_2)/(1-a_2)\), with \(a_1,a_2\) as above. This bound tends to zero in the specified order. It implies the ordinary profile \(f_{W,d}(e^{\xi s\sqrt d}/J)\to F(\xi)\) at every \(\xi>0\). For \(0<l<F^{-1}(f)<u\), make the bound strictly smaller than \(\min(f-F(l),F(u)-f)\). All times through \(e^{Ll}/h\) in dimensionless units have fraction \(<f\) and the fraction at \(S_u\) is \(>f\). Continuity of the ordinary trace and strict increase and continuity of \(F\) (*ch-profile* ⟨1⟩4, ⟨2⟩3 and *l-sqrt*) give \(\log(JT_f(d))/(s\sqrt d)\to F^{-1}(f)\). The argument requires no monotonicity of the time trace or level spacing. The scale \(s\) is part of the hypothesis. Neither proof identifies the strip scale unconditionally. The uses of the criteria in §§9–10 are conditional or conjectural.

**§7 ⟨1⟩5, both directions of the approximation.** Fix the off-port environment and the source potential \(t=v_o\). Delete the landing only. On each regular pole interval its real Schur center \(v(E,t)=B_E+g_E^2/(t-A_E)\) has derivative \(1+\|(D'-E)^{-1}a'\|^2\), where \(D'\) and \(a'\) are the landing-deleted operator and its coupling column. This equals the squared norm in the normalization \(u(x)=1\). The source value in that normalization is \(r(E,t)=g_E/(t-A_E)\). The signed mark \(u_j(o)u_j(x)\) times the landing Jacobian is therefore \(r(E,t)\). The formulas hold away from the finite pole sets, and eigenvectors vanishing at the landing contribute zero. For two copies with common off-port environment and source, integrate landing potentials against \(\rho(v_x)k_\epsilon(v'_x-v_x)\), \(k_\epsilon=(2\epsilon)^{-1}\mathbf1_{[-\epsilon,\epsilon]}\). The two rank-one substitutions, followed by \(\rho(t)\,dt\), give (15a) including the diagonal contribution as \(\epsilon\downarrow0\). Absolute integrability follows before the substitutions by \(\sum_j|u_j(o)u_j(x)|\le1\) in each copy. There is no independent resampling of the environment at the second energy.

By the triangle Fourier identity the difference from (11) is bounded by averaging the error in the opposite-time amplitude product. A perturbation of the landing potential of modulus \(\le\epsilon\) gives by unitary Duhamel an error \(\le\min(2,\epsilon|u|)\). The time density is \(b\operatorname{sinc}^2(bu/2)/(2\pi)\) on the whole real line. Split at \(|u|=1/\sqrt{b\epsilon}\). The inner part costs at most \(\sqrt{\epsilon/b}\) and the two tails, using the bound \(2/(\pi b u^2)\) for the time density, cost at most \((8/\pi)\sqrt{\epsilon/b}\). Since \(1+8/\pi<4\) and there are at most \(N\) landings, this proves (15b) for \(0<\epsilon\le b\). Take
\[
 \epsilon=\epsilon(b,d)=b[\min(1,\mathsf F_{\rm poly})/(4Nd)]^2 .
\]
The normalized error is at most \(1/d\) by the floor. Positive part and absolute value are both 1-Lipschitz. Thus replacing \(M_d(b)\) by \(M_{d,\epsilon(b,d)}(b)\) changes either hypothesis supremum by at most \(1/d\). This proves equivalence of the *convergence tests* in both directions. Once a test converges its associated physical conclusion follows in the direction proved above. Formula (15a) by itself supplies no estimate of either test or converse from the physical conclusion.

## (f) Growing width and novelty

Fix \(h>0\). At each distance \(d\), take the largest integer \(j\le d\) for which at every width \(2\le w\le j\) and every launch row the finite tests of (a) hold and \(e_d^+(w,h)+e_d^-(w,h)\le1/j\), with zero if there is no such \(j\ge2\). The optional test at \(w=1\) gives the same kind of schedule, by the width-one conventions of *q-rate* and *q-gap*. This version starts at 2, the domain of the report. At fixed \(j\) there are finitely many tests and each eventually passes for all larger distances. The schedule thus tends to infinity. Along any \(2\le W(d)\le j(d)\) eventually, the exception in (1) is at most \(1/j(d)\) at the \(H_\pm\) of the actual width. The explicitness is the test using inherited integrals and scalar comparisons. This yields no quantified growth rate for the allowed widths.

The schedule extends the fixed-width use of *q-gap* and *q-crossing* to the boxed **static current**. The diagonal construction parallels the already accepted late-time schedule in *q-crossing* (d), which uses the moderate- and very-large-time errors and any fixed \(\gamma>1/2\). It does not extend the confinement or elementary floor in *q-confinement*, and it does not extend the width-independent rate enclosure in *sr-strips*, which assumes \(\ell=\log(1/h)\ge1024\). The uniform tail-width convergence in *sr-width* (16) concerns normalized log plateaux over \(W\ge2L(n)+1\). This bounded-from-above diagonal schedule for a boxed mark statistic supplies no such convergence.

The new static estimates use the same gap and lift input as the preceding strip law. Their new observable is the intrinsic current of the off-port solution plane. At positive width, the exact two-Gaussian Cauchy–Poisson reduction and the ladder cancellation add results to the real two-port coordinates of *q-rate* and the obstructions in *q-ladder*. The free shear extends the algebraic measure estimate to the strip quotient. It does not supply the comparison between real and absorptive quantities that *ch-shear* uses on the chain. The uniform displacement component strengthens the low-frequency input of *q-gap* for the bare quotient walk and yields the unrestricted local limit and pinning conclusions. *ch-local* already handles a stronger physical-weight local problem in width one. The real energy-cell approach gives new sufficient tests, alongside the different signed complementary-projection test in *q-reduction*. It leaves the early physical strip estimates open.

## (g) Width-one conventions

At \(W=1\), the passive plane is zero and the quotient Euclidean metric is the ordinary metric on the pair \((u_{j+1},u_j)\). The column matrix in *q-rate* is
\[
 \mathsf T_E(v)=\begin{pmatrix}(v-E)/h&-1\\1&0\end{pmatrix}.
\]
It is the matrix \(\mathsf A((v-E)/h)\) of *ch-local* and *u-transfer* (f). Both families use the same inverse-first-stretch kernel with multiplier \(e^{\vartheta\log\|\mathsf A e\|}\) in the real tilt. One may use the angular convention in either node by an orthogonal change of coordinates. The positive eigenfunction normalizations divide by the untilted eigenvalue, so the normalized log-pressure second derivative is unchanged. For example, the positive bounded eigenfunction near zero tilt identifies the same growth rate on the bounded flags and the chain angular space by pairing positive tests with it. Grouping \(k\) steps multiplies log-pressure by \(k\), and (7) divides by \(k\) to recover the per-column curvature.

For the Bessel convention, the calculation in REVIEW27b §(b), reflected in *ch-local* ⟨1⟩3 and *v-curvature*, gives the zero-energy angular eigenvalue \(2Mh\Lambda_{\rm Bes}(\vartheta)\) before stochastic normalization. In signed ratio coordinates \(\vartheta\) multiplies the same log stretch up to endpoint terms. It shifts the Bessel order by \(\vartheta/2\), from the change \(v=2\log|x|\) in the Bessel integral. Therefore the report's \(v(0)\) agrees with \(v_h=(\log\Lambda_{\rm Bes})''(0)\) in tilt \(\vartheta\). There is no factor \(k\), \(1/2\) or \(4\) to insert in this identification.

The factor 2 in \(s_h=2\sqrt{v_h}\) has a different origin. The chain's proved physical width threshold compares \(\log(1/\eta)\) to twice the radial range, by the factors \(\eta e^{2\operatorname{rg}}\) and \(\eta^{-1}e^{-2\mathcal H_\ast}\) in *ch-shear* and *ch-profile*. With \(m=d+O(1)\), the range scale is \(\sqrt{m v_h}\). The change from \(\log(1/\eta)\) to \(\log(JT)\) at fixed rate multiplier is an additive constant. This agrees with a proposed \(2\sqrt{v(E_\ast)}\) if the strip has the corresponding physical threshold. The auxiliary bridge alone cannot supply that threshold.

On the chain the Gaussian energy sandwich in *ch-crossing* (b) makes \(E=0\) the unique maximizer on its compact energy band, and the large-energy operator bound in (c) excludes larger energies. *Ch-plateau* identifies the energy curvature and the \(d^{-1/2}\) energy window, and *ch-local* controls the free and softly killed kernels needed in the physical calculation. REPORT33 proves finiteness of the strip maximizers and equality of the variances across each sign pair. A sole zero, a nonzero sign pair, and several distinct absolute energies are all compatible with those strip statements. The argument selects no single variance across distinct absolute energies. I found no disagreement with the accepted chain conventions.

## (h) Deterministic checks

I reran the author's exact command from the project root.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py

It passed on the \(2\times5\) and \(3\times4\) patches at \(h=2/5,E=-4/9,\eta=2/7\) with opposite corner ports. The bond currents, full and Schur inverses, imaginary Gram identity and pole-free ratio agreed. The script also checked the completed square, shear derivatives \(21/5\) and \(21\), and the two scalar kernel identities.

I added and ran an independent exact check.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/review33_scratch/check_abel.py

On a \(2\times3\) open ladder at \(h=2/3,E=1/3,\eta=2/5\), with symbolic real port potentials on the same row at columns 0 and 2, the script obtains the absorption kernel directly from the full determinant and its cofactor. The determinant is affine in the landing potential. Its root gives the conditional Poisson kernel, and the cofactor denominator after integrating the flat landing variable gives a quadratic in the source potential. Exact arithmetic verifies the location, width, scalar prefactor and equality of the full two-potential density with the Cauchy–Poisson product. Multiplication by the two Gaussian densities and integration therefore yields the claimed formula without numerical quadrature. A separate symbolic \(2\times2\) check verifies the cancellation \(g_0=0\), the positive-width numerator and the Gram determinant in (b) for symbolic positive \(h,\eta\). Both commands exited successfully. These checks are finite identities and do not test an asymptotic assertion.

## Statements eligible for acceptance

1. **Theorem and deterministic bounds — current of the two-port plane.** In an open finite Gaussian strip of any fixed \(W\ge2,h>0\), for ports in distinct columns define \(c(E)\) by the absolute bilinear current on an orthonormal off-port solution pair at \(E\notin\operatorname{spec}D\). It is basis-, cut- and port-potential-independent at fixed \(E\) and equals \(|g_E|/\sqrt{\det N_E}\) in (2). For a real unit simple eigenvector \(u_j\) in its domain, \(|u_j(o)u_j(x)|\Delta_j\le c(E_j)\le h\|(u_j(i),u_j(i+1))\|\) at every separating cut. In \(\mathcal B_d\), under the annealed probability in (a), the event \(e^{-33H_+}\le c(E_j)\le he^{-2H_-}\) has exception at most \(e_d^++e_d^-\) with the tests in (a), tending to zero. For \(0<\alpha<1/2<\gamma\), the strict power thresholds \(e^{-d^\gamma}<c(E_j)<e^{-d^\alpha}\) hold with exception smaller than every inverse power. The explicit diagonal width schedule in (f) also preserves the two-scale probability. Inputs are *s-remainder* (c), *q-crossing* (1), (3), (6)–(8) and *q-gap* (1) and the two retained-set proofs.
2. **Theorem and bound — Abel and static densities.** In the same finite geometry, conditional on the off-port environment, the Abel site energy density at resolvent width \(\eta>0\) is \(\pi w_z c_z^2/\sqrt{c_z^2+\eta^2}\), \(z=E+i\eta\), with \(c_z\) from (2) and the Cauchy–Poisson expectation (4). The static density is \(\pi w_Ec(E)\), with the real Cauchy expectation in (b), off the deleted poles. Both weights lie in \([0,M^2]\). Equation (16) is the corresponding determinant formula. The Abel density is \(\le\pi M^2 h^2 e^{-2H}/\eta\) when the smaller singular value of the normalized complex plane at some separating cut is \(\le e^{-H}\). For the frozen comparison the normalized integrated fraction lies between the two explicit bounds in (b), with \(66H_+\) and \(he^{-2H_-}/\eta\). Inputs are the two-port real averaging in *q-rate* (a), the resolvent normalization in *q-abel* (from *a-slab*), and statement 1 here for the frozen bounds.
3. **Obstruction — pointwise width comparison.** On the two-column open ladder at \(E=0\) with the deleted diagonals \(1,-1\), \(g_z=2h^2z/(1-z^2)\). For each \(h,\eta>0\) and each finite \(C\), \(c_{i\eta}>C c(0)\) on a set of positive off-port Gaussian probability. The exact Schur calculation and continuity suffice, with no earlier estimate.
4. **Bound — specified real quotient shear.** Under the *q-rate* normalized real path law, for \(m\ge k_s,\ 0\le i\le m-k_s,\ j=i+k_s\), starting from any flag at \(|E|\le K_0\), the balanced derivative norm is \(e^{S_m-S_i-S_j}\). The probability of \(\|Y\|\le L,\ S_m-S_i-S_j\ge2H-B\) is at most \(2^{b_g}B_{s,2}R_sD_c^{k_s}L e^{B-2H}\) for \(L>0\), with \(B_{s,2}\) and Haar normalization in (c). A union over block positions costs at most \(m\). Input is *q-rate* (5)–(7) and the weighted Haar upper bound in its proof.
5. **Theorem — unrestricted quotient local limit and triangular-window bridge.** Under the real path law of 4 at fixed \(W,h\), let \(U_m=S_{km}\). The \(k\)-block split has mass \(\delta\) from (6) and product law \((e_Ed\omega)\otimes{\rm Unif}[-a,a]\). For all real \(t\), \(\|P_{it}^m\|_\infty\le D(t)^m\), with strict gap for \(t\ne0\), and \(0<\delta a^2/(3k)\le v(E)\le 2/(kr^2)\) with \(r=\delta/(100L_1)\). The limit (8) holds uniformly for the triangle with error (10), and for the displacement density in essential supremum with additional error \(\sqrt m(D_n+2C_{\rm den}e^{-\delta n/8})\) and the tests in (d). Under \(\psi(U_m)d\mathbb P_{E,x}/\mathbb E_{E,x}\psi(U_m)\), the interpolated block path in units \(\sqrt{mk v(E)}\) converges to a standard Brownian bridge, hence its range converges to \(F\). All statements are uniform in the starting flag and the rate band at the chosen width and disorder. The proof uses *q-rate* (a), (5)–(7) and the quotient metric and Haar bounds there.
6. **Theorem — static marked energy selection.** At fixed \(W,h\), \(\lambda(E)\) is real analytic and nonconstant, with finitely many band maximizers in sign pairs and possibly zero. The tilt variance agrees across each sign pair. The boxed annealed law concentrates in every open neighborhood of these maximizers, with the explicit closed-set and high-energy bounds in (d). Inputs are *q-rate* (3), (5)–(7), ⟨1⟩9–11 and *q-crossing* (1), (8) and ⟨1⟩6.
7. **Criteria and finite-test bound — ordinary crossings.** For the open strip at fixed \(W,h\), assuming the boxed estimate (13) yields \(\log(JT_f(d))\ge H_-\) eventually for each fixed \(f\in(0,1)\), with the early-horizon bound in (e). The alternative uniform Abel excess hypothesis of (e) also suffices. Assuming (14) at \(s>0\) yields the ordinary profile \(f_{W,d}(e^{\xi s\sqrt d}/J)\to F(\xi)\) at fixed \(\xi>0\) and the first-crossing limit \(\log(JT_f(d))/(s\sqrt d)\to F^{-1}(f)\), with the finite bounds in (e). Both numbered assumptions and the alternative excess estimate remain open. The cell identity (12) and the approximation (15a)–(15b) are unconditional finite results. At \(\epsilon(b,d)=b[\min(1,\mathsf F_{\rm poly})/(4Nd)]^2\), the two-energy integral tests the two hypotheses with a supremum error at most \(1/d\) in either direction. Inputs are statements 1 and 2 here for the current-based criterion, *q-crossing* (1) for the floor, *q-confinement* (5), (7)–(8) for spatial comparison and first crossing, and the CDF facts of *ch-profile* and *l-sqrt*. The profile criterion is independent of the auxiliary bridge theorem in statement 5.
