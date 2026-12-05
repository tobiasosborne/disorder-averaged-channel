# REPORT39. Whole-plane extension tests and finite-block coherent information

## 1. Summary

The late-time sign in `qa-criterion` remains open at every fixed $h$ considered here. So does the regularised capacity question U2. The results below concern the original plane channel except where a receiver compression or a finite-square comparator is specified. The proofs are for review by a referee model different from the author model.

1. **PROVED.** For $0<h\le 2^{-64}$, the closed trace-norm tangent cone at the plane plateau in the fixed-reference, bond-kernel slice of the two-extendible set is exactly $\{X=X^*: P_{\mathscr W}XP_{\mathscr W}=X,\ \operatorname{Tr}_{\mathsf B}X=0\}$. The finite-time Choi correction for either time law belongs to this cone at every $s>0$.
2. **PROVED.** For either time law at every finite $s>0$ and $h>0$, let $q_m$ be the Choi mass outside rectangle $m$, and $b_m$ the maximum trace of a positive symmetric extension whose marginal is dominated by the unflagged principal Choi block. The numbers $1-2q_m-b_m$ increase to a nonnegative limit. The limit is zero exactly when the plane channel is antidegradable. In each finite SDP one can eliminate an entire horizontal reflection sector by checkerboard conjugation. Equation (5) gives the remaining block dimensions.
3. **PROVED.** A second scalar test, the trace-norm distance $\mathfrak d(s)$ to the plane set of extendible Choi states with the bond kernel and fixed reference, has finite SDP approximants of error at most $2\sqrt{q_m}+q_m$. The coefficients have entirely rational approximations at rational $h,s$, with factorial error bounds. For each integer $s_0\ge 1$, inequality (1) of `qa-criterion` is equivalent to the vanishing of the nonnegative one-dimensional integral (9) with continuous, effectively approximable integrand. This reduction leaves an exact zero test.
4. **PROVED.** For $h=2^{-64}$ and $0<s\le1/2$ the plane channel fails the principal-block SDP criterion already at $m=0$, with $b_0\le3/8+12h$ and $q_0\le4h^2$, for each time law. More generally, if $1600hs\le g_s^4$, where $g_s=e^{-s^2}$ for instants and $g_s=s^{-1}\int_0^s e^{-u^2}\,du$ for windows, then the plane channel has $Q\ge g_s^2/4$. This yields arbitrarily large scaled times when $h$ may tend to zero.
5. **PROVED.** For $0<h\le2^{-64}$, every block length $k\ge1$ and every block input $\omega$, the plateau coherent information is at most $-\tfrac12\beta_h^k(1-\operatorname{Tr}\omega^2)$, with the explicit $\beta_h>0$ in (12). The finite-time version (13) is uniform over inputs, including rank-deficient entangled inputs, and excludes positive coherent information at bounded impurity for some block lengths growing logarithmically in $s$.
6. **PROVED.** For every $h,s>0$ and every orthonormal bond pair, the two complementary square-root ranges have a one-dimensional intersection. Both receiver and complementary states of the pair fail mutual finite operator domination. The exact complementary *support* overlap that occurs in `qa-rare` remains to be determined.
7. **PROVED.** In the instantaneous plane problem, the constant Gaussian field vector belongs to the closed Stinespring span outside every finite receiver set. In `qc-reduction` (f) the Schur cost on every finite kept block therefore dominates its mean-propagator contribution as a positive operator. Formula (17) identifies the additional projection that controls the sufficient gluing test.

## 2. Notation

Use the dictionary Hamiltonian $H=-JA+\sigma\operatorname{diag}(v)$, $h=J/\sigma$, $\widetilde H=H/\sigma$, and the independent standard Gaussian law with density $\rho$. Let $s=\sigma|t|$ or $s=\sigma T$, $S=\{(0,0),(1,0)\}$, $\mathsf R=\mathbb C^S$, and $\mathsf B=\ell^2(\mathbb Z^2)$. The normalised Choi state $\Gamma_s$ is reference first. At negative instants, conjugate the Choi matrices and input vectors in the site basis. This preserves the extension constraints and entropy values. Independent uses include independent time fractions for windows. Norms on state differences are full trace norms except where a half-distance is written. Entropies are in nats. The following local notation uses no reserved dictionary symbol for a new object.

| Symbol | Meaning |
|---|---|
| $a_-$, $\mathscr W$ | Unit bond antisymmetric vector and its orthogonal complement in $\mathsf R\otimes\mathsf B$, as in `qa-kernel` |
| $P_m$, $C_m$, $q_m$ | Site projection for $\Lambda_m$ of `qa-rectangle`, unflagged principal block $(I\otimes P_m)\Gamma_s(I\otimes P_m)$, and $1-\operatorname{Tr}C_m$ |
| $K_m$, $K$ | Common antisymmetric kernel on the triple space for the unflagged rectangle and for the plane, respectively |
| $\mathcal L(Y)$ | The average of the two reference-receiver marginals, in a common receiver coordinate system |
| $b_m$, $\mathfrak d_m$ | Principal-block maximum extension trace and flagged distance to the fixed-reference extendible set, respectively |
| $C_h,e_J$ | Constants in `qa-rectangle` (2) and (b), used without modification |

## 3. Proofs

### A. Tangency with the physical reference marginal

**Statement.** Let $\mathcal C$ be the trace-one, free-reference face of plane two-extendible states supported in $\mathscr W$, and $\mathcal C_{\rm tp}=\{\gamma\in\mathcal C:\operatorname{Tr}_{\mathsf B}\gamma=I/2\}$. For $0<h\le2^{-64}$, the closure in trace norm of $\{b(\gamma-\Gamma_\infty):b\ge0,\ \gamma\in\mathcal C_{\rm tp}\}$ equals the space in summary item 1.

