# The Gaussian chain at fixed disorder: corrections, ordinary windows, and onset

## 1. Summary

1. **PROVED.** At every fixed \(h>0\) the critical angular pressure is even in the height tilt at every real \(|E|\le1\). Its third cumulant per step vanishes. The free Fourier kernel has an explicit linear term from its endpoint angles. In the compact angular coordinate the positive upper Riccati boundary solution of cf-boundary has an affine asymptote with scalar intercept (3) after subtraction of the angular corrector. The error in (3) is uniform and bounded by \(100(1+\|g_E\|_{C^{1/8}}/\inf g_E)q^{1/16}\) for \(0<q\le1/4\), where \(q\) here is a height coordinate.
2. **PROVED.** At fixed \(h>0\) the real lead tests are analytic in energy on an explicit disk. The energy dependence of the lead tests and the geometric excess of the landing over \(d\) make \(o(d^{-1/2})\) contributions in the static marked range calculation. The Gaussian factor in the width comparison has the exact signed logarithmic area (7) for a fixed center and width multiplier. The signed band reduction (7b) has an explicit \(d^{-3}\) error.
3. **CONJECTURE.** I give 65% odds that \(A_d(\xi)=F(\xi+c_h/\sqrt d)+o(d^{-1/2})\) on compact positive \(\xi\)-intervals. The upper intercept determines a normalized one-boundary problem. The lower Riccati boundary and the physical two-boundary matrix coefficient at relative precision \(o(d^{-1/2})\) remain open.
4. **PROVED.** On the full Gaussian line, fix \(0<p<P<\infty\) and \(h>0\). For all \(d\ge D_*(h,p,P)\) of (14),
   \[
   \sup_{\xi\in[p,P]}\left| f_d(e^{\xi s_h\sqrt d}/J)-F(\xi)\right|
   \le 30(d-1)^{-1/20000}.
   \]
   The proof uses the gap of a shallow marked eigenstate and compares the positive time averages of the complementary amplitude. Hypothesis (O) concerns the instantaneous probability and remains open.
5. **PROVED.** The plateau, Abel and shear-bracket statements cr-abel (a)–(c) hold with \(D_*\) in (14). Shifting the clipping of the corrector removes a double exponential from the boundary truncation constant, and a common slack inequality permits replacing \(10^{12}\) by \(10^{10}\). At the benchmark and \([p,P]=[0.8,1.3]\), the triple base-ten logarithm of the revised onset is about \(25.31\), compared with a lower bound of about \(2.15728\times10^{23}\) for the original one (floating-point evaluations of explicit bounds).
6. **NUMERICS.** The archived benchmark grids give distinct effective shifts at the two requested ordinates even at \(d=1000\). Section 4 compares the shifts and the in-sample fit in physical log-time units (deterministic floating point without certification).

These proofs are for review by a referee of a different model. The project record retains its current statuses pending that review.

## 2. Notation

The model is the full-line nearest-neighbour chain. Energies and resolvent widths are in \(\sigma\)-units. Time \(T\) is physical and \(S=\sigma T\). I use \(M,\rho,h,\mathsf b,v_h,s_h,F,Q_d,Q_d^{\rm A},f_d\) from the dictionary and the ch nodes, with \(F=0\) on nonpositive arguments. Put \(A_d(\xi)=Q_d^{\rm A}((h/2)e^{-\xi s_h\sqrt d})/Q_d(\infty)\).

| Local symbol | Definition |
|---|---|
| \(n,m\) | Landing and number of interior angular steps, \(m=n-1\). |
| \(K_E(t),\mathcal S_E(t)\) | Twist of \(K_E,\mathcal S_E\) by \(e^{t\mathsf u}\), with \(\mathsf u=\log\mathsf L\) as in ch-local. |
| \(q(z),Y\) in §3.1 | \(q(z)=\Im z/(1+|z|^2)\), \(Y=\tfrac12\log q(z)\). Elsewhere \(q=\sqrt{\mathsf b_\sharp}\) is the lead parameter. |
| \(\pi_E\) | Stationary angular probability, the angular factor of \(\Upsilon_E\). |
| \(B\) in §3.2 | Box radius \(d^2\). \(\mathsf B\) is the constant in v-bridge. |
| \(L_d,\mathcal L,\mathbb H\) | \((d-1)^{1/10000},m^{1/10000}\) and the pooled constant of cr-abel (A). Section 3.3 defines its reduced value \(\mathbb H_\sharp\). In §3.2 all uses of \(\mathbb H\) denote \(\mathbb H_\sharp\). |
| \(P_0,P_B,S_B\) | Full-line plateau, boxed plateau, and squared-mark mass of the selected boxed levels. |

## 3. Proofs

### 3.1. The tilt, the upper boundary, and the lead tests

**Statement.** The bulk cubic term is zero. At each real \(|E|\le1\), let \(g=g_E\) and \(k=\mathsf k_E\) be the angular eigenfunction and corrector from ch-local. Write
\[
 I_g(\theta)=\int_{-\pi/2}^{\pi/2}\frac{g(\theta+t)-g(\theta)}{|\sin t|}\,dt . \tag{1}
\]
For \(z=x+ib\) in the upper half-plane, take the axis \(e_{\theta(z)}\) that minimizes \( |z e_1-e_2|^2/(1+|z|^2)\) over real unit vectors \(e=(e_1,e_2)\). For \(q(z)<1/2\) this axis is unique modulo \(\pi\). Use \(g_{\mathbb R}\) and \(\mathcal P g_{\mathbb R}\) of cf-boundary (3), (5). Then
\[
 \frac{\sqrt{1+|z|^2}\,\mathcal P g_{\mathbb R}(z)}{4g(\theta(z))}
 =-Y+\log 2+\frac{I_g(\theta(z))}{4g(\theta(z))}+\epsilon(z). \tag{2}
\]
Here \(|\epsilon(z)|\le100(1+\|g\|_{C^{1/8}}/\inf g)q(z)^{1/16}\) if \(q(z)\le1/4\). The right side, before the error, equals
\[
 -Y+k(\theta(z))+\delta_+(E),\qquad
 \delta_+(E)=\log 2+\frac14\int\frac{I_g(\theta)}{g(\theta)}\,\pi_E(d\theta). \tag{3}
\]
The corrector has \(\pi_E(k)=0\). Formula (3) is a one-boundary intercept, in the coordinate \(Y\).

⟨1⟩1. **Tilt parity and endpoint term.** Let \(C=\mathcal C_{\rm s}\). The change of variable for a deterministic step \(A=\mathsf A(a)\) has angular Jacobian \(\mathsf L^{-2}\) and \(CAC=A^{-1}\). Thus \(K_E(t)^*=C K_E(-t) C\) for real \(t\), and the analogous transpose identity holds after conjugating to the stochastic family in \(L^2(\pi_E)\). Both identities keep the sign flip of the displacement. For \(t\) near zero, cr-abel proof step ⟨1⟩1 gives the analytic branch of the isolated eigenvalue and its projection. The adjoint identity implies equality of the two eigenvalues on the real tilt interval. Analytic continuation gives \(\lambda_E(t)=\lambda_E(-t)\) in that disk. With the radius \(R_{\rm c}\) and the unit log bound in that step, the quadratic remainder is bounded by \(2R_{\rm c}^{-4}|t|^4\) for \(|t|\le R_{\rm c}/2\). In the stationary free process the displacement of any length is symmetric by reversal followed by \(C\).

The derivative of the stochastic right eigenvector at zero, with \(\pi_E\)-mean held equal to one, solves \((I-\mathcal S_E)k=\mathbb E[\mathsf u\mid\theta]\). The derivative of the left eigenvector in the stationary reference law equals \(-Ck\) by the transpose identity and \(\pi_E C=\pi_E\). Thus the first projection derivative has kernel \(k(\theta)-k(C\phi)\), relative to \(\pi_E(d\phi)\). In Fourier inversion at \(t=i\omega/\sqrt m\) this corresponds to \(-[k(\theta)-k(C\phi)]\partial_z g_v(z)/\sqrt m\) in the scaled free density with scaled displacement argument \(z\) and Gaussian density \(g_v\) of variance \(v=(\log\lambda_E)''(0)\). The sign follows from the inversion convention \(e^{-i\omega z}\). This identifies the free first-order terms in the transform. Absorption changes the boundary behavior. A free expansion does not supply the range correction of the killed bridge.

