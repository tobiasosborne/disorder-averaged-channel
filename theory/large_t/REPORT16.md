# The Gaussian chain at fixed disorder

## 1. Summary

1. **PROVED (A).** For every fixed \(h>0\), on the infinite chain, both the single-site and the right half-line plateaux have inverse spatial rate
   \[
        r=-\log b,\qquad b=2Mh\lambda_{\max}(\Gamma),\qquad
        \Gamma_{ij}=\frac{(h^2)^{i+j}K_{i-j}(h^2)}{\sqrt{(2i)!(2j)!}},\quad i,j\ge0. \tag{1}
   \]
   The absolute eigenfunction correlator has the same rate, strictly smaller than \(\inf_E\gamma_h(E)\) for the ordinary Lyapunov exponent (explicit separation in §9). The transfer computes an inverse first power of the radial stretch of the real two-component solution. For \(\ell\ge2\),
   \[
   |r-\ell+\log\ell+\log(4M)+(\log2-\gamma)/(2\ell)|\le 2/\ell^2 . \tag{2}
   \]
   The chain and the square-lattice bracket have the same leading base \(4Mh\ell\).
2. **PROVED (B, exponent).** At every fixed \(h>0\), uniformly for \(\log(JT)\le c'_h\sqrt{d/\log(d+1)}\) the ordinary fraction tends to zero; uniformly for \(\log(JT)\ge\log h+30K_h\sqrt{d\log(d+1)}\) it tends to one. The explicit constants and distance tests are in §§6.1–6.2. Thus for **every** fixed fraction \(0<f<1\), \(\log(JT_f(d))=d^{1/2+o(1)}\). This distinguishes the three proposed powers. The lower bound confines a real transfer trajectory using the positive imaginary part of the resolvent. The upper bound isolates a typical plateau-marked level.
3. **PROVED (reduction for B).** Equation (21) reduces the remaining ordinary-window profile problem to iterates of a positive integral operator on one complex Riccati variable. The required moving-width estimate is (22). Positivity and Laplace uniqueness suffice to pass to the ordinary window. **CONJECTURE** (50% subjective at fixed sufficiently small \(h\)). The limit on the scale \(s_h\sqrt d\), with \(s_h\) in §7, is the Brownian-bridge range CDF. Whether \(\log(JT_f)=\Theta_h(\sqrt d)\) and whether a limiting profile exists at fixed disorder both remain open.
4. **PROVED (C).** For \(h\le\exp[-\exp(10000)],\ 2\le d\le\ell^{1/1000},\ 0\le\tau=\log(JT)/\ell\le d\), the sum of the two absolute errors in (23) is at most \(\ell^{-1/20}\). The half-line plateau has the prefactor \(\sqrt{3\pi/8}/(\ell d^2)\) multiplying \((4Mh\ell)^d\) as \(d\to\infty\) in this window. Escape in either direction has twice that plateau. The window fraction tends to \(F(\sqrt3\,\xi/2)\).
5. **NUMERICS (sampled).** On 1,024-site open chains at \(\sigma/J=2.309,6,12\), the sampled half-plateau log times at distance 8 were 3.03, 3.85 and 5.98. Concentration of the sampled weight on very few disorder draws prevents an exponent determination (§9). Section 10 gives the obstruction on the square lattice.

These are report-level proofs submitted for review. The ledger statuses of earlier results are those in dag.md.

## 2. Notation

|Dictionary entry|Use here|
|---|---|
|Lattice and region|Replace the square lattice by the nearest-neighbour integer line and the half-plane by the sites \(x\ge d\).|
|Energies, times|\(E,v,\eta\) are in \(\sigma\)-units, \(S=\sigma T\), \(JT=hS\).|
|Plateau|\(\Pi_{n0}\) is the site plateau. \(Q_d(\infty)\) and \(f_d(T)\) have the dictionary definitions.|
|Transfer variables|\(x_i=u_i/u_{i-1}\), \(s_i=\sum_{j=1}^i\log\lvert x_j\rvert\), \(s_0=0\). Real eigenfunctions are used.|
|Additional operators|\(C,D,U,B,D_E\) act on \(L^2(\mathbb R,dx)\). \(D_E\) is a reflection, \(D=C^{1/2}\). The Bessel matrix is \(\Gamma\), as in g-path.|
|Rates|\(b\) is the exact chain base in (1). The dictionary base is \(4Mh\ell\).|

## 3. Uniform finite-chain transfer bound

**Statement.** For any finite interval containing \(0,n\), \(n\ge1\), let \(Y_n=\mathbb E\sum_j|u_j(0)u_j(n)|\). Then
\[
  Y_n\le [2M b^{-2}(4h+\sqrt{2rn})+2]b^n \le D_h e^{-rn/2},\qquad D_h=2+2M b^{-2}(4h+1). \tag{3}
\]
The bound at each energy, conditional on both exterior subintervals, is \(M b^{(n-2)_+}\).

⟨1⟩1. **Rank-one averaging cancels the normalization for the absolute correlator.** At fixed \(E\) remove \([0,n]\). On each remaining interval put \(w=h(\widetilde H_{\rm ext}-E)^{-1}\delta_{\rm near}\), \(a=h w({\rm near})\), with zero values for an empty interval. Use subscripts \(l,r\) for the two sides. With \(u_0=1\) the reconstructed onsite variables on the path are
\[
 E+a_l+hx_1,\quad E+h/x_i+hx_{i+1}\ (1\le i<n),\quad E+a_r+h/x_n .
\]
The exterior vectors are \(w_l,u_n w_r\). Integration of \(v_n\) against the energy of the mark costs \(1/|u_j(n)|^2\) for the normalized eigenvector, by rank-one spectral averaging (g-marked and b-inputs (b)). For the absolute correlator the remaining observable is \(1/|u_n|\). Changing the first \(n\) potentials to \(x_1,\ldots,x_n\) has triangular Jacobian \(h^n\) in ordinary Lebesgue coordinates. Thus the resulting integral is \(h^n\prod dx_i/|x_i|\) times the product of the displayed Gaussian densities. For squared marks multiply the integrand by
\[
     W=\frac{e^{s_n}}{\sum_{i=0}^n e^{2s_i}+\|w_l\|^2+e^{2s_n}\|w_r\|^2}. \tag{4}
\]
In particular \(W\) is the absolute product of the normalized endpoint amplitudes. Reconstruction solves the equation at the last site uniquely outside poles of the deleted resolvent. For fixed real \(E\) all excluded finite minors vanish on polynomial null sets. An eigenstate with a zero endpoint contributes zero.

⟨1⟩2. **Factorization at arbitrary energy.** Let \(C\) be convolution with \(h\rho(hx)\), \(D\) convolution with the centered Gaussian of variance \(1/(2h^2)\), \(Uf(x)=f(1/x)/|x|\), and \(D_E f(x)=f(-E/h-x)\). Inversion is a self-adjoint unitary by substitution. \(D\) commutes with every \(D_E\). Write \(B=DUD\), \(K_E=U D_E C\), and \(\alpha_j(x)=\rho(E+a_j+hx)\) for \(j=l,r\). Step 1 without \(W\) equals
\[
        h\langle\alpha_l,K_E^{\,n-1} U\alpha_r\rangle,\qquad
        \|\alpha_l\|^2=\|\alpha_r\|^2=M/(h\sqrt2). \tag{5}
\]
Indeed the kernel of \(K_E\) is \(h\rho(E+h/x+hy)/|x|\). For \(k\ge1\), \(K_E^k=U D_E D(BD_E)^{k-1}D\). All outside factors are contractions.

⟨1⟩3. **The single norm in (5) is attained at zero energy.** The self-adjoint \(B\) is compact. With \(P=1_{|x|\le1}\), \(U=PU+UP\) up to null sets. Both \(DP\) and \(PD\) are Hilbert–Schmidt because the Gaussian convolution kernel is square integrable. The integral kernel of \(B\) is positive almost everywhere, since it is an integral of a product of strictly positive Gaussians and \(1/|x|\). Its top eigenvalue \(\|B\|>0\) is simple and dominates in modulus. Indeed the quadratic form on \(|f|\) dominates the absolute form on \(f\); equality for a real top eigenvector requires constant sign, excludes the negative extreme, and precludes two orthogonal maximizing eigenvectors of constant sign. A nonnegative maximizer is strictly positive by the kernel formula. Compactness gives a gap. Moreover \(\|B\|<1\). For every nonzero \(f\), \(\|Df\|<\|f\|\) by the Gaussian Fourier multiplier, which is strictly below one away from one null point. Norm attainment gives the strict inequality.

In (5) with empty exteriors and \(E=0\), all boundary vectors are positive and even. \(D_0\) commutes with \(B\), whose positive normalized eigenvector is even by simplicity. The spectral theorem in (5) gives \(n\)-th root limit \(\|B\|\). Independently g-path, proof (d), step 4.1, computes this very integral **without** its endpoint weight, as \(M(2Mh)^n(\Gamma^n)_{00}\), by the nonnegative cosh expansion. Its root limit is (1). Hence \(b=\|B\|\), and step 2 proves the conditional bound.

⟨1⟩4. **Energy integration costs a polynomial.** Use \(|E|\le4h+\sqrt{2rn}\). On the complement Cauchy–Schwarz bounds the correlator by the geometric mean of the tail spectral masses of the endpoints, first within the sample, then in expectation. Each expected mass is bounded by \(2e^{-rn}\) by s-remainder (f), whose heat-kernel walk bound applies to induced intervals (degree at most four). This proves (3), using \(\sqrt{2x}e^{-x/2}\le1\). Translation and reflection preserve the proof.

⟨1⟩5. **Critical tilt interpretation.** Put \(e_\theta=(\sin\theta,\cos\theta)\) on the real projective circle of length \(\pi\), \(x=\tan\theta\). The isometry to \(L^2(d\theta)\) multiplies \(f(x)\) by \(\sqrt{1+x^2}\). The transform of \(K_E\) acts by
\[
  {\cal K}_E(t)f(\theta)=\mathbb E_v[L^{-1+t} f(A_v\cdot\theta)],\quad
  A_v=\begin{pmatrix}(v-E)/h&-1\\1&0\end{pmatrix},\quad L=\|A_v e_\theta\|, \tag{6}
\]
at \(t=0\). The new slope is \(y=(v-E)/h-1/x\), and \(L=|x|\sqrt{1+y^2}/\sqrt{1+x^2}\). This verifies (6) including its exponent. Each realization with exponent \(-1\) acts unitarily since the angular Jacobian is \(L^{-2}\). Formula (1) uses an averaged transfer eigenvalue at this exponent. The ordinary Lyapunov exponent averages a log stretch. No first absolute moment of a real diagonal resolvent at its pole is taken.

## 4. Infinite-volume plateau and its small-h expansion

**Statement.** Equations (1) and (2) hold on the full line.

⟨1⟩1. **Quantitative volume comparison at every disorder.** In a box \([-L,L]\), \(N=2L+1\), write \(P^{[L]}_*(O)\) for the expected plateau of any site projection \(O\). For \(S\ge1\) the absolute difference between its finite ordinary average and its plateau is bounded by
\[
 G(N,S)=\{2N+8(1+4h+\sqrt{2\log S})N^2+\sqrt N\}/\sqrt S .
\]
All energies have modulus at most \(4h+\sqrt{2\log S}\) except with probability \(2N/S\), by the union bound. On this interval cover adjacent gaps of size below \(g=S^{-1/2}\) by intervals of length \(2g\) at mesh \(g\), at most \(2(4h+\sqrt{2\log S})/g+3\) intervals. The two-level factorial count bound \((MN\,2g)^2\) from s-cesaro, referee's rank-one proof, gives the printed coefficient (use \(M^2<1/6\) and divide by two for a pair). On the good event the sum of absolute coefficients of the off-diagonal rows is at most \(\sqrt N\) by Hilbert–Schmidt Cauchy–Schwarz, and each sinc is bounded by \(1/(Sg)\). On the exception both populations belong to \([0,1]\).

Duhamel across the two boundary bonds compares finite and larger or infinite boxes with error in any population at most \(4hSD_he^{-rL/2}\), since the expected absolute amplitude at either boundary in the smaller box is at most (3). Use \(S_L=e^{rL/4}\) to compare the plateaux at \(L\) and \(2L\). The sum of the two \(G\)'s and the dynamic error is bounded by
\[
 C_h(1+L)^3 e^{-rL/8},\quad C_h=1000(1+4h+\sqrt r)(1+hD_h).
\]
Here \(4L+1\le5(1+L)\) and \(\sqrt{2\log S_L}=\sqrt{rL/2}\). Summing at successive doubled radii gives
\[
 |P^{[L]}_*(O)-P_*(O)|\le C'_h e^{-rL/16},\qquad C'_h=6C_h/(1-e^{-r/16})^4 . \tag{7}
\]
Indeed \((1+j)^3\le6{j+3\choose3}\), and distinct dyadic radii are distinct integers. To identify the limit, (3) bounds the instantaneous tail outside radius \(m\) by \(2D_h e^{-r(m+1)/2}/(1-e^{-r/2})\), also in infinite volume by fixed-time convergence from Duhamel. Thus ordinary averages on any set converge by truncation, using the scalar spectral theorem (Wiener's time-average identity) on each landing; their plateaux sum to one. Along the dyadic sequence, evaluation at \(S_L\), Duhamel and \(G\) identify the limit with this same infinite-volume plateau. Equation (7) is uniform in \(O\).

⟨1⟩2. **A lower comparison that retains the exterior intervals.** Take \(L\ge n\), \(N=2L+1\), and integrate (4) over \(|E|\le1/n\). At each such energy, with probability at least \(1/2\) both exteriors have resolvent norm \(\le100N\) and \(|a_l|,|a_r|\le A_0=32h^2\). The former failures together cost at most \(2M/100\) by spectral averaging at each exterior site and summing the expected eigenvalue counts in \([E-1/(100N),E+1/(100N)]\). For each boundary diagonal resolvent the probability of modulus above 32 is at most \(2M/32\) by conditioning on the other sites. Empty leads satisfy both restrictions.

Restrict \(|\log|x_i||\le H\), \(H>0\). Relative to the isolated zero-energy path density, the product of onsite Gaussians is bounded below by \(e^{-D_*}\), where
\[
 D_*=4he^H+1+2A_0(1+he^H)+A_0^2 .
\]
Indeed the common shift costs at most \((n+1)/(2n^2)+2nhe^H/n\) in the negative log (the sum of absolute unshifted arguments is at most \(2nhe^H\)); the two extra shifts cost at most the last two terms. The denominator in (4) increases over the bare one by a factor at most \(1+2(100Nh)^2\).

⟨1⟩3. **Bounded blocks recover the full base.** Set \(x_i=\pm e^{y_i}\). At zero energy the sign sum from g-path (b) yields the factor \(M(2Mh)^n\) times the product of \(e^{-h^2\cosh(2y_i)}dy_i\) and the edge factors \(\cosh(h^2e^{y_{i+1}-y_i})\). Let \(Z_{m,H}\) denote this last integral of site and edge factors on \([-H,H]^m\), without \(M(2Mh)^m\) or the endpoint weight. Put \(Z_{0,H}=1\). Write \(n=km+j,\ 0\le j<m\), and discard the interblock coshes, each at least one. The normalized blocks are independent. Their displacement sums are centered by \((y_1,\ldots,y_m)\mapsto(-y_m,\ldots,-y_1)\), and their moduli are at most \(mH\). Kolmogorov's maximal inequality for the \(k\) full block sums and the deterministic within-block bound imply \(\max_i|s_i|\le mH(2\sqrt{k}+1)\) with probability at least \(3/4\) (also for \(k=0\)). The bare endpoint weight there is at least \(e^{-3mH(2\sqrt k+1)}/(n+1)\). Hence the boxed site plateau is at least
\[
 {\cal L}_{n,L}(m,H)=
 \frac{3 M e^{-D_*-3mH(2\sqrt k+1)}}{4 n(n+1)[1+2(100Nh)^2]}\,(2Mh)^n Z_{m,H}^{\,k} Z_{j,H}. \tag{8}
\]
This keeps explicit every cost of embedding the marked segment.

⟨1⟩4. **Order of limits.** Take \(L=n^2\); the error (7) then has vanishing \(n\)-th root. For fixed \(m,H\) the lower root bound is \(2Mh Z_{m,H}^{1/m}\). Let \(H\uparrow\infty\) by positivity, then \(m\to\infty\) by g-path (d), \(Z_{m,\infty}=(\Gamma^m)_{00}\). For the opposite bound, \(\Pi_{n0}\le [2Mb^{-2}(4h+\sqrt{2rn})+2]b^n\) by (3), (7) and \(L\to\infty\). Summing this polynomial-times-geometric bound over \(n\ge d\) leaves the same upper root \(b\); the first site gives the matching lower root. For the infinite-volume absolute correlator the finite-volume upper bound passes by lower semicontinuity of the total variation norm of the off-diagonal spectral measure under vague convergence (test continuous compactly supported functions, use Fatou; strong resolvent convergence follows on the finitely supported core). Its atomic part dominates the site plateau.

⟨1⟩5. **Explicit expansion.** Write \(x=h^2,\ Z=K_0(x),\ a=x/2\). Substituting \(t=ae^{2y}\) in the positive half of the defining \(y\)-integral gives \(Z=\int_a^\infty e^{-t-a^2/t}dt/t\). Its difference from \(E_1(a)\) is between \(-a\) and zero; use \(1-e^{-u}\le u\). Also \(0\le E_1(a)+\log a+\gamma=\int_0^a(1-e^{-t})dt/t\le a\). Thus \(|Z-2\ell-\log2+\gamma|\le a\). By g-path (d), proof step 5, \(\Gamma_{m+k,m}\le c_k x^{2m}/(2m)!\) for \(k\ge1\), \(\sum c_k^2=\pi^2/8\), \(c_k=2^{k-1}(k-1)!/\sqrt{(2k)!}\); the diagonal equals \(Zx^{2m}/(2m)!\). For \(\ell\ge2\) the lower-right block \(m,i\ge1\) has Hilbert–Schmidt norm bounded by \(x^2(Z+2)\le Z/2\), by summing the squared column lower triangles and doubling off-diagonals (\(\sum_{m\ge1}[x^{2m}/(2m)!]^2\le x^4\)). Its coupling vector to index zero has squared norm at most \(\pi^2/8\). The scalar Schur equation (with equality at the lower end also allowed) brackets the top eigenvalue between \(Z\) and \(Z+\pi^2/(4Z)\). Since \(0.1<\log2-\gamma<0.2\), \(a<0.01\), \(Z\ge2\ell\), use \(0\le z-\log(1+z)\le z^2/2\) for \(z\ge0\), and \(\ell a\le1\), to obtain (2). The more precise limit \(Z(\lambda_{\max}-Z)\to\pi^2/8\) in b-chain now applies directly to the base of the embedded chain.

## 5. Time bounds outside the unresolved scaling region

**Statement.** For all \(h>0\), define
\[
 K_0=4h+3,\quad l=\left\lceil(2/r)\log[16D_h/(1-e^{-r/2})]\right\rceil,\quad
 \omega=[4(2l+1)]^{-1},\qquad B_0=1+(K_0+\sqrt{2/\pi})/h .
\]
Then \(Q_d(\infty)\ge\omega^3 B_0^{-2d}/8\) and \(f_d(T)\le 8\,4^{-d}/\omega^3\) for \(JT\le d/(2e B_0)\). For \(S\ge1,\ L\ge1\),
\[
 |\bar Q_d(T)-Q_d(\infty)|\le 4hSD_he^{-rL/2}+G(2L+1,S)+C'_he^{-rL/16}. \tag{9}
\]

⟨1⟩1. **A floor at every distance.** In finite volume containing \([-l,l]\) and \([0,d+1]\), let \(m_j=|u_j(0)|^2\). The expected marked mass in the band \([-K_0,K_0]\) and landed inside \([-l,l]\) is at least \(1-2e^{-9/2}-1/8>1/2\), by the root spectral tail and the spatial tail in §4.1. Write \(b'_j=\sum_{|i|\le l}|u_j(i)|^2\). Since \(\sum (b'_j)^2\le2l+1\), Cauchy–Schwarz gives \(\mathbb E\sum_{\rm band}m_j^2\ge\omega\). Solve the eigenvector equation at \(i+1\) for the value at \(i\), with coefficients bounded by \((|v_{i+1}|+K_0)/h,1\) for the two forward values. Iterate until a site \(\ge d\) is reached. The resulting sum of coefficient products \(Z\) bounds \(|u_j(0)|/\|1_{[d,\infty)}u_j\|\). Each product uses distinct sites. Backward induction for its expected sum gives \(\mathbb EZ\le B_0^d\), by using terminal bounds 1 and the two indicated coefficients. This is the one-sided substitution of s-rate (b). Markov's inequality gives \(Z\le2B_0^d/\omega\) except on a set of probability \(\omega/2\); the band sum of squared \(m_j\)'s is at most one. On the good set \(m_j\|1_{[d,\infty)}u_j\|^2\ge m_j^2/Z^2\). Taking expectations and then (7) proves the floor.

⟨1⟩2. **Early propagation and coarse late convergence.** Duhamel inside each right half-line bounds its norm at time \(t\) by \(J\int_0^t\) the preceding half-line norm. Starting with one gives \((Jt)^d/d!\), as in l-propagation (step 1). Square, use \(d!\ge(d/e)^d\), and divide by the floor. Equation (9) is §4.1, comparing through the finite box at its actual observation time. For later use, if \(\log S\ge d^2\), take \(L=\lceil(32/r)\log(S+2)\rceil\); the three terms in (9) then total a polynomial in \(1+\log(S+2)\) times \(S^{-1/2}\) with all factors given in (9). Division by the floor gives uniform convergence to zero in this range.

## 6. Transfer bounds for the time law

**Statement.** Equations (11)–(14) bound the contribution of the entire spectral row at typical plateau marks. Sections 6.1 and 6.2 use this transfer to obtain the crossing exponent.

⟨1⟩1. **Only a compact energy interval requires a tilt estimate.** Choose \(R_0\) as the first positive integer with \(\|1_{|x|>R_0}B\|_{\rm HS}\le b/8\), and \(E_* = 1+2h R_0\). This is an explicit Gaussian kernel tail integral, finite by §3.3. If \(|E|>E_*\), projection onto \([-R_0,R_0]\) and its reflection by \(D_E\) have disjoint support. Inserting these projections in \(BD_EB\) therefore gives \(\|BD_EB\|\le b^2/4\) by expanding the two tail errors. On this energy range the conditional density (5) for \(n\ge3\) is at most \(M b^{n-2}2^{-(n-3)}\), by pairing the \(n-2\) factors \(BD_E\) and allowing one unpaired factor.

⟨1⟩2. **Uniform quadratic cost of the critical tilt.** Here are constants built from a single self-adjoint Gaussian kernel. Let \(\varphi>0\) be the unit top eigenvector of \(B\), \(g=b-\|B-b|\varphi\rangle\langle\varphi|\|>0\). Put
\[
 \Delta=\min(b,g)/8,\quad R'=4(1+1/\Delta)/b,\quad
 \alpha=\min(1,1/(8R')),\quad
 V'= \mathbb E[(2+(|v|+1)/h)^2].
\]

Set \(t_0=\min(1,1/(8R' V')),\ A=4/t_0^2,\ C_0=2R'(b+\Delta)+1\). For \(|E|\le\alpha,\ |t|\le t_0/2\) real and \(j\ge0\), \[\|{\cal K}_E(t)^j\|\le C_0 b^j e^{A t^2 j}. \tag{10}\]

Indeed at the untwisted center the resolvents on \(|z-b|=\Delta\) and \(|z|=b-3\Delta\) have norm at most \(R'\). Use \(K_0=XY\) with \(X=U D_0 D,\ Y=D\), so \(YX=B D_0\) is self-adjoint and the rest of its spectrum has modulus \(\le b-g\). The identity \((z-XY)^{-1}=z^{-1}[I+X(z-YX)^{-1}Y]\) verifies the bound. The angular untwisted operator differs from its \(E=0\) value in norm by at most \(|E|\), using \(\int|\rho'|<1\) in the shifted-density representation. For complex \(|t|\le t_0\), its further change is at most \(V'|t|\): pointwise use \(|e^{t\log L}-1|\le |t|\,(\log V_v)V_v\le |t|V_v^2\) with \(V_v=2+(|v|+1)/h\). Both contours thus keep resolvent norm \(\le2R'\), with the same spectral decomposition by continuous deformation. The one-dimensional outer spectral subspace has eigenvalue \(\lambda_E(t)\) analytic in the disk, of modulus \(\le b+\Delta\); at real \(t\) it is positive and dominant. Norm analyticity follows by expanding the radial multiplier with the Gaussian moment majorant on a larger disk. For real \(t\), changing angular variables gives the adjoint of the action of \(A_v\) at tilt \(t\) as the action of \(A_v^{-1}\) at \(-t\), since the Jacobian is \(L^{-2}\). Coordinate swap conjugates each \(A_v\) to \(A_v^{-1}\). The spectral radii at \(t,-t\) coincide. Hence the analytic eigenvalue is even and its first derivative at zero vanishes. Cauchy's coefficient bound and \(\lambda_E(0)\le b\) give \(\lambda_E(t)\le b+2(b+\Delta)t^2/t_0^2\le b e^{At^2}\) on the real half-disk. In the power formula the outer eigenprojection has norm \(\le2R'\Delta\), and the inner contour contributes at most \(2R'b(b-3\Delta)^j\). This proves the claimed bound.

For the other energies let
\[
 q=\max\{b/2,\ \max_{\alpha\le|E|\le E_*}\|B D_E B\|^{1/2}\}<b .
\]
The sandwich is norm continuous (translations are strongly continuous, and \(B\) is compact). Equality to \(b^2\) in its norm would require \(D_E\varphi=\pm\varphi\) by norm attainment and the simple singular maximum of \(B\). Since \(\varphi\) is positive and even, this would make it periodic with nonzero period, impossible in \(L^2(\mathbb R)\). Beyond \(E_*\) use step 1 of §6. Consequently (5) there and throughout \(|E|>\alpha\) costs at most \(M b^{n-2}(q/b)^{n-3}\) for \(n\ge3\).

⟨2⟩1. **Insertion in a marked segment.** Represent (5) on the circle. Put \(z_i=(u_i,u_{i-1})\) for \(1\le i\le n\), using the actual normalized marked eigenvector. The factor \((\|z_i\|/\|z_1\|)^{-t}\) replaces exactly the first \(i-1\) transfers by \({\cal K}_E(-t)\), by telescoping the radial stretches. The boundary vectors have the norms from (5), even for arbitrarily large exterior shifts. For \(a>0,\ 0<t\le t_0/2\), (10) bounds the tilted power and \(\|K_E^j\|\le b^{j-1}\) bounds the remaining steps. Markov's inequality in this positive integral bounds the absolute-correlator density of the event \(\min_{1\le i\le n}\|z_i\|/\|z_1\|<e^{-an}\) by
\[
             M n C_0 b^{n-2} e^{-at n+At^2n},\qquad |E|\le\alpha.       \tag{11}
\]
The bound holds conditional on the exteriors. This controls deep valleys of the radial norm; a bound just for the signed final displacement would miss them.

⟨1⟩3. **A bad-mark bound with an exponential saving.** Let \(N=2L+1\), \(3\le n\le L\), \(K_n=4h+\sqrt{2(r+1)n}\). Call a squared mark good if \(|E|\le \alpha,\ W\ge e^{-an},\ \|z_i\|/\|z_1\|\ge e^{-an}\) for all \(i\), both exterior real resolvents have norm at most \(e^{an}\), and \(\max_{[-L,L]}|v_i|\le n\). With \(a>0,\ 0<t\le t_0/2\), its complementary diagonal mass is at most
\[
 \begin{split}
 D_{n,L}={}&2b^ne^{-n}+2K_n M b^{n-2}(q/b)^{n-3}+2N e^{-n^2/2}\\
   &+2E_* M b^{n-2}\big[(1+2MN)e^{-an}+ n C_0 e^{-at n+At^2n}\big].       \tag{12}
 \end{split}
\]
For energies above \(K_n\) use the spectral tail of §3.4, for \(\alpha<|E|\le K_n\) use the sandwich bound in step 2. Large potentials cost at most their event probability since the sum of squared marks is at most one. Small \(W\) supplies its own factor \(e^{-an}\) on top of the absolute-correlator bound. The two exterior spectra hit an interval of radius \(e^{-an}\) with probability at most \(2MN e^{-an}\) by site averaging at deterministic \(E\); use the conditional bound (5) on that event. Equation (11) controls the remaining exception.

⟨1⟩4. **Eigenvalue isolation on the good set.** There \(|u_0|,|u_n|\ge e^{-an}\) and \(e^{-2an}\le\|z_i\|\le1\). Put
\[
 V_n=2+(n+E_*)/h,\quad P_n=4e^{4an}(1+n V_n e^{4an}),\quad
 H_n=P_n[(n+1)/h+e^{an}],\quad
 J_n=(\sqrt{n+1}+2+(1+h)e^{an})(1+2H_n e^{an}).
\]
Every product taking \(z_i\) to \(z_j,\ 1\le i\le j\le n\), has norm at most \(P_n\). Indeed use the determinant-one frame with columns \(z_i\) and its counterclockwise quarter-turn divided by \(\|z_i\|^2\). The frame and its inverse have norm at most \(2e^{2an}\). Each single transfer in these frames is an upper triangular shear with off-diagonal entry bounded by \(V_n/(\|z_i\|\|z_{i+1}\|)\le V_ne^{4an}\) (take the scalar component along \(z_{i+1}\) of the transported second column). Shears compose by addition.

Delete site \(n\). The inverse of the remaining operator minus \(E\) has norm at most \(J_n\). To see this solve the forced equation with right-hand side of norm one and boundary value \(\psi_n=0\) on the left component. Eliminating the left exterior gives \(\psi_1=(u_1/u_0)\psi_0+e_1\), \(|e_1|\le1/h+e^{an}\), since the extra forcing in that exterior passes through its resolvent. For \(1\le i<n\) each further forcing adds modulus \(\le1/h\) to the forward vector. The product bound gives \(|\psi_i-(u_i/u_0)\psi_0|\le H_n\) through \(i=n\). Hence \(|\psi_0|\le H_n|u_0/u_n|\), and every segment component is bounded by \(H_n(1+e^{an})\). These equations also construct the unique solution since \(u_n/u_0\ne0\). The left exterior has norm \(\le e^{an}(1+h|\psi_0|)\); the right exterior after deletion has norm \(\le e^{an}\). Adding these bounds gives the displayed \(J_n\). Interlacing puts a deleted eigenvalue between any two original ones. Consequently the gap from this mark to every other level is at least \(1/J_n\). The deviation of its normalized ordinary row from one is at most \(e^{an}J_n/S\) by g-marked (a), \(\sum_k|u_k(0)u_k(n)|\le1\), and \(|\operatorname{sinc}v|\le1/|v|\).

⟨1⟩5. **Relative error, including the omitted rows.** For \(\log S\le d^2\) take \(L=\lceil(1+32/r)d^2\rceil\), \(d\ge3\). Write \(P=P^{[L]}_*([d,L])\). For fixed \(a\), the total omitted mass is bounded by
\[
 D_{\rm bad}=\sum_{n=d}^{2d}D_{n,L}
        +\sum_{n=2d+1}^L [2Mb^{-2}(4h+\sqrt{2rn})+2] b^n.              \tag{13}
\]
For omitted rows the absolute ordinary contribution is at most \(N\sqrt{D_{\rm bad}P}\). Indeed for each landing, truncate its spectral amplitude sum to those rows in the first factor of the time inner product. The expected squared norm of this first factor is at most \(N\) times the omitted diagonal mass by Cauchy–Schwarz; the full factor costs at most \(N\) times its plateau. Sum the resulting bounds by Cauchy–Schwarz over landings. Subtract also the omitted diagonal mass. With \(P_{\rm low}={\cal L}_{d,L}(m,H)\) for any \(m,H\) in (8), the boxed relative error is at most
\[
 \max_{d\le n\le2d} e^{an}J_n/S+
 D_{\rm bad}/P_{\rm low}+N\sqrt{D_{\rm bad}/P_{\rm low}} .              \tag{14}
\]
For the unboxed fraction multiply (14) by \(1/(1-u)\) and add
\((4hSD_he^{-rL/2}/P_{\rm low}+u)/(1-u)\), where \(u=C'_he^{-rL/16}/P_{\rm low}<1\), by (7).

### 6.1 Sharpening to \(\sqrt{d\log d}\)

**Statement.** The following log-time threshold suffices for convergence to the plateau:
\[
  \log S\ge 30K_h\sqrt{d\log(d+1)},\qquad K_h=20\sqrt{A},                \tag{15}
\]
with \(A\) as in §6 step 2. Uniformly on this range \(f_d(T)\to1\). This excludes every larger power of \(d\) than \(1/2\) as the scale of a fractional crossing. A cyclic estimate gives a polynomial plateau floor at the correct exponential base.

⟨1⟩1. **A polynomial plateau floor after division by \(b^n\).** Let \(n=2m\), let \(\phi\) be the positive unit top eigenvector of \(\Gamma\), \(\Lambda=\lambda_{\max}(\Gamma)\), \(Z=K_0(h^2)\), and let \(\Gamma(t)\) have Bessel order \(i-j+t/2\) as in g-clt. Define
\[
 \mu=\phi_0^2\min(1,Z/\Lambda),\qquad
 D_0'=4\log[4(1+\|\Gamma(1/4)\|/\Lambda)/\mu].
\]
The open zero-energy increment integral of length \(m\) (site and edge factors of §4.3) is at least \(\mu\Lambda^m\): even powers by the spectral theorem, odd powers by retaining the term through coordinate zero after the first step. Under its normalized measure the probability of \(|s_m|>D_0'm\) is at most \(1/2\). Indeed the integrals with \(e^{\pm s_m/4}\) inserted are \((\Gamma(\pm1/4)^m)_{00}\), with equal norm bounds by transposition; apply Markov's inequality and the definition of \(D_0'\). The finite Hilbert–Schmidt norms at tilt \(1/4\) are established in g-clt.

On the ring of \(n\) increments use the same site and edge factors as for the open chain **with one extra cosh** from \(n\) to 1. This is an auxiliary positive integration measure. On \(|s_n|\le1\) its mass is at least
\[
 \Lambda^n \mu^2/[4(2D_0'm+3)].
\]
To see this discard the two joining coshes, split into two blocks of length \(m\), divide \([-D_0'm,D_0'm]\) into at most \(2D_0'm+3\) bins of width at most one, and require the sum of the first block and the negative of the sum of the second to fall in the same bin. Those two sums have the same distribution by reversal and negation. Their bin probabilities have squared sum at least \((1/2)^2/(2D_0'm+3)\).

Rotate the increments starting just after a largest preterminal partial sum among \(s_0,\ldots,s_{n-1}\). Every rotated partial sum is at most 1 (use \(|s_n|\le1\) at wraparound), so \(y_1\le1,\ y_n\ge-2\). By cyclic invariance at least \(1/n\) of the ring mass meets these three restrictions. On that set deleting the added cosh costs at most \(\cosh(h^2e^3)\); the bare endpoint weight is at least \(e^{-3}/(n+1)\). These inequalities apply to the integral after sign summation. To include common energy, pair each sign assignment and its global negative **before** summing. The Gaussian linear term in \(E\) averages to a cosh at least one, at the common cost \(e^{-(n+1)E^2/2}\). On \(|E|\le1/\sqrt{n+1}\) and the good exteriors of §4.2, the two additional Gaussian shifts cost at most \(e^{-2A_0(1+he^2)-A_0^2}\), pointwise in signs. The normalization cost in (4) is unchanged. Integration gives the boxed floor
\[
 P^{[L]}_*(\{n\})\ \ge\
 \frac{c_h b^n}{n(n+1)^{3/2}(2D_0'm+3)[1+2(100Nh)^2]},
 \quad c_h=\frac{M\mu^2 e^{-7/2-2A_0(1+he^2)-A_0^2}}{4\cosh(h^2e^3)}. \tag{16}
\]
Only the ring of integration factors has been rotated. The physical Gaussian chain still has two open exterior intervals. For \(Q_d\) use the even site \(n=2\lceil d/2\rceil\).

⟨1⟩2. **Apply the polynomial floor and quadratic tilt together.** In (12)–(14) take \(a=K_h\sqrt{\log(d+1)/d}\), \(t=a/(2A)\) when \(a\le A t_0\). The exponential in (11) becomes \(e^{-a^2 n/(4A)}\). Use (16) for \(P_{\rm low}\). For \(n\ge d\) the last Gaussian-in-height factor is at most \((d+1)^{-100}\). For fixed \(h\) the floor loses at most order \(d^{15/2}\) relative to \(b^d\), since \(N=O_h(d^2)\). In (12)–(14) the remaining polynomial factors including the row factor \(N\) cost less than this 100-power saving (the term with the saving has at most \(2d\,C_0\) per landing and at most \(d+1\) landings). The good-row numerator grows at most polynomially times \(e^{24ad}\), whereas (15) supplies \(e^{30ad}\). Use (9) independently for \(\log S>d^2\). This proves (15).

⟨1⟩3. **An explicit sufficient onset.** We spell out an intentionally large option to avoid an unspecified onset in this bound. Set \(x=d+1,\ L=\lceil(1+32/r)d^2\rceil,\ N_0=5+64/r\), so \(N\le N_0 x^2\). In (16) the floor is at least \(B_* b^d x^{-8}\), where
\[
 B_*=\frac{b c_h}{8(2D_0'+3)[1+2(100h N_0)^2]} .
\]
Put \(m_q=\log(b/q)\), \(K'=4h+2\sqrt{r+1}+1\), \(U=2Mb^{-2}K'+2\),
\[
 D'=1000(1+N_0+U+E_* M b^{-2}(1+2M N_0+C_0)+K'M b^{-2}(b/q)^3)
       [1+(1-b)^{-2}].
\]
Whenever
\[
 \begin{split}
 d&\ge \max\{3,4(r+1), (200/\min(1,r,m_q))^2,\ (200/K_h)^4,\
                  (2K_h/(At_0))^4\},\\
 \end{split}
\]
the following simpler envelope can be used, with the additional elementary conditions stated immediately below. In (13) use \(K_n\le K'x\) for \(n\le2d\). For the farther sum write \(n=2d+j\), \(K_n\le K'x(1+j)\); sum the resulting geometric progression. Using \(e^{-d},e^{-rd},e^{-m_qd},e^{-ad},e^{-d^2/2+rd}\le x^{-90}\) gives \(D_{\rm bad}\le D' b^d x^{-85}\). These five elementary tests may instead be imposed directly. Each holds thereafter because \(d/\log(d+1)\) increases and \(e^{-ad}=\exp[-K_h\sqrt{d\log x}]\). The condition \(a\le At_0\) also persists.

For the good rows, \(V_n\le V''x,\ V''=2+(2+E_*)/h\); the definitions in step 4 give \(e^{an}J_n\le J' x^5 e^{12an}\), e.g. \(J'=100(3+h)(1+2V'')(1+3/h)\). Under (15) this term divided by \(S\) is at most \(J' x^5 e^{-6K_h\sqrt{d\log x}}\). For \(\log S\le d^2\), the finite-volume static and dynamic additive errors in units of \(P_{\rm low}\) are at most
\((C'_h+4hD_h) B_*^{-1} x^8 e^{-2d^2+rd}\) (use the choice of \(L\)). Thus sufficient conditions for accuracy \(\epsilon\in(0,1)\) are that each of
\[
 (D'/B_*)x^{-77},\quad N_0\sqrt{D'/B_*}\,x^{-36},\quad
 J'x^5e^{-6K_h\sqrt{d\log x}},\quad
 (C'_h+4hD_h)B_*^{-1}x^8 e^{-2d^2+rd}
\]
be at most \(\epsilon/10\). They persist under increasing \(d\) once \(d\) exceeds the displayed onset (divide the square-root exponent by \(\log x\)). For the remaining times put \(y=\log S\ge d^2,\ L=\lceil(32/r)\log(S+2)\rceil\) in (9). Using \(2L+1\le (3+192/r)(1+y)\), its right side is at most \(C''(1+y)^3e^{-y/2}\) where \(C''=C'_h+4hD_h+20(2+4h)(3+192/r)^2\). It suffices in addition that \(8 C''\omega^{-3} B_0^{2d}(1+d^2)^3e^{-d^2/2}\le\epsilon\) and \(d\ge 10+4\log B_0\); logarithmic differentiation gives persistence. Increasing the integer \(d\) from the stated onset until these scalar inequalities hold is an explicit threshold function involving only \(h,\epsilon\). The use of \(S\) in (15) shifts the physical log time by \(\log h\).

### 6.2 Lower time bound from finite imaginary part

**Statement.** For every fixed \(h>0\) there is an explicit \(c'_h>0\) below such that \(f_d(T)\to0\) uniformly on \(\log(JT)\le c'_h\sqrt{d/\log(d+1)}\). Consequently for every fixed \(0<f<1\)
\[
 \lim_{d\to\infty}\frac{\log\log(JT_f(d))}{\log d}=\tfrac12 .
\]
This determines the power of \(d\) but permits slowly varying corrections to \(\sqrt d\).

⟨1⟩1. **Imaginary energy restricts the allowed real transfer trajectories.** On a finite interval containing \(0,\ldots,n\), eliminate both exterior intervals at \(z=E+i\eta\), \(\eta>0\), obtaining endpoint self-energies \(a_l(z),a_r(z)\) with nonnegative imaginary parts. For \(i=1,\ldots,n\) let \(D_i(z)\) be the determinant on \([0,i-1]\) of \(\widetilde H-z-a_l(z)|0\rangle\langle0|\), divided by \(h^i\); \(D_0=1\). Define real \(p_i\) by using \(E,\Re a_l(z)\) in this same determinant; \(p_0=1\). Denote \(R_i=(p_i^2+p_{i-1}^2)^{1/2}\), \(1\le i\le n\), and \({\cal D}=\sum_{i=0}^n|D_i(z)|^2\). Conditional on all variables except \(v_n\),
\[
 \mathbb E_{v_n}[(\eta/\pi)|G_{0n}(z)|^2]\ \le\ M/{\cal D}.             \tag{17}
\]
In fact the cofactor gives \(G_{0n}=[D_n(v_n-z-a_r-hD_{n-1}/D_n)]^{-1}\). The imaginary part of the center in the last factor is at least \(\eta{\cal D}/|D_n|^2\): the column at the last site of the prefix inverse (the inverse on \([0,n-1]\) including the left self-energy) has components \(D_i/(hD_n)\), \(0\le i<n\), up to a common sign. For any matrix \(C-iD\), \(C=C^*,D\ge \eta I\), its inverse satisfies \(\Im (C-iD)^{-1}=[(C-iD)^{-1}]^*D(C-iD)^{-1}\). Apply this to the prefix and add the last site's \(\eta+\Im a_r\). Scalar Lorentzian integration proves (17).

⟨1⟩2. **Two deterministic bounds for the denominator.** Adding nonnegative imaginary absorption at any one site of a real symmetric matrix already carrying absorption can only increase its determinant modulus: the factor is \(1-i\delta G_{jj}\), \(\Im G_{jj}\ge0\). Regularize by an initial positive multiple of \(i\) with the dissipative sign, then take its magnitude to zero. Thus \(|D_i|\ge |p_i|\) and \({\cal D}\ge\max(1,R_i^2)\) for every \(i\). There is also the opposite-direction estimate
\[
 {\cal D}\ge(\eta/(2h))^2 (R_n/R_i)^2,\qquad 1\le i<n.                 \tag{18}
\]
Indeed the transfer product from \(i\) to \(n\) has four entries given, up to signs, by the normalized real interval determinants on \([i,n-1],[i+1,n-1],[i,n-2],[i+1,n-2]\), by the two-step tridiagonal recursion (empty determinants equal one, the entry for length minus one equals zero). For \(1\le k\le l+1\), the absolute normalized complex determinant on \([k,l]\) is \(h|D_{l+1}|\,|G^{[0,l]}_{0,k-1}(z)|\), by the tridiagonal cofactor, with the left self-energy in this prefix inverse. Its resolvent norm is \(\le1/\eta\) by dissipation. Dropping the absorptions bounds the corresponding real determinant by the same quantity. Each of the four entries is thus bounded by \((h/\eta)\max(|D_n|,|D_{n-1}|)\), including the nonzero empty cases. The matrix norm is bounded by twice that maximum entry. Since it maps \((p_i,p_{i-1})\) to \((p_n,p_{n-1})\), (18) follows.

⟨1⟩3. **Reduction to a bounded range for a real critical walk.** Set \(x=d+1,\ U_0=40\log x,\ H=\max\{1/t_1,\ 1+\log_+(2h/\eta)+2U_0\}\), where \(\log_+(u)=\max(0,\log u)\) and \(t_1>0\) is given in step 4. The factor \(R_n/{\cal D}\) is at most one. Except when \(|\log R_i|\le H\) for every \(i\), it is at most \(e^{-U_0}\). Indeed if \(|\log R_n|>U_0\) use \({\cal D}\ge\max(1,R_n^2)\). Otherwise a large \(R_i\) costs \(e^{U_0-2H}\), and a small \(R_i\) costs \((2h/\eta)^2e^{U_0-2H}\) by (18).

What remains in (17) is integration of \(M/R_n\), optionally restricted to this bounded path. Changing \(v_0\) to \(x_1=(v_0-E-\Re a_l)/h\), with \(R_1=\sqrt{1+x_1^2}\), gives exactly the angular transfer (6) on the \(n-1\) interior sites. The initial density for \(h\,d\theta\) becomes \(\sqrt{1+x_1^2}\rho(E+\Re a_l+hx_1)\) after including \(1/R_1\). The terminal test is the constant one, of norm \(\sqrt{\pi}\). Thus the boundary norm product including \(Mh\) costs at most \(C_{\rm end}=M\sqrt{\pi h M}\), uniformly in both exterior intervals, \(E,\eta,n\). No inverse power of \(\eta\) was paid at the ends. For unrestricted paths this bounds the integrand by \(C_{\rm end} b^{n-2}\) for \(n\ge2\).

⟨1⟩4. **Curvature at the maximizing energy.** Let \(v_h=(\log\lambda_{\max}(\Gamma(t)))''|_0>0\) from g-clt. We claim \(\lambda_0''(0)=b v_h\) in the angular tilt of §6 step 2. At \(E=0\) in (5) with empty exteriors, inserting \(e^{t s_n}\) is the same as tilting the \(n-1\) angular steps and multiplying the initial test by \((1+x_1^2)^{t/2}\) and the terminal test by \(|\sin\theta_n|^t\). This is the identity \(|u_n|=R_1(R_n/R_1)|\sin\theta_n|\) for \(u_0=1\). Both altered tests remain in \(L^2\) analytically near zero: the initial test has Gaussian decay at large slope, the terminal reciprocal Gaussian suppresses slope near zero. The top projection coefficient is positive at zero and continuous near it. Taking \(n\)-th roots for real \(t\) near zero thus gives the angular eigenvalue. The identical integral in log coordinates is \(M(2Mh)^n(\Gamma(t)^n)_{00}\), by g-clt. The two analytic leading eigenvalues agree after multiplying the Bessel one by \(2Mh\), proving the claim.

Use the constants \(R',\Delta,t_0,\alpha,C_0\) from §6 step 2. With \(L_h=2+2/h\), define
\[
 \alpha_1=\min(\alpha,bv_h t_0^2/(8R'\Delta L_h)),\quad
 t_1=\min(t_0/2,bv_ht_0^3/[16(b+\Delta)],1/\sqrt{1+v_h}),\quad
 k_h=\min(v_h/8,3\Delta/b).
\]
For \(|E|\le\alpha_1\), \(\lambda_E''(0)\ge b v_h/2\). Indeed \(\|\partial_E{\cal K}_E(t)\|\le L_h\) for \(|t|\le t_0,\ |E|\le1\) by differentiating the shifted Gaussian density in (6) and using \(\mathbb E[|v|(2+(|v|+1)/h)]\le L_h\). The simple eigenvalue derivative is the trace of the product of its rank-one projection and this derivative (differentiate the eigenvector and pair against a left eigenvector); its modulus is at most \(2R'\Delta L_h\). Integrate in \(E\) and apply Cauchy's bound for the second Taylor coefficient in \(t\). For real \(|u|\le t_1\), \(\lambda_E(iu)\) is positive and real by evenness, conjugation, and its location in the disk about \(b\). Its Taylor remainder after the quadratic term is bounded by \(2(b+\Delta)|u|^3/t_0^3\). Consequently \(\lambda_E(iu)\le b e^{-v_h u^2/8}\). The two resolvent contours now give
\[
 \|{\cal K}_E(iu)^j\|\le C_0 b^j e^{-k_h u^2 j}\quad (|E|\le\alpha_1,\ |u|\le t_1).
\]
For all \(|E|>\alpha_1\) the unrestricted real angular power is bounded as in §6 step 2 with \(q_1\) defined by the formula for \(q\) using \(\alpha_1\) in place of \(\alpha\); again \(q_1<b\).

⟨1⟩5. **Cost of confinement.** In each complete block of \(m=\lceil 256\pi C_0^2 H^2/k_h\rceil\) interior steps, confinement implies a displacement in \([-2H,2H]\). The function \(4\operatorname{sinc}^2(y/(4H))\) majorizes the indicator there. It is the Fourier transform of four times a triangular probability density supported on \([-1/(2H),1/(2H)]\), bounded before multiplication by four by \(2H\) (convolve two uniform probabilities). Inserting this majorant in the positive kernel bounds the norm of the restricted block by
\[
 8H C_0 b^m\int_{\mathbb R}e^{-k_h m u^2}\,du\le b^m/2 .
\]
Kernel domination bounds the \(L^2\) norm because one may take absolute values of both tests first. The Fourier expression is an integral of the complex tilted powers, by telescoping the radial displacement. Multiplying the restricted complete blocks and the final unrestricted block bounds the confined transfer by \(b^{n-2}2^{-\lfloor(n-1)/m\rfloor}\). The constraint on each block is only a necessary condition, so their starting angular states need not be independent.

⟨1⟩6. **Integration and onset.** For \(|E|\le d\), sum step 3 and step 5 over \(n\ge d\), also using the unrestricted bound at \(|E|>\alpha_1\). At \(|E|>d\) the first \(d\) terms of the finite resolvent expansion of the root vector vanish under the half-line projection. The remainder norm is \(\le\eta^{-1}|z|^{-d}\|\widetilde H^d\delta_0\|\). By expansion into the three letters (diagonal and the two shifts) and Hölder on the at most \(d\) Gaussian factors, the latter random norm has \(L^2\) norm at most \([C_*\sqrt d]^d,\ C_*=3\sqrt2\max(1,h)\); use \(\mathbb E|v|^{2d}\le(2d)^d\), including repeated sites. This is the high-energy argument of t-summation, with the chain hopping restored. It gives the explicit bound
\[
 Q_d^{\rm A}(\eta)\le
 \frac{2d C_{\rm end} b^{d-2}}{1-b}
 [x^{-40}+2^{-\lfloor(d-1)/m\rfloor}+(q_1/b)^{d-3}]
 +\frac{2d}{\pi\eta}(C_*/\sqrt d)^{2d},\quad d\ge3 .                  \tag{19}
\]
All bounds are uniform on finite intervals; fixed-time convergence and integration against the positive exponential window pass (19) to the infinite chain. The ordinary average is at most \(e Q_d^{\rm A}(1/(2S))\) by comparing the positive time weights on \([0,T]\).

Set \(C_m=1+256\pi C_0^2/k_h,\ c'_h=\sqrt{\log 2/(10^5 C_m)}\). If \(\log(JT)\le c'_h\sqrt{d/\log x}\), take \(d\) large enough for
\[
 1/t_1+2+\log4+80\log x\ \le c'_h\sqrt{d/\log x}.
\]
Then \(H\le2 c'_h\sqrt{d/\log x}\), \(m\le C_m H^2\), and \(2^{-\lfloor(d-1)/m\rfloor}\le 2x^{-100}\). Use (16) and (7) with \(L\) from §6 step 5, so \(Q_d(\infty)\ge B_* b^d x^{-8}-C'_he^{-2d^2}\). These inequalities prove uniform convergence on the stated early range. For example an explicit onset for error \(\epsilon\) is the first integer \(d\ge\max(100,\,100+4r,\,e^{4+r}C_*^2)\) satisfying the preceding scalar height inequality, \((q_1/b)^{d-3}\le x^{-40}\), \(C'_h e^{-2d^2}\le B_*b^d x^{-8}/2\), and
\[
 \frac{2e x^8}{B_*}
 \left[\frac{8d C_{\rm end} b^{-2}}{1-b}\, x^{-40}
       +\frac{4d}{\pi h}e^{-2d}\right]\le\epsilon .
\]
For the last term use \(1/\eta=2JT/h\le2e^{\sqrt d}/h\). Each test persists: \(d/(\log(d+1))^3\) increases from \(d=100\), as do \((d-3)/\log(d+1)\) and \(d/\log(d+1)\); the remaining polynomial times exponential terms decrease there with the indicated lower bounds on \(d\). This gives two sides within one factor of \(\log(d+1)\) in log time. Continuity of the ordinary averages gives the crossing statement without time monotonicity.

## 7. A scalar analytic problem for the fixed-disorder time profile

**Statement.** One can eliminate eigenvalue gap statistics altogether in formulating the remaining estimate.

⟨1⟩1. **One half-line law.** Put \(z=E+i\eta,\ \eta>0\). Let \(m\) be the boundary diagonal resolvent of a fresh right half-line at \(z\), with law \(\nu_z\). It belongs to the upper half-plane and \(|m|\le1/\eta\). This law is specified by the Dirichlet limit of backward iteration from zero, adding independent Gaussians via \(m'=(v-z-h^2m)^{-1}\). The finite half-line resolvents converge strongly at nonreal energy, since they agree with the infinite operator on each vector of its finitely supported core eventually (extend boxes by a decoupled exterior). This identifies the law without requiring a choice among distributional fixed points. Define
\[
 ({\cal P}_z f)(m)=\int \rho(v)|hm'|^2 f(m')\,dv,\qquad
 R_z(m)=\int\nu_z(du)\int\rho(v)|v-z-h^2u-h^2m|^{-2}\,dv .              \tag{20}
\]
The transfer in (20) has one complex state variable and one real Gaussian integration for each update.

⟨1⟩2. **Positive formula for an entire half-line.** Writing \(m_i\) for the diagonal resolvent at the left endpoint of \([i,\infty)\), successive Schur identities give \(G_{0,d-1}=G_{00}\prod_{i=1}^{d-1}hm_i\). Across the last bond the entire tail vector equals \(hG_{0,d-1}(\widetilde H_{[d,\infty)}-z)^{-1}\delta_d\). Its squared norm contributes \(\Im m_d/\eta\) from this last resolvent, by the spectral theorem. The root diagonal equals \((v_0-z-h^2u-h^2m_1)^{-1}\) with \(u\) an independent copy of the left half-line variable. Integrating outwards from \(m_d\) in the order \(d-1,\ldots,1\), Plancherel as in g-marked (c) now gives exactly
\[
 Q_d^{\rm A}(\eta)=
 \frac{h^2}{\pi}\int_{\mathbb R}dE\int\nu_z(dm)\,(\Im m)\,
                   ({\cal P}_z^{\,d-1}R_z)(m).                           \tag{21}
\]
There is no terminal-site or long-path approximation here. The factor \(1/\pi\) uses the dictionary Abel mean time \(1/(2\sigma\eta)\). At \(d=1\) the iteration is the identity.

⟨1⟩3. **A sufficient estimate on (21) for the actual ordinary window.** Let \(s_h=2\sqrt{(\log\lambda_{\max}(\Gamma(t)))''|_{t=0}}\), where near zero the eigenvalue denotes the analytic continuation in g-clt. For any proposed continuous profile \(D\), the precise remaining scalar estimate is, for each fixed \(\xi>0,\ u>0\),
\[
 \frac{Q_d^{\rm A}(u h e^{-\xi s_h\sqrt d}/2)}
      {\lim_{\eta\downarrow0}Q_d^{\rm A}(\eta)}\longrightarrow D(\xi).
                                                                            \tag{22}
\]
Both numerator and denominator are given by (21); the denominator equals the ordinary plateau by Abel integration of the convergent ordinary means. The candidate is \(D(\xi)=F(\xi)\). More generally any diverging scale can be substituted in (22). To verify sufficiency, put \(T_d=e^{\xi s_h\sqrt d}/J\) and take the nonnegative measures \(Q_d(T_dx)dx/Q_d(\infty)\) on \(x\ge0\). Their Laplace transforms at \(u\) tend to \(D(\xi)/u\). For a direct proof of the required interval convergence, multiply the measures by \(e^{-x}\) and push them onto \([0,1]\) by \(y=e^{-x}\). Every nonnegative integer moment converges to \(D(\xi)/(k+1)\) by (22) at \(u=k+1\), including the total mass. Polynomial approximation of continuous functions gives weak convergence to \(D(\xi)dy\). Integrate \(1_{[e^{-1},1]}(y)/y\), whose only interior jump has zero limiting mass; the result is \(f_d(T_d)\to D(\xi)\). This argument needs no time monotonicity and no uniform bound on the instantaneous normalized fractions.

⟨1⟩4. **What the tilt does and does not determine.** The adjoint symmetry in (6) makes the first derivative of the dominant log eigenvalue at the critical tilt zero. This applies before imposing (4) and measuring frequency. The cyclic lower bound in (16) and the radial-drop upper estimate (11) also apply to different measures; neither identifies the distribution of the lowest excursion point under the normalized physical plateau. In (21), \(\Im m' = |m'|^2(\eta+h^2\Im m)\); the imaginary floor accumulates at each step. An invariance principle for a real final displacement gives no estimate on that floor at the moving width in (22).

## 8. Strong-disorder window on the chain

**Statement.** With the hypotheses of summary result 4 and the dictionary \(U_d,V_d\),
\[
 \left|Q_d(\infty)/U_d-1\right|
 +\left|\bar Q_d(T)/U_d -V_d(\tau)/V_d(\infty)\right|\le\ell^{-1/20}.     \tag{23}
\]

⟨1⟩1. **Volume and discarded marks.** Use \(L=32(d+1)\), \(N=2L+1\le10^4d^2\), \(K=\ell^{1/100}\), \(\upsilon=e^{-\ell^{1/4}}\). We detail the graph dependencies in the proof of w-window; its square-lattice conclusion alone would not imply (23). The truncation proof in w-congruence (a) uses the depleted walk tail, the number of crossing edges and Duhamel. Each chain walk is a square-lattice walk, the interval boundary has two edges, and on the cut the norm is bounded by the same \(4h\). Thus the identical bound \(100(1+L\ell)^2 6^L h^{L/4-d}<h^{d+1}\) applies to each of the static and ordinary errors. These uses of s-remainder and s-rate concern bounds on arbitrary induced graphs, including intersecting a square with the line. In w-congruence (b) the exclusion proof at each energy counts at most \(4^m\) paths of length \(m\), uses a unique path of length \(d\), independent off-path Gaussian variables in its conditional moment bound, and costs at most \(N\) for the landing count. All four inequalities hold on this interval. In particular the discarded diagonal mass, including all landings beyond \(d\), divided by \(h^d\ell^{d-1}\), is at most
\[
 100^d N[10\,2^{N/2}e^{-K^2/16}+2K(8eh\ell+2N\upsilon)] .
\]
This is at most \(U_d\ell^{-2}/(h^d\ell^{d-1})\) by w-volume and the explicit threshold check in w-congruence (b); reducing \(N\) decreases the majorant. The retained physical restrictions are \(|E|,|v_i|\le K\) on the segment (the energy bound is common), \(|v_j-E|>\upsilon\) off it.

⟨1⟩2. **Comparison to the marked path, including the pencil.** On these restrictions each exterior resolvent has norm at most \((\upsilon-2h)^{-1}\le2/\upsilon\), by a diagonal Neumann expansion. The unit triangular block congruence eliminates both exteriors. The only onsite changes are \(w_0=v_0-a_l,\ w_d=v_d-a_r\), with \(|a_j|\le 2h^2/\upsilon<h\); all links are already \(-h\). Here \(w_i\) denotes a scalar onsite coordinate as in w-congruence only in this section. The congruence matrix differs from the identity by at most \(4h/\upsilon\le h^{1/2}\). At fixed exteriors and energy the onsite Jacobian is one; the image contains the \(K/2\) cube and is inside the \(2K\) cube. Under last-site spectral averaging the remaining observable changes by the inverse squared norm of the transformed normalized path state. The endpoint density log-ratios cost at most \(2(2K+1)2h^2/\upsilon\), and the norm distortion is bounded by \((1\pm4h/\upsilon)^2\); together the density ratio is in \(1\pm h^{1/3}\). This verifies on the chain each quantitative hypothesis of w-congruence (c) used downstream.

⟨1⟩3. **What transfers from w-retained.** The isolated-path upper bound of w-upper, with the preceding exclusions and ratio, gives \((1+2\ell^{-1/2})U_d\). The bare pivot strips, their volume loss \(12(d+1)^{7/2}\ell^{-1/4}\), the two endpoint vectors, and their companion splitting are pure tridiagonal calculations of w-retained (a),(b),(d). Its mass estimate (c) uses only the cube inclusion, the density ratio and the lower probability \(1-2MN\upsilon\) of the nonresonant exterior, which follows here by the Gaussian union bound. The relative omitted axial mass is at most \(\ell^{-1/6}\). Its time test (e),(f) uses the block congruence at the marked energy with \(\|L_E-I\|\le h^{1/2}\) and unchanged endpoint rows on segment vectors. These hold in step 2; applying the congruence to the bare companion gives residual at most \(4h^{1/2}\) times its splitting, so the spectral projection argument at *relative* gap resolution applies with the same constants. It gives the same indicator \(q<\tau\) off the discarded strips. The scalar \(q\) here is the pivot height from the dictionary. For the omitted rows use \(N\sqrt{D_{\rm bad}P}\) as in §6. The w-window error budget for the sum in (23) is therefore at most \(5\ell^{-1/6}+2N\ell^{-1/12}+(N+1)\ell^{-2}+2h^{d+1}/U_d\). With \(N\le10^4d^2\), w-volume's \(U_d\ge h^d\ell^{d-1}/[100(d+1)^2]\), and \(\log\ell\ge10000\), this is \(\le\ell^{-1/20}\).

⟨1⟩4. **Constants of the limit.** The path quantities are identical to the ones in g-joint and w-window. By s-coefficient and l-sqrt, \(V_d(\infty)=2^d f_d^{\rm step}(0)/d\), \(f_d^{\rm step}(0)\sim\sqrt{3/(2\pi d)}\). Insert \(k_d=2^{d-1}\pi M^d/\sqrt{d+1}\) into \(U_d=h^d\ell^{d-1}k_dV_d(\infty)\) to obtain the stated prefactor. The uniform bridge rotated at its minimum has maximum adjacent height sum between twice its range minus one and twice its range. Hence for \(\tau/\sqrt d\to\xi>0\) the ratio of volumes tends to \(F(\sqrt3\,\xi/2)\) by l-sqrt and in-range. Reflection gives exactly \(P_{d-1}=2Q_d\) in expectation at every time and at the plateau. The first fixed-fraction crossing in this joint window has scaled log time \((2/\sqrt3)F^{-1}(f)\) by the uniform error and the monotone volume cut; as in w-retained (f) the slow-side test at \(\tau=0\) covers all earlier \(JT\le1\).

## 9. Checks and reproducibility

**Closed-form and exact arithmetic checks.**

1. With \(n=1\), no exterior, \(E=0\), the absolute-correlator density is \(h\int \rho(hx)\rho(h/x)dx/|x|=2M^2hK_0(h^2)\), both from (5) and the matrix entry \(\Gamma_{00}\). This checks the angular norm and sign multiplicity only.
2. **Strict separation from every usual Lyapunov exponent.** Let \(\gamma_h(E)=\lim_j j^{-1}\mathbb E\log\|A_j\cdots A_1\|\), which exists by subadditivity and Gaussian integrability and is the top Lyapunov exponent by the subadditive ergodic theorem. For \(0\le t<1\), testing (6) on the normalized constant vector gives
   \[
   \|{\cal K}_E(t)^j\|\ \ge\ \exp[-(1-t)\mathbb E\log\|A_j\cdots A_1\|].
   \]
   This follows by integrating the inverse power of the radial stretch against uniform angles, bounding the stretch by the operator norm, and applying Jensen. At \(|E|>\alpha\), use \(t=0\) and the bound in §6 step 2 for the powers (each pair of middle factors costs \(\le q^2\)). At \(|E|\le\alpha\) take \(t=\min(1/4,t_0/4,r/(2A))\) and the quadratic bound of that step. Taking log rates gives the **strict, uniform** inequality
   \[
   \inf_E \gamma_h(E)-r\ \ge\
   \min\{\log(b/q),\,rt/[2(1-t)]\}>0 .
   \]
   Thus even minimization over energy of the ordinary Lyapunov exponent does not reproduce (1).
3. In (16) the polynomial price is in physical space. At a cut attaining the largest preterminal height, the outgoing log ratio is at most 1, the incoming log ratio at least \(-2\). This is why the deleted wrap cosh costs a bounded factor even when the smallest interior height grows in modulus. The unrotated worst-case value of that cosh has no finite upper bound.
4. The spectral constants in the final bound (15) are functions of explicitly given one-dimensional kernels. For example, with \(d_h(x)=h e^{-h^2x^2}/\sqrt\pi\) the kernel of \(B\) is \(\int d_h(x-u)d_h(1/u-y)du/|u|\). A constructive Hilbert–Schmidt approximation follows by writing \(B=D P U D+(D P U D)^*\) with \(P=1_{|u|\le1}\). Omitting \(|u|<\epsilon_0\) in each term costs at most \(2\|d_h\|_2\sqrt{2\epsilon_0}\) in Hilbert–Schmidt norm (bound \(D1_{|u|<\epsilon_0}\) there). On \(\epsilon_0\le|u|\le1\) both Gaussian centers are bounded by \(1+1/\epsilon_0\). Truncate the two outside coordinates to a common box using the Gaussian tail integrals and approximate the continuous kernel there by rectangle bounds. Operator norm errors are bounded by the Hilbert–Schmidt errors. Finite-rank spectral enclosures hence give \(b,g\) and the projection onto the simple top eigenvector; strict smaller rational lower bounds for the gaps suffice. For the sandwich defining \(q\), translations between two such approximants reduce to finite integrals of translated interval indicators, uniformly in \(E\); approximation incurs at most \(2\|B\|\epsilon+\epsilon^2\) for operator norm error \(\epsilon\). A strict upper bound \(q<b\) can be found by refinement. The series defining the Hilbert–Schmidt Bessel matrices and their tail majorants are in g-path and g-clt. No sampled eigenvalue or spectral gap is used in the proofs.

5. The script scratch16/check_exact.py evaluates the endpoint cofactor, all 28 suffix-minor identities for seven successive prefixes in (18), the imaginary-part inequality in (17), and the half-line Ward identity in (21), in exact complex rational arithmetic on a 13-site interval with two nonempty exteriors. All checks passed. These are checks of identities on one deterministic matrix.

**Sampled checks on long chains.** All disorder draws for these checks were made before deriving (15) and (19). The table shows \(\log(JT)\) at the first *grid* crossing of one half, linearly interpolated in log time, for the ratio of the averaged window to the averaged plateau. The number in parentheses is the fraction of total sampled plateau contributed by the single largest disorder block, rounded to two decimals.

| \(d\) | \(\sigma/J=2.309\) | 6 | 12 |
|---:|---:|---:|---:|
|3|1.37 (.04)|1.55 (.07)|1.69 (.10)|
|5|2.17 (.04)|2.68 (.06)|3.55 (.32)|
|8|3.03 (.05)|3.85 (.15)|5.98 (.57)|
|12|3.96 (.07)|3.60 (.46)|5.83 (.36)|
|16|4.68 (.12)|7.06 (.66)|4.94 (.61)|
|24|5.91 (.29)|4.73 (.80)|7.26 (.53)|
|32|8.00 (.60)|4.56 (.86)|below numerical resolution|

![Sampled crossing times and largest disorder-block shares as functions of distance](scratch16/sampled_crossings.png)

There are 32 independent Gaussian chains of length 1024 at each disorder, open ends, \(J=1\), 93 launch sites \(128,136,\ldots,864\) per chain. Roots in a single chain are correlated. The tridiagonal eigensolver computes the half-line projection Gram matrix; summing its off-diagonal entries against both launch coefficients and the sinc of the exact numerical gap gives the ordinary average. The diagonal gives the plateau. The grid is \(-1,-0.75,\ldots,21\) in \(\log(JT)\). The retained launch coefficients exceed \(10^{-14}/\sqrt{1024}\) in modulus; the discarded launch vector has norm at most \(10^{-14}\). Pairs with coefficient below \(10^{-29}\) at every tested distance are skipped. These are absolute thresholds and **the smallest relative tail values are unreliable**; there is also no relative-error control for the tridiagonal eigensolver at tiny endpoint components. At \(d=8\) block-resampling 10–90 percentile intervals for the crossing were respectively \([2.96,3.09],[3.56,4.38],[5.76,7.55]\). Resampling covers only variability among the realized blocks.

For a direct scale check at the weakest disorder, fit an intercept and slope against \(d^{1/3},\sqrt d,d\) on the five rounded entries through \(d=16\). The unweighted RMS log-time residuals are 0.020, 0.031, 0.162 respectively. At disorders 6 and 12 even the \(d=8\) plateau has a largest-block share of 15% and 57%. The reversals of the sampled half-plateau times with increasing distance and the bootstrap intervals in results.txt limit what can be inferred. No sampled exponent enters the time bounds.

Commands from the project root (three single-threaded jobs may also be run sequentially):
~~~sh
for w in 2.309 6 12; do
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch16/sample.py "$w"
done
OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch16/analyze.py
OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch16/check_exact.py
OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch16/plot_samples.py
~~~

The three run*.npz files hold chain-level numerator and denominator arrays, the grid and the distances. The seeds and interpolation rule are in the two scripts.

## 10. What failed and what is there instead

1. **The \(2Mh\ell\) chain base is refuted.** Both signed-ratio sheets contribute, and the soft width in each is \(K_0(h^2)=2\ell+\log2-\gamma+O(h^2)\) with error at most \(h^2/2\) (§4.5). The resulting base is \(4Mh\ell\) to leading order. The upper proof needs the common energy in every factor. Bounding the \(n+1\) densities independently by their maxima loses the transfer norm. Splitting the Gaussian convolution into identical square roots makes every energy shift a unitary between compact factors.
2. **The centered tilted displacement does not suffice for the time law.** The proof of (15) pays a polynomial for marking, cutting the box, and controlling omitted spectral rows. Balancing that polynomial against a Gaussian radial tail incurs the logarithm in (15). On the early side (19) bypasses signed rows by a positive resolvent bound, but its confinement penalty must still overcome that polynomial floor. Removing both logarithms requires control under the normalized marked measure. A small gap alone cannot imply cancellation because the sign and total endpoint product in the nearby spectral subspace appear in g-marked (a). Neither a signed drift of the critical transfer nor the ordinary Lyapunov exponent accounts for a linear log time.
3. **Target D.** In two dimensions the Schur complement of the exterior on a straight segment has entries \(h^2 A_{\rm seg,ext}G_{\rm ext}A_{\rm ext,seg}\) linking distinct segment sites and modifying internal diagonals. Already the three-edge excursion above an adjacent pair contributes to a link upon elimination. There are also landings at transverse displacements. Thus the exact two independent endpoint shifts in (4), the scalar ratio recursion in (5), the cyclic sign sum in (16), and the independent half-line recursion (20) all lose their premises. The one-component forcing estimate in §6 relies on scalar second-order propagation and a determinant-one two-dimensional frame. Contact cutting on the lattice exposes a boundary of increasing rank. Rank-one averaging at the source, Minami's bound, Duhamel and the marked spectral row still apply.
4. **Quantitative lattice targets.** For the same late-time argument it would suffice on boxes of radius \(L=\lceil(1+32/r)d^2\rceil\) to prove a plateau floor \(c b^d d^{-p}\) and an upper absolute-correlator tail \(C(1+n)^p b^n\) with \(0<b<1\), plus an estimate that the squared-mark mass for landings \(x_1\ge d\) where \( |u_j(0)u_j(x)|< e^{-H}\) or the spectral distance to a *different* level is \(<e^{-H}\) is \(o(Q_d(\infty)/N^2)\) at \(H=C_h\sqrt{d\log(d+1)}\). Here \(N\) is the box volume; uniform dynamic and static truncation errors must be \(o(Q_d(\infty))\) at the observation time. Equations (13)–(14) prove sufficiency with good-row error \(e^{2H}/S\). Spectral projection estimates restricted to levels with significant absolute endpoint product could weaken this gap condition. For a full limiting profile a sufficient estimate is the marked-row comparison in b-criteria (b) or its positive-width counterpart (22) with the full lattice resolvent. No such fixed-\(h\) estimate on the square lattice is obtained from the chain constants.

## 11. What to do next

1. **60% subjective** that a sharp fixed-\(h\) bound \( \log(JT_f)=O_h(\sqrt d)\) for each fixed fraction can be obtained by conditioning the critical angular walk on both endpoints and using both exteriors only at the two boundary steps. A joint local limit bound for the marked radial minimum and endpoint norm could remove the polynomial loss in the tail estimate (11).
2. **50% subjective** that (22) holds with the Brownian-bridge range for every sufficiently small fixed \(h\). A precise first test is its moving-\(\eta\) integral at the median value \(F(\xi)=1/2\), for all fixed factors \(u>0\). Existing tilted CLTs control neither the \(\eta\)-dependent product nor the ordinary fraction at that scale. The positive kernel in (20) permits deterministic or importance-weighted investigations beyond the distances at which direct sampling measures a few exceptional chains.
3. **25% subjective** that the identical fixed-disorder time profile transfers to the square lattice at sufficiently small \(h\). The chain results prove no such statement. Controlling exterior-induced transverse couplings in the normalized plateau measure would be a prerequisite for this route.

**Sources and reading level.** Project sources used at proof level are the accepted or checked nodes cited by ID above, in particular g-path and g-clt (REPORT7/REVIEW7), w-congruence, w-upper, w-retained and w-window (REPORT9/REVIEW9), and b-inputs (including REVIEW10b). The comparison with b-bracket and b-chain uses their statements. For literature orientation, the abstract of Macera, *Non-Lyapunov annealed decay for 1d Anderson eigenfunctions*, arXiv:2307.07626, concerns the distinction between typical and annealed rates. The abstract of Texier, *Fluctuations of the product of random matrices and generalized Lyapunov exponent*, arXiv:1907.08512, concerns tilted transfer products. Neither abstract supplies an input to (1), (15) or (22). [Macera](https://arxiv.org/abs/2307.07626) · [Texier](https://arxiv.org/abs/1907.08512)