**⟨1⟩1. A free-reference radial direction can be repaired with controlled cost.** Take $X=b(\gamma-\Gamma_\infty)$ from the free-reference radial cone, $b>0$, and put $D=\operatorname{Tr}_{\mathsf B}\gamma-I/2$. Choose an exterior blank unit vector $x_\flat\perp\ell^2(S)$. If $D\ne0$, put $a=2\|D\|_\infty$, $\lambda=a/(1+a)$, and $\kappa=I/2-D/a$. This is a state because $D$ is traceless and $-\|D\|_\infty I\le D\le\|D\|_\infty I$. The state $\kappa\otimes|x_\flat\rangle\langle x_\flat|$ is in $\mathcal C$, by preparing the same blank on both receivers. The convex combination
$$
 \gamma'=(1-\lambda)\gamma+\lambda\kappa\otimes|x_\flat\rangle\langle x_\flat|
$$
has reference $I/2$. It satisfies $\|b(\gamma'-\Gamma_\infty)-X\|_1\le2b\lambda\le4\|\operatorname{Tr}_{\mathsf B}X\|_\infty$. Use $\gamma'=\gamma$ if $D=0$.

**⟨1⟩2. The repaired cone is dense in the stated linear space.** By `qa-tests` (c), any desired Hermitian, trace-class $X$ supported in $\mathscr W$ with zero reference trace is a trace-norm limit of free-reference radial directions $X_j$. The norm of their reference trace tends to zero by trace-norm contractivity on Hermitian operators. Step 1 gives physical radial directions tending to $X$. The converse inclusion follows from the reference and support constraints. The finite-time correction has zero reference trace and the same support by `qa-kernel` (a) and `qa-tests` (b). This answers the first-order problem in the fixed-reference slice. It gives approximation of a derivative by radial directions, without giving a positive step size along that derivative.

### B. Principal-block criterion and symmetry reduction

**Statement.** For the plane channel at fixed $h,s>0$, define
$$
 b_m=\max\{\operatorname{Tr}Y:\ Y\succeq0,\ \operatorname{supp}Y\subset K_m,\ Y=\operatorname{Swap}Y\operatorname{Swap},\ \mathcal L(Y)\preceq C_m\},\qquad
 w_m=1-2q_m-b_m .                                                     \tag{1}
$$
All three Hilbert spaces in this SDP are finite. The limit $w_\infty=\lim_m w_m$ exists and is nonnegative. It equals one minus the largest trace of a positive, swap-invariant plane operator with common marginal dominated by $\Gamma_s$. It is zero exactly for an antidegradable plane channel. A positive $w_m$ is a certificate of failure of whole-plane antidegradability.

**⟨1⟩1. Necessity and monotonicity follow by cutting both receivers.** If the plane channel has a broadcast Choi state, compress it to $P_m$ on both receivers. Its two new marginals are bounded in positive order by $C_m$: the kept block of the original marginal is the sum of the kept and discarded diagonal blocks on the other receiver. The joint mass lost is at most $2q_m$, from $I-P_m\otimes P_m\le (I-P_m)\otimes I+I\otimes(I-P_m)$. The kernel condition holds before and after the cut by `qa-kernel` (a) and positivity, as the projections preserve $S$. Receiver symmetrisation gives feasibility in (1). Thus $w_m\le0$ for all $m$. If $n\ge m$, cut an optimiser for $b_n$ in the same way. Each lost marginal mass is bounded by $\operatorname{Tr}[(I\otimes(P_n-P_m))C_n]=q_m-q_n$. Its new trace is at least $b_n-2(q_m-q_n)$, so $w_m\le w_n$. Optima exist because the feasible set is closed and $\operatorname{Tr}Y\le 1-q_m$. The bounds $-q_m\le w_m\le1$ and $q_m\to0$ give the asserted limit.

**⟨1⟩2. The limit identifies the largest dominated extension.** Embed each optimiser and $C_m$ in the plane. We have $\|C_m-\Gamma_s\|_1\le2\sqrt{q_m}$ by projecting a purification and using the outer-product identity with the original and projected vectors, whose norms are at most one. For any tolerance, a finite receiver projection captures all but that tolerance of each optimiser's marginal, uniformly in $m$. Use its domination by $C_m$, convergence of $C_m$ in trace norm, and enlarge the projection for the finitely many early terms. The loss of joint trace is bounded by the sum of the two marginal losses. The same purification bound gives uniform approximation by finite-dimensional bounded sets and hence a trace-norm convergent subsequence. Its limit is positive, swap invariant, has both marginals dominated by $\Gamma_s$ and trace $1-w_\infty$. For any feasible plane operator of trace $b$, cutting both receivers gives a test point of trace at least $b-2q_m$, so $w_m\le1-b$. This proves optimality of the plane limit. If $w_\infty=0$, the positive marginal differences have trace zero and thus both marginals equal $\Gamma_s$, with reference $I/2$. By `qc-reduction` (a) this gives a plane antidegrader. Step 1 proves the reverse direction. At the fixed-rectangle times of `qa-rectangle` (a), the unflagged tests $w_m\le0$ also pass, since a broadcast of the flagged channel can be cut to the same unflagged block.

**⟨1⟩3. The finite SDP has a positive dual.** On the allowed reference-receiver support use a variable $D_m\succeq0$. Then
$$
 b_m=\inf\bigl\{ \operatorname{Tr}D_m C_m:\ D_m\succeq0,\quad
 P_{K_m}(D_{m,\mathsf R\mathsf B}+D_{m,\mathsf R\mathsf B'})P_{K_m}/2\succeq I_{K_m}\bigr\}.                    \tag{2}
$$
The adjoint of the averaged marginal is the compressed average in (2). Swap symmetry can be dropped while forming the dual, since averaging a feasible point over swap preserves its trace and averaged marginal. The primal has a strictly feasible point: the principal block is positive definite on its allowed support by `qa-kernel` (a), so a sufficiently small positive multiple of $I_{K_m}$ has strictly smaller marginal there. The dual also has the strictly feasible point $2I$ on the allowed support. Finite-dimensional SDP strong duality therefore gives equality. One can alternatively use an individual feasible $D_m$ as a rigorous upper bound by multiplying the operator inequalities and taking the trace, without solving for the optimum.

**⟨1⟩4. Horizontal reflection and checkerboard conjugation remove one sector.** Let $\mathsf X$ be the flip on the bond, $\mathsf F_x$ the receiver reflection $(x,y)\mapsto(1-x,y)$, and $\mathsf F_y$ the reflection $(x,y)\mapsto(x,-y)$. Let $\mathsf Z$ be checkerboard sign $(-1)^{x+y}$, with $\mathsf Z_S$ its restriction to $S$. The marginal $C_m$ is invariant under $\mathsf X\otimes\mathsf F_x$, $I\otimes\mathsf F_y$, and the antiunitary $(\mathsf Z_S\otimes\mathsf Z)\operatorname{conj}$. For reflections use invariance of the Gaussian law and of hopping under relabelling. For conjugation use $\widetilde H(-v)=-\mathsf Z\widetilde H(v)\mathsf Z$, with the reality of $\widetilde H(v)$. Both identities apply also inside the window integral. On the triple space use
$$
 H_x=\mathsf X\otimes\mathsf F_x\otimes\mathsf F_x,\quad
 H_y=I\otimes\mathsf F_y\otimes\mathsf F_y,\quad
 \mathcal J=(\mathsf Z_S\otimes\mathsf Z\otimes\mathsf Z)\operatorname{conj}.
$$
These maps and receiver swap preserve $K_m$, since the paired transformations on the reference and the core receiver preserve their symmetric square. The three unitary involutions $H_x,H_y,\operatorname{Swap}$ commute. The antiunitary $\mathcal J$ commutes with the last two and anticommutes with $H_x$, from the three sign changes under crossing the bond reflection. Twirl by conjugations with these involutions, which commute as actions on operators even when their implementing maps anticommute. Feasibility and trace are preserved, by covariance of $\mathcal L$ and invariance of $C_m$. The positive operator now has the exact form
$$
                    Y=Z+\mathcal J Z\mathcal J^{-1},                  \tag{3}
$$
where $Z$ is the sum of four positive blocks with $H_x=+1$, labelled by eigenvalues $\nu$ of $H_y$ and $\eta$ of swap. Conversely every such $Z$ gives a positive symmetric $Y$ supported on $K_m$. The only remaining marginal inequality and objective are
$$
 \mathcal L(Z)+\mathcal J_{\mathsf R\mathsf B}\mathcal L(Z)\mathcal J_{\mathsf R\mathsf B}^{-1}\preceq C_m,
 \qquad \max 2\operatorname{Tr}Z .                                  \tag{4}
$$
This is a real-linear SDP. The unflagged receiver is used here, so checkerboard sign is defined on every receiver basis vector.

**⟨1⟩5. Block dimensions.** Let $l=(2m+2)(2m+1)-2$ be the exterior dimension in the rectangle and $j=2m$ the number of exterior sites fixed by $\mathsf F_y$. Write $C=\ell^2(S)$, $E=\mathsf B_{\rm kept}\ominus C$. With two core receivers $K_m$ is $\operatorname{Sym}^3 C$: the two reference-to-core transpositions generate all permutations of the three slots. With one core receiver the paired core and reference are symmetric. Combining the two placements with swap sign $\eta$ gives one copy of $\operatorname{Sym}^2 C\otimes E$ for each $\eta$. With no core receiver the space for sign $\eta$ is $\mathsf R\otimes\operatorname{Sym}^2 E$ or $\mathsf R\otimes\bigwedge^2 E$, respectively. Every $H_y$ eigenspace in each such sector is halved in dimension by restricting $H_x=+1$, because $\mathcal J$ exchanges the two horizontal eigenspaces. On the one-core sector, the dimension and vertical trace are $3l,3j$. On the no-core sector they are $l(l+\eta), j^2+\eta l$, by taking the trace of $(I+\eta\operatorname{Swap})(\mathsf F_y\otimes\mathsf F_y)/2$ and then multiplying by the reference dimension two. The four dimensions in (4) are consequently
$$
 2\mathbf1_{\{\nu=\eta=+1\}}+\frac{3(l+\nu j)}4+
 \frac{l(l+\eta)+\nu(j^2+\eta l)}4 .                                 \tag{5}
$$

### C. A scalar with a two-sided truncation estimate

**Statement.** At fixed time let $\mathfrak d(s)=\inf_{\gamma\in\mathcal C_{\rm tp}}\|\Gamma_s-\gamma\|_1$ and let $\mathfrak d_m(s)$ be the same distance after the rectangle-plus-flag compression, with the corresponding finite extendible set. Then
$$
 0\le\mathfrak d_m(s)\nearrow\mathfrak d(s),\qquad
 0\le\mathfrak d(s)-\mathfrak d_m(s)\le2\sqrt{q_m}+q_m.                \tag{6}
$$
The plane channel is antidegradable exactly when $\mathfrak d(s)=0$.

**⟨1⟩1. Embedding the flag bounds the error.** Applying the rectangle-plus-flag map on both receivers of an extension preserves the reference marginal and the bond kernel, and contracts trace distance. The finite distances are therefore nondecreasing and bounded by the plane distance. Embed a finite optimiser and its extension into the plane by sending the flag to one site outside the rectangle. This preserves the extension and the kernel. The embedded target consists of the principal block $C_m$ and a positive flag block of trace $q_m$. The purification estimate in B.2 bounds its distance to $\Gamma_s$ by $2\sqrt{q_m}+q_m$, proving (6). The plane extendible set is trace-norm closed: along a convergent sequence of its marginals, apply the uniform finite-cut and subsequence argument in B.2. The zero-distance assertion follows. The finite distance is an SDP with variables the positive extension and two positive operators that give $\Gamma_{s,m}-\mathcal L(Y)$ as their difference. Minimising the sum of their traces gives the trace norm, because the positive and negative parts attain that sum, and the triangle inequality gives the lower bound for any decomposition.

**⟨1⟩2. A factorial error bound for the plane cut.** Put $x=4hs$. By `d-hopping`, step ⟨1⟩1, the norm contribution of all ordered single-column paths with more than $m$ hops is bounded by $R_m(x)=\sum_{n>m}x^n/n!$. Every shorter path from $S$ lands in the rectangle. This applies before field and time averaging, hence
$$
 q_m\le\min(1,R_m(x)^2),\qquad
 R_m(x)\le\frac{x^{m+1}}{(m+1)!}\frac1{1-x/(m+2)}\quad(m+2>x).         \tag{7}
$$
The denominator bounds every subsequent ratio by $x/(m+2)$. In particular (6) has explicit uniform accuracy on every finite time interval.

**⟨1⟩3. Rational Choi coefficients with an explicit error.** Fix rational $h,s$. Cut each ordered hopping series at order $n_{\rm hop}$, and use a Taylor polynomial of degree $n_{\rm G}$ for the Gaussian factor of each path pair. A pair with $p,q$ hops has prefactor $(ihs)^p(-ihs)^q/2$, before multiplying by $z^{p+q}$ for the time fraction. Let $u_x,u'_x$ be the sums of the path dwell fractions at $x$ on the two simplices. Gaussian integration gives
$$
             e^{-s^2z^2 d_{\rm pair}},\qquad
 d_{\rm pair}=\tfrac12\sum_x(u_x-u'_x)^2\in[0,1].
$$
For the Taylor term of order $j$ the time factor after integrating the window is $1/(p+q+2j+1)$, and is one at an instant. Each polynomial monomial on the $p$-simplex with exponents $a_0,\ldots,a_p$ integrates to $\prod_i a_i!/(p+\sum_i a_i)!$. This follows by successively integrating one variable over the remaining mass using the beta integral with integer exponents, which is $a!b!/(a+b+1)!$ by integration by parts. The same applies to the $q$-simplex. Summing paths therefore produces complex rational coefficients, with no numerical oscillatory quadrature. Hermiticity is preserved by exchanging the two paths.

The full Choi error from the hopping cut is at most $R_{n_{\rm hop}}(x)(2+R_{n_{\rm hop}}(x))$, by comparing the two joint Choi vectors before tracing the field. For the Gaussian replacement each kept entry incurs an error bounded by
$$
 B_{\rm entry}=\frac12\Big(\sum_{j=0}^{n_{\rm hop}}\frac{x^j}{j!}\Big)^2
                 \frac{s^{2(n_{\rm G}+1)}}{(n_{\rm G}+1)!}.           \tag{8}
$$
The Taylor remainder bound uses the absolute value at most one of each derivative of $e^{-u}$ for $u\ge0$; the path count at order $j$ is at most $4^j$. Let $n=|\Lambda_m|$. For the flagged coefficient use $I/2$ minus the sum of the $n$ reference blocks of the kept diagonal. The entrywise error sum is at most $((2n)^2+4n)B_{\rm entry}$, an upper bound on the trace norm. For the hopping error this flag prescription agrees with compressing the truncated Choi matrix except for replacing its reference marginal, an adjustment of trace norm at most the hopping error itself. Thus twice the hopping error plus the stated entrywise error bounds the finite SDP data in trace norm. For fixed $s$ both losses can be made arbitrarily small. For a finite time interval use its upper endpoint for both losses.

**⟨1⟩4. Effective approximation of the finite distance.** The value of the distance changes by at most the trace-norm error in its target matrix, by the triangle inequality. Here is a finite rational procedure to approximate the value on rational data, independent of SDP solver tolerances. Represent the Hermitian extension variables in rational ambient coordinates, imposing their support, swap and reference constraints as affine equalities with rational coefficients. The common kernel projector has rational entries, since its constraints are equalities of site-coordinate entries. The extension $\Theta_0=I_{K_{m,\rm flag}}/\dim K_{m,\rm flag}$ is strictly positive on that kernel and satisfies the reference constraint. Indeed simultaneous qubit unitaries on the reference and on the two receiver cores preserve both kernel conditions, while acting trivially on the other receiver sites. This invariance forces its reference marginal to be scalar. For a prescribed error $0<\epsilon<1$, mixing any feasible point with $\Theta_0$ with weight $\epsilon/8$ costs at most $\epsilon/4$ in trace norm and gives eigenvalues at least $\epsilon/(8\dim K_{m,\rm flag})$ on the kernel. Gaussian elimination parameterises the affine equalities by free coordinates among the original entries, which lie in $[-1,1]$ for a state. Enumerate a rational mesh on this cube fine enough that rounding moves the ambient operator by trace norm at most $\min(\epsilon/4,\epsilon/(16\dim K_{m,\rm flag}))$. Such a mesh is explicit using the sum of the entrywise absolute values of the basis matrices in the affine parameterisation. Positivity on the kernel is preserved by this rounding. Keep the feasible candidates, using exact positivity tests on rational Hermitian matrices, and evaluate their marginal trace norms to error $\epsilon/4$ by isolating the real roots of the rational characteristic polynomials. For example, positivity can be tested by all principal minors, and Sturm sequences with a square-free factorisation give the eigenvalues with multiplicity to any prescribed rational intervals. The minimum over the mesh then determines the distance to error at most $\epsilon$. This is a finiteness argument with explicit refinement, not a practical complexity estimate.

**⟨1⟩5. A one-dimensional time test with an explicit modulus.** Spectral calculus gives $\|(e^{-is\widetilde H}-e^{-is'\widetilde H})|i\rangle\|\le |s-s'|\|\widetilde H|i\rangle\|$. The expected square of the norm on the right, with the time difference removed, is $1+4h^2$. Take the root mean square on a Bell test, then bound the Choi trace distance by twice the vector distance. For a window apply the same bound at times $zs,zs'$ and integrate $z\in[0,1]$. Thus $\mathfrak d(s)$ is Lipschitz with constant $2\sqrt{1+4h^2}$ for instants and $\sqrt{1+4h^2}$ for windows. For $0<h\le2^{-64}$ and integer $s_0\ge1$, define
$$
       \mathcal I_h(s_0)=\int_0^\infty e^{-u}\mathfrak d(s_0+u)\,du.   \tag{9}
$$
This nonnegative number is zero exactly if the integrand vanishes at every $u\ge0$, by continuity. By (6), and `qa-criterion` (b)–(c), this is exactly inequality (1) there with the same $s_0$. For rational $h$ the number in (9) has deterministic approximations with arbitrarily small explicit error. On the part past $U$ the integral is at most $2e^{-U}$, since any distance between states is at most two. On $[0,U]$, use (6)–(8) and the finite approximation in step 4, with one spatial cutoff valid up to $s_0+U$. A quadrature mesh of width $\Delta$ with the weight $e^{-u}$ integrated on each interval incurs an error at most $2\sqrt{1+4h^2}\Delta$ from time sampling. This gives a scalar test and certifies any strict positive value once a lower enclosure exceeds zero. Eventual vanishing requires more than such enclosures at individual $s_0$.

### D. Certified early-time inequalities and nonuniformity in disorder

**Statement.** The range and constants are those of summary item 4. All comparisons are for the uncompressed plane channel, with $m=0$ used as a necessary test.

**⟨1⟩1. A Bell observable bounds the principal extension trace.** At $m=0$, $K_0=\operatorname{Sym}^3\mathbb C^2$. For $\phi=(|00\rangle+|11\rangle)/\sqrt2$, the top eigenvalue of the compression of $|\phi\rangle\langle\phi|_{\mathsf R\mathsf B}\otimes I$ to $K_0$ is $2/3$, also the pure core case of `qa-rank-one`. To compute it, symmetrise $\phi\otimes y$ for $y\in\mathbb C^2$. The three placements of $y$ have squared norm $\|y\|^2$ and every cross inner product equals $\|y\|^2/2$. Their mean has squared norm $2\|y\|^2/3$, giving the norm of the compressed projector. For any feasible $Y$ in (1), $\operatorname{Tr}[(I-|\phi\rangle\langle\phi|)\mathcal L(Y)]\ge\operatorname{Tr}Y/3$. Domination by $C_0$ gives
$$
                     b_0\le3(1-\langle\phi,\Gamma_s\phi\rangle).
$$

**⟨1⟩2. A plane estimate with no box approximation.** At zero hopping the Bell expectation is $(1+g_s)/2$, by the Gaussian dephasing formula of `j-zero`. Duhamel's formula for the bounded hopping perturbation gives the operator norm bound $4hs$ between the sample unitaries at hopping $h$ and zero. The normalised Choi full trace distance is at most $8hs$, by the two-vector estimate and averaging, also for the window. The escape probability from the bond on either site input is at most $(4hs)^2$ since the zero-hopping vector stays on that site. For $s\le 1/2$, $g_s\ge e^{-s^2}\ge 1-s^2\ge3/4$, so $b_0\le3/8+12h$ and $q_0\le4h^2$. They give $w_0>0$ at $h=2^{-64}$.

**⟨1⟩3. Coherent information near zero hopping.** At the uniform input the zero-hopping value is $\log2-H_2((1-g_s)/2)\ge g_s^2/2$. Its derivative as a function of $g_s\in[0,1)$ is $\tfrac12\log((1+g_s)/(1-g_s))\ge g_s$, and the value is zero at $g_s=0$. For a half-distance $b\le1$ the entropy modulus of `j-definitions` (g)(i) is $f_n(b)=2b\log n+(1+b)\log(1+b)-b\log b\le(2\log n+3)\sqrt b$, using $(1+b)\log(1+b)\le2b$ and $-b\log b\le\sqrt b$. Here the half-distance is at most $\min(1,4hs)$, so the loss is at most $10\sqrt{hs}$. This yields $I_c\ge g_s^2/4$ under $1600hs\le g_s^4$, and `j-definitions` (d) gives the same lower bound for $Q$. For instance for $s\ge1$ the condition is satisfied at every $0<h\le e^{-4s^2}/(1600s)$ for instants, and every $0<h\le e^{-4}/(1600s^5)$ for windows, since $g_s\ge e^{-1}/s$ in the latter case. This rules out a common terminal threshold uniform down to $h=0$. The bound on $h$ decreases with $s$.

### E. An impurity bound for arbitrary finite-block inputs

**Statement.** For $0<h\le2^{-64}$, put $\eta_0=1/40$, $g_0=h/64$, $\delta_0=g_0\eta_0/128$, $b_\partial=6$, $w=4hb_\partial(32b_\partial)^2$, and
$$
 \begin{split}
 V_\partial&=2+4h+4hw+512h(1+w)/\eta_0+16h^2/\delta_0,\\
 p_*&=\tfrac12\rho(V_\partial+1)^6(2\delta_0)\rho(16h+\delta_0+2)^2,\\
                         \beta_h&=9p_*/3200 .
 \end{split}\tag{12}
$$
For every $k\ge1$ and state $\omega$ on $S^{\otimes k}$, with $D=2^k$, for the plane channel of either time law and $s\ge2$,
$$
 I_c(\mathcal N_s^{\otimes k},\omega)\le
 -\tfrac12\beta_h^k(1-\operatorname{Tr}\omega^2)
 +f_D\bigl(\min(1,D k C_hs^{-e_J/2}/2)\bigr).                        \tag{13}
$$
At the plane plateau the same bound holds with the last term removed. For $r>0$, define $\zeta=\beta_h^k r/2$ and $b_{\rm ent}=\min(1/2,[\zeta/(2(2\log D+3))]^2)$. For every input of impurity at least $r$, (13) is at most $-\zeta/2$ once $s\ge\max\{2,(D k C_h/(2b_{\rm ent}))^{2/e_J}\}$.

**⟨1⟩1. A two-element frame gives two disjoint classes of plateau eigenvectors.** Use $f_0=(2,1)/\sqrt5$, $f_1=(1,2)/\sqrt5$, zero-padded outside $S$. Work first with a finite Dirichlet square containing $S$ and its six exterior neighbours. For each $i=0,1$, the Gaussian expected *count* of its normalised real eigenvectors within $\eta_0$ of $f_i$, with sign chosen towards $f_i$, is at least $p_*$. To see this, apply the marked-energy chart in `qa-rectangle`, steps ⟨2⟩1–⟨2⟩4 of ⟨1⟩2, with connected prescribed set $S$ of two sites and collar of six sites. Those steps use the connected-set quadratic form and exterior response for any such core. In their notation the gap bound is $g_0$, and $0\le v_j^*\le16h$ because the coordinate ratio of each $f_i$ is at most two. The good-exterior probability is at least $1/2$. The collar floor $V_\partial$ makes the Schur correction at most $\delta_0$ and the outside-to-core norm at most $(1+w)4h/(512h(1+w)/\eta_0)\le\eta_0/128$. The core eigenvector, signed toward $f_i$, is within $\sqrt2\,2\delta_0/(g_0-2\delta_0)$ by the eigenvector bound in ⟨2⟩3. Normalising the extension costs at most twice its outside-to-core norm in vector distance, so the resulting whole eigenvector is within $\eta_0$ of $f_i$. The marked-energy integration has Jacobian at least one, uses $E\in[0,1]$, core relative potential volume $2\delta_0$, and the two density bounds in (12). The count bound follows without a local tensor-overlap factor, since the mark used here is membership in the stated class. The classes are disjoint even up to sign, since $\min\|f_0\pm f_1\|=\sqrt{2/5}>2\eta_0$.

**⟨1⟩2. Extract measures of the same mass and control their frame.** In each class scale down the expected eigenvector count measure to mass $p_*$, writing it as $p_*\mu_i$ with $\mu_i$ a probability measure. The plateau channel of this square is the averaged rank-one ensemble by `d-structure` (a)–(b), so the retained classes give a positive subensemble of that channel. If $u\in\operatorname{supp}\mu_i$, then the difference of the outer products of $P_Su$ and $f_i$ is bounded in operator norm by $2\eta_0$, by their vector distance and norms at most one. Since $\sum_i|f_i\rangle\langle f_i|$ has eigenvalues $1\pm4/5$, the summed restricted frame of the two measures is at least $(1/5-4\eta_0)I=I/10$. For $u\in\operatorname{supp}\mu_i$, $v\in\operatorname{supp}\mu_j$, their real signed inner product is at least $4/5-2\eta_0=3/4$. For $k$ independent calls the $D$ tensor product measures therefore have summed restricted frame at least $10^{-k}I$, and every pair of full receiver product eigenvectors drawn from these measures has overlap of modulus at least $(3/4)^k$.

**⟨1⟩3. Two overlapping receiver vectors force conditional entropy.** Purify $\omega$ with the canonical $D$-dimensional reference. A real product eigenvector $u$ contributes the pure product vector $a\otimes u$, with $a=\sqrt{\omega^{\mathsf T}}P_{S^{\otimes k}}u$, to the joint output ensemble. For another such $v$ write $b=\sqrt{\omega^{\mathsf T}}P_{S^{\otimes k}}v$, $c=|\langle u,v\rangle|$, and $g=\|a\|^2\|b\|^2-|\langle a,b\rangle|^2\ge0$. Consider the positive sum of the two pure product outer products. Its trace is $N=\|a\|^2+\|b\|^2\le2$. When $N>0$, the two eigenvalues on the spans of the corresponding vectors, padded with zero if necessary, are obtained from the corresponding two-by-two Gram matrices, counting a zero if their rank is one. The receiver determinant is $x_B=\|a\|^2\|b\|^2(1-c^2)/N^2$, and the joint determinant is $x_B+c^2g/N^2$. The entropy of a trace-one two-by-two positive matrix of determinant $x$ is $G(x)=H_2((1-\sqrt{1-4x})/2)$. On $0<x<1/4$, $G'(x)=\log((1+\sqrt{1-4x})/(1-\sqrt{1-4x}))/\sqrt{1-4x}\ge2$, by integrating $2/(1-z^2)\ge2$ from zero to $z=\sqrt{1-4x}$. Continuity covers both endpoints. Hence the conditional entropy of this pair multiplied by its trace is at least $2c^2g/N\ge c^2g$. If $N=0$ the bound is zero on both sides.

**⟨1⟩4. Sum over pairs to obtain the plateau bound.** Write $\mu_a^{(k)}$, $1\le a\le D$, for the product measures of step 2. Their joint output subensemble after purification enters with common coefficient $p_*^k$. Express this subensemble as the sum over all ordered pairs of independent draws from $\mu_a^{(k)},\mu_b^{(k)}$, contributing the two product terms of step 3 with coefficient $p_*^k/(2D)$. Every single term then has its original coefficient by summing the other index. The remaining plateau ensemble is separable, so its conditional entropy is nonnegative by concavity of conditional entropy and the zero value on pure product states. Concavity follows by adding a classical mixture label and using nonnegativity of conditional mutual information when that label is discarded, as in the entropy inputs of `qa-rare`. Apply the same concavity to the decomposition into pairs and the remainder. For a finite square, this applies also to the measures used here by finite-dimensional approximation and continuity of conditional entropy. If $G_{\rm ref}$ is the sum of the expected outer products of the reference vectors from the $D$ probability measures, then the sum over ordered pairs of their expected $g$ is $(\operatorname{Tr}G_{\rm ref})^2-\operatorname{Tr}G_{\rm ref}^2$, by independence. Step 2 gives $G_{\rm ref}\succeq 10^{-k}\omega^{\mathsf T}$, so every eigenvalue in decreasing order dominates the corresponding eigenvalue of $10^{-k}\omega^{\mathsf T}$ by the min-max principle. Summing products of distinct eigenvalues gives a bound $100^{-k}(1-\operatorname{Tr}\omega^2)$. The entropy of the original plateau output conditioned on the receiver thus satisfies
$$
 H(\mathsf R^{\otimes k}|\mathsf B^{\otimes k})\ \ge\
 \frac{p_*^k}{2D}(9/16)^k100^{-k}(1-\operatorname{Tr}\omega^2)
 =\tfrac12\beta_h^k(1-\operatorname{Tr}\omega^2).
$$
The count and entropy estimates are uniform over all surrounding squares containing the collar.

**⟨1⟩5. Transfer to the evolving plane and to its plateau.** By `qa-rectangle` (b), the uncompressed plane Choi state at $s\ge2$ and the embedded plateau of the specified growing square differ in full trace norm by at most $C_hs^{-e_J/2}$. The square contains the bond and its collar since its number of extra layers is at least one. Tensor telescoping changes the bound to $kC_hs^{-e_J/2}$, since each state factor has trace norm one. A purification of $\omega$ is obtained from the normalised $D$-dimensional Bell vector by a reference filter of norm at most $\sqrt D$, so the joint trace distance is at most $DkC_hs^{-e_J/2}$. The finite-reference continuity estimate of `j-definitions` (g)(i) gives (13) and the stated time threshold. The embedded square plateau Choi states converge in trace norm to $\Gamma_\infty$ by `qa-tests`, proof ⟨1⟩1, for the same growing squares. For each fixed $k$ the preceding telescope and filter therefore also transfer the plateau bound. No measurement of the actual plane receiver is used in the transfer.

**⟨1⟩6. An explicit range of growing block lengths.** Positivity in (13) implies
$$
  1-\operatorname{Tr}\omega^2 <
  2(2k\log2+3)\sqrt{kC_h/2}\,(\sqrt2/\beta_h)^k s^{-e_J/4}.           \tag{14}
$$
For $1\le k\le e_J\log s/[8\log(\sqrt2/\beta_h)]$ the right-hand side is at most $2(2k\log2+3)\sqrt{kC_h/2}\,s^{-e_J/8}$. This constrains a class of block lengths and inputs growing with time. It does not bound the sign over the supremum of all block lengths in `j-definitions` (d).

### F. Complementary square-root ranges and remote receiver tests

**Statement.** At every finite $s>0$, $h>0$, and for either time law, let $\alpha,\beta$ be orthonormal bond inputs. Write $\mathfrak e_\alpha,\mathfrak e_\beta$ for their complementary states in the full-field dilation (with the time space for a window). Then
$$
             \operatorname{Ran}\mathfrak e_\alpha^{1/2}\cap
             \operatorname{Ran}\mathfrak e_\beta^{1/2}
               =\mathbb C\,\sum_{i,j\in S}\alpha_i\beta_j f_{ji},    \tag{15}
$$
where $f_{xi}=(v,z\mapsto\langle x|e^{-izs\widetilde H(v)}|i\rangle)$ and $z=1$ at an instant. The line in (15) is nonzero. Neither complementary state dominates the other up to any finite constant. The same absence of operator domination holds for the two receiver states, even for an orthonormal pair of entangled block inputs at any fixed block length.

**⟨1⟩1. Solve the range intersection using the exact kernel.** Let $A_\alpha$ be the linear Hilbert–Schmidt operator from $\mathsf B$ to the field space defined on site vectors by $A_\alpha|x\rangle=\sum_i\alpha_i f_{xi}$. Then $\mathfrak e_\alpha=A_\alpha A_\alpha^*$. Polar decomposition gives equality of the possibly nonclosed ranges $\operatorname{Ran}A_\alpha=\operatorname{Ran}\mathfrak e_\alpha^{1/2}$: the partial isometry in $A_\alpha=\mathfrak e_\alpha^{1/2}U$ has final space the support of $\mathfrak e_\alpha$. For the common map $e_i\otimes|x\rangle\mapsto f_{xi}$, the Gram operator is twice the transpose of the normalised Choi operator in the site basis. Its kernel is therefore the real antisymmetric line by `qa-kernel` (a). An equality $A_\alpha u=A_\beta v$ requires $\alpha\otimes u-\beta\otimes v$ to belong to that line. In the bond coordinates the line is also spanned by $\alpha\otimes\beta-\beta\otimes\alpha$, since their determinant is nonzero. In the two reference components this gives $u=c_0\beta,\ v=c_0\alpha$ for a scalar $c_0$. The resulting vector in the field space does not vanish since the product $\alpha\otimes\beta$ is outside the kernel. This proves (15).

**⟨1⟩2. Complementary order is excluded.** If $\mathfrak e_\beta\preceq C\mathfrak e_\alpha$ for finite $C$, then $\|A_\beta^*y\|\le\sqrt C\|A_\alpha^*y\|$ for all field vectors $y$. The rule $A_\alpha^*y\mapsto A_\beta^*y$ therefore extends to a bounded map on the closure of the first range and by zero on its orthogonal complement. Taking adjoints implies $\operatorname{Ran}A_\beta\subset\operatorname{Ran}A_\alpha$. But $A_\beta$ is injective by the exact Choi kernel, since $\beta\otimes u$ for nonzero $u$ cannot be antisymmetric. It has infinite-dimensional range, contrary to (15). Exchanging $\alpha$ and $\beta$ excludes the other inequality.

**⟨1⟩3. Receiver order is excluded by a far-row projection.** At the horizontal row of `qc-row` the two launches have the same distance $L$. After division by $c_L\sqrt\varkappa$, its field and time purification map is within $\sqrt2 e_L$ in operator norm of the ideal isometry $V_L^{(0)}$ that maps (i) to $\psi_i\otimes(z^L/\sqrt\varkappa)$. Indeed the single-column errors are at most $e_L$ in the tilted law of `qc-row` (b), equivalently in the original law with this normalisation, and there are two columns. The $\psi_i$ are orthogonal by the clean line unitarity. The $k$-fold map differs from the $k$-fold ideal by at most $\epsilon_L=(1+\sqrt2 e_L)^k-1$, by telescope and $\|V_L^{(0)}\|=1$. On the row tensor block, take the rank-one receiver test given by the ideal encoded receiver vector of the second block codeword. The expectation divided by $(|c_L|^2\varkappa)^k$ is at most $\epsilon_L^2$ on the first input, and at least $(1-\epsilon_L)_+^2$ on the second. Since $e_L\to0$ at fixed time, their ratio excludes domination by any finite constant. The opposite test exchanges the two inputs. The actual row is part of the uncompressed receiver and the expectation has not been renormalised by success on either codeword.

### G. The instantaneous tail projection in the gluing estimate

**Statement.** For $h>0$ and an instant $s>0$, in the full-field dilation let $\mathcal E_m$ be the closed span of all $\overline{f_{xi}}$ with $x\notin\Lambda_m$, $i\in S$. The constant vector $\Omega$ belongs to $\bigcap_m\mathcal E_m$. In the unnormalised convention of `qc-reduction` (f), let $A_C$ send each kept reference-site coordinate to $\overline{f_{xi}}$. For the split at rectangle $m$, the exact Schur cost on the kept block is
$$
 \begin{split}
 D_0&=A_C^*P_{\mathcal E_m}A_C\\
    &=A_C^*|\Omega\rangle\langle\Omega|A_C
      +A_C^*(P_{\mathcal E_m}-|\Omega\rangle\langle\Omega|)A_C .       \tag{17}
 \end{split}
$$
The second term is positive. For a fixed finite set of kept coordinates compressed out of each $D_0$, the limit as $m\to\infty$ is obtained by replacing $P_{\mathcal E_m}$ by $P_{\cap_m\mathcal E_m}$.

**⟨1⟩1. The constant vector is present arbitrarily far out.** Fix one launch $i$. Take a horizontal row beyond the rectangle, and contract $f_{xi}/c_L$ over that row with the clean unit vector $\psi_i$ of `qc-row` (b), using the conjugate coefficients of $\psi_i$. In the instant time law the resulting $L^2$ field vector is within $e_L$ of $\Omega$. The row sum is an $\ell^2$ contraction of a vector of row-indexed field functions, so the contraction converges in field norm and belongs to the closed row span. After conjugation it remains within $e_L$ of $\Omega$ and belongs to $\mathcal E_m$. Taking $L\to\infty$ proves the claim. The contractive norm bound used here is the rms column estimate, without a lower bound on the row probability.

**⟨1⟩2. The Schur expression is a projection.** Write $A_{\rm ext}$ for the corresponding exterior Gram map. In `qc-reduction` (f), the off-diagonal and exterior blocks are $A_C^*A_{\rm ext}$ and $A_{\rm ext}^*A_{\rm ext}$. Substituting these into the regularised Schur cost places
$$
 A_{\rm ext}(A_{\rm ext}^*A_{\rm ext}+\varepsilon I)^{-1}A_{\rm ext}^*
$$
between $A_C^*$ and $A_C$. By polar decomposition this equals the spectral function $\lambda/(\lambda+\varepsilon)$ of $A_{\rm ext}A_{\rm ext}^*$. Dominated convergence for its spectral measure yields strong convergence to $P_{\mathcal E_m}$, and the limit in the finite kept block is in norm. The rank-one summand in (17) is the kept Choi vector of the instantaneous mean propagator times its adjoint, without a normalisation by a tail mass. Finally the subspaces $\mathcal E_m$ decrease. For $n\ge m$ the squared distance between their two projections on any vector equals the difference of squared projected norms, so the projections converge strongly, to the projection on the intersection. With a fixed finite set of tested coordinates this gives the stated compressed limit. For a window the Schur projection identity itself still holds in the enlarged field space. The row argument for inclusion of $\Omega$ used the instantaneous time law.

## 4. Checks

Run `nice -n 10 python3 theory/large_t/scratch39/check_exact.py` from the project root. This checks the four block dimensions in (5) for rectangles $m=0,1,2$ by counting the actions on the site-coordinate symmetry orbits, and checks the checkerboard conjugation sign. It also reproduces selected paired-path Gaussian and time coefficients in exact rational arithmetic, the plateau frame and coefficient in (12)–(14), and the Bell bound used in D. These are geometry and coefficient checks. No disorder sampling or numerical SDP is used. Proofs use the accepted record and the marked chart of `qa-rectangle` with the core and collar specified in E.1. No external literature was consulted.

## 5. What failed and what is there instead

- **REFUTED by the comparison channels of `qa-neighbourhood`.** Exact bond kernel and small trace-norm perturbation about the plateau do not give a sufficient neighbourhood. A gives the physical closed tangent cone, but membership in the closure does not provide an extension of a given finite correction.
- The principal SDP in B keeps all coherences within the receiver rectangle. Its marginal *domination* and trace condition are both needed. C's flagged SDP supplies a two-sided estimate on whole-plane distance. A strictly positive defect at a rational time can be certified by either reduction. The reductions leave the sign of a sequence of exact zeros at arbitrarily late times unresolved.
- The closed complementary support in `qa-rare` cannot be replaced by the square-root range in (15). Even though receiver and environment operator domination both fail, neither non-domination proves a sign for the difference of their Holevo informations. E gives a negative bound for mixed inputs with an explicit purity and block-length dependence.
- The sufficient gluing estimate of `qc-reduction` (f) is controlled by a projection onto a *closed exterior span*. By (17), even arbitrarily far instant rows capture the constant field vector. `qa-vacuum` bounds the absolute mean-propagator contribution at late times and leaves the second term of (17) uncontrolled. Treating factorially small exterior mass as factorially small Schur cost would miss this projection.

## 6. What to do next

1. **PROVED MODULO a uniform whole-plane estimate.** At a fixed $h\in(0,2^{-64}]$, either certify $b_m(s)\ge1-2q_m(s)$ for every $m>\mathsf j(s)$ and every sufficiently large $s$, or exhibit $b_m(s)<1-2q_m(s)$ on an unbounded sequence of times. By B and `qa-rectangle` these are respectively sufficient for U1 and for its negation. Equivalently, prove or disprove $\mathcal I_h(s_0)=0$ at some integer $s_0$. The unresolved estimate is uniform over $m$ at each time.
2. **CONJECTURE.** At some sufficiently small fixed $h>0$, the principal-block deficits have zero limit on a terminal interval. Subjective odds $50\%$ for each law. In the instantaneous gluing approach, a more specific target is a quantitative upper bound on the second term of (17) plus the cost of the duplicate marginal in `qc-reduction` (f). For a window the corresponding projection acts on the full time and field space.
3. **CONJECTURE.** At some sufficiently small fixed $h>0$, $Q$ is positive at arbitrarily late times. Subjective odds $30\%$ for each law. Equation (14) constrains the needed input impurity at the block lengths in E.6. Determining the sign across the remaining range requires control beyond the square-root range calculation.
