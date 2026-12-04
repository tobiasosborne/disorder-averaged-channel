# The residence cone, virtual visits, and the time needed to see a resonance

## Results in one page

**D — What the fields describe.** The blow-up measures residence in units of one disorder time. The onsite interaction and hopping then contain only \(h=J/\sigma\), but each branch must still spend a total of \(\sigma t\) units somewhere. A marked subgraph has a time-independent meaning after supplying its two Laplace frequencies. Its correlation functions are products of Green functions of the *whole depleted lattice*, with the same disorder on both branches. The undamped common radial direction of the cone is where spectral poles can survive. No frequency or boundary condition is selected by the local change of units. Thus H1 identifies the local action correctly and overstates its autonomy.

**D — What to eliminate.** Retain two specified endpoints and integrate all other sites at complex energy. At fixed disorder the result is exactly quadratic in the endpoint fields. The random diagonal shifts, the effective hopping \(g\), and their correlations between copies include every excursion into the surrounding lattice. The expansion in the hopping between large and small fields in the original time integral has no small parameter. At a positive energy resolution \(\eta\), the effective hopping that controls a bound on the signal is
\[
 \kappa=\frac{|g|}{\sqrt{\det(I+W^*W)}},
\]
where the two columns of \(W\) are the waves induced in the depleted lattice by unit endpoint amplitudes. Both the hopping and this normalization matter. H2 works as an energy-dependent elimination, with no assumption that the eliminated fields had small residence.

**D — Strongest result.** For the infinite Gaussian square lattice, let \(P_1\) denote escape outside the centered \(3\times3\) square and use the ordinary time average from zero to \(T\). Along **every** sequence \(h\downarrow0,\ JT\to\infty\),
\[
 \boxed{\displaystyle
 \overline P_1(T)\ \sim\ {4\over\sqrt3}\,h^2
       \log\!\big(\min\{JT,1/h\}\big).}                                      \tag{A}
\]
This includes the pre-saturation window and late windows, even when the ratio of the two logarithms does not have a limit. It resolves only the leading logarithm, so it does not determine the additive \(O(1)\) position or shape of the crossover inside the logarithm. This derivation has not been independently refereed. The proof in §§3–5 uses the exact endpoint integral, a uniform spatial comparison from REPORT2, and positivity to pass from exponential to ordinary windows. It uses no numerical fit or asserted time law from another worker.

**D — Where the logarithm lives.** At energy resolution \(\eta\) in units of \(\sigma\), a virtual intermediate contributes \(h^2\,d|p|/|p|\) for dressed detuning \(h\ll|p|\ll\min(1,h^2/\eta)\). At larger detuning the endpoint transfer takes too long. At smaller detuning the intermediate absorbs appreciable eigenvector norm. The bound at each energy that distinguishes these mechanisms holds at every disorder, with constant \(1/2\) in (7). The logarithm has a radial representation in the blown-up fields *after* taking the modulus of a virtual propagator. It comes from a long interval of common scaled times, rather than a dilation symmetry of the bare onsite factor. Multiple detunings produce multiple logarithms subject to the normalization of the entire eigenvector. For the axial distance-two plateau, the intermediate’s logarithmic eigenvector intensity converges to a uniform distribution (§6, equation (12)). This is the qualified content of H3.

**P/D — What is stratified.** The fixed-\(Jt\) expansion is genuinely indexed by simplex faces. Its terms involve integer powers of \(1/(\sigma t)\) and no logarithms on a fixed face pair. At fixed \(h\), a smooth probe of the two residence fractions on a finite patch sees *two copies of the same eigenvector intensity* in the large-time disorder average (§6). That law has full support coordinates almost surely. It gives an autonomous limit for those tests. An expansion of the full physical-ray kernel in powers and logarithms indexed by condensed sets, as in H4, remains unproved. [REPORT3, §§3, 5, 8](REPORT3.md) · [Referee qualifications](REVIEW3.md)

**C — Next theorem and odds.** I would first derive the order-\(h^2\) crossover function for \(JT\asymp 1/h\) after subtracting the leading logarithm, or at least its difference between two such windows. I give the *difference* about even odds using (6), since subtraction removes the long common logarithmic interval and leaves frequency-dependent tails to control. At \(\sigma=2.309J\), the coordinate commutator gives \(\kappa\le 2h/\|x-o\|_\infty\) for every sea and energy. This yields an explicit infinite-lattice plateau bound per landing, of order \(\sqrt{\log d}/d\) at distance \(d\), in (7b). I give the present argument below 10% odds of producing a useful full-spectrum, infinite-volume plateau value there without a new spatial estimate. These odds are judgments.

P denotes a result proved in a linked source, D a derivation here (including explicitly indicated consequences of P), N a numerical identity check, and C a conjecture or judgment. Throughout, energies in resolvents and potentials \(v=V/\sigma\) are dimensionless, \(H_1=H/\sigma=\operatorname{diag}v-hA\), \(\rho(v)=e^{-v^2/2}/\sqrt{2\pi}\), and \(M=\|\rho\|_\infty\). Write \(s=\sigma t\) for dimensionless time.

## 1. What survives the blow-up

1. **D.** In REPORT3 (19) multiply *each physical* boson, fermion and fermionic dual by \(\sqrt{\sigma}\) to obtain the fields \(Y=(z,\xi)\) and \(\bar Y\). Equivalently multiply the unit-time fields by \(\sqrt{s}\). Put \(q_i^\nu=\bar Y_i^\nu Y_i^\nu=|z_i^\nu|^2+\bar\xi_i^\nu\xi_i^\nu\), \(K_\nu=\bar Y^\nu A Y^\nu\), \(m_\nu=\xi_x^\nu\bar\xi_o^\nu\). The flat supermeasure with the ordering of (19) is invariant site by site. Each physical mark becomes \(m_\nu/\sigma\), and its delta becomes \(\sigma\delta(s-\sum q_i^\nu)\). The answer is exactly
   \[
    \int DY^+DY^-\,m_+m_- \prod_{\nu=\pm}\delta(s-\textstyle\sum_i q_i^\nu)
       \exp\{ih(K_+-K_-)-\tfrac12\sum_i(q_i^+-q_i^-)^2\}.                 \tag{1}
   \]
   The bosonic body of \(q\) is the proposed \(\lambda=s l\). The integration is over the full ambient fields, including unequal radii, with the original finite Taylor prescription for the superdeltas. On a fixed finite patch the mass in either constraint rules out a configuration with every \(q_i=O(1)\) as \(s\to\infty\).

