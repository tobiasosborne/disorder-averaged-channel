# Report 24. Four limits of the Gaussian interpolation

## 1. Summary

1. **PROVED (inner limit).** On the square lattice, and on each finite patch, for fixed sites \(x,y\), \(J,\sigma>0\), \(0\le\nu<\infty\), the ordinary population limit at \(\mu=1-\nu/(\sigma t)^2\) is
   \[
   [\mathbb E\,\Pi_V e^{-\nu(I-\Pi_V)}]_{xy}.
   \tag{1}
   \]
   The missing column mass is the expected probability of killing in \(1+\mathrm{Pois}(\nu)\) steps of the substochastic sample kernel \(\Pi_V\), exact formula (4). It vanishes under pure point spectrum, in particular for \(\sigma/J\ge11.85\). The variance replacement on a population launch costs at most (2), uniformly in volume. The ordinary limit is qualitative.
2. **PROVED (bond walk).** The zero-frequency two-hop kernel gives the symmetric rates \(w/(1+qg_e^2)\), \(w=2J^2/\kappa, q=\mu\sigma^2/\kappa^2, g_{xy}=v_y-v_x\). Its scalar homogenized diffusivity in units \(w\) begins \(1-2q+(6+8/\pi)q^2\). Equation (7) gives every coefficient. Through order \(m\ge0\), the absolute remainder in these units is at most \(2\,8^m\sqrt{(2m+1)!}\,q^{m+1}\). The same bound holds for the normalized inverse annealed resolvent coefficient at **every** real \(z=p/w>0\) and external momentum, before the hydrodynamic limit. Thus no finite order contains a static logarithm of \(\kappa\) at fixed static variance. This theorem concerns the bond walk. The microscopic elimination also has higher-hop and frequency terms.
3. **PROVED (plateau inverse).** For every real potential in the stated lattice model, the increasing limit of the forms of \(\mathcal M_V(s)/s\) is finite exactly on \(\operatorname{Ran}\Pi_V^{1/2}\). On \(S=(\ker\Pi_V)^\perp\) its operator is \(K=(\Pi_V|_S)^{-1}-I\), domain \(\operatorname{Ran}\Pi_V\). The resolvent on \(S\), extended by zero, is exactly \(\Pi_V\) at parameter one. A usual whole-space self-adjoint operator exists iff \(\ker\Pi_V=0\). Boundedness on the whole space requires \(\Pi_V\ge cI\) for some \(c>0\), which fails almost surely on the infinite Gaussian lattice, even at certified localization.
4. **REFUTED (two interpretations of the inverse).** Pure point type alone does not ensure injectivity, even for a deterministic confining-in-one-direction, pure point Hamiltonian on the connected square lattice. Nor is \(-K\) generally a Markov generator. On an open plaquette an opposite-corner entry of \(K\) equals \(+1/16\) in an explicit nonsingular sample, and stays positive on an open set of positive Gaussian probability. The sample kernel generating the Poissonized measurement chain in (1) is \(\Pi_V-I\).
5. **PROVED (mode error).** Let \(F_N\) compensate the first \(N\ge1\) nonconstant cosine modes. On the lattice or a patch of maximum degree \(D\le4\), put \(L=Da\), \(a=Jt, b=\sigma^2t^2\). Then
   \[
   \|F_N-\Phi_t\|_{1\to1}\le\min\{2,\,4b(L+2L^2)/(\pi^2N)\}.
   \]
   It suffices to take \(N=\max(1,\lceil4b(L+2L^2)/(\pi^2\epsilon)\rceil)\) for \(\epsilon>0\). For any edge incident on a site launch, \(0<a\le10^{-5},\ 0<b\le1\), every \(N\ge1\), the trace error on that input is at least \(ab/(10\pi^2 N)\). This matches the upper order in \(a,b,N\) in that range. The lower bound is an estimate on the actual lattice channel. The uniform per-hop rescaling is **REFUTED** by the close-hop example in §6.

## 2. Notation

Here **PROVED** labels an author proof submitted for independent review. The numbered steps carry the status of the result they establish. The interpolation identity used throughout is **x-pl-ko** (a),
\[
 F(\mu,t)=\mathbb E\exp[t\mathcal S_{-JA+\sqrt\mu V}-(1-\mu)\sigma^2t^2Q],
 \qquad V=\sigma\operatorname{diag}(v),\quad v_x\ \text{iid }N(0,1).
\]
Thus \(\Phi_t=F(1,t)\). The left side of (1) is the limit of \(\langle d_x,F(\mu,t)d_y\rangle\).

We use the dictionary and the physical units of `x-pl-ko`. \(E_H(B)\) is a spectral projection, \(P\) is site pinching on Hilbert–Schmidt kernels, \(Q=I-P\), and \(d_y=|y\rangle\langle y|\). Limits involving disorder are on the joint (direct-integral) Hilbert space unless labelled samplewise.

