# Report 55. Wave-packet launches and smooth escape detectors

Proofs are submitted for checking by a referee of a different model. **PROVED** means a proof is supplied below. The accepted project record is identified separately by node ID.

## 1. Summary

1. **PROVED / FALSE.** The averaged launch-energy variance is \(\operatorname{Var}_{\psi}(H_0)+\sigma^2\) for any deterministic normalized launch. The \(\sigma^2\sum_x|\psi(x)|^4\) term instead gives the disorder variance of its mean. Exact discrete Gaussian packet constants, full spectral support and a uniform effect error \(\sqrt\epsilon\) for discarding mean spectral weight \(\epsilon\) and renormalizing are in §3.1.
2. **PROVED.** Two-point launch amplitudes determine the coherent packet output, and covariance reduces the relative launch displacements. Compact detectors have an ordinary-time limit even at the benchmark. The finite-time residual and patch bounds extend to packets with explicit error and cost factors. For a diagonal payoff the time Lipschitz bound is \(4J\operatorname{Lip}_1(f)\). The resonant pair mark is given by (6) and its proof.
3. **PROVED / NUMERICS.** The positive-height resolvent gives a Lorentzian energy selector and a direction-specific exterior residual enclosure. At \(b/J=0.03\), 8 point-launch fields required mean diamond stop radii \(73.0(2.6)\), \(43.0(3.5)\), and \(20.0(0.0)\) at \(E/J=0,4,8\) for a quenched normalized shape width \(0.01\). Open squares through side 81 give small sampled patch changes at that height. Neither measurement is a zero-height estimate. The finite-query quenched plateau obstruction survives smearing.
4. **NUMERICS.** At \(\sigma/J=2.309\), the 24 side-69 fields give centre-window weights \(0.488(56)\) for the point, \(0.119(4)\) for a width-four rest packet, and \(0.661(6)\) for its centre carrier. The paired \(B_{10}\) plateau changes from side 41 to 69 are \(0.077(11),0.028(3),0.096(3)\) respectively. The smooth changes are \(0.057(8),0.020(2),0.067(2)\). The direct energy decomposition assigns most point/centre patch drift to the centre, and for rest launches the shoulders are also important. The grid through \(Jt=8192\) shows a long approach and does not resolve a permanent \(0.01\) time.
5. **PROVED / NUMERICS.** At fixed \(\Gamma=(\sigma/J)w\), the scalar energy counterterm cancels from the channel while the scaled rest-launch variance grows as \(\Gamma^2 w^2+O(1)\). A fixed hopping-scale upper-energy sector has weight of order \(w^{-2}\) with explicit two-sided bounds. Across 32 paired continuum draws, the largest smooth-payoff differences between widths 4 and 8 are about \(0.003\)–\(0.008\) for \(\Gamma\le2\), and reach \(0.029(12)\) at \(\Gamma=4\).
6. **PROVED.** The existing strong-disorder nodes supply no energy window at \(\sigma/J=2.309\). The far-energy criterion (11) gives exponential fractional moments for \(|E|\ge16J\) and the dynamical bound (12). Each launch puts less than \(2.74\cdot10^{-6}\) of its weight there, so omitting the sector costs at most \(0.00166\) for a bounded effect uniformly in time. The remaining sector still controls the benchmark.
7. **ESTIMATE.** Propose an all-time width-\(0.01\) certificate for mode-matched Gaussian return (25% odds) and for the width-four rest packet with a smooth escape detector (10%). Both retain the averaged channel and its late-time problem.

## 2. Notation

\(H=H_0+\sigma\operatorname{diag}(v)\), \(H_0=-JA\), with iid \(N(0,1)\) variables, \(J>0\), \(\sigma>0\), and \(U_t=e^{-itH}\). \(B_R=\{x:|x|_\infty\le R\}\) is the dictionary's square. Energies and rates are physical unless units are specified. An effect satisfies \(0\le D\le I\).

| Notation | Use here and relation to dictionary-body.tex |
|---|---|
| \(\psi,\ \mu_{v,\psi},\ \bar\mu_\psi\) | Deterministic unit launch, its quenched spectral probability, its Gaussian average. The bar on this spectral measure denotes disorder averaging. |
| \(w,k_0,\Gamma,a,\tau\) | Packet width in sites, carrier momentum, \((\sigma/J)w\), lattice spacing, and \(Jt/w^2\). The finite-time nodes use \(w\) for the disorder ratio. We write that ratio out. \(a,b\) also serve as site indices in §3.2 and §3.3. |
| \(D_f,\ S_{\psi,f}(t)\) | Multiplication by the payoff \(f\), and \(\mathbb E\langle U_t\psi,D_f U_t\psi\rangle\). \(A\) still means adjacency. \(P_R\) is \(S_{\delta_o,1_{B_R^c}}\). |
| \(\mathcal K_t(x;a,b)\), \(g\) | Two-launch density kernel and spectral gap. In §3.5 \(g\) is the physical white-noise covariance strength. |
| \(\Pi_{\psi,f}^{(L)},\ T_{.01}^{\rm grid}\) | Open-square diagonal-ensemble value at side \(L\) and last-exit diagnostic on the specified grid. The unqualified plateau is the Cesàro limit. |
| \(G(E+i\eta),E_0,\zeta\) | Physical resolvent \((H-E-i\eta)^{-1}\), sufficient far-energy cutoff, and a conditional scalar pole. \(M=(2\pi)^{-1/2}\), \(h=J/\sigma\) retain dictionary meanings. |

## 3. Proofs

### 3.1. The energy of a deterministic launch

**Statement.** For every deterministic unit \(\psi\), define \(m_0=\langle\psi,H_0\psi\rangle\), \(V_0=\|(H_0-m_0)\psi\|^2\), \(p_x=|\psi(x)|^2\), and \(I_4=\sum_x p_x^2\). Write \(V_v=\operatorname{diag}(v)\) and \(\xi_v=\sum_x p_xv_x\). Almost surely,
\[
\begin{aligned}
m_v&=m_0+\sigma\xi_v,\qquad
\operatorname{Var}_{\mu_{v,\psi}} H
=\|(H_0-m_0)\psi+\sigma(V_v-\xi_v)\psi\|^2,\\
\mathbb E\,m_v&=m_0,\quad\operatorname{Var}_v m_v=\sigma^2 I_4,\quad
\mathbb E\operatorname{Var}_{\mu_{v,\psi}}H=V_0+\sigma^2(1-I_4),\\
\operatorname{Var}_{\bar\mu_\psi} H&=V_0+\sigma^2 .
\end{aligned}                                                    \tag{1}
\]
On the plane \(\bar\mu_{\delta_o}\) is the averaged density-of-states measure. All launches obey
\[
 \bar\mu_\psi\{|E|\ge r\}\le 2\exp[-(r-4J)^2/(2\sigma^2)]\qquad (r>4J).       \tag{2}
\]
If a deterministic interval \(I\) omits mean spectral mass \(\epsilon=\bar\mu_\psi(I^c)\), the annealed output of the normalized, realization-dependent band projection differs from the original output by at most \(2\sqrt\epsilon\) in trace norm, uniformly in time. For an effect the error is at most \(\sqrt\epsilon\).

**⟨1⟩1. Domain, conservation and variance.** Tonelli gives \(\mathbb E\|V_v\psi\|^2=1\), so \(\psi\) is in the domain of the self-adjoint sum almost surely. The spectral theorem gives the mean and squared centered norm of this vector and conservation under \(U_t\), which commutes with spectral projections. For every real \(c\), the cross term in \(\|(H-c)\psi\|^2\) has zero expectation by centering and Cauchy–Schwarz, so \(\mathbb E\|(H-c)\psi\|^2=\|(H_0-c)\psi\|^2+\sigma^2\). Independence gives \(\mathbb E\xi_v^2=I_4\) and \(\mathbb E\|(V_v-\xi_v)\psi\|^2=1-I_4\). The cross term of the quenched centered squared norm again has zero expectation. Adding the variance of the conditional mean gives the last line of (1). Translation invariance identifies the averaged site spectral measure with the trace per site. For the point launch on the plane \(V_0=4J^2\), \(m_0=0\), and the quenched variance is \(4J^2\) for every \(v\).

**⟨1⟩2. Exact packet constants.** On the plane put
\[
 \psi_{w,k_0}(x)=\frac{\exp[-|x|_2^2/(4w^2)+ik_0\cdot x]}{Z_w(0)},\qquad
 Z_w(u)=\sum_{n\in\mathbb Z} e^{-(n-u)^2/(2w^2)},\qquad
 c_j=e^{-j^2/(8w^2)}\,Z_w(j/2)/Z_w(0).
\]
Completing the square gives the one-dimensional overlap \(c_j\) for a translation by \(j\) after removing the carrier. Each direction is a tensor factor. Squaring the sum of the two opposite shifts produces \(2+2c_2\cos(2k_{0,i})\) in direction \(i\). Cross-direction terms factor and cancel in the variance. Thus
\[
\begin{split}
 m_0/J&=-2c_1(\cos k_{0,1}+\cos k_{0,2}),\\
 V_0/J^2&=\sum_{i=1}^2\left[2+2c_2\cos(2k_{0,i})-4c_1^2\cos^2 k_{0,i}\right],\\
 I_4&=\big[Z_{w/\sqrt2}(0)/Z_w(0)^2\big]^2 .
\end{split}                                                       \tag{3}
\]
The Poisson formula \(Z_w(u)=\sqrt{2\pi}w[1+2\sum_{m\ge1}e^{-2\pi^2 w^2m^2}\cos(2\pi mu)]\) follows by integrating the Fourier coefficients of the periodic sum. Their absolute remainder after \(m=0\) is at most \(2e^{-2\pi^2 w^2}/(1-e^{-2\pi^2 w^2})\) relative to \(\sqrt{2\pi}w\). This gives \(I_4\sim1/(4\pi w^2)\) and the standard deviation of \(m_v\sim \sigma/(2\sqrt\pi w)\). At rest \(V_0/J^2=4(1+c_2-2c_1^2)\sim1/(4w^4)\). At the carrier \((\pi/2,\pi/2)\), \(m_0=0\) and \(V_0/J^2=4(1-c_2)\sim2/w^2\). The centre carrier matters: \((0,\pi)\) has a different kinetic variance.

**⟨1⟩3. Energy concentration.** In a finite induced patch, expand \(e^{uH}\) about its diagonal for real \(u\). In a hopping word of length \(n\), the fractions of the time \(|u|\) spent at sites are nonnegative and total one. Therefore the Gaussian exponential average is at most \(e^{\sigma^2u^2/2}\). The time simplex has volume \(|u|^n/n!\). For the vector \(|\psi|\), summing endpoint weights over all length-\(n\) walks gives \(\langle|\psi|,A^n|\psi|\rangle\le4^n\). Summing absolute values yields \(\int e^{uE}\bar\mu_\psi(dE)\le e^{4J|u|+\sigma^2u^2/2}\). On the plane, approximate by open squares and truncated normalized launches. The extended patch Hamiltonians agree eventually on each finite-support vector of the core, so their resolvents converge strongly by applying them first to the range of \(H-i\) on the core and then using their norm bound. Compactly supported continuous spectral tests converge by the continuous functional calculus, hence so do their disorder averages. Test with nonnegative continuous cutoffs of the exponential increasing to the full exponential to retain the same upper bound. Markov's inequality at \(u=\pm(r-4J)/\sigma^2\) gives (2). Chebyshev gives \(\epsilon\le\min(1,(V_0+\sigma^2)/d_E^2)\) for \(I=[m_0-d_E,m_0+d_E]\). Per field it gives \(\mu_{v,\psi}\{|E-m_v|>d_E\}\le\operatorname{Var}_{\mu_{v,\psi}}H/d_E^2\).

**⟨1⟩4. Window error.** If \(p=\mu_{v,\psi}(I^c)\), the overlap squared of \(\psi\) with its normalized projection is \(1-p\). The difference of their pure density matrices in their two-dimensional span has trace zero and eigenvalues \(\pm\sqrt p\). For \(p=1\) use any normalized fallback and the bound \(2\). Unitary invariance and Jensen's inequality give the averaged bounds. If the projection is kept unnormalized, the trace error is \(\sqrt{4p-3p^2}\) in each realization. Its difference matrix has trace \(p\) and determinant \(-p(1-p)\), so any effect has error at most \((p+\sqrt{4p-3p^2})/2\le p+\sqrt p\). For an effect commuting with the spectral projection the cross term vanishes and the omission costs at most \(p\). In a finite patch the averaged spectral law has strictly positive density on all of \(\mathbb R\), by convolution with the independent mean of the physical diagonals, which is \(N(0,\sigma^2/N)\). A finite energy window is a controlled approximation only.

**⟨1⟩5. Full support on the plane.** For any nonempty interval \((e-r,e+r)\) and any deterministic \(\psi\), choose \(x\) with \(m=|\psi(x)|>0\). Set \(\beta=\min(m/16,mr/(64J))\), \(d_0=mr/16\), and \(\phi=\delta_x+\beta\sum_{y\sim x}\delta_y\). Require the five physical potentials to lie within \(d_0\) of the values \(e+4J\beta\) at \(x\) and \(e+J/\beta\) at its neighbours. This event has strictly positive probability, with lower bound the product of \(2d_0(M/\sigma)e^{-(|V_*|+d_0)^2/(2\sigma^2)}\) over the five targets \(V_*\). At the target values the residual \((H-e)\phi\) cancels at \(x\) and its four neighbours because those neighbours share no edges. The remaining residual has norm at most \(8J\beta\) by the hopping norm and the norm \(2\beta\) of the neighbour vector. Perturbing the five fields costs at most \(d_0\|\phi\|\), with \(\|\phi\|<2\). Thus \(\|(1-P_I)\phi\|\le (8J\beta+d_0\|\phi\|)/r\le m/4\). Since \(|\langle\psi,\phi\rangle|\ge m-2\beta\ge7m/8\), Cauchy–Schwarz gives \(\bar\mu_\psi(I)\ge(m^2/16)\Pr(\text{event})>0\). This establishes full support, including arbitrarily far energies, for every deterministic unit launch on the plane.

