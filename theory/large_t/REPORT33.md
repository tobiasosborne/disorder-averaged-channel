# The two-port current and the scalar quotient bridge on an open Gaussian strip

## 1. Summary

Fix \(h=J/\sigma>0\), an integer \(W\ge2\), and any launch row. New PROVED labels below are claims of this report awaiting independent review. The physical lower crossing bound in target A is still open.

1. **PROVED (physical static marks).** There is an endpoint-potential-independent scalar \(c(E)\), with units of energy in the scaled Hamiltonian. It is the absolute bilinear longitudinal current (Wronskian) of an orthonormal basis of the two-dimensional space of solutions off the two ports. In the box of longitudinal radius \(d^2\), under the annealed squared-mark law of `q-gap`,
   \[
   \Pr_{\rm mark}\{e^{-33H_+}\le c(E_j)\le h e^{-2H_-}\}\longrightarrow1. \tag{1}
   \]
   The scales are precisely (44) of REPORT21. The deterministic inequalities behind this are \(c(E_j)\ge |u_j(o)u_j(x)|\Delta_j\) and \(c(E_j)\le h\|(u_j(i),u_j(i+1))\|\) at **every** separating bond. Section 3 gives finite-distance error tests. Thus a positive real variable built without either port potential has both logarithmic exponents \(1/2\) under physical marks.
2. **PROVED (positive width).** Delete both ports and use the resolvent of the remaining real symmetric matrix at \(z=E+i\eta\). Its two-column Gram matrix and its off-diagonal self-energy give \(c_z\) in (2), where \(c_E=c(E)\). After integrating the two Gaussian port potentials the exact Abel site density is
   \[
   \pi w_z\,c_z\,[1+(\eta/c_z)^2]^{-1/2},\qquad 0\le w_z\le M^2.
   \]
   The remaining factor is the one-dimensional Cauchy expectation (4), including the Gaussian convolution inside it. The exact static site density is \(\pi w_E c(E)\). If the least stretch of the normalized complex solution plane at a separating cut is at most \(e^{-H}\), its positive-width density is at most \(\pi M^2h^2 e^{-2H}/\eta\) (§8). **REFUTED.** Pointwise domination \(c_{E+i\eta}\le C c(E)\) for any finite configuration-independent \(C\) fails on the open ladder, even at fixed positive width. The explicit cancellation is in §4.
3. **PROVED (real shear).** In the real tilted quotient path of `q-rate`, a free shear in a block of \(k_s\) columns has a full quotient matrix whose derivative in the balanced shear coordinate has norm \(\exp(S_m-S_i-S_{i+k_s})\). A simultaneous norm cap \(L\) and derivative lower bound \(e^{2H-B}\) costs at most \(2^{b_g}B_{s,2}R_sD_c^{k_s}L e^{B-2H}\) in probability at a specified block. This holds for every \(m\ge k_s\), starting flag and energy in the rate band. The rows outside that quotient may expand exponentially. The substitution \(L=1/\eta\) is legitimate for this real event. Controlling the actual positive-width mass by that event is a separate open problem.
4. **PROVED (auxiliary bridge).** At every deterministic energy in the rate band the real critical quotient walk has a scalar variance \(v(E)>0\) per column. A fixed block kernel minorizes the product of a flag probability and a uniform real displacement. There is a spectral gap at every nonzero Fourier frequency, an exact-displacement local limit theorem with a finite error bound, and a Brownian bridge range law upon pinning the terminal log stretch with the triangular window. Equations (7)–(10) give the constants. The physical static marked energies concentrate near a finite set of band maximizers. Their tilt variances agree across each sign pair (§6 step ⟨1⟩7). This pinning does not include physical squared-mark normalization.
5. **PROVED MODULO (energy-cell estimate (13)).** For A, a one-sided comparison of energy-cell projections to the static current law would give \(\log(JT_f)\ge H_-\) for all large \(d\), at every fixed fraction. **PROVED MODULO (energy-cell profile estimate (14)).** A single estimate entirely on real spectral projections gives the ordinary profile and its first-crossing quantiles, with no energy spacing, simplicity of the maximizing energy, or monotonicity of the time trace required by the implication. It allows testing a proposed \(s=2\sqrt{v(E_*)}\) without silently identifying the variances at different maximizing energies. A scalar integral (15a) in two real energies and one port potential tests either hypothesis with deterministic error at most \(1/d\) at the width specified in (15b). Neither estimate is established here. The unconditional physical upper bound remains `q-crossing`.

## 2. Notation

| Dictionary or source | Use in this report |
|---|---|
| \(Q_d,T_f,R=d-1\) | Open transverse strip, right half-strip target, \(S=\sigma T\), \(JT=hS\). Finite-box probabilities carry a box subscript. |
| \(Q_d^{\rm A}(\eta)\) | Resolvent width \(\eta>0\), exponential time density \(2\eta e^{-2\eta u}\) in \(u=\sigma t\). The rate parameter in REPORT21 (43) is twice this width. |
| \(P_{\rm box},N\) | `q-gap` box, \(N=(2d^2+1)W\), plateau summed over observed sites. Expectations divided by this deterministic plateau are annealed. |
| \(\mathcal D,\mathcal V_E,e_E,\lambda(E),\omega,k,k_s,R_s,B_s,b_g,D_{\rm g},D_c,c_{\min},\nu_0\) | `q-rate` (3), (5)–(8), including its normalization of Haar volume \(dg\). Normalize \(\int e_E d\omega=1\). |
| \(S_j\) | Sum of logs of Euclidean quotient stretches through \(j\) columns, starting at zero. \(S\) without index is time. |
| \(F\) | CDF of the range of a standard Brownian bridge, extended by zero on the negative half-line and at zero. |
| \(c_z,w_z,N_z\) | Local to a pair of sites and the disorder off them. \(N_z\) is a \(2\times2\) Gram matrix, not the box size. |

## 3. Orthogonal solutions and longitudinal current

**Statement (PROVED).** Use any finite open strip box and distinct sites \(o,x\) in columns \(0,n\), \(n\ge1\). Order the ports first. Write \(D\) for the matrix on the deleted graph, \(V\) for its real matrix of couplings to the two ports (two columns), and \(q=\widetilde H_{ox}\in\{0,-h\}\). Put
\[
 R_z=(D-zI)^{-1},\quad X_z=\binom{I_2}{-R_z V},\quad N_z=X_z^*X_z=I_2+V^t[(D-E)^2+\eta^2 I]^{-1}V,
 \quad g_z=-q+(V^t R_z V)_{12},\quad c_z=|g_z|/\sqrt{\det N_z}. \tag{2}
\]
All real-energy formulas are off the deleted spectrum. Gaussian integration discards its exceptional marks, as justified below.

⟨1⟩1. **The conserved quantity is an area in solution space.** The two columns of \(X_z\) solve all equations off the ports with unit coordinate boundary values. For any two such solutions \(u,v\) the bilinear boundary current on bond \(i,i+1\) is \(h(u_i^t v_{i+1}-u_{i+1}^t v_i)\), with entire-column vectors in this formula. Summing \(u^t(\widetilde H-z)v-((\widetilde H-z)u)^t v\) over the left part cancels every internal edge and diagonal. Only the displayed bond remains, up to sign. On port values \(e_1,e_2\) the residual at the left port gives, up to sign, \(g_z\) by the Schur complement. Thus every separating bond gives the same absolute value. An orthonormal basis of the lifted plane is \(X_zN_z^{-1/2}\). Alternation multiplies each current by the determinant of this change; further unitary basis changes have determinant of modulus one. Its absolute value is precisely \(c_z\), also for complex \(z\) with the **bilinear** current and the **Hermitian** norm. At real energy a normalized marked eigenvector belongs to the plane. Complete it to a real orthonormal pair. The second member has two-column norm at most one. Cauchy–Schwarz for the quarter turn exchanging the two columns proves the claimed upper bound at every cut.

