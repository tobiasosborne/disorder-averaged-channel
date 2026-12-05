# Report 50. Collective Gaussian modes of the dilated lattice walk

## 1. Summary

1. **PROVED.** For a site launch on a finite induced square-lattice patch, the real occupation matrix is the Gram matrix of `sp-frame`'s dwell vectors, scaled by \(\sigma^2\). Displacement by the averaged dwells subtracts one positive rank-one matrix. The anomalous matrix equals the negative of the occupation matrix, with or without this centering. The centered uniform mode is exactly in its vacuum.
2. **PROVED.** For centered eigenvalues \(n_k\) in decreasing order, the optimal Gaussian occupations are \(g(n_k)=(\sqrt{1+4n_k}-1)/2\). This rule is exact for the walk. With any fixed number \(m\) of unrestricted modes, the smallest sum of the occupations of the remaining modes over all Gaussian frames is \(\sum_{k>m}g(n_k)\). The corresponding vacuum projection discards at most that squared norm. This is a sufficient bound on the loss.
3. **PROVED.** A fixed real rotation preserves the dilation, the complete-exterior residual estimate and the spatial shell arguments of `ft-certificate`. Its graph, coefficient rounding and reflection quotient have to be recomputed. A differentiable moving frame adds an explicit quadratic generator. On a connected finite patch, all \(N-1\) nonuniform centered eigenvalues grow at least quadratically at sufficiently large times, with the constants in §3.5. If at least two modes are frozen, even the optimal Gaussian occupation of the frozen part grows at least linearly.
4. **NUMERICS.** At \(Jt=4.7\), the 2,000-field \(25\times25\) calculation needs 41 / 126 / 223 raw modes and 62 / 152 / 251 centered and optimally squeezed modes for 90%, 99% and 99.9% of the respective traces. Late-time fine ranks are volume sensitive.
5. **NUMERICS.** At matched active size on the open \(3\times3\) test, the uncentered collective rotation changes the integrated exterior RMS charge by at most 6% and gives about nine times as many exterior matrix entries.
6. **ESTIMATE / OPEN.** The moment-based counts and the independent geometric model give no basis-size case for a collective-only extension. The certified width-0.01 horizon remains \(Jt=4.700\).

A referee model different from the author model will check the proofs and the scope of the numerical comparisons.

## 2. Notation

The dictionary's \(J,\sigma,H,v_x,o,A,t,P_R\) retain their meanings. The basis calculations use physical time \(t\), and the numerical tables give \(Jt\). Patches have open edges, and \(\Lambda\) is a finite induced patch of \(\mathbb Z^2\) unless otherwise specified. The particle projector is \(n_x=|x\rangle\langle x|\), following `sp-frame`. Inner products are linear in their second slot.

| Local notation | Meaning |
| --- | --- |
| \(\Psi(v)=U_t(v)\delta_o\), \(K_x(t)\), \(\mu_x\) | Joint amplitude, dwell operator, mean dwell, as in `sp-frame` (b) |
| \(N\), \(\mathsf G_s\), \(\mathsf B_s\) | Number of sites, occupation Gram matrix and anomalous matrix in the frame centered on dwell \(s\) |
| \(a_{s,x}=a_x+i\sigma s_x\), \(\mathsf G=\mathsf G_\mu\) | Phase-displaced annihilator and mean-centered Gram matrix |
| \(q,p\) | Column vectors of field quadratures, \([q_x,p_y]=2i\delta_{xy}\), with vacuum variances one |
| \(g(n)=2n/(\sqrt{1+4n}+1)\) | Optimal Gaussian occupation corresponding to \(n\) |
| \(b_\Lambda\), \(D_\Lambda\) | Finite-patch launch overlap bound and maximum graph distance from the launch |
| \(\mathcal W\), \(B(t)\), \(c(t)\) | Gaussian frame unitary, its real invertible linear change of coordinates, and its phase parameter |

## 3. Proofs

### 3.1 Occupation, anomalous matrix and the uniform coordinate

**Statement.** For any real \(s\) on a finite patch, let \(a_x=\partial_{v_x}\), \(a_x^\dagger=v_x-\partial_{v_x}\), and put \(\mathsf G_{s,xy}=\langle a_{s,x}\Psi,a_{s,y}\Psi\rangle\), \(\mathsf B_{s,xy}=\langle\Psi,a_{s,x}a_{s,y}\Psi\rangle\). Then
\[
\begin{aligned}
\mu_x &= \mathbb E\langle\delta_o,K_x\delta_o\rangle,\qquad
\langle a_x\rangle=-i\sigma\mu_x,\qquad \sum_x\mu_x=t,\\
\mathsf G_{s,xy}&=\sigma^2\mathbb E\langle(K_x-s_x)\delta_o,(K_y-s_y)\delta_o\rangle,\\
\mathsf G_s&=\mathsf G+\sigma^2(\mu-s)(\mu-s)^\top,\qquad
\mathsf B_s=-\mathsf G_s,\\
\mathsf G\mathbf 1&=0,\qquad
\mathsf G_0\mathbf 1=\sigma^2t\,\mu,\qquad
0\le \operatorname{tr}\mathsf G\le\operatorname{tr}\mathsf G_0\le(\sigma t)^2.
\end{aligned}                                                    \tag{1}
\]
Every matrix \(\mathsf G_s\) is real symmetric positive semidefinite. The uniform oscillator factors as a coherent state. The uncentered cross moments of this product include the product of means.

**⟨1⟩1. Dwell vectors and means.** Use `sp-frame` (b) for \(a_x\Psi=-i\sigma U_t K_x\delta_o\). Unitarity gives the Gram formula. Since \(\sum_x n_x=I\), \(\sum_x K_x=tI\). Each \(K_x\) is positive and \(K_x^2\le tK_x\), so summing the diagonal gives the raw trace bound. Subtract the means in the Gram product to get the rank-one identity and multiply each Gram matrix by \(\mathbf 1\) to get the two vector identities.

**⟨1⟩2. Reality from bipartiteness.** Let \(S|x\rangle=(-1)^{x_1+x_2}|x\rangle\). Real hopping and \(SAS=-A\) give \(H(-v)=-SH(v)S\), so \(U_u(-v)=S\overline{U_u(v)}S\) and \(K_x(-v)=S\overline{K_x(v)}S\). The sign of \(S\delta_o\) cancels from each inner product. Pairing \(v\) and \(-v\) removes the imaginary part of the Gram integrand, and \(k_y(v)=\langle\delta_o,K_y(v)\delta_o\rangle\) is even under simultaneous field reversal. Reality holds without spatial reflection symmetry of the patch.

**⟨1⟩3. Anomalous matrix by parts.** Pointwise,
\[
\Psi(v)^\dagger\partial_{v_y}\Psi(v)=-i\sigma k_y(v),\qquad \Psi(v)^\dagger\Psi(v)=1.
\]
Use Gaussian integration by parts on \(v_x\) in the derivative of \(\Psi^\dagger\partial_{v_y}\Psi\). The first product term is \((\mathsf G_0)_{xy}\), the second is \((\mathsf B_0)_{xy}\), and the right side is \(-i\sigma\mathbb E[v_x k_y(v)]=0\). The derivative bounds needed for parts hold also for mixed derivatives. Iterating Duhamel for bounded rank-one perturbations gives two time-ordered integrals over triangles of area \(t^2/2\), with integrand norms at most \(\sigma^2\). The first derivatives and mixed derivatives are therefore in Gaussian \(L^2\), and integration by parts with cutoffs converges against the Gaussian. Expanding \(a_{s,x}a_{s,y}\) changes \(\mathsf B_0\) by \(\sigma^2(s_x\mu_y+s_y\mu_x-s_xs_y)\), giving (1).