| Local notation | Meaning and relation to the dictionary |
|---|---|
| \(U(s),D_0\) | Conjugation by \(e^{-isH}\) on Hilbert–Schmidt kernels, and its invariant projection \(1_{\{0\}}(\operatorname{ad}H)\). \(D\) alone is a degree bound. |
| \(\Pi_V\) | Sample population compression \(P D_0P\) restricted to populations. Its mean has entries \(\Pi_{xy}\) of the dictionary. |
| \(s\) in §5 | Positive physical Laplace parameter, the \(a_0\) of `x-pl-ko`. |
| \(q,g_e\) in §4 | Dimensionless variance ratio (the node's \(\mathsf q\)) and standard-site Gaussian difference. \(z\) is dimensionless frequency. |
| \(F_N\) | Whole Gaussian mode compensation at order \(\mu=1\). \(N\) counts modes, independently of Taylor order or the number of pinches. |

## 3. Inner limit — proof of result 1

⟨1⟩1. **Reduce to a fixed disorder law.** Put \(r=\sqrt\mu, t'=rt, H_0=-JA\), and couple by the same \(V=\sigma\operatorname{diag}v\). Then \(t(H_0+rV)=t'H+(t-t')H_0\). Duhamel for bounded perturbations of Hilbert–Schmidt contractions bounds the difference from \(e^{t'\mathcal S_H-\nu Q}\) by \(2DJ(t-t')\) in norm, with \(\mathcal S_H=-i\operatorname{ad}H\). To compare the latter at the original time, run \(B=\mathcal S_H-(\nu/t)Q\) for \(t'\) and \(t\). Changing the integrated damping at \(t'\) costs at most \(\nu(1-r)\). Since \(Qd_y=0\) and \(\|Bd_y\|=J\sqrt{2\deg y}\), integration of \(e^{sB}Bd_y\) costs at most \((t-t')J\sqrt{2D}\). Thus the fixed-\(t\) replacement on \(d_y\) in Hilbert–Schmidt norm costs at most
\[
 (2D+\sqrt{2D})Jt(1-r)+\nu(1-r),\qquad
 1-r=\frac{\nu}{(1+r)\sigma^2t^2}. \tag{2}
\]
Everything holds for \(t>0, \sigma^2t^2\ge\nu\); no comparison of infinite product measures is involved.

⟨1⟩2. **A finite norm for the infinite pinching insertion.** Write \(\mathscr H=L^2(\Omega;\ell^2((\mathbb Z^2)^2))\). The group \(U\) acts samplewise, covariantly under simultaneous translation of both site indices and of the field. For bounded covariant operator fields \(C\) define the squared norm
\[
 |C|_2^2=\mathbb E\sum_{r\in\mathbb Z^2}\|C\delta_{(0,r)}\|^2.
\]
Here \(r\) is a displacement local to this step. Complete the finite-norm fields. Pinching has squared norm exactly one. Left multiplication by a covariant unitary is isometric. So is right multiplication: expanding in matrix entries, \(|C^*|_2=|C|_2\), since a squared entry with row \((0,r)\), column \((u,v)\) has the same expectation after translating by \(-u\), and \((r,u,v)\mapsto(-u,r-u,v-u)\) reindexes the sum with column anchored at zero. Apply this equality before and after left multiplication by the adjoint unitary. Conjugation \(C\mapsto U(-s)CU(s)\) is consequently unitary on the completion. It is strongly continuous: left continuity follows by dominated convergence on the squared column norms, and adjoints give right continuity.

⟨1⟩3. **The rotating pinching has a strong time mean on the joint Hilbert space.** The Hilbert-space mean ergodic theorem applied to step 2 gives convergence of \(C_T=T^{-1}\int_0^T U(-s)P U(s)ds\) in \(|\cdot|_2\). Indeed the spectral multiplier of this average has modulus at most one, value one at zero, and tends to zero elsewhere. The integral is the same columnwise on \(\mathscr H\). On any vector \(f(\omega)\delta_{(u,v)}\) with bounded scalar \(f\), the difference of two means has norm at most \(\|f\|_\infty |C_T-C_{T'}|_2\) by stationarity. Finite sums of these vectors are dense, and \(0\le C_T\le I\), giving strong convergence on all of \(\mathscr H\) to \(0\le C\le I\). Translating an averaging interval by \(s\) costs at most \(2|s|/T\) in operator norm, so \(C\) commutes with every \(U(s)\). Also \(D_0 C D_0=D_0 P D_0\) exactly by compression of the means. On a finite patch the same proof uses the expected full Hilbert–Schmidt norm for operator fields, with \(|P|_2^2=|\Lambda|\), and uses no stationarity.

⟨1⟩4. **Average the bounded perturbation before taking the free oscillation.** Let \(B_t(u)=-\nu[I-U(-tu)PU(tu)]\), \(B_*=-\nu(I-C)\), \(0\le u\le1\). The propagator \(W_t\) of \(B_t\) satisfies \(U(t)W_t(1,0)=e^{t\mathcal S_H-\nu Q}\). For each fixed \(f\), \(A_t(u)f=\int_0^u(B_t(v)-B_*)f\,dv\to0\) uniformly on \([0,1]\): it equals \(\nu u(C_{tu}-C)f\) for \(u>0\), converges pointwise, and is Lipschitz with constant \(2\nu\|f\|\). Since \(\sup_u\|A_t(u)\|\le2\nu\), convergence is uniform also for \(f\) in any compact subset (finite nets). Duhamel gives the difference \(W_t(1,0)f-e^{B_*}f\) as the integral of \(W_t(1,u)A'_t(u)e^{uB_*}f\). Integration by parts bounds its norm by
\[
 (1+\nu)\sup_u\|A_t(u)e^{uB_*}f\|+
 \sup_u\|A_t(u)B_*e^{uB_*}f\|.
\]
This uses \(\|W_t\|\le1\) and \(\|B_t\|\le\nu\). Both vector orbits are compact continuous images of the interval. Thus the original evolution on \(f\) is \(U(t)e^{B_*}f+o(1)\) in the joint Hilbert norm. This argument controls all intermediate positions, including flights that leave every fixed box.

⟨1⟩5. **Only the zero-gap sector contributes to the measured limit.** On \(\mathscr H\), the scalar spectral measure of \(d_x\) for \(i\mathcal S_H\) is the disorder-averaged return gap measure (its Fourier transform is the averaged return). By `p-gap-measure` (b)–(c), it is absolutely continuous away from zero for all Gaussian disorder strengths, after conversion to physical frequency. For *any* \(g\in\mathscr H\) the mixed spectral measure with \(d_x,g\) is absolutely continuous there as well: a null set there annihilates \(d_x\) under spectral projection, and the total variation of the mixed measure is at most \(\|d_x\|\|g\|\) by Cauchy–Schwarz on partitions. Riemann–Lebesgue now gives \(\langle d_x,U(t)g\rangle\to\langle d_x,D_0g\rangle\). Use \(g=e^{B_*}d_y\). For finite patches the same off-zero absolute continuity follows from the finite-graph Gaussian gap-density proof in `x-pl-planb` (d), or one can use the accepted finite-patch population statement of `x-pl-ko` (c) directly.

⟨1⟩6. **Compress the zero sector.** Since \(C\) commutes with \(D_0\), on that sector it acts as \(D_0 P D_0\). The \(n\)th exponential term after pinching both ends is \(P D_0 (P D_0)^n P\), hence on populations it equals \(\Pi_V^{n+1}\) samplewise, also for \(n=0\). The exponential series is absolutely norm convergent with Poisson weights. Thus (1) follows. Here \(D_0 X=\sum_E E_H(\{E\}) X E_H(\{E\})\) on Hilbert–Schmidt kernels. For example, on rank-one kernels this follows from the product spectral measure of the left and right actions: its diagonal gets weight only from common atoms by Fubini, and rank-one spans are dense. In particular
\[
 \Pi_V(x,y)=\sum_E|\langle x,E_H(\{E\})y\rangle|^2,\qquad
 c_y=1-\sum_x\Pi_V(x,y)=\|P_{\rm cont}(H)y\|^2. \tag{3}
\]
Here site letters inside Hilbert-space expressions denote their unit vectors. Grouping by eigenvalue covers all multiplicities.

⟨1⟩7. **Exact mass deficit.** The nonnegative matrix \(\Pi_V\) is symmetric substochastic by (3). For \(n+1\) steps its column deficit is \(\sum_{j=0}^n\sum_u c_u (\Pi_V^j)_{uy}\), by subtracting consecutive column masses. Consequently the missing column mass in (1) is
\[
 \mathbb E\sum_{n\ge0}e^{-\nu}\frac{\nu^n}{n!}
       \sum_{j=0}^n\sum_u c_u(\Pi_V^j)_{uy}. \tag{4}
\]
Tonelli applies; the inner deficit lies in \([c_y,1]\). If \(H\) is pure point all \(c_u=0\). For \(\sigma/J\ge11.85\), `h-spatial` gives pure point root measure, hence the same at every site by stationarity and a countable intersection. On a column with zero deficit, entrywise convergence upgrades to population \(\ell^1\) convergence by retaining a finite set carrying \(1-\epsilon\) of the limiting mass and using conservation at finite time.

## 4. The bond walk — proof of result 2

⟨1⟩1. **Identify the walk and the diffusivity convention.** Retaining precisely the two hopping insertions connecting populations through a single damped coherence gives \(2J^2\operatorname{Re}\int_0^\infty e^{-u(\kappa+i\sqrt\mu(V_x-V_y))}\,du=w c_{xy}\), where \(c=(1+qg^2)^{-1}\), \(\kappa>0\), \(0\le\mu\le1\), and the static variance \(\mu\sigma^2\) is held fixed in this inverse-rate expansion. The diagonal is minus the sum of rates by conservation. This is the two-hop part of the zero-frequency Schur complement in **x-pl-ko** (e),(f). The walk with these rates on every edge has physical generator \(-w\nabla^*c\nabla\). All formulas below use walk time \(wt\). Positive rates are at most one in walk units. When \(q>0\) they have no positive deterministic lower bound and arbitrarily small rates occur almost surely on disjoint bonds. The field is a shift-equivariant factor of iid sites, hence stationary ergodic. For example, with moment exponents \(4,4\), \(1/4+1/4<2/2\), and \(\mathbb E c^{-4}=\sum_{j=0}^4 {4\choose j}q^j(2j)!/j!\) since \(g\sim N(0,2)\). The positive fourth moment is at most one. Andres–Deuschel–Slowik, *Ann. Probab.* 43 (2015), 1866–1891, Assumption 1.1 and Theorem 1.3, therefore give a nondegenerate quenched Brownian limit for this variable-speed walk. Square symmetries make the covariance \(2d(q)I\) in walk units; physical diffusivity is \(wd(q)\). The theorem and hypotheses were consulted in the [full text, §1](https://arxiv.org/pdf/1306.2521). Only the Brownian limit is used below.

⟨1⟩2. **Exact annealed symbol.** On the Gaussian probability space let \(T_i\) translate the environment by one positive coordinate step, let \(\mathscr C\) be the mean-zero scalar subspace of \(L^2(\Omega)\), and let \(G:\mathscr C\to L^2(\Omega;\mathbb C^2)\) be the restriction of \(\nabla_{k,i}=e^{ik_i}T_i-I\). Write \(h_k=(e^{ik_i}-1)_i\), and let \(g\) denote diagonal multiplication by the two oriented Gaussian gaps at the origin. For a constant edge vector \(e\in\mathbb C^2\) define
\[
 e^*D(z,k;q)e=\min_{f\in\mathscr C}
 \{z\|f\|^2+\langle e+Gf,c(e+Gf)\rangle\},\qquad z>0. \tag{5}
\]
The Hessian \(z+G^*cG\ge zI\) gives a unique minimizer. The Fourier–Laplace transform \(S(z,k)\) of the annealed landing probability from the origin satisfies
\[
 S(z,k)^{-1}=z+h_k^*D(z,k;q)h_k. \tag{6}
\]
Indeed the phase-weighted environment process \(f\mapsto E_0^\omega[e^{ik X_s}f(T_{X_s}\omega)]\), with \(kX_s=k\cdot X_s\), has generator \(-\nabla_k^*c\nabla_k\), by the two possible jumps in each direction and \(T_i^{-1}c_i=c_{-i}\) as shifted functions. Bounded total rates justify the generator by the exponential series. Integrating its constant-to-constant matrix element gives \(S=\langle 1,(z+\nabla_k^*c\nabla_k)^{-1}1\rangle\). Splitting constants and mean-zero functions, the inverse of this scalar compression is the minimum energy on vectors \(1+f\), by solving the mean-zero block equation. This is (6). The expansion below controls the inverse symbol with its external gradients retained.

⟨1⟩3. **Use resistance and the homogeneous resolvent.** Set \(R=I-G(z+G^*G)^{-1}G^*\), a positive contraction since \(R=z(z+GG^*)^{-1}\). At the minimizer put \(j=c(e+Gf)\), \(u=gj\). Then \(zf=-G^*j,\ j=e+Gf-qgu\). Both \(u\) and \(gu\) are square integrable for \(q>0\), since \(g/(1+qg^2)\) and \(g^2/(1+qg^2)\) are bounded. As \(G^*e=0\) (the gradients of mean-zero functions are centered), elimination gives \(j=e-qRgu\). For any edge test \(v\) in the multiplication domain of \(g\),
\[
 \langle v,u\rangle+q\langle gv,Rgu\rangle=\langle v,ge\rangle.
\]
Use \(v=u\) to obtain \(\|u\|\le\|ge\|=\sqrt2\,|e|\). Stationarity of the minimizer equation in (5) gives \(e^*D e=\langle e,j\rangle=|e|^2-q\langle ge,u\rangle\) (complex inner products conjugate-linear first). These identities avoid inverting unbounded samplewise contrast.

⟨1⟩4. **An all-order estimate on explicit tests.** Set \(v_0=ge,\ v_{j+1}=gRg v_j\). Write Gaussian chaos of degree at most \(l\) for the closed span of Hermite polynomials of total degree at most \(l\). Translations, the mean-zero projection, \(G,G^*\), and the homogeneous resolvent preserve these degree cutoffs (the scalar resolvent is obtained by uniform polynomial approximation on its bounded spectral interval). Multiplication by one gap on degree \(\le l\) has norm into degree \(\le l+1\) at most \(2\sqrt{2(l+1)}\): rotate its two Gaussian coordinates so the gap is \(\sqrt2\) times a standard coordinate, and use the normalized Hermite raising and lowering coefficients \(\sqrt{n+1},\sqrt n\). This estimate applies componentwise to vector functions. Thus \(v_j\) has degree at most \(2j+1\) and \(\|v_j\|\le \sqrt2 |e|\,8^j\sqrt{(2j+1)!}\). Testing the identity of step 3 successively with \(v_j\) gives for \(m\ge0\)
\[
 \begin{split}
 e^*D(z,k;q)e&=|e|^2+\sum_{j=1}^m(-q)^j\langle v_{j-1},ge\rangle+\mathcal E_m,\\
 |\mathcal E_m|&\le 2 |e|^2\,8^m\sqrt{(2m+1)!}\ q^{m+1}.
 \end{split} \tag{7}
\]
Indeed the last term is \((-q)^{m+1}\langle v_m,u\rangle\). For \(q=0\) the identity holds directly. In (6) the inverse-symbol error therefore carries the additional factor \(|h_k|^2\), uniform down to the pole on the positive Laplace axis.

⟨2⟩1. **Relative error at the pole.** In (5), Cauchy–Schwarz against a constant edge vector, using \(\mathbb E[Gf]=0\) and \(\mathbb E c^{-1}=(1+2q)I\), gives \(e^*D e\ge |e|^2/(1+2q)\). Put \(C_m=2\,8^m\sqrt{(2m+1)!}\). Thus the relative error of the truncated inverse symbol on the positive Laplace axis is at most \(\delta=(1+2q)C_m q^{m+1}\), uniformly in \(z,k\). Inverting that truncation approximates the resolvent itself with relative error at most \(\delta/(1-\delta)\) if \(\delta<1\). For example \(q\le\min(1,(6C_m)^{-1/(m+1)})\) guarantees \(\delta\le1/2\).

⟨2⟩2. **Complex Laplace frequencies.** The absolute remainder in (7) for the matrix element of the effective tensor extends to \(\operatorname{Re}z>0\). Define the tensor there by \(D e=\mathbb E j\), solving \((z+G^*cG)f=-G^*c e\). Block elimination still gives (6). The multiplier \(z/(z+\lambda)\), \(\lambda\ge0\), has modulus \(\le1\) and nonnegative real part; thus \(R\) is an accretive contraction. In step 3 take the real part of the test with \(v=u\). In step 4 use \(v_{j+1}=gR^*g v_j\) when moving \(R\) to the test vector. This gives exactly the bound (7), with the adjoint recursion in its first slot. The real-axis relative bound of the preceding paragraph does not enter this extension.

⟨1⟩5. **Take the static coefficients.** Jointly diagonalize the commuting translations \(T_i\) (unitary spectral theorem on the two-torus). On centered edge fields, \(I-R\) has multiplier \(h_{\theta+k}h_{\theta+k}^*/(z+|h_{\theta+k}|^2)\) for translation frequency \(\theta\); it vanishes on constant edge vectors. The centered translation spectral measure has no atom at \(\theta=0\) because the Gaussian shift is ergodic. Dominated convergence gives the strong limit of \(R\) as \((z,k)\to(0,0)\), \(z>0\), namely \(R_0=I-\operatorname{proj}_{\overline{\operatorname{Ran}G_{k=0}}}\). Finite-degree multiplication is bounded between the successive cutoffs, so every \(v_j\) converges in norm to its recursion with \(R_0\). To identify the coefficients with the walk diffusivity without interchanging an infinite series, take \(k=s e_1,\ z=s^2,\ s\downarrow0\), where \(e_1\) is the first coordinate vector. Step 1 and bounded convergence give
\[
 s^2 S(s^2,s e_1)=\int_0^\infty e^{-u}\mathbb E E_0^\omega[e^{is X_{u/s^2,1}}]du
 \longrightarrow (1+d(q))^{-1}.
\]
By (6) and \(|e^{is}-1|^2/s^2\to1\), \(e_1^*D e_1\to d(q)\) on this curve. Hence (7) for \(e=e_1,R=R_0\) is the asserted all-order expansion of \(d(q)\), with the same bound. The proof claims asymptotic expansion, with no assumption that its infinite sum converges.

⟨1⟩6. **Evaluate the first two coefficients.** \(\|ge_1\|^2=2\). The second coefficient is \(\langle g^2e_1,R_0g^2e_1\rangle=12-\|\operatorname{proj}_{\overline{\operatorname{Ran}G_0}}g^2e_1\|^2\). Wick contraction gives the covariance of the centered parallel squared gaps as \(8,2,2\) at \(0,+e_1,-e_1\), zero elsewhere. The gradient projection multiplier of step 5 therefore makes the subtracted norm the normalized torus integral of \((8+4\cos\theta_1)|h_{\theta,1}|^2/|h_\theta|^2\). Its exact value \(6-8/\pi\) is equation (5) of **x-pl-ko** (e); the integral at positive frequency there also gives its subleading \(z\log(1/z)\). The static second coefficient is \(6+8/\pi\). The explicit bound at every larger order in (7) excludes a logarithm at any finite power of \(q\) in the static expansion.

⟨1⟩7. **Finite-patch counterpart.** Use the actual edge gradient \(\nabla\) on a finite patch (one orientation per edge), lift it to the Gaussian sample space, and split scalar fields into their mean at each site and centered fields at each site. For deterministic population test \(\varphi\), set \(e=\nabla\varphi\), \(G=\nabla\) restricted to centered fields. The quadratic form of the inverse of the *mean resolvent* on \(\varphi\) is \(z\|\varphi\|^2\) plus the minimum in (5), now with the edge-space norm summed over the patch. This follows by the same minimization on \(\varphi+f\); the deterministic subspace can have any finite dimension by completing the square in its orthogonal complement. \(G^*e=0\) still holds and \(\|ge\|^2=2\|e\|^2\) edge by edge. Every degree estimate in steps 3–4 is unchanged since \(G\) is deterministic on the site indices. Equation (7) holds with \(|e|^2=\|\nabla\varphi\|^2\) independently of boundary and volume. A finite patch has an inverse resolvent and a static form expansion by taking \(z\downarrow0\) in the coefficients (finite graph gradient); a Brownian diffusivity above refers to the infinite lattice.

## 5. Plateau as a resolvent — proof of results 3 and 4

⟨1⟩1. **Monotone compression and inverse forms.** For a fixed sample, **x-pl-ko** (f) gives \(T_s=P\,s^2(s^2+(\operatorname{ad}H)^2)^{-1}P\) on populations, \(T_s\ge s^2/[s^2+(2DJ)^2]\,I\), and \(\mathcal M_V(s)/s=T_s^{-1}-I\). By the scalar spectral multipliers, \(T_s\downarrow\Pi_V=P D_0P\) strongly as \(s\downarrow0\). For any population \(f\), including those with an infinite limiting form value, completing a square gives
\[
 \lim_{s\downarrow0}\langle f,T_s^{-1}f\rangle
 =\sup_s\sup_g (2\operatorname{Re}\langle f,g\rangle-\langle g,T_sg\rangle)
 =\sup_g(2\operatorname{Re}\langle f,g\rangle-\|\Pi_V^{1/2}g\|^2).
 \tag{8}
\]
The two suprema commute. If finite, optimization over scalar multiples of \(g\) makes \(g\mapsto\langle f,g\rangle\) a bounded functional of \(\Pi_V^{1/2}g\) and zero on its kernel. Riesz representation on \(S=\overline{\operatorname{Ran}\Pi_V^{1/2}}\) gives \(f=\Pi_V^{1/2}v\) with \(v\in S\). Conversely, with this representation the supremum is \(\|v\|^2\) by density on \(S\).

⟨1⟩2. **Read the exact domain and convergence.** Subtracting \(\|f\|^2\) in (8) gives the nonnegative form with norm after adding \(\|f\|^2\) equal to \(\|(\Pi_V|_S)^{-1/2}f\|^2\) (squared norm). It is closed on \(S\), since the latter norm identifies its domain isometrically with \(S\). Spectral calculus gives \(K=(\Pi_V|_S)^{-1}-I_S\), on \(\operatorname{Ran}\Pi_V\). For every \(\lambda>0\),
\[
 (\lambda+T_s^{-1}-I)^{-1}
 = T_s(I+(\lambda-1)T_s)^{-1}
 \longrightarrow \Pi_V(I+(\lambda-1)\Pi_V)^{-1}\quad\text{strongly}.
 \tag{9}
\]
The rational function is continuous on \([0,1]\), so uniform polynomial approximation and strong convergence of the contractions suffice. This limit equals \((\lambda+K)^{-1}P_S\) with the inclusion of \(S\) understood. It is the resolvent of a self-adjoint operator on the full space exactly when \(\ker\Pi_V=0\) (ordinary resolvents are injective). A bounded whole-space inverse requires and suffices that \(\Pi_V\ge cI\) with \(c>0\); in that case the \(K_s=T_s^{-1}-I\) are bounded by \(c^{-1}-1\) and converge strongly. In finite Gaussian volume the almost-sure bounded inverse and norm limit are already **x-pl-ko** (f): the population eigenfunction-weight matrix times the energy Vandermonde gives the diagonal powers matrix, whose determinant has the site Vandermonde as leading part. The discriminant and this determinant are nonzero polynomials, with Gaussian null zero sets. Equation (8) handles even the exceptional samples.

⟨1⟩3. **Zero is almost surely in the lattice plateau spectrum.** Fix \(0<\eta\le1\). For the clean operator the site return gap is the difference of two independent clean energies with dispersion \(-2J(\cos k_1+\cos k_2)\) under uniform torus measure. Given the other three angles, \(|\mathrm{gap}|\le r\) restricts one cosine to an interval of length \(r/J\). Its density is \(1/(\pi\sqrt{1-u^2})\); on each half of \([-1,1]\) the mass of an interval of length \(l\) is at most \(2\sqrt l/\pi\), by integration of \(1/(\pi\sqrt{1-|u|})\) from the endpoint. Thus \(\Pr(|\mathrm{gap}|\le r)\le2\sqrt{r/J}\). Take \(r=J(\eta/16)^2\) and \(s=r\sqrt{\eta/8}\). The clean Abel return is at most \(2\sqrt{r/J}+s^2/r^2\le\eta/4\) by the multiplier in step 1.

⟨2⟩1. **A finite near-clean cylinder suffices.** Put \(T=s^{-1}\log(8/\eta)\), \(M_0=\lceil\max(8eJT,\log_2(64/\eta),1)\rceil\), \(\alpha=\eta/(16T)\). Require \(|V_x|\le\alpha\) on the radius-\(M_0\) square. This cylinder has probability \(\operatorname{erf}(\alpha/(\sqrt2\sigma))^{(2M_0+1)^2}>0\). Compare the sample with its potential set to zero outside that square. Return amplitude words of order less than \(M_0\) coincide for the two fields; the absolute mass at order \(m\) up to time \(T\) is at most \((4JT)^m/m!\) by **x-am-strong** (a). For \(m\ge M_0\) this is \(\le 2^{-m}\) by \(m!\ge(m/e)^m\). The two tails together cost \(\le4\,2^{-M_0}\). The field supported on the square differs from clean by a diagonal of norm \(\le\alpha\), hence its amplitude differs by \(\le T\alpha\) by Duhamel. For the Abel return \(s\int_0^\infty e^{-su}|\langle0,e^{-iuH}0\rangle|^2du\), squared-amplitude differences up to \(T\) cost at most twice the amplitude difference and the remaining time mass is \(e^{-sT}\). Therefore throughout the cylinder \((T_s)_{00}\le\eta/4+8\,2^{-M_0}+2T\alpha+e^{-sT}<\eta\). Infinitely many disjoint translates of that cylinder are independent, so almost surely some \(x\) has \(\langle d_x,\Pi_Vd_x\rangle\le(T_s)_{xx}<\eta\). Intersecting over \(\eta=1/n\) proves \(\inf\operatorname{spec}\Pi_V=0\). This argument applies in particular when \(H\) is almost surely pure point.

⟨1⟩4. **Pure point type alone does not determine the form domain.** The even constant torus of **x-pl-ko-open** (c) already gives a finite pure point kernel. Here is an infinite deterministic square-lattice example testing the pathwise inference. Take
\[
 H=H_x\otimes I+I\otimes H_y,\quad
 H_x=-JA_{\mathbb Z}+\operatorname{diag}(n^2),\quad
 H_y=-JA_{\mathbb Z}+\operatorname{diag}(c n).
\]
The first factor has compact resolvent by bounded perturbation of a diagonal with compact resolvent (resolvent identity). Its eigenvalues \(E_j\) are simple: the discrete Wronskian of two solutions at the same energy is constant by the second-order recurrence, and tends to zero at infinity for square-summable solutions, forcing linear dependence by the recurrence and \(J>0\). Each eigenfunction thus has definite parity by reflection symmetry. On the Fourier circle \(H_y\) is a first derivative with coefficient of modulus \(c\), plus \(-2J\cos k\). Multiplication by a periodic phase \(\exp[\pm i(2J/c)\sin k]\), with sign chosen for the Fourier convention, removes the cosine by differentiation. Its eigenvalues are \(c\mathbb Z\), simple, with a complete eigenbasis. Choose any \(c\in[1,2]\) outside the countable set \(\{(E_i-E_j)/n:i\ne j,\ n\in\mathbb Z\setminus\{0\}\}\). The product basis then has distinct eigenvalues, spans the whole space and consists of eigenvectors of the lattice Hamiltonian on its multiplication domain (the factors have square-integrable potential times each eigenvector). In every product eigenstate the populations at \((1,0)\) and \((-1,0)\) agree. Their population difference is annihilated by \(D_0\), hence by \(\Pi_V\). This deterministic diagonal establishes the logical insufficiency of pure point type. It asserts no exceptional event of positive Gaussian probability on the infinite lattice. In general the exact injectivity test from step 1 is that the only square-summable site diagonal \(X\) with \(E_H(\{E\}) X E_H(\{E\})=0\) for every eigenvalue is zero. Whether that test holds almost surely in the localized Gaussian lattice is left open.

⟨1⟩5. **The resolvent inverse need not generate probabilities.** On the open \(2\times2\) square use additive site potential \(2J x_1+4J x_2\), \(x_i=0,1\). The two commuting coordinate Hamiltonians have energy gaps \(\sqrt8J,\sqrt{20}J\), so their four product energies are simple. For a coordinate with diagonal difference \(\Delta\), direct diagonalization (mixing angle with \(\sin^2(2\theta)=4J^2/(\Delta^2+4J^2)\)) gives the population plateau with off-diagonal \(p=\frac12\sin^2(2\theta)\) and diagonal \(1-p\). The square plateau is the tensor product of these two matrices by (3). Each coordinate inverse has off-diagonal \(-p/(1-2p)=-2J^2/\Delta^2\). The square inverse, and therefore \(K\), has opposite-corner entry \((-1/2)(-1/8)=1/16\). Simple eigenprojections and the matrix inverse vary continuously near this sample, so the positive sign persists on an open set of positive Gaussian probability. The corresponding entry of \(e^{-uK}\) has negative derivative at zero and is negative for sufficiently small \(u>0\). Thus \(-K\) generates the self-adjoint contraction semigroup on \(S\) given by spectral calculus, with no general classical Markov interpretation. In contrast, (3) defines a symmetric discrete-time chain with possible killing. At rate one its Poissonized semigroup has generator \(\Pi_V-I\), with one additional initial step in (1). These statements concern a whole square patch; the coordinate calculation is an exact factorization.

## 6. Bridge truncation — proof of result 5

⟨1⟩1. **Represent whole-mode compensation by unitaries.** Use **x-pl-ko** (g)(iii). For a doubled timed path with occupation difference \(\chi(s)\), \(0\le s\le1\), write \(c_n=\int_0^1\sqrt2\cos(n\pi s)\chi(s)\,ds\) for \(n>0\). The extra factor compared to the exact static-disorder weight is \(\exp[-(b/2)\sum_{n>N}\|c_n\|^2]\). First retain \(N<n\le M'\) of the residual Gaussian fields in addition to the static field. Their integrated phase at site \(x\) is
\[
 \theta_x(s)=\sqrt{2b}\sum_{N<n\le M'}\xi_{x,n}\frac{\sin(n\pi s)}{n\pi},
 \qquad \xi_{x,n}\text{ independent standard Gaussians}.
\]
It vanishes at both endpoints. Gauging out this diagonal phase and the static phase leaves a hopping Hamiltonian on relative time, with absolute edge amplitudes \(a\); compared to the exact static interaction picture the new hopping on \(xy\) has the extra phase \(e^{i(\theta_x-\theta_y)}\) (either common sign convention works). The final static diagonal unitary is common to both evolutions. Condition throughout on the static disorder. All estimates are uniform in that conditioning. The interaction-picture hopping is a bounded strongly continuous operator even on the infinite lattice, by the degree bound and continuity first on finite-support vectors.

⟨1⟩2. **Control a residual perturbation on deterministic vectors.** Write \(B(s)\) for the random hopping minus the static interaction-picture hopping, \(L=Da\), and set
\[
 v_*=\frac{4b}{\pi^2N}.
\]
The gap phase has variance \(\le v_*\) since \(\sum_{n>N}n^{-2}\le1/N\). For any centered Gaussian \(Z\) of variance \(v\), \(|\mathbb E(e^{iZ}-1)|\le v/2\) and \(\mathbb E|e^{iZ}-1|^2=2(1-e^{-v/2})\le v\). The row and column sums give \(\|\mathbb E B(s)\|\le L v_*/2\). For every deterministic \(\psi\),
\[
 \mathbb E\|B(s)\psi\|^2\le D a^2\sum_x\sum_{y\sim x}v_*|\psi(y)|^2
 \le L^2 v_* \|\psi\|^2.
\]
Only Cauchy–Schwarz across the at most \(D\) summands is used. Self-adjointness gives the same estimate on the adjoint. This vector bound avoids a supremum of random phases over infinitely many sites.

⟨1⟩3. **Use contraction inside Duhamel.** Write the unitary propagators \(U_r,U_0\) for residual-field and static hopping, and \(Y=U_r(1,0)-U_0(1,0)\). Duhamel with \(U_r\) on the left gives \(\mathbb E\|Y\psi\|^2\le L^2v_*\|\psi\|^2\) by time Cauchy–Schwarz on the unit interval. For \(\mathbb E Y\), extract the single insertion with deterministic \(U_0\) on both sides. The remainder is the integral over \(0<s<u<1\) of
\[
 -U_0(1,u) B(u)U_r(u,s) B(s)U_0(s,0).
\]
This follows by applying the other orientation of Duhamel to the left \(U_r(1,s)\). In any matrix element between unit vectors, expectation of the absolute integrand is at most \(L^2v_*\): move the outer \(B(u)\) to the test vector, use unitarity in the middle and Cauchy–Schwarz in disorder. Correlated times are allowed. The triangle has area \(1/2\). Hence \(\|\mathbb E Y\|\le (L+L^2)v_*/2\).

⟨1⟩4. **Pass to trace norm and the infinite residual field.** Expanding the difference of the two unitary channels gives terms \((\mathbb E Y)\rho U_0^*, U_0\rho(\mathbb E Y)^*\), and \(\mathbb E[Y\rho Y^*]\), where the \(U_0\) in these expressions is \(U_0(1,0)\). For rank-one \(\rho=|\psi\rangle\langle\phi|\), the last norm is bounded by \(L^2v_*\|\psi\|\|\phi\|\) using step 3 at both ends. Summing a singular-value decomposition gives the bound on arbitrary trace class. Averaging over the static field preserves it. As \(M'\to\infty\), the Gaussian characteristic factors converge on each word, bounded by one; the Dyson absolute word majorant for a matrix unit is \(\sum_m(2Da)^m/m!\) including all output endpoints, hence also bounds the sum of trace norms of its rank-one output words. Dominated convergence first on matrix units, then on trace class by density and the unitary-average contractions, gives \(F_N\). This proves the summary bound and cutoff rule, the other bound \(2\) being the sum of two channel norms. This uses contraction of each residual-unitary channel and of each Gaussian whole-mode resummation, also with a finite residual cutoff. Individual real compensated bridge trajectories in the original KO formula can fail Hermiticity preservation by **x-pl-ko** (g)(ii), already for smooth paths on finite patches with an edge. On such a path the evolution is trace preserving because its generators are commutators and \(Q\), all trace-annihilating. It cannot be trace-norm contractive: some positive input has non-Hermitian output (positive inputs span the Hermitian matrices over the reals), whereas \(\|B\|_1=\operatorname{Re}\operatorname{Tr}B\) forces \(B\ge0\) by equality in the polar-decomposition trace inequality. In detail the polar partial isometry must fix every eigenvector of \(|B|\) with positive eigenvalue. The proof uses whole Gaussian mode averages; it supplies no contraction claim for Taylor polynomials.

⟨1⟩5. **A matching population-input lower bound on the actual graph.** Take \(\rho=d_y\) and any neighbor \(x\); test the output entry \((x,y)\). The unique one-hop contribution is a ket hop at fraction \(s\) and no bra hop. It has static weight \(e^{-b(1-s)^2}\), and the residual weight is \(e^{-d_N(s)}\) where
\[
 d_N(s)=\frac{2b}{\pi^2}\sum_{n>N}\frac{\sin^2(n\pi s)}{n^2}.
\]
The phase of the one-hop coefficient is constant. Its difference in modulus between the two expansions (equivalently the modulus of their one-hop difference) is therefore at least
\[
 a e^{-b-2b/(\pi^2N)}\int_0^1d_N(s)\,ds
 \ \ge\ \frac{ab\, e^{-b-2b/(\pi^2N)}}{\pi^2(N+1)}.
\]
Here \(1-e^{-d}\ge d e^{-d}\), the sine-square integral is \(1/2\), and \(\sum_{n>N}n^{-2}\ge1/(N+1)\).

⟨1⟩6. **Bound cancellation from all higher orders.** For \(m\) separate jumps with changes \(\zeta_j\) of norm \(\sqrt2\), integration by parts gives \(c_n=-\sqrt2\sum_j\zeta_j\sin(n\pi s_j)/(n\pi)\), so the residual exponent is at most \(2bm^2/(\pi^2 N)\), for every schedule. Each difference of path weights is bounded by that exponent. The total order-\(m\) absolute hopping mass before weighting from the site input is \(\le(2Da)^m/m!\) by summing both branch choices and neighbor steps on the ordered simplex. Put \(u=8a\le8\cdot10^{-5}\). The sum of the \(m\ge2\) error bounds is at most
\[
 \frac{2b}{\pi^2N}\{(u+u^2)e^u-u\}
 \le\frac{384 a^2 b}{\pi^2N}.
\]
Indeed \(e^u\le(1-u)^{-1}\) and \(2/(1-u)\le3\) for \(u\le1/3\). For \(b\le1,\ N\ge1\) the one-hop lower bound exceeds \(ab/(8\pi^2 N)\), since \(N/(N+1)\ge1/2\) and \(e^{1+2/\pi^2}<4\). Subtracting the higher orders leaves at least \(ab/(10\pi^2 N)\). A matrix entry has modulus bounded by the trace norm. This proof works in any patch containing the edge, including the full square lattice, uniformly over \(N\ge1\). Sharpness at growing \(a\) or \(b\) is not inferred.

⟨1⟩7. **REFUTED (uniform path rescaling).** A ket hop and its reverse separated by \(1/N^2\) with diagonal initial pair and unchanged bra give \(\int\|\chi\|^2=2/N^2\); the whole tail is at most this by Parseval. A uniform separate-hop rule for the squared tail would give \(4/(\pi^2 N)\) to first order. For \(N\ge10\) the former is at most one half of the latter. This is the obstruction of **x-pl-ko-open** (d) on any square patch containing an edge. At fixed distinct jump times the oscillatory cross terms instead average out as established in **x-pl-ko** (g)(iv′). The channel estimate in this report integrates without a separation requirement.

## 7. Checks

1. **PROVED (normalizations).** At \(\nu=0\), (1) is the accepted one-flight ordinary plateau, and (4) reduces to \(\mathbb E c_y\). At \(q=0\), (6) becomes the clean walk symbol \(z+|h_k|^2\). At order two the unsubtracted resistance moment is \(\mathbb E g^4=12\) and the subtraction \(6-8/\pi\) gives the coefficient in the summary.
2. **PROVED (exact arithmetic).** The scratch script checks the square inverse using rational plateau matrices, the order-two moment, the remainder coefficient at order zero, and the final lower-bound margin by rational arithmetic. Run from the project root with the command below. No sampled tests enter the report.

~~~sh
nice -n 10 python3 theory/large_t/scratch24/check.py
~~~

## 8. What failed and what is there instead

- **PROVED.** Entrywise single-flight dephasing becomes sufficient for the many-flight answer after averaging the rotating pinching as a covariant operator of finite squared norm per cell. The remaining free oscillation needs absolute continuity only on the measured return vector.
- **PROVED.** Resistance is affine in \(q\); Gaussian multiplication on finite-degree tests controls each coefficient even though the ellipticity ratio is unbounded. The walk result does not identify the all-order microscopic dephasing diffusivity. In particular **x-pl-ko** (e), equation (6), contains frequency and fourth-gradient terms in the microscopic symbol.
- **REFUTED.** A pure point sample can have an invisible diagonal, and even an invertible plaquette plateau can have a non-Markov inverse. The closed form and its extended resolvent give the unconditional operator statement.
- **PROVED.** Whole-mode compensation permits a uniform trace bound through random unitary hopping. Close jumps obstruct a uniform identification of every word with a rescaled hopping amplitude.

## 9. What to do next

1. **CONJECTURE (55% subjective).** The plateau compression has trivial kernel almost surely in the certified pure point Gaussian regime. Step 5.3 forces any whole-space operator inverse there to be unbounded. A proof would need to separate square-summable diagonals by their eigenstate expectations; finite-volume nonsingularity alone gives no such separation estimate.
2. **CONJECTURE (40% subjective).** For fixed positive variance, the full microscopic static diffusivity at sufficiently large dephasing admits an all-order inverse-rate expansion. A route is to extend the estimates of §4 to the additional coherence propagators before taking the hydrodynamic limit. The bond-walk remainder proved here covers only the specified two-hop elimination.
3. **CONJECTURE (60% subjective).** In the localized range one can give a volume-uniform explicit time-decay modulus for (1) at fixed positive \(\nu\), by quantifying the pinching mean on localized columns. The proof here provides a variance error and a qualitative time mean; the spectral theorem in §3 gives no uniform rate by itself.