⟨1⟩2. **The lower estimate uses only the reduced resolvent at the mark.** Write \(p=u_j(o),r=u_j(x),a=(p^2+r^2)^{1/2}\). Zero marks have zero weight. Set \(w=(r\delta_o-p\delta_x)/a\), a unit vector orthogonal to \(u_j\). With simple spectrum, \(y=(\widetilde H-E_j)^\dagger w\) satisfies \(y\perp u_j, (\widetilde H-E_j)y=w\) and \(0<\|y\|\le1/\Delta_j\) by its spectral sum. In particular \(y\) belongs to the lifted plane, and the pair \(u_j,y/\|y\|\) is orthonormal. The cut sum just derived gives the exact identity \(c(E_j)=|pr|/(a\|y\|)\). Since \(a\le1\), this proves \(c(E_j)\ge |pr|\Delta_j\). To dispose of exceptional energies condition first on the entire deleted matrix. Each of its finitely many eigenvalues has zero expected root spectral mass after integration in the independent variable \(v_o\), by the one-site spectral averaging of `s-remainder` (c), also after conditioning on \(v_x\). Squared marks are dominated by root spectral mass. Simplicity is as in `q-gap`.

⟨1⟩3. **Finite tests for (1).** On the good set of `q-crossing` (7)–(9) at its explicit \(H_+\), one has \(|pr|\ge e^{-H_+}\) and \(\Delta_j\ge e^{-32H_+}\). Its discarded probability is at most \(D_{\rm bad}/\mathsf F_{\rm poly}\) with REPORT21 (34),(38),(44). For the other side use the retained set of `q-gap` step ⟨2⟩2 at \(H=H_-\). It supplies a separating pair of norm at most \(e^{-2H}\). For clarity an upper bound on this second discard is the sum of the first **four** terms of REPORT21 (34) (up through the distant landings), plus
\[
 2K_0W(d+1)h\pi a_*^2 C_3\Lambda^{d-1}
 \big[(1+2MN)e^{-H/10}+(2d+1)C_3D_W e^{-\epsilon_WH/10}
 +2^{-\lfloor(d-1-k_s)/(k j_H)\rfloor}\big],
\]
divided as a whole by \(\mathsf F_{\rm poly}\). These are respectively the mark and exterior, lift, and small-range discards of that node. Here \(H_-^2=d/(1000 k B_\nu\log\mathsf A_d)\), \(H_+=100H_0+\sqrt{32768(C_2+1)dH_0}\), \(H_0=100\log\mathsf A_d\), and the inputs including \(j_H\) and all their size tests are `q-gap` (1) and `q-crossing` (1),(3),(6)–(9) with the substitutions of their explicit-scale proofs. For error tolerance use the sum of these two error bounds at most the tolerance, subject to those tests. Both go to zero by the cited estimates. The same argument with interior power thresholds from the two nodes gives, for \(0<\alpha<1/2<\gamma\), \(e^{-d^\gamma}<c(E_j)<e^{-d^\alpha}\) except for mass smaller than any fixed inverse power: use intermediate powers strictly between each specified exponent and \(1/2\), and absorb fixed factors. This proves the claimed real law.

## 4. Integrating out both ports

**Statement (PROVED).** The following formulas are conditional on all other sites. Put \(A_z=z+(V^tR_zV)_{11}, B_z=z+(V^t R_zV)_{22}\). Write \(a=\Im A_z, b=\Im B_z, p=\Re g_z, c=\Im g_z\) locally. Then
\[
 ab-c^2=\eta^2\det N_z>0,\qquad ab+p^2=ab-c^2+|g_z|^2. \tag{3}
\]
Let \(t'\) have Cauchy center \(-pc/b\) and width \(\sqrt{(ab-c^2)(ab+p^2)}/b\). With \(U=B_z+g_z^2/(t'-ia)\), define
\[
 w_z=\mathbb E_{t'}[\rho(\Re A_z+t') (\operatorname{Pois}_{\Im U}*\rho)(\Re U)]. \tag{4}
\]
The static definition uses \(a=0\) **inside \(U\)** and Cauchy center \(-g_E(N_E)_{12}/(N_E)_{22}\), width \(c_E\det N_E/(N_E)_{22}\), with \(\operatorname{Pois}_0*\rho=\rho\). At isolated zeros of \(g_E\) set the density to zero.