**⟨1⟩4. Exact factor and scope.** With \(u_0=N^{-1/2}\sum_xv_x\), \(H=\sigma u_0 I/\sqrt N+H_{\perp}(v)\), where \(H_{\perp}\) depends only on the remaining independent coordinates. The state factors with \(e^{-i\sigma t u_0/\sqrt N}\) on \(u_0\), hence its centered vacuum is exact. The same derivative and anomalous identities hold entrywise on the plane by bounded coordinate perturbations, and \(\sum_xK_x=tI\) strongly by positivity. The same trace bound gives a positive trace-class occupation matrix on the site mode space \(\ell^2\). The constant vector is not in this space, so the finite-volume uniform oscillator has no such normalization on the plane.

### 3.2 Optimal Gaussian occupation and projection

**Statement.** Let \(n_1\ge\cdots\ge n_N\) be the eigenvalues of \(\mathsf G\). In the centered state the symmetrized covariance of \((X,Y)=(a_\mu+a_\mu^\dagger,(a_\mu-a_\mu^\dagger)/i)\) has blocks \(I,0,I+4\mathsf G\). In the real eigenbasis, elementary squeezes with \(e^{4r_k}=1+4n_k\) give symmetrized covariance \(\sqrt{1+4n_k}\,I_2\) on mode \(k\) and zero between modes. They yield the all-frame optimum from Summary 2. The same squeeze formula applied to \(\mathsf G_s\) optimizes the trace among all linear canonical transformations with that *fixed* phase center, using the uncentered second moments of the displaced variables.

**⟨1⟩1. Exact second moments.** \(X_x=v_x\) and the position marginal is the product Gaussian because of pointwise particle normalization. Expanding the other symmetrized moments with \([a_{s,x},a_{s,y}^\dagger]=\delta_{xy}\), \(\mathsf B_s=-\mathsf G_s\) and reality gives the mixed block zero and the \(Y\) block \(I+4\mathsf G_s\). In a real eigenmode of \(\mathsf G_s\) of eigenvalue \(n\), the squeeze \(a\mapsto \cosh(r)a+\sinh(r)a^\dagger\) scales \(X,Y\) by \(e^r,e^{-r}\). Its occupation is \((e^{2r}+e^{-2r}(1+4n)-2)/4\), minimized by the stated squeeze. The uncentered second-moment blocks are then diagonal in both quadratures. For any phase center \(s\) the resulting modes \(d_k\) have \(\langle d_i d_j\rangle=0\) and \(\langle d_i^\dagger d_j\rangle=\delta_{ij}g(n_i)\). When \(s=\mu\), the first moments vanish as well.

**⟨1⟩2. Global minimum including arbitrary Gaussian mixing and any discarded subset.** Write the \(\ell=N-m\) discarded-coordinate annihilators of an arbitrary Gaussian frame as \(b_i=\sum_j(U_{ij}d_j+V_{ij}d_j^\dagger)+\beta_i\). Their canonical commutators imply \(UU^\dagger=I_\ell+VV^\dagger\). Thus the nonzero singular values of \(U\) are at least one, and \(U^\dagger U\ge P\) for the orthogonal projection \(P\) onto its row space. Expanding and using the moments just computed gives
\[
\sum_{i=1}^{\ell}\langle b_i^\dagger b_i\rangle
=\operatorname{tr}\bigl[\operatorname{diag}(g(n_j))U^\dagger U\bigr]
 +\operatorname{tr}\bigl[\operatorname{diag}(1+g(n_j))V^\dagger V\bigr]+\|\beta\|^2
\ge \sum_{j>m} g(n_j).
\]
Indeed \(0\le P_{jj}\le1\) with sum \(\ell\), so the least weighted sum fills the \(\ell\) smallest weights. Equality is achieved by the corresponding \(\ell\) rows of the identity and \(V=\beta=0\) in the optimal frame. With \(\beta=0\), the same proof at any fixed phase center uses only its uncentered second moments, so no additional displacement is required for the fixed-phase optimization. This proof optimizes the sum of occupations. Optimization of the actual vacuum probability is a separate problem. Setting \(V=0\) and dropping the squeezes gives the analogous eigenvalue-tail minimum for real rotations at any fixed displacement.

**⟨1⟩3. Vacuum and degree cutoffs.** In any such number basis the projections on mode vacua and on per-mode degrees commute. For a state of finite occupation, the indicator of at least one quantum in modes \(k>m\) is bounded pointwise on the occupation lattice by \(\sum_{k>m}\mathsf N_k\). Thus the squared norm lost on their joint vacuum projection is at most \(\sum_{k>m}\langle\mathsf N_k\rangle\). Keeping unrestricted levels in all other modes costs no additional error. If the kept modes are restricted to total degree \(\le L\), add \(\sum_{k\le m}\langle\mathsf N_k\rangle/(L+1)\). If each kept mode is restricted to degrees \(0,\ldots,D_k-1\), add \(\sum_{k\le m}\langle\mathsf N_k\rangle/D_k\). These inequalities apply to the actual coherent superposition, without a Poisson or independence approximation. They give a vector-error bound only after taking a square root.

On the plane at a fixed time, the trace-class matrix of §3.1 has a real orthonormal eigenbasis and the displacement uses an \(\ell^2\) phase vector. The countable coordinate rotation is defined as in §3.3 step 1. In that basis the squeeze parameters satisfy \(0\le r_k=\log(1+4n_k)/4\le n_k\), so \(\sum r_k^2<\infty\). One oscillator's undisplaced vacuum overlap under a squeeze is \((\cosh r_k)^{-1/2}\), obtained by integrating the product of the original and dilated normalized flat Gaussian wavefunctions. Since \(1-(\cosh r)^{-1/2}\le (\log\cosh r)/2\le r^2/4\), the finite products of squeezes are Cauchy on vectors with finite Hermite support. Indeed those vectors are vacuum beyond their support, and the squared difference of the two tail squeeze vectors is twice one minus the product of their overlapping vacuum factors. Density and unitarity give a strong limit, and the same argument for inverse squeezes gives its inverse. The product-vacuum bound then follows by increasing finite subsets of the frozen modes and taking the limit of their commuting projections.

The optimality proof extends to field Gaussian frames on the plane with bounded Bogoliubov coefficients and a bounded inverse canonical transformation, keeping any finite \(m\). Indeed the full complex-linear coefficient \(U\) satisfies \(UU^\dagger\ge I,\ U^\dagger U\ge I\) by the forward and inverse canonical relations. Thus \(U\) is invertible. If \(P_{\rm disc}\) is the projection onto the discarded coordinate set, the rectangular operator \(U_{\rm disc}=P_{\rm disc}U\) has kernel of dimension \(m\), and \(U_{\rm disc}U_{\rm disc}^\dagger\ge I\) on the discarded coordinates. Therefore \(U_{\rm disc}^\dagger U_{\rm disc}\ge I-P_{\ker U_{\rm disc}}\). The nonnegative occupation sum bounds the trace against this projection by summing finite subsets and monotone convergence. The contribution of the rank-\(m\) kernel is at most \(\sum_{k\le m}g(n_k)\). The explicit squeeze frame realizes equality.

