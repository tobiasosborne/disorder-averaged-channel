# Referee report on REPORT10 §1, items 1–3

The verdict concerns the three inputs in [REPORT10, lines 20–31](REPORT10.md#L20), including their transcription in [b-inputs, lines 4–14](../../nodes/b-inputs.tex#L4). The report governs where the two differ. The node already supplies the \(K>4h\) condition in (b). Sections 2 and 5 below address the three unresolved estimates in the [transcription audit, line 119](../../consolidation/audit/b.md#L119).

| Clause | Verdict | Basis |
|---|---|---|
| (a), principal resolvents at deterministic real \(E\) | correct as written | §1 below |
| (a), depleted length-\(k\) term, conditional on the potentials off its path | correct as written | [REVIEW2, line 80](REVIEW2.md#L80), [REVIEW7, line 25](REVIEW7.md#L25), and §2 below for the precise conditional statement |
| (a), general-\(s\) bound with the same \(M\) for variance one and variance two | correct as written | §2 below. [REVIEW7, line 25](REVIEW7.md#L25) gives the split at its particular \(s=1-1/\ell\) |
| (b), root-averaged real-energy plateau density on a finite patch | correct as written | [REVIEW2, lines 72 and 80](REVIEW2.md#L72) and §3 below |
| (b), upper bound \(M\sum_{y\in S}\mathbb E|w_y|^s\) for \(0\notin S\) | correct as written | §3 below, also [REVIEW10, line 49](REVIEW10.md#L49) |
| (b), root spectral tail | correct with a stated repair | Add \(K>4h\) in REPORT10, as already in the node's (b). [REVIEW2, line 84](REVIEW2.md#L84), [REVIEW7, line 71](REVIEW7.md#L71), and §4 below |
| (c), \(c_{1/2}<2\) | correct as written | §5 below |
| (c), the two \(8\sqrt h\) walk-count bounds | correct as written | §5 below. The inequalities hold with extended nonnegative sums. Both printed geometric series are finite exactly for \(8\sqrt h<1\) |
| (c), finite static error estimate | correct with a stated repair | State the range of \(K\), a sufficient contraction hypothesis, and the walk sums used in the estimate. [REVIEW2, lines 82–84](REVIEW2.md#L82) and §§5–6 below |
| (c), \(C_h=3M+2h\|\rho'\|_\infty\) and uniformity in the projection | correct as written | [REVIEW2, line 82](REVIEW2.md#L82) and §6.2 below |
| (c), half-plane by exhaustion | correct as written | [REVIEW7, line 23](REVIEW7.md#L23) and §7 below, in the range of the repaired comparison |

## 1. Principal resolvents

1. For a finite induced set \(U\) and fixed real \(E\), the determinant of \(\widetilde H_U-E\) is a polynomial in \((v_i)_{i\in U}\). Its monomial \(\prod_{i\in U}v_i\) has coefficient one. This includes the empty determinant, which is one.
2. The zero set of a nonzero polynomial has Lebesgue measure zero. The potential law is absolutely continuous, so the inverse exists almost surely. A finite union over all subsets of the original graph gives simultaneous existence for every depletion at that \(E\). In particular the diagonal Schur pivots below are then defined. The assertion is at each deterministic energy.

## 2. Conditional path moments and the constant for all \(s\)

1. For variance \(t\in\{1,2\}\) write \(\rho_t\) for the corresponding centred Gaussian density. Its supremum is \(M_t=M/\sqrt t\). For any complex shift \(a\), \(|v-a|\ge |v-\Re a|\). At any real shift \(b\),
   \[
   \begin{aligned}
   \int_{\mathbb R}|v-b|^{-s}\rho_t(v)\,dv
   &\le M_t\int_{-1}^{1}|u|^{-s}\,du
        +\int_{|v-b|\ge1}\rho_t(v)\,dv\\
   &\le 1+\frac{2M_t}{1-s}.
   \end{aligned}
   \]
   Hence the stated \(1+2M/(1-s)\) works for variance one using \(M\) and for variance two using \(M/\sqrt2\). The sharper variance-two split is \(1+\sqrt2 M/(1-s)\). The variance-two clause needs no change of the displayed constant.
2. The optimal uniform scalar constant is the centred moment. For an even density decreasing on \([0,\infty)\), \(\int_{b-r}^{b+r}\rho_t(v)\,dv\le\int_{-r}^r\rho_t(v)\,dv\) for every \(r>0\). For \(b\ge0\), the derivative in \(b\) is \(\rho_t(b+r)-\rho_t(b-r)\le0\), and evenness covers \(b<0\). Apply \(|v-b|^{-s}=s\int_{|v-b|}^\infty r^{-s-1}dr\) and Tonelli. Thus one may take
   \[
   c_s(t)=\mathbb E_{\rho_t}|v|^{-s}
         =(2t)^{-s/2}\frac{\Gamma((1-s)/2)}{\sqrt\pi},
   \qquad c_s=c_s(1).
   \]
   The formula follows by \(r=v^2/(2t)\) on the positive half of the Gaussian integral. Then \(c_s(2)=2^{-s/2}c_s\le c_s\). Both the split and the centred-moment bound apply after freezing the variables on which the shift depends.
3. If \(x\ne y\), the one-site Schur identity on \(U\) reads
   \[
   G^U_{xy}=hG^U_{xx}\sum_{\substack{j\in U\setminus\{x\}\\j\sim x}}
                   G^{U\setminus\{x\}}_{jy}.
   \]
   Iteration stops at \(y\) or at an empty neighbour sum. Hence at real deterministic \(E\)
   \[
   G^U_{xy}
   =\sum_{\gamma=(x_0,\dots,x_k):\,x_0=x,\ x_k=y}
          T_\gamma,\qquad
   T_\gamma=h^k\prod_{i=0}^k G^{U_i}_{x_ix_i},
   \quad U_i=U\setminus\{x_0,\dots,x_{i-1}\}.
   \]
   The paths are nearest-neighbour and vertex-self-avoiding. For \(x=y\) there is the length-zero term. The signs in this identity correspond to hopping \(-h\).
4. On a given path freeze all the off-path potentials. For almost every such configuration the determinants needed along the path are nonzero for almost every choice of its potentials, by §1 and Fubini. Integrate first \(v_{x_0}\), then \(v_{x_1}\), through \(v_{x_k}\). The diagonal \(G^{U_i}_{x_ix_i}\) is \((v_{x_i}-a_i)^{-1}\), where \(a_i\) uses only other variables in \(U_i\). All later factors omit \(v_{x_i}\). The scalar conditional integration at step \(i\) therefore costs at most \(c_s\). This gives
   \[
   \mathbb E\big[|T_\gamma|^s\mid (v_j)_{j\notin\gamma}\big]
       \le h^{sk}c_s^{k+1}
   \quad\text{almost surely}.
   \]
   The terminal diagonal costs one factor. The product estimate holds for independent variance-one or variance-two Gaussians, including a mixture of the two variances. For \(0<s<1\), \(|G_{xy}|^s\le\sum_\gamma |T_\gamma|^s\). The term estimate refers to this majorant, and an off-path event can multiply its conditional bound by the probability of that event. At positive imaginary part the same Schur expansion and moment bound work at \(0<s<1\) by step 1.

## 3. Real-energy plateau density and its projection bound

1. Work with a finite patch \(U\) containing 0. Put \(b_0=h\mathbf 1_{j\sim0}\) on \(U\setminus\{0\}\), and at real \(E\) off the cavity spectrum set \(w=(\widetilde H^{(0)}-E)^{-1}b_0\), \(u=(1,w)\). The root equation for this eigenvector is \(v_0=a(E)=E+b_0^{\mathsf T}w\). Conversely, at this value of \(v_0\), \(u\) spans the eigenspace because the cavity inverse exists. Its derivative relation is
   \[
   a'(E)=1+b_0^{\mathsf T}(\widetilde H^{(0)}-E)^{-2}b_0
         =1+\|w\|^2=\|u\|^2 .
   \]
   On each component of the real line with the cavity spectrum removed, \(a\) is strictly increasing. At a cavity eigenvalue a root-supported eigenvector would require \(b_0\) orthogonal to its cavity eigenspace. In that case the cavity equation fixes \(b_0^{\mathsf T}w\) even if \(w\) is nonunique, so the root equation permits at most one \(v_0\) at that energy. These exceptional values have zero conditional Gaussian probability.
2. For the normalized eigenvector \(u/\|u\|\) the root weight is \(\|u\|^{-2}\) and the site-set fraction is \(\|\mathbf 1_Su\|^2/\|u\|^2\). Change \(v_0\) to \(E\) on the above intervals, summing over the eigenvalues with nonzero root weight. The Jacobian \(a'(E)\) cancels the root weight. Averaging the remaining potentials gives a version of the plateau density
   \[
   f_{U,S}(E,0)=
   \mathbb E\!\left[\rho\!\left(E+h\sum_{j\sim0}w_j\right)
                    \frac{\|\mathbf 1_Su\|^2}{\|u\|^2}\right].
   \]
   Missing neighbours contribute zero. This argument uses a finite cavity at deterministic energy. Section 6 gives the passage to the lattice.
3. For \(0\notin S\), \(|w_y|^2/(1+\|w\|^2)\le\min(1,|w_y|^2)\le |w_y|^s\) for every \(y\in S\). Since \(\rho\le M\), summation and averaging give \(f_{U,S}(E,0)\le M\sum_{y\in S}\mathbb E|w_y|^s\) with coefficient exactly \(M\).

## 4. Root spectral tail and the range of \(K\)

1. For \(u\ge0\), expand \(\langle\delta_0,e^{\pm u\widetilde H_U}\delta_0\rangle\) by ordered insertion of the hopping. For a term with \(k\) insertions the time simplex has volume \(u^k/k!\), each hop costs \(h\) in absolute value, and there are at most \(4^k\) choices from 0. With \(l_i\ge0\) the aggregate residence time at site \(i\), \(\sum_i l_i=u\). The expectation of the diagonal factor \(e^{\pm\sum_i l_iv_i}\) is \(e^{\sum_i l_i^2/2}\le e^{u^2/2}\), including repeated visits. Summing the absolute expectations bounds either root moment by \(e^{4hu+u^2/2}\).
2. Chernoff on the two half-lines costs \(2e^{-u(K-4h)+u^2/2}\). For \(K>4h\) minimize at the positive \(u=K-4h\), giving exactly \(2e^{-(K-4h)^2/2}\). This is uniform in \(U\). Strong resolvent convergence on the finite-support core gives weak convergence of the root measures in growing squares, hence weak convergence also after expectation by bounded convergence. The exterior of the closed band is open, so the bound passes by the open-set inequality for weak convergence. This is the range of [REPORT2, line 85](REPORT2.md#L85).
3. The unrestricted \(K\) reading fails in the general hopping setting. On the singleton finite patch, for \(h=1/2\) and \(K=1/10\) the exterior mass exceeds \(0.9\) since the band mass is at most \(2KM<0.1\), but the proposed upper bound is \(2e^{-1.805}<1/2\). At the disorder of REPORT10 display (1), the same expression for \(0\le K\le4h\) is above one and supplies a vacuous bound. The repair states the actual Chernoff range in both places it is used.

## 5. The centred half moment and the walk sums

1. The exact variance-one value is \(c_{1/2}=2^{-1/4}\Gamma(1/4)/\sqrt\pi=1.720079974649\ldots\). The variance-two value is \(2^{-1/4}c_{1/2}=1.446409084632\ldots\). For an elementary strict upper bound, substitute \(v=t^2\) to write \(c_{1/2}=4M\int_0^\infty e^{-t^4/2}\,dt\). For \(0\le t\le1\) use \(e^{-x}\le1-x+x^2/2\) at \(x=t^4/2\). For \(t\ge1\) use \(t^4/2\ge1/2+2(t-1)\) by convexity. This gives
   \[
   c_{1/2}\le 4M\big(1-1/10+1/72+e^{-1/2}/2\big)
          =1.942297118506\ldots<2 .
   \]
   For a strict comparison without numerical evaluation, \(\pi>3\) and \(e^{1/2}>13/8\) give an upper bound \((4/\sqrt6)(329/360+4/13)<44/(9\sqrt6)<2\). The modulus-one split alone gives \(1+4M>2\).
2. For the comparison set \(s=1/2\), \(a_s=c_s\sqrt h\) and \(q=8\sqrt h\). With \(B_L=[-L,L]^2\cap\mathbb Z^2\), \(L\ge1\) an integer and the hopping cut at its boundary, define
   \[
   X=\sum_{\gamma:\,0\to *}a_s^{|\gamma|},\qquad
   D_L=\sum_{\gamma:\,0\to *,\ \|\gamma_{\rm end}\|_\infty\ge L}
           a_s^{|\gamma|}.
   \]
   These are sums over all nearest-neighbour vertex-self-avoiding walks on the full lattice from 0 to any endpoint, with the length-zero walk included in \(X\). These definitions are those of [REPORT2, line 68](REPORT2.md#L68). A path in an induced subgraph is a member of this class after translation of its starting site to 0.
3. The factor \(a_s\) occurs once per step. In an ordinary resolvent entry a length-\(k\) path costs \(c_s a_s^k\), with the extra \(c_s\) from having \(k+1\) visited sites. The cavity vector \(w_L\) starts with a deterministic hop out of 0 into \(B_L\setminus\{0\}\). A length-\(k\) path for that vector has \(k\) Gaussian denominators and costs \(h^{k/2}c_s^k=a_s^k\). The remainder of the path stays in the root-deleted square, so the full walk including the first hop is self-avoiding and its initial step is counted exactly once.
4. For length \(k\ge1\) there are at most \(4^k\) walks and, more sharply, at most \(4\cdot3^{k-1}\), since immediate reversal is forbidden. Endpoints in \(D_L\) require \(k\ge L\). Thus each length contributes at most \(4^k(c_s\sqrt h)^k\le q^k\) to either sum. This proves \(X\le1+\sum_{k\ge1}q^k\) and \(D_L\le\sum_{k\ge L}q^k\) with no extra \(c_s\). At \(q<1\) these bounds are \(1/(1-q)\) and \(q^L/(1-q)\). Keeping the three-choice bound instead gives \(D_L\le \frac{4}{3}(3c_s\sqrt h)^L/(1-3c_s\sqrt h)\) when \(3c_s\sqrt h<1\), as in [REPORT7, line 107](REPORT7.md#L107) and the estimate reviewed in [REVIEW7, line 23](REVIEW7.md#L23).
5. The geometric series with ratio \(q\) converge exactly for \(0<h<1/64\) in the stipulated positive-hopping range. At \(h\ge1/64\) the displayed majorants are \(+\infty\). Thus item 3 needs a smallness hypothesis to give a finite error via its printed bounds. This particular cutoff belongs to the coarse majorant. For example the sharper three-choice series still converges for \(h<(3c_s)^{-2}=0.03755434667\ldots\).

## 6. Static comparison, \(C_h\), and projection uniformity

1. **Cut estimate.** Compare \(B_L\) with a larger concentric finite square \(\Omega\), with the root removed in both. At \(z=E+i\eta\), \(\eta>0\), extend \(w_L\) by zero. The difference \(w_\Omega-w_L\) has the representation \(h\sum_{(i,j)}w_L(i)G^{(0)}_\Omega(z)\delta_j\), where \(i\in B_L\), \(j\in\Omega\setminus B_L\) and \(i\sim j\). There is no source-vector discrepancy since \(L\ge1\). There are at most \(4(2L+1)=8L+4\) cut edges, with inner-site multiplicity at most two. Step 3 of §5 gives \(\sum_{(i,j)}\mathbb E|w_L(i)|^s\le2D_L\). For each \(j\), \(\mathbb E\|G_\Omega^{(0)}\delta_j\|^s\le\sum_x\mathbb E|G_{\Omega,xj}^{(0)}|^s\le c_s X\), since \(s/2<1\). Subadditivity at \(s/2\), Cauchy–Schwarz in disorder, and Cauchy–Schwarz over the edges give
   \[
   \mathbb E\|w_\Omega-w_L\|^{s/2}
     \le h^{s/2}\sqrt{2D_L(8L+4)c_s X}.
   \]
   The two columns can be correlated. This reproduces the constants in [REPORT2 (5), lines 76–81](REPORT2.md#L76).
2. **Root average and Lipschitz bound.** At positive width the Schur denominator is \(v_0-\zeta\), where \(\zeta=z+b_0^{\mathsf T}w\) and \(\Im\zeta=\eta(1+\|w\|^2)\) by the resolvent imaginary-part identity. After averaging \(v_0\), the integrand \((\eta/\pi)\mathbb E_{v_0}\|\mathbf 1_S G(z)\delta_0\|^2\) is
   \[
   (P_{\eta(1+\|w\|^2)}*\rho)(\Re\zeta)\,
       \|\mathbf 1_S (1,w)/\sqrt{1+\|w\|^2}\|^2,\qquad
   P_b(x)=\frac{b}{\pi(x^2+b^2)} .
   \]
   The derivative norm of the normalized-vector map is at most one, treating the complex vector space as a real Hilbert space, since its derivative is orthogonal projection off the unit vector times \((1+\|w\|^2)^{-1/2}\). The difference of squared projected norms of unit vectors is bounded by twice their norm difference. This costs \(2M\) times \(\|\Delta w\|\). For the convolution, the centre varies by at most \(2h\|\Delta w\|\) because \(\|b_0\|\le2h\), costing \(2h\|\rho'\|_\infty\) times \(\|\Delta w\|\). The log-scale function has gradient norm \(2\|w\|/(1+\|w\|^2)\le1\), and \(|b\partial_bP_b|\le P_b\). The scale variation costs \(M\) times \(\|\Delta w\|\). This gives \(C_h=3M+2h\|\rho'\|_\infty=(3+2he^{-1/2})M\) since \(\rho'(v)=-v\rho(v)\). Both integrands lie in \([0,M]\), so the bound is \(C_h\min(1,\|\Delta w\|)\). It is uniform in \(E,\eta\) and the deterministic site projection, with no cardinality factor. Here \(\min(1,\|\Delta w\|)\le\|\Delta w\|^{1/4}\) at \(s=1/2\).
3. **Energy integration and limits.** The integrand at \(\eta>0\) integrates over energy to the Abel population by Plancherel, with dimensionless time weight \(2\eta e^{-2\eta t}\). At a fixed \(\eta\), strong resolvent convergence sends the larger square to the lattice on \([-K,K]\). For instance the unconditional resolvent integrand is bounded by \(1/(\pi\eta)\) at each energy. The strong resolvent convergence follows from agreement on finite-support vectors eventually in the boxes and the fact that finite support is a core for the real diagonal plus the bounded hopping operator. On the full energy line each integrand is bounded as a measure by the Poisson-smoothed expected root spectral measure, since \(0\le\mathbf 1_S\le I\). These root measures have densities bounded by \(M\) at positive width by step 2 with \(S\) all sites. Approximation by the Poisson kernels gives atomless expected root measures, including in the lattice limit, so the two exterior-energy integrals have limiting upper bounds from §4 as \(\eta\downarrow0\).
4. For finite \(S\), the limit of the Abel population as \(\eta\downarrow0\) is the Cesàro plateau, namely \(\Pi(S)=\mathbb E\sum_\lambda\|\mathbf 1_S P_{\{\lambda\}}\delta_0\|^2\) for the spectral projections \(P_{\{\lambda\}}\). Indeed for each coordinate the bounded Abel and Cesàro kernels converge to the equal-energy indicator against the product of its finite-total-variation spectral measures. This is the argument of [REVIEW2, line 72](REVIEW2.md#L72). The central integral of the difference from steps 1–2 is at most \(2KC_h h^{1/4}\sqrt{2D_L(8L+4)c_{1/2}X}\), and the two tails add at most \(4e^{-(K-4h)^2/2}\). This is the displayed error, with the cut ordering used in [REPORT2 (6), lines 87–93](REPORT2.md#L87). Uniformity in \(S\) is retained in the limits.

## 7. Half-plane exhaustion and the population interpretation

1. For any increasing exhaustion \(S_n\) by finite subsets of the half-plane \(S\), \(\Pi(S_n)\) and the corresponding finite-patch values increase to their respective atomic-mass sums on \(S\). Monotone convergence applies to the nonnegative square amplitudes. Take the limit of the projection-uniform absolute bound in §6.4. This yields exactly the same error.
2. To identify the lattice atomic-mass sum with the Cesàro plateau for the half-plane, first use the bound for the finite set \(S=B_L\). Its patch plateau is one. For fixed \(0<h<1/64\) choose \(K=4h+\sqrt{2L\ell}\). The tail is \(4h^L\). Using §5, \(K\le2\sqrt{L+1}(1+\sqrt\ell)\) and \(\sqrt{2c_{1/2}(8L+4)}\le6\sqrt{L+1}\), the central error is at most \(24C_hh^{1/4}(L+1)(1+\sqrt\ell)q^{L/2}/(1-q)\). Both tend to zero as \(L\to\infty\). It follows that \(\mathbb E\sum_\lambda\|P_{\{\lambda\}}\delta_0\|^2=1\), so the root's spectral measure is pure point almost surely. On that event, finite sums of the root's atomic components approximate its time-evolved vector in norm uniformly in time, by unitarity. For a finite sum both time averages against the bounded site projection tend to its equal-energy terms. Passing to the norm approximation gives the Cesàro plateau on \(S\), and bounded convergence passes to the disorder expectation. This supplies the population interpretation for the exhaustion.

## Repairs required

Use this spectral-tail sentence in REPORT10 §1.2. The node’s (b) already states the range.

> For \(K>4h\), the expected root spectral mass outside \([-K,K]\) is at most \(2\exp[-(K-4h)^2/2]\).

Use the following static estimate in REPORT10 §1.3 and node (c).

> Let \(0<h<1/64\), \(K>4h\), and \(B_L=[-L,L]^2\cap\mathbb Z^2\) for an integer \(L\ge1\), with open boundary. Put \(c_{1/2}=\mathbb E|v_0|^{-1/2}<2\), \(a_{1/2}=c_{1/2}\sqrt h\), and \(q=8\sqrt h\). Over all nearest-neighbour vertex-self-avoiding walks from 0 to any endpoint in \(\mathbb Z^2\), let \(X\) be the sum of \(a_{1/2}^{|\gamma|}\), including the walk of length zero, and let \(D_L\) be that sum restricted to endpoints of sup norm at least \(L\). Then \(X\le(1-q)^{-1}\) and \(D_L\le q^L/(1-q)\). The absolute static error in replacing the lattice by \(B_L\), for the same deterministic site projection restricted to the two volumes, is at most
> \[
> 4e^{-(K-4h)^2/2}+2KC_hh^{1/4}\sqrt{2D_L(8L+4)c_{1/2}X},
> \qquad C_h=3M+2h\|\rho'\|_\infty .
> \]
> The constants are independent of the projection. The same bound holds for a single site and for a half-plane by exhaustion with finite subsets.

In (a), the conditional inequality has its usual almost-sure meaning as made explicit in §2.4. The real-energy density in (b) is a finite-patch identity, followed by volume comparison when needed.

## Effect on results that use the lemma

### REPORT10 §§2–7

1. **§2, b-upper.** Steps 2 and 4 use (a) at \(s=1-\ell^{-2}\) with \(C=4\ell^2\). Both variances give \(c_s\le 1+2M\ell^2\le C\). With \(4Ch^s\le1/2\) in the stated disorder range, the length-\(\ge m+1\) geometric sum is bounded by \(2C(4Ch^s)^{m+1}\). At the bad Gaussian cube the density ratio to variance two is bounded by \(2^{N/2}e^{-\ell^2/16}\), since the ratio at each site is \(\sqrt2e^{-v^2/4}\) and one site has \(|v|>\ell/2\). Hence the bound starting at \(m\) survives widening with the printed factor. For the intact straight path, the sea event depends only on off-path potentials and costs at most \(2MNa\) times \(C(Ch^s)^m\). Step 4 uses one scalar pivot bound \(C\). In steps 6–7 the separate two-site integration uses a common mean of variance \(1/2\). Its density supremum is \(\sqrt2M\), so the split costs \(1+2\sqrt2 M\ell^2\le C\). Two spectral terms cost at most \(2C\). Coincident sites use the variance-one bound. The \(2C\) in the cut coefficient therefore holds with the printed \(C\). Step 7 uses the density bound and spectral tail of (b), taking \(K=4h+\sqrt{2\theta d}>4h\), and the half-plane comparison of (c) to pass the finite-square upper bound to the lattice. Here the half-plane energy tail costs at most \(2e^{-\theta d}\). The assumptions on \(h\) imply \(q<1\), so the finite-square limit holds. These inputs preserve the coefficient and \(\theta=-\log b-20\log\ell/(m+2)\). [REPORT10, lines 37–62](REPORT10.md#L37), [b-upper, lines 24–29 and 79](../../nodes/b-upper.tex#L24)
2. **§§3–5, b-lower.** The buffered strip and confined walk in §§3–4 use local Neumann and positive-width Schur estimates. The application of the reviewed lemma occurs in §5.2, where (c) compares the axial plateau for \(L=100(d+R+1)\) and \(K=4h+\sqrt{2L\ell}\) to its lattice value. At fixed \(h\) the two errors are \(4h^L\) and at most a fixed-\(h\) constant times \((L+1)q^{L/2}\). Their inverse rates per \(d\) are bounded below by \(50(\ell/2-\log 8)>2\ell\). This exceeds \(-\log b+10/p^2\) in the stated range. Subtraction therefore preserves the lower population base \(be^{-10/p^2}\) and the axial site gives the stated half-plane lower bound. [REPORT10, lines 64–145](REPORT10.md#L64), [b-lower, line 28](../../nodes/b-lower.tex#L28)
3. **§6, b-soft.** In §6.2, use (a) at \(s=1/2\) for the sea resolvent, before detuning. A route of \(l\) edges including both external hops carries \(l-1\) sea denominators, even for a diagonal correction. Its sea part is vertex-self-avoiding. Each route costs at most \(2^{l-1}h^{l/2}\) and there are at most \(4^l\) routes. For \(k=|i-j|\), \(l\ge k+2\), so the square-root moment is at most \(q^{k+2}/[2(1-q)]\). At the square root of the threshold \(h^{3/2}(256h)^k\), Markov gives \(32 h^{1/4}2^{-k}/(1-q)\le128h^{1/4}2^{-k}\) since \(q\le1/2\). Summing over the segment uses \(\sum_j 2^{-|i-j|}\le3\), and the detuning union bound costs at most \(4M(2L+1)^2h^{1/4}\). With \(L=100(d+1)\) these are within the stated \(10^6(d+1)^2h^{1/4}\). Step 5 uses the root change of energy of (b) with the last site as root and the normalized amplitude at site 0 as observable. The plateau product is symmetric in its two endpoints. The band cut on the *bare* product in step 6 is its own common-energy Gaussian calculation. [REPORT10, lines 159–181](REPORT10.md#L159), [b-soft, lines 32 and 52](../../nodes/b-soft.tex#L32)
4. **§6, volume error.** Step 6 uses (c) with \(K=4h+\sqrt{2L\ell}\). Since \(\ell\ge e^{10000}\), \(q\le h^{.49}\le1/2\). Use \(X\le2,\ D_L\le2q^L,\ c_{1/2}<2,\ C_h<2,\ h^{1/4}\le1\). The central error is at most \(16K\sqrt{8L+4}\,q^{L/2}\le96(L+1)(1+\sqrt\ell)h^{.245L}\), using \(K\le2\sqrt{L+1}(1+\sqrt\ell)\). This fits the printed \(10^5\) prefactor. At \(L=100(d+1)\) and \(d\ge2\), \(10^5(L+1)(1+\sqrt\ell)\le e^{2(d+1)\ell}\), using \(10^5(101(d+1))\le e^{(d+1)\ell}\) and \(1+\sqrt\ell\le e^\ell\). The sum of \(4h^L\) and the central error is then at most \(h^{2d}\), as subtracted in (10). The soft-width result and its necessary \(c_0\) inequality inherit the same constants. [REPORT10, lines 181–195](REPORT10.md#L181), [b-soft, line 69](../../nodes/b-soft.tex#L69)
5. **§7, b-criteria and other uses.** The fixed-distance obstruction in §7.1 inherits the REPORT2 and REPORT7 coefficient theorem. Its preceding finite-patch estimates use conditional walk moments and a summable spatial comparison, consistent with (a)–(c). The isolated-chain assertion in §7.2 uses the transfer calculation. In §7.3, the error from (c) is \(o(B_d)\) by step 4, since \(Z\ge\ell\) and \(h^{2d}/B_d\to0\) on the proposed window. The static criterion's two missing estimates are still hypotheses. In §7.4 the static error has the same bound, and the dynamical Duhamel estimate additionally uses REPORT2 (7). Its \(D_L\) is the cavity walk tail in §5, so the expected boundary norm is bounded by \(\sqrt{2K M D_L}+\sqrt2\,h^{L/2}\) with the stated cutoff. For \(a_d=s\sqrt d\), \(L=\lceil100(d+1+H a_d/\ell)\rceil\) yields \(.245 L\ell-Ha_d\ge24.5(d+1)\ell+23.5H a_d\). This allows the \(8JT\) multiplier and the polynomial prefactors while keeping both errors \(o(B_d)\). This verifies the volume step on patches satisfying the assumed coupling. Section 7.5 inherits positivity from §5 and uses its own proposed joining inequality. [REPORT10, lines 199–230](REPORT10.md#L199), [REPORT2 (7), lines 106–112](REPORT2.md#L106), [REVIEW10, line 125](REVIEW10.md#L125), [b-criteria, lines 33 and 46](../../nodes/b-criteria.tex#L33)

### REPORT11

1. **§§4–5, t-chain.** The tridiagonal chain integration is a positive-width calculation at \(s=1+A/\ell>1\). The shared input from (a) is the conditional single-pivot split at \(s_0=1-\ell^{-2}\), also after widening to variance two. By §2, \(1+2M\ell^2\) suffices for both variances and any pivot shift. The bound \(|G|\le1/\eta\) supplies the remaining power \(\eta^{-(s-s_0)}\). For two distinct sites the real common-mean split costs at most \(2(1+2\ell^2)\), using \(\sqrt2 M<1\), and REPORT11 supplies its own extension to positive width by Poisson majorization. Since \(1+\tau\le v+2<B/2\) and \(\ell^{-1}\le A\), the extra-power cost is at most \(e^{BA}\), and \(2(1+2\ell^2)\le e^{BA}\) at the stated threshold. Thus \(C=e^{2BA}\) suffices. The path identity and conditional forward integration in §2 apply with this positive-width pivot cost, yielding \(C(Ch^s)^k\). Combining the paths at \(s>1\) uses REPORT11's weighted Jensen, with weights \(8^{-k-1}\) whose sum over paths is at most \(\sum_{k\ge0}4^k8^{-k-1}=1/4\). The long, widened-cube and conditional sea estimates retain their printed constants. No extrapolation of subadditivity at \(s<1\) is needed. The use of REPORT10 §2.3 for the good-cube real congruence is a separate input. [REPORT11, lines 77–128](REPORT11.md#L77), [REVIEW11, lines 43–49](REVIEW11.md#L43), [t-chain, lines 63–91](../../nodes/t-chain.tex#L63)
2. **§§3 and 6, t-summation.** The full-plane lower construction uses the positive-width resolvent and needs no static comparison. For the upper bound, the two-cut argument uses the \(C\) and square moment from t-chain. The half-plane limit follows at positive width by strong resolvent convergence and Fatou, and the exterior-energy bound is the finite-power Taylor estimate of REPORT11 §6.2. Neither estimate uses the Gaussian Chernoff band or the static walk tail. The comparison with the plateau in §6.3 does use REPORT10 display (1). For strict separation it suffices that the sum of the **finite-time lower-rate deficit** \(10000B^5/A+20BA/(m+2)\) and the **plateau upper-rate allowance** \(10/p^2\) be below \(-\log\rho(\tau)\), where here \(\rho(\tau)\) denotes the transfer eigenvalue. The repaired lemma preserves both terms. The REPORT11 disorder threshold implies the REPORT10 threshold. [REPORT11, lines 58–73 and 130–145](REPORT11.md#L58), [t-summation, lines 23 and 44–49](../../nodes/t-summation.tex#L23)
3. **§7, t-windows.** Ordinary-window comparisons at positive log-time inherit the positive-width rates from t-summation. The fixed-horizon factorial bound uses a different, direct Duhamel argument. For the short-time Abel endpoint, §7.3 uses the same depleted path identity at exponent two with its own scalar bound \(\int \rho(v)|v-a|^{-2}dv\le\pi M/\eta\) for \(|\Im a|\ge\eta\). Jensen with the given weights and the \(4^k\) walk count yields base \(32\pi M h^2/\eta<100h^2/\eta\), which is less than one for \(h\le10^{-3}\) and \(\eta\ge h\). The energy tail is again §6.2. The repairs to the static lemma impose no extra condition on this argument. [REPORT11, lines 149–164](REPORT11.md#L149), [t-windows, lines 24–41](../../nodes/t-windows.tex#L24)
4. **One-page theorem, t-rate.** The Abel and ordinary bounds use the above positive-width inputs, with the endpoint comparisons inherited from t-windows. The static comparison with the plateau depends on the earlier bracket only as described in step 2. The base \(4Mh\ell\), transfer correction and \(\ell^{-1/64}\) allowance, the \(\tau\)-interval, and the threshold \(\ell\ge\exp[(100B)^{1000}]\) are unaffected. [REPORT11, lines 3–20](REPORT11.md#L3), [t-rate, lines 5–28](../../nodes/t-rate.tex#L5)

No downstream numerical constant or threshold changes. In particular REPORT10 display (1) retains \(20,\ 10,\ p=\ell^{1/8},\ m=\lfloor p\rfloor\) and \(h\le\exp[-\exp(10000)]\), and REPORT11 retains its printed main theorem bounds.

OVERALL: the lemma is correct with the stated repairs