⟨1⟩1. **Gaussian endpoint integral.** The off-diagonal Green entry is \(g_z/[(v_o-A_z)(v_x-B_z)-g_z^2]\). Equation (3) follows from \(\Im R_z=\eta R_z^*R_z\). At \(v_o=\Re A_z+t'\), eliminate that port; the remaining center is \(U\). Its positive imaginary part times \(t'^2+a^2\) is the quadratic
\[
 b t'^2+2pc t'+ba^2+a(p^2-c^2).
\]
Its discriminant after completing the square gives \(b[(t'+pc/b)^2+(ab-c^2)(ab+p^2)/b^2]\). Integrating the landing Gaussian first gives \(\pi(\operatorname{Pois}_{\Im U}*\rho)(\Re U)/\Im U\). Multiplying by the Abel normalization \(\eta/\pi\) from `q-abel` and integrating the left variable using that quadratic gives exactly \(\pi w_z c_z^2/\sqrt{c_z^2+\eta^2}\), including the zero-coupling case. Both densities inside (4) are bounded by \(M\).

⟨1⟩2. **Real endpoint integral.** Set \(g=g_E\ne0\), \(t'=v_o-A_E\). At right-port value one, the left value is \(g/t'\), and the landing potential must equal \(B_E+g^2/t'\). Integrating the right-site potential cancels its eigenfunction mass in the spectral Jacobian (`q-rate` (a)). The remaining squared root amplitude contributes \(g^2/[(N_E)_{22}t'^2+2g(N_E)_{12}t'+g^2(N_E)_{11}]\). Its integral over flat \(dt'\) is \(\pi c_E\) by completing the square. The two Gaussian factors evaluated inside this Cauchy expectation give the stated \(w_E\). At fixed energy the nonzero-coupling assertion holds almost surely by `q-rate` step ⟨1⟩1. This direct real calculation avoids a height-to-zero limit under an unbounded environment average.

⟨1⟩3. **REFUTED (pointwise absorption comparison).** On a \(2\times2\) open square take opposite corners as ports, \(E=0\), and the two remaining potentials \(1,-1\). They are disconnected after deletion. Thus \(g_z=2h^2z/(1-z^2)\), \(c_E=0\) and \(c_{i\eta}>0\) for every \(\eta>0\). At any such fixed width and prescribed finite \(C\), continuity on a neighborhood with invertible \(D\) gives \(c_{i\eta}> Cc_0\) on a set of positive Gaussian probability. This finite counterexample concerns a proposed deterministic inequality only. At \(W=1\) the unique-path numerator cannot have this cancellation.

⟨1⟩4. **A frozen real comparison can be priced exactly.** Replace only \((w_z,c_z)\) in the formula of step 1 by \((w_E,c_E)\). Its integrated, landing-summed value divided by \(P_{\rm box}\) is exactly \(\mathbb E_{\rm mark}\bigl[(1+(\eta/c(E_j))^2)^{-1/2}\bigr]\). By (1) it is at most the upper-current discard plus \(he^{-2H_-}/\eta\), and at least \((1-\text{lower-current discard})/\sqrt{1+\eta^2e^{66H_+}}\). The true density uses the two positive-width arguments (2) and (4).

## 5. A free shear at a low quotient height

**Statement (PROVED).** Let \(m\) be the number of real interior columns. Use the `q-rate` normalized Markov law obtained by multiplying each step's inverse-stretch weight by \(e_E({\rm out})/[\lambda(E)e_E({\rm in})]\). For \(0\le i\le m-k_s, j=i+k_s\), let \(Y\) denote the induced total two-dimensional quotient matrix, in orthonormal quotient frames. If \(L>0\),
\[
 \Pr\{\|Y\|\le L,\ S_m-S_i-S_j\ge 2H-B\}
 \le 2^{b_g}B_{s,2}R_sD_c^{k_s} L e^{B-2H}. \tag{5}
\]
All heights refer to the same marked input. In particular take a union over at most \(m\) block positions. If desired, impose \(|S_m|,\max S_l\le b_0\) and a cap \(v_0\ge1\) on every one-step norm and inverse norm. For range \(\ge H\), a \(k_s\)-block enclosing the minimum has \(S_i,S_j\le b_0-H+k_s\log v_0\); use \(B=3b_0+2k_s\log v_0\).

⟨1⟩1. **Construct the shear in the correct fiber.** At entrance flag \((\mathsf F,e)\), use the orthogonal complex splitting with last real two-plane \((\mathsf F+\mathbb J\mathsf F)^\perp\). On that plane the right transvection \(U_t\) fixes \(e\) and sends the oriented perpendicular \(e_\perp\) to \(e_\perp+t e\). It is the identity on the symplectic complement and hence symplectic on the full space. The transvection is independent of the simultaneous sign choice for these vectors. Replacing the block \(g\) by \(gU_t\) preserves the outgoing flag, the block displacement and the suffix law. This is a variation in a product of columns with a group density; a single Gaussian diagonal need not furnish this transvection. In fact for a one-column change at row \(a\), the difference in the full output state is proportional to the row component of its input column. A fixed solution nonzero on that component changes under every nonzero such perturbation.

⟨1⟩2. **Derivative and diameter.** Write \(Y(t)=Y_R g^{[\mathsf F]} U_t^{[\mathsf F]}Y_L\). Its derivative is the outer product \((Y_R g^{[\mathsf F]}e)(e_\perp^tY_L)\). The first factor has norm \(e^{S_m-S_i}\); in the initial orthonormal frame aligned to its marked vector, the second factor has first coordinate zero and second of modulus \(e^{-S_i}\), by the two-dimensional determinant. Thus its norm is \(e^{S_m-2S_i}\). This is the **right** shear at the incoming end. In the balanced coordinate, the affine quotient perturbation is \(g^{[\mathsf F]}+t e' e_\perp^t\), where \(e'=g^{[\mathsf F]}e/\|g^{[\mathsf F]}e\|\). Its total derivative norm is exactly \(e^{S_m-S_i-S_j}\). The group integral below uses the right coordinate so its change of measure is explicit.

⟨1⟩3. **Pay the change of coordinate before integration.** Set \(D_f=\|(1+\|g\|)^{b_g}f_k\|_p^l\) from `q-rate` (6) and
\[
 B_{s,2}=D_f\int\|g\|^2(1+\|g\|)^{-b_g}\,dg.
\]
This is finite by the ball-volume estimate in the proof of that node: Haar volume at radius \(t\ge1\) is bounded by \({4W^2\choose D_{\rm g}}^{3/2}2^{4W^2+D_{\rm g}}t^{2D_{\rm g}}\), whereas \(b_g=2D_{\rm g}+6\). The \(k_s\)-word has Haar density at most \(D_f(1+\|g\|)^{-b_g}\) by the convolution proof of (7) there. For each fixed prefix, substitute \(gU_t\) for the block integration variable, then average \(t\) uniformly on \([-1,1]\). Right invariance of Haar holds by unimodularity. Since \(\|U_t^{\pm1}\|\le2\), the density is at most \(2^{b_g}D_f(1+\|g\|)^{-b_g}\). The inverse stretch is \(e^{S_i-S_j}\) throughout this integration. The suffix has one and the same probability law for all \(t\), so sample it before integrating \(t\). Two successful parameters differ by at most \(2L e^{2S_i-S_m}\) by subtracting the affine matrices. On the height event their uniform probability is therefore at most \(L e^{B-2H}e^{S_i-S_j}\). Multiplying by the inverse stretch costs at most \(L e^{B-2H}\|g\|^2\). The block ground-state factor is at most \(R_sD_c^{k_s}\); integrating the group majorant, suffix and prefix proves (5). This uses a joint Haar integral and never divides by the marginal density of outgoing data.

## 6. The bare scalar quotient at fixed energy

**Statement (PROVED).** Work at \(|E|\le K_0\), with the preceding Markov law. For one block of \(k\) columns, denote its end flag by \(X_1\), log displacement by \(Y_1\), and \(P_z f(x)=\mathbb E_x[e^{zY_1} f(X_1)]\). Here \(z\) is a tilt, not spectral energy. Define
\[
 b=\tfrac13\log2,\quad a=b/2,\quad
 \delta={c_{\min}\nu_0\{\|g\|\le e^{b/2}\}\,e^{-(D_{\rm g}+2)b}\over 2R_s},\quad
 L_1=R_s(D_c\mathbb E V_1^3)^k,\quad r=\delta/(100L_1),\tag{6}
\]
where \(V_1=4+(K_0+\max_i|v_i|)/h\) for one column. The joint kernel dominates \(\delta(e_E d\omega)\otimes {\rm Unif}[-a,a]\). In particular
\[
 \|P_{it}^m\|_\infty\le [1-\delta(1-|\operatorname{sinc}(at)|)]^m.
 \qquad \delta a^2/3\le v_b:=k v(E)\le 2/r^2 . \tag{7}
\]
The subscript on \(v_b\) denotes variance per block. The variance per column is the second derivative at zero of the log of the top eigenvalue of the real tilted column operator. For \(U_m=\sum_{l=1}^m Y_l\), \(\psi(y)=(1-|y|)_+\), stationary flag law \(\varpi\), all \(x,y\) and \(\|f\|_\infty\le1\),
\[
 \sqrt m\,\mathbb E_x[\psi(U_m-y)f(X_m)]
 -{e^{-y^2/(2m v_b)}\over\sqrt{2\pi v_b}}\varpi(f)\longrightarrow 0. \tag{8}
\]
Under weighting by \(\psi(U_m)\) and normalization, the linearly interpolated block path \(U_{\lfloor mt\rfloor}/\sqrt{m v_b}\) converges to a standard Brownian bridge. Its range converges to \(F\).

⟨1⟩1. **Insert a uniform displacement.** For an incoming flag choose a symplectic map \(A_s\) which scales the marked quotient axis by \(e^s\), its perpendicular by \(e^{-s}\), and is identity on the orthogonal complement of this two-plane. The restricted induced Euclidean volume law of \(g'\) on \(\|g'\|\le e^{b/2}\), multiplied on the right by \(A_s\), lies inside \(\mathcal D\) for \(|s|\le b\). Its pushforward density relative to the original unnormalized induced volume is at most \(e^{D_{\rm g}b}\), by the inverse linear map on tangent volumes. Retain the sublaw \(c_{\min}\nu_0\) in `q-rate` (5). It thus contains the restricted pushforward mixed uniformly over \([-b,b]\) with coefficient \(c_{\min}e^{-D_{\rm g}b}\) when the small ball is measured in units of the original probability \(\nu_0\). Its outgoing flag is that of \(g'\); the log stretch is \(s+y'\) with \(|y'|\le b/2\). Conditional on \(g'\) this distribution dominates one half of the uniform law on \([-a,a]\). The inverse-stretch factor is at least \(e^{-2b}\). Left compact invariance of the small ball gives outgoing law \(\omega\). Its volume is positive because an identity neighborhood is included. The ground-state factor includes \(e_E({\rm out})/[\lambda^k e_E({\rm in})]\), with denominator at most \(R_s\) by normalization. This proves (6)'s minorization. Splitting it off leaves a positive kernel of mass \(1-\delta\); the uniform component has Fourier factor \(\operatorname{sinc}(at)\), proving (7)'s norm estimate. This proves existence of a joint absolutely continuous **component**; (8) needs no assertion about densities at a single point.

⟨1⟩2. **Analytic pressure and explicit contour bounds.** The flag kernel \(P_0\) sends differences of probability laws to differences smaller by \(1-\delta\) in total variation, by the split. Iteration is Cauchy, gives a unique invariant probability and \(\|P_0^m-\Pi\|\le2(1-\delta)^m\), \(\Pi f=\varpi(f)1\). The inverse stretch and its reciprocal are bounded by the product of the column norm bounds; in the Markov law \(\mathbb E e^{2|Y_1|}\le L_1\). Hence \(P_z\) is analytic near \(|z|\le r\) by the exponential series, and \(\|P_z-P_0\|\le L_1|z|\) for \(|z|\le1\). On \(|w-1|=\delta/4\) and \(|w|=1-\delta/2=:q_1\), the expansion \(\Pi/(w-1)+\sum_{m\ge0}(P_0^m-\Pi)w^{-m-1}\) has norm \(\le 7/\delta\). Neumann inversion gives norm \(\le8/\delta\) on both contours at \(|z|\le r\). The same estimates in the exterior of their disks (where the series converges) exclude residual spectrum there. Integrating the resolvent and its difference on the small circle gives a rank-one projection \(\Pi_z\), \(\|\Pi_z-\Pi\|\le14L_1|z|/\delta<1\) (rank is preserved by two projections at distance less than one). Write \(e^{\chi(z)}\) for its eigenvalue, with \(\chi(0)=0\), and integrate \(w^m(w-P_z)^{-1}\) on the other circle. Thus
\[
 \|P_z^m-e^{m\chi(z)}\Pi_z\|\le(8/\delta)q_1^m,\qquad |\chi(z)|\le1\quad(|z|\le r). \tag{9}
\]
The scalar for small real tilt is the positive leading eigenvalue relative to the untilted block: the eigenvector \(\Pi_z1\) is strictly positive and the remaining spectral radius is smaller. The \(k\)-step operator is the \(k\)-th power of the similarly ground-state-conjugated tilted column operator; that operator commutes with the rank-one projector and acts on it by the positive \(k\)-th root (positive eigenvector). This identifies the per-column curvature. To see the absence of drift, the Haar-start, unnormalized critical exponential moment of the column product is even in the tilt by `q-rate` (a). For real small tilt its \(m\)-block growth rate is \(\lambda^k e^{\chi(z)}\), by (9) paired with the positive bounded ground-state factors (their leading coefficient is positive by continuity at zero). Hence \(\chi\) is even on the real interval and analytic. By Cauchy's formula \(|\chi''(0)|\le2/r^2\). Comparing the modulus of its eigenvalue on the imaginary axis to (7) gives \(\chi''(0)\ge\delta a^2/3\) by expansion at zero. Put \(v_b=\chi''(0)\).

⟨1⟩3. **A finite error for (8).** Write \(v_0=\delta a^2/3,\ t_0=\min(r/2,v_0r^3/8,1)\), \(D(t)=1-\delta(1-|\operatorname{sinc}(at)|)\), \(j(t)=\operatorname{sinc}^2(t/2)\). Fourier inversion uses \(\widehat\psi=j\), \(\int j=2\pi\). A uniform bound on the absolute error is \(\sqrt m/(2\pi)\) times
\[
 \begin{split}
 &\int_{|t|\le t_0}[(14L_1 |t|/\delta +2m |t|^3/r^3+t^2)e^{-m v_0t^2/4}+(8/\delta)q_1^m]dt\\
 &+\int_{|t|>t_0}[j(t)D(t)^m+e^{-m v_0t^2/2}]dt . \tag{10}
 \end{split}
\]
Indeed (9) and the Taylor coefficient bounds give \(|\chi(it)+v_bt^2/2|\le2|t|^3/r^3\), real part \(\le-v_0t^2/4\). Integrating the derivative of the exponential along the line between exponents bounds their difference by the cubic term shown. Use \(|1-j(t)|\le t^2\) near zero and (7) outside. The inverse Fourier transform of the comparison Gaussian is the term in (8). The first integral times \(\sqrt m\) tends to zero by \(t=u/\sqrt m\); on \(|t|\ge t_0\) the continuous absolute sinc has supremum strictly less than one (it tends to zero at infinity). For a finite tolerance, the integral in (10) at most that tolerance after its stated prefactor is a sufficient explicit test.

⟨1⟩4. **Pinning the endpoint yields a scalar bridge.** Partition the block indices into a fixed number of consecutive intervals of lengths \(m_i\) with \(m_i/m\to l_i>0\), \(\sum l_i=1\). The unnormalized characteristic function of their displacements, tested at \(\xi_i/\sqrt{m v_b}\), with terminal weight \(\psi(U_m)\), is the integral against \(j(t)dt/(2\pi)\) of \(\prod_i P_{i(t+\xi_i/\sqrt{mv_b})}^{m_i}1\) in chronological order. In this expression the italic \(i\) in the subscript multiplying parentheses is the imaginary unit. Set \(t=u/\sqrt{mv_b}\). By (9), on bounded \(u\) the integrand tends uniformly to \(\exp[-\sum l_i(u+\xi_i)^2/2]\): the projectors converge to \(\Pi\), and the logs have the quadratic Taylor expansion of step 3. To bound tails use the longest interval, of length at least \(m\) divided by the number of intervals; every other factor is a contraction. For frequencies within one of zero after its shift, use \(D(t)\le\exp(-\delta a^2t^2/7)\) for \(|t|\le1\) by the sine series. Beyond one use \(D(t)\le q<1\) with
\[
 q=1-\delta+\delta\max\{1/2,\max_{1\le |t|\le 2/a}|\operatorname{sinc}(at)|\}.
\]
These bounds are integrable Gaussian tails on the rescaled window and an exponentially small remainder against \(j\). The denominator has the same limit integral with all \(\xi_i=0\). Completing the square gives their ratio \(\exp[-(\sum l_i\xi_i^2-(\sum l_i\xi_i)^2)/2]\), precisely the increment characteristic function of a scalar unit Brownian bridge.

⟨1⟩5. **Tightness under the pin.** For \(p\ge1\), \(\int j(t)D(t)^pdt/(2\pi)\le C_J/\sqrt p\), with \(C_J=\sqrt{7\pi/(\delta a^2)}/(2\pi)+(2e|\log q|)^{-1/2}\) by the two bounds just used. For an interval of \(1\le l\le m/2\) blocks, insert a real tilt \(y=\pm r/(2\sqrt l)\) on this interval in the same Fourier integral. Its contribution in norm is at most \(\|P_y^l\|\le (2+8/\delta)e^{1/2}\), since \(|\chi(y)|\le2y^2/r^2\) by evenness and Cauchy's bound. One of the two remaining intervals has length \(p\ge m/4\). It gives the above integrable estimate while the other has norm at most one. Once (10), with its prefactor, is at most \(1/(2\sqrt{2\pi v_b})\), the normalizing mass is at least \(1/(2\sqrt{2\pi m v_b})\). Consequently under the pin, \(\mathbb E\exp[r|U_{j+l}-U_j|/(2\sqrt l)]\le C_p=8 C_J\sqrt{2\pi v_b}(2+8/\delta)e^{1/2}\). From \(x^4\le24e^x\) the rescaled fourth increment moments at these mesh points are at most \(K(l/m)^2\), \(K=384 C_p/(r^4 v_b^2)\).

For clarity, linear interpolation gives fourth moments \(\le 10^4 K|t-s|^2\) at arbitrary times for \(m\ge4\): split an interval longer than one mesh spacing into its two partial cells and complete cells, dividing the complete portion into at most three portions of length at most \(\lfloor m/2\rfloor\); use \((\sum_{1}^5 |b_i|)^4\le125\sum |b_i|^4\). For a partial cell use linearity and that the fourth power of the fraction is bounded by its square. Summing the squared times costs at most the square of the whole length, including for intervals shorter than one mesh spacing. The probability of any dyadic increment of length \(2^{-j}\) exceeding \(2^{-j/8}\) for \(j\ge J\) is at most \(10^4K\,2^{-J/2}/(1-2^{-1/2})\) by Markov's inequality and the union bound. On the complement, approximation from below by consecutive dyadic grids bounds the modulus at distance \(2^{-J}\) by \(3\sum_{j\ge J}2^{-j/8}\). This gives tightness. Together with step 4 it identifies the continuous limit. Range is Lipschitz with constant two in uniform norm, proving the range claim. This conclusion concerns block endpoints. The physical observable also depends on the lift, joins, port Gaussians and normalization by the norm of the reconstructed solution, as seen in §§3–4. A scalar limiting range for the auxiliary bridge does not determine the law after that weighting.

⟨1⟩6. **A block has a joint upper density; the unrestricted endpoint limit is also local at a point.** Let \(l=k_s/k\). The joint law of flag and displacement over the last \(l\) grouped steps, from any initial flag, has a density against \(d\omega\,dy\) bounded by
\[
 C_{\rm den}=R_sD_c^{k_s}e^{b_g+1}B_s/2.
\]
To verify this, use the Haar upper majorant of §5 step 3. Replace its integration variable by \(K g A_s\) with uniform \(-1\le s\le1\) and Haar compact \(K\), using left and right invariance of group Haar. The new density majorant costs \(e^{b_g}\), the inverse stretch costs at most \(e\|g\|\), and the terminal/source eigenfunction ratio divided by \(\lambda^{k_s}\) costs at most \(R_sD_c^{k_s}\). The new displacement is \(Y(g)+s\), and the terminal flag is uniform independently of \(s\) for fixed \(g\). The density in displacement is at most one half conditional on \(g\). Integration gives the asserted bound. This argument uses a majorant of the whole law.

Here are effective bounds for removing the triangular smoothing from (8). Take \(n=m-l\ge1\), \(b_n=\lfloor\delta n/2\rfloor\ge3\), and split the first \(n\) kernels by (6). The number \(Z\) of uniform choices is binomial since the two pieces have fixed masses at every flag. The bad probability \(\Pr(Z<\delta n/2)\le 2^{\delta n/2}(1-\delta/2)^n\le e^{-\delta n/8}\). On this event the unconditional contribution to the terminal displacement density tested against \(|f|\le1\) is bounded by \(C_{\rm den} e^{-\delta n/8}\) using the reserved last block. On the good event the displacements from successes are independent uniforms even given all chosen flags, labels and residual displacements (the future uses only the flag). Their sum has a density with derivative bounded by
\[
 D_n=\frac1{\pi a^2}\left[\frac7{2b_n}+2q_u^{b_n}
                +\frac{2^{2-b_n}}{b_n-2}\right],\qquad
 q_u=\max_{1\le t\le2}|\operatorname{sinc}(t)|.
\]
Indeed Fourier differentiation costs \((2\pi)^{-1}\int |t|\,|\operatorname{sinc}(at)|^{b_n}dt\); splitting \(|at|\) at one and two, use \(e^{-b_nt^2/7}\) in the rescaled small variable, \(q_u^{b_n}\) in the middle, and the inverse power in the tail. Mixtures with arbitrary remaining displacements and terminal tests preserve this Lipschitz bound in absolute value. Convolution with the triangular probability density changes its value by at most \(D_n\). Thus a version of the exact-displacement density \(p_m(x,y;f)dy=\mathbb E_x[f(X_m){\bf1}_{\{U_m\in dy\}}]\) satisfies
\[
 |p_m(x,y;f)-\mathbb E_x[\psi(U_m-y)f(X_m)]|
 \le D_n+2C_{\rm den}e^{-\delta n/8}
\]
for Lebesgue-a.e. \(y\), uniformly in the initial flag and in the bound on \(f\). Equations (8),(10) consequently hold for this density with an additional error \(\sqrt m(D_n+2 C_{\rm den}e^{-\delta n/8})\to0\). This last assertion is on the *unrestricted* walk and is in essential supremum in displacement. The path limit above was proved with the stated triangular pin.

⟨1⟩7. **Energy selection (PROVED).** There are finitely many maximizing energies in the rate band, in pairs \(E,-E\) except possibly zero. The variance agrees within each pair. The static marks concentrate on their union. Here are an analytic argument and an effective bound that does not assume quadratic energy maxima.

⟨2⟩1. Write \(D_\perp=\operatorname{diag}((-1)^a)_{a=1}^W\), \(C=\operatorname{diag}(D_\perp,-D_\perp)\). Since \(D_\perp A_\perp D_\perp=-A_\perp\), the real transfer satisfies \(\mathsf T_{-E}(-v)=-C\mathsf T_E(v)C^{-1}\). The orthogonal antisymplectic \(C\) transports symplectic orthogonals, their quotient metrics and unoriented flags isometrically; the global minus sign acts trivially on flags and on norms. Gaussian sign symmetry conjugates the entire real tilted family at the two energies. This proves equality of pressures and curvatures.

⟨2⟩2. The real pressure \(\lambda(E)\) is real analytic. In centered controls, shifting energy by complex \(w\) multiplies the \(k\)-block input density by \(\exp[-w\sum v_i-kWw^2/2]\), while the fixed base-energy real matrices and their quotient weights remain unchanged. Normalize using the *unshifted* ground state. With \(V_j=4+(|E|+\max_a |v_{ja}|)/h\), define
\[
 L_E=R_sD_c^k\,\mathbb E\left[\prod_{j=1}^k V_j\,(|\textstyle\sum v_i|+kW)
                      e^{|\sum v_i|+kW/2}\right].
\]
All entries summed here are the \(kW\) independent unit Gaussians. The kernel change in operator norm for \(|w|\le1\) is at most \(L_E|w|\) by integration of its complex derivative. Dominated power series integration gives analyticity. For any chosen energy outside the printed band take the constants (5)–(7) of `q-rate` with the Gaussian majorizing band enlarged to \(\max(K_0,|E|+1)\): the same group certificate works, the upper Gaussian majorant increases, the lower density on its bounded-control certificate decreases by the prescribed Gaussian factor. The lower bound \(1/D_c\) follows from `q-rate` (b) there. Thus for \(|w|\le\min(1,\delta/[100(1+L_E)])\) the contour proof of (9) yields a simple analytic block eigenvalue. For real \(w\) its eigenvector is strictly positive by the projector estimate, so multiplying its positive \(k\)-th root by the unshifted \(\lambda(E)\) recovers \(\lambda(E+w)\) by iteration and bounded comparison with one. This proves analyticity on the real line.

⟨2⟩3. This analytic function is nonconstant. To verify the needed strict inequality without inferring pointwise bounds from an integrated limit, fix \(E=K_0+2\). In the fixed-energy lower-bound proof of `q-rate` ((26) of REPORT21 and its subsequent common Gaussian shift), retain just shifts \(|s|\le1/\sqrt N\). All energies counted are outside the rate band. The proof gives the lower root bound \(\lambda(E)\) for the *high-energy* plateau in the boxes used there: the common-shift factor is \(2e^{-1/2}/\sqrt N\), the volume is polynomial in \(d\), and the rest of (26), its core-length and cap limits are unchanged by this energy restriction. Independently, the finite-box high-energy bound in REPORT21 (34) is \(2dM q_0^d/(1-q_0)+2\exp[-(K_0+d-4h)^2/2]\), by the uniform finite-graph estimates in `q-rate` step ⟨1⟩11 (the compact-band matching argument of REPORT21 §9 step 6). Hence \(\lambda(E)\le q_0<1/(2D_0)\le\Lambda/2\). Nonconstant real analyticity implies isolated zeros of \(\lambda(E)-\Lambda\): at an accumulation point every Taylor coefficient would vanish, and analytic continuation by overlapping intervals would force constancy. Compactness then gives finiteness in \([-K_0,K_0]\).

⟨2⟩4. On a closed subset \(I\subset[-K_0,K_0]\) use the smoothed absolute-mark density bound \(h\pi a_*^2C_3\lambda(E)^{n-1}\) from `q-crossing` for each landing, valid for \(d\ge k_s+2\). Since a squared mark is at most the absolute mark, summing the geometric series gives a normalized mass bound
\[
 \Pr_{\rm mark}(E_j\in I)\le
 \frac{2K_0 W h\pi a_*^2 C_3}{(1-\Lambda)\mathsf F_{\rm poly}}
 (\max_{I}\lambda)^{d-1}.
\]
Off-band mass is bounded by the high-energy allowance of step 3 divided by \(\mathsf F_{\rm poly}\). Outside any open neighborhood of the band maximizers this proves vanishing, with the displayed finite tests, since \(\mathsf F_{\rm poly}/\Lambda^{d-1}\) has at most polynomial reciprocal. This does not select the relative weights of distinct maximizing absolute energies.

## 7. A real-energy test for the physical first crossing

**Statement (PROVED conditional implications).** In the same finite box form the nonnegative energy-cell statistic
\[
 M_d(b)=\frac1{bP_{\rm box}}\int_0^b\mathbb E\sum_{x_1\ge d}\sum_{k\in\mathbb Z}
 |\langle x|{\bf1}_{[u+kb,u+(k+1)b)}(\widetilde H)|o\rangle|^2\,du,\quad b>0. \tag{11}
\]
The random offset in this formula is integrated exactly. Each projection is onto the whole cell and may have any rank. One may compute (11) from eigenpairs without sampling offsets by replacing cell membership of a pair by \((1-|E_j-E_k|/b)_+\).

⟨1⟩1. **Early ordinary time and cells.** Let \(p(u)\) denote the boxed expected target population at dimensionless time \(u\), and put \(S=\sigma T\). The Fourier transform of the triangle gives
\[
 M_d(b)=\frac b{\pi P_{\rm box}}\int_0^\infty \operatorname{sinc}^2(bu/2)p(u)du,
 \qquad \frac{\bar p(S)}{P_{\rm box}}\le\frac\pi{\operatorname{sinc}^2(1/2)}M_d(1/S). \tag{12}
\]
Indeed two energies occupy the same cell for an offset fraction equal to the triangle. Expand the finite spectral sum and use the cosine transform, valid since all coefficients are real. On \(u\in[0,S]\) the kernel at \(b=1/S\) has the stated positive lower bound. This holds for every \(S>0\).

⟨1⟩2. **Target A modulo one upper estimate.** One sufficient purely real estimate is
\[
 \varepsilon_d=\sup_{b\ge h e^{-H_-}}
 [M_d(b)-\Pr_{\rm mark}\{c(E_j)\ge b\}]_+\longrightarrow0. \tag{13}
\]
It compares a squared *sum* of signed marks in a random cell to a single-mark probability. Its RHS probability is bounded by the upper-current discard \(e_d\) of §3 uniformly on these widths once \(H_->0\). Hence (12) proves uniform early suppression through \(S_*=e^{H_-}/h\). More explicitly, `q-confinement` (5) with the cut at \(d^2\) bounds the difference of the ordinary numerators by \(8h S_*\sqrt U e^{-\beta d^2/2}\) and of the plateaux by \(C e^{-\beta d^2/8}\), taking \(d^2\ge W\). A sufficient test for the first crossing lower bound is
\[
 \frac{[\pi/\operatorname{sinc}^2(1/2)](\varepsilon_d+e_d)+8h S_*\sqrt U e^{-\beta d^2/2}/\mathsf F_{\rm poly}}
 {1-C e^{-\beta d^2/8}/\mathsf F_{\rm poly}}<f
\]
with positive denominator. By `q-crossing` (1) the box comparison tends to zero at this horizon. Thus (13) would give \(\log(JT_f)\ge H_-\). It is possible to use the exact positive-width integrals instead: the positive part of the excess of the true integrated Abel density over the frozen one in §4, divided by \(P_{\rm box}\), tending uniformly to zero for \(\eta\ge (h/2)e^{-H_-}\) also suffices, by \(\bar p(S)\le e Q^{\rm A}_{\rm box}(1/(2S))\). Neither excess bound follows from knowledge of the static law alone.

⟨1⟩3. **Target C modulo one energy-resolution estimate.** Fix a proposed \(s>0\). The following single hypothesis involves only real finite-volume spectral projections:
\[
 \epsilon_d(s):=\sup_{b>0}\left|M_d(b)-F\left(\frac{\log(h/b)}{s\sqrt d}\right)\right|\longrightarrow0 . \tag{14}
\]
This is a sufficient estimate with a specified test kernel, geometry, normalization, uniformity, energy scale and candidate distribution. The stronger uniformity covers first crossings tending to scaled time zero. We supply the inversion because positivity or monotonicity of the *ordinary fraction* as a function of time cannot be assumed.

⟨2⟩1. For \(K(t)=1/(1+t^2)\) on \(t\ge0\), \(K(t)=\int_0^\infty yK''(y)(1-t/y)_+dy\) by two integrations by parts. The weight has mass one and total variation at most two, since \(K''=(-2+6y^2)/(1+y^2)^3\) and \(\int_0^\infty y(2+6y^2)/(1+y^2)^3dy=2\). In the gap expansion of the boxed Abel probability at exponential time rate \(b\) the multiplier is \(K(|E_j-E_k|/b)\). Thus its normalized value \(A_d(b)\) equals \(\int_0^\infty yK''(y)M_d(by)dy\). Here \(A_d\) is local to this proof and distinct from \(\mathsf A_d\) of `q-crossing`. With \(L=s\sqrt d\), set
\[
 e_A=2\epsilon_d(s)+\int_0^\infty |yK''(y)|\,\omega_F(|\log y|/L)dy,
 \quad \omega_F(r)=\sup_{|x-x'|\le r}|F(x)-F(x')|.
\]
Then \(|A_d(b)-F(\log(h/b)/L)|\le e_A\) for every \(b>0\). Since \(F\) is uniformly continuous, dominated convergence gives \(e_A\to0\).

⟨2⟩2. For every \(S>0\) define the measure on \([0,1]\) with density \(p(-S\log t)/P_{\rm box}\) for \(0<t<1\). Its moments at orders \(j\ge0\) equal \(A_d((j+1)/S)/(j+1)\). They differ from those of Lebesgue measure times \(F(\log(hS)/L)\) by at most \([e_A+\omega_F(\log(j+1)/L)]/(j+1)\). Its mass is at most \(1+e_A\). The ordinary fraction integrates \(g(t)=t^{-1}{\bf1}_{[e^{-1},1]}(t)\) against this measure. Lebesgue integration of \(g\) gives one.

⟨2⟩3. An explicit uniform approximation test follows. Set \(t_c=e^{-1}\), \(0<\zeta\le t_c/2\), and bound the indicator from above by a linear ramp rising from zero at \(t_c-\zeta\) to one at \(t_c\), from below by one rising from zero at \(t_c\) to one at \(t_c+\zeta\). Extend each ramp constantly outside its rising interval. Multiply both by \(1/\max(t,t_c-\zeta)\), obtaining \(g^-,g^+\) of norm at most \(2e\), Lipschitz constant \(D_\zeta=2e/\zeta+4e^2\) and Lebesgue integral gap at most \(4e\zeta\). Their degree-\(n\) Bernstein polynomials differ uniformly from the ramps times the multiplier by at most \(D_\zeta/(2\sqrt n)\) using the variance of a binomial proportion. The sum of the absolute monomial coefficients is at most \(2e3^n\) by expanding \((1-t)^{n-j}\). Polynomial integration and the moment bound imply
\[
 \sup_{S>0}\big|\bar p(S)/P_{\rm box}-F(\log(hS)/L)\big|
 \le 4e\zeta+(2+e_A)D_\zeta/(2\sqrt n)
       +2e3^n[e_A+\omega_F(\log(n+1)/L)]. \tag{15}
\]
For any prescribed accuracy choose first \(\zeta\), next \(n\), then test the displayed expression. Taking these limits in order proves the uniform ordinary box profile under (14).

⟨1⟩4. **Full strip and quantiles.** For \(0<f<1\) and \(0<l<F^{-1}(f)<u\), apply (15) through \(S_u=e^{Lu}/h\) and use the same cut bounds as in step 2 there. If \(D\) is the RHS of (15), \(a_1=8h S_u\sqrt U e^{-\beta d^2/2}/\mathsf F_{\rm poly}\), \(a_2=C e^{-\beta d^2/8}/\mathsf F_{\rm poly}<1\), then the strip fraction differs from \(F(\log(hS)/L)\) by at most \((D+a_1+a_2)/(1-a_2)\) through that time. A bound below \(\min(f-F(l),F(u)-f)\) precludes all earlier crossings through \(e^{Ll}/h\) and ensures a crossing by \(S_u\). The cut errors vanish at fixed \(u\). Strict increase and continuity of \(F\) (`ch-profile`, its Brownian tube argument) give \(\log(JT_f)/(s\sqrt d)\to F^{-1}(f)\) and the ordinary profile at every fixed positive scaled time. This implication also gives targets A and B at fixed fractions **under (14)**. The value of \(\epsilon_d(s)\) or an effective decay rate for it is unknown; (15) is a conditional finite-distance test.

⟨1⟩5. **An off-port formula for testing (13) or (14), including the diagonal contribution.** Both hypotheses can be written as estimates on scalar resolvents at two *real* energies, without finding nearby eigenvectors. For \(t=v_o\) set
\[
 r(E,t)=g_E/(t-A_E),\qquad v(E,t)= B_E+g_E^2/(t-A_E),\qquad
 k_\epsilon(s)=(2\epsilon)^{-1}{\bf1}_{|s|\le\epsilon}.
\]
For every landing compute
\[
 \int_{\mathbb R^3}\rho(t)\,r(E,t)r(E',t)\,\rho(v(E,t))\,
 k_\epsilon(v(E',t)-v(E,t))\,\psi((E-E')/b)\,dt\,dE\,dE'. \tag{15a}
\]
Take its off-port expectation, sum over landings and divide by \(P_{\rm box}\), calling the result \(M_{d,\epsilon}(b)\). For \(0<\epsilon\le b\),
\[
 |M_d(b)-M_{d,\epsilon}(b)|\le 4N\sqrt{\epsilon/b}/P_{\rm box}. \tag{15b}
\]
Thus taking \(\epsilon=b[\min(1,\mathsf F_{\rm poly})/(4Nd)]^2\) in the two-energy polynomial/resolvent test changes either supremum in (13) or (14) by at most \(1/d\). This is a broadened pair integral with the port centers matched; using just a density of distinct pairs and dropping the diagonal in (11) would change the question.

⟨2⟩1. Fix the deleted environment and the source potential \(t\). At almost every \(E\) the right-site Schur complement after deleting only the landing has center \(v(E,t)\). Between its poles that center has derivative equal to the full squared norm of the solution with landing value one: this follows by differentiating the one-site center \(E+a^t(D'-EI)^{-1}a\) for landing coupling vector \(a\) and the matrix \(D'\) with only the landing deleted. At an eigenvalue the source component in that normalization is \(r(E,t)\). Consequently a signed spectral sum \(\sum_j u_j(o)u_j(x)\) with any bounded energy test, integrated over the landing potential with density \(p(v_x)\), is the energy integral of \(r(E,t)p(v(E,t))\) times the test. This is the monotone change of variable on each pole interval, with the squared norm canceled by the derivative. Eigenvectors vanishing at the landing carry zero weight. For the two copies use landing potentials \(v_x,v'_x\) with joint density \(\rho(v_x)k_\epsilon(v'_x-v_x)\). The two changes on their respective pole intervals prove (15a). Absolute integration is justified by the same substitutions with absolute amplitudes, since \(\sum_j|u_j(o)u_j(x)|\le1\) in each copy.

⟨2⟩2. The triangle in the energy difference averages the product of the two opposite-time amplitudes against the probability density \(b\operatorname{sinc}^2(bu/2)/(2\pi)\) on the real time line. The error on replacing the second Hamiltonian by the first is at most \(\min(2,\epsilon |u|)\), by the unitary Duhamel integral and the bounded amplitudes. Split at \(|u|=1/\sqrt{b\epsilon}\). The inner cost is at most \(\sqrt{\epsilon/b}\); on the complement use the bound \(2\) and the kernel bound \(2/(\pi b u^2)\), giving at most \((8/\pi)\sqrt{\epsilon/b}\). There are at most \(N\) landings. This proves (15b) and the explicit choice. All random variables outside the two ports in (15a) have their original independent Gaussian law. The unresolved comparison is thus a concrete two-energy test of the off-port response. The two independent energy variables must not be assigned independent environments.

## 8. Checks

⟨1⟩1. **Pole-free formula for the check and for a possible direct estimate.** Put \(p_x(z)=-q\det(D-zI)+(V^t\operatorname{adj}(D-zI)V)_{12}\). Then
\[
 c_{E+i\eta}^2=\frac{|p_x(E+i\eta)|^2}{\det[(D-EI)^2+VV^t+\eta^2 I]}. \tag{16}
\]
Indeed multiply \(\det N_z\) by \(|\det(D-zI)|^2\) in (2), and use \(\det(I+AB)=\det(I+BA)\), obtained by eliminating either diagonal block in \(\left(\begin{smallmatrix}I&A\\-B&I\end{smallmatrix}\right)\). This is an alternative scalar polynomial formulation of the same two-column calculation. The denominator increases with width by its positive eigenvalue product. Section 4 shows that the numerator can grow from zero. At positive width one can also minimize a *complex* plane quantity at each cut. With \(L_i\) the restriction of \(X_zN_z^{-1/2}\) to the two columns at cut \(i\), its two singular values are at most one. Choose a right singular orthonormal basis; the alternating current in that basis has modulus at most \(h s_1(L_i)s_2(L_i)\). Thus on \(\min_i s_2(L_i)\le e^{-H}\) the exact conditional density is at most \(\pi M^2 h^2 e^{-2H}/\eta\). This holds for every complex-width sample. Relating this event to the real marked range at the exponentially small plateau normalization is open. Formula (16) also removes the large common factor of nearly singular deleted resolvents from an algebraic evaluation of the ratio.

⟨1⟩2. **Exact finite checks.** From the project root run

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py
```

The script uses rational complex arithmetic for a \(2\times5\) and a \(3\times4\) open patch, opposite corner ports, \(h=2/5, E=-4/9,\eta=2/7\). It checks each bond current against the two-port off-diagonal self-energy, the full port inverse against direct inversion, the imaginary-part Gram identity, and (16). It checks the completed square in (4) symbolically. For quotient stretches \(1/3,1/5,7\) with nonzero upper off-diagonal entries it reproduces the right-coordinate derivative \(21/5\) and the balanced-coordinate derivative \(21\). It integrates the triangular representation of \((1+t^2)^{-1}\) and the absolute-weight majorant in §7 exactly. These are identity checks only. There are no sampled asymptotics. As a normalization check the auxiliary variance from (7) divided by \(k\) is the per-column variance, so a postulated threshold at twice the quotient range would use \(2\sqrt{v(E)}\), with no additional \(\sqrt k\).

## 9. What failed and what is there instead

**A.** A marked solution fixes a line in a two-dimensional quotient. A block perturbation preserves the line and supplies the real shear (5). To apply the argument of `ch-shear` one would also need an *upper* bound on the real product on the part contributing to the positive-width density with the same marked input and with the correct probability weight. In the chain that bound uses four real interval continuants, each controlled by its absorptive counterpart. At width two the full-product claim is excluded by `q-ladder`; the quotient version of the required comparison is unproved. Equations (2)–(4) retain the passive modes explicitly and yield a positive formula even when several levels contribute. Equation (1) controls the frozen version only. The interval projection in (11) keeps the signs inside the square and thus includes all levels in the unresolved spectral subspace; (13) is where their joint information would enter. The four-dimensional example of `q-reduction` excludes an argument from a single split eigenfunction alone.

**B and C.** The Fourier gap and the smoothed local limit theorem of §6 answer a question about the *unrestricted* quotient transfer. `q-crossing` has only a polynomial floor for the squared observable at the exact base. For example its real tail bound has a factor \(\exp[-H^2/(128(C_2+1)d)]\). At \(H=C\sqrt d\) this is a fixed constant and cannot absorb a positive power of \(d\); at \(H\) of order \(\sqrt{d\log d}\) it can. An endpoint limit for the bare probability alone leaves this normalization problem. On the chain `ch-local` and `ch-plateau` control boundary weights and soft killing on the *same* local scale as the physical denominator; `ch-shear` prices absorption on the same path. In the strip the physical lift depends on passive planes from both sides at every cut. Their transversality and the two-port factors can reweight the range. Furthermore `q-rate` selects a maximum over energies; its simplicity is simplicity in flag space at a given energy. The maximizing energies have not been proved to select a common variance. A mixture of fixed-energy scales is another possibility even with only one critical scalar stretch. The dimension of a possible *physical* limiting bridge and the proposed time scale coefficient therefore remain undecided.

**D (width).** The current, relative-gap and Schur identities of §§3–4 have the same constants at every width, including the factor \(h\) in the bond estimate. For the auxiliary variance an explicit interval is \([\delta a^2/(3k),2/(kr^2)]\) at the width and band in question. The cut-discard exponent is \(1/[16W^2(W+1)]\); the group integrals and regularizing lengths depend on \(D_{\rm g}=W(2W+1)\). There is a diagonal growing-width version of the static probability (1): at distance \(d\) take the largest \(j\le d\) such that at every width through \(j\), for every launch row, §3's size tests hold and its explicit combined discard is at most \(1/j\) (zero for the empty set). For each fixed \(j\) finitely many convergent tests eventually pass, so the schedule diverges. The thresholds \(H_\pm\) on this schedule are those of each width. For the physical observable `q-crossing` (d) already has an effective diagonal late schedule for \(\log(\sigma T)\ge d^\gamma,\gamma>1/2\). No growth rate for the width, or two-sided physical \(\sqrt d\) law even at fixed \(W=2\), follows here.

## 10. What to do next

1. **CONJECTURE (subjective 65%).** At each fixed width the true early Abel fraction tends to zero through the scale \(\log(JT)=H_-\). Since the frozen fraction tends to zero there, the positive excess comparison in §7 step ⟨1⟩2 suffices. A specific place to seek a gain is the averaged numerator \(|p_x(E+i\eta)|\) in (16), weighted by its Gram denominator and the endpoint Gaussians. The gain must survive summation over landings and division by \(\mathsf F_{\rm poly}\).
2. **CONJECTURE (subjective 50%).** For fixed \(W,h\), physical late crossings obey an upper bound \(C_{W,h,f}\sqrt d\) on the log scale. Matching soft-boundary estimates for both lifted port weights would address the polynomial loss explicitly. The exact-endpoint and soft-killed statements for the chain in REPORT27 are stronger than (8) for the corresponding physical problem.
3. **CONJECTURE (subjective 35%).** At fixed width and disorder, (14) holds at a single scale \(s=2\sqrt{v(E_*)}\) selected by the marked energies. Establishing concentration at one variance, or calculating the weights of several maximizing energies, is part of this conjecture. The proven auxiliary bridge is consistent with the scalar law but does not choose between it and a reweighted or mixed physical law.

**Sources and scope.** The cited strip inputs are the accepted `q-*` nodes arising from REPORT21 and REVIEW21. The chain comparisons use `ch-leads`, `ch-local`, `ch-plateau`, `ch-shear`, `ch-crossing` and `ch-profile` from REPORT27 with REVIEW27 and REVIEW27b. No product-of-random-symplectic-matrices theorem is invoked beyond the existing project inputs to `q-rate`; the literature role of Macera–Sodin is the one stated in `in-strip`. No external paper supplies a local limit or a bridge result used here. New statements have not been independently refereed.