⟨1⟩2. **Angular regularity used in (2).** The eigenfunction in cf-boundary has a continuous version with Hölder seminorm in projective angular distance at most
\[
 10^4 G(1+h+\mu^{-1})^2(1+D_2),\quad
 G=\mathfrak G_{\rm r},\quad \mu=\mu_E,\quad
 D_2=\int h\rho(E+ha)(3+|a|)^2\,da .
\]
In the slope chart \(x\), cf-boundary (3) gives
\[
 \mu g_{\mathbb R}(x)=\int h\rho(E+h(x+s))\frac{g_{\mathbb R}(1/s)}{|s|}\,ds .
\]
The quotient is bounded by \(G\). Differentiation gives \(|g_{\mathbb R}'(x)|\le Gh/\mu\) since \(\int|\rho'|<1\). Consequently the derivative of \(g\) with respect to the angle has modulus at most \(G(1+x^2)+Gh(1+x^2)^{3/2}/\mu\). At the vertical axis take \(g_{\rm vert}=g_{\rm hor}/\mu\), as given by the deterministic angular image there. For \(|r|=|1/x|\le1/4\), write the input as \((r,1)/\sqrt{1+r^2}\). On \(|ar|\le1/2\), the direction of \((ar-1,r)\) has slope at most \(2|r|\), and the inverse stretch differs from one by at most \(8(2+|a|)|r|\), by the reverse triangle inequality. The slope derivative bound gives a variation of the output test bounded there by \(4G(1+h/\mu)|r|\). On the complementary set use \(\mathsf L^{-1}\le2+|a|\) and \(\mathbf1_{\{|ar|>1/2\}}\le2|a||r|\). This proves \(|g-g_{\rm vert}|\le C|r|\) with \(C\le100G(1+h+\mu^{-1})^2(1+D_2)\). For a pair of angular distance \(\Delta\le2^{-32}\), if either first coordinate has modulus less than \(2\Delta^{1/8}\), both have modulus at most \(3\Delta^{1/8}\). The vertical bound applies with \(|r|\le4\Delta^{1/8}\). Otherwise all points on the short arc have first coordinate modulus at least \(\Delta^{1/8}\). Use the slope derivative bound there, giving a difference at most \(4G(1+h/\mu)\Delta^{5/8}\). Distances greater than \(2^{-32}\) cost \(32G\Delta^{1/8}\). This proves the claimed seminorm bound.

⟨1⟩3. **Uniform finite part in the compact angle.** Changing from real slopes to projective angles in cf-boundary (5) writes \(\sqrt{1+|z|^2}\mathcal P g_{\mathbb R}(z)\) as the integral of \(g(\phi)\,d\phi\) divided by \( |ze_1-e_2|/\sqrt{1+|z|^2}\). The real quadratic form in the squared denominator has trace one and determinant \(q^2\). Its eigenvalues \(\lambda_\pm=(1\pm\sqrt{1-4q^2})/2\) give the denominator \(D(t)=\sqrt{\lambda_-\cos^2t+\lambda_+\sin^2t}\) at \(\phi=\theta(z)+t\). On \(q\le1/4\), \(q^2\le\lambda_-\le2q^2\), \(\lambda_+\ge1/2\). In the integral against \(g(\theta+t)-g(\theta)\), split at \(|t|=\sqrt q\). On the inner part \(1/D\le\sqrt2/|\sin t|\) and \(|\sin t|\ge2|t|/\pi\). Integrating the Hölder bound costs at most \(62[g]_{1/8}q^{1/16}\). On the outer part \(|D^2-\sin^2t|\le2q^2\), so \(|1/D-1/|\sin t||\le4q^2/|\sin t|^3\). Integrating against the test difference costs at most \(32Gq\).

For the constant test, first replace \(D^2\) by \(q^2\cos^2t+\sin^2t\). The difference of squared denominators is bounded by \(4q^4+2q^2\sin^2t\) by \(\lambda_-\lambda_+=q^2\). This gives a relative difference of the reciprocal integrals at most \(8q^2\) and an absolute cost at most \(8q^2(8+4|\log q|)\). For the last bound split at \(t=q\) and use the sine lower bound. On \(0\le t\le\sqrt q\), compare the replacement denominator with \(\sqrt{q^2+t^2}\). The squared-denominator error is bounded by \(t^4+q^2t^2\), so the inverse error integrates to at most \(4q\). On \(\sqrt q\le t\le\pi/2\), compare its reciprocal to \(1/\sin t\), at integral cost at most \(4q\). The remaining two integrals are \(\operatorname{arsinh}(q^{-1/2})\) and \(-\log\tan(\sqrt q/2)\). Each differs from \(\log(2/\sqrt q)\) by at most \(q\), by their logarithm formulas and the sine and cosine Taylor bounds. Include the two halves of the angular integral to obtain \(2\log(4/q)\) with error at most \(20q+8q^2(8+4|\log q|)\). This yields (2) and the stated bound after division by \(4g(\theta)\).