**⟨1⟩4. Precedent and scope.** `sp-frame` (b) supplies the derivative and diagonal drift correction, and its part (c) gives the one-mode formula by using the exact Gaussian position marginal. `tn-bases` (e)–(g) gives one-site projection inequalities, a weaker one-site squeezed bound, and the obstruction for unrestricted dwell superpositions. `mm-reached` (a)–(c), (e) treats the reached **pair** vector in the Hilbert–Schmidt fibre, including rank-one site projection. Its single-site reduced density operator is distinct from the present \(N\)-by-\(N\) matrix of annihilator moments. Here the off-diagonal identities, real spectral reduction and global Gaussian optimum are new calculations. None determines the full number law, reduced state spectrum, or tensor-network bond ranks.

The analogue of the occupation matrix for that pair vector is \(2\mathsf G-2\sigma^2\operatorname{Cov}_v(k)\), with \(k_x=\langle\delta_o,K_x\delta_o\rangle\) the sample scalar dwell. To see the subtraction, project \(\partial_{v_x}\Psi\) perpendicular to the normalized fibre vector \(\Psi(v)\). Its parallel contribution is \(-i\sigma k_x(v)\Psi(v)\), which cancels when differentiating \(|\Psi(v)\rangle\langle\Psi(v)|\). The derivative then has two orthogonal rank-one terms, and the Hilbert–Schmidt cross inner product between the \(x\) and \(y\) derivatives is twice the real inner product of the perpendicular derivatives. Averaging this inner product and applying (1) gives the formula. Thus the pair construction removes fluctuations of the phase accumulated at each sample. Mean displacement of the amplitude removes only the product of the mean dwells.

### 3.3 Fixed frames and the residual

**Statement.** For a real orthogonal \(O\), the coordinates \(u=Ov\) define the same dilation. An exact polynomial residual bound in this basis has the same Hilbert-space proof as `ft-certificate`, with a different finite graph and new rounding allowances.

**⟨1⟩1. Conjugacy and one-step graph.** Substitution by \(O^\top u\) is unitary by invariance of the standard Gaussian law. The particle and its projections are unaffected. The source remains particle launch times field vacuum. There is a common dense set of finite Hermite combinations in the domain of the rotated multiplication and hopping, for which
\[
H=-JA+\sigma\sum_x n_x\sum_k O_{kx}(a_k+a_k^\dagger).
\]
Each degree-one edge has coefficient \(\sigma O_{kx}\sqrt{j}\), where \(j\) is its upper occupation. The full operator is self-adjoint by unitary conjugacy as in `ft-certificate` (a). Each source particle/field key has at most \(4+2N\) neighbours on a finite patch, instead of six. On the plane a general orthogonal operator on real \(\ell^2\) defines each new coordinate by the \(L^2\) series of its row against the original Gaussians. The Gaussian linear map from \(\ell^2\) to \(L^2\) is an isometry, so the new coordinates have the same finite-dimensional joint Gaussian laws and the inverse row series recovers every original coordinate in \(L^2\). Choosing countably many versions gives inverse coordinate changes almost everywhere. A block rotation with finite support gives a finite one-step graph. General infinite rotations can have an infinite exterior even for one source key.