2. **D.** Give the two constraints independent totals and Laplace transform them with parameters \(s_\nu\), \(\Re s_\nu>0\). On a depleted set \(D\) the exponent gains \(-\sum_{\nu,i\in D}s_\nu q_i^\nu\). Linearize the squared difference with one common standard Gaussian \(v_i\) per site. The two super-Gaussians then have kernels \(K_\nu^{\rm op}=s_\nu+i\nu H_{1,D}=i\nu(H_{1,D}-z_\nu)\), \(z_\nu=i\nu s_\nu\), with \(\nu=\pm1\). Their vacuum determinants cancel. An oriented bilinear insertion gives \((K_\nu^{\rm op})^{-1}=-i\nu G_D(z_\nu)\). Additional marks give Wick contractions, including minors for antisymmetrized lines. Thus sea correlations, with specified sources, are precisely shared-disorder, retarded/advanced Green correlations. Inverse Laplace transformation still uses two frequencies. No special energy, in particular zero, follows from (1). The ordinary supersymmetric resolvent representation is known. The self-avoiding expansion used for fractional moments is a further sequence of resolvent identities and inequalities. [Supersymmetric Green functions](https://arxiv.org/abs/math-ph/0310021) · [REPORT2, §3](REPORT2.md)

3. **D.** The regulator is essential when dropping the time constraints. Along equal bosonic radii the disorder factor has modulus one. For a finite nonempty depleted graph the mean local spectral density is strictly positive at every real energy: separate the independent Gaussian common scalar shift and convolve the conditional root spectral measure with its positive Gaussian density. Hence \(\mathbb E\sum_j|G_{ji}(E+i\eta)|^2=\mathbb E\Im G_{ii}/\eta\) diverges as \(\eta\downarrow0\). An unmarked supersymmetric vacuum can equal one while marked moments diverge. For real \(h\), positive imaginary parts suffice at every strength. A resolvent Taylor series in a hopping increment \(\delta h\) has the uniform sufficient disk \(4|\delta h|<\min_\nu|\Im z_\nu|\) about any real \(h\), by the resolvent identity and \(\|A\|\le4\). Fixed finite-time propagators have entire hopping series. Neither fact gives a positive uniform disk for the zero-width *absolute* expansion. The fractional-moment majorant has a separate sufficient condition \(h^s c_s\mu_{\rm SAW}<1\), \(0<s<1\). There is no identified singularity of the local theory between the certified value \(1/17.40\) and \(1/2.309\), or established real-axis convergence radius spanning them. [REPORT2, §3](REPORT2.md)

4. **D.** To display mixed scales, on an arbitrary candidate set \(C\) write \(Y_i^\nu=\sqrt{s}\,X_i^\nu\), \(L_i^\nu=\bar X_i^\nu X_i^\nu\), leaving \(Y_j^\nu\) on \(D=C^c\). Each branch hopping splits into \(hs\,\bar X A_{CC}X\), \(h\bar Y A_{DD}Y\), and \(h\sqrt{s}(\bar X A_{CD}Y+\bar Y A_{DC}X)\), all multiplied by \(i\nu\). The onsite costs are \(s^2(\Delta L)^2/2\) on \(C\) and \((\Delta q)^2/2\) on \(D\). Each constraint is \(s^{-1}\delta(1-\sum_C L-\sum_Dq/s)\). Each rescaled mark acquires \(s^{(\mathbf1_C(o)+\mathbf1_C(x))/2}\). All measure factors cancel. This is a chart for **any designated set**. An exact partition by small commuting radii uses a smooth function \(\chi\) equal to one on \([0,1]\) and zero on \([2,\infty)\). For arbitrary \(b_0>0\) put \(c_i=\chi(|z_i^+|^2/b_0)\chi(|z_i^-|^2/b_0)\) and insert \(1=\sum_C\prod_{i\notin C}c_i\prod_{i\in C}(1-c_i)\) before the chart substitution. Membership in \(C\) only certifies that at least one branch can exceed the cutoff. The transition region and unmatched branches remain in the formula. Even \(1\ll q\ll s\) is allowed. Literal radial cutoffs prevent the Gaussian elimination below. The exact elimination keeps the entire sea integration domain.

5. **D.** At fixed \(v_D,z_\nu\) set \(B=hA_{DC}\), \(\Sigma_\nu=B^TG_D(z_\nu)B\). Completing the super-Gaussian square gives the endpoint kernel \(i\nu(H_{1,C}-z_\nu-\Sigma_\nu)\), with unit sea determinant. The induced contribution to the exponent is \(i\nu\bar Y_C^\nu\Sigma_\nu Y_C^\nu\). Introducing a multiplier \(\gamma\) on the cross bonds multiplies \(\Sigma\) by \(\gamma^2\). The conditional quadratic kernel has **zero** higher-order remainder. The inverse kernel includes all repeated excursions. Inverse frequency transformation yields a time convolution with sea propagation. Averaging the exponential over the sea disorder induces interactions. Explicitly put \(X_\nu=\bar Y_C^\nu\Sigma_\nu Y_C^\nu\) and \(Z=iX_+-iX_-\). The logarithm of the sea factor has Taylor coefficients \(\gamma^2\mathbb EZ+\gamma^4\mathbb E(Z-\mathbb EZ)^2/2\). The mixed term is \(+\gamma^4\operatorname{Cov}(X_+,X_-)\), without conjugating the advanced variable again. Odd powers vanish. There is also the original onsite interaction on \(C\). At fixed commuting sources and positive widths this expansion is local at \(\gamma=0\) (nilpotents by differentiation), with next order \(O(\gamma^6)\). For example \(\|\Sigma_\nu\|\le16h^2/|\Im z_\nu|\). In the commuting body \(|\gamma^2 Z|\le16|\gamma|^2 h^2\sum_\nu\|Y_C^\nu\|^2/|\Im z_\nu|\). A cumulant truncation needs this bound small or another estimate on its fluctuations. With \(\|Y_C\|^2\asymp s\), physical cross bonds and shrinking widths, it supplies no controlled second-order truncation. For marks outside \(C\) one must differentiate the corresponding sea sources before setting them to zero.

## 2. Faces, contact terms and symmetry

1. **P/D.** At one matched site the commuting body is a real cone over \(S^1\times S^1\). Both phases collapse at the tip. On the regular part \(r_\pm=|z_\pm|^2\), the flat measures are \(dr_\pm\,d\theta_\pm/(2\pi)\). Inserting a scalar \(\delta(r_+-r_-)\) leaves \(dr\) and the two Haar angles. Disintegration fixes this radial measure. The product over sites is stratified by the common support. On a support of size \(k\) the equal-time slice has an open \((k-1)\)-simplex of radii and \(2k\) angles. Modulo the two redundant global phases its dimension is \(3(k-1)\). Sitewise common phase rotations generally change the hopping. Only \(k-1\) normal differences are independent on a shared sliced face. The two odd fields and their independent duals (one field-dual pair per branch) remain Cartesian symbols at the origin. A superdifference delta is a nilpotent translation of an ordinary one, and its derivatives act on faces. [REPORT3, §§1–3, 8](REPORT3.md)

2. **P/D.** A precise induced integration rule for the original observable uses exact supports \(S,S'\). In dropped simplex coordinates it is
   \[
   f_{S,a}(l)\,\overline{f_{S',a}(l')}\,
   e^{-s^2|l-l'|^2/2}\,dl_S\,dl'_{S'},\qquad a=Jt .
   \]
   Each missing coordinate has a delta at zero. Here \(f\) is the restricted cofactor of REPORT3 (1) on its open face, including its torus average. The singleton return has mass one. These weights are generally complex or signed. In a matching layer with \(k=|S\cup S'|\), the leading normal volume is \((2\pi)^{(k-1)/2}s^{-(k-1)}/\sqrt{k}\) times the standard zero-sum Gaussian probability of the allowed sign cone, multiplied by the integral of the two face traces on the common face. Higher terms are one-sided Gaussian moments of directional derivatives of the analytic overlap in REPORT3 (5). For fixed \(a\) the possible powers are \(s^{-(k-1+j)}\), \(j=0,1,\ldots\), with zero coefficients allowed and no logs. For \(k=1\) the singleton term is exact. The local smooth-test contact in step 4 of REPORT3’s hard-constraint discussion is evaluation of the empty body with coefficient one, followed by \(\sqrt{\pi/2}\,[B_F(0+)+B_F(0-)]/s\). Angular integration or a formal induced surface area alone loses this term. [REPORT3, §§3, 8, including “Why a hard superconstraint is insufficient”, step 4](REPORT3.md)

3. **D/P.** In the complex-linear convention the raw hopping and quartic form admit a global retarded/advanced indefinite isometry. Real-symmetric hopping has the enlarged real-linear convention described in REPORT3. The two fixed totals break the continuous boost. The branch-preserving global group is \(U(1|1)_+\times U(1|1)_-\) in the stated convention, with marks as tensor sources. A nonzero retarded/advanced regulator also selects branch norms. There is a dilation *change-of-variables identity*. For a regulated test \(F\), let \(\mathcal E F=\partial_u F(e^{u/2}Y,e^{u/2}\bar Y)|_{u=0}\). In the uncut transformed theory,
   \[
   0=\int \big[\mathcal EF+
    F\{ih(K_+-K_-)-\sum_i(\Delta q_i)^2-\sum_{\nu,i}s_\nu q_i^\nu\}\big]\,d\mu .
   \]
   Flat Berezin scaling supplies no constant. Fixed totals give additional differentiated deltas. Cutoffs give their own derivatives. The cone as a set is dilation invariant, whereas (1) changes under dilation even at \(h=0\) off the matched surface. The exact odd Ward identity is a different identity, e.g. \(Qz=\xi,\ Q\bar\xi=-\bar z\) on either branch. There is no dilation Ward identity setting the action variation to zero by itself. [REPORT3, §8 and referee §2](REVIEW3.md)

4. **P/D.** To recover the first-order kernel, hold \(a\) fixed. For a neighbor \(x\) only the common support \(\{o,x\}\) can enter its \(s^{-1}\) coefficient. The cofactor trace there is \(iaJ_0(2a\sqrt{l(1-l)})\). The zero-sum Gaussian gives \(\sqrt{\pi}/s\) in one dropped coordinate. Thus the neighbor coefficient is \(\sqrt\pi\,a^2\int_0^1 J_0(2a\sqrt{l(1-l)})^2\,dl\). Conservation gives the negative degree times this coefficient at return. All unions of size at least three, including sea visits, cost \(O_a(s^{-2})\) in spatial \(\ell^1\) by REPORT3 (9). This obtains (3) on the lattice. It is an exact-support restriction in a different limit from the unrestricted two-endpoint Schur complement. At fixed \(h\) the constants grow with \(a=hs\), and even interior normal phase derivatives survive at arbitrarily high orders. In a compact simple spectral chart around a clean stationary gap manifold of codimension \(c\), stationary phase gives terms \(e^{it\omega}t^{-c/2-j}\), \(j\ge0\), with coefficients involving the transverse spectral Hessian. Neither \(c\) nor \(\omega\) is specified by the number of cone tips. Nodal and repeated-level neighborhoods prevent this calculation from assigning global powers to the physical-ray strata. [Face expansion and regular stationary manifolds, REPORT3 §§3–4](REPORT3.md)

## 3. Exact endpoint integration at positive energy resolution

1. **D.** Fix distinct \(o,x\). Retain \(C=\{o,x\}\), and put \(G=(H_{1,D}-E-i\eta)^{-1}\), \(z=E+i\eta,\ \eta>0\). Let \(b_i=hA_{Di}\), \(w_i=Gb_i\), \(W=(w_o,w_x)\), \(a_i=b_i^TGb_i\), \(g=hA_{ox}+b_o^TGb_x\). The endpoint block of the full Green function is the inverse of
   \[
   \begin{pmatrix}v_o-z-a_o&-g\\-g&v_x-z-a_x\end{pmatrix}.                 \tag{2}
   \]
   The effective Hamiltonian diagonal is \(v_i-a_i\) and the off-diagonal entry is \(-g\). With \(r=g/(v_x-z-a_x)\), define
   \[
   D(r)=1+|r|^2+\|w_o+r w_x\|^2,\qquad \zeta=z+a_o+gr .                  \tag{3}
   \]
   Applied to a source at \(o\), the full column is \((1,r,w_o+r w_x)/(v_o-\zeta)\) in endpoint/sea ordering. Taking the imaginary part of the resolvent equation, or the norm of that column, gives \(\Im\zeta=\eta D(r)\).

2. **D.** Use the exponential time window with rate \(2\eta\) in dimensionless time. The Fourier transform of \(\mathbf1_{s>0} e^{-\eta s} e^{-isH_1}\) at \(E\), with kernel \(e^{iEs}\), is \(-i(H_1-E-i\eta)^{-1}\). Plancherel gives
   \[
   \mathcal P_\eta(x)=2\eta\int_0^\infty e^{-2\eta s}p_{s/\sigma}(x)\,ds
      =\int_{\mathbb R}\mathbb E_D I_\eta(E)\,dE,\qquad
   I_\eta(E)={\eta\over\pi}\mathbb E_{v_o,v_x}|(H_1-z)^{-1}_{xo}|^2 .     \tag{4}
   \]
   Here \(I_\eta\) is conditional on the sea. With \(P_b(u)=b/[\pi(u^2+b^2)]\), integration at the root gives the exact positive formula
   \[
   I_\eta(E)=\int \rho(v_x)\,(P_{\eta D(r)}*\rho)(\Re\zeta)
                      \frac{|r|^2}{D(r)}\,dv_x .                         \tag{5}
   \]
   Equations (2)–(5) also hold for the infinite lattice at positive \(\eta\), by the bounded resolvent and finite-rank coupling. This integrates the disorder on the retained endpoints while preserving the full random sea.

3. **D.** On a finite patch at a real energy off the depleted poles, \(r\) becomes real, \(v_x=E+a_x+g/r\), \(v_o=E+a_o+gr\) at the pole. With \(dv_x=|g|\,dr/r^2\) as positive Jacobian, (5) at \(\eta=0\) gives
   \[
   I_0(E)=|g|\int {\rho(E+a_o+gr)\rho(E+a_x+g/r)\over
                              1+r^2+\|w_o+rw_x\|^2}\,dr.                 \tag{6}
   \]
   Bounded convergence in \(v_x\) at generic \(E\) suffices. Disconnected endpoints give zero. This is REPORT2 (10), now identified as the zero-width member of the same positive-window family. The equality after energy integration also follows from spectral averaging at the root. [REPORT2, §§3, 5](REPORT2.md)

4. **D — A symmetric resolution bound.** Write \(A_0=1+\|w_o\|^2,\ C_0=1+\|w_x\|^2,\ B_0=w_o^*w_x,\ d_0=A_0 C_0-B_0^2=\det(I+W^*W)\). Reality and symmetry of the depleted Hamiltonian imply \(B_0\) real, \(\Im g=\eta B_0\), \(\Im(z+a_x)=\eta C_0\). In (5) bound both densities by \(M\), and put \(q=v_x-z-a_x\). The remaining rational function is
   \[
   {|g|^2\over A_0|q+gB_0/A_0|^2+|g|^2d_0/A_0}.
   \]
   Its scalar Lorentzian integral is explicit since the imaginary shift in the completed square has magnitude \(\eta d_0/A_0\). This proves, configuration by configuration in the sea,
   \[
    \boxed{ I_\eta(E)\le
      \min\!\left\{M,\ \pi M^2\,{\kappa^2\over\sqrt{\kappa^2+\eta^2}}\right\},
       \quad \kappa={|g|\over\sqrt{d_0}},\qquad \pi M^2=\tfrac12 .}       \tag{7}
   \]
   The other bound uses \(|r|^2/D(r)\le1\) in (5). The factor \(d_0\ge1+\|w_x\|^2\) measures the intermediate norm, and \(\kappa/\sqrt{\kappa^2+\eta^2}\) suppresses unresolved transfer. Taking \(\eta\) of order \(1/(\sigma T)\) resolves dimensionless splittings on that scale. No deterministic assertion about a sharp time cutoff of an individual unitary history is required.

5. **D — A spatial estimate at every disorder.** The normalized hopping satisfies a deterministic bound stronger than the resolvent norm estimate. Let \(d=\|x-o\|_\infty>0\), and let \(F\) be multiplication by a lattice coordinate attaining that separation, signed and clipped between its endpoint values. Only bonds along that axis contribute to \([H_1,F]\), so its operator norm is at most \(2h\) by the absolute row and column sums. Let \(Y\) be the two full induced columns with endpoint block \(I_2\) and sea block \(W\). Thus \((H_1-z)Y\) has support at the endpoints, with endpoint block \(S_z\) equal to the matrix in (2). Using the ordinary **transpose** gives the exact identity
   \[
     Y^T[H_1,F]Y=S_z^T F_C-F_C S_z,\qquad
     d|g|=|Y_o^T[H_1,F]Y_x|.
   \]
   The first equality uses the cancellation of the two terms containing the same complex \(z\). Because the commutator is skew under transpose, its bilinear form vanishes on \(Y_o,Y_o\). Subtract from \(Y_x\) its *Hermitian* orthogonal projection onto \(Y_o\). Cauchy–Schwarz bounds the right side by \(2h\sqrt{\det(Y^*Y)}\). Hence for **every** sea, energy and positive width,
   \[
       \kappa(E,\eta)\le {2h\over d}.                                    \tag{7a}
   \]
   The calculation passes to the lattice directly with bounded, clipped \(F\). The induced columns belong to the operator domain and \(F\) preserves it. This estimate uses reality of the hopping essentially in the transpose step.

6. **D — A bound on the actual infinite-volume plateau.** Integrate (7) on \([-K,K]\). Equations (7) and (7a) give \(I_\eta(E)\le h/d\) there. Outside this interval the sum over all landings is the Poisson-smoothed expected root spectral measure. As \(\eta\downarrow0\) its exterior mass tends to the unsmoothed tail for deterministic \(K\) (spectral averaging excludes endpoint atoms). In the Gaussian model the tail is at most \(2e^{-(K-4h)^2/2}\) for \(K>4h\), uniformly in volume, by REPORT2 §3 step 6. The Abel limit of a single landing agrees with its Cesàro plateau by the spectral theorem. Therefore
   \[
       \Pi_{xo}\le \inf_{K>4h}
            \left\{ {2Kh\over d}+2e^{-(K-4h)^2/2}\right\}.               \tag{7b}
   \]
   For example, at \(h=1/2.309,\ d=100\), take \(K=4h+\sqrt{2\log(d/h)}\) to obtain \(\Pi_{xo}<0.053\). This is a per-landing estimate, uniform over the other coordinate, with large-\(d\) order \(O_h(\sqrt{\log d}/d)\). Summing it over a two-dimensional exterior does not give a finite tail bound. [Gaussian energy-tail estimate and both time averages, REPORT2 §§1, 3](REPORT2.md)

7. **N.** On an open \(3\times3\) square with opposite axial endpoints, seven fixed sea potentials, \(h=1/2.309\), \(z=0.17+0.35i\), direct quadrature over the two independent Gaussian endpoints using full nine-site inverses gave \(0.000765333621872\). Equation (5) using the depleted matrix and a Voigt density gave the same displayed digits. The right side of (7) was \(0.00225687777908\). The same configuration checks the transposed commutator identity to absolute tolerance \(10^{-12}\). It estimates no disorder-averaged benchmark population. [Reproducible check](scratch6/check.py)

## 4. The logarithm in a dynamical lattice observable

1. **D — Statement for exponential windows.** Take any sequence \(h\to0,\ \eta/h\to0\), allowing \(\eta\) arbitrarily small. Set
   \[
     U=\min(1,h^2/\eta),\qquad L=\log(U/h)\longrightarrow\infty .
   \]
   I claim \(\mathcal P_\eta(B_1^c)\sim(4/\sqrt3)h^2 L\). First work on a fixed open square containing the centered radius-two square. For \(x=(2,0)\), \(m=(1,0)\) is the unique common neighbor of the endpoints. Write \(S=\Lambda\setminus\{o,m,x\}\). The proof below allows every site of \(S\) to couple. Constants in the fixed-square estimates may depend on \(\Lambda\). §5 uses one sufficiently large *fixed* square for the lattice conclusion.

2. **D — Rare off-path energies.** Let \(\mathcal B=\{\min_{j\in S}|v_j-E|\le h^{1/4}\}\). At any \(E\), \(\Pr(\mathcal B)\le2|S|M h^{1/4}\). Separating this event by its probability alone would be insufficient on the \(h^2 L\) scale. Use the exact simple-path expansion for \(g\) at \(z=E+i\eta\). The shortest term is \(g_*=h^2/(p-iq)\), where
   \[
   R=(H_{1,S}-z)^{-1},\quad t_{ij}=b_{iS}^TRb_{jS},\quad
   p=v_m-E-\Re t_{mm},\qquad q=\eta+\Im t_{mm}\ge\eta,
   \]
   and \(b_{iS}=h A_{Si}\). Both the shift in \(p\) and \(q\) are independent of \(v_m\). Every other simple path has at least three hops. For \(\beta=3/4\), single-site conditional integration gives \(\mathbb E|v-\zeta|^{-\beta}\le c_\beta=\mathbb E|v|^{-\beta}<\infty\), uniformly for complex shifts independent of \(v\). A length-\(n\) term has \(n-1\) peeled internal diagonals and numerator \(h^n\). Subadditivity and the finite path count therefore give
   \[
     \mathbb E_D\min(1,|g-g_*|)\le C_\Lambda h^{3\beta}=o(h^2).
   \]
   This bound is uniform in \(E,\eta\). It follows either by recursively deleting the visited vertex from a row of the resolvent or directly from the path identity in REPORT2 §5.1, valid also in the upper half-plane. Conditional on \(S\), integrate \(\min(1,h^2/|p-iq|)\) in \(v_m\). The ranges \(|p|\le h^2,\ h^2<|p|\le1,\ |p|>1\) cost at most \(2Mh^2,\ 4Mh^2\log(1/h),\ h^2\), respectively. Equation (7) bounds \(I_\eta\) by a constant times \(\min(1,|g|)\). It follows that \(\mathbb E_D[\mathbf1_{\mathcal B}I_\eta]=O_\Lambda(h^{1/4}h^2(1+\log(1/h))+h^{9/4})=o(h^2)\), even for extremely slow growth of \(L\). The same estimates hold for Gaussians of variance two, with their own constants. [REPORT2, §§3, 5](REPORT2.md)

3. **D — Exact elimination off the axis.** On \(\mathcal B^c\), the Neumann expansion about the diagonal on \(S\) gives \(\|R\|\le2h^{-1/4}\) for small enough \(h\), uniformly in \(E,\eta\). Put \(k_i=h+t_{im}\) for \(i=o,x\), \(k_{\rm dir}=t_{ox}\). Then \(t_{ii}=O_\Lambda(h^{7/4})\), \(k_i=h+O_\Lambda(h^{7/4})\), \(q=\eta(1+\|Rb_{mS}\|^2)=\eta[1+O_\Lambda(h^{3/2})]\). An off-axis route from \(o\) to \(x\) has at least four hops, so \(k_{\rm dir}=O_\Lambda(h^{4-3/4})\) because the resolvent series for that entry starts with at least two hops inside \(S\) and three diagonal inverses. Eliminating \(m\) last now gives *exactly*
   \[
     g=k_{\rm dir}+{k_ok_x\over p-iq},\quad
     a_i=t_{ii}+{k_i^2\over p-iq},\quad
     w_i(m)={k_i\over p-iq},\quad
     w_i|_S=R(b_{iS}+b_{mS}w_i(m)).                                     \tag{8}
   \]
   The last formula and the Gram determinant in (7) retain the wave amplitude carried by the sea.

4. **D — Both ends of the detuning interval.** On \(|p|\le h\), use \(\sqrt{d_0}\ge\max(1,|k_x/(p-iq)|)\) in (7). Thus \(\kappa\le |k_{\rm dir}|+|k_o|=O_\Lambda(h)\). The integrated contribution is \(O_\Lambda(h^2)\). On \(|p|\ge U\), if \(U=1\), the linear bound \(I_\eta\le C|g|\) gives an integrated \(O_\Lambda(h^2)\). If \(U=h^2/\eta<1\), use \(I_\eta\le C\min(|g|,|g|^2/\eta)\). Where the direct term in (8) dominates the mediated one, this costs \(O_\Lambda(|k_{\rm dir}|)\) after integration. Else it costs at most \(C_\Lambda h^4/(\eta p^2)\). Its \(p\)-integral is \(O_\Lambda(h^4/(\eta U))=O_\Lambda(h^2)\). All integrals here are against the conditional Gaussian density of \(v_m\). These estimates distinguish the two cutoffs even when the sea has a very close dressed intermediate pole.

5. **D — Coefficient in the surviving interval.** For either sign write \(|p|=h e^{uL}\), \(0<u<1\). \(dp\) in absolute value is \(|p|L\,du\). At each fixed \(u\) one has \(h/|p|\to0,\ |p|/U\to0,\ |p|\to0\). Uniformly on the good off-axis set, (8) gives
   \[
   |g|\sim h^2/|p|,\quad \eta/|g|\to0,\quad |g|\to0,\quad
   \|W\|\to0,\quad |a_o|+|a_x|\to0 .
   \]
   For example \(q/|p|\le O(\eta/h)\to0\), and \(|k_{\rm dir}|=o(h^2)\). In (5) substitute \(v_x=\Re(z+a_x)+|g|y\). For \(y\ne0\), \(|r|\to1/|y|\), \(\Re\zeta\to E\), \(\eta D(r)\to0\), and \(|r|^2/D(r)\to1/(1+y^2)\). At all \(y\) the last ratio is bounded by \(1/(1+y^2)\), since \(|v_x-z-a_x|\ge |g|\,|y|\). The Poisson convolution is a bounded approximate identity. Hence \(I_\eta(E)/|g|\to\pi\rho(E)^2\) by dominated convergence. The middle-site density \(\rho(E+\Re t_{mm}+p)\to\rho(E)\). For domination over \(u\), (7)–(8) give \(|p|I_\eta/h^2\le C_\Lambda\) throughout the interval. Integrating over the off-axis disorder, whose good event has probability tending to one, and summing both signs gives
   \[
      {\mathbb E_D I_\eta(E)\over h^2 L}\longrightarrow 2\pi\rho(E)^3 .
                                                                            \tag{9}
   \]
   The coefficient is insensitive to the additive order-one convention for inverse time, since \(L\to\infty\). Steps 2–5 also give a uniform-in-\(E\) bound \(C_\Lambda h^2(1+L)\) for either Gaussian variance one or two. In particular (9) is uniform enough for *any* divergent \(L\) in the stated regime. One must not first discard a fraction of \(\log(1/h)\) when \(L\) can be much smaller.

6. **D — Energy tails and other endpoints.** The previous uniform bound alone cannot be integrated on the whole energy axis. For \(|E|>2\), split the *original* full disorder integral in (4). On \(\max_i|v_i|>|E|/2\), compare the joint Gaussian density with variance two. Their ratio is at most \(2^{|\Lambda|/2}e^{-E^2/16}\), so the widened bound makes the scaled tail integrable. On the complement the full diagonal inverse has norm at most \(2/|E|\). For \(h\) sufficiently small, a convergent resolvent hop expansion beginning at graph distance \(d\) bounds the entry in (4) by \(C_\Lambda h^d/|E|^{d+1}\). Its contribution is \(O_\Lambda(\eta h^{2d}/|E|^{2d+2})\). For any endpoint of distance \(d\ge3\), (7) and the simple-path estimate with \(\beta=3/4\) give \(O_\Lambda(h^{3\beta})\) before energy integration, also for the widened density. The same tail argument gives \(o(h^2 L)\) after integration. The fixed square has exactly four distance-two endpoints outside \(B_1\), all axial. Integration of (9) gives \(2\pi\int\rho^3=1/\sqrt3\) per endpoint. This proves the claimed finite-square Abel asymptotic including every detour and exterior landing.

## 5. Infinite volume, ordinary windows, and the radial interpretation

1. **D — Uniform spatial comparison for the joint limit.** Here is an explicit choice of spatial cutoff, avoiding any uniformity assumption on the constants of §4 as the square grows. Use the one-root comparison of REPORT2 (4)–(5) at positive \(\eta\), with square radius \(n=40\), fractional exponent \(\beta=1/2\), and energy interval \([-K,K]\), \(K=h^{-4}\). For a finite retention projection the error on this interval is bounded by
   \[
     2K C_h h^{\beta/2}\sqrt{2D_n(8n+4)c_\beta X},\quad
     C_h=3M+2h\|\rho'\|_\infty .
   \]
   Indeed the normalized root-column observable is \(C_h\)-Lipschitz in the truncated column difference capped at one, and the fractional column-difference estimate is uniform in the larger box and \(\eta\). In the cited path notation \(X=O(1)\), \(D_n=O_n(h^{\beta n})\): a path reaching radius \(n\) has at least \(n\) steps, with at most \(4\cdot3^{j-1}\) choices at length \(j\). The displayed bound is \(O(h^{25/4})\) with these choices. It passes to infinite volume at positive \(\eta\). For the omitted energies use the sum over all landings, which is the convolution of the root spectral measure with \(P_\eta\). That measure has expected second moment at most \(1+4h^2\). The mass outside \([-K,K]\) after convolution is at most \(4(1+4h^2)/K^2+4\eta/(\pi K)\) by splitting at \(K/2\). This is \(o(h^2)\) in both volumes. Subtract the retention from one to compare the escape. Thus the fixed-square result gives the infinite-lattice Abel law with smaller-order spatial error even for windows much longer than \(h^{-2}\) in dimensionless time. The argument on that square is analytic. [Uniform positive-width estimate, REPORT2 §3](REPORT2.md)

2. **D — Passage to the ordinary average.** Write \(\mathcal T=\sigma T\), \(N_h=(4/\sqrt3)h^2\log(\min(h\mathcal T,1/h))\), and take any sequence in (A). For each fixed \(c>0\) the Abel result at \(\eta=c/(2\mathcal T)\) gives \(\mathcal P_\eta(B_1^c)/N_h\to1\), since replacing the argument of a diverging logarithm by a fixed multiple changes it by a bounded amount. The positive measures \(d\mu_h(u)=P_1(Tu)\,du/N_h\) on \(u\ge0\) consequently have Laplace transforms tending to \(1/c\) at every \(c>0\). For clarity, tilt by \(e^{-u}\) and push forward by \(y=e^{-u}\) to \([0,1]\). The total masses tend to one and the \(k\)-th moments tend to \(1/(k+1)\), \(k=0,1,\ldots\). Polynomial approximation gives convergence to Lebesgue measure on \([0,1]\). Integrating \(y^{-1}\mathbf1_{[e^{-1},1]}\), bounded on that interval with null discontinuity, recovers \(\mu_h([0,1])\to1\). This proves (A) with the factor four and the ordinary window starting at zero. It gives no corresponding pointwise-in-time claim.

3. **D — A Mellin residue and its proper-time representation.** In the interval of §4 the modulus of the intermediate resolvent multiplies the endpoint measure. Its local Mellin integral is \(\int_0^1 u^{z-1}[\rho(E+u)+\rho(E-u)]\,du=2\rho(E)/z+O_E(1)\) near \(z=0\). The hard edges \(h,U\) expose the residue as \(2\rho(E)\log(U/h)\). One can see exactly which radial integral realizes this pole. For an auxiliary soft regulator \(\delta>0\), the elementary Gamma integrals give
   \[
   {1\over\sqrt{p^2+\delta^2}}={1\over\pi}\int_0^\infty\!\int_0^\infty
    {e^{-\delta(\lambda_++\lambda_-)-ip(\lambda_+-\lambda_-)}
       \over\sqrt{\lambda_+\lambda_-}}\,d\lambda_+d\lambda_- .            \tag{10}
   \]
   These \(\lambda_\pm\) use the blown-up units of (1). The inverse square-root weights arise because one takes *half a propagator power on each branch* for the modulus. Averaging the bare \(p=v-E\) gives \(e^{iE d-d^2/2}\) in \(d=\lambda_+-\lambda_-\). At \(R=(\lambda_++\lambda_-)/2\gg1\) the \(d\)-integral with Jacobian one and weight \(1/(\pi\sqrt{R^2-d^2/4})\) is \(2\rho(E)/R+O_E(R^{-3})\). To see the error, expand on \(|d|\le R\) and bound the integrable endpoint singularities on \(R<|d|\le2R\) by the Gaussian tail. Thus the logarithm can be represented as \(\int dR/R\) at the **large-radius end of the blow-up**. The formula for one dressed pivot uses the shifted conditional density. §4 proves that its shift and sea norm have the required limits in the contributing interval. The auxiliary \(\delta\) smooths a single-pivot modulus. The physical upper detuning cutoff comes from (7). The effective logarithmic measure has the elementary dilation identity \(\int_h^U (p\,\partial_p f)\,dp/p=f(U)-f(h)\). Its boundary terms explicitly retain the two cutoffs. Bare smooth cone tests have neither the half-propagator weight nor this logarithmic integral.

4. **P/D — More than one intermediate.** At fixed distance \(d\) and on the plateau, successive depleted pivots \(p_j=\pm h^{t_j}\) have triangular Jacobian one in the original potentials. Their differentials times the shortest coupling \(h^d/|\prod p_j|\) give \(h^d\log^{d-1}(1/h)\prod dt_j\). The admissible logarithmic domain is cut down by the endpoint shifts and the norms of reconstructed eigenvectors. The bridge-volume coefficient \(C_d\) in REPORT2 (13) includes these restrictions. Thus a Cartesian count of independent cone tips would give the wrong coefficient in general. For \(d=2\), (A) supplies the shrinking upper detuning limit as well as the plateau coefficient. **C.** At \(d>2\), a time-dependent logarithmic domain should also test the *combined normalized hopping* against \(\eta\). A simple rule replacing every logarithm by the same time logarithm is unproved. [REPORT2, §5.1](REPORT2.md)

## 6. Which sites carry macroscopic residence?

1. **D — A weak physical-ray limit for the original two-time-slice fields.** On any fixed connected finite patch, test the full marked measure (19) with \(\exp[-i f\cdot l^++i f'\cdot l^-]\) in the **super** residence fractions. Equivalently use the site-resolved cofactor measures. For real fixed site vectors \(f,f'\), this changes the branch Hamiltonians to \(H+\operatorname{diag}(f)/t\) and \(H+\operatorname{diag}(f')/t\). For a simple sample eigenpair \((E_j,u_j)\), first-order perturbation theory gives the perturbed eigenphase \(tE_j+f\cdot l_j+o(1)\) and a convergent projector, \(l_j(i)=|u_j(i)|^2\). In the product of propagators the sample error in making these replacements tends to zero and is integrably bounded in fixed dimension. For \(j\ne k\) the Gaussian pushforward by \(E_j-E_k\) has a density, including with a bounded complex weight. On each simple chart the analytic gap has nonzero gradient almost everywhere and coarea applies. This is the gap argument of REPORT3 §6. Riemann–Lebesgue eliminates those pairs after disorder averaging. The resulting limit is
   \[
    \mathbb E\sum_j |u_j(o)u_j(x)|^2\,e^{-i(f-f')\cdot l_j}
      =\int_{\Delta} e^{-i(f-f')\cdot l}\,l_o l_x\,w(l)\,dl .            \tag{11}
   \]
   Here \(w\) is the explicit signed-tree-sum intensity density with absolute tree Jacobians in REPORT3 (12). Each Fourier test has modulus of its *integrated observable* at most one by unitarity before taking the limit. Fourier superposition thus gives (11) for smooth compactly supported tests of the two vectors, with the test evaluated at \((l,l)\) on the right. This is distributional convergence. No uniform bound on the total variation of the original signed occupation measure is needed or asserted. With a time average for each sample, the unequal frequencies cancel without disorder dephasing. [Intensity law and gap proof, REPORT3 §§5–6](REPORT3.md)

2. **D.** Almost surely on a finite connected graph with \(h>0\), each eigenvector has nonzero intensity at every site. Consequently the limiting positive law in (11) gives zero mass to proper faces and positive total mass at every landing. It can put large weight *near* a face at small \(h\). For smooth tests of fixed resolution, many sites can have a small but \(t\)-independent fraction. A strict assignment of that entire sea to \(l=O(1/s)\) misses this effect. The weak theorem does not evaluate tests whose support shrinks as \(1/s\), nor identify the signed finite-time contributions as probabilities. The local contact on a fixed smooth superfield test and (11) concern different tests and different orders of integration. [Full support proof, REPORT3 §5](REPORT3.md)

3. **D — A measurement of the intermediate scale.** There is a second way to see the range of scales. On a fixed centered square containing the axial distance-two pair, bias the disorder/eigenpair count by \(|u_j(o)u_j(x)|^2\) and normalize by its ensemble integral. Let \(l_m=|u_j(m)|^2\) for the normalized eigenvector. Then
   \[
      {-\log l_m\over2\log(1/h)}\ \Longrightarrow\ {\rm Uniform}[0,1]
                       \qquad(h\downarrow0).                             \tag{12}
   \]
   To verify this, use the real two-endpoint formula (6) with a bounded continuous mark of the reconstructed \(l_m=|w_o(m)+r w_x(m)|^2/D(r)\). The proof of §4 steps 2–6 applies at zero width with \(U=1\), replacing (5) by (6). The Gram determinant still bounds \(\int dr/D=\pi/\sqrt{d_0}\). For energy tails use the widened-density estimate in REPORT2 §5. At a reconstructed eigenpair \(\max_i|v_i|\ge |E|-4h\), and a bounded mark costs its supremum. In the leading interval \(|p|=h e^{u\log(1/h)}\), at fixed \(r\ne-1\) the middle intensity is \(h^{2u}[(1+r)^2/(1+r^2)+o(1)]\), by (8). The exceptional \(r=-1\) is null under the limiting Cauchy weight \(dr/(1+r^2)\). Dominated convergence with the bounded mark leaves uniform \(du\), including both signs of \(p\). This is an intensity law on a full two-dimensional patch, with no small-time-residence assumption on the other sites.


4. **D — Extension of (12) to the infinite lattice.** For an atom \(e\) of the root spectral measure let \(u_e=P_{\{e\}}\delta_o/\|P_{\{e\}}\delta_o\|\). Use its normalized local intensities and weight it by \(\|P_{\{e\}}\delta_o\|^2|u_e(x)|^2\), with an ensemble average as above. This convention covers degenerate atoms. At small enough \(h\) the root spectral measure is pure point by the spatial estimate of REPORT2 §4. To compare these marks across volumes, write \(\ell=\log(1/h)\). For a bounded Lipschitz test \(f\) on \([0,2]\) use the clipped mark \(f(-\log(\max(l_m,h^4))/(2\ell))\). At positive \(\eta\) evaluate it on the normalized column \((H_1-E-i\eta)^{-1}\delta_o\). Its local intensities are independent of \(v_o\), since the column equals \((1,w)/(v_o-\zeta)\) up to the ordering of sites. Its common phase drops out. Thus the mark multiplies the one-root energy integrand in REPORT2 (4). The normalized-vector map for \((1,w)\) is 1-Lipschitz and each intensity is 2-Lipschitz on unit vectors. The new integrand has difference bounded by \(O_f(1+h^{-4})\min(1,\|\Delta w\|)\), using the unmarked Lipschitz estimate of §5 step 1 and boundedness of the density. Choose \(n=60\) there with the same \(K=h^{-4}\), \(\beta=1/2\). The extra \(h^{-4}\) still leaves the integrated comparison \(o(h^2)\); the tails cost at most the unmarked bounds times \(\|f\|_\infty\).

   **D.** To identify its zero-width limit sample by sample, the positive measure \((\eta/\pi)\|(H_1-y-i\eta)^{-1}\delta_o\|^2\,dy\) is the sum of Poisson kernels at the root atoms with their spectral weights. In the summand at \(e\) set \(y=e+\eta v\). The spectral theorem gives norm convergence of \(\eta(H_1-y-i\eta)^{-1}\delta_o\) to \(-(v+i)^{-1}P_{\{e\}}\delta_o\) for each fixed \(v\), by bounded convergence in the root spectral measure. Both the landing intensity and the clipped mark therefore converge in this summand. Integrate against \(dv/[\pi(1+v^2)]\), sum the atoms, and average using boundedness. This proves that the finite- and infinite-volume marked numerators differ by \(o(h^2)\). Their normalization is asymptotic to \(h^2\ell/\sqrt3\). The clipped variable consequently converges to the same uniform law. Its limiting mass above any fixed number strictly between one and two is zero, so clipping can be removed. This proves (12) with the full lattice and its virtual excursions present. [Pure point at strong disorder and column estimate, REPORT2 §§3–4](REPORT2.md)

## 7. Consequences, limits and possible calculations

1. **D/P.** At every real \(h\), (5) eliminates the two endpoint disorders down to a single real quadrature and one Poisson convolution, and (7) gives a configuration-wise bound on its energy integrand in any volume. Equation (7b) gives an additional infinite-lattice spatial conclusion at \(h=1/2.309\), and (11) holds there on every finite patch. An upper bound of order \(1/d\) per landing does not control the sum over a two-dimensional exterior. The missing ingredient for an accurate spatial truncation at the benchmark is a summable tail, or a bound directly on the exterior projection. The rank counts retained sources. Excursions in their self-energies can span the whole lattice. Existing all-disorder extreme-energy and energy-cut results remain applicable. [REPORT2, §7](REPORT2.md) · [REPORT3, §8](REPORT3.md)

2. **C — A crossover difference.** At \(\eta/h^2\) fixed, subtract (5) at two resolutions before expanding. In (8) with fixed nonzero \(p\), the intermediate carries little norm but the ratio \(|g|/\eta\) remains finite. The first calculation would integrate the difference of the two endpoint Lorentzians against \(\rho(E+p)\) and bound the residual small-\(p\) contribution without subtracting two separately divergent integrals. This aims at the next theorem stated on page one.

3. **C — Higher-distance time windows.** For the axial three-edge path, perform successive pivot elimination at complex energy while keeping the \(2\times2\) endpoint Gram matrix. At a fixed slope \(\log(JT)/\log(1/h)\), compute the area of the two-pivot region where both endpoint columns have controlled norm and \(\kappa>\eta\). Testing whether this area is piecewise polynomial is a concrete first calculation toward the dynamical analogue of the bridge count.

4. **C — Residence probes at two resolutions.** Equation (11) gives probes of fixed fractional residence and (10) resolves a virtual propagator in disorder-time units. Insert opposite diagonal probes of size \(s^{-\alpha}\) in the *dimensionless Hamiltonians* on one internal site, \(0<\alpha<1\). The first calculation would keep one such source in (8) on each branch and determine when their shifted intermediate poles cease to overlap. This tests where the fixed-resolution intensity law loses uniformity, which a count of faces alone cannot decide.
