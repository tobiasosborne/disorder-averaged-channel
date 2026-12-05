# The Gaussian chain at every fixed disorder

## 1. Summary

All results below concern the Gaussian nearest-neighbor chain on \(\mathbb Z\) at fixed \(h=J/\sigma>0\). PROVED labels describe this report's arguments pending independent review.

1. **PROVED.** For \(0<f<1\), the first ordinary-window crossing satisfies \(c\sqrt d\le\log(JT_f(d))\le(C+1)\sqrt d\) at every \(d\ge d_0\), with the elementary constants in (1)–(5). This covers \(\sigma/J=2.309\). The Green estimate that removes the disorder restriction is \(\mathbb E|G_{ij}(E+i\eta)|^{1/2}\le Lq^{|i-j|}\) on any fixed compact energy interval, uniformly in volume and \(\eta\ge0\), with \(q<1\) and \(L\) in (1)–(3).
2. **PROVED.** With \(\beta=2Mh\Lambda(0)\), \(Q_d(\infty)\sim\mathfrak c_h\beta^{d-1}d^{-2}\). Equation (6) gives effective bounds from a specified distance. Equation (13) gives the sharp positive coefficient from the zero-energy transfer, its energy curvature, and two independent half-line leads. The series defining the boundary function in this coefficient has an explicit truncation bound.
3. **PROVED.** Under the physical half-line plateau marks, \(E\sqrt{d-1}\) and \(D_{n-1}/\sqrt{v_h(d-1)}\) converge jointly to independent variables, respectively \(N(0,1/\kappa_h)\) and the standard Brownian-bridge range. Equation (7) gives \(\kappa_h\). The tilt variance \(v_h=(\log\Lambda)''(0)>0\) is the distinct curvature from REVIEW20. Equations (8)–(12) give the transfer representation and the local limit theorem with its boundary factors. Section 6 proves that adding a lower barrier multiplies the coefficient by the bridge-range CDF.
4. **PROVED.** At \(JT=\exp(\xi s_h\sqrt d)\), \(s_h=2\sqrt{v_h}\), every fixed \(\xi>0\) gives \(\bar Q_d(T)/Q_d(\infty)\to F(\xi)\), with \(F\) the standard Brownian-bridge range CDF. The Abel limit holds at every fixed width multiplier \(u>0\) in REPORT20 (17). In particular \(\log(JT_f(d))/(s_h\sqrt d)\to F^{-1}(f)\). The positive-width proof controls the full interior transfer by varying a three-step shear while retaining its action on the marked solution.

## 2. Notation and inputs

| Dictionary quantity | Use here |
|---|---|
| Geometry and time | Integer line, right half-line of sites \(n\ge d\), \(S=\sigma T\), \(hS=JT\). The Abel mean in dimensionless time has rate \(2\eta\). |
| Chain base \(\mathsf b\) | Written \(\beta\) as in the brief. \(b\) below is a larger elementary bound. \(\lambda_E\) is the spectral radius of the angular transfer at energy \(E\). |
| Radial coordinates | \(m=n-1\), \(R_i=\|(p_i,p_{i-1})\|\), \(S_j=\log(R_{j+1}/R_1)\), \(0\le j\le m\), and \(D_m=\max S_j-\min S_j\). The subscript distinguishes \(S_j\) from time. |
| Exterior | \(a_l,a_r\) are the endpoint self-energies. Write \(w_l,w_r\) for the *squared norms* denoted \(\beta_l,\beta_r\) in REPORT20. Thus \(w=h^2\|G_{\rm ext}\delta_{\rm near}\|^2\). |
| Angular variables | \(e_\theta=(\sin\theta,\cos\theta)\), \(d\mu=d\theta/\pi\) modulo \(\pi\), \(C_s\theta\) interchanges the coordinates projectively. \(y\) below is a translated log radius, integrated over Lebesgue measure. |

We use the checked scope of REPORT20 as given in REVIEW20, in particular its joint-law repair §2 step 7. The graph inputs are `u-transfer` (factorization and base), `u-rate` (box-to-line plateau), `s-remainder` (single-site averaging and root spectral tail), `g-marked` (Abel normalization), and `g-clt` (tilted curvature). The earlier bounds `u-crossing` give the comparison in the brief. No external localization or conditioned-walk theorem is used.

## 3. Uniform control of the leads

**Statement.** For any \(h>0\), set \(k_* = \pi/128\) and
\[
 b=1-\frac{1-e^{-k_*^2/(2h^2)}}{16},\qquad q=\sqrt b . \tag{1}
\]
For \(K\ge1\) let \(U=U(h,K)\) be the convergent shell sum
\[
 1+100(1+h)^6\sum_{j\ge1}(2j+2)^6(j+2)^{28}
 e^{-((h(j-1)-K)_+)^2/2}. \tag{2}
\]
Put \(s=1/2, c_s=2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi\) and
\[
 L=q^{-14}\{2h^{-1/2}U^2+c_s(1+h^{1/2}c_s)^{14}\},\quad
 L_c=L(1+2q/(1-q)),\quad u_h=h^{1/2}L_c . \tag{3}
\]
For every finite interval and every pair in it, \(\mathbb E|G_{ij}(E+i\eta)|^{1/2}\le Lq^{|i-j|}\) on \(|E|\le K\). Also \(\mathbb E\|G\delta_j\|^{1/2}\le L_c\), and \(\mathbb E w^{1/4}\le u_h\). The estimates include finite real resolvents at deterministic energies.

⟨1⟩1. **A quantitative gap.** Use the slope-space Gaussian convolution \(N\) and inversion \(I\) of `u-transfer` (a). Its positive unit eigenvector \(v\) at the norm of \(NIN\) gives \(\beta=\langle Nv,INv\rangle\le\|Nv\|^2\). If \(P=1_{|x|\le1}\), inversion swaps \(P\) and \(1-P\), so \(\beta\le2\|PNv\|\). The unitary Fourier transform gives \(\|P1_{|k|\le k_*}(D)\|_{\rm HS}=\sqrt{2k_*/\pi}=1/8\), by integrating the squared modulus of the space–frequency kernel \(1/\sqrt{2\pi}\). The squared multiplier of \(N\) is \(e^{-k^2/(2h^2)}\). Thus the high-frequency norm of \(v\) is at most \(\sqrt{(1-\beta)/(1-e^{-k_*^2/(2h^2)})}\). Adding the low and high pieces bounds \(\|PNv\|\) by \(1/8\) plus this square root. If \(\beta\ge3/4\) the square root is at least \(1/4\). Otherwise \(\beta<3/4<b\). This proves \(\beta\le b<1\). By `u-transfer` (d),(f), the real angular inverse-stretch kernel \(K_E\) has \(\|K_E^j\|_{2\to2}\le b^{(j-1)_+}\) at every energy, including the identity at \(j=0\).