### 3.2. Two-point launches, qualitative plateaus and certificates

**Statement.** A packet with \(\psi\in\ell^1\) obeys
\[
 p_{\psi,t}(x)=\sum_{a,b}\psi(a)\overline{\psi(b)}\mathcal K_t(x;a,b),\qquad
 \mathcal K_t(x;a,b)=\mathbb E[U_t(x,a)\overline{U_t(x,b)}]
                   =\mathcal K_t(x-b;a-b,o).                      \tag{4}
\]
For every \(\ell^2\) unit launch the expansion also converges in \(\ell^1\) of landings when taken via square truncation of the vector. The ordinary-time limit for a diagonal compact payoff \(f\) exists and equals \(\mathbb E\sum_E \langle P_{\{E\}}\psi,D_f P_{\{E\}}\psi\rangle\). For \(f=c+\text{compact}\) add the constant \(c\). No spectral-type assumption is needed.

**⟨1⟩1. Covariance and an operational kernel.** Expand the squared amplitude at \(x\), then shift both launch sites and the landing by \(b\) using invariance of the Gaussian law. The absolute sum over landings of each \(\mathcal K_t(\cdot;a,b)\) is at most one by Cauchy–Schwarz and unitarity, so for \(\ell^1\) launches the series is absolute in \(\ell^1\). For general launches use normalized finite projections and the pure-state estimate of §3.1, which bounds the landing total variation uniformly in time. The diagonal columns give exactly a classical mixture of translated point laws. They give no off-diagonal entries by covariance alone. Already the derivative at \(t=0\) is \(2\operatorname{Re}(\overline{\psi(x)}(-iH_0\psi)(x))\), since the diagonal contribution is purely imaginary. The states \((\delta_o\pm i\delta_{e_1})/\sqrt2\) have identical populations and opposite derivatives of magnitude \(J\) at \(o\).

**⟨1⟩2. Momentum transfer.** In the Fourier transform with Haar probability measure the input kernel is \(\hat\psi(k)\overline{\hat\psi(k-q)}\). Simultaneous translations multiply it by \(e^{-iq\cdot b}\). Since the channel commutes with those translations, it also commutes with each indicator in \(q\): first with trigonometric multipliers, then with continuous ones by uniform approximation, then with interval and Borel indicators by bounded strong limits on Hilbert–Schmidt kernels. For the Gaussian, (3) and Plancherel give \(\int 4\sum_i\sin^2((k_i-k_{0,i})/2)|\hat\psi(k)|^2\,dk=4(1-c_1)\). On the torus the integrand multiplier is at least \(4\,\operatorname{dist}(k,k_0)^2/\pi^2\) using principal representatives and the Euclidean torus metric. Thus the squared norm outside radius \(r\) is at most \(\min(1,\pi^2(1-c_1)/r^2)\). Projecting and renormalizing in momentum costs the square root of that number for any output effect. The projected input has transfer \(|q|\le2r\) and the channel preserves that support. This statement concerns input momentum and transfer. Individual output momenta can scatter far from the carrier. The full block analysis is the topic of the concurrent REPORT53.