**⟨1⟩2. Residual inequality and arithmetic.** For a continuous piecewise polynomial trial \(p_*(u)\) of finite support in the domain, let \(\mathcal A=-iH\) and \(\mathcal R=\mathcal A p_*-p_*'\). Integrating the derivative of \(U_{u-s}p_*(s)\) on each cell and summing yields
\[
\|\Psi(u)-p_*(u)\|\le\|\Psi(0)-p_*(0)\|+\int_0^u\|\mathcal R(s)\|\,ds .
\]
This is the identity-metric argument in `ft-certificate` (b). The exact exterior on each cell is found by enumerating the one-step graph from the trial. A quantitative rounding option is to enclose each entry, on the full rectangular active-to-active-plus-exterior block, within \(\delta\) of its stored value. The resulting block has operator error at most \(\delta\sqrt{d_cd_r}\) when \(d_c,d_r\) bound the column and row counts. To see this, apply Cauchy–Schwarz with the entry magnitudes in each row and bound the column sums. The shell metric and backward arguments of `ft-certificate` (b)–(e) use the fact that diagonal disorder commutes with particle-shell weights, and those weights commute with every field-only transformation. Their exact Hilbert-space inequalities therefore persist. The old \(2/\mathsf C\) rounding term and integer range checks relied on the site graph and are not rotated constants.

**⟨1⟩3. Symmetry of a list is a separate choice.** On centered squares both Gram matrices commute with geometric \(D_4\), by relabeling the Gaussian law and using a symmetric launch. If a geometric action is represented as signed permutations in the chosen field axes, the Hermite action sends each key to another key with a sign (a sign flip contributes \((-1)^j\) at level \(j\)). A list invariant under that action admits an orbit implementation with the corresponding signs and orbit sizes. For \(D_4\), let \(r\) be the quarter-turn and \(s\) an axis reflection. On \(r^2=I\), the relation \(srs=r^{-1}\) makes \(r\), \(s\), and the chosen occupation matrix commuting real symmetric operators. They admit a simultaneous real eigenbasis. On \(r^2=-I\) one has \(sr=-rs\), so \(r\) maps the \(+1\) space of \(s\) isometrically onto its \(-1\) space. Diagonalize the occupation matrix on the \(+1\) space of \(s\) and pair each unit eigenvector with its \(r\)-image of the same eigenvalue. This gives signed permutation matrices of \(r,s\) in each two-dimensional pair. A general eigenbasis chosen independently inside near- or exactly degenerate eigenspaces need not implement such a signed permutation. REPORT38 used two coordinate reflections, not the full \(D_4\) orbit quotient. Even an equivariant rotation need not preserve its numbered site list. A complete total-degree cutoff on all modes is invariant under passive rotation, since the total number \(\sum_k a_k^\dagger a_k\) is invariant. Thus a change in passive truncation error requires an anisotropic list.

### 3.4 Moving frames

**Statement.** For a differentiable field Gaussian frame \(\mathcal W(t)\) and \(\chi(t)=\mathcal W(t)^*\Psi(t)\), the Hamiltonian is \(\mathcal W^*H\mathcal W-i\mathcal W^*\dot{\mathcal W}\). The second term is at most quadratic for the displacement, rotation and squeezing at issue. A smooth optimal-total-occupation frame is available on each finite patch.

**⟨1⟩1. Formula and explicit realization.** Pass from Gaussian \(L^2\) to Lebesgue \(L^2\) by multiplying each wavefunction by the square root of the Gaussian density, so \(q=v,\ p=-2i\nabla\). Let \(D(c)f(v)=e^{-ic^\top v}f(v)\), \(L_B f(v)=|\det B|^{1/2}f(Bv)\), and \(\mathcal W=D(c)L_B\), with \(c=\sigma\mu\) and an invertible real matrix \(B=B(t)\). Then
\[
\mathcal Wq\mathcal W^*=Bq,\quad
\mathcal Wp\mathcal W^*=B^{-\top}(p+2c),\qquad
-i\mathcal W^*\dot{\mathcal W}
=-(B^{-\top}\dot c)^\top q+\tfrac14\bigl(p^\top Kq+(Kq)^\top p\bigr),
\quad K=\dot B B^{-1}.                                             \tag{2}
\]
Here \(p^\top Kq=\sum_jp_j(Kq)_j\) and \((Kq)^\top p=\sum_j(Kq)_jp_j\). Differentiating \(\chi=\mathcal W^*\Psi\) gives the assertion. For (2), \(L_B^*\dot L_B=(\operatorname{tr}K)/2+(Kq)\cdot\nabla\). Also \(D^*\dot D=-i\dot c^\top q\). These identities hold on Schwartz functions. On a finite patch the original flat wave has spatial-coordinate derivatives of all finite orders bounded by the Duhamel expansion times the Gaussian envelope and its derivatives, so differentiation along the stated frame is valid on the evolved wave. The first term of the transformed Hamiltonian is \(-JA+\sigma\sum_x n_x(B^{-1}q)_x\). In the number basis the connection may create or annihilate up to two quanta and can connect all mode pairs. For polynomial trials in a moving basis the exact residual includes this connection and the time-varying potential coefficients, and its integration requires corresponding time-cell bounds. Unitarity between times is inherited from \(\mathcal W(t)^*U_{t-s}\mathcal W(s)\).

**⟨1⟩2. Smooth choice.** Take \(B=(I+4\mathsf G)^{1/4}\) in site coordinates. Its eigenvalues are the squeeze factors \(e^{r_k}\), and \(B\) commutes with \(\mathsf G\), so the covariances of the two transformed quadrature blocks both become \((I+4\mathsf G)^{1/2}\). Centering makes the first moments vanish. On a finite patch \(K_x\) is continuously differentiable in \(t\) with derivative bounded by one, so \(\mu\) and \(\mathsf G\) are continuously differentiable on bounded time intervals. The positive fourth root is differentiable on matrices with eigenvalues bounded below by one. For example, diagonalize the positive root \(B\) and differentiate \(B^4=I+4\mathsf G\): the linearization multiplies entry \(ij\) by \(b_i^3+b_i^2b_j+b_ib_j^2+b_j^3>0\). The real implicit function theorem supplies differentiability, including at coincident eigenvalues. The fixed-coordinate \(B\) realizes the optimal total occupation without choosing individual eigenvectors through crossings. Following a chosen leading subspace through gap closings is an additional condition.

### 3.5 Finite-volume obstruction to bounded discarded occupation

**Statement.** Let \(\Lambda\) be connected with \(N\ge2,\ J,\sigma>0\). Let \(D_\Lambda=\max_x\operatorname{dist}_\Lambda(o,x)\), \(b_\Lambda=\tfrac12\,38^{-D_\Lambda}\), and put
\[
p_\Lambda=\Pr[-33J\le\sigma v\le -32J]\Pr[0\le\sigma v\le J]^{N-1},\qquad
\gamma_\Lambda=\frac{p_\Lambda b_\Lambda^2}{16N}.
\]
For \(Jt\ge1/b_\Lambda\), \(\mathsf G\ge \gamma_\Lambda(\sigma t)^2(I-\mathbf1\mathbf1^\top/N)\). Hence, for any time-dependent Gaussian frame and any choice of \(m\le N-2\) unrestricted modes, the mean total occupation of the other modes is at least
\[
(N-m-1)g\bigl(\gamma_\Lambda(\sigma t)^2\bigr)
\ \ge\ (N-m-1)\bigl(\sqrt{\gamma_\Lambda}\,\sigma t-\tfrac12\bigr).   \tag{3}
\]
The exact uniform vacuum permits freezing one mode with zero loss.

**⟨1⟩1. A pinning event with a uniform ground overlap.** For a site \(k\) impose \(-33J\le\sigma v_k\le-32J\) and all other on-site energies in \([0,J]\). This has probability \(p_\Lambda\), independently of \(k\). The least eigenvalue \(E_0\) lies in \([-37J,-32J]\) by \(\|A\|\le4\) and the trial \(\delta_k\). The compression off \(k\) is bounded below by \(-4J\). The variational principle gives a gap of at least \(28J\) to the next eigenvalue. The normalized ground vector \(\varphi\) can be taken strictly positive. Taking coordinatewise absolute values decreases the hopping energy, and the eigenvector equation propagates any zero of a nonnegative ground vector to all its neighbours. This would contradict connectivity and normalization. The compressed eigenvector equation yields \(\|\varphi_{\Lambda\setminus\{k\}}\|\le\tfrac1{14}\varphi_k\), since the coupling column has norm at most \(2J\). In particular \(\varphi_k>1/2\) and \(1-\varphi_k^2\le1/196\). Along a shortest path from \(k\) to \(o\), the ground-vector equation gives \(\varphi_j\ge\varphi_{j'}/38\) for each step \(j'\to j\), since the denominator \(\sigma v_j-E_0\le38J\). Thus \(\varphi_o\ge b_\Lambda\).

**⟨1⟩2. A separated matrix element for every nonconstant direction.** Take real \(f\perp\mathbf1\), \(\|f\|_2=1\), and \(R_f=\max f_x-\min f_x\ge1/\sqrt N\). Subtract the midpoint of the two extrema from \(f\), and call the resulting diagonal operator \(F_f\). This leaves the centered dwell unchanged. Write \(T_f=t^{-1}\int_0^t U_s^*F_fU_s\,ds\) and \(a_f=\mathbb E\langle\delta_o,T_f\delta_o\rangle\). One of the extreme sites \(k\) satisfies \(|(F_f)_{kk}-a_f|\ge R_f/2\). On its pinning event, \(|\langle\varphi,F_f\varphi\rangle-(F_f)_{kk}|\le R_f/196\), by the mass bound of step 1. Writing the overlap of \((T_f-a_f)\delta_o\) with \(\varphi\) in the spectral basis, the diagonal term has magnitude at least \(b_\Lambda R_f(1/2-1/196)\). The off-diagonal coefficient for energy \(E\ne E_0\) is \(t^{-1}\int_0^t e^{is(E_0-E)}\,ds\) of magnitude at most \(2/(28Jt)\). Cauchy–Schwarz bounds the full off-diagonal contribution by \(2\|F_f\|/(28Jt)=R_f/(28Jt)\). If \(Jt\ge1/b_\Lambda\), the difference is at least \(b_\Lambda R_f/4\). By (1), \(f^\top\mathsf Gf\) divided by \((\sigma t)^2\) is the expected squared norm of \((T_f-a_f)\delta_o\). The event alone yields the asserted bound. Reality of \(\mathsf G\) extends the quadratic-form bound to complex vectors.

**⟨1⟩3. Implication and volume scope.** Apply §3.2 step 2 to the \(N-1\) nonuniform eigenvalues and the exact uniform zero, and use \(g(u)\ge\sqrt u-1/2\). The bounds are volume dependent and do not resolve asymptotic occupation or vacuum-projection loss on the plane. On each finite patch, moving the frame cannot keep the residual mean occupation bounded when the requested number of frozen modes is at least two. Large occupation alone does not force large discarded weight, since rare high-level events can carry it.

**⟨1⟩4. Finite-patch limiting coefficient.** For each field, use the spectral projections \(P_E\) of its finite Hamiltonian, with degeneracies included in the projection. Every matrix element connecting different energies in \(K_x(t)/t\) tends to zero by the integral of its exponential phase, and the same-energy block equals \(P_E n_x P_E\). Hence \(K_x(t)/t\to \sum_E P_E n_xP_E\) in the sample's operator norm. All normalized dwell norms are bounded by one, so dominated convergence in (1) gives a limiting normalized centered Gram matrix \(\mathsf G_\infty=\lim_{t\to\infty}\mathsf G(t)/(\sigma t)^2\). It is obtained by replacing \(K_x(t)/t\) by this block diagonal matrix and centering as in (1). Eigenvalues converge by the finite-dimensional variational principle and norm convergence of the Gram matrix. If \(\eta_k\) are the descending eigenvalues of \(\mathsf G_\infty\), the optimal discarded occupation divided by \(\sigma t\) converges to \(\sum_{k>m}\sqrt{\eta_k}\). By the explicit lower bound exactly one \(\eta_k\) vanishes. No rate of convergence to this coefficient is used.

**⟨1⟩5. Plane reduction through finite compressions.** For any finite set of sites the corresponding normalized Gram block on the plane converges by the same block-diagonal prescription, with \(P_E\) the projections onto the point spectrum. To prove this, use conjugation \(F\mapsto U_s^*FU_s\) on the Hilbert space of Hilbert–Schmidt operators. It is a strongly continuous unitary group, first on finite-rank operators by strong continuity of \(U_s\), and then by density. The spectral theorem projects its Cesàro average in norm to the space fixed by the group, since \(t^{-1}\int_0^t e^{is\lambda}ds\) is bounded by one and tends to zero at each \(\lambda\ne0\). A self-adjoint fixed Hilbert–Schmidt operator is compact. Its finite-dimensional nonzero eigenspaces are invariant under \(U_s\), so each has a basis of joint eigenvectors of the commuting unitaries, which belong to point spectral subspaces of \(H\). Thus a self-adjoint fixed operator has support in the point subspace, where it is block diagonal in energy. Applying this to the real and imaginary operator parts covers arbitrary fixed Hilbert–Schmidt operators. Orthogonality in Hilbert–Schmidt norm now identifies the projection with \(\sum_E P_EFP_E\). Apply this to each rank-one \(n_x\) and then use dominated convergence as in step 4. In particular, if some limiting finite block has \(m+1\) eigenvalues at least \(\eta>0\), then for sufficiently large \(t\), the \((m+1)\)-st full centered occupation is at least \(\eta(\sigma t)^2/2\) by finite compression and the variational principle. The optimal discarded Gaussian occupation grows at least as \(g(\eta(\sigma t)^2/2)\). Positivity at this threshold on the infinite-plane benchmark is open here, as is a time threshold for that conditional statement.

### 3.6 Deterministic check for finite patches at short time

**Statement.** Let \(D'(t)\) be the Hilbert–Schmidt array of derivatives with columns \(\partial_{v_x}\Psi/(\sigma t)\), \(t>0\). Extend an open square \(B_r\) by zero in both indices when comparing its derivative array \(D'_r(t)\) to the plane. With \(a>0,\ c_a=2J\sinh a\), define \(L_r(t,a)=2\sqrt2\,J e^{-ar}(e^{c_at}-1)/c_a\). Samplewise,
\[
\|\Psi-\Psi_r\|\le L_r(t,a),\qquad
\|D'-D'_r\|_{\rm HS}\le L_r(t,a).
\]
Consequently the raw occupation matrices divided by \((\sigma t)^2\) differ in trace norm by at most \(2L_r(t,a)\). For the centered Gram matrices the bound is \(6L_r(t,a)\).

**⟨1⟩1. Weighted forcing bound.** For the wave on the square, multiply by \(W=e^{\pm ax_i}\), one signed coordinate at a time. The norm differential inequality for \(WU_tW^{-1}\) follows from the imaginary part of \(WHW^{-1}\), which is the signed shift difference times \(J\sinh a\) in that coordinate. The absolute operator norm is at most \(c_a\), so \(\|WU_s\delta_o\|\le e^{c_as}\). For the array \(Z=(\partial_{v_y}\Psi/\sigma)_y\), Duhamel in the patch has source \(-i(n_y\Psi)_y\). Summing \(\sum_y\|W n_y\Psi\|^2\) gives \(\|W\Psi\|^2\). Thus \(\|W Z(s)\|_{\rm HS}\le s e^{c_as}\). Summing the four squared side bounds at \(\pm x_i=r\) and taking square roots gives boundary norms at most \(2e^{-ar+c_as}\) and \(2s e^{-ar+c_as}\), respectively. The cut hopping block from the square to the exterior has norm \(\le\sqrt2 J\), since each outer endpoint has one interior neighbour and each inner endpoint has at most two outer neighbours.

**⟨1⟩2. Duhamel and trace norms.** Treat the patch trial extended by zero as a wave on the plane. The full evolution is norm preserving and the cut forcing gives the first stated bound. For the unnormalized derivative array, the analogous forcing is the cut applied to \(Z_r\), plus the source from \(\Psi-\Psi_r\). Integrating \(2\sqrt2J\int_0^t s e^{-ar+c_as}ds+\int_0^t L_r(s,a)ds\) gives \(t L_r(t,a)\), by changing the order in the second integral. Each derivative array normalized by \(\sigma t\) has Hilbert–Schmidt norm at most one by the same source bound without weights. Factor the Gram difference into two products, bound each product in trace norm by the product of Hilbert–Schmidt norms, and average. Finally \(\mu/t\) is the time mean of expected populations and has Euclidean norm at most one. For two unit waves the ℓ¹ population difference is at most twice their norm difference by Cauchy–Schwarz, so the difference of the mean dwell vectors divided by \(t\) has norm at most \(2L_r(t,a)\). The rank-one correction in (1) costs at most \(4L_r(t,a)\). At larger times these deterministic estimates are used only when their right sides are small. Volume comparison of sampled data is separate.

## 4. Benchmark experiment and checks

### 4.1 Sample construction and uncertainties

The benchmark uses \(J=1,\ \sigma=2.309\), an open \(25\times25\) square and the central launch. The same 2,000 independent Gaussian fields enter each of the nine times. Batches of 100 have deterministic independent seed sequences \((501234,\ \text{batch},\ \text{within-batch index})\). Fields are made on a common \(41\times41\) grid, then centrally cropped to couple nested squares. The validation run \(33\times33\) uses the first 50 fields in each of batches 0–3. A third volume, \(41\times41\), uses the first 20 fields in each of batches 0 and 1 at \(Jt=64\). Each covariance estimate exploits field sign reversal by taking its real part and averages over the eight \(D_4\) permutations. Neither symmetrization is counted as extra independent fields.

For a real orthogonal eigenvector matrix \(V_{xa}\) of the sample Hamiltonian with energies \(E_a\), let \(d_a=V_{oa}\). The derivative array, divided by \(-i\sigma t\) and after applying the inverse final particle propagator and the transpose eigenbasis matrix to its particle index, is stored as the \(ax\) array
\[
W_{ax}=V_{xa}\sum_b V_{xb}d_b\,e^{i(t/2)(E_a-E_b)}\operatorname{sinc}\bigl((t/2)(E_a-E_b)\bigr).
\]
This follows by integrating the scalar phase in \(K_x\) from \(0\) to \(t\), with \(\operatorname{sinc}(0)=1\). The sample entries for the scaled Gram and mean are \(\operatorname{Re}(W^*W)\) and \(\operatorname{Re}(d^\top W)\). We first average these entries, then center by their global mean outer product, then diagonalize. Thus each spectrum is a spectrum of the disorder-averaged moment estimate. Small negative eigenvalues introduced by roundoff are set to zero. The centered plug-in estimate uses the sample mean and has the usual \(O(1/n)\) downward centering bias. In the complete symmetrized matrix, the symmetry decomposes both Gram matrices, and the rank-one subtraction affects only the invariant sector. The squeezed-without-centering column uses the fixed zero-displacement optimum from §3.2. All diagonalisations and Gram calculations are floating point.

Reported parenthesized trace errors and eigenvalue, cumulative-fraction, and hierarchy standard errors are from a delete-one-batch jackknife. For the main run this uses 20 batches of 100, with \(s_{\rm JK}^2=(B-1)\sum_i(\theta_{(-i)}-\overline\theta_{(-)})^2/B\). Count crossings on the discrete rank grid can have zero jackknife spread. The CSV also records the fraction error at the chosen ranks and the errors at every other rank, which show when a rank is close to a threshold. Field-level paired differences on nested squares use the standard deviation of the paired differences divided by the square root of the number of fields. These errors describe sampling at a specified volume and do not include boundary effects, discretization of rank, or numerical roundoff.

The implementation check \(\sum_y\operatorname{Re}(W^*W)_{xy}=\operatorname{Re}(d^\top W)_x\) follows from \(\sum_x K_x=tI\). The maximum row defect is in the edge CSV. The decoupled closed-form check is \(J=0\): \(K_o=t n_o\) and \(K_x=t n_x\) elsewhere, \(\mathsf G_0=(\sigma t)^2e_oe_o^\top\), \(\mathsf B_0=-\mathsf G_0\) and \(\mathsf G=0\). The displaced state is precisely the product vacuum. This checks both the sign and the scale of the covariance identities. A central finite-difference check on a random open \(3\times3\) field gives a maximum Gram-entry defect of \(2.41\times10^{-10}\) and mean-entry defect of \(1.23\times10^{-10}\), and all three sets of fixed basis directions have orthogonality defects below \(7\times10^{-15}\). These floating-point checks are in [checks.log](scratch50/checks.log).

### 4.2 Spectra and patch adequacy

Each entry gives **trace ± one standard error · ranks at 90% / 99% / 99.9%**.

| \(Jt\) | Raw | Centered | Squeezed, no centering | Centered and squeezed |
| --- | --- | --- | --- | --- |
| 1 | 3.613 ± 0.004 · 8/20/36 | 2.055 ± 0.004 · 9/22/38 | 2.367 ± 0.002 · 9/21/37 | 1.670 ± 0.003 · 10/24/40 |
| 2 | 9.936 ± 0.022 · 19/48/84 | 7.038 ± 0.014 · 21/54/90 | 6.274 ± 0.009 · 23/57/93 | 5.275 ± 0.012 · 24/59/95 |
| 4 | 27.180 ± 0.114 · 36/107/188 | 20.811 ± 0.062 · 42/115/196 | 15.460 ± 0.026 · 51/127/207 | 13.937 ± 0.030 · 54/129/210 |
| 4.7 | 34.567 ± 0.161 · 41/126/223 | 26.822 ± 0.086 · 48/135/233 | 19.050 ± 0.031 · 60/149/248 | 17.361 ± 0.035 · 62/152/251 |
| 6 | 49.995 ± 0.283 · 49/156/285 | 39.460 ± 0.160 · 58/168/298 | 26.107 ± 0.042 · 75/191/322 | 24.124 ± 0.047 · 77/194/326 |
| 8 | 77.867 ± 0.524 · 60/199/372 | 62.459 ± 0.319 · 70/213/390 | 37.778 ± 0.061 · 96/250/430 | 35.369 ± 0.065 · 99/254/434 |
| 16 | 234.982 ± 2.291 · 91/335/538 | 194.574 ± 1.521 · 106/357/545 | 92.023 ± 0.156 · 173/440/576 | 88.112 ± 0.166 · 177/443/576 |
| 32 | 753.507 ± 9.877 · 131/457/593 | 638.254 ± 6.980 · 151/473/596 | 224.673 ± 0.401 · 296/548/614 | 218.095 ± 0.418 · 300/549/613 |
| 64 | 2557.618 ± 42.252 · 172/518/611 | 2204.187 ± 31.406 · 198/529/612 | 537.649 ± 1.072 · 410/592/622 | 526.078 ± 1.098 · 412/591/621 |

The deterministic normalized derivative-array error from §3.6 at radius 12 is below \(4.4\times10^{-9}\) at \(Jt=1\) and \(2.7\times10^{-5}\) at \(Jt=2\) (choose \(a=\log12,\log6\) respectively). The same estimate is too coarse for most later times.

The paired change below is for the raw trace on the same 200 fields and is divided by their 25-square mean. The last two columns use all available fields at the given volume, so their difference includes a sampling difference. The boundary column concerns the outermost shell on the 25-square, from its 2,000 endpoint waves.

| \(Jt\) | Endpoint probability on boundary | Raw trace change, 33 vs 25 | Squeezed ranks, 25-square | Squeezed ranks, 33-square |
| --- | --- | --- | --- | --- |
| 4 | 0.0% | -0.000001% ± 0.000000% | 54/129/210 | 52/127/209 |
| 4.7 | 0.0% | -0.000010% ± 0.000000% | 62/152/251 | 60/149/249 |
| 6 | 0.1% | -0.000211% ± 0.000009% | 77/194/326 | 75/190/321 |
| 8 | 0.3% | -0.002881% ± 0.000146% | 99/254/434 | 95/247/427 |
| 16 | 1.5% | -0.087393% ± 0.004749% | 177/443/576 | 170/454/788 |
| 32 | 3.5% | -0.483400% ± 0.027694% | 300/549/613 | 297/756/995 |
| 64 | 5.0% | -1.178492% ± 0.098696% | 412/591/621 | 505/942/1065 |

At \(Jt=8\) the relative shift in raw trace is -0.003% in the paired comparison. These checks test the dominant spectrum and trace through the benchmark window. They do not establish convergence of tiny eigenvalues or of counts for an absolute tail of \(10^{-6}\).

At \(Jt=64\), reaching 99.9% after squeezing requires 621 of the 625 coordinates on the 25-square and 1065 of the 1,089 coordinates on the 33-square. In the 40-field third-volume check at the same time, changing from the 33-square to the 41-square shifts the normalized raw trace by -0.000444 ± 0.000083, and the 41-square boundary wave probability is still 0.9%. The 41-square exploratory 40-field estimate uses 1,562 of 1,681 coordinates at 99.9% in its optimally squeezed frame. The main patch is inadequate for a plane estimate of the late tail. The nine 2,000-field rows are finite-patch results. A volume-stable 2,000-field estimate of the high-time tail remains open. The larger-square comparison tests the broad spectrum and shows where the requested lattice adequacy fails. The standard errors describe Monte Carlo variation at fixed patch size. Volume effects are measured by the paired comparisons. [Third-volume data](scratch50/late_volume.csv)

A conservative sufficient volume for the trace error can be computed without samples. Taking \(r=180,\ a=1\) in §3.6 at the benchmark gives a centered Gram trace-norm error bounded by \(6(\sigma t)^2L_{180}(t,1)<3\times10^{-8}\) for \(0<Jt\le64\), since the right side is increasing in \(t\). This is a sufficient radius, and the 361-square implied by it would use about 136 GB for one dense real matrix in the sampled diagonalization method. The paired comparisons are the volume checks for the much smaller patches used in this report. [Third-volume ranks](scratch50/late_ranks.csv)

### 4.3 Leading modes and fixed hierarchies

The shell directions are normalized indicator vectors of the successive \(\ell^\infty\) shells, beginning with the origin. The shell harmonic basis applies a real Fourier basis around each successive square perimeter, in increasing shell radius and harmonic order, with sine and cosine directions at paired frequencies. Its complete-shell prefixes span the same modes as a spatial site cutoff. The square Haar basis starts with the normalized constant. It then splits each non-singleton rectangle at its midpoint along its nontrivial axes, with breadth-first traversal. For each parent, orthogonalize the normalized child indicators against the parent constant, followed by lexicographically ordered coordinate vectors in the child span. A dyadic division of an odd side uses the larger child first. Capture is \(\operatorname{tr}(P\mathsf G_s)/\operatorname{tr}\mathsf G_s\) for the corresponding orthogonal projection \(P\). The optimum at matched rank is the cumulative eigenvalue fraction, from the same matrix. The radial overlap of each mode is the squared projection norm onto the shell directions. A \(D_4\)-invariant mode need not be constant around an entire shell. Signs of modes are arbitrary and a displayed doublet's axes can rotate within its eigenspace.

| \(Jt\) | Raw shells (13) | Centered shells (13) | Centered Haar (13) | Centered harmonics (13) | Centered optimum (13) | Centered Haar (64) | Centered harmonics (64) | Centered optimum (64) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4.7 | 42.3% | 25.9% | 3.5% | 61.1% | 63.7% | 14.6% | 93.1% | 93.8% |
| 8 | 41.3% | 27.1% | 4.0% | 55.9% | 58.4% | 16.3% | 87.8% | 88.8% |
| 64 | 43.2% | 34.3% | 5.7% | 52.8% | 54.4% | 19.5% | 74.0% | 76.2% |

The first centered mode at \(Jt=4.7\) has 98.5% of its squared coefficient at the launch, 99.8% in the shell span, and RMS radius 0.32 sites. The next mode has 0.0% in the shell span. Figure maps show signed angular structure and a near-launch component. At \(Jt=4.7\), the raw spectral maximum carries 35.6% of trace. The optimized maximum carries 11.2% there and 9.2% at \(Jt=8\). Squeezing lowers total occupation and increases the fractionally defined mode counts at these times because \(g\) compresses large eigenvalues disproportionately. The spectrum has leading peaks and a broad populated tail. There is no small group carrying the required absolute accuracy under the moment rule.

Outputs in the scratch directory include [all ranked eigenvalues](scratch50/spectrum.csv), [trace ranks and standard errors](scratch50/summary.csv), [hierarchy fractions](scratch50/hierarchy.csv), [mode diagnostics](scratch50/shapes.csv), [mode coefficients](scratch50/mode_fields.csv), [paired volume statistics](scratch50/paired.csv), [larger-square summaries](scratch50/check_summary.csv), and [larger-square eigenvalues](scratch50/check_spectrum.csv). Figures are [spectra PNG](scratch50/spectrum.png) and [PDF](scratch50/spectrum.pdf), [hierarchies PNG](scratch50/hierarchy.png) and [PDF](scratch50/hierarchy.pdf), and [mode maps PNG](scratch50/modes.png) and [PDF](scratch50/modes.pdf).

## 5. Counting rules and direct residual experiment

### 5.1 Counting from the measured occupations

**ESTIMATES only.** Neither rule estimates the many-mode number law from data. They answer different conditional counting questions.

* **Moment rule.** Select the least \(m\) with the estimated \(\sum_{k>m}n_k\le\varepsilon/2\), using the appropriate frame's occupations. Set \(L=\lceil 2\sum_{k\le m} n_k/\varepsilon\rceil-1\) (use \(L=0\) if the sum vanishes). The count is \(\binom{L+m}{m}\) field multi-indices. If the eigenvalues were exact this would suffice at the one specified time by §3.2 step 3. Plugging in sampled eigenvalues gives only an estimate of that prescription. The count excludes particle positions, symmetry, closure and all time-cell residuals.
* **Independent geometric model.** To assess an anisotropic rather than a total-degree list, posit independent geometric occupations with probability \((1-q_k)q_k^j,\ q_k=n_k/(1+n_k)\). Keep multi-indices with integer score \(\sum_k w_k j_k\le b\), \(w_k=\lceil\log(1+1/n_k)/0.05\rceil\), freezing exact zero modes. Increase \(b\) to the first score with model mass at least \(1-\varepsilon\), computing the mass by convolution and counting indices by integer partition recursion. For each added coordinate the model recursion is \(p'_j=(1-q)p_j+q p'_{j-w}\), and the integer recurrence is \(C'_j=C_j+C'_{j-w}\), with negative scores zero. The count is \(\sum_{j\le b}C_j\). As a check the largest single model probability is \(\prod_k(1+n_k)^{-1}\), giving a model-only lower count \((1-\varepsilon)\prod_k(1+n_k)\). We have no identification of these independent mode laws with the state. The CSV also records a coarser rectangle heuristic with equal model tail budgets on active modes.

Counts are shown as \(\log_{10}\) of the number of field keys. The raw and squeezed geometric columns are the anisotropic model counts.

| \(Jt\) | Squared weight | Squeezed moment-rule modes | Squeezed moment count | Raw geometric count | Squeezed geometric count |
| --- | --- | --- | --- | --- | --- |
| 4.7 | 1e-04 | 513 | 1673.2 | 35.3 | 31.4 |
| 4.7 | 1e-06 | 599 | 3111.5 | 39.5 | 35.6 |
| 6 | 1e-04 | 590 | 1973.1 | 44.9 | 39.6 |
| 6 | 1e-06 | 623 | 3314.6 | 49.6 | 44.3 |
| 8 | 1e-04 | 620 | 2163.1 | 59.2 | 51.9 |
| 8 | 1e-06 | 624 | 3423.2 | 64.7 | 57.3 |

[Moment and rectangle estimates](scratch50/counts.csv) and [anisotropic model estimates](scratch50/weighted_counts.csv).

REPORT38's upper endpoints through \(Jt=4.7,6,8\) are \(0.009961368,\ 0.198652972,\ 0.559328336\) respectively, with lower endpoint zero in the reported uniform comparison. All three winning entries are the `wide` rows in its `scratch38/table.out`. The underlying prefix uses 13,681,815 active reflection orbits and 43,216,443 with exterior, propagated only through \(Jt=17/8\). The same number 13,681,815 counts *active plus exterior* for a different trial with 3,515,612 active orbits and stop \(Jt=2\). These identities follow from REPORT38 §3.1 and §5 and REVIEW38 §7. The collective counts above are full-time field lists without particle indices. The referee-checked orbit counts are prefix trajectory storage with particle indices and an anisotropic list. A quotient factor of at most four for the old reflection quotient cannot account for the difference between the list prescriptions. The model counts do not estimate the least number of orbits in a continuation method.

### 5.2 Complete-exterior residual at matched active size

**NUMERICS, deterministic floating point conditional on the trained basis.** Use an open \(3\times3\) patch at \(Jt=0.75\), with 2,000 separate Gaussian fields for learning the real rotation. To use the same vacuum initial vector in each basis, train on the *raw* occupation matrix and omit displacement and squeezing in this test. The field key selection has score \(\sum_k j_k\log(1+1/n_k)\). In the site basis \(n_k\) is the corresponding raw diagonal entry, and in the collective basis it is the eigenvalue. The queue retains the same number of lowest-score keys in each, and every particle site is kept at each active field key. Residuals include the whole exterior of this list **on the specified open patch**. Each trial consists of twelve cells of width \(1/16\) with degree-12 Taylor polynomials of the projected skew generator. The coefficients are evaluated in floating point. Each cell's exterior squared residual is a polynomial of degree at most 24, whose RMS is computed with 13-node Gauss–Legendre integration. In exact arithmetic this integrates the polynomial exactly. The interior residual contains just the last Taylor coefficient acted on by the projected generator and has exact monomial squared integral \(1/25\). Adding the cell lengths times the two RMS residuals would give a norm bound with rigorous arithmetic. Here all reported charges are floating-point results.

| Active joint keys | Site exterior RMS charge | Collective exterior RMS charge | Site exterior entries | Collective exterior entries |
| ---: | ---: | ---: | ---: | ---: |
| 288 | 0.740934 | 0.733823 | 241 | 2,169 |
| 1,152 | 0.519489 | 0.502689 | 895 | 8,055 |
| 4,608 | 0.267112 | 0.282783 | 3,318 | 29,898 |
| 9,216 | 0.227973 | 0.219135 | 6,344 | 57,069 |

The last two columns count exterior matrix nonzeros. The interior charge was below \(2.5\times10^{-13}\) throughout. At the control cutoff using all 55 field keys of total degree at most two, both charges equal \(1.1337178183\) (within \(10^{-14}\)). The count of exterior entries grows from 405 to 3,645. The identity of charges at this cutoff is predicted by §3.3 step 3 independently of the numerical comparison. At equal active size the weighted selection has inconsistent small changes in residual and an increase of roughly a factor of nine in exterior entries. The compared charge is a norm bound ingredient, and the measured norms are too large to certify a useful small escape interval. No trend with lattice size or certification horizon is inferred from this short-time check. [Residual data](scratch50/residual.csv) and [training Gram](scratch50/residual_training_gram.csv).

## 6. What failed and what is there instead

- **G1.** Reality must be proved before the occupation eigenvectors can be taken as real coordinate rotations. The bipartite, field-reversal symmetry proves it. The exact uniform vacuum is a centered statement. In the raw matrix the uniform coordinate generally mixes with other modes through mean products. Exact residual bounds survive rotation, but the sparse graph, the old arithmetic constants and the old active/closure lists do not.
- **G2.** Even good capture of a *fraction of the trace* does not establish a small absolute lost norm at \(10^{-4}\) or \(10^{-6}\). Occupations do not specify level probabilities. For example, the one-mode vectors \(|1\rangle\) and \(\sqrt{1-1/L}|0\rangle+\sqrt{1/L}|L\rangle\), \(L\ge3\), both have occupation one and zero first and anomalous moments, yet their vacuum losses are \(1\) and \(1/L\). This is an oscillator counterexample to a general inference from first and second moments, not a walk model. A covariance eigenbasis also needs an explicit equivariant basis/list choice to use simple signed orbits. The quoted REPORT38 count conflates two prefixes.
- **G3.** No near-Gaussian hypothesis is needed. The square-root transformation is exact from the Gaussian position marginal, the bipartite identity for the anomalous matrix, and the canonical commutation relations. Williamson normalization equalizes the quadrature variances. It does not erase their excess above one or determine higher moments. In the path representation each dwell history yields a coherent product, and signed interference can change every higher-moment observable. REPORT46's reached-state projection and predictive memory are different objects from the occupation spectrum.
- **G4.** Fixed shell means capture the near-launch singlet and miss prominent angular modes. The tested coarse-to-fine Haar ordering misses much of the near-launch occupation. The shell harmonics ordered from the launch capture nearly the optimal trace at matched ranks 13 and 64 at \(Jt=4.7\), evidence for a useful fixed spatial ordering. The absolute occupation left outside either prefix is still much greater than the target tolerances.
- **G5.** The moving basis contributes a linear phase term as well as a quadratic rotation/squeeze connection. A choice based on the instantaneous covariance minimizes the tail occupation exactly in the finite problem. That best tail grows at least linearly for \(N-m\ge2\) by (3). The finite-patch proof provides no plane-uniform lower bound.

## 7. Verdict, next test and reproduction

No collective Gaussian basis tested here extends the certified width-0.01 curve beyond \(Jt=4.700\). At \(4.7\)–\(8\) a few leading directions coexist with a broad occupation spectrum, squeezing reduces occupation yet leaves many occupied directions, and the complete-exterior test gives no substantial propagation improvement. As subjective planning estimates, I assign about a 15% chance of reaching \(4.75\) with a well-chosen block rotation and up to \(5\times10^7\) active-plus-exterior reflection keys in an otherwise comparable certificate. I assign below 5% to reaching \(6\) at \(10^8\) keys even with a revised continuation, and below 1% at \(8\) at that size. These sizes are test budgets and the odds are judgments, not extrapolated size requirements. The data give no reliable size prediction for a successful six or eight.

The direct test to distinguish graph cost from continuation cost is a finite block rotation at the **prefix** times, followed by one complete rounded residual replay in the site and collective frames with matched active-plus-exterior budgets. A block rotation with bounded support limits the graph densification and can be fixed in time for each replay. Improving the prefix alone cannot remove the specific shell-relaxation obstruction of REVIEW38 statement 3, which permits a doubled coordinate ceiling of at least 0.014545770 in the stated relaxation at six. A width-0.01 calculation at six using that architecture must change the stopping time or supply stronger continuation data. The position-weighted backward tests remain meaningful diagnostics for the revised method.

Reproduction from the project root uses [commands.sh](scratch50/commands.sh). The run sets BLAS and OpenMP threads to one per worker and uses at most four workers at niceness 10. The saved batch inputs contain seed-addressable field statistics, per-batch means and averaged lower-triangular Gram entries. `raw25/`, `raw33/`, and `raw41/` each contain per-time, per-batch arrays. Full disorder fields can be regenerated exactly from the recorded seeds and geometry. No rounded numerical output from this report is a certificate.