⟨1⟩2. **Remove absorption from an endpoint determinant.** For \(i<j\) eliminate the two exteriors of \([i,j]\). They shift just its two end diagonals. The inverse entry has numerator of modulus \(h^{j-i}\) by tridiagonal cofactor expansion. Keep the real parts of these two shifts and discard all absorption on the segment. This weakly decreases the absolute determinant. Start with the real matrix plus an arbitrarily small common negative imaginary diagonal. Adding \(-it\) to one site multiplies its determinant by \(1-itG_{kk}\), of modulus at least one since \(t\ge0,\ \Im G_{kk}\ge0\). Do this at all sites and let the regularization tend to zero. At fixed energy the resulting real determinant is nonzero almost surely by independence and its leading diagonal monomial. Conditional on the exterior, the real shifts are constants. Set \(a=(v_i-E-\Re a_l)/h, b'=(v_j-E-\Re a_r)/h\). The real determinant divided by \(h^{j-i+1}\) is
\[
       (b',-1)\,A_{j-1}\cdots A_{i+1}(a,1)^t,\qquad
 A_k=\begin{pmatrix}(v_k-E)/h&-1\\1&0\end{pmatrix}.
\]
This is the continuant recurrence with the first continuant \(a\). Condition also on both endpoint potentials. Both endpoint vector norms are at least one. With \(m=j-i-1\), stretch \(e^{S_m}\) of the unit input, and \(z_\psi(\theta)=|\langle e_\theta,e_\psi\rangle|^{-1/2}\) for the unit output test direction, we obtain the upper bound \(h^{-1/2}\mathbb E[e^{-S_m/2}z_\psi(\theta_m)]\).

⟨1⟩3. **Smooth both ends of a long transfer.** The six-step shell proof in REPORT20 §3 step 1 (checked in REVIEW20 §1) bounds the density of \(K_E^6\), even with the extra \(e^{2\max |S_j|}\), by \(U\) for every input direction. It also bounds the ordinary six-step angular density by \(U\), since \(e^{-S_6} e^{2\max |S_j|}\ge1\). For \(m\ge13\), two such bounded critical kernels sandwich the \(L^2\) power \(K_E^{m-12}\). Their rows and columns have \(L^2(\mu)\) norm at most \(U\), giving a critical angular density bounded by \(U^2 b^{m-13}\). End densities can be taken in the explicit six-step versions or integrated against the nonnegative test. The unweighted endpoint law has density at most \(U\) using only its final block. Finally \(\int z_\psi d\mu\le2\) by rotation and \(\sin x\ge2x/\pi\) on \([0,\pi/2]\). Cauchy–Schwarz with factors \(e^{-S_m/2}\sqrt{z_\psi}\) and \(\sqrt{z_\psi}\) gives the bound \(2h^{-1/2}U^{3/2}q^{j-i-14}\). This split avoids a nonintegrable inverse first moment at a real pole.

⟨1⟩4. **Short separations and summation.** Up through distance 13 the single-path fractional moment estimate in `s-remainder` (a) gives \(c_s(h^s c_s)^{j-i}\). It only uses the one-site conditional negative moment and the resolvent identity along the unique path. Its finite product has no restriction on \(h^s c_s\). Reflection treats \(i>j\). Now (3) bounds both cases. Since \((\sum_k |G_{kj}|^2)^{1/4}\le\sum_k|G_{kj}|^{1/2}\), geometric summation proves the column and exterior claims.

⟨1⟩5. **Real infinite leads, including varying energy.** Couple nested leads. For the shorter length \(N\) and any larger length, the resolvent identity across the cut writes the difference of the embedded columns \(hG\delta_1\) as the product of \(h^2 G_{N,1}^{\rm short}\) and the long column at \(N+1\), up to a sign. Cauchy–Schwarz bounds its expected norm to the power \(1/4\) by \(h^{1/2}\sqrt{L L_c}\,q^{(N-1)/2}\), uniformly on the compact and at every width, including zero. This proves convergence in probability (completeness for the metric of the fractional moment), and Fatou gives the same moments for the limit. The fixed finite-lead column is continuous in \((E,\eta)\) at each deterministic real \(E_0\) almost surely, by the zero finite-pole probability. Short-lead approximation therefore gives convergence in probability of the full column as \((E,\eta)\to(E_0,0)\), identifying it at positive width by the usual strong resolvent limit on the finite-support core. Both shifts and squared norms converge jointly. In REVIEW20 §2 step 7 this is exactly the input used to identify the joint physical marks at real energy. In that proof the finite recursion converges away from its zero pivots, last-site averaging against a continuous cylinder test is a Poisson approximation bounded by \(M\) times the test norm, and the spectral double integral converges onto the energy diagonal. These arguments apply at every \(h>0\). This justifies using the full-line marked density, including its radial observable.

## 4. Crossing and plateau bounds

**Statement.** Use \(\gamma=\min(1/4,h\rho(1+h)/2)\), \(u_*=\min(1/4,\gamma^4/[2^{16}(1+h)])\),
\[
 R_*=u_*^{-1}+h^{-1}\sqrt{2\log(128\sqrt{2(1+h)/u_*}/\gamma^2)},\qquad K=1+2hR_* .
\]
Use this \(K\) in (2)–(3). All other constants in REPORT20 (1),(9),(11),(13)–(15) are as printed with precisely the replacements \(b,u_h\) in (1),(3). The complete prescription is
\[
\begin{split}
&G=6\log202,\quad a_*=10^{-20}\min(1,h\rho(K+200h))^6,\\
&B=10^6(1+e^{6G}+U+1/a_*)^{20},\quad D=\exp(B^{100}),\quad b_0=(1+4u_h)^4,\\
&V=100D(1+\pi h)(1+b_0)\big[1+(\pi h\rho(K+2h+h\sqrt{b_0})^2)^{-1}\big],\\
&V_1=100(1+u_h+B)V,\quad k_0=10+K+h+1/h+K/h,\quad C_*=3\sqrt2\max(1,h),\\
&\epsilon=\min(f,1-f)/(100e),\quad A_0=100(1+VV_1+V^2)(1+u_h)/(1-b),\\
&J_0=10^4 V(1+\gamma^{-4})(1+h+1/h),\quad c=\epsilon/A_0,\quad C=100(1+\sqrt{A_0/\epsilon}).
\end{split}\tag{4}
\]
The onset \(d_0\) is the ceiling of the maximum of
\[
\begin{gathered}
 2D+100,\quad 1000+K+16(1+4h+|\log\gamma|)+e^4C_*^2/\gamma,\\
 [A_0(200+\log(4k_0))/\epsilon]^4,\quad4\log(J_0/\epsilon),\quad\log(A_0/\epsilon)/|\log b|,\\
 [500+10\log k_0+|\log(h/2)|+\log(100/\epsilon^3)]^4,\quad [4+|\log\gamma|+\log(V/\epsilon)]^4 .
\end{gathered}\tag{5}
\]

⟨1⟩1. **Audit of the physical comparisons.** REPORT20 §3 (2)–(5) applies at arbitrary fixed \(h\) and compact energy with the displayed \(D\). In §4.1 its bound (6) outside the compact uses the two truncated Gaussian convolutions, \(\|B_g\|\le1\), and disjoint reflection of the retained intervals, hence applies verbatim. On \(|E|\le1\) the restricted step gives \(\lambda_E\ge2\gamma\). The geometric bound needed to sum distant compact-energy landings is \(\lambda_E\le b\), supplied by §3 step 1 above. In §4.3 the lower bound (9) requires the good-lead probability \(\Pr(\max(w_l,w_r)>b_0)\le2u_h/(1+4u_h)<1/2\), now given by (3). Its upper bound conditional on the leads needs no such restriction. In §4.4 and §4.5–6 the bad-lead price at \(w>n^{16}\) is \(u_h n^{-4}\), at positive or zero width, again by (3). The real/complex determinant inequalities (7)–(11) there otherwise use only the Gaussian density, the compact angular estimates, and determinant-one transfer. In particular the cutoff powers 16 and 9 stay valid. The analytic tail estimates at \(|E|>d\) are the root spectral tail and the resolvent expansion through order \(d-1\), with \(C_*\) above. This establishes all the finite-interval estimates used in REVIEW20 §3 with (4). At fixed \(d,S\), finite-time and Abel means pass to the line by strong resolvent convergence and bounded convergence. Finite plateau totals pass by `u-rate` (box estimate). The energy-resolved identification is §3 step 5 above.

⟨1⟩2. **Quantifiers for first crossing.** Specifically, the relative early Abel upper bound is \(5\epsilon\) for every \(JT\le e^{c\sqrt d}\). REVIEW20 §3 steps 1–2 divide (11) by (9) at the same energy through \(2d\), use \(V^2b^d/(1-b)\) for farther landings, and \(J_0e^{-d/4}\) for the noncompact error. The three compact terms are each at most \(\epsilon\) by (4)–(5). Ordinary positivity gives the early bound \(5e\epsilon<f\). At \(JT=e^{C\sqrt d}\) the static losses on \(D_m>\sqrt{A_0 n/\epsilon}\), bad leads, bad potentials, distant landings and exterior energies, followed by (8)'s good-mark recovery, give the Abel lower bound \(1-14\epsilon\) by REVIEW20 §3 step 3. Integrating ordinary averages against \(x e^{-x}dx\) gives the Abel average. The part \(x>e^{\sqrt d}\) costs at most \(\epsilon Q_d(\infty)\) by the last test in (5) and the floor \(V^{-1}\gamma^dd^{-3/2}\). Continuity from zero then forces a crossing by \(e^{(C+1)\sqrt d}/J\). This proves summary 1's time statement. The two estimates concern the first crossing and allow later recrossings.

⟨1⟩3. **Two plateau constants.** Use \(c_E>0\) from REPORT20 (22), explicitly \(c_E=(1-m_*^2)\int_{|k|\le h/K}k^2|\widehat\varphi(k)|^2dk/(256h^2)\), for \((\varphi,m_*)\) the unit positive top eigenfunction of \(NIN\) and the norm of its restriction on \(\varphi^\perp\) divided by \(\beta\). Its proof uses (a),(c) of `u-transfer` at all \(h\), a paired two-step norm loss, and sign pairing of the Gaussian energy shift, without the one-site small-h test. Thus \(\beta e^{-E^2/2}\le\lambda_E\le \beta e^{-c_E E^2}\) for \(|E|\le K\). Integrating (9) on this compact yields (23), including the scaled Gaussian tail bound there. Take (5) with \(f=1/2\) for a plateau-only threshold. Then
\[
 \frac{2e^{-1/2}}{V}\ \le\ \frac{d^2Q_d(\infty)}{\beta^{d-1}}\ \le\ 1+\frac{2V}{1-b}\sqrt{\pi/c_E}. \tag{6}
\]
Indeed \(d^{1/2}/\sqrt{d-1}\le2\). The noncompact error is at most \(J_0 e^{-d/4}V^{-1}\gamma^dd^{-3/2}\) by the absolute tail estimates divided by this explicit floor (REVIEW20 §3 step 1). Since \(2\gamma\le\beta\) and \(J_0e^{-d/4}\le\epsilon\), it fits the extra one in (6) and is little-oh of the plateau scale. The positive spectral integrals here are those of a specified compact Gaussian kernel. REPORT16 §9.4 describes their deterministic finite-rank enclosure. The time constants (1)–(5) require no spectral-gap computation.

## 5. The sharp coefficient as a local limit problem

**Statement.** We reduce (13) to the bulk estimate (12), proved in §6 for arbitrary fixed boundary tests. We construct its boundary functions from kernels at \(E=0\).

⟨1⟩1. **Energy curvature.** On \(L^2(\mu)\), \(K_E=\int h\rho(E+ha)T_a\,da\) with \(T_a\) the unitary inverse-stretch action of \(A(a)\), in the weak operator integral sense. The integral is analytic in operator norm by Taylor expansion of the Gaussian in \(L^1(da)\) on bounded complex disks (dominate derivatives on a larger disk by the translated Gaussian times a constant). Let \(g=g_0\) be the positive eigenfunction, normalizing each \(g_E\) by \(\int g_E\,d\mu=1\). Set \(Z_E=\int g_E(g_E\circ C_s)d\mu\) and \(l=(g\circ C_s)/Z_0\). The left eigenfunction identity follows from the one-step change of variables with angular Jacobian \(e^{-2u}\) and reciprocal stretch displacement \(u\mapsto-u\) under reversed coordinate swap (REPORT20 §3 step 2). The simple isolated eigenvalue and the gap follow from the six-step Doeblin bound there. Write \(R\) for the inverse of \(\beta-K_0\) on \(\{l\}^\perp\), zero on the span of \(g\) (the associated projection is oblique). The spectral projection defined by integrating the resolvent around \(\beta\) is analytic near zero by its Neumann series. The same argument applies on \(L^\infty\) because the integrals there cost at most an extra factor \(2+|a|\), and conjugation by \(g\) with the six-step stochastic minorization gives geometric convergence on the centered subspace. Thus \(g_E\to g\) in sup norm. The positive continuation is the leading eigenfunction for real \(E\) near zero by positivity and the uniform lower bound on \(g\). Staggering the signs of both coefficient and slope conjugates \(K_E\) to \(K_{-E}\), so \(\lambda_E\) is even. Differentiating the eigen-equation twice with \(\langle l,g_E\rangle\) temporarily held equal to one gives
\[
 \kappa_h=-(\log\lambda_E)''_{E=0}
 =-\{\langle l,K_0''g\rangle+2\langle l,K_0'R K_0'g\rangle\}/\beta,
 \qquad 2c_E\le\kappa_h\le1 . \tag{7}
\]
The primes differentiate the Gaussian density in energy. The interval for the curvature follows by logarithms and second differences in the sandwich of §4 step 3. In particular \((\lambda_{x/\sqrt m}/\beta)^m\to e^{-\kappa_hx^2/2}\) for each fixed \(x\).

⟨1⟩2. **Exact factorization of the physical static density.** Let \(P_E\) be the stochastic angular step \(K_E g_E(\theta')/[\lambda_E g_E(\theta)]\), retaining \(u=\log\|A e_\theta\|\). Lift it to the cylinder by \(y'=y+u\), using the same symbol. Its stationary (infinite) measure is \(d\Pi_E=g_E(\theta)g_E(C_s\theta)d\mu(\theta)dy/Z_E\). Write \(C_s\) also for the induced action on functions, leaving \(y\) fixed. The reversal in step 1 and translation invariance of \(dy\) give \(P_E^\dagger=C_sP_E C_s\) in this measure. Define
\[
 k(y)=e^{-e^{2y}/2},\qquad t(y)=e^y k(y),\qquad
 {\cal Q}_E=k P_E k ,
 \quad
 a_E(\theta,y)=\frac{t(y)}{g_E(\theta)}
  \mathbb E_{\rm lead}\!\left[
   \rho(E+a_r+h\cot\theta)
    e^{-(1+2w_r)\sin^2\theta\,e^{2y}}\right].             \tag{8}
\]
The lead in this expectation is one real half-line column at \(E\). All formulas use positive integrals. Angle values at tangent or cotangent poles may be set by limits or ignored. In the notation of REPORT20 (7),
\[
 \frac{2}{R_1^2}\left(\sum_{i=0}^n p_i^2+w_l+w_r p_n^2\right)
 =\sum_{j=0}^m e^{2S_j}+(1+2w_l)\cos^2\theta_0+
 (1+2w_r)\sin^2\theta_m\,e^{2S_m}.                        \tag{9}
\]
Indeed \(R_1\cos\theta_0=\pm p_0\), \(R_n\sin\theta_m=\pm p_n\), and summing \(R_i^2\) counts both endpoints once and the internal squares twice. Denote the right side by \(A\). Changing the first potential gives \(dv_0=\pi h R_1^2\,d\mu\) and its Gaussian factor is \(\rho(E+a_l+h\tan\theta_0)\). Passing to the inverse-stretch kernel costs \(e^{S_m}\). Inserting \(A^{-1}=\int_\mathbb R2e^{2y}\exp(-e^{2y}A)dy\) yields
\[
        p_n^*(E)=4\pi h Z_E\,\lambda_E^m
                 \langle C_s a_E,{\cal Q}_E^m a_E\rangle_{\Pi_E}.
                                                                  \tag{10}
\]
In fact the two copies of \(t\), together with the \(k\)'s in the \(m\) steps, give \(e^{2y+S_m}\exp[-\sum_{j=0}^m e^{2(y+S_j)}]\). The remaining exponentials are the two end terms in (9). The change to stochastic coordinates multiplies the initial probability density by \(g_E(\theta_0)/g_E(\theta_m)\) when undoing the transform. The stationary angle density supplies \(g_E(\theta_0)g_E(C_s\theta_0)/Z_E\). These identities give exactly the factors in (8),(10), using identical independent leads. For \(m=0\) the two endpoint factors of \(k\) still give one full killing factor. An event depending on the radial range can be inserted into the path integral in (10), since \(\max(y+S_j)-\min(y+S_j)=D_m\).

⟨1⟩3. **Construction of a boundary function at zero energy.** In this step drop \(E=0\) subscripts. Put \(M_1(\theta)=\mathbb E_P[u\mid\theta]\), \(w_{\rm corr}=\sum_{i\ge0}P^iM_1\) on angles. The stationary mean vanishes by reversal. Set \(G_r=U/(2a_*)\) and
\[
 C_p=1+(G_r/\beta)\int h\rho(ha)(2+|a|)^9da,\quad W_c=12BC_p .
\]
Then \(\sup_\theta\mathbb E_P e^{8|u|}\le C_p\) since the norm and inverse norm of \(A(a)\) are at most \(2+|a|\), including the inverse-stretch tilt. Six-step minorization \(1/B\) bounds \(\|P^iM_1\|_\infty\le 2C_p(1-1/B)^{\lfloor i/6\rfloor}\), hence \(\|w_{\rm corr}\|_\infty\le W_c\). The function \(-y-w_{\rm corr}(\theta)\) is \(P\)-harmonic since \((I-P)w_{\rm corr}=M_1\). Put
\[
 F_0(\theta,y)=(-y-w_{\rm corr}(\theta))_+,\quad
 d_1={\cal Q}F_0-F_0,\qquad
 H=F_0+\sum_{j=0}^\infty{\cal Q}^j d_1 .                       \tag{11}
\]
Here is an effective justification in \(L^1(t\,d\Pi_0)\), enough for both boundary pairings. Let \(L_*=2+2W_c\). Then \(|d_1|\le C_d t\) with \(C_d=100(1+C_p+W_c+L_*)\exp(4L_*+e^{2L_*})\). For \(y<-L_*\) the initial clipping has no effect, and the final clipping in the unkilled expectation costs at most \(e^{2(y+W_c)}C_p\) using \(z_+\le e^{2z}\). The loss from the two \(k\)'s is at most \(2C_p e^{2y}(1+|y|+W_c)\), by \(1-k(y)k(y+u)\le e^{2y}(1+e^{2u})/2\). On this half-line \(t\ge e^{y-1/2}\). On \(|y|\le L_*\) use \(t\ge e^{-L_*}e^{-e^{2L_*}/2}\) and \(F_0+{\cal Q}F_0\le 2(L_*+W_c)+C_p\). Above \(L_*\), \(F_0=0\) and \({\cal Q}F_0\le k(y)(y+W_c+C_p)\). These inequalities give the stated \(C_d\).

For every \(j\ge2D\), \(\langle t,{\cal Q}^jt\rangle_\Pi\le G_r^2 D/(2j^{3/2})\). Indeed, integrating in \(y\) before the path gives exactly \(e^{S_j}/(2\sum_{k=0}^j e^{2S_k})\). After undoing the stochastic transform the bounded endpoint factor is at most \(G_r^2\). Apply REPORT20 (5) with unrestricted angles. For shorter \(j\), the bound \(1/2=\int t^2dy\) follows by contraction of \(kPk\) on stationary \(L^2\) (conditional Jensen and invariance). These bounds hold on the entire compact uniformly in \(E\) when the left side uses \({\cal Q}_E,\Pi_E\). For integer \(N\ge\lceil2D\rceil\), the tail after \(j=N\) in (11) has weighted norm at most \(C_d G_r^2 D/\sqrt N\). The partial sums telescope to \({\cal Q}^{N+1}F_0\), so \(H\ge0\) almost everywhere. In particular (11) defines a fixed boundary function independently of the proposed asymptotic. The dual construction is \(C_s H\) by reversal. No claim about the normalization at spatial infinity is required below.

⟨1⟩4. **The bulk local limit estimate needed for the sharp coefficient.** At fixed \(h>0\), for each real \(x\) and fixed real measurable \(f_1,f_2\) with \(|f_i|\le t\), the estimate to be proved in §6 is
\[
 m^{3/2}\langle f_1,{\cal Q}_{x/\sqrt m}^{\,m} f_2\rangle_{\Pi_{x/\sqrt m}}
 \longrightarrow
 \frac{2}{\sqrt{2\pi}\,v_h^{3/2}}\,
 \langle f_1,H\rangle_{\Pi_0}\langle C_s H,f_2\rangle_{\Pi_0}.
                                                                  \tag{12}
\]
We call (12) the local limit estimate for the walk with soft killing. Its proposed coefficient is the coefficient of \(ab\) in the large-time heat kernel on a half-line with absorption at zero and variance \(v_h\). To see this, subtract the Gaussian at \(a+b\) from that at \(a-b\) and expand to first order in \(1/m\). This checks the convention and does not prove (12). The known unconditioned angular bridge result alone does not estimate this killed kernel.

⟨1⟩5. **Application of the estimate.** One has \(\|(a_E-a_0)/t\|_\infty\to0\). For the Gaussian factor use the bounded derivative of \(\rho\) and convergence in probability of the coupled real shift from §3 step 5. For the exponential use \(\sup_{z\ge0}|\partial_w e^{-(1+2w)z}|\le2/e\) for \(w\ge0\). Bound both differences by their uniform suprema on the exceptional part where the coupled parameters differ by more than a fixed tolerance. With \(g_E\to g_0\) bounded away from zero this gives the stated uniform convergence, also after the swap. Step 3's uniform \(m^{-3/2}\) bilinear bound on tests dominated by \(t\) permits replacing both varying tests in (10) by their values at zero before applying (12). Also \(Z_E\to Z_0\). Combining (7),(10),(12), the sharp constant is
\[
 \boxed{\quad
 \mathfrak c_h=
 \frac{4\pi h Z_0}{1-\beta}\,
 \frac{2}{v_h^{3/2}\sqrt{\kappa_h}}\,
 \langle C_s a_0,H\rangle_{\Pi_0}^{\,2}.
 \quad}                                                         \tag{13}
\]
In detail set \(m=n-1\), \(x=\sqrt m E\). On the compact the integrand \(m^{3/2}p_n^*(x/\sqrt m)/\beta^m\) is bounded by \(V e^{-c_E x^2}\) by (9) of REPORT20. Thus dominated convergence gives for a single landing the coefficient in (13) multiplied by \(1-\beta\), the \(x\)-integral being \(\sqrt{2\pi/\kappa_h}\). For \(n=d+j\) the compact integrals normalized by \(d^2/\beta^{d-1}\) are bounded by \(4V\sqrt{\pi/c_E}\,\beta^j\) for \(d\ge2D+2\). The \(j\)-sum gives \(1/(1-\beta)\). The combined noncompact tail is negligible by §4 step 3. Reversal and invariance of \(\Pi_0\) under \(C_s\) give the squared pairing. Its strict positivity under (12) also follows from the lower bound (6). Inserting any bounded continuous test of \(E\sqrt{d-1}\) in these integrals gives, after normalization, \(N(0,1/\kappa_h)\), since \((d-1)/(n-1)\to1\) for each fixed \(j\). This implication uses the local limit estimate. Its proof is completed in §6.

## 6. Proof of the bulk local limit estimate

**Statement.** Estimate (12) holds. If the cylinder walk is required also to stay above \(-a\sqrt m\) at all its vertices, \(a>0\), its right side is multiplied by \(F(a/\sqrt{v_h})\), where \(F\) is the Brownian-bridge range CDF. This supplies the estimate left conditional in §5. We give details because a central bridge pinned only in its terminal displacement would not suffice for this application.

⟨1⟩1. **Nine steps smooth both the angle and the exact displacement.** Use Haar measure \(d{\cal H}(X)=\delta(\det X-1)d^4X\) on the real determinant-one group, defined by elimination of one matrix entry in each nonzero-coordinate chart. Multiplication on either side by a determinant-one matrix preserves both Lebesgue measure on the four entries and the determinant, so preserves this measure. For three consecutive coefficients \(a,b',c\), the lower-right, upper-right and lower-left entries of the product \(X=A(c)A(b')A(a)\) are \(-b',1-b'c,ab'-1\). Away from \(b'=0\) these coordinates determine the coefficients uniquely. Their Jacobian is \(|b'|^2\), and the Haar denominator in the chart is \(|b'|\). Thus the group density is the product of the three coefficient densities divided by \(|b'|\). Put \(D_K(a)=h\rho((h|a|-K)_+)\). For \(|E|\le K\) the \(L^{3/2}(d{\cal H})\) norm of the density multiplied by \((1+\|X\|)^2\) is at most
\[
 L_3=\left(\int_{\mathbb R^3}|b'|^{-1/2}
 \left[\,4\prod_{z\in\{a,b',c\}}D_K(z)(2+|z|)^2\,\right]^{3/2}da\,db'\,dc\right)^{2/3}.
\]
The product here has three factors even when two coordinates agree. Finiteness follows from Gaussian tails and the locally integrable middle singularity. For group convolution, three \(L^{3/2}\) factors have supremum bounded by the product of these norms. Indeed in a convolution of two nonnegative functions split their product as \((fg)^{1/2} f^{1/2}g^{1/2}\) and use Hölder with exponents \(3,3,3\) in the integration variable. Integrating the cube of the result gives \(\|f*g\|_3\le\|f\|_{3/2}\|g\|_{3/2}\) by invariance. Apply Hölder once more to the third convolution. Submultiplicativity of \(1+\|X\|\) gives the nine-step group density bound \(L_3^3(1+\|X\|)^{-2}\).

At any input angle choose an oriented orthonormal frame. The first output column is \(l e\), \(l>0\), with oriented output direction \(e\). The second is \(z e+l^{-1}e^\perp\). In these variables Haar measure is \(dl\,d\arg(e)\,dz\) because the polar Jacobian \(l\) cancels the determinant delta Jacobian \(1/l\). In the \(P_E\) kernel the factor \(l^{-1}\) turns \(dl\) into \(du\), \(u=\log l\). Integrate in \(z\) using \(\|X\|\ge |z|\), include both signs of the projective direction, and bound the stochastic eigenfunction ratio by \(G_r\). Consequently the nine-step density in \((\phi,u)\) relative to \(d\mu\,du\) is at most
\[
          L_9=4\pi G_r(2\gamma)^{-9} L_3^3
\]
on \(|E|\le1\), where \(\lambda_E\ge2\gamma\). We need only this smaller energy band below. Division by the stationary angular density costs at most \(G_r^2\).

⟨1⟩2. **Free bulk bridges at specified endpoints.** Denote the free \(P_E\) density after \(j\) steps relative to \(d\Pi_E(\phi,y')\) by \(p_{j,E}(\theta,\phi,y'-y)\). For \(E_j\to0\) and \(j\to\infty\),
\[
 \sup_{\theta,\phi,z}\left|\sqrt j\,p_{j,E_j}(\theta,\phi,z)
       -(2\pi v_h)^{-1/2}e^{-z^2/(2j v_h)}\right|\longrightarrow0 . \tag{12a}
\]
Density suprema can throughout be essential suprema in the terminal variables. We detail the high frequencies, which matter for using exact endpoints.

⟨2⟩1. Reserve a final nine-step block. In the preceding part take \(k_b=\lfloor(j-9)/6\rfloor\) full six-step blocks and put the remainder first. Their flags of probability \(\delta=1/B\) are the independent splits from REPORT20 §3 step 2, where each success has independent uniform displacement on \([-1,1]\) conditional on all boundary angles, flags and residual displacements. The event of fewer than \(\delta k_b/2\) successes has probability at most \(e^{-\delta k_b/8}\) by exponential Markov applied to \(2^{-\#\mathrm{successes}}\) (use \(1-\delta/2\le e^{-\delta/2}\)). Its joint endpoint density is at most \(G_r^2 L_9 e^{-\delta k_b/8}\) by the reserve. For either event its Fourier transform in displacement has angular density bounded by \(B G_r^2\) times the flag-event probability, using the bounded angular density of the final six steps of the reserve. On the good event this bound gains \(|\operatorname{sinc} u|^{\delta k_b/2}\) at Fourier argument \(u\). This follows by conditioning on the nonuniform data and the final block. In particular the good Fourier kernel is integrable for \(\delta k_b/2\ge2\).

⟨2⟩2. Near zero, twist the unconditioned \(P_E\) by \(e^{it u_{\rm step}}\). Its isolated eigenvalue has log \(-v_Et^2/2+O(|t|^3)\) with \(v_E\to v_h\). To check uniformity, first use the analyticity of the one-step integral before stochastic conjugation. This integral against \(h\rho(E+ha)\) has analytic dependence on \(E\) and the complex stretch exponent in an open neighborhood of \((0,0)\), in \(L^2\) operator norm by the unitary inverse-stretch action and the bounds \(e^{|\log L|}\le2+|a|\). The isolated sixth-power projector at zero tilt from REPORT20 §6.5 extends on two fixed resolvent contours by the Neumann series. This gives geometric remainder uniform on a neighborhood and continuous derivatives. The linear term vanishes at every real \(E\) by reversal. At zero its variance is \(v_h\) by REVIEW20 statement 5. The same contours or the commuting one-step operator give the one-step expansion. For \(t=T/\sqrt j\) at fixed real \(T\), the angular density of the twisted \(j\)-th power divided by the stationary density converges uniformly to \(e^{-v_hT^2/2}\). In this last assertion sandwich the middle power between two six-step kernels, whose row and column \(L^2(\mu)\) norms are bounded by \(B\), and their difference from their **same-energy** untwisted versions is bounded by \(B|t|\) in those norms by the exponential shell bound. The central stochastic projection has density the stationary density. The untilted flanks preserve it. This proves the claimed uniformity including varying \(E\).

⟨2⟩3. On \(|t|\le1/2\), the full Fourier density is bounded by \(BG_r^2[1-\delta(1-|\operatorname{sinc}t|)]^{k_b}\) by conditioning on flags. On \(|t|>1/2\), the integral of the good-event transform is at most \(BG_r^2\pi\,\operatorname{sinc}(1/2)^{\delta k_b/2-2}\), since \(\int\operatorname{sinc}^2t\,dt=\pi\) and the supremum there is \(\operatorname{sinc}(1/2)\). On the inner band removing the bad transform costs at most \(BG_r^2 e^{-\delta k_b/8}\) in its integral. The inner bound after \(T=t\sqrt j\) has a Gaussian integrable envelope since \(1-\operatorname{sinc}t\ge t^2/7\) and \(k_b\ge j/12\) for \(j\ge36\). Fourier inversion, step 2 and the physical-space bound for the bad component prove (12a). The error bound by the \(L^1\) difference of Fourier transforms is independent of \(z\). There is also a uniform bound \(p_{j,E}\le C_b/\sqrt j\), \(j\ge 18, |E|\le1\), with for instance \(C_b=10^6(1+L_9+B+G_r)^{12}\). To verify the latter without Fourier asymptotics, on good flags the sum of the uniforms has supremum \(\le4/\sqrt{\delta k_b/2}\) by REPORT20 (2)'s scalar convolution bound, with the reserved angular cost \(BG_r^2\). On bad flags use the joint reserve bound. For \(j<36\) or \(\delta k_b/2<1\) use the unrestricted nine-step reserve, with \(j\le 36+24B\) in these cases. For the exponential remainder use \(\sqrt j e^{-j/(96B)}\le 10\sqrt B\).

⟨2⟩4. Given the starting and ending angles and \(z/\sqrt j\) in a compact interval, the interpolated relative heights divided by \(\sqrt j\) converge to a variance-\(v_h\) Brownian bridge from 0 to the limit of \(z/\sqrt j\) along every convergent endpoint sequence, at \(E_j\to0\). For finite-dimensional distributions split at the integer parts of finitely many distinct interior time fractions and multiply the densities (12a), integrating the intermediate angles with their stationary probabilities. On compact intermediate height sets, rescaling the intermediate heights gives the product of Gaussian increment densities divided by the total endpoint Gaussian density. The latter is bounded below on the specified compact. Tightness follows by bounding the conditional law of the first half on any event by a constant times its unconditioned law, using \(C_b/\sqrt{\lfloor j/2\rfloor}\) on the complementary half and the same endpoint lower bound. For the last half reverse the conditional path using \(C_sP_E C_s=P_E^\dagger\). The unconditional fourth maximal moment on a length-\(r\) subsegment, uniformly in its start, is at most \(B^{20}r^2\) by REPORT20 §6.5 step 3 (the proof uses the compact-uniform block bounds). For \(|z|\le A\sqrt j\) put \(c_A=(2\pi v_h)^{-1/2}e^{-A^2/(2v_h)}\). Once the error in (12a) is below \(c_A/2\), the conditional-to-free comparison on either half costs at most \(4C_b/c_A\). For \(j\ge 4k\ge16\), a partition of each half in intervals of length at most \(\lceil j/k\rceil\) therefore costs at most \(2048 C_b B^{20}/(c_A k\varepsilon^4)\) for any such interval to oscillate by more than \(\varepsilon\sqrt j\), by the fourth moment and the union bound. Choosing consecutive equal-length pieces except the final remainder gives a uniform modulus of continuity by covering a time interval of length \(1/k\) with at most four pieces across the two halves. This proves tightness and permits removing the compact restriction in the finite-dimensional integration. All conditional-law statements use density versions outside null sets. In the application below the two end measures have densities for boundary blocks of length at least nine. The estimates are uniform over those endpoints in the essential-supremum sense, because any subsequence violating uniform convergence on a compact would contain convergent rescaled endpoints to which the preceding argument applies.

⟨1⟩3. **Boundary mass and moments.** We need estimates on the measure \(\nu_k=(f\,d\Pi_E){\cal Q}_E^k\) for \(0\le f\le t\), also on its time-reversed counterpart. In these estimates take \(|E|\le1\). Use (11) at energy \(E\) by replacing \(P,\Pi_0\) by \(P_E,\Pi_E\) and taking \(1+(G_r/(2\gamma))\int D_K(a)(2+|a|)^9 da\) for \(C_p\). All bounds in §5 step 3 are then uniform. Write \(X=y+w_{{
m corr},E}(\theta)\). For \(E\to0\), the correctors converge uniformly, since each initial partial sum does (Gaussian \(L^1\) continuity with polynomial weights and the continuity of \(g_E,\lambda_E\)) and the remainders are geometric. The estimates in (11) imply
\[
 \nu_k((-X)_+)\ \longrightarrow\ \langle f,H\rangle_{\Pi_0}
       \quad\text{when } k\to\infty,\ E\to0.                       \tag{12b}
\]
Indeed truncate the series at a fixed \(N\ge 2D\), costing \(C_dG_r^2D/\sqrt N\) on either side, and use continuity of the finite-step integrals. For that continuity integrate first over initial angles, heights and finitely many matrix coefficients, using the bounded ratios of \(g_E\), the common Gaussian envelopes, and the bound \(|y|+W_c+\sum\log(2+|a_i|)\) for the terminal positive part. An initial factor \(t(y)\) makes this integrable. The assertion holds for uniformly \(t\)-close varying tests as well. In particular \(\nu_k((-y)_+)\) is uniformly bounded, since \(\nu_k(1)\le\int t\,dy=\sqrt{\pi/2}\). The same results hold on reversal, with \(H\) replaced by \(C_s H\).

Here and in the following tail estimates one may use the constants
\[
 C_F=10(1+W_c)+2\int t(y)(1+|y|)\,dy+
 C_d(10+2D+3G_r^2D),\quad a_s'=(100(1+C_b))^{-1},
\quad k_1=\lceil(100(1+C_b)(1+\int_0^\infty k(y)dy))^2\rceil+100.
\]
The bounds just derived give \(\nu_k((-y)_+)\le C_F\) by summing (11). Set \(C_A=100(1+C_F)(1+\sqrt{k_1})/a_s'\).

⟨2⟩1. The survival mass obeys \(\nu_k(1)\le C_A/\sqrt{k+1}\). Split at \(r=\lfloor k/2\rfloor\). For \(k\ge k_1\) the final kernel is bounded by the free density \(C_b/\sqrt{k-r}\) times \(k(y')\), retaining just its last killing factor. Thus on \(y'\ge-a_s'\sqrt k\) the mass is at most \(\nu_r(1)C_b(a_s'\sqrt k+\int_0^\infty k(y)dy)/\sqrt{k-r}\le\nu_r(1)/4\). Farther left it is at most \(C_F/(a_s'\sqrt k)\). Induction gives the stated bound with the displayed \(C_A\). For \(k<k_1\) use the initial mass. In particular \(\nu_k((-y)_+)\) has the same limit as (12b) since the difference costs \(W_c\nu_k(1)\).

⟨2⟩2. A second moment and a maximal estimate are
\[
 \nu_k(X^2)\le C_2\sqrt{k+1},\qquad
 \int f\,d\Pi_E\,\Pr(\text{survive }k,\ \max_{j\le k}|y_j|\ge b')
 \le \frac{4C_2\sqrt{k+1}}{(b')^2}\quad(b'\ge 2W_c+1).
\]
Here \(C_2=10(1+C_A)(1+C_p+W_c)^3+2\int t(y)(|y|+W_c)^2dy\). Realize \({\cal Q}_E\) by survival flags before and after each free step with the indicated probabilities \(k(y),k(y')\). Under \(P_E\), \(X\) is a martingale with conditional increment second moment \(\le 2C_p+8W_c^2\). Hence \({\cal Q}_E X^2\le X^2+2C_p+8W_c^2\). Induction and \(\sum_{j<k}(j+1)^{-1/2}\le2\sqrt k\) give the first estimate. For the second, stop at the first live \(|y|\ge b'\), retaining the stopped value forever, and give dead paths zero square. Only paths still living and moving contribute to growth of the expected square, so the very same sum bounds the stopped second moment. A surviving path reaching the threshold has stopped square at least \((b'-W_c)^2\). These arguments include time zero. By Cauchy–Schwarz they also bound the terminal \((-y)_+\) mass of the indicated event by \(C_3\sqrt{k+1}/b'\), where \(C_3=10(C_2+1)(1+W_c)\).

⟨2⟩3. For \(0<b'<1<A'\), outside \([-A'\sqrt k,-b'\sqrt k]\) the mass of \(\nu_k\) is at most
\[
       C_4\, (b'+(A')^{-2}+k^{-1/2})/\sqrt k\quad(k\ge k_1),
\]
with \(C_4=100(1+C_b+C_2+C_A+W_c+\int_0^\infty k(y)dy)^4\). The near and positive parts use step 1's split with \(\nu_r(1)\le C_A/\sqrt{r+1}\). For the far part use \(y^2\le2X^2+2W_c^2\) and step 2. Restricting either boundary path by an additional event only decreases these nonnegative masses.

⟨1⟩4. **Resample the middle interval.** Fix \(0<\alpha<1/4\), \(k_m=\lfloor\alpha m\rfloor\), \(j=m-2k_m\). For nonnegative \(f_1,f_2\le t\) write the matrix coefficient as an integral against the two boundary measures \(\nu_L,\nu_R\) of length \(k_m\) just treated (use the adjoint on the right), of the middle kernel density relative to \(\Pi_E\). This follows by disintegrating both end arcs in the stationary reference measure. It applies also with an extra lower barrier \(-a\sqrt m\) throughout, by restricting both boundary paths and the middle separately. Put \(x_i=-y_i/\sqrt m\) at the two interfaces, and \(t_\alpha=1-2\alpha\).

For \(x_1,x_2\) in compact subsets of \((0,\infty)\), at \(E\to0\) the middle density times \(\sqrt m\) converges uniformly to the Brownian transition density \(K(t_\alpha;x_1,x_2)\) with variance \(v_h\), killed at zero, and also at \(a\) if the lower barrier was imposed (extend that density by zero outside the interval). Indeed apply (12a) and the exact-endpoint bridge convergence in step 2. The killing product tends to one on paths with maximum lifted rescaled height strictly below zero and tends to zero when it is strictly above zero. Given a separation \(\delta'>0\) the errors are at most \(m e^{-2\delta'\sqrt m}\) on the former set and \(e^{-e^{2\delta'\sqrt m}/2}\) on the latter. The extra lower-barrier test concerns the minimum, also continuous on interpolated paths. A Brownian bridge with interior endpoints touches a specified extremal level without crossing it with probability zero, by the reflection formula for one barrier, including when a barrier equals an endpoint. This proves convergence along each compact endpoint sequence. Restricting to typical endpoint density versions as in step 2 gives the asserted uniformity. Multiplication by the free Gaussian endpoint density is exactly the killed Brownian transition density. For reference these densities are
\[
 K_\infty(t;x,z)=\frac{e^{-(x-z)^2/(2v_ht)}-e^{-(x+z)^2/(2v_ht)}}{\sqrt{2\pi v_ht}},
 \qquad K_a(t;x,z)=\frac2a\sum_{r\ge1}e^{-r^2\pi^2 v_ht/(2a^2)}
             \sin(r\pi x/a)\sin(r\pi z/a).
\]
The first formula follows by reflecting after the first boundary hit. The second is the Dirichlet heat kernel on \((0,a)\) by the orthonormal sine expansion of the heat equation, with generator \(v_h\partial_x^2/2\) and initial delta distribution. Both are bounded by the free density, and \(0\le K_a\le K_\infty\).

After multiplication by \(m^{3/2}\), the matrix coefficient differs by \(o(1)\), at fixed \(\alpha\), from \(m\int \nu_L(ds_1)\nu_R(ds_2) K(t_\alpha;x_1,x_2)\), setting the Brownian density to zero for \(x_i\le0\). To verify passage outside compact sets, first use step 3 and the free uniform upper bound \(C_b/\sqrt j\). Truncating either interface to \([-A'\sqrt{k_m},-b'\sqrt{k_m}]\) costs at most a constant \(10(1+C_b)C_A C_4/\alpha\) times \(b'+(A')^{-2}+k_m^{-1/2}\), on increasing this constant by \(1+(2\pi v_h t_\alpha)^{-1/2}\) as a multiplicative factor for the Brownian side. Within the truncation the density error is \(o(1)/\sqrt m\) and \(\nu_L(1)\nu_R(1)\le C_A^2/(k_m+1)\). Send \(A'\uparrow\infty,\ b'\downarrow0\) after \(m\to\infty\).

⟨1⟩5. **Remove the two short boundary arcs.** For \(x,z>0,\ t\in[1/2,1]\), \(K(t;x,z)/(xz)\) is bounded by \(2/[(v_ht)\sqrt{2\pi v_ht}]\) by \(1-e^{-2xz/(v_ht)}\le2xz/(v_ht)\) and domain inclusion. At \(x,z\downarrow0,\ t\to1\), its limits are
\[
 c_\infty=\frac{2}{\sqrt{2\pi}v_h^{3/2}},\qquad
 c_a=\frac{2\pi^2}{a^3}\sum_{r\ge1} r^2e^{-r^2\pi^2 v_h/(2a^2)} .
\]
This follows from the printed kernels. In the series the differentiated terms have a summable bound uniform in \(t\ge1/2\). The rescaled expression of step 4 integrates this quotient against the two boundary measures weighted by \((-y_i)_+\), since \(m x_1x_2=(-y_1)(-y_2)\) on that quadrant. Their total masses are bounded by \(C_F\). The part of either weighted boundary measure on \(-y_i>\delta'\sqrt m\) costs at most \(2(C_2+2W_c^2)\sqrt{k_m+1}/(\delta'\sqrt m)\) by step 3. If an extra barrier was imposed, removing its restriction on a boundary arc costs at most \(C_3\sqrt{k_m+1}/(a\sqrt m)\) in weighted mass by the maximal estimate. First take \(m\to\infty\), then \(\alpha\downarrow0\), then \(\delta'\downarrow0\). The bounded quotient and its continuity at the corner give \(c_\infty\) or \(c_a\) times the product of the limits in (12b). This proves (12) for nonnegative tests. Splitting into positive and negative parts proves it for signed tests.

The ratio \(c_a/c_\infty\) equals \(F(a/\sqrt{v_h})\). Indeed for \(z=a/\sqrt{v_h}\) the ratio is \(\sqrt{2\pi}\pi^2 z^{-3}\sum_{r\ge1}r^2 e^{-r^2\pi^2/(2z^2)}\). Differentiate the Gaussian Poisson summation identity \(\sum_{j\in\mathbb Z} e^{-2j^2z^2}=(\sqrt{\pi/2}/z)\sum_{r\in\mathbb Z}e^{-r^2\pi^2/(2z^2)}\) after multiplying by \(z\). This yields \(\sum_{j\in\mathbb Z}(1-4j^2z^2)e^{-2j^2z^2}\), the CDF of the bridge range used in REPORT20 and node l-sqrt.

⟨1⟩6. **Static radial range.** Under the matrix coefficients of (10), or with both tests bounded by \(t\), the scaled maximum height tends to zero in the following precise sense. The unnormalized contribution of \(\max y_j<-\delta'\sqrt m\) is at most \(\|t\|_\infty\int_{-\infty}^{-\delta'\sqrt m}t(y)dy\) by the initial test and substochasticity. For \(\max y_j>\delta'\sqrt m\) retain just one \(k\) factor at the offending vertex, including either end, and bound the remaining integral by \(\|t\|_\infty\int t\,dy\) and sum over vertices. This costs \((m+1)e^{-e^{2\delta'\sqrt m}/2}\|t\|_\infty\int t\,dy\) for \(m\ge1\). Both bounds are \(o(m^{-3/2})\). Squeezing the extra-barrier formulas at \(a\pm\delta'\) and using continuity of \(c_a\) therefore gives the same limit with \(D_m\le a\sqrt m\) as with \(\min y_j\ge-a\sqrt m\). This proves the static physical range limit, as well as (13) and the Gaussian energy law without a remaining assumption. The energy/landing dominated convergence in §5 step 5 applies to this range insertion, including thresholds divided by \(\sqrt m\) tending to \(a>0\). It also proves independence of the limiting static range and the limiting energy, since the barrier changes the coefficient at each central energy by the same factor. For later use, the open angular integral with \(W_m\) in REPORT20 (5) has the same continuous range limit in the sense of its \(m^{3/2}\)-scaled mass. Its representation is \(I_m(X)=2Z_E\langle t/(g_E\circ C_s),({\cal Q}_E^m;X)(t/g_E)\rangle_{\Pi_E}\), with the semicolon denoting the path restriction inside the kernel. This follows by the same height integration as in §5 step 3. The endpoint ratios are uniformly continuous in energy at zero in sup norm. In particular the scaled mass of a narrowing range interval about a fixed positive scaled height tends to zero in the iterated limit. This last assertion needs no lower bound for that auxiliary mass.

## 7. The physical moving-width profile

**Statement.** At every fixed \(h>0,\ u,\xi>0\), REPORT20 (17) holds. The ordinary fraction tends to \(F(\xi)\) at \(JT=\exp(\xi s_h\sqrt d)\), \(s_h=2\sqrt{v_h}\). We prove a shallow-range comparison and a deep-range suppression bound in the same angular coordinates. The second uses a free shear at the minimum of the solution. A deterministic lower bound on this shear for each marked path would be false.

⟨1⟩1. **A common parameterization at both widths.** Use the actual real lead columns at energy \(E\) and their resolvents at \(z=E+i\eta\) in the same disorder. In (7),(8) of REPORT20 change \(v_0\) to the same \(\theta_0\) at both widths, using respectively the shifts \(a_l(E)\) and \(\Re a_l(z)\). Then \(p_0=1,\ p_1=\tan\theta_0\) and the interior real recursion is common. Write \(D_i(z)\) for its complex counterpart and \(N_z=\sum_{i=0}^n|D_i(z)|^2+w_l(z)+w_r(z)|D_n(z)|^2\), with \(N_0\) its real counterpart. Denote by \(B_z,B_0\) the multipliers \(R_1^2e^{S_m}/N_z,R_1^2e^{S_m}/N_0\) respectively times the left Gaussian and the final Poisson–Gaussian or real Gaussian of those formulas. Thus, for example,
\[
 p_n^A(E,\eta)=\pi h\lambda_E^m\,\mathbb E_{\rm leads}
 \int d\mu(\theta_0)\ \mathbb E_{P_E,\theta_0}
       \big[g_E(\theta_0)B_z/g_E(\theta_m)\big].                   \tag{14}
\]
The Jacobian and the undoing of the tilt are exactly those in §5 step 2. For both widths \(0\le B_\bullet\le 2M^2 W_m\), \(W_m=e^{S_m}/\sum_{j=0}^m e^{2S_j}\le1\), by the prefix determinant absorption inequality in REPORT20 §4.4 and \(\sum p_i^2\ge R_1^2\sum e^{2S_j}/2\). Finite-volume identities pass to (14) with the full leads by §3 step 5, or by the positive-width resolvent identity followed by finite last-site averaging.

Work first on \(|E|\le1\), which includes all the moving energies \(E=x/\sqrt m\) eventually. Drop the events
\[
 |\cos\theta_0|<n^{-12},\quad |\sin\theta_m|<n^{-12},\quad
 |(v_i-E)/h|\notin[n^{-12},n^{12}]\quad(1\le i<n).
\]
Under \(\mu(d\theta_0)P_E^m\) their union costs at most \(C_5 n^{-11}\) for \(m\ge 18\), with, for example,
\[
 C_5=100(1+B+G_r)(1+hM)(1+\gamma^{-1})
 \left[1+\int D_K(a)(2+|a|)^{3}da\right].
\]
The final angle uses the six-step upper bound \(B\), the initial one is uniform, and each stochastic one-step coefficient has density bounded by \(G_r(2+|a|) h\rho(E+ha)/(2\gamma)\). Integrate at small \(|a|\), and apply the second-moment bound at large \(|a|\), then sum over the \(m\) steps. No rare event in this paragraph is priced after dividing a probability by \(\lambda_E^m\).

⟨1⟩2. **Recovery below twice the range.** Suppose \(w_l(E),w_r(E)\le n^{16}\) and both \(|w(z)-w(E)|\le\epsilon'\) with \(0<\epsilon'<1/10\). Use
\[
 P_*=(2+h+1/h+K)(n+2)^{20},\qquad \Delta=1000\,\eta P_*^{10} e^{2D_m}.
\]
Off the exceptions in step 1, for \(\Delta<1/10\) we claim
\[
                 |B_z-B_0|\le100M^2 W_m(\epsilon'+\sqrt\Delta).    \tag{15}
\]
In fact the real transfer \(T_{ji}\) taking \(u_i=(p_i,p_{i-1})^t\) to \(u_j\), \(1\le i\le j\le n\), satisfies \(\|T_{ji}\|R_i/R_j\le3P_*^2 e^{2D_m}\). In the determinant-one frame \([u_i,Ju_i/R_i^2]\), with \(J\) here the positive quarter turn, each real step is upper triangular unipotent. Its off-diagonal entry has absolute value at most \(\|A_i\|/(R_{i+1}R_i)\) by projection of \(A_iJu_i/R_i^2\) onto \(u_{i+1}\). The entries add. Returning to the original coordinates and multiplying by \(R_i/R_j\) costs at most \(1+R_i^2/R_j^2+R_i^2\sum_{k=i}^{j-1}\|A_k\|/(R_k R_{k+1})\), proving the claim.

The spectral theorem gives \(w(z)\le w(E)\) and \(|a(z)-a(E)|\le\eta w(E)\) by the scalar resolvent difference and Cauchy–Schwarz. This applies to the real limiting column by §3, or first in finite volume and then in its coupled limit. Let \(e_*\) be the maximum norm of the error of the complex two-coordinate solution at frame \(i\), divided by \(R_i\). Initial error is at most \(\eta(1+w_l(E))/h\) and \(R_1\ge1\). Duhamel expansion with real propagators and the complex solution in the forcing term costs \((\eta/h)R_k(1+e_*)\) at step \(k\). \(R_k/R_{k+1}\le\|A_k^{-1}\|\le P_*\). Since \(n,1/h,1+w_l(E)\le P_*\), the relative transfer bound gives \(e_*\le6\eta P_*^5 e^{2D_m}(1+e_*)\), hence \(e_*\le12\eta P_*^5e^{2D_m}\). In particular \(|D_n(z)-p_n|/|p_n|\le P_*e_*\) by the final angle restriction. In the segment norm the relative error is at most \(\sqrt2e_*\) since \(\sum R_i^2\le2\sum p_i^2\). Replace the \(w(E)\)'s in \(N_0\) by the \(w(z)\)'s with relative denominator error at most \(\epsilon'\) since \(p_0^2+p_n^2\le N_0\). The error in the square root on further replacing the real segment and final amplitude by the complex ones is relatively at most \(2P_*e_*\), by the triangle inequality for the direct sum of the segment and the lead contributions.

The last center \(c_z=z+a_r(z)+hD_{n-1}(z)/D_n(z)\) obeys \(|c_z-c_0|\le\eta(1+n^{16})+4hP_*^2e_*\le\Delta\), since \(R_n/|p_n|\le P_*\) and \(P_*e_*<1/2\). This also bounds its Cauchy width. The terminal Gaussian changes by at most \(4M\sqrt\Delta\). For this estimate split the Cauchy convolution at \(\sqrt\Delta\), use its tail \(\le 2\sqrt\Delta/\pi\), and \(\|\rho'\|_\infty\le M\) near the center. The first Gaussian changes by at most \(M\eta n^{16}\). Combining with the preceding denominator estimates and \(R_1^2e^{S_m}/N_0\le2W_m\) proves (15).

For fixed \(E=x/\sqrt m\to0,\eta\to0\) the exceptional lead probability tends to zero at each fixed \(\epsilon'\), by (3) and continuity in probability in §3 step 5. Conditional on either pair of leads, its contribution in the integral is bounded by the unrestricted \(W_m\) comparison, of order \(D m^{-3/2}\) in normalized critical units by REPORT20 (5). Thus discarding bad leads here costs \(o(m^{-3/2})\) in those units. Convergence of the lead norms can be arbitrarily slow for this argument.

⟨1⟩3. **Suppression beyond twice the range.** Let \(T=A_{n-1}\cdots A_1\) be the entire interior real product and \({\cal D}=\sum|D_i(z)|^2\). The suffix-minor proof of REPORT20 (10), before applying the product to the solution, gives \(\|T\|\le (2h/\eta)\sqrt{\cal D}\). To spell out the choice, its four entries up to sign are the normalized continuants on \([1,n-1],[2,n-1],[1,n-2],[2,n-2]\). Their complex versions dominate in absolute value by absorption. Each complex minor on \([k,l]\) is \(hD_{l+1}(z) G^{[0,l]}_{0,k-1}(z)\) up to sign by the cofactor. This prefix carries the complex left shift, and \(|G_{0,k-1}^{[0,l]}|\le1/\eta\) by dissipativity. This proves the claimed norm bound.

In (14) we may discard \(W_m\le n^{-5}\) or \(R_1^2e^{S_m}/{\cal D}\le n^{-5}\) at total cost at most \(3M^2G_r n^{-5}\) before the factor \(\pi h\lambda_E^m\). On the remaining set \(|S_m|,\max S_j\le5\log n\) by the definition of \(W_m\), and \(R_1\le n^{12}\) by step 1. Hence \(\|T\|\le (2h/\eta)n^{17}\). If \(D_m\ge H_*\), choose a consecutive triple of steps with boundary indices \(k,k+3\) enclosing an index of the minimum (there is at least one such triple for every minimum). On the good coefficient set,
\[
 S_k,S_{k+3}\le 5\log n-H_*+3\log(2+n^{12}).
\]
Use a union bound over the at most \(n\) possible triples. Write \(T=T_R X T_L\) for the prefix, triple and suffix in propagation order from right to left in this product (\(T_L\) acts first). In the coordinates of §6 step 1 for the triple at incoming direction \(e\), fix the oriented outgoing unit vector \(e'\), its log stretch \(u\), and all other coefficients. Varying the shear \(z'\) in the second output column makes \(T\) an affine function whose rank-one derivative has norm
\[
 \|T_R e'\|\,\|e_\perp^t T_L\|
       = e^{S_m-S_{k+3}-S_k}.
\]
Indeed \(T_L\) sends the original unit input to \(e^{S_k}e\) up to sign. Its determinant is one, so the component of its second column perpendicular to \(e\) has absolute value \(e^{-S_k}\) in the original orthonormal input basis. All three heights in this formula are fixed when the shear varies. Intersecting the line with the operator-norm ball of radius \((2h/\eta)n^{17}\) therefore leaves a set of shear values of diameter at most \(4h\eta^{-1}n^{32}(2+n^{12})^6e^{-2H_*}\) whenever those heights obey the restrictions. This is the second power of the depth that a pointwise lower bound using the primary solution alone loses.

The conditional stochastic three-step measure on the good coefficient set has density at most \(G_r(hM)^3 n^{12}/(2\gamma)^3\) relative to \(d\arg(e')\,du\,dz'\). This is the three-step Haar formula of §6 step 1 with \(|b'|\ge n^{-12}\), since the \(e^u\) Jacobian cancels the inverse stretch. The suffix has conditional stochastic law depending only on the outgoing projective angle. Sample it at fixed \(e'\), independently of \(z'\). The integral over \(u\) has length at most \(6\log(2+n^{12})\). Thus the stochastic mass of the remaining deep paths is at most
\[
 48\pi h\,G_r(hM)^3(2\gamma)^{-3}\,
      n^{45}(2+n^{12})^6\log(2+n^{12})\,\eta^{-1}e^{-2H_*}.
\]
This bound integrates over an unrestricted stochastic prefix and counts every possible triple. Its use of the shear never conditions the three internal coefficients on a null event. It integrates a density on an explicit chart. Multiplication by \(2M^2G_r\) bounds the remaining normalized integrand. In particular at \(\log(1/\eta)/\sqrt m\to2a>0\), the contribution of \(D_m\ge (a+\delta')\sqrt m\) is \(o(\lambda_E^m m^{-3/2})\) for every fixed \(\delta'>0\), including all the discarded angular and coefficient costs of step 1.

⟨1⟩4. **Squeeze, then integrate the energy.** At fixed \(x\), \(E=x/\sqrt m\), let \(\log(1/\eta)/\sqrt m\to2a>0\). Through \(D_m\le(a-\delta')\sqrt m\), \(0<\delta'<a\), (15) makes the normalized Abel site density differ from its corresponding static contribution by at most a constant times \(\epsilon'\) after scaling by \(m^{3/2}/\lambda_E^m\), in the limit superior. Here \(\Delta\to0\) uniformly on this region. Step 2 bounds the lead exceptions, and step 1 bounds the other exceptions. Sending \(\epsilon'\downarrow0\) removes this cost. The deep part tends to zero by step 3. On the intervening band use \(B_z\le2M^2W_m\). By §6 step 6 its scaled contribution tends to zero as \(\delta'\downarrow0\). The same static calculation with (10) gives
\[
 \lim_{m\to\infty}\frac{m^{3/2}p_{m+1}^A(x/\sqrt m,\eta)}
                              {\lambda_{x/\sqrt m}^{\,m}}
 =4\pi h Z_0\,c_\infty\langle C_s a_0,H\rangle_{\Pi_0}^{\,2}
           F(a/\sqrt{v_h}).                                       \tag{16}
\]
This proof only requires \(|E|\le1\) eventually in the pointwise calculation.

At \(\eta=u h e^{-\xi s_h\sqrt d}/2\), every fixed excess landing \(n-d\) has \(a=\xi\sqrt{v_h}\). On \(|E|\le K\) the unrestricted static angular bound \(V\lambda_E^m n^{-3/2}\) also holds at all positive widths by (14). Hence the energy and landing dominators in §5 step 5 apply to (16). On \(K<|E|\le d\), the total cost is \(4\pi hM^2 d(\gamma/2)^{d-3}/(1-\gamma/2)\). On \(|E|>d\) it is at most \(2d(C_*/\sqrt d)^{2d}/(\pi\eta)\) by REPORT20 §4 step 6. Both are negligible relative to (6), since \(\log(1/\eta)=O(\sqrt d)\). Thus \(Q_d^A(\eta)/Q_d(\infty)\to F(\xi)\) for every fixed \(u,\xi>0\). This is exactly the missing estimate in REPORT20 (17).

⟨1⟩5. **Ordinary windows and crossings.** The Laplace uniqueness argument of \`u-riccati\` (c), checked in REVIEW20 statement 3, now gives the same limit for the ordinary fraction. All estimates above hold also along any sequence \(\xi_d\to\xi>0\), since (16) took an arbitrary such sequence of widths and the energy-tail cost uses only an upper bound on \(\log(1/\eta)/\sqrt d\). The Laplace argument therefore applies along these sequences too, with the same arbitrary fixed multiplier \(u\). In conjunction with (4)–(5) this gives
\[
                 \frac{\log(JT_f(d))}{s_h\sqrt d}\ \longrightarrow\ F^{-1}(f).
\]
In detail, the scaled first times lie eventually in a compact subinterval of \((0,\infty)\) by §4. Along any convergent subsequence of them the ordinary fraction is \(f\) by continuity at the crossing, so \(F\) takes value \(f\) at its limit point. The Brownian range CDF is continuous and strictly increasing on \((0,\infty)\). The series in §6 gives continuity. For strict increase, every open range interval has positive probability since a Brownian bridge has positive probability in a uniform tube about a piecewise linear bridge of any prescribed positive range. For the latter property one may prescribe finitely many partition values in small intervals using their positive Gaussian density, and keep each intervening bridge in a tube of positive width with positive probability by the Dirichlet interval heat kernel. This proves uniqueness of the subsequential limit.

## 8. Checks

1. The script below checks the polynomial Jacobian of the three-coefficient chart, all 78 distinct endpoint pairs on a rational 13-site interval with its actual Schur shifts, the doubled two-lead denominator (9), and the rank-one shear derivative with fixed input and output directions. The endpoint entries use exact rational inverses. The two Jacobians use symbolic algebra. These test identities only. From the project root run

   ~~~sh
   OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 theory/large_t/scratch27/check.py
   ~~~

   The run passed all four checks. [Exact check script](scratch27/check.py)
2. At \(m=0\) the cylinder integral for the two bare tests \(t\) equals \(\int e^{2y-e^{2y}}dy=1/2\), reproducing the factor \(W_0/2\) used in (11). The finite barrier series at \(a\to\infty\) has ratio to the half-line coefficient tending to one by the Poisson formula in §6. At finite \(a\) it gives precisely the convention \(a/\sqrt{v_h}\). For the energy contribution, the integral of the limiting Gaussian is \(\sqrt{2\pi/\kappa_h}\). Multiplying it by the half-line heat-kernel coefficient cancels \(\sqrt{2\pi}\), giving the factor \(2/(v_h^{3/2}\sqrt{\kappa_h})\) in (13).
3. At the benchmark \(h=1000/2309\), \(x=k_*^2/(2h^2)>1/700\) by \(\pi>3,\ 2309/1000>23/10\). Therefore the elementary contraction in (1) already gives \(1-\beta\ge1-b\ge x/[16(1+x)]>1/11216\). This checks strict contraction at the requested ratio by rational inequalities.
4. As a check on the order of the limits, the scale of the time threshold is twice the scale of the static excursion depth in (16). Together with \(s_h/\log(1/h)\to2/\sqrt3\) from REVIEW20 statement 5 this gives the same rescaling of \(F\) as in the separate joint window of node u-strong. This comparison asserts no uniform approximation in the two parameters.

## 9. What failed and what takes its place

Averaging the discrete mark over cyclic cuts gives a height-dependent weight even when the total displacement is zero. It gives the integrable upper bound for the Green series (11) via REPORT20 (5). To identify the limiting law one can keep the full mark, integrate a common height shift, and put the open endpoints and both lead norms into the two tests (8). Under the resulting path measure the interior has a soft upper absorbing boundary. On a long middle interval the free bridge between two negative heights detects this boundary. The two short end intervals carry finite first moments. Imposing a second boundary changes the middle heat kernel and leaves the limiting end moments the same. This accounts for the static range CDF. At positive width a single trajectory bounds only one column of the real transfer. The conditional three-step density bounds the probability that the other column cancels the growth caused by a deep minimum. This supplies the opposite comparison to (15).

**Finite-width strips and the square.** For \(W=1\) the conclusions above apply. For fixed open \(W\ge2\), REVIEW21 certifies existence of a positive plateau rate and an \(O_{W,h,f}(\sqrt{d\log(d+1)})\) upper bound for the first log crossing. Its matching lower exponent is open. The scalar determinant cofactor, the boundary pairings in (10), and the one-dimensional free shear in §7 use a two-component transfer. REVIEW21's ladder example allows growth in a transverse direction while the marked trajectory stays bounded. On the square, node u-obstruction also exhibits induced off-diagonal couplings after eliminating off-axis sites. Thus this argument yields no sharp prefactor or range profile for either wider strips or the square.

## 10. What to do next

1. **Quantitative accuracy of the profile.** The explicit distance in (5) controls scale bounds. The sharp equivalents use convergence of the middle bridge and successive removal of the boundary arcs. A useful next calculation would give a single error bar as a function of distance for (13) and (16). Subjective odds 75% for a power-law error at each fixed \(h\) with very large constants. No such error rate is asserted here.
2. **Evaluation of the prefactor.** The tail of (11) and the finite-lead error in §3 control two truncations analytically. An interval evaluation also needs the angular eigenfunction, the energy curvature, and quadrature for the finite iterates. Subjective odds 65% that a useful numerical enclosure of \(\mathfrak c_{1000/2309}\) is accessible with more economical truncation bounds.

**Sources and reading level.** Project proof inputs are located at their use, including the repairs in REVIEW16 and REVIEW20. For the one-paragraph strip comparison we used the corresponding verdicts in REVIEW21. For literature orientation, Grama, Lauvergnat and Le Page treat conditioned local limits for walks defined on finite Markov chains. Their abstract was consulted. The conditioned estimate on the continuous angular state space with soft killing in §6 is derived here. [Grama, Lauvergnat and Le Page, *Conditioned local limit theorems for random walks defined on finite Markov chains*](https://arxiv.org/abs/1707.06129)