**⟨1⟩3. Ordinary-time limits for compact readouts.** Write \(\omega_{x\psi}(I)=\langle\delta_x,P_I\psi\rangle\). Relative to \(\mu_x+\mu_{v,\psi}\) its total variation density is at most the geometric mean of the two diagonal densities. This follows by testing every rational complex linear combination of the two vectors in the \(2\times2\) matrix of spectral measures, which makes the matrix of densities positive almost everywhere. On the pullback of a gap set \(I\) under \(E'-E\), Cauchy–Schwarz over both energies and the field bounds the variation of the averaged gap law of \(|U_t\psi(x)|^2\) by \(\sqrt{\mathcal R_x(I)\mathcal R_\psi(I)}\le\sqrt{\mathcal R_x(I)}\). Here \(\mathcal R\) is the pushforward of the averaged product of the associated diagonal probability with itself, with physical rather than \(\sigma\)-scaled energies. Thus p-gap-measure (c) gives an \(L^1\) density off zero. Fubini identifies the atom with \(\mathbb E\sum_E|\langle\delta_x,P_{\{E\}}\psi\rangle|^2\), because the diagonal of the product of two finite measures sees only their common atoms. The Fourier transform of the \(L^1\) part vanishes by approximation with step functions, as in p-pointwise. Its gap translation also gives the bound \(\tfrac12\|\psi_{\rm gap}(\cdot+\pi/t)-\psi_{\rm gap}\|_1\) for the correction at a single landing. Sum over finitely many landings, then approximate a compact diagonal detector in operator norm. The uniform error is at most the discarded supremum both for the instantaneous expectation and for the sum over atoms (total projected norm squared at most one). For the identity part use unitarity. This supplies a plateau for both sharp escapes and the bounded smooth detector here. For the unbounded second moment there is no such uniform approximation in time.

**⟨1⟩4. Direct finite-time transfer of the certified method.** Use the product Gaussian Hilbert space of ft-certificate (a), now with the deterministic vector \(\psi\) in the zeroth Hermite space. With dimensionless time \(z=Jt\), a piecewise differentiable finite trial \(p\) and the actual skew-adjoint generator \(\mathcal A\), put
\[
 e(z)=\|\psi-p(0)\|+\int_0^z\|\mathcal A p-p'\|\,du .
\]
This is an error bound by differentiating \(e^{(z-u)\mathcal A}p(u)\) on each cell and using continuity at joins. For the expectation of \(D_f\) the error of the trial quadratic payoff is at most \(\|D_f\|(2e+e^2)\), using \(\|U_t\psi\|=1\) and expansion about the true state. For a normalized trial and an effect the error is at most the state distance by the pure-state bound. All this holds with complex input. For ft-certificate (b)–(d), initialize every retained zeroth-chaos key occupied by the packet and charge the initial norm error in each metric. The same residual proof works with real and imaginary parts, charging both coefficient roundings, and the same backward pairing uses the new payoff times the new trial. Reflections can be retained when the launch is in the corresponding invariant subspace (rest at the origin is). The union bound of (d) must use both coordinate barriers when the two tails are unequal. One may use a bounded diagonal payoff directly or sum certified signed shell contributions. The published escape endpoints and the old backward tests do not supply those computations.

**⟨1⟩5. What can be reused.** A certified amplitude trial \(p_o(v,x)\) can be translated with its Hermite labels, by \(p_a(v,x)=p_o(\theta_a v,x-a)\), \((\theta_a v)_y=v_{a+y}\). On the same field combine \(\sum_{a\in B_b}\psi(a)p_a\) coherently. If the original trial has common identity-metric error \(\delta\), this sum costs at most \(\|\psi 1_{B_b}\|_1\delta+\|\psi 1_{B_b^c}\|_2\) in state norm. A square-truncated normalized input separately costs at most \(\|\psi 1_{B_b^c}\|_2\) for effects by §3.1. A direct pair-kernel implementation needs at most \((4b+1)^2\) distinct relative displacements and all their shifted readouts, with triangle-inequality amplification at most \(\|\psi 1_{B_b}\|_1^2\) for uniform pair errors. Thus point probabilities and stored shell masses lack the necessary same-field amplitude inner products. For fc-budget, the published \(f_{216}(m)\) controls coordinate displacement of a point. By translated columns,
\[
 \left(\operatorname{mean}\mathbb E\|X_jU_t\psi\|^2\right)^{1/2}
 \le \|X_j\psi\|+\|\psi\|_1\sqrt{f_{216}(m)},\qquad m=\operatorname{mean}(Jt)^2 .
\]
Here the “mean” is any probability mixture of times covered by fc-budget (also with its charged pause convention). Expand \(X_jU_t\psi=U_tX_j\psi+[X_j,U_t]\psi\), and use Minkowski in the joint time–space–disorder norm for the sum of translated point commutators. This is a safe budget for the charged continuation of ft-certificate (e), generally a much larger budget than the packet's actual moment. The published fc-curve endpoint \(0.009961368\) through \(Jt=4.700\) is for \(\delta_o\) and its square.

**⟨1⟩6. The cost and unbounded readout.** For a launch supported in \(B_b\), compare the plane with the open \(B_L\), \(L>b\), on the same field. In the interaction picture all terms of hopping degree \(<L-b+1\) coincide on this vector. Each omitted series tail in state norm is at most \(\sum_{m\ge L-b+1}(4J|t|)^m/m!\) since the hopping norm is at most \(4J\). The sum of the two tails bounds the plane-to-patch error. A sharper option using mm-forgetting (c)(ii) is \(2\sqrt2\|\psi\|_1(J|t|)^{L-b+1}/(L-b+1)!\): treat each launch separately, bound the norm on the four faces by \(2(Js)^{L-b}/(L-b)!\), and integrate the outward coupling of norm at most \(\sqrt2 J\) (each outer site hits at most one inside, each inside at most two outside). The tensor cubature of ft-costs (c) then costs \(m^{(2L+1)^2}\) midpoints, with the same \(18(\sigma/J)JT/m\) midpoint error for any effect. The same node's Dyson remainder and bridge-mode cutoff are channel-wide, hence unchanged by any normalized input. The Hermite storage costs of (f) apply to the rebuilt active list with at most six edges per key, or to the union of translated lists, whose size is at most \(|B_b|\) times that of one list before coalescence. The growth of the selected list with time is unknown. To certify the second moment through a finite horizon, first truncate the detector at radius \(L'\). For any \(\alpha>0\),
\[
 \mathbb E\sum_{|x|_\infty>L'} |x|_2^2|U_t\psi(x)|^2
 \le \frac{8e^{-\alpha L'}}{e^2\alpha^2}\,
       e^{8J|t|(e^\alpha-1)}\|e^{\alpha|x|_\infty}\psi\|^2.         \tag{5}
\]
Conjugate the evolution with \(e^{\alpha\min(|x|_\infty,n)}\). The diagonal is unchanged and the hopping perturbation has row and column absolute sums at most \(4J(e^\alpha-1)\). Duhamel and Gronwall give the stated bound on the weighted state norm before squaring. Increase \(n\) by monotone convergence and use \(2r^2 e^{-2\alpha r}\le 8e^{-\alpha L'}/(e^2\alpha^2)\) for \(r>L'\). With the bounded truncation the preceding residual bounds apply. This is a finite-time construction with a growing horizon cost.

**⟨1⟩7. Compact operator detectors and a positive return gap law.** For sites \(a,b\), the pushforward of \(\mathbb E(\mu_a\otimes\mu_b)\) by the gap map is absolutely continuous off zero. Work in \(\sigma\)-units and a finite patch. For simple eigenvalues \(e_j,e_k\), put \(W=m_j(a)m_k(b)\), \(W'=m_j(b)m_k(a)\) with \(m_j(x)=|u_j(x)|^2\). On \(W'\ge W/2\), the sum of \(W\) over a gap set \(I\) is bounded in expectation by \(\sqrt{2\mathcal R_a(I)\mathcal R_b(I)}\), since \(W^2\le2WW'\) and \(WW'=m_j(a)m_k(a)m_j(b)m_k(b)\). On \(W'<W/2\), the two-site gap-coordinate Jacobian for \((v_a,v_b)\mapsto(e_j,e_k)\) is \(|W-W'|\ge W/2\). In the region \(|e_j|\le K\) the area of its image for \(e_k-e_j\in I\) is at most \(2K|I|\). The multiplicity-two change of variables from p-gap-measure proof step 7 applies to these two sites, since it uses only the two affine diagonal parameters. The contribution is at most \(8KM^2|I|\). The \(|e_j|>K\) cost is at most \((1+4h^2)/K^2\) by the site spectral second moment. If \(a=b\) use the return law directly. These bounds are uniform in the patch. For an open set \(I\) separated from zero, its mixed gap mass in the plane is bounded by the liminf of its patch masses by weak convergence of the two-energy products, as in p-gap-measure step 8. Cover a compact null set away from zero with such open sets of arbitrarily small Lebesgue measure. First apply (3) of that node to \(\mathcal R_a,\mathcal R_b\) for any sufficiently large \(n\), then take length to zero, \(K\to\infty\), and \(n\to\infty\). Inner regularity proves the assertion. For finite-support \(\phi,\psi\), the total variation of \(\omega_{\phi\psi}(dE)=\langle\phi,P(dE)\psi\rangle\) is dominated by \(\sum_{a,b}|\phi(a)\psi(b)|(\mu_a+\mu_b)/2\) by spectral Cauchy–Schwarz, so its two-energy variation is dominated by a finite sum of mixed site products. Its gap transform has an ordinary-time limit equal to the diagonal atom by the same \(L^1\) argument as step 3. In particular every finite-support rank-one effect has the limit for finite-support inputs. Approximating both vectors in norm gives the result for all rank-one effects and unit launches, and operator-norm approximation gives it for compact self-adjoint effects. In the matched return case \(\phi=\psi\) the gap measure is positive, symmetric, and has total mass one. Its zero atom is \(\mathbb E\sum_E\mu_{v,\psi}(\{E\})^2\).

For this matched return, \(\int g^2\,d\mathcal R_\psi=2\mathbb E\operatorname{Var}_{\mu_{v,\psi}} H=2[V_0+\sigma^2(1-I_4)]\) in physical units, by expanding the square of the difference of two energy draws in the same field. In particular \(1-S_{\psi,|\psi\rangle\langle\psi|}(t)\le t^2[V_0+\sigma^2(1-I_4)]\) by \(1-\cos x\le x^2/2\). The positivity can be exploited by gap moment methods such as fm-return, with new moments for the packet.

### 3.3. Lipschitz detectors and resonances

**Statement.** For bounded real \(f\) with bond Lipschitz constant \(L_f=\sup_{|x-y|_1=1}|f(x)-f(y)|\), for all normalized states and real potentials,
\[
 |S_{\psi,f}(t)-S_{\psi,f}(s)|\le 4JL_f|t-s|,\qquad
 |f(a)-f(b)|\le L_f |a-b|_1.                                     \tag{6}
\]
The second inequality also bounds detector approximation by the mean displacement under any coupling of two landing laws. In an exact two-state Hamiltonian with centered diagonal detuning \(\delta\), hopping modulus \(|\kappa|\), gap \(2\omega=2\sqrt{\delta^2+|\kappa|^2}>0\), and a detector diagonal in the site basis \(a,b\), the absolute off-diagonal detector matrix element in the energy basis is \(|f(a)-f(b)|\,|\kappa|/(2\omega)\). On the full lattice, for normalized eigenvectors \(u_i,u_j\) with energies \(E_i\ne E_j\), \(|\langle u_i,D_fu_j\rangle|\le 4JL_f/|E_i-E_j|\).

**⟨1⟩1. Readout inequalities.** \(D_f\) preserves the diagonal multiplication domain. The commutator with \(H\) is the hopping commutator, whose row and column absolute sums are bounded by \(4JL_f\). Cauchy–Schwarz gives the same operator-norm bound, which can be integrated first for domain vectors and then extended by norm approximation. Take its energy-basis matrix element for the last statement. Summing along a shortest lattice path gives the spatial bound. Multiplying it by a coupling measure and summing proves \(|\sum f(\mu-\nu)|\le L_f\mathbb E_{\rm coupling}|X-Y|_1\) when the right-hand side is finite. A change from a sharp cut to a smoothed cut that agrees outside a boundary strip of thickness \(s_0\) instead costs at most the probability of that strip if both take values in \([0,1]\). For the smooth detector used here \(f(x)=1-e^{-|x|_2^2/100}\), its Euclidean extension has gradient norm at most \(\sqrt{2/e}/10<0.086\) by maximizing \(2r e^{-r^2/100}/100\). Its exact representation is an average of circular sharp cuts with radius density \((2r/100)e^{-r^2/100}\) on \(r\ge0\), by integration over \(0\le r<|x|_2\). The smooth detector therefore samples different radii and a different geometry than the square.

**⟨1⟩2. Pair mark and oscillation.** Remove the mean energy and change the phase of \(b\) to make \(\kappa\) real. The resulting traceless matrix squares to \(\omega^2 I\), so its projections are \((I\pm H_{\rm pair}/\omega)/2\). Using \(D_f=f(b)I+(f(a)-f(b))|a\rangle\langle a|\), the off-diagonal modulus is \(|f(a)-f(b)|\sqrt{(1+\delta/\omega)(1-\delta/\omega)}/2\), as stated. For a launch with components \(c_+,c_-\) in the two energy states the sinusoid has amplitude \(2|c_+c_-||D_{+-}|\). For the launch at \(a\), direct exponentiation writes the change of the signal from \(f(a)\) as \((f(b)-f(a))|\kappa|^2\sin^2(\omega t)/\omega^2\). The formula in the sketch is the zero-detuning value. More generally, if normalized \(u_\pm\) are within \(\eta_\pm\) in norm of the ideal doublet built on \(\delta_a,\delta_b\), replacing its detector matrix element costs at most \(\|f\|_\infty(\eta_++\eta_-)\), by adding and subtracting one inner product. The pair formula is an algebraic check of the mark. No density or dominance of such pairs at \(\sigma/J=2.309\) follows. A long pair with very different detector responses can contribute order one even for small \(L_f\). A long pair with equal responses has zero mark. Adding a common energy centers the pair in any desired energy interval while leaving the gap and detector mark unchanged.

### 3.4. Fixed-energy launch and the remaining plateau obstruction

**Statement.** With \(b>0\), define the completely positive energy-resolved operation \(\mathcal E_{E,b}(\varrho)=\mathbb E[G(E+ib)\varrho G(E+ib)^*]\). Its conventionally normalized readout density is \(A_{\psi,f}(E,b)=(b/\pi)\operatorname{Tr}(D_f\mathcal E_{E,b}(|\psi\rangle\langle\psi|))\). The normalized annealed shape at fixed energy is \(A_{\psi,f}/A_{\psi,1}\). The fixed-energy source-disc test below encloses the *quenched* shape, for every completion of the revealed field. Expectations of these ratios and ratios of expectations are distinct. The finite-query quenched plateau obstruction of REVIEW51 §4 extends to any deterministic unit launch and nonnegative diagonal compact payoff for which its quenched plateau has positive mean.

**⟨1⟩1. The energy filter.** \(A_{\psi,1}(E,b)=(b/\pi)\mathbb E\int[(u-E)^2+b^2]^{-1}\mu_{v,\psi}(du)\) by the spectral theorem. In a field where \(m=\mu_{v,\psi}([E-r,E+r])>0\), the normalized \(G\psi\) has at most
\[
  \min\!\left(1,\frac{1-m}{m}\frac{r^2+b^2}{R^2+b^2}\right)
                                                               \tag{7}
\]
of its spectral probability outside \([E-R,E+R]\), \(R\ge r\), by dividing a tail bound by the lower bound \(m/(r^2+b^2)\) for its squared norm. Replacing \(m\) by \(\bar\mu_\psi([E-r,E+r])\) gives the same inequality for the trace-normalized annealed output of \(\mathcal E_{E,b}\) with the spectral mass evaluated jointly in the disorder-dependent spectral projection. The filter has Lorentzian wings and low signal where the input lacks spectral weight. Since \(G(E+ib)\psi=i\int_0^\infty e^{-bt+iEt}U_t\psi\,dt\) in norm, Plancherel gives \(\int A_{\psi,f}(E,b)\,dE=2b\int_0^\infty e^{-2bt}S_{\psi,f}(t)\,dt\) for any bounded diagonal effect. Energy integration models a clock of rate \(2b\). Taking an energy bin or renormalizing at each energy changes the readout.

**⟨1⟩2. One-energy stopping test.** Let \(u_L\) be an arbitrary approximate open-patch solution for the source supported in the patch. Extend it by zero. The full residual decomposes as interior \(d=\psi-(H_L-E-ib)u_L\) and exterior \(r\) on the first omitted layer, equal to the positive hopping incidence times \(u_L\). If the source itself has an omitted tail, keep that part in \(d\) and charge its norm separately. By the spectral theorem \(G=iI/(2b)+K/(2b)\) with \(\|K\|\le1\), since \(|2b/(s-E-ib)-i|=1\) for real \(s\). Thus the error from \(d\) is at most \(\|d\|/b\) and \(G\psi\) is within \(e_L=\|r\|/(2b)+\|d\|/b\) of \(u_L+ir/(2b)\). For \(D_f\) an effect, with \(c_f^2=\|D_f^{1/2}u_L\|^2+\|D_f^{1/2}r\|^2/(4b^2)\), norm triangle bounds are \([(c_f-e_L)_+^2,(c_f+e_L)^2]\). Apply the same rule to \(1-f\), and if these bounds are \([l_f,u_f]\) and \([l_c,u_c]\) respectively, the quenched normalized shape is in
\[
 \left[\frac{l_f}{l_f+u_c},\ \frac{u_f}{u_f+l_c}\right]             \tag{8}
\]
with vacuous endpoints \(0,1\) on a zero denominator. This is the fixed-energy version of REPORT51 (5), using the source residual that REPORT52 charges in its integrated fast sweep. The sampled implementation here uses sparse LU at a single energy, with fresh exterior-layer reveals and intersection of (8). It does not use or extrapolate REPORT52's Laguerre-integrated stop counts. Formula (8) is deterministic in exact arithmetic. The stopping simulation uses ordinary floating point.

**⟨1⟩3. Why the plateau obstruction persists.** Complete any finite reveal periodically as in REVIEW51 §4, which gives a periodic Hamiltonian with no eigenvalues. In this field the spectral law of *every* deterministic \(\psi\) is atomless. By uniform continuity of its distribution function, \(\sup_E b\Im\langle\psi,G(E+ib)\psi\rangle\to0\) as \(b\downarrow0\): on \(|s-E|<\sqrt b\) the Poisson multiplier is bounded by one and the masses of these intervals vanish uniformly, and off that interval it is at most \(b\). Fix \(b\) at a small positive value. A large but finite reveal can reproduce this uniformly-small softened atom bound for every exterior, up to arbitrary error. To prove this, use \(bG=i b\int_0^\infty e^{-bt+iEt}U_t\,dt\). For any tolerance, first truncate the time integral (a charge \(2e^{-bT}\) for a difference), and then truncate the launch in state norm. Next enlarge the patch using the finite-time hopping bound of §3.2 and compare each exterior to the open patch uniformly on \([0,T]\). Perturbing its finitely many potentials around the periodic completion in an open neighbourhood changes \(bG\) in norm by at most \(\max|\Delta V|/b\) via the resolvent identity. The new, unread, finitely many potentials fall in that neighbourhood with strictly positive conditional Gaussian probability.

**⟨1⟩4. Consequence for queries.** Any atom of \(\mu_{v,\psi}\) is bounded by the softened supremum of step 3 at its energy. By spectral Cauchy–Schwarz, \(\sum_E|\langle x,P_{\{E\}}\psi\rangle|^2\le \sup_E\mu_{v,\psi}(\{E\})\sum_E\mu_{v,x}(\{E\})\le\sup_E\mu_{v,\psi}(\{E\})\). A finite detector costs the sum of its weights. A compact nonnegative detector is approximated by a finite one with a uniformly bounded discarded payoff. Its quenched retention plateau therefore has conditional essential infimum zero after every finite reveal. Decompose a finite-query sampler's success event into the countably many finite sets of queried sites (or finite ordered lists). For each list the success probability from the coins with that list, as a function of its queried field, is a nonnegative measurable lower bound for the desired quenched success probability almost everywhere. A positive such bound on a set of positive measure contradicts the conditional essential infimum. Hence a finite-query sampler in the model of REVIEW51 cannot have the required success probability when its mean is positive. This is a quenched sampling obstruction. It supplies no impossibility theorem for deterministic bounds on annealed plateaus.

### 3.5. Scaling and the ultraviolet weight

**Statement.** With spacing \(a\), kinetic coefficient \(D_{\rm kin}=\hbar^2/(2m)\), physical width \(W=aw\), and covariance \(g\delta^{(2)}\), take
\[
 J=D_{\rm kin}/a^2,\qquad \sigma=\sqrt g/a,\qquad
 \sigma/J=\Gamma/w,\quad\Gamma=W\sqrt g/D_{\rm kin},\qquad \tau=Jt/w^2 .
\]
On scaled position \(x/w\), the corresponding operator after shifting the clean band bottom is
\[
 K_w=\frac{w^2}{J}(H+4J)=w^2(4I-A)+\Gamma w V_v.                 \tag{9}
\]
A scalar counterterm, including one diverging logarithmically, cancels exactly in the channel at each cutoff. The rescaled rest launch's spectral variance is \(w^4 V_0/J^2+\Gamma^2w^2\). At each fixed \(\Gamma>0\) the spectral mass above \(E=-3J\) is of order \(w^{-2}\) as \(w\to\infty\), with bounds below. This is outside the \(J/w^2\) scale.

**⟨1⟩1. Scaling and phase.** Averaging physical white noise over a cell of area \(a^2\) gives variance \(g/a^2\). Averaging on disjoint cells gives independence. The centered hopping stencil \(4I-A\) approximates \(-a^2\Delta\) on smooth physical waves. In scaled units the cell has area \(w^{-2}\), so \(\Gamma w v\) has exactly the law of cell averages of \(\Gamma\) times unit white noise. \(e^{-it(H+cI)}=e^{-itc}U_t\), even for a field-dependent real scalar \(c\). For the fixed-energy operation the same shift replaces the energy argument by \(E-c\) in each realization. Formula (1) gives the asserted variance. The continuum limit in (9) is a bottom-of-band scaling. The centre carrier has a linear dispersion term and is omitted in the continuum experiment. At fixed scaled time, \(Jt=w^2\tau\) and \(\sigma t=\Gamma w\tau\). For fixed \(\Gamma,\tau>0\) and fixed error, the sufficient Dyson order of ft-costs grows as \(w^2\), and its sufficient bridge-mode cutoff grows as \(w^6\), by direct substitution into that node's formulas.

**⟨1⟩2. Explicit ultraviolet bounds.** Put \(u=\Gamma/w\), \(B=4I-A\), \(b_w=\|B\psi_{w,0}\|\) with \(b_w^2=V_0/J^2+(4+m_0/J)^2\) from (3), and \(Y=(H+4J)/J\). For \(d>0\),
\[
 \bar\mu\{|Y|\ge d\}\le\min(1,(b_w^2+u^2)/d^2).
\]
In particular for \(Y\ge1\) a two-sided estimate is
\[
 \left[
 \frac{(19u^2-b_w^2)_+^2}
 {\big[8^3 b_w+\sum_{j=1}^4 {4\choose j}8^{4-j}u^j\sqrt{(2j-1)!!}\big]^2}
 -e^{-1/(2u^2)}\right]_+
 \ \le\ \bar\mu\{Y\ge1\}\ \le\ \min(1,b_w^2+u^2).               \tag{10}
\]
The upper bound is Markov and (1). For the lower bound expand \((B+uV_v)^2\psi\) into Gaussian chaoses. The linear part is \(u(BV_v+V_vB)\psi\), orthogonal in the Gaussian norm to the other terms. Its squared norm divided by \(u^2\) is \(\sum_x\|(B|x\rangle\langle x|+|x\rangle\langle x|B)\psi\|^2\). Off-diagonal coordinates contribute \(4\) and the diagonal coordinates contribute \(\|(4I+B)\psi\|^2\ge16\) since \(B\ge0\). Thus \(\int Y^4\,d\bar\mu\ge20u^2\). For \(\int Y^8\,d\bar\mu\), the zero-potential term of \((B+uV_v)^4\psi\) has norm at most \(8^3 b_w\). For a word with \(j\) potentials, fix its spatial path and apply Hölder to the \(j\) Gaussian factors. The \(L^2\) norm of their product is at most \(\sqrt{(2j-1)!!}\), including repeated sites. Minkowski per output site then bounds that word by \(8^{4-j}u^j\sqrt{(2j-1)!!}\), since the entrywise absolute hopping stencil has row and column sums \(8\). Summing over words gives the squared denominator in (10). All polynomial expressions lie in \(L^2\) by this bound, with the self-adjoint powers on the state defined almost surely by successive applications of the diagonal plus bounded stencil. On \(|Y|<1\), \(Y^4\le Y^2\). Cauchy–Schwarz on the complement therefore gives the fraction in (10) as a lower bound for its mass. The negative tail \(\bar\mu(Y\le-1)\) costs at most \(e^{-1/(2u^2)}\) by the one-sided estimate of §3.1. Since \(b_w=O(w^{-2})\) by (3), the fraction scales as \(w^{-2}\) with a positive coefficient and the subtracted term is exponentially small. At \(w=8\) the upper bounds in (10) are approximately \(0.00403,0.01575,0.06262,0.25012\) for \(\Gamma=0.5,1,2,4\), respectively. More generally a cutoff \(|E+4J|\ge Jw^{-p}\) for \(0\le p<1\) has mass at most \(w^{2p}(b_w^2+\Gamma^2/w^2)\). The elementary second-moment bound gives no small error for a fixed cutoff on the scaled energy axis, and its divergent variance alone cannot decide spectral tightness there.

**⟨1⟩3. What resolvent convergence would give.** On a common Hilbert space, if self-adjoint renormalized \(K_w+c_w I\) converge in the strong resolvent sense to \(K\), then for every fixed initial vector \(u\) their unitaries converge strongly uniformly in \(|\tau|\le T\). To see this, rational functions generated by the two resolvents at \(\pm i\) are dense in \(C_0(\mathbb R)\) by Stone–Weierstrass. Boundedness and strong convergence of factors give convergence for their products, and uniform approximation gives it for \(C_0\). For every \(\varepsilon>0\) choose a compactly supported cutoff \(0\le\chi\le1\) such that \(\|(1-\chi(K))u\|<\varepsilon\), then use strong convergence of \(\chi(K_w+c_w I)u\) for the corresponding tail. On the fixed compact support of \(\chi\), the family \(e^{-i\tau E}\chi(E)\) has a finite uniform \(\varepsilon\)-net obtained by a mesh in \(\tau\). This yields the uniform claim. Under embedded lattice spaces the same argument applies after a self-adjoint extension on their complements with projections tending strongly to identity. Changes of launch converging in norm cost their norm errors. Strong resolvent convergence in probability gives the corresponding annealed assertion by taking almost-sure convergent subsequences and using boundedness of the readout. Finite-rank approximation extends the convergence to trace-class inputs, in trace norm, on compact time intervals, by the rank-one bound and trace-norm contraction. This argument gives neither a quantitative rate nor uniformity over all times.

**⟨1⟩4. Literature scope.** Chouk, Gairing and Perkowski treat the periodic lattice-to-continuum problem, with a renormalized resolvent step in §6, Proposition 6.1 and the convergence in distribution of the low eigenvalues in Theorem 6.2 in the version consulted. Their source is embedded by Fourier interpolation on a fixed torus. There is a projection ambiguity in the printed Proposition 6.1: the displayed extension acts by a scalar on the complementary high Fourier modes, so its resolvent on the full \(L^2\) cannot be bounded into \(H^\alpha\) for any \(\alpha>0\). The equation immediately before the proposition separates off this scalar term. A periodic channel inference via step 3 would use convergence of the projected resolvents and a coupling, or a full-space strong-resolvent statement. Hsu and Labbé, Theorem 1 and the beginning of §3, prove strong resolvent convergence in probability of renormalized continuum *mollifications* on \(\mathbb R^2\). Step 3 gives their annealed real-time channel convergence on compact time intervals. I read these named statements, the preceding renormalization and embedding passages, and for Hsu–Labbé the dimension-two conclusion of the proof. Neither result cited here identifies the open cell-average scheme on growing squares with the infinite-plane channel in a uniform-in-time limit. There is also no bound on \(k\ell\) or localization length in either the variance identity or the phase cancellation. [Chouk–Gairing–Perkowski, §6](https://arxiv.org/pdf/1609.02471) · [Hsu–Labbé, Theorem 1](https://arxiv.org/pdf/2401.17900)

### 3.6. Explicit localization estimates at the benchmark disorder

**Statement.** The listed strong-disorder nodes give no energy set at \(\sigma/J=2.309\). The following additional elementary far-energy bound does. At that ratio, for \(s_0=3/4\), \(E_0=16J\), \(q_0=49/50\) and \(C_\sigma=\sigma^{-s_0}(1+2M/(1-s_0))\),
\[
 \mathbb E|G_{xy}(E+ib)|^{s_0}\le C_\sigma \frac{q(E)^{|x-y|_1}}{1-q(E)},\quad
 q(E)=\frac{4J^{s_0}}{(49/50)(|E|-4\sigma)^{s_0}}\le q_0
 \quad (|E|\ge E_0,\ b>0).                                      \tag{11}
\]
The bound holds on induced finite patches and the plane. For the launch at \(x\), all times, and integers \(d\ge3\), the expected exterior norm squared of the *unnormalized* far-energy component \(U_t1_{\{|H|\ge E_0\}}\delta_x\) at \(|y-x|_1\ge d\) is at most
\[
 \min\!\left(
 2e^{-(E_0-4J)^2/(2\sigma^2)},
 \ \frac{8M J^{s_0}C_\sigma(E_0-4\sigma)}{\sigma(1-q_0)}
        \frac{q_0^{d-1}}{s_0(d-1)-1}
 \right).                                                      \tag{12}
\]
Every launch in this report has mean energy mass in \(\{|E|\ge16J\}\) less than \(2.74\cdot10^{-6}\). Discarding that sector without renormalization costs less than \(0.00166\) for a bounded effect. This removes a small contribution from the target curve and leaves the dominant sector open.

**⟨1⟩1. Scope of the existing record.** p-pointwise is an all-energy qualitative site limit at every disorder, not a spatial bound. p-rate requires \(\sigma/J\ge11.85\), and cu-rate requires a uniform confinement hypothesis. Its dimension-only sufficient test \((4c_{3/4})^{4/3}<\sigma/J\) from cu-confinement fails since \(c_{3/4}=\mathbb E|v|^{-3/4}\ge 2M e^{-1/2}/(1-3/4)\). The uniform mm-forgetting inputs start at \(11.249903\), \(11.135\), \(11.110\) in their respective scopes. Neither those nodes nor in-aw provide a numerical energy threshold at the benchmark. in-aw is a strong-disorder existence statement with unspecified constants. The Gaussian site-density bound in in-wegner, obtained by conditioning the one-site Schur pole and integrating the Cauchy kernel, distinguishes neither near-coincident levels nor localized spatial profiles. This reports what the listed bounds certify, without asserting a maximal set of energies.

**⟨1⟩2. A one-site far-energy decoupling constant.** Write \(\rho(v)=M e^{-v^2/2}\). For every \(\zeta\in\mathbb C\), under the law proportional to \(|v-\zeta|^{-s_0}\rho(v)\,dv\), the mass of \(|v|>4\) is at most \(1/50\). The normalizer is at least \(2M e^{-1/2}(1+|\zeta|)^{-s_0}\), by the integral over \([-1,1]\). For \(c\ge4\), on \(|v|>c\) split at \(|v-\Re\zeta|\le1\) and use \(\int_{|v|>c}\rho(v)\,dv\le2\rho(c)/c\). This gives \(2\rho(c)[1/(1-s_0)+1/c]\) for the weighted tail integral. If \(|\zeta|\le8\), take \(c=4\), and \((1+|\zeta|)^{s_0}\le9^{3/4}<6\). If \(|\zeta|>8\), split the tail again at \(c=|\zeta|/2\). Between \(4\) and \(c\) the pole distance is at least \(c\), and \((1+|\zeta|)^{s_0}/c^{s_0}<2\). Above \(c\) use the preceding bound, where \(e^{-|\zeta|^2/8}(1+|\zeta|)^{s_0}\) decreases for \(|\zeta|>8\) by differentiation. Both cases are bounded by \([6(4+1/4)+2/4]e^{-15/2}=26e^{-15/2}<1/50\). The last comparison follows, for instance, from summing the exponential series through degree 14. Consequently the weighted conditional expectation of \(|\sigma v-E-ib|^{s_0}\) is at least \((49/50)(|E|-4\sigma)^{s_0}\) on the stated energies.

**⟨1⟩3. The resolvent row recursion.** On a finite patch the Schur formula writes \(G_{xy}\) as a numerator independent of \(v_x\) times \((v_x-\zeta)^{-1}\), with \(\sigma^{-1}\) absorbed in the numerator. The row equation for \(x\ne y\) is \((\sigma v_x-E-ib)G_{xy}=J\sum_{x':x'\sim x}G_{x'y}\). Subadditivity to the power \(s_0<1\) and step 2 give \(\mathbb E|G_{xy}|^{s_0}\le(q(E)/4)\sum_{x'\sim x}\mathbb E|G_{x'y}|^{s_0}\). At the source \(y\) the conditional diagonal pole is bounded in fractional moment by \(C_\sigma\), by splitting its distance in the scaled variable at one and integrating the Gaussian density bound on the near part. The same bound in the recursive row holds on any depleted graph. Iterating with source as an absorbing mark, the terms of length \(n\) that reach the source cost at most \(C_\sigma q(E)^n\) and start at \(n\ge|x-y|_1\). The remainder after \(n\) steps is at most \(q(E)^n b^{-s_0}\). At \(\sigma/J=2.309\), \(q(16J)\le49/50\) follows by raising to the fourth power and comparing rational numbers. Summing proves (11). The finite-patch resolvents converge strongly as in §3.1, so at positive height the bound passes by bounded convergence. At fixed real \(E\) on finite patches, the same bound follows by Fatou as \(b\downarrow0\), since the event of a pole at given \(E\) has probability zero by the determinant polynomial.

**⟨1⟩4. From a deleted row to dynamics.** Work first on a finite patch and let \(w_y(E)=J\sum_{x'\sim x}G^{(x)}_{yx'}(E)\) be the deleted-root response. Outside the finitely many real poles of the depleted matrix the root-normalized eigenvector has components \(w_y\). The sum of its expected \(s_0\)-moments for exterior sites at distance \(\ge d\) is at most \(4J^{s_0} C_\sigma q(E)^{d-1}/(1-q(E))\). Indeed, apply the walk recursion of step 3 from each of the at most four neighbours \(x'\), counting all endpoints at distance at least \(d-1\) from \(x'\) by at most \(4^n\) walks of length \(n\). The marked change of variables of p-gap-measure proof step 4, in physical units, then gives
\[
 \mathbb E\sum_{j:|E_j|\ge E_0}|u_j(x)|^{2-s_0}|u_j(y)|^{s_0}
 \le (M/\sigma)\int_{|E|\ge E_0}\mathbb E|w_y(E)|^{s_0}\,dE.
\]
It integrates \(v_x\) with derivative inverse to the root weight, and the density of \(\sigma v_x\) is at most \(M/\sigma\). Root-invisible eigenvectors carry zero weight. For the transition probability in the projected channel, Hölder gives \((\sum_j|u_j(x)u_j(y)|)^2\le Z^{2/(2-s_0)}\le Z\), where \(Z=\sum_j|u_j(x)|^{2-s_0}|u_j(y)|^{s_0}\le1\) and the sum is restricted to that sector. In fact each summand of the first sum is the product of the summand of \(Z\) to power \(1/(2-s_0)\) and \(|u_j(y)|^{2(1-s_0)/(2-s_0)}\), and \(\sum_j|u_j(y)|^2\le1\). Integrate the walk bound: \(\int_{|E|\ge E_0}q(E)^{d-1}\,dE=2(E_0-4\sigma)q(E_0)^{d-1}/[s_0(d-1)-1]\). This gives the second term of (12). The first is (2) and conservation of the sector norm. The fixed thresholds \(\pm E_0\) have spectral weight zero almost surely at each site by one-site averaging. A countable union and spectral Cauchy–Schwarz extend the assertion to all vectors. Hence bounded continuous approximation of the spectral indicator permits strong resolvent passage at each fixed \(t\), and (12) passes to the plane. The result holds for every \(t\), with time-independent right-hand side. By linear combination and Minkowski it extends to a packet supported in \(B_b\) for landings outside \(B_{b+d-1}\), with the right-hand side multiplied by \(\|\psi\|_1^2\). Infinite packets can then be approximated in state norm.

**⟨1⟩5. Weights and all-time error.** Apply (2) at \(r=16J\) to the point launch and each of the eight packets: every one has \(\bar\mu_\psi(|E|\ge16J)\le 2\exp[-72/(2.309)^2]<2.74\cdot10^{-6}\). For any effect the far-energy-only contribution, as an unnormalized sector, is at most that mass. Replacing the complete state by the unnormalized complementary projection costs at most \(\epsilon+\sqrt\epsilon<0.00166\) by §3.1. No interval inside \([-16J,16J]\) is supplied by (11), and the main component left after this operation carries at least \(0.99999726\) of the spectral probability for each launch. In particular switching to a rest carrier alone cannot put all but \(0.01\) of a deterministic launch in the proved far-energy sector.


## 4. Checks and sampled tests

**Benchmark protocol.** Use open squares of side \(41,55,69\), iid Gaussian disorder with \(J=1,\sigma=2.309\), and the same fields on nested squares. The finite-width packet is restricted to that square and normalized there. Its squared truncation tail outside \(B_L\) is at most \(4w^2e^{-L^2/(2w^2)}/(LZ_w(0))\) for \(L>0\), by the integral comparison for the decreasing Gaussian in one coordinate and a union bound. The carriers are \((0,0)\), tagged **rest**, and \((\pi/2,\pi/2)\), tagged **centre**. The four payoffs are \(1_{B_{10}^c}\), \(1_{B_{15}^c}\), \(1-\exp(-|x|_2^2/100)\), and \(|x|_2^2\) in sites squared. On a Gaussian patch the discriminant polynomial is nonzero (widely spaced diagonals suffice) so the eigenvalues are almost surely simple. If the eigenvectors are \(u_j\), write \(c_j=\langle u_j,\psi\rangle\) for this paragraph. The curve at each time uses \(|\sum_j u_j(x)c_j e^{-iE_jt}|^2\). The directly computed diagonal ensemble uses \(\sum_j |u_j(x)|^2|c_j|^2\), from Cesàro integration of each phase difference. For the continuum and benchmark, SEs cluster by disorder field, and matched differences use the shared field. The energy decomposition uses the same detector on both volumes and bins the individual spectral contributions before differencing. This resolves whether the patch drift comes from the centre or its shoulders without relying on correlation across launches. The side-81 plateau-only extension uses matched \(69\times69\) interiors and independent exterior layers. Its small sample count supports a trend check.

**Time and length protocol.** The time grid consists of steps \(0.25\) through \(Jt=20\), steps \(1\) through 100, steps \(2\) through 200, and 51 geometric points from 205 to 8192. The experimental last exit from the tolerance is computed relative to each patch's own diagonal ensemble. A last crossing in the mean with a late uncertainty of order \(0.01\) can be dominated by statistical noise. Interpolation also lacks an error as small as \(0.01\) on this grid, especially at late time. The shell length diagnostic averages \(\sum_{j:E_j\in I}|u_j(o)|^2|u_j(x)|^2\) over all sites at the given sup-norm radius and then over fields. The point-launch reflection of energy through zero follows from the bipartite symmetry used below, which allows pooling absolute-energy bins. The fitted scale is an intensity decay length on the sampled patch.

**Continuum protocol.** The shifted lattice operator in (9) is sampled without its scalar terms. The origin lies at the intersection of cells, so the grid centres are \((i+\tfrac12,j+\tfrac12)/w\) relative to it. A common \(1/8\)-mesh Gaussian field is aggregated by summing each fine block and dividing by its side in fine cells, giving independent standard Gaussians at each coarser scale. Open squares have scaled half-side 12, and paired comparisons use half-side 16 at \(w=8\). The payoffs in scaled coordinates \(z=x/w\) are \(1-e^{-|z|_2^2/9}\), \(1_{\{|z|_\infty>3\}}\), and \(|z|_2^2\). Propagation uses the Chebyshev expansion of the exponential for a Hermitian matrix of spectrum in \([-1,1]\) after division by \(4+\max_x|\sigma v_x|\) in \(J=1\) units. Its coefficients are \((-i)^n(2-\mathbf1_{n=0})J_n(\text{scale}\cdot t)\), from the cosine Fourier coefficients of \(e^{-i(\text{scale}\cdot t)\cos\theta}\). The code uses a degree exceeding the maximum angle by \(24+12(\max\text{angle})^{1/3}\) up to the final integer rounding. The norm and a larger-degree repeat are floating-point diagnostics. No fitted convergence exponent is reported from three spacings.

**Energy-resolved protocol.** Solve one sparse system at each \((E,b)\) on four nested open squares. A joint signal is \(A_{\psi,f}\) before normalization. The normalized shape combines signals as a ratio of disorder means. Those square-to-square differences measure a finite-height patch effect, not the error of the diagonal ensemble. In the independent stop test use point input, the sharp \(B_{10}\) detector, and diamond truncation. Compute the first radius, from 20 onward in steps of eight, at which the intersection of the fixed-energy source-disc intervals (8) has full width at most \(0.01\) for the normalized *quenched* shape. Energy symmetry makes nonnegative energies sufficient for the distribution of this point-launch stop. Indeed the bipartite parity multiplier \(T(x)=(-1)^{x_1+x_2}\) satisfies \(T H(v)T=-H(-v)\). Resolvents at \(\pm E+ib\) then differ by complex conjugation and a sign and site phases, which preserve the relevant norms in every finite patch for the sign-reversed field. The potential is sampled once per field and held fixed within each sweep. Separate integration windows (REPORT51/52) and precision-certified interval arithmetic would be needed for certified averaged fixed-energy values.

**Arithmetic checks.** The threshold \(q(16J)<49/50\), the Gaussian bad-weight factor, the \(2.74\cdot10^{-6}\) mass and the \(0.00166\) effect error are checked with rational comparisons in [checks.py](scratch55/checks.py). All diagonal ensembles and band decompositions used for the estimates are computed in double precision. An initial single-precision eigensolve for the band decomposition changed one side-69 escape value by about \(0.0133\) and was discarded. A small linear residual alone does not ensure a stable diagonal ensemble in the presence of nearby levels. Some *time-propagation matrix products*, after the eigensolve and phase calculation in double precision, use float32, as marked in the raw files. The side-41 precision replay and the mass and residual checks are in [checks.out](scratch55/checks.out). For continuum propagation, the largest mass defect in the sampled output was below \(4.3\cdot10^{-13}\). Resolvent residual norms are computed from the actual sparse systems. The only exact rounding checks here are the published algebraic constants, not the sampled estimates.

![Benchmark plateaus and approach on the side-69 patch, with one standard error](scratch55/benchmark.png)

![Scaled smooth detector in the continuum family, with one standard error](scratch55/continuum.png)

### 4.1 Benchmark diagonal ensemble

Sample counts on sides (41, 55, 69) are (48, 32, 24). Paired changes use the first 24 fields. Each cell reports mean ± one field standard error.

**box10.**

| Launch | 41 | 55 | 69 | 69−41, paired | 69−55, paired |
| --- | --- | --- | --- | --- | --- |
| point | 0.283 ± 0.018 | 0.329 ± 0.023 | 0.367 ± 0.033 | 0.077 ± 0.011 | 0.033 ± 0.007 |
| rest1 | 0.173 ± 0.008 | 0.199 ± 0.010 | 0.220 ± 0.017 | 0.043 ± 0.011 | 0.018 ± 0.007 |
| centre1 | 0.343 ± 0.006 | 0.401 ± 0.009 | 0.431 ± 0.013 | 0.088 ± 0.005 | 0.031 ± 0.004 |
| rest2 | 0.140 ± 0.005 | 0.163 ± 0.006 | 0.178 ± 0.010 | 0.032 ± 0.006 | 0.010 ± 0.004 |
| centre2 | 0.368 ± 0.005 | 0.430 ± 0.007 | 0.466 ± 0.009 | 0.097 ± 0.004 | 0.033 ± 0.003 |
| rest3 | 0.143 ± 0.004 | 0.165 ± 0.005 | 0.179 ± 0.007 | 0.029 ± 0.004 | 0.008 ± 0.003 |
| centre3 | 0.383 ± 0.004 | 0.447 ± 0.006 | 0.482 ± 0.008 | 0.098 ± 0.003 | 0.034 ± 0.003 |
| rest4 | 0.168 ± 0.003 | 0.189 ± 0.004 | 0.202 ± 0.006 | 0.028 ± 0.003 | 0.008 ± 0.003 |
| centre4 | 0.405 ± 0.004 | 0.468 ± 0.006 | 0.503 ± 0.007 | 0.096 ± 0.003 | 0.033 ± 0.002 | 

**box15.**

| Launch | 41 | 55 | 69 | 69−41, paired | 69−55, paired |
| --- | --- | --- | --- | --- | --- |
| point | 0.130 ± 0.009 | 0.203 ± 0.016 | 0.249 ± 0.024 | 0.112 ± 0.013 | 0.042 ± 0.008 |
| rest1 | 0.073 ± 0.004 | 0.115 ± 0.006 | 0.140 ± 0.012 | 0.062 ± 0.008 | 0.022 ± 0.007 |
| centre1 | 0.157 ± 0.003 | 0.248 ± 0.006 | 0.289 ± 0.009 | 0.132 ± 0.006 | 0.044 ± 0.005 |
| rest2 | 0.056 ± 0.002 | 0.091 ± 0.004 | 0.107 ± 0.007 | 0.048 ± 0.005 | 0.014 ± 0.004 |
| centre2 | 0.170 ± 0.003 | 0.268 ± 0.005 | 0.316 ± 0.007 | 0.146 ± 0.004 | 0.048 ± 0.004 |
| rest3 | 0.055 ± 0.002 | 0.088 ± 0.003 | 0.103 ± 0.005 | 0.045 ± 0.003 | 0.012 ± 0.003 |
| centre3 | 0.176 ± 0.002 | 0.277 ± 0.004 | 0.327 ± 0.006 | 0.150 ± 0.003 | 0.050 ± 0.003 |
| rest4 | 0.059 ± 0.001 | 0.092 ± 0.002 | 0.106 ± 0.004 | 0.044 ± 0.003 | 0.011 ± 0.003 |
| centre4 | 0.184 ± 0.002 | 0.286 ± 0.004 | 0.337 ± 0.006 | 0.153 ± 0.003 | 0.051 ± 0.003 | 

**smooth10.**

| Launch | 41 | 55 | 69 | 69−41, paired | 69−55, paired |
| --- | --- | --- | --- | --- | --- |
| point | 0.415 ± 0.022 | 0.452 ± 0.027 | 0.477 ± 0.037 | 0.057 ± 0.008 | 0.023 ± 0.006 |
| rest1 | 0.309 ± 0.012 | 0.325 ± 0.014 | 0.333 ± 0.020 | 0.034 ± 0.009 | 0.014 ± 0.006 |
| centre1 | 0.488 ± 0.007 | 0.530 ± 0.010 | 0.551 ± 0.013 | 0.065 ± 0.004 | 0.022 ± 0.003 |
| rest2 | 0.297 ± 0.007 | 0.311 ± 0.008 | 0.317 ± 0.012 | 0.024 ± 0.005 | 0.008 ± 0.003 |
| centre2 | 0.524 ± 0.005 | 0.568 ± 0.007 | 0.594 ± 0.008 | 0.071 ± 0.003 | 0.024 ± 0.003 |
| rest3 | 0.337 ± 0.005 | 0.351 ± 0.006 | 0.357 ± 0.008 | 0.021 ± 0.003 | 0.007 ± 0.002 |
| centre3 | 0.551 ± 0.004 | 0.595 ± 0.005 | 0.621 ± 0.006 | 0.070 ± 0.002 | 0.024 ± 0.002 |
| rest4 | 0.394 ± 0.004 | 0.407 ± 0.004 | 0.414 ± 0.006 | 0.020 ± 0.002 | 0.006 ± 0.002 |
| centre4 | 0.582 ± 0.003 | 0.625 ± 0.004 | 0.649 ± 0.006 | 0.067 ± 0.002 | 0.023 ± 0.002 | 

**r2.**

| Launch | 41 | 55 | 69 | 69−41, paired | 69−55, paired |
| --- | --- | --- | --- | --- | --- |
| point | 109.1 ± 6.5 | 164.0 ± 11.8 | 227.5 ± 21.2 | 115.9 ± 12.6 | 62.0 ± 8.7 |
| rest1 | 72.1 ± 3.0 | 100.7 ± 4.4 | 131.1 ± 8.3 | 59.3 ± 5.8 | 30.9 ± 4.0 |
| centre1 | 130.5 ± 2.2 | 197.8 ± 4.5 | 267.2 ± 8.0 | 137.0 ± 5.3 | 70.8 ± 4.4 |
| rest2 | 63.1 ± 1.7 | 86.2 ± 2.6 | 109.8 ± 4.9 | 46.0 ± 3.2 | 22.6 ± 2.7 |
| centre2 | 140.6 ± 1.6 | 213.0 ± 3.6 | 291.6 ± 5.7 | 151.4 ± 4.0 | 78.1 ± 3.5 |
| rest3 | 68.4 ± 1.2 | 90.8 ± 1.9 | 112.6 ± 3.5 | 43.2 ± 2.4 | 20.6 ± 2.3 |
| centre3 | 147.0 ± 1.4 | 221.3 ± 3.2 | 302.4 ± 5.0 | 155.6 ± 3.3 | 80.6 ± 2.8 |
| rest4 | 79.2 ± 1.0 | 101.8 ± 1.5 | 123.0 ± 2.7 | 42.5 ± 2.0 | 20.0 ± 2.0 |
| centre4 | 154.8 ± 1.2 | 230.6 ± 2.9 | 312.7 ± 4.8 | 158.0 ± 3.1 | 82.0 ± 2.4 | 

### 4.2 Benchmark time diagnostics

Each triple gives the first grid time after the last failure using \(\max(0,|\bar d|-2\mathrm{SE}), |\bar d|, |\bar d|+2\mathrm{SE}\), where \(d\) is the within-field instantaneous payoff minus its diagonal-ensemble value. Times are \(Jt\), rounded for display. A >8192 entry means the condition failed at the final grid time. The raw grid and estimates are in [benchmark_time.csv](scratch55/benchmark_time.csv).

**Side 41, 48 fields.**

| Launch | box10 | box15 | smooth10 | r2 |
| --- | --- | --- | --- | --- |
| point | 275/773/7068 | 275/319/3639 | 238/773/7610 | 3639/>8192/>8192 |
| rest1 | 296/461/7610 | 256/370/461 | 178/296/>8192 | 461/>8192/>8192 |
| centre1 | 256/832/8192 | 275/344/832 | 256/773/8192 | 8192/>8192/>8192 |
| rest2 | 238/344/497 | 192/256/319 | 166/256/>8192 | 461/>8192/>8192 |
| centre2 | 256/296/3639 | 275/344/1395 | 221/256/1395 | 8192/>8192/>8192 |
| rest3 | 221/275/398 | 182/221/256 | 164/256/2710 | 2710/>8192/>8192 |
| centre3 | 256/1395/3639 | 275/296/1395 | 221/238/1395 | 3639/>8192/>8192 |
| rest4 | 196/275/398 | 174/192/238 | 162/238/296 | 2710/>8192/>8192 |
| centre4 | 256/275/2172 | 275/296/1395 | 221/238/1395 | 3639/>8192/>8192 | 

**Side 55, 32 fields.**

| Launch | box10 | box15 | smooth10 | r2 |
| --- | --- | --- | --- | --- |
| point | 398/461/>8192 | 461/576/>8192 | 370/6099/>8192 | 3381/>8192/>8192 |
| rest1 | 497/8192/>8192 | 535/896/>8192 | 620/718/>8192 | 8192/>8192/>8192 |
| centre1 | 429/497/7068 | 535/620/6099 | 398/461/7068 | 2517/>8192/>8192 |
| rest2 | 497/718/8192 | 461/620/896 | 275/718/8192 | 1039/>8192/>8192 |
| centre2 | 429/2017/6566 | 497/667/4888 | 398/2017/6099 | 7068/>8192/>8192 |
| rest3 | 429/497/4218 | 429/497/620 | 256/398/7068 | 1039/>8192/>8192 |
| centre3 | 429/2017/4888 | 497/667/4888 | 370/429/2017 | 4888/>8192/>8192 |
| rest4 | 398/497/620 | 398/461/576 | 256/398/1395 | 1039/>8192/>8192 |
| centre4 | 398/2017/2338 | 497/667/4888 | 370/398/2017 | 4888/>8192/>8192 | 

**Side 69, 24 fields.**

| Launch | box10 | box15 | smooth10 | r2 |
| --- | --- | --- | --- | --- |
| point | 535/832/>8192 | 620/1039/>8192 | 497/620/>8192 | 1395/>8192/>8192 |
| rest1 | 497/8192/>8192 | 576/8192/>8192 | 429/7610/>8192 | 2172/>8192/>8192 |
| centre1 | 620/7068/7610 | 896/1204/8192 | 620/7068/7610 | 7068/>8192/>8192 |
| rest2 | 497/2017/>8192 | 535/1118/>8192 | 429/2338/7610 | 2338/>8192/>8192 |
| centre2 | 667/1039/7610 | 896/1204/7610 | 620/896/7610 | 7068/>8192/>8192 |
| rest3 | 497/773/6566 | 576/773/6099 | 429/2172/6566 | 2338/>8192/>8192 |
| centre3 | 667/1039/7610 | 896/1204/7068 | 620/667/5665 | 7068/>8192/>8192 |
| rest4 | 497/620/6566 | 535/667/1395 | 398/497/5665 | 2338/>8192/>8192 |
| centre4 | 667/1039/7610 | 896/1204/5665 | 576/667/5665 | 7068/>8192/>8192 | 

### 4.3 Spectral histograms and length diagnostics

**Energy in units of J, 24 fields on side 69.** The pooled spectral standard deviation uses the delete-one-field jackknife. Bin edges have zero spectral mass almost surely.

| Launch | mean | pooled SD | <−6 | −6 to −4 | −4 to −2 | −2 to 2 | 2 to 4 | 4 to 6 | >6 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| point | -0.285 ± 0.538 | 3.263 ± 0.369 | 0.038 ± 0.035 | 0.118 ± 0.049 | 0.127 ± 0.024 | 0.488 ± 0.056 | 0.139 ± 0.034 | 0.054 ± 0.020 | 0.035 ± 0.035 |
| rest1 | -3.524 ± 0.158 | 2.370 ± 0.110 | 0.074 ± 0.029 | 0.420 ± 0.030 | 0.299 ± 0.039 | 0.174 ± 0.021 | 0.018 ± 0.003 | 0.012 ± 0.003 | 0.003 ± 0.002 |
| centre1 | 0.006 ± 0.158 | 2.645 ± 0.094 | 0.012 ± 0.005 | 0.060 ± 0.011 | 0.150 ± 0.015 | 0.562 ± 0.016 | 0.144 ± 0.014 | 0.061 ± 0.008 | 0.012 ± 0.009 |
| rest2 | -3.909 ± 0.066 | 2.288 ± 0.058 | 0.088 ± 0.015 | 0.529 ± 0.016 | 0.221 ± 0.015 | 0.133 ± 0.009 | 0.017 ± 0.001 | 0.011 ± 0.001 | 0.002 ± 0.001 |
| centre2 | -0.032 ± 0.066 | 2.384 ± 0.055 | 0.009 ± 0.002 | 0.046 ± 0.004 | 0.131 ± 0.009 | 0.637 ± 0.012 | 0.124 ± 0.007 | 0.046 ± 0.004 | 0.007 ± 0.003 |
| rest3 | -3.979 ± 0.039 | 2.294 ± 0.038 | 0.103 ± 0.010 | 0.537 ± 0.011 | 0.206 ± 0.009 | 0.123 ± 0.005 | 0.018 ± 0.001 | 0.010 ± 0.001 | 0.003 ± 0.000 |
| centre3 | -0.034 ± 0.039 | 2.340 ± 0.037 | 0.009 ± 0.001 | 0.043 ± 0.003 | 0.123 ± 0.005 | 0.656 ± 0.008 | 0.118 ± 0.004 | 0.042 ± 0.002 | 0.008 ± 0.002 |
| rest4 | -3.998 ± 0.030 | 2.309 ± 0.027 | 0.112 ± 0.008 | 0.532 ± 0.009 | 0.206 ± 0.007 | 0.119 ± 0.004 | 0.018 ± 0.001 | 0.010 ± 0.001 | 0.003 ± 0.000 |
| centre4 | -0.029 ± 0.030 | 2.336 ± 0.027 | 0.009 ± 0.001 | 0.043 ± 0.002 | 0.120 ± 0.003 | 0.661 ± 0.006 | 0.116 ± 0.003 | 0.041 ± 0.002 | 0.008 ± 0.001 | 

Mean, SE and maximum sampled tail masses are in [tails.csv](scratch55/tails.csv). All 24 side-69 draws have zero observed weight at \(|E|\ge15J\) for each of the nine launches, which gives zero observed weight at \(16J\) as well. The analytic bound in §3.6 applies to the actual ensemble.

Shell profiles for the point launch are averaged over disorder and over sites on each \(|x|_\infty=r\) shell. We report the reciprocal of minus the fitted log-intensity slope, in sites, with a field jackknife. This is a finite-volume intensity diagnostic.

| abs(E)/J | 41, r=6–18 | 41, r=12–24 | 55, r=6–18 | 55, r=12–24 | 69, r=6–18 | 69, r=12–24 |
| --- | --- | --- | --- | --- | --- | --- |
| 0–2 | 8.45 ± 0.25 | — | 7.17 ± 0.24 | 10.79 ± 0.47 | 7.08 ± 0.25 | 9.84 ± 0.58 |
| 2–3 | 6.71 ± 0.31 | — | 6.22 ± 0.31 | 9.82 ± 0.69 | 6.23 ± 0.42 | 8.03 ± 0.54 |
| 3–4 | 5.32 ± 0.30 | — | 5.23 ± 0.34 | 5.11 ± 0.30 | 5.62 ± 1.07 | 6.43 ± 0.44 |
| 4–5 | 3.24 ± 0.32 | — | 3.74 ± 0.54 | 3.72 ± 0.38 | 3.54 ± 0.29 | 3.42 ± 0.28 |
| 5–6 | 1.45 ± 0.10 | — | 1.48 ± 0.17 | 2.16 ± 0.18 | 1.58 ± 0.34 | 2.24 ± 0.63 |
| 6–8 | 0.76 ± 0.08 | — | 0.78 ± 0.09 | 0.83 ± 0.23 | 0.78 ± 0.18 | 0.66 ± 0.20 |
| 8–inf | 0.31 ± 0.00 | — | 0.32 ± 0.01 | 0.30 ± 0.01 | 0.32 ± 0.02 | 0.31 ± 0.01 | 

### 4.4 Which energies carry the change?

Paired differences in **unnormalized contributions** to the plateau. The bands are \(|E|/J<2\), \(2\le |E|/J<4\), and \(|E|/J\ge4\). Means and standard errors use 12 matched fields for 69−41, 6 for 81−69. Side 81 evaluates the plateau only.

**box10.**

| Launch | 69−41 centre | 69−41 shoulders | 69−41 wings | 69−41 total | 81 plateau | 81−69 total |
| --- | --- | --- | --- | --- | --- | --- |
| point | 0.072 ± 0.012 | 0.020 ± 0.007 | 0.003 ± 0.002 | 0.094 ± 0.013 | 0.468 ± 0.027 | 0.014 ± 0.006 |
| rest1 | 0.013 ± 0.003 | 0.021 ± 0.012 | -0.001 ± 0.002 | 0.034 ± 0.014 | 0.245 ± 0.027 | 0.009 ± 0.001 |
| centre1 | 0.062 ± 0.005 | 0.027 ± 0.004 | 0.002 ± 0.001 | 0.091 ± 0.005 | 0.477 ± 0.029 | 0.022 ± 0.006 |
| rest2 | 0.015 ± 0.002 | 0.014 ± 0.005 | -0.000 ± 0.003 | 0.028 ± 0.007 | 0.193 ± 0.021 | 0.005 ± 0.004 |
| centre2 | 0.072 ± 0.004 | 0.022 ± 0.002 | 0.002 ± 0.001 | 0.096 ± 0.005 | 0.496 ± 0.024 | 0.017 ± 0.005 |
| rest3 | 0.015 ± 0.001 | 0.012 ± 0.003 | 0.001 ± 0.003 | 0.028 ± 0.005 | 0.186 ± 0.014 | 0.002 ± 0.006 |
| centre3 | 0.075 ± 0.004 | 0.019 ± 0.001 | 0.002 ± 0.001 | 0.096 ± 0.005 | 0.507 ± 0.023 | 0.017 ± 0.004 |
| rest4 | 0.014 ± 0.001 | 0.011 ± 0.003 | 0.001 ± 0.003 | 0.027 ± 0.004 | 0.203 ± 0.010 | 0.002 ± 0.006 |
| centre4 | 0.075 ± 0.004 | 0.018 ± 0.001 | 0.001 ± 0.000 | 0.094 ± 0.005 | 0.523 ± 0.022 | 0.016 ± 0.004 | 

**box15.**

| Launch | 69−41 centre | 69−41 shoulders | 69−41 wings | 69−41 total | 81 plateau | 81−69 total |
| --- | --- | --- | --- | --- | --- | --- |
| point | 0.104 ± 0.013 | 0.029 ± 0.006 | 0.001 ± 0.001 | 0.133 ± 0.014 | 0.322 ± 0.021 | 0.022 ± 0.007 |
| rest1 | 0.023 ± 0.003 | 0.033 ± 0.012 | 0.002 ± 0.001 | 0.057 ± 0.013 | 0.152 ± 0.018 | 0.014 ± 0.002 |
| centre1 | 0.098 ± 0.007 | 0.036 ± 0.004 | 0.001 ± 0.000 | 0.135 ± 0.007 | 0.334 ± 0.023 | 0.030 ± 0.007 |
| rest2 | 0.023 ± 0.002 | 0.023 ± 0.005 | 0.002 ± 0.002 | 0.048 ± 0.008 | 0.118 ± 0.012 | 0.009 ± 0.004 |
| centre2 | 0.112 ± 0.005 | 0.030 ± 0.002 | 0.002 ± 0.001 | 0.144 ± 0.007 | 0.350 ± 0.020 | 0.027 ± 0.006 |
| rest3 | 0.023 ± 0.001 | 0.021 ± 0.003 | 0.003 ± 0.003 | 0.046 ± 0.005 | 0.112 ± 0.010 | 0.006 ± 0.005 |
| centre3 | 0.119 ± 0.005 | 0.028 ± 0.002 | 0.002 ± 0.001 | 0.148 ± 0.006 | 0.357 ± 0.020 | 0.026 ± 0.005 |
| rest4 | 0.022 ± 0.001 | 0.020 ± 0.003 | 0.003 ± 0.003 | 0.045 ± 0.005 | 0.112 ± 0.008 | 0.006 ± 0.006 |
| centre4 | 0.122 ± 0.005 | 0.027 ± 0.001 | 0.001 ± 0.000 | 0.150 ± 0.006 | 0.365 ± 0.019 | 0.026 ± 0.005 | 

**smooth10.**

| Launch | 69−41 centre | 69−41 shoulders | 69−41 wings | 69−41 total | 81 plateau | 81−69 total |
| --- | --- | --- | --- | --- | --- | --- |
| point | 0.054 ± 0.009 | 0.014 ± 0.006 | 0.002 ± 0.002 | 0.071 ± 0.011 | 0.591 ± 0.022 | 0.011 ± 0.004 |
| rest1 | 0.010 ± 0.002 | 0.017 ± 0.011 | -0.000 ± 0.002 | 0.027 ± 0.012 | 0.365 ± 0.032 | 0.007 ± 0.001 |
| centre1 | 0.046 ± 0.004 | 0.021 ± 0.003 | 0.001 ± 0.001 | 0.068 ± 0.005 | 0.598 ± 0.023 | 0.016 ± 0.005 |
| rest2 | 0.011 ± 0.001 | 0.011 ± 0.004 | -0.000 ± 0.002 | 0.021 ± 0.006 | 0.327 ± 0.021 | 0.003 ± 0.003 |
| centre2 | 0.052 ± 0.003 | 0.016 ± 0.001 | 0.002 ± 0.001 | 0.070 ± 0.004 | 0.622 ± 0.019 | 0.013 ± 0.004 |
| rest3 | 0.011 ± 0.001 | 0.009 ± 0.003 | 0.000 ± 0.002 | 0.020 ± 0.004 | 0.362 ± 0.015 | 0.001 ± 0.004 |
| centre3 | 0.054 ± 0.003 | 0.014 ± 0.001 | 0.001 ± 0.000 | 0.069 ± 0.003 | 0.642 ± 0.017 | 0.012 ± 0.003 |
| rest4 | 0.010 ± 0.001 | 0.008 ± 0.002 | 0.001 ± 0.002 | 0.019 ± 0.003 | 0.415 ± 0.011 | 0.001 ± 0.004 |
| centre4 | 0.053 ± 0.003 | 0.012 ± 0.001 | 0.001 ± 0.000 | 0.066 ± 0.003 | 0.665 ± 0.016 | 0.011 ± 0.003 | 

**r2.**

| Launch | 69−41 centre | 69−41 shoulders | 69−41 wings | 69−41 total | 81 plateau | 81−69 total |
| --- | --- | --- | --- | --- | --- | --- |
| point | 108.4 ± 12.8 | 26.9 ± 4.7 | 0.7 ± 0.5 | 136.1 ± 13.0 | 333.9 ± 19.7 | 60.2 ± 7.8 |
| rest1 | 25.7 ± 2.6 | 28.4 ± 7.3 | 0.8 ± 1.1 | 54.9 ± 8.0 | 164.0 ± 18.0 | 32.7 ± 5.9 |
| centre1 | 104.7 ± 6.9 | 34.6 ± 3.7 | 0.7 ± 0.2 | 140.0 ± 7.8 | 347.7 ± 21.9 | 68.8 ± 8.7 |
| rest2 | 24.4 ± 1.6 | 19.8 ± 3.2 | 1.6 ± 1.7 | 45.9 ± 4.9 | 130.4 ± 10.4 | 20.5 ± 4.9 |
| centre2 | 119.6 ± 4.7 | 29.3 ± 2.1 | 1.1 ± 0.5 | 150.0 ± 6.5 | 369.3 ± 19.3 | 71.3 ± 7.1 |
| rest3 | 24.1 ± 1.2 | 18.2 ± 2.4 | 2.2 ± 2.0 | 44.4 ± 3.7 | 130.5 ± 7.7 | 16.7 ± 5.6 |
| centre3 | 125.2 ± 4.7 | 26.8 ± 1.4 | 1.0 ± 0.4 | 153.1 ± 5.9 | 378.8 ± 18.9 | 72.8 ± 6.7 |
| rest4 | 23.6 ± 1.0 | 17.8 ± 2.0 | 2.4 ± 2.1 | 43.8 ± 3.4 | 139.4 ± 5.9 | 16.6 ± 5.7 |
| centre4 | 128.0 ± 4.7 | 26.1 ± 1.1 | 0.9 ± 0.3 | 155.0 ± 5.5 | 387.0 ± 18.0 | 73.4 ± 6.7 | 

### 4.5 Continuum family

32 draws, paired across all widths and strengths. The outer-square comparison uses 12 fields. The first table shows the bounded smooth readout at every sampled scaled time. All three readouts and the paired discrepancies are in [continuum_curves.csv](scratch55/continuum_curves.csv).

| Γ | w | 0.0 | 0.125 | 0.25 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.5 | 2 | 0.182 ± 0.000 | 0.184 ± 0.000 | 0.191 ± 0.000 | 0.217 ± 0.001 | 0.257 ± 0.003 | 0.307 ± 0.004 | 0.420 ± 0.006 | 0.529 ± 0.008 | 0.696 ± 0.009 | 0.795 ± 0.009 |
| 0.5 | 4 | 0.182 ± 0.000 | 0.184 ± 0.000 | 0.192 ± 0.000 | 0.219 ± 0.001 | 0.261 ± 0.003 | 0.312 ± 0.004 | 0.425 ± 0.006 | 0.534 ± 0.008 | 0.698 ± 0.009 | 0.795 ± 0.009 |
| 0.5 | 8 | 0.182 ± 0.000 | 0.184 ± 0.000 | 0.192 ± 0.000 | 0.220 ± 0.001 | 0.261 ± 0.003 | 0.313 ± 0.004 | 0.427 ± 0.006 | 0.536 ± 0.008 | 0.701 ± 0.009 | 0.799 ± 0.009 |
| 1.0 | 2 | 0.182 ± 0.000 | 0.184 ± 0.000 | 0.192 ± 0.001 | 0.222 ± 0.003 | 0.267 ± 0.005 | 0.320 ± 0.007 | 0.433 ± 0.011 | 0.536 ± 0.014 | 0.680 ± 0.015 | 0.752 ± 0.015 |
| 1.0 | 4 | 0.182 ± 0.000 | 0.185 ± 0.000 | 0.194 ± 0.001 | 0.227 ± 0.003 | 0.274 ± 0.005 | 0.327 ± 0.007 | 0.441 ± 0.011 | 0.543 ± 0.013 | 0.686 ± 0.016 | 0.760 ± 0.016 |
| 1.0 | 8 | 0.182 ± 0.000 | 0.185 ± 0.000 | 0.195 ± 0.001 | 0.228 ± 0.003 | 0.274 ± 0.005 | 0.328 ± 0.007 | 0.442 ± 0.010 | 0.547 ± 0.013 | 0.693 ± 0.015 | 0.768 ± 0.015 |
| 2.0 | 2 | 0.182 ± 0.000 | 0.185 ± 0.000 | 0.195 ± 0.001 | 0.235 ± 0.004 | 0.288 ± 0.007 | 0.340 ± 0.010 | 0.427 ± 0.014 | 0.490 ± 0.017 | 0.555 ± 0.020 | 0.583 ± 0.019 |
| 2.0 | 4 | 0.182 ± 0.000 | 0.186 ± 0.000 | 0.202 ± 0.001 | 0.251 ± 0.005 | 0.307 ± 0.008 | 0.360 ± 0.010 | 0.448 ± 0.013 | 0.511 ± 0.016 | 0.589 ± 0.019 | 0.623 ± 0.021 |
| 2.0 | 8 | 0.182 ± 0.000 | 0.188 ± 0.000 | 0.205 ± 0.001 | 0.254 ± 0.005 | 0.308 ± 0.008 | 0.362 ± 0.010 | 0.453 ± 0.012 | 0.519 ± 0.015 | 0.596 ± 0.018 | 0.630 ± 0.019 |
| 4.0 | 2 | 0.182 ± 0.000 | 0.186 ± 0.001 | 0.201 ± 0.002 | 0.245 ± 0.004 | 0.277 ± 0.006 | 0.300 ± 0.007 | 0.330 ± 0.008 | 0.356 ± 0.009 | 0.380 ± 0.010 | 0.400 ± 0.009 |
| 4.0 | 4 | 0.182 ± 0.000 | 0.192 ± 0.001 | 0.218 ± 0.002 | 0.273 ± 0.004 | 0.308 ± 0.006 | 0.333 ± 0.006 | 0.358 ± 0.008 | 0.382 ± 0.008 | 0.412 ± 0.010 | 0.427 ± 0.011 |
| 4.0 | 8 | 0.182 ± 0.000 | 0.196 ± 0.001 | 0.230 ± 0.003 | 0.289 ± 0.006 | 0.324 ± 0.008 | 0.351 ± 0.008 | 0.385 ± 0.009 | 0.405 ± 0.009 | 0.433 ± 0.011 | 0.456 ± 0.012 | 

For each pair of widths, the table gives the signed mean difference at the grid time of maximum absolute mean difference. Its standard error is paired and pointwise at that selected time. The final column compares scaled half-sides 16 and 12 at width 8.

| Γ | Detector | 4−2 | 8−4 | outer−inner |
| --- | --- | --- | --- | --- |
| 0.5 | smooth3 | 0.006 ± 0.001 at 1.5 | 0.003 ± 0.001 at 4 | 0.000 ± 0.000 at 4 |
| 0.5 | box3 | 0.011 ± 0.001 at 1.5 | 0.005 ± 0.001 at 4 | 0.000 ± 0.000 at 3 |
| 0.5 | r2/w² | 0.763 ± 0.160 at 4 | 0.328 ± 0.113 at 4 | 1.012 ± 0.070 at 4 |
| 1.0 | smooth3 | 0.008 ± 0.004 at 4 | 0.008 ± 0.002 at 4 | 0.000 ± 0.000 at 4 |
| 1.0 | box3 | 0.014 ± 0.006 at 4 | 0.010 ± 0.003 at 4 | 0.000 ± 0.000 at 4 |
| 1.0 | r2/w² | 1.300 ± 0.088 at 2 | 0.389 ± 0.183 at 4 | 2.123 ± 0.145 at 4 |
| 2.0 | smooth3 | 0.040 ± 0.012 at 4 | 0.008 ± 0.005 at 2 | 0.001 ± 0.000 at 4 |
| 2.0 | box3 | 0.054 ± 0.017 at 4 | 0.009 ± 0.005 at 2 | 0.001 ± 0.000 at 4 |
| 2.0 | r2/w² | 4.527 ± 0.598 at 4 | 0.836 ± 0.079 at 1.5 | 3.059 ± 0.153 at 4 |
| 4.0 | smooth3 | 0.034 ± 0.007 at 1 | 0.029 ± 0.012 at 4 | 0.000 ± 0.000 at 4 |
| 4.0 | box3 | 0.053 ± 0.005 at 1.5 | 0.037 ± 0.007 at 2 | 0.001 ± 0.000 at 4 |
| 4.0 | r2/w² | 3.899 ± 0.279 at 4 | 3.546 ± 0.284 at 4 | 2.168 ± 0.062 at 4 | 

### 4.6 Fixed-energy launch and stopping radii

12 matched fields, four nested square sides. The displayed shape is the ratio of ensemble means of escaped signal and identity-detector signal. The delete-one-field jackknife supplies each SE, including for differences. The complete launch and detector readouts and the identity-signal means are in [resolvent.csv](scratch55/resolvent.csv). Heights and energies are in units of J.

| b/J | E/J | point signal at 69 | point at 69 | 69−41 | 81−69 | rest4 at 69 | 69−41 | 81−69 | centre4 at 69 | 69−41 | 81−69 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.15 | -8 | 0.001 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.021 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.020 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.15 | -6 | 0.016 ± 0.009 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.025 ± 0.004 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.020 ± 0.004 | 0.000 ± 0.000 | -0.000 ± 0.000 |
| 0.15 | -5 | 0.017 ± 0.007 | 0.000 ± 0.000 | -0.000 ± 0.000 | -0.000 ± 0.000 | 0.021 ± 0.002 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.024 ± 0.004 | -0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.15 | -4 | 0.070 ± 0.036 | 0.000 ± 0.000 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.028 ± 0.003 | -0.000 ± 0.000 | 0.000 ± 0.000 | 0.027 ± 0.003 | 0.000 ± 0.000 | -0.000 ± 0.000 |
| 0.15 | -3 | 0.068 ± 0.020 | 0.001 ± 0.000 | -0.000 ± 0.000 | -0.000 ± 0.000 | 0.044 ± 0.005 | -0.000 ± 0.000 | 0.000 ± 0.000 | 0.041 ± 0.004 | -0.000 ± 0.000 | -0.000 ± 0.000 |
| 0.15 | -2 | 0.062 ± 0.010 | 0.003 ± 0.001 | -0.000 ± 0.000 | 0.000 ± 0.000 | 0.038 ± 0.003 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.045 ± 0.004 | -0.000 ± 0.000 | -0.000 ± 0.000 |
| 0.15 | 0 | 0.131 ± 0.032 | 0.003 ± 0.000 | -0.000 ± 0.000 | 0.000 ± 0.000 | 0.043 ± 0.005 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.057 ± 0.007 | -0.000 ± 0.000 | -0.000 ± 0.000 |
| 0.15 | 2 | 0.137 ± 0.031 | 0.003 ± 0.001 | -0.000 ± 0.000 | -0.000 ± 0.000 | 0.040 ± 0.003 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.043 ± 0.005 | 0.000 ± 0.000 | -0.000 ± 0.000 |
| 0.15 | 4 | 0.029 ± 0.010 | 0.001 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.037 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.034 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.15 | 6 | 0.015 ± 0.010 | 0.000 ± 0.000 | -0.000 ± 0.000 | -0.000 ± 0.000 | 0.020 ± 0.005 | -0.000 ± 0.000 | -0.000 ± 0.000 | 0.018 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.15 | 8 | 0.001 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.042 ± 0.018 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.042 ± 0.019 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.03 | -8 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.021 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.020 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.03 | -6 | 0.006 ± 0.003 | 0.000 ± 0.000 | -0.000 ± 0.000 | -0.000 ± 0.000 | 0.043 ± 0.023 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.025 ± 0.014 | -0.000 ± 0.000 | -0.000 ± 0.000 |
| 0.03 | -5 | 0.004 ± 0.001 | 0.003 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.028 ± 0.012 | -0.000 ± 0.000 | 0.000 ± 0.000 | 0.031 ± 0.010 | -0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.03 | -4 | 0.044 ± 0.020 | 0.014 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.044 ± 0.012 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.059 ± 0.015 | -0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.03 | -3 | 0.083 ± 0.053 | 0.020 ± 0.006 | 0.000 ± 0.001 | 0.000 ± 0.000 | 0.100 ± 0.020 | -0.002 ± 0.002 | 0.000 ± 0.000 | 0.087 ± 0.010 | -0.002 ± 0.001 | 0.000 ± 0.000 |
| 0.03 | -2 | 0.040 ± 0.008 | 0.073 ± 0.026 | -0.001 ± 0.000 | 0.000 ± 0.000 | 0.118 ± 0.015 | -0.002 ± 0.001 | -0.000 ± 0.000 | 0.124 ± 0.014 | -0.002 ± 0.001 | -0.000 ± 0.000 |
| 0.03 | 0 | 0.146 ± 0.052 | 0.052 ± 0.012 | 0.001 ± 0.001 | 0.000 ± 0.000 | 0.135 ± 0.025 | 0.001 ± 0.001 | 0.000 ± 0.000 | 0.149 ± 0.016 | 0.001 ± 0.001 | 0.000 ± 0.000 |
| 0.03 | 2 | 0.137 ± 0.047 | 0.058 ± 0.012 | -0.001 ± 0.001 | 0.000 ± 0.000 | 0.106 ± 0.013 | 0.001 ± 0.001 | -0.000 ± 0.000 | 0.111 ± 0.021 | 0.000 ± 0.001 | -0.000 ± 0.000 |
| 0.03 | 4 | 0.012 ± 0.004 | 0.011 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.084 ± 0.022 | 0.001 ± 0.001 | 0.000 ± 0.000 | 0.067 ± 0.016 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.03 | 6 | 0.034 ± 0.033 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.017 ± 0.009 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.015 ± 0.008 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| 0.03 | 8 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.066 ± 0.130 | 0.000 ± 0.000 | -0.000 ± 0.000 | 0.063 ± 0.141 | 0.000 ± 0.000 | -0.000 ± 0.000 | 

8 separate fields in the diamond stop test. The tested Manhattan radii are (20, 28, 36, 44, 52, 60, 68, 76, 84, 92, 100, 108). The table gives the number halted by the cap and the mean ± SE and range of the first passing radius among those halted. Right censoring is explicit. Stops use the formula in §3.4 with floating-point sparse solves.

| b/J | E/J | stopped | mean radius | range |
| --- | --- | --- | --- | --- |
| 0.15 | 0 | 8/8 | 27.0 ± 1.0 | 20–28 |
| 0.15 | 2 | 8/8 | 27.0 ± 1.0 | 20–28 |
| 0.15 | 3 | 8/8 | 27.0 ± 1.0 | 20–28 |
| 0.15 | 4 | 8/8 | 20.0 ± 0.0 | 20–20 |
| 0.15 | 5 | 8/8 | 20.0 ± 0.0 | 20–20 |
| 0.15 | 6 | 8/8 | 20.0 ± 0.0 | 20–20 |
| 0.15 | 8 | 8/8 | 20.0 ± 0.0 | 20–20 |
| 0.03 | 0 | 8/8 | 73.0 ± 2.6 | 60–84 |
| 0.03 | 2 | 8/8 | 63.0 ± 4.0 | 44–84 |
| 0.03 | 3 | 8/8 | 53.0 ± 2.8 | 44–68 |
| 0.03 | 4 | 8/8 | 43.0 ± 3.5 | 28–52 |
| 0.03 | 5 | 8/8 | 24.0 ± 1.5 | 20–28 |
| 0.03 | 6 | 8/8 | 20.0 ± 0.0 | 20–20 |
| 0.03 | 8 | 8/8 | 20.0 ± 0.0 | 20–20 |

## 5. What failed and what is there instead

- **S1, FALSE as written.** The standard deviation of the quenched mean can shrink like \(0.28\sigma/w\), while the annealed spectral standard deviation is at least \(\sigma\). A variance lower bound by itself is not a lower bound on mass outside any specified interval. At this disorder the sampled histograms quantify the broad mass directly. Carrier selection redistributes the weights and can greatly reduce centre weight. It cannot exactly remove an energy interval. Equations (7)–(8) give an energy-selective alternative with an explicit resolution and signal cost.
- **S2, correct with qualifications.** The input has off-diagonal site kernels and a small-transfer approximation in norm. The existing point population data describe only diagonal launches. Exact Hermite amplitudes can be translated with their disorder labels and added coherently, or the packet can be used as the new initial condition. Detector-only changes permit reusing a forward amplitude trial and require new readouts.
- **S3 and S4, sampled verdict.** The rest packet reduces the \(41\to69\) drift by about a factor of three at \(w=4\). The centre carrier increases it compared with the point. In the 12-field band decomposition, \(0.072(12)\) of the point's \(0.094(13)\) sharp-box drift comes from \(|E|<2J\), compared with \(0.075(4)\) of \(0.094(5)\) for the width-four centre carrier. The width-four rest packet has \(0.0145(8)\) from the centre, \(0.0112(26)\) from \(2\le |E|/J<4\), and \(0.0014(32)\) from \(|E|\ge4J\). For the smooth readout the corresponding rest contributions are \(0.0101(6),0.0083(21),0.0008(23)\). This supports the centre explanation for the point and centre launches, with an important shoulder contribution for rest packets. Switching the same launch from a sharp \(B_{10}\) to the smooth readout reduces its patch drift by roughly one quarter to one third, while increasing the sharp box to \(B_{15}\) increases the drift. The radial smooth detector changes geometry as well as sharpness. These data do not isolate an infinitesimal smoothing of a fixed square cut. At \(Jt\approx497\) on side 69 the normalized deficit from the patch plateau remains \(0.072(16)\) for point \(B_{10}\), \(0.103(28)\) for width-two rest \(B_{10}\), and \(0.058(14)\) for width-four rest \(B_{10}\). Shape curves are similar in time scale without a collapse for all widths and detectors. On the six matched side-81 fields, the \(69\to81\) sharp-box changes are \(0.014(6)\) for the point, \(0.002(6)\) for width-four rest and \(0.016(4)\) for width-four centre. The corresponding smooth changes are \(0.011(4),0.001(4),0.011(3)\). The point plateau \(0.468(27)\) on these six side-81 fields should be compared only with their own side-69 plateau. The raw second moment has large patch drift and its absolute \(0.01\) criterion remains unresolved.
- **S3 and S4, theorem scope.** Time growth of the existing sufficient cutoffs persists. It is an algorithmic bound on these constructions. The zero-detuning two-level formula explains which resonances a smoothed detector might suppress. It gives no benchmark lower bound on a late correction. Finite-query sampling obstruction is separate from finding a uniform majorant for the averaged signal.
- **Fixed-energy comparison.** On side 69 the sampled point-launch shell lengths in \(12\le r\le24\) are \(9.84(58)\) sites for \(|E|<2J\), \(3.42(28)\) for \(4\le |E|/J<5\), and \(0.66(20)\) for \(6\le |E|/J<8\). The source-disc test shows the same ordering at lower positive height. At \(b/J=0.03\), the largest absolute \(41\to69\) change for the *point* \(B_{10}\) shape over the energy grid is \(0.0011(11)\), at \(E=0\). Across all nine launches the largest change is \(-0.0024(13)\), at \(E=-2J\) for the width-four centre carrier. The largest \(69\to81\) absolute change for that detector is about \(2.2\cdot10^{-5}\), with SE \(3.4\cdot10^{-5}\). The fact that the sampled positive-height values are stable on the tested squares is compatible with a much larger radius for a uniform exterior error on each field. In the wings the raw signal can be very small, so a stable patch comparison of ratios does not make the ratios precise across fields.
- **S5, partly correct.** The dimensional scaling and phase cancellation are exact. The same calculation exposes the large second moment on the scaled energy axis, and (10) counts an ultraviolet sector that is small in weight but high in energy. We have no deduction of the sketch's \(k\ell\) claims or exponential localization-length formula from these results. The bounded smooth payoff collapses fairly closely at \(\Gamma\le2\) between widths 4 and 8: the maximum mean differences on the grid are \(0.003(1),0.008(2),0.008(5)\) for \(\Gamma=0.5,1,2\), respectively. At \(\Gamma=4\) the corresponding \(0.029(12)\) remains larger, following \(0.034(7)\) between widths 2 and 4. The scaled second moment still responds strongly to enlarging the box at \(\tau=4\), by \(1\) to \(3\) scaled length units squared in the tested cases. The bounded payoffs are much less sensitive to that enlargement. None of these comparisons tests the all-time limit.
- **S6, what is proved.** The far-energy sector admits explicit confinement. At most \(2.74\cdot10^{-6}\) of each tested launch is there. That sector is safe to remove at the effect error in §3.6. A uniform benchmark estimate for the much larger remaining component still needs a central-band estimate or a genuine late-time gap bound.

## 6. What to do next

The event in each odds estimate is obtaining a proof and a numerical interval of the stated width in one comparable follow-up campaign, including the actual infinite-lattice endpoint. I found no existing certification of either target in the project or the sources examined.

1. **ESTIMATE, 25%.** At \(\sigma/J=2.309\) launch \(\psi_{2,0}\) on the infinite plane and read out \(D=|\psi_{2,0}\rangle\langle\psi_{2,0}|\). Enclose \(t\mapsto \mathbb E|\langle\psi_{2,0},U_t\psi_{2,0}\rangle|^2\) in a full width-\(0.01\) interval for every \(t\in[0,\infty]\). This is a mode-matched return measurement on the averaged channel. Its positive gap law admits the moment and Abel machinery of fm-return, and the detector fits a single backward Hermite vector. Truncating the packet in both launch and readout charges at most twice its square-root spatial tail, by trace/observable duality. The missing steps are a width-\(0.01\) enclosure of the zero-gap atom and an effective bound on the transform of the neighbouring non-atomic gap law. Positivity or an Abel bracket alone does not give the second step.
2. **ESTIMATE, 10%.** At the same disorder launch \(\psi_{4,0}\), with \(D_f=1-\exp(-|X|_2^2/100)\), and enclose \(S_{\psi_{4,0},f}(t)\) to full width \(0.01\) for every \(t\in[0,\infty]\). This is an averaged escape with a specified spatial response. Its plateau has a smaller sampled patch drift than point \(B_{10}\) escape, and the exclusive effect of the detector on time interpolation can be charged by (6). The retention complement beyond \(|x|_\infty>28\) contributes at most \(e^{-28^2/100}<4\cdot10^{-4}\), so finite local readouts suffice at the requested tolerance. The missing work is a field-averaged small-gap bound for the retained launch/detector pair. As a finite-resolution milestone, certify the \(b/J=0.03\), \(E/J\in\{-5,-4,-3,-2,0\}\) fixed-energy signals and ratios with global failure probability \(10^{-3}\) and half-width \(0.005\). Formula (8) and the sampled stops give leverage on spatial truncation at this milestone. They do not give a \(b\downarrow0\) extrapolation or substitute for the ordinary-time tail. Odds for the milestone are 65%, conditional on a workable bound on the small-denominator and ensemble quadrature costs.

## 7. Reproduction

The inputs are generated from saved seeds by NumPy's default PCG64 generator and SeedSequence. The draws are indexed in the scripts and retained as per-field aggregate arrays, not as dense matrices or full eigenvector tables. The seed families are 5512309 for the benchmark and its matched resolvent squares, 551230912 for the continuum draws, and 551230956 for the independent single-energy stopping test. The additional side-81 fields use an independently seeded outside region, sharing the interior with the corresponding benchmark draw. [reproduce.sh](scratch55/reproduce.sh) contains the commands and precision split. The numerical environment used NumPy 2.5.4 and SciPy 1.18.1 with their bundled OpenBLAS, under a common three-CPU affinity and nice level 10. Plotting is via Matplotlib. The report's tables are regenerated by [analyze.py](scratch55/analyze.py) and saved in [tables.md](scratch55/tables.md). The raw and summarized output files are under [scratch55](scratch55/).

## 8. Three-sentence answer

The point launch makes the benchmark harder because it gives more weight to the slowly spreading band centre, while a rest packet reduces that weight without producing a narrow spectral line. Smoothing the detector further reduces the sampled patch dependence, but all four launch–detector combinations retain a late correction and the test supplies no all-time error bound. Wave packets are a useful operational benchmark for the averaged channel, and the fixed-energy resolvent readout is the more direct test when genuine energy selection is the goal.