⟨1⟩4. **Scalar after subtraction of the corrector.** For \(t>0\) near zero set \(\mathcal B_t f(\theta)=\int |\sin(\phi-\theta)|^{t-1}f(\phi)\,d\phi\), integrating a period. The projective determinant identity is \(|\sin(A\phi-A\theta)|=|\sin(\phi-\theta)|/(\mathsf L_\theta\mathsf L_\phi)\). Combine it with the angular Jacobian \(\mathsf L_\phi^{-2}\) and change \(\phi\) to \(A\phi\). The powers of \(\mathsf L_\phi\) cancel, giving \(\mathcal B_t K_E(-t)=K_E(t)\mathcal B_t\). For the Hölder test \(g\),
\[
 \mathcal B_t g=2g/t+B_0g+o(1),\qquad B_0g=2(\log 2)g+I_g ,
\]
in sup norm. Subtract the constant-angle integrand and dominate the difference by \(u^{1/8}/\sin u\). For the constant finite part replace \(\sin u\) by \(u\) near zero and use \(\int_\varepsilon^{\pi/2}du/\sin u=-\log\tan(\varepsilon/2)\). Further, \(t\mathcal B_t f\to2f\) uniformly for continuous \(f\) by the same approximate identity. The tilt derivative \(K'_E(0)g\) in this paragraph refers to \(t\). It is continuous by dominated Gaussian integration. Comparing finite terms in the intertwining identity gives
\[
 (\mu_E-K_E)B_0g=4K'_E(0)g .
\]
After division by \(4\mu_E g\), this is the corrector equation for \(B_0g/(4g)\). Any two bounded solutions differ by a constant: iterate the stochastic equation and use the six-step angular minorization of v-bridge (b). Taking the stationary mean gives (3). The compact height has bulk increment \(-\mathsf u\) at the real boundary. Indeed the Möbius map sends \(q\) to \(q(1+|z|^2)/(1+|a-z|^2)\), by direct substitution, so \(Y'-Y\to-\log\mathsf L\). This verifies the sign of \(+k\) in (3).

⟨1⟩5. **The real lead test is analytic, with a quantitative radius.** Fix \(h\) and use \(q=\sqrt{\mathsf b_\sharp}<1\), \(\upsilon_h,\mathfrak L,\mathfrak L_{\rm c}\) of ch-leads at cutoff 1. In ch-plateau (2), consider just the expectation before multiplying by \(\mathfrak t/g_E\). Write \(r\in\mathbb R\) for the slope argument and \(Z\ge0\) for \(\sin^2\theta\,e^{2y}\). With length \(N\) let the test be \(B_{N,E}(r,Z)\). Shift the \(N\) lead potentials by \(-E\) at real \(E\). This gives a representation with the lead column at energy zero and with the Gaussian likelihood \(Z_N(E)=\exp(-E\sum_{j=1}^Nv_j-NE^2/2)\). The external Gaussian is \(\rho(E+a_N+hr)\) after the change of variables, so \(B_{N,E}\) extends to an entire function at each \(r,Z\). On \(|E|\le1\) this Gaussian and its derivative in the real shift are bounded by 3. Indeed their moduli are at most \(M e^{1/2} e^{-x^2/2}\) and \(M e^{1/2}(|x|+1)e^{-x^2/2}\), respectively, for \(x\) the real part of the argument.

Couple lengths \(N,N+1\) at energy zero. Both tests then use \(Z_{N+1}(E)\) in the expectation, since its last independent Gaussian factor has mean one, also for complex \(E\). By ch-leads (c),(d), outside an event of probability at most
\[
 2\upsilon_h q^{N/16}
  + h^{1/2}\sqrt{\mathfrak L\mathfrak L_{\rm c}}\ q^{(N-1)/2-N/16},
\]
both column norms are at most \(q^{-N/8}\) and their difference at most \(q^{N/4}\). There the squared norm difference is at most \(2q^{N/8}\) and the self-energy difference is at most \(h q^{N/4}\). Use \(\sup_{Z\ge0}2Z e^{-(1+2\beta)Z}\le2/e\) and the Gaussian derivative bound. Taking the \(L^2\) norm of the test difference before the likelihood costs at most \(C q^{N/32}\), where
\[
 C=100\bigl(1+h+\upsilon_h+q^{-1}h^{1/2}\sqrt{\mathfrak L\mathfrak L_{\rm c}}\bigr).
\]
Since \(\|Z_{N+1}(E)\|_2=\exp((N+1)|E|^2/2)\), on \(|E|\le r_h=\min(1/2,\sqrt{|\log q|}/8)\) the coupled difference of the expected tests satisfies
\[
 \sup_{r,Z}|B_{N+1,E}(r,Z)-B_{N,E}(r,Z)|\le 2Cq^{N/64}.
\]
Thus the tests converge uniformly on this disk and on all real \(r,Z\) to a holomorphic limit in its interior, with sup norm at most \(C'=10+2C/(1-q^{1/64})\). For real energies this is the lead test by ch-leads (e) and dominated convergence. The conclusion includes unequal independent left and right tests by taking a product of the two analytic families. The factor \(1/g_E\) is analytic near zero by the norm and projection estimates in cr-abel proof step ⟨1⟩1 and the positive lower bound on \(g_0\). In particular all these lead tests have a uniform Taylor expansion in the norm obtained by dividing out \(\mathfrak t\).

⟨1⟩6. **Static effects of changing energy in the lead tests and summing the landings.** This assertion concerns the difference made by replacing the analytic endpoint tests by their zero-energy versions, while retaining \(K_E,\mu_E,\Upsilon_E,\mathcal Q_E\) at the integration energy. In the static formula of ch-plateau (4) at \(E=x/\sqrt m\), Taylor expand each test,
\[
 f_{i,E}=f_{i,0}+E f'_{i,0}+O(E^2)\mathfrak t.
\]
Use any disk of radius at most \(\min(r_h/2,R_{\rm c}/4)\) on which \(\inf|g_E|\ge(\inf g_0)/2\). The latter follows from the complex projection bound \(\mathbb H^{10}|E|\) by further restricting the radius to \(\mathbb H^{-12}/4\). Cauchy's formula on this disk bounds the remainder on the half disk by twice the sup norm on the disk times the square of the radius ratio. By ch-local (d), the pairing with one derivative test and the other zero-energy test, after multiplication by \(m^{3/2}\), converges to an \(x\)-independent limit. Both tests are bounded by a multiple of \(\mathfrak t\), so use that node on the positive and negative parts separately. This holds also with a range cut \(a\sqrt m\), by ch-local (e). The limit is multiplied by \(F(a/\sqrt{v_h})\). For depths in a compact positive interval the convergence is uniform in depth: for nonnegative tests use monotonicity and a finite partition on which the continuous limiting function oscillates by at most any prescribed \(\varepsilon>0\). The derivative tests can again be split into their positive and negative parts. The term linear in \(x/\sqrt m\) then integrates to \(o(m^{-1/2})\) in the scaled coefficient. The limiting integrand after multiplication by \(\sqrt m\) is odd, with an \(x\)-independent pairing times \(x e^{-\kappa_h x^2/2}\). For domination use the uniform bilinear bound from ch-local (a),(d) with envelope \((1+|x|+x^2)e^{-c_E x^2}\), and the quadratic saddle from ch-plateau (a). The portion of the compact energy band outside the half disk is exponentially small by the same uniform bounds. The energy region \(|E|>1\) is unchanged by the replacement. It can be dropped at this order by the spatial Gaussian comparison on \(1<|E|\le\mathsf K\) and the exponentially small intermediate- and outer-band estimates in cr-abel proof step ⟨1⟩5. The same argument applies to the change in the static normalized fraction by the quotient rule, since the uncut coefficient has a positive limit. This proves the claimed effect of energy variation in the endpoint tests. It does not evaluate the effect of the boundary conditions themselves on the static range.

Write \(n=d+j\). The scale change from \(m=d+j-1\) to \(d\) in the leading argument of \(F\) is bounded by \(2P(1+j)/d\) for \(j\le d/2\), from the mean value theorem for the square root. The change in the leading prefactor \(d^2/m^2\) is at most \(16(1+j)/d\) there. With the geometric weights \(\mathsf b^j\), their total is \(O(d^{-1})\) with constant bounded by \(32(1+P\sup_{[p/2,2P]}|F'|)/(1-\mathsf b)^2\) in units of the leading site prefactor. The tail \(j>d/2\) is geometric by ch-crossing (b),(c) and the noncompact estimates in cr-abel. This also supplies a majorant to sum the \(o(m^{-1/2})\) difference from the energy argument. This calculation moves the leading term between conventions. It would leave a genuine \(d^{-1/2}\) wall correction in either convention.

⟨1⟩7. **Signed area of the frozen Voigt transition.** In v-marks (3) the numerator is a Voigt density \(V(a,\gamma)\). For fixed real \(a\) and \(C_0>0\) put \(s=\log\eta+2\operatorname{rg}_m\) and freeze \(\gamma=C_0e^s\). Then
\[
 \int_{\mathbb R} \big[V(a,C_0e^s)-\rho(a)\mathbf1_{\{s<0\}}\big]\,ds
 =-\rho(a)\log C_0
 +\frac1\pi\int_0^\infty e^{-u^2/2}\cos(au)(-\gamma_{\rm E}-\log u)\,du . \tag{7}
\]
To prove this, use the Fourier formula \(V(a,\gamma)=\pi^{-1}\int_0^\infty e^{-u^2/2-\gamma u}\cos(au)\,du\). The formula follows by convolution from the Gaussian Fourier integral and the inverse Fourier integral of \(e^{-\gamma |u|}\), evaluated by integrating \(e^{-(\gamma-ia)u}\) on \(u>0\). For any \(k>0\),
\[
 \int_{\mathbb R}[e^{-k e^s}-\mathbf1_{\{s<0\}}]\,ds=-\gamma_{\rm E}-\log k .
\]
Substitute \(w=e^s\), split at 1, and differentiate with respect to \(k\) to obtain the derivative \(-1/k\). At \(k=1\) the constant is \(\Gamma'(1)=-\gamma_{\rm E}\), by the integral of \(e^{-w}\log w\) and integration by parts on either side of 1. Absolute integrability for the Fourier exchange follows because the signed integrand in this last scalar identity has fixed sign on each side of zero. Its absolute integral is at most \(2+|\log k|\): at \(k=1\) the two integrals are at most 1 each, and translating the step adds at most the length \(|\log k|\). Taking \(k=C_0 u\) proves (7). This is a calculation of the signed width contribution from the Gaussian after endpoint integration, under frozen parameters. In the physical expression the real center, the width coefficient, and the denominator in v-marks (3) all vary with the interior path and the width. Freezing them under the band measure at first order would require a joint conditional limit.

⟨1⟩8. **Reduction of the first-order problem to a static term and a signed band integral.** Let \(X_\eta=\log(1/\eta)\), \(H_n^\pm=(X_\eta\pm300\log(n+2))/2\), and let \(C_d^{\rm stat}(z)\) denote the full-line squared-mark CDF for \(2\operatorname{rg}_{n-1}\le s_h\sqrt d\,z\), with all landings included and divided by \(Q_d(\infty)\). Use the same coordinates for the two multipliers \(\mathfrak B_z,\mathfrak B_0\) of ch-shear (2), where its spectral argument \(z\) is \(E+i\eta\). Define the signed quantity
\[
 \begin{split}
 \mathcal I_d(\xi)={}&\frac{\pi h}{Q_d(\infty)}
  \sum_{n=d}^{d+\lfloor L_d\rfloor}\int_{|E|\le\mathcal L/\sqrt m}
   \mu_E^m\,dE\,\mathbb E_{\rm leads}
   \int d\mathfrak m(\theta_0)\,
   \mathbb E_{\mathcal S_E,\theta_0}
   \left[\frac{g_E(\theta_0)}{g_E(\theta_m)}\,
   \mathbf1_{\{H_n^-<\operatorname{rg}_m\le H_n^+\}}
     \left(\mathfrak B_z-\mathfrak B_0\mathbf1_{\{2\operatorname{rg}_m\le X_\eta\}}\right)\right].
 \end{split} \tag{7a}
\]
On each compact set \(0<p\le\xi\le P\), at the onset (14) one has
\[
 \left|A_d(\xi)-C_d^{\rm stat}\!\left(\xi+
             \frac{\log(2/h)}{s_h\sqrt d}\right)-\mathcal I_d(\xi)\right|
       \le d^{-3}. \tag{7b}
\]
To see this, subtract the two exact density integrals ch-shear (2), adding the static range test to its zero-width form. Drop the omitted landings and energies using cr-abel proof step ⟨1⟩5, ⟨2⟩1. With \(\mathbb H=\mathbb H_\sharp\) its central-tail factors are bounded by \(2e^{-L_d/(2\mathbb H)}\le2 L_d^{-200000}\) since \(L_d\ge\mathbb H^{10^6}\). The other tails contain \(4^{-d+3}\) and \(2^{-d}\) times a polynomial. In plateau units their total is below \(d^{-10}\).

For \(\operatorname{rg}_m\le H_n^-\) apply ch-shear (c) with \(\epsilon'=n^{-10}\). The cutoff \(\beta_\bullet(E)\le n^{16}\) removes at most \(2\upsilon_h n^{-4}\) in lead probability, by ch-leads (c). The event that the real and complex squared norms of either lead differ by more than \(n^{-10}\) has probability at most \(n^{-10}\) at (14), by cf-leads (4). In detail \(\eta^{1/16}\le (n+2)^{-100}\) and \((4+2h^2)\eta^{1/8}\le n^{-10}\) follow from \(p s_h\ge\mathbb H^{-2}\), \(n\le2d\), and \(\log(1/\eta)=\xi s_h\sqrt d+\log(2/h)\). In the third term of cf-leads use \(N\le2+2\mathbb H\log(1/\eta)\) and \(x e^{-x/8}\le8/e\) with \(x=\log(1/\eta)>0\). Multiply these exceptional lead probabilities by the conditional open bound \(4\pi hM^2\mathsf D\) in scaled site units from cr-abel proof step ⟨1⟩4, ⟨2⟩2. The exceptional angular or coefficient cost in those units is bounded by \(4\pi hM^2\mathfrak G_{\rm r}C_5 n^{-11}m^{3/2}\). On the good set \(\sqrt\Delta\le[1000(2+h+h^{-1}+\mathsf K)^{10}]^{1/2}(n+2)^{-50}\). The sum of the shallow costs is bounded by \(10^4\mathbb H^{20}n^{-4}\) in scaled site units.

Above \(H_n^+\) there is no static term. The retained Abel contribution has the deep estimate of cr-abel proof step ⟨1⟩4, ⟨2⟩3, with \(\eta^{-1}e^{-2H_n^+}=(n+2)^{-300}\). The two discarded terms have weighted cost at most \(3\pi hM^2\mathfrak G_{\rm r}m^{3/2}n^{-5}\) in the same units by cr-discard (b). The deep and exceptional costs are bounded by \(10^4\mathbb H^{20}n^{-7/2}\). Integrate in \(x=E\sqrt m\) with Gaussian majorant \(\exp(-c_Ex^2)\), sum \(\mathsf b^{n-d}\) and use \(P_0\ge\mathfrak c_h \mathsf b^{d-1} d^{-2}/2\). The combined shallow and deep errors are at most \(10^6\mathbb H^{30}d^{-7/2}\), which together with \(d^{-10}\) is less than \(d^{-3}\) at (14). This gives (7b) at a precision finer than the proposed first-order term. The two missing quantities can now be stated independently: the order-\(d^{-1/2}\) correction of \(C_d^{\rm stat}\) in the physical squared-mark law, and the compact-uniform limit of \(\sqrt d\,\mathcal I_d(\xi)\) with the joint lead and shear factors in (7a).

### 3.2. A power rate for ordinary windows

**Statement.** For \(h>0,\ 0<p<P<\infty\), \(d\ge D_*(h,p,P)\), and \(\xi\in[p,P]\), take \(T=e^{\xi s_h\sqrt d}/J\), \(S=\sigma T\), and \(\eta=1/(2S)\). Write \(\varepsilon=L_d^{-1/2}\). Then \(|f_d(T)-F(\xi)|\le30\varepsilon\).

⟨1⟩1. **The shallow cut in a box carries the mass \(F(\xi)\) within \(2\varepsilon\).** Take the box \([-B,B]\) with \(B=d^2\), \(N=2B+1\). Retain \(d\le n\le d+\lfloor L_d\rfloor\) and \(|E|\le\mathcal L/\sqrt m\). Keep squared marks with
\[
 2\operatorname{rg}_m\le H_n,\qquad
 H_n=\log(2S)-300\log(n+2). \tag{8}
\]
Here \(\operatorname{rg}_m\) is the range of the logarithms of the actual eigenfunction's two-vector radii, also the range in v-marks (b). A common multiplier of the eigenfunction cancels. Impose three further tests: the mark has \(|u(0)u(n)|\ge d^{-20}\), both exterior resolvent operator norms at \(E\) are at most \(d^{20}\), and \(\max_{[-B,B]}|v_i|\le d\). Define \(S_B\) as the total expected squared-mark mass passing these tests.

First evaluate the range cut before these three additional tests. Each boxed endpoint test in the exact identity ch-plateau (4) is calculated with its actual finite lead. The same factorization holds with unequal lead lengths by applying the two expectations separately in that node's proof of (4). Both lengths exceed \(N_{\rm ld}=\lceil \mathcal L^{50}\rceil\): \(n\le d+L_d\le2d\), \(B-n\ge d^2-2d\), and \(m^{50/10000}\le(2d)^{1/200}\). By ch-leads (c),(d), truncate each finite or infinite column to \(N_{\rm ld}\) with the same error \(10\mathbb H^3\mathcal L^{-50}\) for the lead test before multiplication by \(\mathfrak t/g_E\), as in cr-abel proof step ⟨1⟩3, ⟨2⟩1. Use that proof's truncation events for each comparison. The bilinear pairing error after multiplication by \(m^{3/2}\) is at most \(20\mathbb H^7\mathcal L^{-50}\) by ch-local (a), which bounds \(m^{3/2}\langle\mathfrak t,\mathcal Q_E^m\mathfrak t\rangle\le\mathfrak G_{\rm r}^2\mathsf D/2\). The same absolute bound applies with the range insertion by positivity. Multiply by \(4\pi h\mathfrak Z_E\) in ch-plateau (4). Per site the scaled boxed density therefore differs from
\[
 \mathfrak d_*F\!\left(\frac{H_n}{s_h\sqrt m}\right),\qquad
 \mathfrak d_*=4\pi h\mathfrak Z_0c_\infty\mathfrak P_h^2,
\]
by at most \(2\mathcal L^{-5/4}\) in units of \(\mu_E^m m^{-3/2}\). Here cr-abel proof step ⟨1⟩4, ⟨2⟩1 gives the static range estimate and ⟨2⟩2 places the argument in its admissible interval. The shift to \(\xi\) is bounded by (7) of that node and its derivative estimate bounds its effect on the scaled coefficient by \(\mathcal L^{-4}\). Integrate and sum as in cr-abel proof step ⟨1⟩5, ⟨2⟩2, using \(2\mathcal L^{-5/4}\le 2L_d^{-1}\), the weight \(e^{-c_Ex^2}\) and \(\sum_{j\ge0}\mathsf b^j\le(1-\mathsf b_\sharp)^{-1}\). In units of \(\mathsf b^{d-1}d^{-2}\), the result differs from \(\mathfrak c_h F(\xi)\) by at most \(2000\mathbb H^{20}L_d^{-1}\). Dividing by \(P_0\) and using the relative plateau estimate and the slack of §3.3 gives an error at most \(3\varepsilon/2\).

The additional tests cost at most \(P_0d^{-8}\) together. For the small marks, \(\sum |u(0)u(n)|^2\) restricted to \(|u(0)u(n)|<d^{-20}\) is at most \(d^{-20}\sum |u(0)u(n)|\). Use u-transfer (4) for the finite-chain absolute correlator, bounded by \( [D_h+2M\mathsf b^{-2}\sqrt{2r}]\sqrt n\,\mathsf b^n\) with \(D_h=2+2M\mathsf b^{-2}(4h+1)\) and \(r=-\log\mathsf b\), and sum the retained landings. For the exterior poles, at fixed \(E\) the two independent intervals together hit \([E-d^{-20},E+d^{-20}]\) with probability at most \(2MN d^{-20}\), by summing the one-site spectral averaging bounds as in u-rate proof step ⟨1⟩1. Conditional on the leads, the unrestricted marked density is bounded by \(2\pi h M^2\mathsf D\,\mu_E^m m^{-3/2}\) by v-marks (c), v-bridge (f), using ch-crossing (c) for arbitrary \(h\). Integrate this bound over the central energies with the Gaussian majorant \(\mu_E/\mathsf b\le e^{-c_E E^2}\) of ch-crossing (b), then sum \(\mathsf b^{n-d}\). These two costs after division by \(P_0\ge \mathfrak c_h \mathsf b^{d-1}d^{-2}/2\) are respectively bounded by \(100\mathbb H^{10}d^{-17}\) and \(100\mathbb H^{10}d^{-18}\). The Gaussian potential event costs at most \(2N e^{-d^2/2}\) even after including \(v_n\): for a configuration the entire diagonal marked mass is at most one by orthonormality and \(\sum_j |u_j(0)|^2=1\). With \(r=-\log\mathsf b\le\mathbb H\), this gives a relative cost below \(d^{-10}\). Thus
\[
 |S_B/P_0-F(\xi)|\le 2\varepsilon . \tag{9}
\]

⟨1⟩2. **Gap of a retained level.** For a retained level \((E,u)\), set \(z_i=(u_i,u_{i-1})^t\) and \(R_i=\|z_i\|\), \(1\le i\le n\). Use the determinant-one frame with columns \(z_i,\,z_i^\perp/R_i^2\), where \(z_i^\perp\) is the positive quarter turn. In these frames application of the real transfer from \(i\) to \(i+1\) is a unit triangular shear. The off-diagonal entry has absolute value at most \(V/(R_iR_{i+1})\), where \(V=2+(d+1)/h\), by orthogonal projection of the transported second column onto the next first column. Between frame indices \(i\le j\) the shear entries add. In the original Euclidean norm the product is at most
\[
 R_j/R_i+R_i/R_j+R_iR_j\sum_{k=i}^{j-1}V/(R_k R_{k+1})
 \le(2+nV)e^{2\operatorname{rg}_m}. \tag{10}
\]
Both the source and output radii in the shear term are in the numerator. The exponent in (10) is therefore twice the range of the log radii.

Delete site \(n\), and solve the forced equation at energy \(E\) with forcing of norm one and boundary value \(\psi_n=0\) for the left component. Eliminate the left lead with its resolvent. This gives \(\psi_1=(u_1/u_0)\psi_0+\epsilon_1\) with \(|\epsilon_1|\le h^{-1}+d^{20}\). The terms at the interior sites add at most \(n/h\) to the sum of injected absolute errors. Apply (10) to these injections and subtract \((u_i/u_0)\psi_0\) from the segment solution, giving errors bounded by
\[
 H=(2+nV)e^{2\operatorname{rg}_m}\big[(n+1)/h+d^{20}\big]
 \le30(1+h^{-1})^2 d^{22}e^{2\operatorname{rg}_m}.
\]
Since \(u_n\ne0\), \(\psi_n=0\) fixes \(\psi_0\) uniquely and \(|\psi_0/u_0|\le H/|u_n|\le H d^{20}\). Every coordinate of the segment is bounded by \(2Hd^{20}\). The left lead solution has norm at most \(d^{20}(1+hH d^{20})\). On the right of the deleted site the norm is at most \(d^{20}\). The recurrence constructs a solution for each forcing and fixes it uniquely. Summing these norms bounds the deleted resolvent norm by
\[
 J_*=1000(1+h+h^{-1})^4 d^{62} e^{2\operatorname{rg}_m}.
\]
Rank-one interlacing puts an eigenvalue of the deleted matrix between \(E\) and any different eigenvalue of the original box. Hence the gap from \(E\) to every other box eigenvalue is at least \(1/J_*\). This adapts the deleted-site argument of u-late and REPORT16 §6 step 4. Equation (10) gives the exponent needed at the moving width.

⟨1⟩3. **Window decomposition and positivity.** At each landing split the finite spectral amplitude \(U_n(t)=\sum_j u_j(0)u_j(n)e^{-i\sigma E_j t}\) into the sum over retained marks and the complementary amplitude \(V_n(t)\). Keep the same splitting for both clocks with mean time parameter \(T\). For either clock write \(Q^B_{\rm win}\) for its finite arrival average and \(R^B_{\rm win}=\mathbb E\sum_{n\ge d}\operatorname{avg}_{\rm win}|V_n|^2\). A pair of different levels with at least one retained mark satisfies \(|(E_j-E_k)S|^{-1}\le J_*/S\) using (10) for that mark. Sinc and \(1/(1+x^2)\) each have absolute value at most \(1/|x|\) for \(x\ne0\). The diagonal terms involving retained marks give \(S_B\) for both clocks. The sum of the absolute coefficients of the off-diagonal terms is at most \(N\sum_j |u_j(0)u_j(n)|^2\) per configuration and landing, by Cauchy–Schwarz. This yields
\[
 |Q^B_{\rm win}-S_B-R^B_{\rm win}|\le d^{-10}P_B,\qquad
 0\le R^B_{\rm ord}\le eR^B_{\rm A}. \tag{11}
\]
For the first bound, (8) gives \(e^{2\operatorname{rg}_m}/S\le2(n+2)^{-300}\), so \(N\max J_*/S\le 6000(1+h+h^{-1})^4 d^{-236}\le d^{-10}\) at the stated onset. For the second, the ordinary time weight \(T^{-1}\mathbf1_{[0,T]}\) is bounded by \(eT^{-1}e^{-t/T}\), and \(|V_n(t)|^2\) is nonnegative.

⟨1⟩4. **Pass to the line.** By u-rate (e), \(|P_B-P_0|\le C'_h e^{-rB/16}\), and the ordinary window difference is at most \(4hSD_h e^{-rB/2}\). The Abel window difference has the same bound: the pointwise Duhamel estimate in the proof of that node is linear in \(\sigma t\), whose expectation under the Abel clock is \(S\). Each of the two displayed exponential bounds is at most \(P_0d^{-10}\). For explicit arithmetic use \(1/\mathbb H\le r\le\mathbb H\), \(D_h\le \mathbb H^4\), \(C'_h\le\mathbb H^{20}\) from u-rate and \(1-e^{-r/16}\ge1/(32\mathbb H)\). Also \(\log S\le \mathbb H^4\sqrt d\), \(d\ge\mathbb H^{10}\), and \(P_0\ge \mathfrak c_h e^{-r(d-1)}d^{-2}/2\). The normalized expenses are at most \(4\mathbb H^{21}d^2e^{-d^2/(32\mathbb H)}\le d^{-10}\). Thus \(P_B/P_0\le2\). By cr-abel (b) at the onset justified in §3.3, \(|Q_d^{\rm A}(\eta)/P_0-F(\xi)|\le\varepsilon\). Equations (9) and (11) then give \(R^B_{\rm A}/P_0\le3\varepsilon+3d^{-10}\). The ordinary error is bounded on each side by
\[
 2\varepsilon+e(3\varepsilon+3d^{-10})+3d^{-10}\le30\varepsilon . \tag{12}
\]
The absence of a signed spectral-gap measure in (11) is important: positivity is applied after subtracting isolated spectral amplitudes, for which the off-diagonal terms have already been bounded. No bound on \(R^B_{\rm ord}\) by the total omitted *diagonal* mass is used.

### 3.3. Onset and its benchmark magnitude

**Statement.** In the definitions of ch-local replace the hatted truncation constant by
\[
 \widehat{\mathsf C}_{{\rm tr},\sharp}=32\widehat C_p(1+\widehat{\mathsf W}_{\rm c})e^{4\widehat{\mathsf W}_{\rm c}} .
 \tag{13}
\]
Recompute \(C_F,C_A,C_2,C_3,C_4\) in order from that constant in ch-local (3). Use these six values in place of their originals in the pool of cr-abel (A). Denote the resulting pool by \(\mathbb H_\sharp\). Define
\[
 D_*(h,p,P)=2+\left\lceil\mathbb H_\sharp(h,p,P)^{10^{10}}\right\rceil+d_0(h,1/2). \tag{14}
\]
The three estimates (a)–(c) of cr-abel hold with their stated errors and bracket at this smaller sufficient distance. The constant \(\mathfrak c_h\) in the pool is unchanged.

⟨1⟩1. **Shift the clipped corrector before summing its defect.** At real \(|E|\le1\) write \(W=\widehat{\mathsf W}_{\rm c}\), \(C_p'=\widehat C_p\), and \(H_0=(-y-\mathsf k_E(\theta)-W)_+\). The affine function \(H_{\rm lin}=-y-\mathsf k_E(\theta)-W\) is \(\mathcal S_E\)-harmonic by ch-local (a). Put \(D_0=\mathcal Q_E H_0-H_0\). For \(y\le0\),
\[
 D_0=(\mathcal Q_E-\mathcal S_E)H_{\rm lin}
       +\mathcal Q_E(H_{\rm lin})_--(H_{\rm lin})_- .
\]
Use \(1-\varkappa(y)\varkappa(y+u)\le e^{2y}(1+e^{2u})/2\) and \(|H_{\rm lin}(\theta',y+u)|\le |y|+|u|+2W\). The first term is at most \(4C_p'e^{2y}(1+|y|+W)\) in modulus since \(\mathbb E e^{8|u|}\le C_p'\). For the two negative parts use \((H_{\rm lin})_-\le \exp[2(y+2W)]\) and \(\mathbb E e^{2u}\le C_p'\). Divide the sum by \(\mathfrak t(y)\ge e^{y-1/2}\) and use \(e^y|y|\le1/e\). For \(y>0\), \(H_0=0\) while \(H_0(\theta',y+u)\le|u|\), so \(\mathcal Q_E H_0/\mathfrak t\le C_p'e^{-y}\). These bounds give \(|D_0|\le\widehat{\mathsf C}_{{\rm tr},\sharp}\mathfrak t\).

Apply the summable \(\langle\mathfrak t,\mathcal Q_E^j\mathfrak t\rangle\) bound in ch-local (a) to this new defect. Its tail after \(N\ge2\mathsf D\) in the weighted \(L^1\) norm is at most \(\widehat{\mathsf C}_{{\rm tr},\sharp}\mathfrak G_{\rm r}^2\mathsf D/\sqrt N\). The shifted and original series define the same limit. Their partial sums are \(\mathcal Q_E^{N+1}\) applied to the two clipped functions, whose pointwise difference is at most \(W\). For the limit of their difference in \(L^1(\mathfrak t\,d\Upsilon_E)\), use the original survival bound of ch-local (c), giving \(WC_A/\sqrt{N+2}\to0\). This invocation only identifies the limit and requires no uniform rate in the new onset.

For the revised uniform first moment in ch-local (c), the difference between \(H_0\) and \((-y)_+\) is bounded by \(2W\). Apply \(\nu_k\) to this error at cost at most \(2W\sqrt{\pi/2}\) since \(\mathcal Q_E\) is substochastic. The integrated initial \(H_0\) is at most \(\int\mathfrak t(y)|y|dy\), and the telescoping defect costs at most \(\widehat{\mathsf C}_{{\rm tr},\sharp}(10+2\mathsf D+3\mathfrak G_{\rm r}^2\mathsf D)\), by summing \(1/2\) through \(2\mathsf D\), then the upper bound proportional to \(j^{-3/2}\). These terms fit the revised \(C_F\) in ch-local (3). The subsequent survival induction, second moments, maximal estimates and tails in ch-local proof step ⟨1⟩4, ⟨2⟩2–4 use the same formulas with the revised \(C_F\). In the short-arc comparison in cr-abel proof step ⟨1⟩3, ⟨2⟩3, use \(H_0\) instead of \((-y-\mathsf k_E)_+\) for the comparison between lengths. The difference from \((-y)_+\) costs \(2WC_A/\sqrt{N+1}\) at each tested length, and the defect-tail estimate uses (13). At energy zero the same argument compares to the unchanged boundary pairing. This is the only use in cr-abel of the explicit integrability constant for the defect.

⟨1⟩2. **The slack in the proof.** In what follows write \(\mathbb H=\mathbb H_\sharp\). The large exponent in cr-abel (A) enters only through \(\mathcal L\ge \mathbb H^{10^8}\) at every \(m\ge d-1\). REVIEW34 §2.5 makes the role of this assumption explicit. At (14), \(\mathcal L\ge \mathbb H^{10^6}\), so
\[
 100\mathbb H^{1000}\le \mathcal L^{1/100}.
\]
It suffices for the same comparisons, now with the revised constants. The following lists the absorptions for each proof step of cr-abel. Bounds here use \(m=\mathcal L^{10000}\), \(\mathbb H\ge10^8\), and \(\mathcal L\ge\mathbb H^{10^6}\).

| Proof step | Bounds at the revised onset |
|---|---|
| ⟨1⟩1, free kernel | The required block size is \(r\ge\mathbb H^{10000}\). The free local theorem uses that size. In later uses the smallest block is at least \(\mathcal L^{9800}/10\), above that size. The central aperture \(\mathcal L^{-4999}\) is below \(\mathbb H^{-10}/4\). |
| ⟨1⟩2, middle kernel | The mesh error bounds are \(4\,10^{5/8}\mathbb H^{401}\mathcal L^{-925}+10^{3/4}\mathbb H^{300}\mathcal L^{-2350}\). Both together are below \(\mathcal L^{-300}\). The oscillation cost before absorbing constants is \(\mathbb H^{100}\mathcal L^{-120}\), and the combined moved-domain and variance errors are bounded by \(1000\mathbb H^{101}(\mathcal L^{-20}+\mathcal L^{-4999})\) plus the two soft-killing exponentials. With \(w_0=\mathcal L^{-20}\), \(w_0\sqrt m=\mathcal L^{4980}\). Bounding each exponential by \(j!x^{-j}\) at its exponent with \(j=10\) makes that pair cost less than \(\mathcal L^{-100}\), including the prefactor \(2 C_b(m+1)\). |
| ⟨1⟩3, short arcs | \(N_{\rm ld}-2\ge2\mathsf D\), \(k_m\ge N_{\rm ld}\), and \(q^{(N_{\rm ld}-1)/2}\le\exp[-\mathcal L^{50}/(4\mathbb H)]\). The truncations, test change and moment comparison have polynomial prefactors bounded by \(1000\mathbb H^{40}\). The weakest residual power in the first moment comparison is \(\mathcal L^{-25}\) before the division to reach \(\mathcal L^{-20}\). The quotient error in the pairing uses \(10^4\mathbb H^{12}\mathcal L^{-2}\le\mathcal L^{-3/2}/2\). The range displacement costs a constant times \(\log m/\sqrt m\), with \(10\log m\le\mathcal L\), which also bounds the terms from moving the cutoff. |
| ⟨1⟩4, two thresholds | The logarithmic term satisfies \((300\log(n+2)+|\log(2/h)|)/\sqrt m\le \mathcal L^{-4000}\). The upper bound on \(\eta\) follows since \(p s_h\ge\mathbb H^{-2}\) and \(d\ge m/2\) at retained landings. \(\sqrt\Delta\) in the shallow comparison is at most \([1000(2+h+h^{-1}+\mathsf K)^{10}]^{1/2}(n+2)^{-50}\). The deep comparison uses \((n+2)^{-300}\) and at most \(n^{237/2}\cdot832\log n\). The discarded weighted terms decay at least as \(n^{-5}m^{3/2}\). The constants of these terms, including the bounded ratios and multipliers, are below \(1000\mathbb H^{100}\). The remaining shallow error before absorption is proportional to \(\mathcal L^{-40}\), which suffices for the target \(\mathcal L^{-35}\). The band derivative has a fixed polynomial coefficient, multiplied by the logarithmic displacement. |
| ⟨1⟩5, tails and sum | In the compact band the dependence on \(L_d\) in the tails is through \(\mathsf b^{\lfloor L_d\rfloor}\le e^{-(L_d-1)/\mathbb H}\) and \(e^{-c_E L_d^2/2}\le e^{-L_d^2/(2\mathbb H)}\). Use \(e^{-x}\le10!x^{-10}\). The intermediate and outer energies satisfy \(d\ge8h\), \(d/8\ge\log(4/\mathsf b)\), \(C_*^2/(d\mathsf b)\le1/4\), and \(1/\eta\le(2/h)2^d\), by \(d-1\ge\mathbb H^{10^{10}}\) and \(P s_h\le2\mathbb H^2\). The saddle remainder \(2\mathbb H^{40}\mathcal L^4/m\) is below \(\mathcal L^{-9000}\). Division by the physical plateau uses \(4000\mathbb H^{20}/\mathfrak c_h\le L_d^{1/2}\). |

Each polynomial prefactor in the table is bounded by \(\mathcal L^{1/100}\). The remaining negative powers and geometric exponentials give the tolerances of the cited proof steps. The additive \(d_0\) is kept, so every use of its lower plateau bound still applies. The minimum-barrier comparison used in §3.2 consequently holds at the same onset. The reductions from \(\mathcal L\) to \(L_d\) in the boxed and infinite-window sums use \(m\ge d-1\), exactly as in cr-abel.

⟨1⟩3. **A benchmark lower bound for the old sufficient distance.** Already the original hatted corrector truncation constant in ch-local (2), included in \(\mathbb H\), gives
\[
 \log_{10}\log_{10}\log_{10} d_1
 \ \ge\ 21\log_{10}(a_*^{-1}),\qquad
 \log_{10}(a_*^{-1})=20-6\log_{10}(hM)+\frac{3(\mathsf K+200h)^2}{\log 10}
 \quad(hM e^{-(\mathsf K+200h)^2/2}\le1). \tag{15}
\]
Indeed \(\mathsf B\ge 10^6 a_*^{-20}\) by v-bridge (1). The integral in \(\widehat C_p\) of ch-local (2) is at least one, since its integrand majorizes the Gaussian coefficient density at \(E=0\). Also \(\mathfrak G_{\rm r}=\mathsf U/(2a_*)\ge1/(2a_*)\) and \(2\gamma_\flat\le1/2\). Thus \(\widehat{\mathsf W}_{\rm c}=12\mathsf B\widehat C_p\ge12\cdot10^6 a_*^{-21}\), and \(d_1\ge\widehat{\mathsf C}_{\rm tr}\ge \exp(\exp(2\widehat{\mathfrak L}_*))\), with \(2\widehat{\mathfrak L}_*=4+4\widehat{\mathsf W}_{\rm c}\). Three base-ten logarithms bound this from below by \(\log_{10}((2\widehat{\mathfrak L}_*-\log\log 10)/\log 10)\), which is at least the first right side of (15). The minimum in \(a_*\) and the form of \(\rho\) give its scalar evaluation. At \(h=1000/2309\) the cutoff is about \(8.8795514\times10^{10}\), and the right side is about \(2.1572820\times10^{23}\), both deterministic floating point. These are values of the specified lower bound on a sufficient onset. They are independent of \(p,P\) and give no lower bound on the physical distance needed for the law. The original corrector-truncation constant is independent of the final power of \(\mathbb H\) and of numerical root enclosures for \(v_h\).

⟨1⟩4. **Evaluation of the revised sufficient distance.** For \(h=1000/2309\) take \([p,P]=[0.8,1.3]\), containing both benchmark ordinates. I bound \(D_*\) from both sides in terms of \(\mathsf D\):
\[
 \mathsf D\le D_*\le \mathsf D^{10^{13}} . \tag{16}
\]
The lower bound holds since \(\mathsf D\) is in \(\mathbb H_\sharp\). To check the upper bound, the elementary benchmark inequalities \(0.4<h<0.5,\ 0.02<\gamma_\flat<0.04,\ 10^{10}<\mathsf K<10^{12}\), and \(1-q>10^{-5}\) follow from ch-crossing (1), ch-leads (1), and \(1-e^{-x}\ge x/2\) on \(0\le x\le1\). These imply \(a_*^{-1}>10^{10^{20}}\). The shell sum in v-bridge (1) is below \(10^{600}\): split at \(j=4+4(\mathsf K+1)/h<2\cdot10^{13}\), bound the summands in the first part by \(10^8(j+2)^{34}\), and in the second part use the same polynomial times \(e^{-h^2 j^2/32}\). Apply \(e^{-x}\le18!x^{-18}\) to bound the latter sum by \(10^8\,3^{34}18!32^{18}h^{-36}\sum j^{-2}<10^{100}\). In the same way, the integrals of \(\varrho_{\mathsf K}(a)(2+|a|)^j\) for \(j\le 15\) are below \(10^{250}\), splitting at \(|a|=2(\mathsf K+1)/h\) and using the Gaussian integral on the outer part. For \(\mathfrak L_3\) one integrates \(|a|^{-1/2}\) on \([-1,1]\) at cost 4, while on its complement this factor is at most one. These bounds give \(\upsilon_h<10^{1300}\), \(\beta_0<10^{5300}\), and \(\log(V/\mathsf D)<10^{6000}\), directly in ch-crossing (1). In particular \(V\le\mathsf D^2\), \(V_1\le\mathsf D^3\), and the inputs other than \(V,V_1\) in \(d_0(h,1/2)\) are either bounded by \(\mathsf D^2\) or are these two constants multiplied or added a fixed number of times. More explicitly \(\mathcal A_0,\mathcal J_0\le\mathsf D^6\) by their definitions. Each of the seven terms in the maximum in (2) is then below \(\mathsf D^{30}\), hence \(d_0\le\mathsf D^{31}\).

For the potentially small energy comparison constant \(c_E\), there is an explicit bound \(c_E^{-1}\le\mathsf B^{100}\) here. To see the modulus gap, factor \(K_0=XY\) and \(\mathcal B\mathcal R_0=YX\) with \(X=\mathcal I\mathcal R_0\mathcal N,\ Y=\mathcal N\), as in u-transfer. A nonzero eigenvalue of \(YX\) also belongs to \(XY\) by application of \(X\) to its eigenfunction. The coordinate reflection \(\mathcal R_0\) commutes with the self-adjoint \(\mathcal B\), so the modulus of its largest nonleading eigenvalue is \(m_*\mathsf b\) in the notation of ch-crossing. The angular transform of the eigenfunction of \(XY\), divided by \(g_0\), is bounded by the six-step upper density bound and Cauchy–Schwarz. The angular minorization of v-bridge (b), on the stationary-mean-zero subspace, implies \(m_*^{6}\le1-1/\mathsf B\) by iteration. Thus \(1-m_*^2\ge 1/(6\mathsf B)\).

For the other factor in \(c_E\), let \(\varphi>0\) be the unit top eigenfunction of \(\mathcal B\). The function \(X\varphi\) is the top eigenfunction of \(K_0\) in the Lebesgue slope chart. Its norm is between \(\mathsf b\) and one, since \(YX\varphi=\mathsf b\varphi\). Under the unitary slope-to-angle transform its normalized shape is \(g_0\), bounded between \(1/\mathfrak G_{\rm r}\) and \(\mathfrak G_{\rm r}\). It follows that \(X\varphi(x)\ge\mathsf b/[\sqrt{\pi(1+x^2)}\mathfrak G_{\rm r}^2]\) almost everywhere. Convolve with \(\mathcal N\) and divide by \(\mathsf b\). For \(|x|\le1\), restrict the convolution to \([-1,1]\) to obtain the pointwise lower bound \(c_\varphi=2h e^{-4h^2}/(\sqrt2\pi\mathfrak G_{\rm r}^2)\).

Set \(\alpha=h/(2\mathsf K)\), \(\psi(x)=(\sin(\alpha x)/(\alpha x))^2\). Its pairing with \(\varphi\) is at least \(c_\varphi\) since \(\psi\ge1/2\) on \([-1,1]\) and \(\psi\ge0\) everywhere. The Fourier transform of \(\psi\) is supported on \([-2\alpha,2\alpha]\), obtained by convolving the two rectangle Fourier transforms of the sinc. In the unitary convention \(\|\widehat\psi\|_\infty\le2/\alpha\) and \(\|\widehat\psi\|_2^2\le16/\alpha\). For \(\tau=(\alpha c_\varphi)^2/128\), Cauchy–Schwarz and \(\|\widehat\varphi\|_2=1\) bound the contribution of \(|k|\le\tau\) to the pairing by \(2\sqrt{2\tau}/\alpha\le c_\varphi/4\). On the remaining band Cauchy–Schwarz gives
\[
 \int_{|k|\le h/\mathsf K} k^2|\widehat\varphi(k)|^2\,dk
 \ \ge\ \tau^2c_\varphi^2\alpha/64 .
\]
Substitute this and \(1-m_*^2\ge1/(6\mathsf B)\) into ch-crossing's definition of \(c_E\). Using \(\alpha^{-1}\le\mathsf B\) and \(c_\varphi^{-1}\le\mathsf B^3\) shows \(c_E^{-1}\le\mathsf B^{100}\).

For the pool, \(\mathfrak c_h^{\pm1}\le\mathsf D^3\) by ch-crossing (3) and ch-plateau (d). The integrals already estimated, the lower bound on \(\gamma_\flat\), and \(\mathfrak G_{\rm r}\le\mathsf B\) give \(\widehat C_p\le\mathsf B^2,\ W\le\mathsf B^5\), and \(\widehat{\mathsf C}_{{\rm tr},\sharp}\le\mathsf D\) by (13). The formulae in ch-local (3) give \(\mathfrak L_9,C_b,k_1\le\mathsf D\), \(C_F\le\mathsf D^4,\ C_A\le\mathsf D^6,\ C_2\le\mathsf D^7,\ C_3\le\mathsf D^8,\ C_4\le\mathsf D^{36}\). For the Gaussian sum in the pool use \(0.4<v_h<0.5\) from cr-scale and \(\overline a<32\) to bound the summands by \((1+j)^8e^{-j^2/4000}\). Summation via \(e^{-x}\le 6!x^{-6}\) suffices to bound the sum by \(10^{40}\). For the ordinary integrals of \(\mathfrak t,\varkappa\) in ch-local (3), splitting at zero bounds the positive half by the corresponding exponential integrals using \(e^{2y}\ge1+2y\), or \(e^{2y}\ge1+4y\) on \(y\ge1\). Their magnitudes are below 100. All other terms in the finite pool are at most \(\mathsf D^3\) from their definitions. In particular \(\mathbb H_\sharp\le\mathsf D^{100}\), which with the bound on \(d_0\) proves (16).

Write \(A_*=\log_{10}(a_*^{-1})\) as evaluated in (15). In v-bridge (1) the sum inside \(\mathsf B\) is between \(a_*^{-1}\) and \(2a_*^{-1}\) at benchmark, so \(6+20A_*\le\log_{10}\mathsf B\le 13+20A_*\). Since \(\mathsf D=\exp(\mathsf B^{100})\), (16) gives the analytic bounds
\[
 \log_{10}\big(100(6+20A_*)-\log_{10}\log 10\big)
 \ \le\ \log_{10}\log_{10}\log_{10}D_*
 \ \le\ \log_{10}\big(100(13+20A_*)-\log_{10}\log 10+13\big).
\]
Both evaluate to approximately \(25.31272\) (floating point). The largest remaining contribution is \(\mathsf D=\exp(\mathsf B^{100})\) from the soft-killed walk estimates, set by the minorization at the large energy cutoff. The improved sufficient distance is still far from the grid distances.

## 4. Checks and floating-point comparison

The script reproduces the scalar calculation (15), extracts the archived fine fractions from scratch32/tables.txt, and recomputes their inverse shifts. It also integrates (3) with the benchmark angular eigenfunction computed by a positive Gaussian quadrature rule and periodic piecewise linear interpolation. The angular calculation uses \(E=0\), \(e_\theta=(\sin\theta,\cos\theta)\) and the coordinate swap in ch-local. The stationary discretization uses the product \(g(\theta)g(C\theta)\), as in that node. In (1) the numerator is a mesh difference and the singular diagonal term is omitted. All values in this subsection are **deterministic floating point without certification**, including the inverse of \(F\) and the angular quadrature. I used the midpoint of the cr-scale interval for \(s_h\) in these diagnostics.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
      PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 theory/large_t/scratch37/check.py

For \(b\) in physical log-time units put \(F_{\rm shift}=F(\xi+b/(s_h\sqrt d))\). The data and the in-sample fit \(b=3.40441\) of cf-profile compare as follows. The inverse shifts solve \(F_{\rm shift}=A_d^{\rm grid}(\xi)\) at each ordinate.

| \(d\) | \(\xi\) | \(F(\xi)\) | Fine Abel grid | Inverse shift \(b\) | \(F_{\rm shift}\) at \(b=3.40441\) |
|---:|---:|---:|---:|---:|---:|
| 48 | 0.8 | 0.021649 | 0.292859 | 2.584 | 0.428311 |
| 48 | 1.223488 | 0.5 | 0.793000 | 2.194 | 0.888997 |
| 192 | 0.8 | 0.021649 | 0.147449 | 3.155 | 0.163227 |
| 192 | 1.223488 | 0.5 | 0.712104 | 2.928 | 0.740474 |
| 1000 | 0.8 | 0.021649 | 0.065500 | 3.518 | 0.063575 |
| 1000 | 1.223488 | 0.5 | 0.615282 | 3.403 | 0.615335 |

At angular and Gaussian quadrature orders \((4096,384),(8192,512),(8192,1024)\) the computed upper intercepts are \(0.738471,0.738543,0.738523\). Thus the upper wall together with the explicit \(\log 2\) clock factor gives a partial log-time shift near \(2.1702\). Under the matching formula of §6, the \(d=1000\) median inverse shift \(3.4028\) would require a remaining contribution about \(1.233\) in log-time units, or a lower-wall intercept near \(0.616\). The \(0.8\) ordinate at the same distance would require about \(0.674\) for that intercept. These values quantify the residual in the fitted model.

For a closed-form normalization check, a constant test \(g\) gives \(I_g=0\) and the upper-wall intercept is \(\log 2\) in (3). The factor \(4\) in \(\log(4/q)\) includes the angular change of variables, while the slope is \(-Y=-\tfrac12\log q\). In (7) changing the positive width multiplier by \(C_0\) shifts the frozen transition area by exactly \(-\rho(a)\log C_0\), consistent with translating \(s\) by \(\log C_0\). For (10), the exact rational check in the script uses three transfer coefficients and confirms the two endpoint radius ratios and the sum of the frame shears. It is an identity check only.

**PROVED, check on the Gaussian iid bridge.** This calculation uses independent Gaussian increments of variance \(v>0\) conditioned on zero total, solely to check the convention for a Spitzer constant. If \(S_j\) are the partial sums, then
\[
 \mathbb E[\max S_j-\min S_j\mid S_n=0]
   =\sqrt{\pi v n/2}+\sqrt{2v/\pi}\,\zeta(1/2)+O(\sqrt{v/n}). \tag{17}
\]
For a deterministic block of \(k\) increments with total \(s\), sum the last increase of the running maximum over its \(k\) cyclic rotations. If \(s\le0\), every last increase vanishes. If \(s>0\), extend the partial sums to all integer times by \(S_{i+k}=S_i+s\). The past maximum preceding \(i\) is the maximum over the last \(k\) vertices. The last increase over the rotation ending at \(i\) is the increase of this past maximum at \(i\). Summing those increases over one period gives \(s\). The conditional Gaussian block law of the first \(k\) increments given \(S_n=0\) is exchangeable, so its expected last increase is \(\mathbb E[(S_k)_+\mid S_n=0]/k\). Sum over \(k\) and use symmetry to double the mean maximum. The conditional Gaussian variance is \(vk(n-k)/n\), by subtracting \(kS_n/n\) from \(S_k\). Thus the answer is
\[
 \sqrt{2v/\pi}\sum_{k=1}^{n-1}\sqrt{\frac{n-k}{nk}}.
\]
Write \(x^{-1/2}\sqrt{1-x}=x^{-1/2}+r(x)\) on \((0,1]\). The difference \(r\) extends continuously to zero and is nonincreasing from 0 to \(-1\), as seen by writing \(r(x)=-\sqrt{x}/(1+\sqrt{1-x})\). Its Riemann sum differs from \(n\) times its integral by at most 2. For the singular term,
\(\sum_{k=1}^{n-1}k^{-1/2}=2\sqrt n+\zeta(1/2)+e_n\), where \(|e_n|\le 3/\sqrt{n-1}\) for \(n\ge2\). Here \(\zeta(1/2)\) is equivalently the convergent sum of \(j^{-1/2}-2(\sqrt j-\sqrt{j-1})\) over \(j\ge1\). Its tail is bounded by \(\tfrac12\sum_{j\ge n}(j-1)^{-3/2}\), and replacing \(2\sqrt{n-1}\) by \(2\sqrt n\) costs at most \(1/\sqrt{n-1}\). The integral of \(x^{-1/2}\sqrt{1-x}\) is \(\pi/2\) by \(x=\sin^2 t\). These estimates give (17) with remainder at most \(6\sqrt{v/n}\). The check determines the displacement of the expected range. The tilted angular steps of the physical chain depend on their current angle, and the endpoint and killing tests also couple the increments. The rotation proof therefore supplies no Spitzer constant for that physical marked walk.

## 5. What failed and what is there instead

The physical first correction needs information at depth \(H_\pm\) within order one, where the band in cf-band and cr-abel still has two comparison bounds. Reversal eliminates a bulk cubic term and (3) supplies a normalized upper-wall intercept. This leaves an overshoot or boundary correction at the other wall and the effect of upper-boundary matching on the full physical amplitude. Formula (7) treats a single frozen factor, so it cannot substitute for the signed band integral. The numerical fit concerns the full physical fraction and does not determine the missing terms independently. The larger value of the inverse shift toward the lower ordinate at each tested distance is compatible with terms beyond first order.

Ordinary averaging has a separate route. The gap estimate selects shallow levels whose squared mass is known from the cut plateau. Once these levels are removed, the residual time-window integral remains nonnegative and inherits an upper bound from the Abel fraction. This proves an ordinary power rate without reconstructing the instantaneous probability or establishing (O).

Siegmund’s one- and two-barrier ruin corrections use ladder-height moments. Fuh treats overshoots in ruin probabilities for a finite-state Markov walk. I read the abstracts and used neither as a proof input for the continuous-angle, boundary-weighted bridge. [Siegmund (1979), Advances in Applied Probability 11, 701–719](https://doi.org/10.2307/1426855). [Fuh (1997), Advances in Applied Probability 29, 695–712](https://doi.org/10.2307/1428082).

## 6. What to do next

1. In the zero-width Riccati recursion of cf-boundary (1) use the bulk height \(Y_{\rm bulk}=y-\tfrac12\log(1+x^2)\), so that the upper coordinate agrees with \(Y_{\rm bulk}-L/2\) when the imaginary part approaches zero. For the lower reweighted transfer, seek the killed harmonic function with far-field form \(Y_{\rm bulk}-k(\theta)+\delta_-(0)+o(1)\). In matched coordinates the two affine profiles would then add to \(L/2+\delta_-(0)+\delta_+(0)\). I assign 70% odds to establishing the required lower-wall far field and a finite scalar \(\delta_-\) in this formulation.
2. A sufficient matching estimate is that the two-boundary physical coefficient divided by the uncut coefficient equals the Dirichlet corner ratio at interval width \(L/2+\delta_-(0)+\delta_+(0)\), with uniform \(o(m^{-1/2})\) error after the energy integral and the landing sum. This estimate includes the order-one logarithmic-width transition and requires agreement of the physical endpoint factors to relative \(o(m^{-1/2})\). If it holds, the coefficient in the question is \(c_h=[\log2+2\delta_-(0)+2\delta_+(0)]/s_h\), since \(L=\xi s_h\sqrt d+\log2\). A signed local limit for the path near its lowest point, the complex shear, and the lead multipliers is an alternative way of determining the same coefficient or identifying an extra term. I assign 50% odds to the stated precision for the full matched coefficient by the two-boundary method.
3. For a substantially smaller certified onset, track the small-energy constants at \(\mathsf K=1\) and handle large energies by a separate paired norm bound. Improving the cut theorem's error at moderate \(d\) would also tighten the ordinary bound through (11). I assign 75% odds to a further improvement by decoupling the energy cutoffs and 20% to a bound resolving error \(0.05\) at distances of only a few thousand at the benchmark.
