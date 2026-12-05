# Open Gaussian strips at fixed disorder

## 1. Summary

1. **PROVED.** On the open strip, for every fixed integer \(W\ge1\), every \(h>0\), and every launch row, the plateau rate is \(r_W(h)=-\log\Lambda>0\), where \(\Lambda=\max_{|E|\le K_0}\lambda(E)\), \(K_0\) is given in §9.6, and \(\lambda(E)\) is the top eigenvalue of (20). The state is an isotropic \((W-1)\)-plane with a line in its two-dimensional symplectic quotient. At positive Abel energy width a matrix Riccati transfer gives (2). Taking distance to infinity first gives \(\lim_{\eta\downarrow0}r_W^{\rm A}(h,\eta)=r_W(h)\), by (39).
2. **PROVED.** The full plateau is bounded between \(F_d=c_h B_h^{-2d}\) and \(Ue^{-\beta d}\), with (9)–(11) giving all constants. At optimal exponential base the finite-box floor (38) loses only a polynomial in \(d\) for fixed \(W,h\). The upper confinement constants (10) and the elementary floor (11) are width-independent at \(\sigma/J\ge11.85\). At other strip disorders (7) specifies the positive confinement constant by Gaussian integrals and a series with tail at most \(2^{-N}\).
3. **PROVED.** In the box of longitudinal radius \(d^2\), choose a remote landing and a level with probability proportional to the annealed squared endpoint product. Its nearest-level spacing in disorder units obeys \(e^{-d^\gamma}<\Delta_j<e^{-d^\alpha}\) with probability tending to one for every \(0<\alpha<1/2<\gamma\). The exceptional probability beats every fixed inverse power. Equation (44) gives explicit bounds within square roots of logarithms. This applies also to the two-row strip.
4. **PROVED.** For \(0<f<1\) and every fixed strip the first ordinary-window crossing satisfies (14), in particular \(\liminf JT_f/d\ge1/(\mathrm e B_h)\). For every \(\gamma>1/2\), the fraction converges uniformly to one on \(\log(\sigma T)\ge d^\gamma\), by (35)–(38); (44) sharpens the sufficient log horizon to order \(\sqrt{d\log d}\). Thus \(\limsup \log\log(JT_f)/\log d\le1/2\). Section 13.4 gives an explicit diverging width schedule for this upper bound. Its growth relative to \(\log d\) is unknown.
5. **PROVED.** At \(\sigma/J\ge11.85\), (14) also holds on the square lattice and uniformly in arbitrary strip widths. With the nearest transverse boundary at least \(L\) from the source, the strip and lattice plateau difference is \(\le2C e^{-\beta L/8}\); their ordinary-window probability difference is \(\le A e^{-\beta L/16}\) uniformly in time. Equation (16) gives relative precision at linear width. For \(\ell\ge e^{10000}\), the strip rate differs from either lattice plateau envelope or its zero-width Abel rate by at most \((2000(\log\ell)^2+16)/\sqrt\ell\), by (17).
6. **REFUTED.** The unweighted stationary transfer (5) has norm and spectral radius exactly one although the plateau decays exponentially. Boundedness of one marked trajectory also fails to control the full transfer or a level gap deterministically on the ladder. Section 8 gives the spectator growth factor \((3+\sqrt5)/2\) and a separate gap \(2(\sqrt{h^2+\varepsilon^2}-h)\).
7. **PROVED MODULO (43); CONJECTURE** (60% subjective for all fixed \(W\ge2,h>0\)). The matching lower first-crossing exponent \(1/2\) follows if the signed matrix element (43) vanishes after plateau normalization. The gap law alone does not establish that estimate. Monotonicity and the iterated \(W\to\infty\) limit of \(r_W\) remain open, as do a positive lower power or an upper power below one for the lattice log time.

## 2. Notation

We use the dictionary, including \(h=J/\sigma\), \(M=(2\pi)^{-1/2}\), the standard normal density \(\rho\), and the convention that a bar denotes the ordinary average from zero.

| Local notation | Meaning |
|---|---|
| \(S_W,\ a,\ A_\perp\) | \(\mathbb Z\times[1,W]\) with integer rows and open boundary, launch \(o=(0,a)\), adjacency of the path on the \(W\) rows. |
| \(u,S\) | Dimensionless running time \(\sigma t\) and horizon \(\sigma T\); \(JT=hS\). |
| \(P_d,\ Q_{W,d},\ f_{W,d}\) | The plateau \(Q_{W,d}(\infty)\), instantaneous probability in columns \(\ge d\), and \(\bar Q_{W,d}(T)/P_d\). Suppress \(W\) or write “lat” when the geometry is specified. |
| \(\eta,\ z\) | Abel energy width, \(z=E+i\eta\); Abel time density \(2\eta e^{-2\eta u}\). \(W\) always counts rows. |
| \(D(v), D_z(v)\) | \(\operatorname{diag}(v)-hA_\perp\) and \((D(v)-zI)/h\); each fresh \(v\) has \(W\) independent standard normal entries. |
| \(^{*},\ ^t,\ \|\cdot\|_F,\ m(T|L)\) | Adjoint, transpose, Frobenius norm, and least stretch on the unit sphere of \(L\). Other matrix norms are Euclidean operator norms. |
| \(r_{W,-},r_{W,+}\) | Liminf and limsup of \(-\log P_d/d\), with launch row held fixed. |

All Hamiltonians and resolvents below are in \(\sigma\)-units. A finite longitudinal box of a strip has its full transverse cross section unless explicitly intersected with a square. All PROVED labels concern the proofs in this report, pending review.

## 3. A top eigenvalue at positive Abel width

**Statement.** On the compact space \(\mathcal X_\eta=\{X=X^t,\ \Im X\succeq0,\ \|X\|\le h/\eta\}\), take continuous Hermitian matrix fields with the uniform operator norm. Set
\[
 A=(D_z(v)-X)^{-1},\qquad
 (\mathcal L_E H)(X)=\int A H(A) A^*\,\prod_{j=1}^W\rho(v_j)\,dv_j . \tag{1}
\]
Its spectral radius \(\lambda_W(E,\eta)>0\) is an eigenvalue with a nonzero positive semidefinite eigenfield. The positive-width formula in Summary 1 holds and, putting \(a_\eta=\log(1+\eta/(8h))\),
\[
 2a_\eta\le r_W^{\rm A}(h,\eta)\le
 2\operatorname{arsinh}\!\left(\sqrt{1+(2h+\eta)^2+\eta^2}/(2h)\right). \tag{2}
\]

⟨1⟩1. **The transfer iterates compute a two-end transmission.** In a bare \(n\)-column slab \([1,n]\), load the rightmost diagonal block by adding \(-hX\). Its inverse at \(z\) exists and has norm \(\le1/\eta\), by the imaginary part inequality. Write \(P_n(X)=hG^X_{n,1}\). Generating columns from right to left, the solution satisfies \(\psi_j=A_j\psi_{j-1}\), \(A_j=(D_z(v_j)-A_{j+1})^{-1}\), \(A_{n+1}=X\). Thus \(P_n=A_n A_{n-1}\cdots A_1\) (the source on column 1 is \(h\psi_0\)). Each \(A_j\in\mathcal X_\eta\), by symmetry, the inverse imaginary part identity and the norm bound. Independent columns give \(\mathcal L_E^n I(X)=\mathbb E[P_n(X)P_n(X)^*]\). Bounded convergence gives continuity and positivity of (1). Write \(a_n(E)=\|\mathcal L_E^n I\|_\infty\); this equals the real ordered-space operator norm by \(-I\preceq H\preceq I\) in its unit ball. The complexification gives the same exponential growth (a factor at most two by real and imaginary parts).

⟨1⟩2. **The outer load costs a constant.** Set \(B=1+(h/\eta)^2,\ D_B=1+2(h/\eta)^2\) and \(b_n(E)=\mathbb E\|P_n(0)\|_F^2\). The resolvent identity gives \(P_n(X)=(I+hG^X_{n,n}(X-Y))P_n(Y)\) and the reverse with \(X,Y\) exchanged. Thus either Frobenius norm is at most \(D_B\) times the other, at most \(B\) if one load is zero. In particular
\[
 b_n/W\le a_n\le B^2 b_n,\quad
 a_n\le W D_B^2\|\mathcal L_E^n I(X)\|,\quad
 \|\mathcal L_E^n I(X)-\mathcal L_E^n I(Y)\|
 \le(1+D_B)(h/\eta) W a_n\|X-Y\|.
\]
For the last inequality subtract the two products, factor each difference once and use \(\mathbb E\|P_n(Y)\|_F^2\le W a_n\). The first two inequalities follow by taking traces and the supremum. Submultiplication gives \(\lim a_n^{1/n}=\inf_n a_n^{1/n}=\lambda_W\) by division into blocks (including the \(n=0\) remainder). This is the spectral radius formula for a bounded operator.

⟨1⟩3. **The rate is finite and an eigenfield exists.** Put \(q_E=h^{-1}\sqrt{1+(2h+|E|)^2+\eta^2}\), \(k_E=(q_E+\sqrt{q_E^2+4})/2\). Generate \(u_0=0,u_1=e_a,\ u_{j+1}=D_z(v_j)u_j-u_{j-1}\) forward. Conditioning on previous columns gives \(\mathbb E\|D_z(v_j)u_j\|^2\le q_E^2\mathbb E\|u_j\|^2\) by independence and unit variance. Minkowski and \(k_E^2=q_E k_E+1\) give \((\mathbb E\|u_{n+1}\|^2)^{1/2}\le k_E^n\). Applying the bare slab operator minus \(z\) gives only the last-column source \(h u_{n+1}\); transpose symmetry and Cauchy–Schwarz give \(b_n\ge k_E^{-2n}\). Thus \(\lambda_W\ge k_E^{-2}\). For \(t>\lambda_W\) form \(H_t=\sum_{n\ge0}t^{-n-1}\mathcal L_E^n I\). Its trace at zero is at least \(B^{-2}\sum_{n\ge0}t^{-n-1}a_n\ge B^{-2}/(t-\lambda_W)\). The Lipschitz bound in step 2 divided by \(\|H_t\|_\infty\) is uniformly bounded, since \(\sum t^{-n-1}a_n\le B^2 W\|H_t\|_\infty\). Compactness of \(\mathcal X_\eta\) and finite matrix dimension give a uniformly convergent subsequence of \(H_t/\|H_t\|_\infty\) as \(t\downarrow\lambda_W\). Its limit is positive, of norm one, and (1) takes it to \(\lambda_W\) times itself by the resolvent series identity.

⟨1⟩4. **Reduction from a single launch site to the slab.** For \(d\ge2\) put \(n=d-1\). Cut between columns 1 and 2. In the detached right lead let \(H_R\) map a source on column 2 by its resolvent into columns \(\ge d\). At each energy,
\[
 B^{-2}b_n/h^2\ \le\ \mathbb E\|H_R\|_F^2\ \le\ B^3 b_n/h^2. \tag{3}
\]
Indeed use the right surface \(X=hG^{[d+1,\infty)}_{d+1,d+1}\) to load \([2,d]\); step 2 applies at zero and this load pointwise, without an independence requirement. The solution beyond \(d\) is the detached lead resolvent applied to \(h\) times its value at \(d\). Adding its squared norm costs at most \(B\).

⟨2⟩1. Eliminate the lead on \((-\infty,0]\) and the lead on \([2,\infty)\) onto column 1. Write \(U_0\) and \(U_2\) for their detached surface resolvents. With \(g=U_0e_a\), \(y=(D(v_1)-z-h^2 U_0-h^2 U_2)^{-1}g\), the full response on the observed tail is \(h^2 H_R y\), by the block equations. Always \(\|g\|\le1/\eta,\ \|y\|\le1/\eta^2\).

⟨2⟩2. Here is an explicit row-selection lower bound. Set
\[
 b=\frac{\min(1,h,\eta)^{W-1}}{(2h+\eta+1)^W},\quad
 \delta=\min(1,b\eta^2/4),\quad
 V=2+2h+h^2/\eta+ h^2/\delta,\quad K=2+2h+\eta+2h^2/\eta .
\]
Require all column \(-1\) potentials in \([E+V,E+V+1]\) and all column 0 potentials in \([E-\delta,E+\delta]\). The surface on \(-1\) has norm \(\le\delta/h^2\) by taking the real part of its inverse, using the norm \(1/\eta\) on the farther lead. The bare matrix \((-hA_\perp-i\eta)^{-1}e_a\) has every entry of modulus at least \(b\). Indeed the endpoint minor between rows \(j,a\) factors into \(h^{|j-a|}\) and the determinants of the two exterior tridiagonal blocks (expand along the unique chain of off-diagonals between the deleted indices). Their combined size is \(W-1-|j-a|\); each singular value of either block is at least \(\eta\), and the full determinant is at most \((2h+\eta)^W\) in modulus. The inverse identity then bounds the norm change by \(2\delta/\eta^2\le b/2\). Hence \(|g_j|\ge b/2\) for every \(j\).

⟨2⟩3. Choose \(j\) maximizing \(\|H_R e_j\|\) using the right lead alone. Set \(b_1=b/(4K)\) and
\[
 L_1=1+(1/\eta+K/\eta^2)\max(4K/b,\ 2\sqrt W/b_1).
\]
Require column 1 entries in \([E,E+1]\) at \(j\), in \([E+L_1,E+L_1+1]\) elsewhere. The equation for \(y\) has coefficient \(L_1(I-e_je_j^*)+D'\) with \(\|D'\|\le K\). Project off \(j\) to get \(\|y_{\ne j}\|\le(1/\eta+K/\eta^2)/L_1\). The \(j\) equation gives \(|y_j|\ge b/(2K)-\|y_{\ne j}\|\ge b_1\). Consequently \(\|H_R y\|\ge b_1\|H_R\|_F/(2\sqrt W)\). Conditional on the right lead, the three column events have probability
\[
 p(E)=p_{V,1}^{\,W} p_{-\delta,2\delta}^{\,W} p_{0,1} p_{L_1,1}^{\,W-1},
 \qquad p_{v,l}=\int_{E+v}^{E+v+l}\rho(s)\,ds .
\]
Thus the full expected squared resolvent tail is between \(h^4 p(E)b_1^2/(4W)\) and \(h^4/\eta^4\) times \(\mathbb E\|H_R\|_F^2\). In particular there is no unexplained launch-row equivalence at an open edge.

⟨1⟩5. **Energy integration selects the maximum.** Plancherel of the Laplace transform gives the Abel probability by integrating the expected squared tail against \(\eta\,dE/\pi\). Each \(a_n(E)\) is continuous by the resolvent identity uniformly on \(\mathcal X_\eta\) (the identity applies to the whole loaded slab). It tends to zero at infinity by step 2 and dominated convergence for the finite bare slab. Also \(\int a_n\,dE\le B^2\pi W h^2/\eta\), since the total squared resolvent norm integrated for each unit source is \(\pi/\eta\). The infimum of \(a_n^{1/n}\) is upper semicontinuous and achieves a positive maximum \(\lambda_*\). For \(t>\lambda_*\), each point of the energy line compactified by infinity has a neighborhood and an integer \(m\ge1\) with \(a_m<t^m\) throughout. Take a finite subcover and the product \(k\) of its lengths. Then \(a_k\le t^k\) everywhere. Write \(n=jk+r,\ 1\le r\le k\), integrate \(a_n\le t^{jk}a_r\), and use (3) and the upper single-source bound. This proves an upper root bound \(\lambda_*\). At a maximizer \(E_*\), the bare \(b_n(E_*+s)\) is the Gaussian integral for \(b_n(E_*)\) after shifting all \(nW\) potentials by a common \(s\) in their density. Pairing \(s,-s\) gives a cosh at least one, so \(\int_{-1/n}^{1/n} b_n(E_*+s)\,ds\ge(2/n)e^{-W/(2n)} b_n(E_*)\). On this interval \(p(E)\) has a positive explicit lower bound by replacing each \(p_{v,l}\) by \(lM\exp[-(|E_*|+1+|v|+l)^2/2]\). Equations (3) and step 2 give the matching lower root bound. Finally the weighted evolution argument of the accepted node a-slab (conjugate by the truncated horizontal distance times \(a_\eta\); the hopping change has norm at most \(\eta/2\)) gives \(Q_d^{\rm A}\le2e^{-2a_\eta d}\) on this graph. Step 3 at \(E=0\) gives even the upper rate bound \(2\log k_0\), implying (2). Hölder and positivity of the Laplace integral give concavity and monotonicity of the limiting rate in \(\eta\), as in a-width (a); the factor \(2\eta\) disappears on division of the logarithm by \(d\). Thus \(r_{W,0}^{\rm A}=\inf_{\eta>0}r_W^{\rm A}\) exists.

## 4. The plateau transfer and its norm

**Statement.** For Lebesgue-a.e. \(E\) there is a stationary real right-lead law \(\pi_E\) on pairs \((A,F)\), \(A=A^t,\ F\succ0\). Its recursion, including at a complex energy when adjoints are used in \(F\), is
\[
 A'=(D_z(v)-A)^{-1},\qquad F'=A'^*(I+F)A'. \tag{4}
\]
For \(z=E\), define the operator on essentially bounded Hermitian fields on this law by
\[
 (\mathcal K_E H)(A,F)=\mathbb E_v[J H(A',F')J^*],
 \qquad J=F^{1/2}A'F'^{-1/2}. \tag{5}
\]
There is an explicit terminal positive field \(H_E\) of trace at most \(M\), defined below, such that
\[
 P_d=\int_{\mathbb R}\int \operatorname{tr}[(\mathcal K_E^{\,d-1}H_E)(A,F)]\,d\pi_E\,dE,\qquad
 \|\mathcal K_E^m\|_{\infty\to\infty}=1\quad(m\ge1). \tag{6}
\]

⟨1⟩1. **Half-strip boundary solutions.** Start just before the right half-strip at column \(j\), with prescribed value \(c\) on column \(j-1\). At \(z\) in the upper half-plane its unique square-summable continuation is the detached resolvent applied to \(h c\) supported on column \(j\). Denote its value there by \(A_j c\), and its entire squared norm by \(c^* F_j c\). Block elimination gives (4) with unprimed state at \(j+1\), primed state at \(j\). In particular \(\Im A_j=(\eta/h)F_j\). The left lead has its own independent copy. These laws depend on \(E,h,W,\eta\); the real ones below have \(\eta=0\).

⟨1⟩2. **Real boundary solutions exist for a.e. energy.** We use the multiplicative ergodic theorem for the i.i.d. symplectic matrices \(T_E(v)=\left(\begin{smallmatrix}D_E(v)&-I\\I&0\end{smallmatrix}\right)\), and Macera–Sodin, Corollary 3.2 and the discussion preceding Theorem 1. In their convention divide the equation by \(-h\), so the hopping is \(I\) and the diagonal random block is \(-D(v)/h\). The hopping support is the identity, all norm moments exist, diagonal variations contain every coordinate projector, and invariance under the diagonal variations requires a common invariant subspace to be coordinate. The connected transverse path preserves no proper nonempty coordinate subset. Two supported blocks differ by rank one. These verify their assumptions (A)–(C), including for \(W=1\). There are \(W\) strictly negative and \(W\) strictly positive exponents at each deterministic energy. The stable subspace gives \(W\) independent square-summable continuations. By Fubini this holds at almost every energy in almost every sample for all the countably many leads. Projection of the stable subspace to the boundary value \(c\) is injective except at eigenvalues of the Dirichlet half-strip; its point spectrum is countable by separability. The projection is then bijective. The real solution is the norm limit of the positive-height solution: if \((H_{\rm lead}-E)\psi=h\delta_j c\), apply the spectral multiplier \((x-E)/(x-E-i\eta)\) to \(\psi\); it is bounded by one and tends to one off the non-atomic singleton \(E\) of this operator. Thus the limits \(A_j,F_j\) exist and satisfy (4); symmetry follows by limit. At deterministic \(E\) for which the construction holds almost surely, the next fresh diagonal has a density and the determinant of \(D_E(v)-A\) is a polynomial with nonzero top monomial. It is invertible almost surely, so \(F'\succ0\). Translation gives the stationary law in (6). The same proof works with the axis reversed. No value of a Lyapunov exponent is inserted into (6).

⟨1⟩3. **A single Gaussian integration produces the terminal field.** In column 0 write \(b=[1,W]\setminus\{a\}\), and assemble
\[
 D_0^{(0)}=\operatorname{diag}(v_0\text{ with }v_{0a}=0)-hA_\perp-zI-h(A_{\rm left}+A_1).
\]
Put \(c_a=1,\ c_b=-(D_{0,bb}^{(0)})^{-1}D_{0,ba}^{(0)}\), \(\xi=-(D_0^{(0)}c)_a\); omit the empty subblock. At positive height the compressed matrix has strictly negative imaginary part. In the real formula it is invertible off a null set: a null vector, continued into both leads, would be a nonzero eigenvector on the graph with site \(o\) deleted at energy \(E\); that operator also has countable point spectrum. Set \(N=c^*(I+F_{\rm left}+F_1)c\). The root-normalized solution has column 0 equal to \(c\), squared full norm \(N\), and its full resolvent column is this solution divided by \(v_{0a}-\xi\). The resolvent imaginary part identity (or the inner product of the forced equation with this solution) gives \(\Im\xi=\eta N\). Accordingly, integrating \(\eta/\pi\) times the squared tail over \(v_{0a}\) gives \((\operatorname{Pois}_{\eta N}*\rho)(\Re\xi)\) times the tail fraction of that solution, as in s-remainder (c). At zero height the density becomes \(\rho(\xi)\). In (5) take
\[
 H_E(A,F)=\mathbb E_{\rm left,\,v_{0b}}
 \left[\rho(\xi)\,\frac{F^{1/2}c c^*F^{1/2}}{c^*(I+F_{\rm left}+F)c}\right],
\]
where \((A_1,F_1)=(A,F)\). The trace bound is immediate.

⟨1⟩4. **Propagation of the observed tail.** At column \(d\) the quadratic form for the entire observed lead, acting on column \(d-1\), is \(Y=F_d\). Prepending a column transforms the tagged form by \(Y'=A'^*Y A'\), whereas the full norm obeys (4). In coordinates \(Y=F^{1/2} Z F^{1/2}\), this is \(Z'=J^* Z J\). Pairing in trace with the terminal field and averaging the \(d-1\) independent columns gives (6), starting with \(Z=I\). The same construction at \(\eta>0\), substituting the Poisson-smoothed density just derived, gives exactly \(Q_{W,d}^{\rm A}(\eta)\). Passing to the real integrand is legitimate on compact energy intervals by the bound \(M\) after root averaging and steps 2–3. The integrand outside a compact interval is bounded in integral by the expected Poisson-smoothed root spectral measure there (sum over all landing sites). This family is tight as \(\eta\downarrow0\), since it is the convolution of a fixed probability measure with the Poisson approximate identity. Theorem 1 of Macera–Sodin gives pure point spectrum on the full fixed strip. Approximate the initial vector in norm by finite sums of its eigenprojections; the error in a projection probability is at most twice the norm error for a truncated vector of norm \(\le1\). Both time kernels kill unequal frequencies in the limit, giving the same plateau for the half-plane. Dominated convergence handles disorder. This proves the integral identity without interchanging large distance and zero height.

⟨1⟩5. **The stationary norm is critical even at strong disorder.** The singular values of \(J\) are the square roots of the eigenvalues of \(F(I+F)^{-1}\), by substituting (4) into \(JJ^*\). Thus \(\mathcal K_E\) is a contraction. For every \(t>0\), the state set \(F\succeq t(I+A^*A)\) has positive \(\pi_E\)-mass. Here are quantitative details. Set \(C_0=4/\sin(\pi/(W+1))\), \(k=\lceil2\mathrm e^2 C_0^2 t\rceil+1\). On the first \(k\) columns require \(|v_{ij}-E|\le h/(k C_0)\), an event of probability \((\int_{E-h/(k C_0)}^{E+h/(k C_0)}\rho)^{Wk}>0\). At constant \(v_{ij}=E\) the transfer splits in the transverse sine basis into determinant-one matrices with trace \(-2\cos(l\pi/(W+1))\); each entry of each nonnegative power is bounded by \(1/\sin(\pi/(W+1))\), by the sine solution of the scalar recursion. All powers have norm at most \(C_0\). On the event, product expansion by the perturbed factors bounds each product of length \(j\le k\) by \(C_0(1+1/k)^j\le \mathrm e C_0\). A real symplectic product has the same norm as its inverse, by the symplectic identity and the orthogonal complex structure. Each pair \((u_{j+1},u_j)\), \(1\le j\le k\), thus has squared norm at least \(\|(A_1 c,c)\|^2/(\mathrm e C_0)^2\). The sum of their squared norms is bounded by \(2c^*F_1 c\). This proves the assertion independently of the remote boundary.

⟨1⟩6. **Large norm states persist for any fixed number of fresh columns with high probability.** If \(F\succeq t(I+A^*A)\), then \(F'\succeq[t/(2+\|D_E(v)\|^2)](I+A'^*A')\): use \(u=D_E(v) A'u-AA'u\) and Cauchy–Schwarz on the pair \((A'u,AA'u)\). For \(m\) fresh columns bounded by \(\|D_E(v)\|\le K\), all the \(m\) conjugating matrices have squared least singular value at least \(s/(1+s)\), \(s=t/(2+K^2)^m\). Hence on the positive-mass starting set the image of \(I\) under \(\mathcal K_E^m\) dominates \(I [s/(1+s)]^m\Pr\{\|D_E(v)\|\le K\}^m\). Take \(t\to\infty\) and then \(K\to\infty\) to obtain the norm in (6). Stationarity makes (5) well-defined modulo null sets. In particular removing unrealizable boundary states from the state space does not fix this spectral-radius obstruction.

## 5. All-disorder effective envelopes

**Statement.** Equations (9)–(11) give exponential upper and lower bounds before taking spatial rates. The non-elementary constant in the all-disorder upper bound is given by the following convergent formula. Put \(E_0=5+12h\), \(D=5+(E_0+W)/h\); for \(n\ge16\) put \(p_n=n^{-1/2}\), and set
\[
 I_n=\max_{|E|\le E_0,\ L\in{\rm Lag}(W)}
 \int m(T_E(v_n)\cdots T_E(v_1)|L)^{-p_n}\prod_{ij}\rho(v_{ij})\,dv_{ij},
 \quad
 g=\sum_{n\ge16}2^{-n}(1/2-I_n)_+,\quad
 N_0=16+\lceil\log_2(4/g)\rceil . \tag{7}
\]
The real Lagrangian Grassmannian consists of \(W\)-planes on which the symplectic form vanishes. No unspecified large-deviation constant occurs on the right of (7).

⟨1⟩1. **The formula has positive denominator and a certified block.** At every step the norm and inverse norm are \(\le 3+(E_0+\max_i|v_i|)/h+1\) on this energy interval: the clean off-diagonal transfer is orthogonal and \(\|A_\perp\|\le2\). Its expected upper bound is \(\le D\). This dominates any negative stretch by the product of single-step bounds and proves continuity of the integrals in \(E,L\) by dominated convergence. The maximum exists. In the full text of Macera–Sodin, Proposition 3.3, (28), the probability that \(n^{-1}\log m(T_n\cdots T_1|L)\) differs from the least positive Lyapunov exponent by at least \(\epsilon\) decays exponentially, uniformly for deterministic \(L\) and energies in this compact interval. The strip hypotheses were checked in §4.2; the Lyapunov exponents are continuous and strictly positive there (their §1.1 and Corollary 3.2). Take \(\epsilon\) half the compact minimum. On the good event the integrand is at most \(e^{-\epsilon\sqrt n}\). On the exceptional event use Cauchy–Schwarz and the concavity bound \(\mathbb E\|T\|^{2p_n}\le D^{2p_n}\); the multiplier on the square root of the exceptional probability is at most \(D^{\sqrt n}\). Consequently \(I_n\to0\), and \(g>0\). This use of that theorem proves termination only. The series tail after \(n=N\) is \(\le2^{-N}\). At least one \(16\le n\le N_0\) satisfies \(I_n<1/2\), since the entire remaining tail is \(<g\).

For effective evaluation, all integrals in any finite prefix are over \(nW\) independent Gaussians. Truncating at \(\max |v_{ij}|\le R\) costs at most \(D^{np_n}(2nW e^{-R^2/2})^{1/2}\) by the same Cauchy–Schwarz bound. On a truncated cube, compact semialgebraic frames \(U^tU=I,\ U^t\mathbb J U=0\) represent all the planes, where \(\mathbb J=\left(\begin{smallmatrix}0&-I\\I&0\end{smallmatrix}\right)\). Bounded continuous integrands away from zero singular value can be enclosed by box subdivision (on the cube the least singular value is at least \([4+(E_0+R)/h]^{-n}\)). One may use any certified positive lower bound for \(g\) in (7), obtained by refining finite prefixes with the displayed tail; no decision of equality at a rounding threshold is necessary.

⟨1⟩2. **A backward solution sees independent stretch blocks.** In any finite longitudinal interval containing 0, delete \(o\) and put \(u_o=1,\ u_{\ne o}=w=(H^{(o)}-E)^{-1}h\mathbf1_{\rm neigh(o)}\), as in s-remainder (c). At real deterministic \(E\) the finite inverses exist almost surely by the nonzero determinant polynomial. For \(j>0\), \((u_j,u_{j+1})\) belongs to a Lagrangian plane generated by propagating the right Dirichlet boundary condition backwards using only columns \(>j\); subscripts here denote entire columns, and the missing neighbor at the end is zero. Propagate this pair to \((u_0,u_1)\) with the \(j\) fresh columns \(j,\ldots,1\), satisfying the homogeneous equation there. Their backward maps in this ordering have exactly the displayed form \(T_E\). Write \(m_j\) for the least stretch on the incoming plane. At a certified length \(n\le N_0\) of step 1, use \(p=p_n,\ s=p/2\) in this paragraph. Successive block least stretches multiply as lower bounds, since each outgoing plane is the incoming plane of the next independent block. The leftover fewer than \(n\) factors cost at most \(D^{N_0}\). Therefore
\[
 \mathbb E m_j^{-p}\le 2D^{N_0} e^{-j\log(2)/N_0},\qquad
 \|u_j\|\le m_j^{-1}\|(u_0,u_1)\|. \tag{8}
\]
For \(j<0\) start at the left boundary in the ordering \((u_j,u_{j-1})\), propagate through \(j,\ldots,-1\), and end at \((u_0,u_{-1})\); (8) holds with \(|j|\).

⟨1⟩3. **Local factors cost a bounded moment.** On the root-deleted graph, any real inverse entry has \(p\)-moment at most 6. Condition on the diagonal difference at two distinct selected sites and all other sites. Their common Gaussian mean with variance \(1/2\) shifts both eigenvalues of the real symmetric two-site Schur complement by that mean. Integrating each absolute inverse eigenvalue to power \(p\le1/4\) costs \(\le1+2/(\sqrt\pi(1-p))\) by splitting distances at one. Summing both bounds gives less than 6. At coincident sites use the one-site Schur complement. Thus \(\mathbb E\|(u_0,u_{\pm1})\|^p\le 1+48W\max(1,h)\), by subadditivity over the at most \(2W\) entries and the at most four source terms of \(w\). Cauchy–Schwarz in (8) gives per-site \(\mathbb E |w_x|^s\le H e^{-b_0|x_1|}\) on the compact band, where
\[
 b_0=\log(2)/(2N_0),\qquad H=\sqrt{2D^{N_0}(1+48W\max(1,h))}.
\]

⟨1⟩4. **An all-time confinement estimate.** Put \(q=4/(.96\,12^{3/4})<1\), \(k=-\log q\) and
\[
 \begin{split}
 \beta&=\min(b_0,k/2,1),\\
 U&=3\left[4E_0 M W H/(1-e^{-b_0})+
 2M\sqrt{2/k}/(1-q)+2\right].
 \end{split} \tag{9}
\]
Then the expected probability in \(\{|x_1|\ge L\}\) is \(\le U e^{-\beta L}\) for all times, \(L\ge1\). For a band \(I\) put \(Y_s=\sum_{E_j\in I}|u_j(o)|^{2-s}|u_j(x)|^s\). Hölder gives \(Y_s\le1\) for \(0<s<1\). Applying it once more to \((|u_j(o)|^{2-s}|u_j(x)|^s)^{1/(2-s)}(|u_j(x)|^2)^{(1-s)/(2-s)}\) bounds the absolute band amplitude by \(Y_s^{1/(2-s)}(\sum_{E_j\in I}|u_j(x)|^2)^{(1-s)/(2-s)}\). Its square is consequently at most \(Y_s\). The expectation of \(Y_s\) is the root-averaged integral of \(\rho(\Re\xi)|w_x|^s\), by change from the root potential to each marked eigenvalue with Jacobian \(1/|u_j(o)|^2\) (s-rate, proof of (a)). For the central band, sum step 3 over both tails. For \(E_0\le |E|\le E_0+\sqrt{2L}\), use s-energy (c), the cavity \(3/4\)-moment tail \(q^L/(1-q)\) on finite induced graphs: its proof iterates the row inequality over at most four neighbors, and the horizontal tail is contained in the spatial exterior. For the remaining energies use the root spectral mass bound \(2 e^{-L}\) of s-remainder (f). Squaring the sum of the three band amplitudes costs a factor at most three; \(\sqrt{2L}e^{-kL/2}\le\sqrt{2/k}\). This proves (9) uniformly on finite longitudinal boxes. Fixed-time exhaustion (bounded hopping and strong resolvent convergence on the finite-support core) passes it to the full strip.

⟨1⟩5. **Width-free replacement in the certified range.** If \(h\le20/237\), use instead
\[
 s_0=6/7,\ c=2^{-s_0/2}\Gamma((1-s_0)/2)/\sqrt\pi,\quad
 \alpha=ch^{s_0}[1-(1-.5464)(237h/20)^{2(1-s_0)}],\quad \nu=2.693851\alpha ,
\]
\[
 \beta=-\tfrac12\log\nu,\quad
 U=4M(ch^{s_0}/\alpha)\,[4\cdot3^{51}/(1-\nu)](4h+1)+4. \tag{10}
\]
The checked h-certificate gives \(\nu<1\), and h-spatial (c) gives this bound for the **square** exterior at distance \(L\) on each induced finite patch. In particular it holds for a rectangle clipped by either strip edge, as well as a centered square on the lattice. This geometric strengthening and its lack of dependence on \(W\) will matter in §7.

⟨1⟩6. **A floor independent of the number of transverse rows, at every disorder.** Define
\[
 \begin{split}
 K&=6+20h,\quad m=(3/4)\!\int_{5+16h}^{6+16h}\rho(v)\,dv,\quad
 l=1+\max\left(0,\left\lceil k^{-1}\log\frac{2(1+8h)M}{(1-q)m}\right\rceil\right),\\
 w&=m^2/[4(2l+1)^2],\qquad B_h=3+(K+\sqrt{2/\pi})/h,\qquad c_h=w^3/8,\quad F_d=c_h B_h^{-2d}.
 \end{split} \tag{11}
\]
In each sample the root spectral measure has mean \(v_o\) and variance \(\deg(o)h^2\le4h^2\). Chebyshev gives expected mass at least \(m\) on \([5+12h,K]\). Throughout this band s-energy (c) bounds the expected missing diagonal mass outside the radius-\(l\) square by \((1+8h)M q^{l+1}/(1-q)\le m/2\), with the same argument on a clipped strip. More explicitly, on finite boxes use the band-amplitude bound in step 4, exhaust at fixed time for the energy-projected initial vector (deterministic endpoints have mean root mass zero by site averaging), and apply the finite-set Wiener identity inside the square. Band mass is constant in time; at least \(m/2\) survives that inside time average. For a root atom of mass \(m_e>0\) use the orthonormal vectors \(\psi_e=\mathbf1_{\{e\}}(H)\delta_o/\sqrt{m_e}\) in scaled-energy notation. Cauchy–Schwarz and \(\sum_e\|\mathbf1_{B_l}\psi_e\|^4\le(2l+1)^2\) give \(\mathbb E\sum_{e\in I}m_e^2\ge w\).

For every such vector solve the equation at column \(i+1\) for its value at \((i,j)\), successively until the columns reached are \(d\) or \(d+1\). The absolute coefficients are bounded by \((|v_{i+1,j}|+K)/h\) at \((i+1,j)\), by one at each available transverse neighbor there, and by one at \((i+2,j)\). The terminal values are at most \(\|\mathbf1_{x_1\ge d}\psi_e\|\). Along each branch the random diagonal factors are in distinct columns. Summing expected coefficient products bounds the resulting random multiplier \(Z_d\) in expectation by \(B_h^d\), by induction on remaining distance with value one at termination (there are at most two transverse branches). On \(Z_d\le2 B_h^d/w\), whose complement costs at most \(w/2\), one has \(|\psi_e(o)|\le Z_d\|\mathbf1_{x_1\ge d}\psi_e\|\). Since \(\sum_e m_e^2\le1\), multiplying by \(m_e\) and summing squared inequalities gives expected atomic escape at least \(F_d\). This is the directed substitution of s-rate (b), with a tail band supplying its initial mass and open edges deleting terms. In particular it gives the stated floor on every fixed strip at all \(h\), and on the confined lattice. It also bounds the atomic contribution on the lattice at other disorders without asserting full-band localization there.

## 6. Time, box size, and comparison with the Abel rate

**Statement.** Use either (9) on a strip or (10) in its range. In the first case set \(m_0=W\), use \(V_L=[-L,L]\times[1,W]\). In the second set \(m_0=1\), use the launch-centered square of radius \(L\) intersected with the graph. Use
\[
 \begin{split}
 C&=\frac{24[2M(5m_0)^{7/2}+4h\sqrt U]}{(1-e^{-\beta/8})^5},\\
 D_*&= C+4h\sqrt U+M[3m_0(1+16/\beta)]^{7/2}.
 \end{split}
\]
Uniformly in every site projection \(O\), with boxes extended by zero on states launched inside,
\[
 |P^{V_L}(O)-P(O)|\le C e^{-\beta L/8},\qquad
 |\bar Q^{V_L}(O;T)-\bar Q(O;T)|\le4h S\sqrt U\,e^{-\beta L/2},\quad L\ge1. \tag{12}
\]
Hence
\[
 |\bar Q(O;T)-P(O)|\le D_* (1+\log S)^4/S,\qquad S\ge2. \tag{13}
\]
For \(X=\max(0,\log[D_*/((1-f)c_h)])+2d\log B_h\),
\[
 (d!)^{1/d} B_h^{-1}[f c_h(2d+1)]^{1/(2d)}
 \ \le JT_f(d)\le h\, e^{X+8\log(1+X)+16}. \tag{14}
\]

⟨1⟩1. **Dynamic and static comparisons.** With the cut evolution on the right, Duhamel acts only on its inner boundary, at horizontal distance \(L\) for (9), or square distance \(L\) for (10). The cut hopping has norm \(\le4h\) by the degree bound. Cauchy–Schwarz in disorder and the escape estimate give expected state norm difference \(\le4hu\sqrt U e^{-\beta L/2}\). A projection probability changes by at most twice the state distance; averaging proves the second inequality of (12), also against any larger box. The expected absolute ordinary dephasing error on a finite \(N\)-site patch is bounded by \(M N^{7/4}/S\), by the \(N-1\) fixed index cuts in the accepted f-cut (d). At \(S_L=e^{\beta L/4}\) compare the two finite plateaux for sizes \(L,2L\) using the common time average. Since \(N(2L)\le [5m_0(1+L)]^2\), the difference is at most \([2M(5m_0)^{7/2}+4h\sqrt U](1+L)^4e^{-\beta L/4}\). Sum at dyadically growing radii, bounded by the sum over all integers \(j\ge L\), using \((1+j)^4\le24{j+4\choose4}\) and \(e^{-\beta j/4}\le e^{-\beta L/8}e^{-\beta j/8}\). The dyadic limit is the full plateau: compare at \(S_L\) with the full dynamics by the same cut inequality and with the boxed plateau by f-cut. The full ordinary average converges by pure point spectrum (§4 or h-spatial). This proves the first inequality of (12).

⟨1⟩2. **Dephasing and crossing.** At \(L=\lceil(16/\beta)\log S\rceil\) the first error in (12) is \(\le C/S^2\), and the second is \(\le4h\sqrt U/S^7\). The bound on the box size \(N(L)\le [3m_0(1+16/\beta)(1+\log S)]^2\) now gives (13). For the early estimate, cut just before each column \(j=1,\ldots,d\). In the right part the homogeneous evolution is unitary and the source on the first column has norm bounded by \(h\) times the state norm in columns \(\ge j-1\). Starting from the bound one at \(j=0\), time integration inductively gives tail norm \(\le(hu)^d/d!\). The ordinary window is at most \((JT)^{2d}/[(2d+1)(d!)^2]\). At a crossing it is at least \(f F_d\). For the other side insert \(\log S=X+8\log(1+X)+16\) into (13): \(1+\log S\le17(1+X)\), and \(17^4<e^{16}\). Thus the error is strictly smaller than \((1-f)F_d\). Continuity, zero initial escape, and the positive floor give a first crossing. Stirling's formula in (14) gives the lower time bound in Summary 4 and the linear upper bound \(\limsup d^{-1}\log(JT_f)\le2\log B_h\). Equations (9) and (11) also prove \(\beta\le r_{W,-}\le r_{W,+}\le2\log B_h\).

⟨1⟩3. **The zero-width Abel rate bounds the upper plateau envelope.** In an \(N\)-site patch, Cauchy–Schwarz over its distinct spectral phases gives instantaneous probability \(\le NP^{\rm sample}(O)\). Integrate in disorder and Abel time; the instantaneous dynamic cut bound of step 1 has Abel integral at most \(4h\sqrt U\, e^{-\beta L/2}/\eta\). Therefore
\[
 Q^{\rm A}_{W,d}(\eta)\le N(L)[P_d+C e^{-\beta L/8}]
       +(4h/\eta)\sqrt U\,e^{-\beta L/2}.
\]
Take \(L=\lceil(16/\beta)(1+2\log B_h)d\rceil\) and use (11). The extra terms divided by \(P_d\) decay exponentially up to the displayed polynomial. Taking rates then infimizing over \(\eta>0\) gives \(r_{W,+}\le r_{W,0}^{\rm A}\). The upper bound on this last number follows from (2) as \(\eta\downarrow0\). This extends the comparison from a-width (c) to every fixed finite strip at every disorder.

⟨1⟩4. **A moving-height reduction for the first crossing.** Write \(S^{\rm A}_g=\inf\{s>0:Q_d^{\rm A}(1/(2s))\ge gP_d\}\). For every geometry with (11) and the ordinary plateau, and every \(0<f<1\), one has
\[
 S^{\rm A}_{f/\mathrm e}\ \le\ \sigma T_f(d)\
 \le\ 2[1+\log(4/((1-f)F_d))]\,S^{\rm A}_{(1+f)/2}. \tag{15}
\]
Indeed \(Q_d^{\rm A}(1/(2s))\ge e^{-1}\bar Q_d(s/\sigma)\) by restricting to \(u\le s\). In the other direction it equals \(\int_0^\infty v e^{-v}\bar Q_d(vs/\sigma)\,dv\), by Fubini with the ordinary integral inside. For \(v>x\) the averaging weight is \((1+x)e^{-x}\le2e^{-x/2}\). At the \(x\) displayed in the upper bound, this costs strictly less than \((1-f)F_d/2\) in absolute probability. Thus reaching Abel fraction \((1+f)/2\) forces an ordinary crossing by \(xs\). Existence of the Abel crossings follows by continuity and the limits at zero and infinity, using the same positive mixture. This reduction loses only a factor linear in \(d\) at fixed \(h,f\) and uses no monotonicity of either fraction.

## 7. Transverse width and the lattice

**Statement.** Take \(h\le20/237\), the constants of (10), (12), (13) with \(m_0=1\), and \(b_{\rm edge}=\min(a-1,W-a)\). Define \(A=8h\sqrt U+2\cdot8^4 D_*+2C\). For \(1\le L\le b_{\rm edge}\),
\[
 \begin{split}
 |P_{W,d}-P_{{\rm lat},d}|&\le2Ce^{-\beta L/8},\\
 \sup_{T>0}|\bar Q_{W,d}(T)-\bar Q_{{\rm lat},d}(T)|&\le A e^{-\beta L/16},\\
 \sup_{T>0}|f_{W,d}(T)-f_{{\rm lat},d}(T)|
 &\le (A+2C)c_h^{-2} B_h^{4d}e^{-\beta L/16}.
 \end{split} \tag{16}
\]
In particular a centered strip of \(2L+1\) rows with
\(L\ge\max(1,\lceil(16/\beta)[4d\log B_h+\log((A+2C)/(c_h^2\epsilon))]\rceil)\)
has absolute fraction error at most \(\epsilon\). There is also a common fixed-width strong-disorder bracket. Write \(x=\log\ell,\ v=\sqrt\ell,\ m=\lfloor v/(100x)\rfloor,\ b_*=4Mh\ell\). For \(\ell\ge e^{10000}\),
\[
 -\log b_*-20x/(m+2)\ \le\ r_{W,-}\le r_{W,+}
 \le r_{W,0}^{\rm A}\le -\log b_*+16/v . \tag{17}
\]
The same interval contains the three lattice quantities of REPORT12. Any strip and lattice quantities in (17) thus differ by at most \((2000x^2+16)/v\). This last error is in the disorder parameter; it need not tend to zero in \(W\) at fixed \(h\).

⟨1⟩1. **Common square.** The two centered radius-\(L\) boxes in (12) are identical, including the open boundary. Compare both models to that box for the first inequality. For \(S\le e^{\beta L/8}\), their two ordinary errors from (12) sum to at most \(8h\sqrt U e^{-3\beta L/8}\). For \(S>e^{\beta L/8}, S\ge2\), use their static comparison and (13); \((1+\log S)^4\le8^4 S^{1/2}\) since the maximum of \((1+y)^4e^{-y/2}\) for \(y\ge0\) occurs at \(y=7\). If \(e^{\beta L/8}< S<2\), both probabilities are in \([0,1]\) and \(e^{-\beta L/16}>1/\sqrt2\); the stated \(A\) exceeds \(\sqrt2\). For fractions subtract the two quotients, using both denominators \(\ge F_d\), both numerators \(\le1\), and \(F_d\le1\). The resulting (16) gives pointwise plateau convergence as the boundaries recede. For example, take the indicated \(L(d)\) at \(\epsilon=e^{-d}\); the two plateau sequences have ratio tending to one by the first inequality and (11). Their logarithmic liminf and limsup agree respectively, regardless of existence of the lattice rate. At fixed \(d\) with a launch a bounded distance from an edge even the local graphs do not exhaust the plane.

⟨1⟩2. **Upper bound on plateau mass for narrow strips at very small \(h\).** REPORT12 §5 steps 1–2 (verified in REVIEW12 §3) prove the finite-graph susceptibility bound for *every deterministic induced subgraph*: with \(\theta=-\log b_*-20x/(m+2)\), \(s=1-\ell^{-2}\), \(H_*=16\ell^2(2m+3)^2 e^{\theta(m+1)}\), the finite half-plane plateau is at most \([8(4h+\sqrt{2\theta d}) M h^s H_* e^\theta+2]e^{-\theta d}\). The local comparison is on the intersection with the \(m\)-square; a missing axial path contributes zero, and missing cut edges decrease the two-cut count. These are precisely the uniform finite-graph estimates preceding the exhaustion step in that report, using b-upper and b-inputs (b). Apply to \(V_L\) for a fixed strip and pass to (12). This gives the left side of (17).

⟨1⟩3. **Lower bound on squared transmission survives clipping the buffer, including at a transverse edge.** We spell out the geometry for the lower comparison of REPORT12 §5 step 3. Use
\[
 p=\ell^{1/4},\quad H_b=p\ell,\quad R_0=\lceil100p\rceil,\quad
 \zeta=e^{-10H_b},\quad \alpha_0=e^{-v},\quad \Delta=\ell-4v,\quad
 \epsilon_0=e^{-v/2},\quad t_*=\zeta+16h^2/\alpha_0,\quad g_*=32 e^{-6H_b+\ell}.
\]
Take a finite strip rectangle covering columns \([-2R_0,d+2R_0]\); the whole straight segment along row \(a\) remains present. Distances from it inside the rectangle are the usual Manhattan distances, since a monotone path to the segment stays in the rectangle. The number of sites in the shells \(1,\ldots,2R_0\) is at most \(4R_0d+8R_0^2+4R_0\), and at shell \(R_0\) at most \(2d+4R_0\), by intersection with the full shells. Requiring \(|v_j|>\alpha_0\) in that buffer costs at worst \((1-2M\alpha_0)^{4R_0d+8R_0^2+4R_0}\). Its conditional variables are independent with the same even detuned law. Any remaining path to the exterior must still cross shell \(R_0\). At each deletion, every surviving site of the radius-\((R_0-2)\) neighborhood required in the b-shell resolvent bound is detuned; no missing edge can introduce a new Neumann walk. The neighbor-count bound four, coupling norm \(2h\) at one site and remote resolvent norm \(1/\zeta\) are unchanged. Thus the local shift bound \(t_*\) and the factor \((1+t_*/\alpha_0)^{-2(2d+4R_0)}\) from even one-site integration in b-shell apply. The numerical size test is \((4h/\zeta)(4h/\alpha_0)^{R_0-3}\le1\), since \(R_0-3\ge90p,\ \log(\alpha_0/4h)\ge .9\ell\).

After separation, a sea walk of axial displacement \(k'\) needs at least \(k'+2\) hops, with at most \(4^j\) choices at length \(j\). This proves the same entry upper bound \((32h^2/\alpha_0)(4h/\alpha_0)^{k'}\) for the segment correction. The eliminated block has inverse norm \(\le2/\alpha_0\) by the degree bound; the imaginary increment of the segment operator costs \(\le2\zeta\). These are the only sea data entering the cofactor, Jacobian and anchored determinant bounds of b-walk (b)–(f) with the parameters verified in REPORT12 §5 step 3 and REVIEW12 §3. The axial path itself, its endpoint row, and all its adjustable variables are intact. Accordingly the factors for its event and squared island Green entry are bounded below by
\[
 e^{-H_b}(1-\epsilon_0)^d[4Mh\Delta(1-p^{-2})e^{-5e^{-8v}}]^{d+1},
 \qquad h^{-2}e^{-2H_b}(1-\epsilon_0)^{2d}e^{-2(d+1)(\epsilon_0+\pi\sqrt{g_*})},
\]
respectively. This application uses uniform bounds on the **absolute** corrections. A signed Green entry itself has no domain monotonicity. Multiplying the four factors bounds the expected full squared Green entry below on each sufficiently long rectangle. At fixed \(d,\zeta>0\) pass to the strip by strong resolvent convergence and the bound \(\zeta^{-2}\). Cauchy–Schwarz in the Laplace transform with density \(\zeta e^{-\zeta u}\) gives \(Q_{W,d}^{\rm A}(\zeta/2)\ge\zeta^2\mathbb E|G_{(d,a),o}(i\zeta)|^2\).

⟨1⟩4. The resulting per-distance base is \(b_*\) times
\[
 (1-2M\alpha_0)^{4R_0}(1+t_*/\alpha_0)^{-4}
 (\Delta/\ell)(1-p^{-2})e^{-5e^{-8v}}
 (1-\epsilon_0)^3e^{-2(\epsilon_0+\pi\sqrt{g_*})}.
\]
Its negative log loss is at most \(16/v\): the increment and confinement terms cost \(8/v,2/v\); the buffer, deletion, density, real cofactor/determinant and imaginary determinant terms cost at most \(1/v\) apiece. In detail the latter bounds follow from \(1616\sqrt v e^{-v},\,68e^{-v^2},\,5e^{-8v},\,8e^{-v/2},\,36e^{-5v^2/2}\le1/v\) for \(v\ge100\), by logarithmic differentiation and evaluation at 100. Here \(R_0\le101\sqrt v\) and \(-\log(1-t)\le2t\) for \(0\le t\le1/2\). Taking roots and using \(r_{W,0}^{\rm A}\le r_W^{\rm A}(\zeta/2)\) proves (17). For the lattice use the refereed REPORT12 §5 itself. The width of the interval follows from \(m+2>v/(100x)\).

⟨1⟩5. **What transverse growth follows.** The finite-distance bound (16) transfers any uniform early and late fraction bounds separated from \(f\) by a fixed margin on the indicated linear-width sequence. More precisely, if strip fractions are \(\le f-\delta\) at all earlier horizons and \(\ge f+\delta\) at one later horizon, a fraction error \(<\delta\) gives the same lower and upper first-crossing brackets on the lattice. In (16) a width \(O(\log d)\) or \(d^s\), \(s<1\), does not compensate \(B_h^{4d}\) in the relative bound. This is a limitation of that error estimate, not a necessity statement for the Gaussian model. Abstractly, an absolute error \(e^{-L}\) allows \(p_d=e^{-2d}\) and \(p_{d,L}=p_d+e^{-L-d}\), both probabilities for \(d,L\ge1\); at fixed \(d\) they agree as \(L\to\infty\), while at any \(L=o(d)\) their ratio grows exponentially. Thus a relative estimate requires more information about the rare escaping paths than an absolute cut bound alone.

## 8. Two channels and level isolation

**Statement.** Two deterministic implications used in a scalar propagation argument fail for the open two-row model, on configurations in the Gaussian support. The exact replacement for the plateau and Abel averages is (4)–(6); at \(W=2\) each real symmetric state matrix has three real entries.

⟨1⟩1. **A bounded trajectory with exponentially expanding transfer norm.** On each of \(n\) successive columns take both potentials \(E+2h\). In the transverse symmetric and antisymmetric channels the transfer splits into scalar determinant-one blocks with traces 1 and 3. A unit pair in the first channel has bounded forward and inverse powers (the sixth power is the identity). The full product has norm at least \([(3+\sqrt5)/2]^n\), by its antisymmetric expanding eigenvector. The bounded solution alone cannot give the polynomial product bound from a determinant-one frame built from that solution, as in the one-channel argument. This is a statement on arbitrarily long genuine ladders.

⟨1⟩2. **Two marked levels can approach without a small radial minimum.** On \(N=3m-1\) columns, \(m\ge2\), take potentials \(\varepsilon,-\varepsilon\) on the two rows in every column, \(0<\varepsilon<h/4\). The Hamiltonian is a tensor sum. Its horizontal eigenvectors are \(\sqrt{2/(N+1)}\sin(k\pi i/(N+1))\), \(1\le i,k\le N\), with eigenvalues \(-2h\cos(k\pi/(N+1))\); direct substitution gives the difference equation and the Dirichlet endpoints. The transverse eigenvalues are \(\pm s,\ s=\sqrt{h^2+\varepsilon^2}\), and either normalized eigenvector has squared first-row component \((1\pm\varepsilon/s)/2\ge3/8\), by the projector \((I\pm D/s)/2\) for the transverse block \(D\). The choices \((k,+)=(m,+)\), \((k,-)=(2m,-)\) have energies \(s-h,h-s\). Their gap is \(2\varepsilon^2/(s+h)\). At the two end sites in row 1, each absolute endpoint product is \(\ge9/[16(N+1)]\), since the endpoint sines have modulus \(\sqrt3/2\). Each consecutive pair of entire columns, including a Dirichlet endpoint if desired, has combined norm between \(\sqrt{3/[2(N+1)]}\) and \(\sqrt{3/(N+1)}\): the two squared sines are either \(0,3/4\) in some order or both \(3/4\). Consequently the ratios of these radial norms are between \(1/\sqrt2\) and \(\sqrt2\), uniformly in \(\varepsilon\). The potentials are bounded and there are no exterior leads on the rectangle. For fixed \(m\), take \(\varepsilon\downarrow0\) away from the finite set of accidental crossings between other pairs (the forbidden nonconstant equations specify finitely many values of \(s\)). The two marked eigenvalues are then simple. By continuity of the simple eigenprojections and eigenvalues, every strict weakened mark and radial bound together with any prescribed strict positive gap ceiling reached this way holds on a nonempty open set, of positive Gaussian probability. No positive gap lower bound from just those scalar good-mark controls can hold almost surely, even at this fixed \(N\). This example does not compute the weight of the exceptions in the annealed plateau.

⟨1⟩3. **A scalar row elimination leaves genuine long links.** Eliminate row 2 on an \(N\times2\) open rectangle at \(z=E+i\eta\), \(\eta>0\). The effective first-row matrix is \(H_1-z-h^2(H_2-z)^{-1}\); its corner correction has modulus \(h^{N+1}/|\det(H_2-z)|\) because expansion of the tridiagonal corner minor gives \(h^{N-1}\) in modulus. It is nonzero for every realization. At real deterministic \(E\) the same holds almost surely. Even nearest-neighbor independence along the marked row is therefore lost; (4) keeps the transverse variables and remains local in the column index. Concretely, for \(W=2\) write \(A=\left(\begin{smallmatrix}a_1&c\\c&a_2\end{smallmatrix}\right)\), \(t_i=(v_i-z)/h-a_i\). Then \(A'=(t_1t_2-(1+c)^2)^{-1}\left(\begin{smallmatrix}t_2&1+c\\1+c&t_1\end{smallmatrix}\right)\). The norm recursion and source integral in §4 are still required for the squared mark.

### A real two-dimensional symplectic quotient that survives at width two and higher

**Statement.** On a finite strip rectangle with open ends, mark sites \(o=(0,a)\), \(x=(n,b)\), \(n\ge1\). At each deterministic real energy the absolute-mark density (the density of \(\mathbb E\sum_j|u_j(o)u_j(x)|\delta_{E_j}\)) factors through a one-angle transfer over isotropic \((W-1)\)-planes. Conditional on the variables other than the two marked potentials it is
\[
 h\int_0^\pi f_h(\theta)\,
       \frac{f_h(B\cdot\theta)}{\|B e_\theta\|}\,d\theta,\qquad
 e_\theta=(\cos\theta,\sin\theta),\quad f_h(\theta)=
 \rho(h\tan\theta)/|\cos\theta| . \tag{18}
\]
Assign the continuous limit zero at vertical directions. Here \(B\in{\rm SL}(2,\mathbb R)\) is a product of the column quotient maps and endpoint maps below. The squared-mark density has the additional factor \(|s_R|/\|\psi\|^2\) at \(\theta\), where \(\psi\) is the reconstructed eigenfunction with left endpoint 1 and right endpoint \(s_R\). In particular (18) alone is insufficient to identify the plateau rate. The absolute-mark result also gives the uniform bound \(1/(2\sqrt\pi)\) on that density at any distance, before averaging the rest.

⟨1⟩1. **Two-port coordinates.** Delete both marked sites. For fixed values \(s_L,s_R\) at them, solve all other equations at energy \(E\) by inverting the deleted operator minus \(E\). This is possible almost surely by the nonzero determinant polynomial. The two remaining equations require \(v_o s_L=A_Ls_L+g s_R,\ v_x s_R=A_Rs_R+g s_L\), where \(A_L,A_R\) include \(E\) and the two real diagonal self-energies, and \(g\) includes a direct edge of hopping magnitude \(h\) if present (s-distance (b), the symmetric Schur identity). The rational function \(g\) is nonzero almost surely: set every deleted-graph diagonal equal to one sufficiently large number and expand in the adjacency divided by that number minus \(E\). The shortest connecting walks give a strictly positive leading coefficient, or the direct edge gives \(h\). This proves nonvanishing as a rational function. Put \(p_L=v_o s_L/h,\ p_R=-v_x s_R/h\) on-shell. Off-shell define them by the two right sides, with the same scaling and signs. The linear map from \((s_L,p_L)\) to \((s_R,p_R)\) is
\[
 B=\begin{pmatrix}
 -A_L/g & h/g\\
 (A_R A_L/g-g)/h & -A_R/g
 \end{pmatrix},\qquad \det B=1. \tag{19}
\]
At \(s_L=1,\ p_L=t\), solve for \(v_x=-h p_R/s_R\). Integrating \(v_x\) against the energy of the mark cancels \(|u_j(x)|^2\) by rank-one averaging; the absolute product leaves \(1/|s_R|\), the squared product leaves \(1/\|\psi\|^2\). Equivalently differentiate the last Schur equation in energy as in s-remainder (c). Then \(dv_o=h\,dt\) and \(t=\tan\theta\); \(|s_R|=\|Be_\theta\|\,|\cos(B\cdot\theta)|/|\cos\theta|\). Substitution, using evenness of \(\rho\) at the right port, gives (18) and the stated extra factor. A zero terminal amplitude carries no mark. The exceptional poles for a given \(E\) have joint probability zero.

⟨1⟩2. **The interior propagation of (19) is local in a quotient.** Use the form \(\omega((u,v),(u',v'))=u^t v'-v^t u'\). In the left pair \((\psi_1,\psi_0)\) write \(P_L=h^{-1}(D(v_0\text{ with }v_o=0)-EI)-A_{\rm left}\), and define \(P_R\) with \(x\) set to zero in column \(n\) and the detached right surface beyond \(n\). Zero surfaces represent empty exterior leads. The off-shell left equations say
\[
 \psi_1=P_L\psi_0+p_L e_a,\quad s_L=(\psi_0)_a .
\]
They define the symplectic orthogonal \(F_L^\omega\) of
\(F_L=\{(P_Lu,u):u_a=0\}\). Indeed pairing with all elements of this plane is equivalent to \(\psi_1-P_L\psi_0\) being parallel to \(e_a\). The map to \((s_L,p_L)\) identifies its quotient by \(F_L\) with \(\mathbb R^2\) and the form \(p_L\tilde s_L-s_L\tilde p_L\). At the right use \((\psi_n,\psi_{n-1})=(u,P_R u-p_R e_b)\), \(s_R=u_b\). The passive plane is \(F_R=\{(u,P_R u):u_b=0\}\), and the quotient has the identical port form. Each is an isotropic \((W-1)\)-plane.

Let \(\Phi=T_E(v_{n-1})\cdots T_E(v_1)\), the identity for \(n=1\). A symplectic step \(T\) takes \(V_F=F^\omega/F\) to \(V_{TF}\) by the induced map \(T^{[F]}\). Endow each quotient with the Euclidean metric on \((F+\mathbb JF)^\perp\), its orthogonal representatives. This complement is two-dimensional and invariant under \(\mathbb J\), so its Euclidean area is the absolute symplectic area. Put \(F'=\Phi F_L\). At the join use the common representatives in \(U=(F')^\omega\cap F_R^\omega\). Its elements correspond bijectively to solutions of all rows except the two endpoint equations: propagate back through the interior by \(\Phi^{-1}\), extend at both exteriors by the detached resolvents, and reverse these operations for the converse. Values \((s_L,s_R)\) parametrize this space by step 1. Its form is nondegenerate since \(p_L=(A_L s_L+g s_R)/h\) and \(g\ne0\). Projection of \(U\) to either quotient preserves the form, hence is injective and, in dimension two, bijective. The resulting symplectic join map takes \(V_{F'}\) to \(V_{F_R}\). Composing the left port chart, the \(n-1\) induced maps, this join, and the right port chart gives exactly (19) by uniqueness of the solution. Only the join involves the angle between the two passive planes; it can be ill-conditioned.

⟨1⟩3. **A critical angular transfer on a compact base.** For any such area-preserving map \(b\), the map \(U_b f(\theta)=\|be_\theta\|^{-1} f(b\cdot\theta)\) is unitary between the angle \(L^2(d\theta)\) spaces: the angular Jacobian is \(1/\|b e_\theta\|^2\), by taking the determinant of \(be_\theta,b\,\partial_\theta e_\theta\). The operators compose in pullback order. Thus an explicit interior transfer for (18) is
\[
 (\mathcal V_E H)(F,\theta)=\int
 \frac{H(T_E(v)F,T_E(v)^{[F]}\cdot\theta)}
 {\|T_E(v)^{[F]}e_\theta\|}\ \prod_i\rho(v_i)\,dv_i . \tag{20}
\]
Angles in (20) are unit lines in the indicated quotient. On bounded measurable fiber fields with \(\sup_F\|H(F,\cdot)\|_2\) norm it is a positive contraction by the preceding isometry and Minkowski. The right terminal field is the pullback of \(f_h\) under join and right port chart, averaged over the right boundary data, at given incoming \(F\). Set it to zero on exceptional joins; step 2 proves these have probability zero along the physical product. Its fiber norm is at most \(\|f_h\|_2\). Pull (20) iterated \(n-1\) times back by the left port chart, pair with \(h f_h\), then average the independent left boundary data. Independence of all interior columns gives (18) averaged over the remaining potentials. In particular its bound is \(h\|f_h\|_2^2=\int\rho(v)^2\,dv=1/(2\sqrt\pi)\). For \(W=1\), \(F=0\) and (20) is the usual radial inverse-first-power transfer, now derived without importing REPORT16. For \(W=2\), \(F\) is just a real projective line in \(\mathbb R^4\), and the quotient is two-dimensional over each such line.

⟨1⟩4. **Exact centering identity.** At any fixed product of quotient maps, in Euclidean symplectic frames, \(\int_0^\pi\|b e_\theta\|^{-1+t}d\theta=\int_0^\pi\|b e_\theta\|^{-1-t}d\theta\) for real \(t\). Substitute the outgoing angle to obtain the exponent \(-1-t\) for \(b^{-1}\), then use the identical unordered singular values of \(b\) and \(b^{-1}\). At \(t=0\) the first tilted log-stretch moment is exactly zero after this integration. The angular density of the physical plateau additionally contains the port functions, the join, and the normalization in step 1. The centering identity by itself gives neither a Gaussian radial tail under this measure nor control of other levels. In particular the counterexamples in §8 do not rule out a useful *quotient* version of the chain argument.

## 9. Existence of the fixed-width **plateau** rate

**Statement.** Let \(\mathscr F_W\) consist of an isotropic real \((W-1)\)-plane \(F\) and an unoriented unit line in \(V_F\). Let \(\lambda(E)\) be the spectral radius on \(C(\mathscr F_W)\) of the real positive operator (20). It is attained by a strictly positive eigenfunction. For every fixed \(W,h\), and every launch row, one has
\[
 \boxed{\quad r_W(h)=\lim_{d\to\infty}-d^{-1}\log P_d
                 =-\log\max_E\lambda(E).\quad} \tag{21}
\]
The two-dimensional quotient is essential in the proof. In particular (21) uses a different operator from the one of radius one in (6). Section 11 strengthens the exponential-rate lower bound proved here to a polynomial floor at the optimal base.

⟨1⟩1. **Regular laws on the group.** Write \(G=\mathrm{Sp}(2W,\mathbb R)\), \(K=G\cap O(2W)\simeq U(W)\), \(D_g=W(2W+1)\), and let \(\mu_E\) be the column matrix law. \(K\) acts transitively on the flags: extend an orthonormal real frame of \(F\) by a unit representative of the line in \(V_F\); this isotropic orthonormal \(W\)-frame is a complex unitary basis. Use \(K\)-invariant probability on planes and normalized angle \(d\theta/\pi\) in each fiber; their product is the invariant flag probability \(\omega\).

There is a finite convolution power with a density on \(G\). More strongly, a fixed finite block with bounded controls \(w_i=(v_i-E)/h\) dominates a positive multiple of the following bi-\(K\)-invariant probability \(\nu_0\): normalized induced Euclidean volume on \(\mathscr D=\{g\in G:\|g\|\le2\}\) in matrix coordinates. This measure is invariant also under reversal \(g\mapsto Sg^{-1}S\) where \(S(x,y)=(y,x)\), since symplectic inversion is transpose conjugated by orthogonal matrices. Here and below a domination of product laws can be lifted to a subprobability on column sequences: multiply the original path density by the Radon–Nikodym derivative, evaluated at the product.

⟨2⟩1. Let \(T_*=T_E(E\mathbf1)\), so \(T_*^{\,p}=I,\ p=2(W+1)\) by the sine diagonalization in §4.5. Every upper diagonal shear is a one-column matrix times \(T_*^{-1}\); the negative shear is of the same form. Thus the group generated by \(T_*\) and the upper diagonal shears equals the semigroup of column words. It is Zariski dense by the Goldsheid criterion for these potentials used in Macera–Sodin §3.2 and Theorem 3 (conditions checked in §4.2). The linear span of all conjugates by this group of the infinitesimal upper diagonal shears is the entire symplectic Lie algebra. Indeed its stabilizer under the adjoint representation is algebraic, hence it is \(G\)-invariant, and the Lie algebra \(\mathfrak{sp}(2W,\mathbb R)\) is simple. It contains a nonzero shear. Choose \(D_g\) linearly independent conjugates. The product of their one-parameter subgroups, with parameters zero, is a submersion at the identity, by its derivative. Each one-parameter subgroup is a column word of fixed length divisible by \(p\): encode a shear using \(p\) factors, \(T_*\) by one, and its inverse by \(p-1\); a conjugating word and its inverse have total length \(0\bmod p\) with these encodings. Each parameter is an actual diagonal control in one factor. Thus for some multiple \(k_0\) of \(p\) the polynomial product map has a nonzero rank-\(D_g\) minor. Off its polynomial null set the map is a submersion, so the Gaussian pushforward at length \(k_0\) is absolutely continuous (cover the regular set by countably many inverse-function charts with the other inputs as parameters).

⟨2⟩2. The regular image of the word at identity contains a symmetric open neighborhood of identity. Its powers cover \(G\), since their union is an open subgroup of the connected real symplectic group. Compactness gives a single power containing \(\mathscr D\). Each such concatenation is still a submersion by varying its first regular word. This proves a common finite length \(k\) with a regular preimage of every \(g\in\mathscr D\), with all controls bounded by some finite \(R\) by compactness.

For clarity one explicit, if expensive, prescription for the seam length, potential cap and Gaussian minorant follows. It uses only \(W\) before inserting the Gaussian density. Enumerate finite rational charts and column lengths by increasing total binary description length (lexicographically within a length). Accept the first certificate of the following kind. For the polynomial word \(P(w)\) of length \(k\), give an integer \(R\), finitely many relatively open rational boxes intersected with \(G\) covering \(\mathscr D\), and for each resulting piece \(V\) give \(D_g\) output coordinates \(I\) that project it injectively with surface volume element \(\le L\,dy_I\). Give an integer \(L\ge1\) for the piece and rational open input boxes \(B_1,B_2\) in \((-R,R)^{kW}\) (product after coordinate permutation), with \(D_g\) active coordinates in \(B_1\). Require that for every \(y\in V\cap\mathscr D\) and every inactive input in \(B_2\) some active input maps to \(y\) with \(0<|\det\partial_{B_1} P_I|\le L\), with the upper bound holding throughout the input box. These tests are polynomial real quantifier tests: for the volume condition use an orthonormal tangent frame of \(g\,\mathfrak{sp}\) and require the selected projection determinant modulus \(\ge1/L\) everywhere on \(V\). Regular inverse charts and compactness in step 2 ensure a certificate. In inactive dimension zero assign volume one. Integrating over the inactive box and using change of variables with multiplicity on the active input gives density at least \(\mathrm{vol}(B_2)/L^2\) relative to induced surface volume, for Lebesgue inputs. In overlaps use the maximum of the lower bounds, or partition the covered set measurably. Consequently the restricted \(k\)-column law dominates \(c\,\nu_0\), where
\[
 c=\min\!\left(1,\ \mathrm{vol}_{D_g}(\mathscr D)
 [hM e^{-(|E|+hR)^2/2}]^{kW}
 \min_{\rm pieces}\bigl(\mathrm{vol}(B_2)/L^2\bigr)\right)>0 . \tag{22}
\]
Surface volume here is the ordinary compact smooth-manifold integral with a semialgebraic integration region. This prescription avoids using an unspecified mixing constant in the block floor.

⟨1⟩2. **The real quotient pressure.** The operator \(\mathcal V_E\) on continuous flags is bounded because each quotient inverse norm is \(\le\|T^{-1}\|=\|T\|\) (take minimum-norm representatives before applying the inverse). On the larger space with the supremum-of-fiber-\(L^2\) norm in §8 it has norm at most one. A sufficiently high power on continuous flags is compact. In fact the group density in step 1 can be approximated in \(L^1((1+\|g\|)\,dg)\) by smooth compactly supported densities, since Gaussian products have a finite first norm moment; here \(dg\) denotes group Haar measure. Such an approximant induces an integral operator with smooth kernel on \(\mathscr F_W\times\mathscr F_W\). To see this locally choose smooth \(K\) sections sending a fixed flag to the incoming and outgoing flags (complete the frame locally by orthogonalization). For the incoming section transport the integration variable by right multiplication; for the outgoing flag use local smooth submersion coordinates of \(g\mapsto g\cdot{\rm flag}\), which is onto with surjective derivative by the transitive \(K\)-action. Over compact support use finitely many such charts with a smooth partition of unity. Integrating the smooth compactly supported density, Jacobian and smooth nonvanishing quotient weight in the remaining group coordinates gives a smooth kernel relative to \(\omega\). Its operator maps the mixed-norm space boundedly into continuous functions (the global \(L^1(\omega)\) norm is at most the mixed norm), with equicontinuous unit-ball image. Weighted \(L^1\) approximation gives norm convergence on continuous functions; plain \(L^1\) suffices on the mixed space by unitarity at each \(F\).

The spectral radius \(\lambda(E)\ge 1/D_E>0,\ D_E=4+(|E|+W)/h\), since the minimum of \(\mathcal V_E1\) is at least \(\mathbb E[1/\|T\|]\ge1/D_E\). Krein–Rutman applied to the compact positive power gives a nonnegative eigenfunction there at its spectral radius; summing its first \(k_0\) iterates with weights \(\lambda(E)^{-j}\), \(0\le j<k_0\), gives an eigenfunction \(e_E\) of the original operator. A zero propagates to all reachable flags by positivity and continuity; (22) reaches all flags from any starting flag in \(k\) steps since its support contains \(K\). Thus \(\min e_E>0\). In particular, with
\[
 b_m=\int\mathcal V_E^m1\,d\omega,\qquad
 b_m^{1/m}\longrightarrow\lambda(E),
\]
the limit follows by sandwiching 1 between constant multiples of \(e_E\).

The mixed-space spectral radius is also \(\lambda(E)\). For detail, split \(\mathcal V_E^{k_0}=S_0+R_0\) using a smooth density approximant so that \(\|R_0\|_{\rm mix}<\lambda(E)^{k_0}/2\). The smooth part maps the mixed space to the uniform continuous space. Expand a power of length \(jk_0\) as \(R_0^j+\sum_{i=0}^{j-1}(\mathcal V_E^{k_0})^{j-1-i} S_0 R_0^i\). Bound the left factors on continuous functions by \(\lambda^{k_0(j-1-i)}\max e_E/\min e_E\) using the positive eigenfunction, then embed into the mixed space. The geometric sum proves the upper root bound; \(e_E\) proves the reverse. All mixed norms here use normalized angle. The function \(\lambda(E)\) is upper semicontinuous: it is the infimum of the \(n\)-th roots of the mixed operator norms; a common shift of the Gaussian controls varies their finite product densities continuously in total variation, bounding each operator norm difference. In particular \(\lambda(E)\le1\).

⟨1⟩3. **A lower block law that randomizes the passive directions.** Fix \(m\ge1\) and a finite cap \(r>0\). Replace the \(m\)-column law by its restriction to \(|(v_i-E)/h|\le r\) on every entry, denoted \(\mu_{E,r}^{*m}\). In this notation the single-column law is *unnormalized*. Use the product sublaw
\[
 \xi=c\nu_0 *\mu_{E,r}^{*m}*c\nu_0,\qquad
 b=m+2k,\quad L_b=(4+\max(r,R))^b,\quad l_b=\log L_b .
\]
This is a sublaw on paths of length \(b\) by (22); every full or partial product and its inverse within one block has norm \(\le L_b\). It is bi-\(K\)-invariant on products and invariant under \(g\mapsto Sg^{-1}S\): \(S T^{-1}S=T\) for each column and reversing i.i.d. columns preserves their joint measure. This applies to the product law, which is all that will be needed for reflection. For any bi-\(K\)-invariant law \(\xi\), its version of (20) with stretch weight \(-1+t\) maps a function \(H\) to \(b(t)\int H\,d\omega\), where \(b(t)=\int\int\|g^{[F]}e\|^{-1+t}d\omega(F,e)\,d\xi(g)\). Left \(K\) invariance randomizes the output flag independently of the scalar weight, and right \(K\) invariance makes the total weight independent of the input flag. Write \(z_b=b(0)>0\). With \(l_\nu=\int\!\int\|g^{[F]}e\|^{-1}d\omega\,d\nu_0\ge1/2\),
\[
 z_b=(c l_\nu)^2 \int\mathcal V_{E,r}^{\,m}1\,d\omega,\qquad
 b(t)/z_b\le e^{t^2 l_b^2/2}.
 \tag{23}
\]
The first formula follows by composition at the two randomizing ends. The second follows from the centering identity in §8: the tilted log stretch, averaged over the incoming angle, has symmetric moment generating function, and its modulus is bounded by \(l_b\). Thus use \(\cosh(tl_b)\le e^{t^2l_b^2/2}\). In particular no rate of mixing of the original angular process has been assumed.

⟨1⟩4. **A join estimate under the randomized block law.** Put \(u\) independent blocks between the two marked columns (so \(n=ub+1\)); take \(u\ge2\). The following argument bounds mass in the positive integral for the absolute mark *before* inserting the factor \(|s_Ls_R|/\|\psi\|^2\), which is invariant under scaling of the reconstructed solution. Work conditionally on both exteriors and both passive endpoint columns. Restrict both physical port functions to \(|\tan\theta|\le1\), writing \(f^0=f_h\mathbf1_{|\tan|\le1}\). The left function in quotient coordinates is the pushforward of \(f^0\) by the left port chart using the half-density isometry; at the right use the corresponding right chart. Denote the two functions by \(f_L,f_R\) and their angular means by \(m_L,m_R\), respectively. If the chart maps and inverses have norm \(\le D_p\), then
\[
 m_L,m_R\ge a_p=(\int f^0\,d\theta/\pi)/D_p,\qquad
 \|f_L\|_2,\|f_R\|_2\le a_*=(1/(2\sqrt\pi\,h\pi))^{1/2}.
\]
Indeed changing angle across an area-preserving map multiplies its integrated half-density by the inverse first stretch. All angular expectations in this step have the common prefactor \(h\pi\) from (18).

⟨2⟩1. At cut \(i\), \(1\le i<u\), propagate the left passive plane and angular density forward through \(i\) blocks and the right ones backward through \(u-i\) blocks. For the left, testing the resulting joint measure on a function \(H\) gives \(\int f_L\,\mathcal V_\xi^i H\,d\theta/\pi=m_L z_b^i\int H\,d\omega\). For the right use the inverse block matrices: passing a port function backwards across the cut uses the adjoint of the backward pullback, by angular unitarity. Equivalently test its transported measure by integrating the inverse-product pullback of a test function against the right function. Conjugation by the orthogonal antisymplectic swap \(S\) preserves the quotient metrics and angles, so the reversed product has the identical scalar \(z_b\) and invariant outgoing law. The two independent mean transported densities are thus constant on the angular fibers, with uniform independent passive planes. To check the pairing explicitly, concatenate the quotient maps up to the cut, the common-representative join \(C_{FG}\) of §8, and the inverse of the right-side **backward** quotient maps. Pullback composition and angular change of variables give the pairing of the two transported densities through \(U_{C_{FG}}\). Tonelli applies throughout. Hence the total restricted absolute mass is exactly
\[
 h\pi m_Lm_R z_b^u\int\!\int\!\int\|C_{FG}e\|^{-1}\,d\theta/\pi\,dF\,dG ,
\]
where the two plane measures are invariant probabilities. The identity also holds with any indicator depending just on \(F,G\) at this cut inside the last integral. Formally one can first condition the random transported angular functions on their outgoing passive planes; their positive conditional angular measures are the densities just computed by testing \(H\), and the independent sides can then be integrated successively.

⟨2⟩2. In orthonormal frames for \(F,G\), put \(s(F,G)=m(G^t\mathbb J F)\); assign \(s=1\) for the empty planes at \(W=1\). Given a quotient representative \(q\perp F+\mathbb JF\), the common lift is \(q+Fa\), where \(G^t\mathbb JF\,a=-G^t\mathbb J q\). Both the lift norm relative to its input and the join norm and inverse norm are therefore at most \(1+1/s\). Define the explicit compact integrals
\[
 p_W=\Pr_{\rm Haar}\{s\ge1/2\},\qquad C_W=\mathbb E_{\rm Haar}|\log s|^2 .
\]
They may be evaluated with \(F\) fixed, \(G=U F\), \(U\) Haar unitary. \(p_W>0\) since near \(G=\mathbb JF\) the singular values are near one. Also \(C_W<\infty\). To verify integrability, \(s\ge|\det(G^t\mathbb J F)|\), since all singular values are at most one. The determinant in a transported frame is real analytic in \(U\), nonzero at \(U=\mathbb J\). Cover \(U(W)\) by finitely many bounded translated Cayley-coordinate charts with bounded volume density; smaller relatively compact chart domains cover by compactness. In these coordinates the determinant is rational with denominator bounded away from zero and numerator a nonzero polynomial (analytic continuation on the connected group). The square of the negative log modulus of a nonzero polynomial is locally integrable on a cube: factor it in one coordinate into its leading coefficient times linear factors, and use \(\log^-|x-z|\le\log^-|x-\Re z|\), whose squared integral on any real interval is at most \(4\). Cauchy–Schwarz bounds the square of the sum by the number of terms times the sum of squares; induction handles the leading coefficient. This also proves the joins are defined almost surely. By angular unitarity the angular mean of the inverse stretch is at most one; it is at least \(1/3\) for \(s\ge1/2\). The total restricted mass is at least \(h\pi a_p^2 z_b^u p_W/3\).

⟨2⟩3. Put \(H_u=u^{3/4}\). Discard cuts with \(s<e^{-H_u}\), including cuts 0 and \(u\). At an interior cut their mass is \(\le h\pi a_*^2 z_b^u C_W/H_u^2\) by the conditional integral. At an end one plane is fixed, the opposite plane is uniform, and the one unpropagated angular function has \(L^2\) norm at most \(a_*\). Cauchy–Schwarz with the joined constant function of norm one gives the same bound, using invariance to hold either plane fixed. Next discard trajectories where the log of the quotient stretch from the initial plane to any block endpoint has modulus \(>H_u\). Weighting its prefix of \(i\) blocks by the \(t\)-th power of the accumulated stretch replaces \(z_b^i\) exactly by \(b(t)^i\) in the preceding upper mass bound without the bad-plane indicator. This follows by the same joint test-function calculation with the tilted rank-one operator in (23), including at the final cut where the right port function is still present. The two Chernoff inequalities with \(t=\pm H_u/(u l_b^2)\) and (23) bound the discarded mass per cut by \(2h\pi a_*^2 z_b^u e^{-H_u^2/(2u l_b^2)}\). Thus good mass is at least \(h\pi a_p^2 z_b^u p_W/6\) whenever
\[
 a_*^2[(u+1)C_W/u^{3/2}+2u e^{-\sqrt u/(2l_b^2)}]\le a_p^2 p_W/6. \tag{24}
\]
This is an effective distance test, eventually true at fixed block. A persistent threshold is the first integer satisfying it above \(16(1+l_b)^4+2\), by differentiating \(u e^{-\sqrt u/(2l_b^2)}\).

⟨2⟩4. Normalize the solution to have initial **quotient** norm one. At every seam the quotient norm from the left is in \([e^{-H_u},e^{H_u}]\); its full pair norm is at most \(2e^{2H_u}\) by the lift bound, and the right quotient norm at the last cut is at least \(e^{-2H_u}/2\) by the inverse join bound. The two port-slope restrictions give endpoint amplitudes \(|s_L|\ge1/(\sqrt2 D_p)\), \(|s_R|\ge e^{-2H_u}/(2\sqrt2 D_p)\). At internal columns full pair norms are at most \(2L_b e^{2H_u}\) by propagating from a seam. If the two exterior resolvents have norm at most \(D_{\rm ext}\), then their response norms are at most \(h D_{\rm ext}\) times the adjacent endpoint column norm. It follows that the absolute-to-squared mark factor on the good mass is bounded below by
\[
 \frac{|s_Ls_R|}{\|\psi\|^2}\ge
 \frac{e^{-6H_u}}{16 D_p^2 L_b^2(n+1+2h^2D_{\rm ext}^2)} . \tag{25}
\]
Only the availability of both passive directions at each cut made this bound on the physical eigenfunction possible.

⟨1⟩5. **Restoring the actual exteriors and the energy integral.** Use a strip box of length \(2L+1,\ L=\max(n+1,d^2)\), volume \(N=(2L+1)W\). At fixed \(E\), both endpoint passive columns have \(\max |v_j|\le4W\), both lead surface matrices \(A_{\rm lead}\) have norm \(\le32W^{3/2}(1+h)\), and both full lead resolvents have norm \(\le D_{\rm ext}=64(1+M)N\), jointly with probability at least \(1/2\). For the first events use variance one and a union bound. For each surface condition on all but the common mean of its first column, whose independent Gaussian has density \(\le\sqrt W M\); diagonalize its real Schur complement and bound the probability of one of \(W\) eigenvalues within \(h/[32W^{3/2}(1+h)]\) of the mean by the interval length times that density times \(W\). For the two full resolvents sum the site spectral-averaging count in the interval of radius \(1/D_{\rm ext}\) about \(E\) (at most \(2MN/D_{\rm ext}\) for the disjoint leads together). Empty leads have zero norms. These events are independent of the interiors. On them take \(D_p=3+(4W+|E|+2h)/h+32W^{3/2}(1+h)\): the explicit left chart lift \(((P_Le_a)s+e_a p,e_a s)\) bounds its norm, and extraction \((s,p)=(u_a,(\psi_1-P_Lu)_a)\) on minimum-norm representatives bounds the inverse. The right chart has the same bounds with its indicated sign. Hence (24)–(25) give an unconditional fixed-energy squared-mark density floor of
\[
 \frac{h\pi a_p^2 p_W}{192 D_p^2 L_b^2(n+1+2h^2D_{\rm ext}^2)}
 z_b^u e^{-6u^{3/4}} . \tag{26}
\]
Every realization of a sublaw used for this estimate is counted with weight no greater than its Gaussian weight.

To integrate, shift all \(N\) physical potentials and the energy by the same \(s\), preserving eigenvectors. More explicitly in the rank-one average at \(x\), all the other site variables translate with Jacobian one and the on-shell \(v_x\) translates by \(s\); the marking Jacobian is unchanged. The product Gaussian density, paired for \(s,-s\), gains the factor \(e^{-Ns^2/2}\cosh(s\sum v_i)\). Thus the full energy integral is at least \(2e^{-1/2}/\sqrt N\) times the floor at \(E\). Choose \(u=\max(2,\lceil(d-1)/b\rceil)\), so \(n\ge d\) and \(n/d\to1\). The error (12) is superexponentially small in \(d\) at this \(L\), whereas (26) at fixed block has a positive exponential base. Taking lower \(d\)-th roots gives \(\liminf P_d^{1/d}\ge z_b^{1/b}\). First let \(r\to\infty\) at fixed \(m\): the core integral in (23) increases to \(b_m\). Next send \(m\to\infty\), with fixed seam \(k,c\) and \(b=m+2k\); step 2 proves
\(\liminf P_d^{1/d}\ge\lambda(E)\) at each \(E\). In particular (9) gives \(\lambda(E)\le e^{-\beta}<1\) uniformly in energy at fixed \(W,h\).

⟨1⟩6. **Matching upper bound integrated in energy.** Put \(D_0=4+W/h\), \(K_0=6+12h+[8h^{3/4}D_0/.96]^{4/3}\) and \(\Lambda=\max_{|E|\le K_0}\lambda(E)\ge1/D_0\). For any \(\Lambda<t<1\), continuity of finite mixed norms and the spectral-radius formula give a common integer \(k_t\) with \(\sup_{|E|\le K_0}\|\mathcal V_E^{k_t}\|_{\rm mix}< t^{k_t}\). Indeed use a finite subcover by good lengths and take their product, as in §3.5. All remaining mixed norms are \(\le1\). The absolute correlator density in any longitudinal rectangle at a given landing in column \(n\) is at most \(h\pi a_*^2 t^{n-1-k_t}\) on this compact band, by (18)–(20), uniformly over exterior data. The squared mark is at most the absolute mark. Thus its summed band contribution to the half-plane plateau is at most \(2K_0 W h\pi a_*^2 t^{d-1-k_t}/(1-t)\). Outside the band use s-energy (b),(c) with the actual factor \(q_0=4h^{3/4}/[.96(K_0-5)^{3/4}]<1/(2D_0)\), integrating up to \(|E|=K_0+d\). This costs at most \(2d M q_0^d/(1-q_0)\) by the same cavity proof as §5.4. Beyond that cutoff the expected root spectral mass costs at most \(2e^{-(K_0+d-4h)^2/2}\). Exhaust finite boxes using (12). The upper root bound is at most \(t\), and letting \(t\downarrow\Lambda\) gives (21) by step 5. This proves also that the global maximum in (21) can be taken on the printed compact interval.

## 10. A sublinear upper exponent for the strip log time

**Statement.** For every fixed \(W,h\), and every \(\gamma>5/6\),
\[
 \sup_{\log(\sigma T)\ge d^\gamma}|f_{W,d}(T)-1|\longrightarrow0 .
 \tag{27}
\]
In particular \(\limsup\log\log(JT_f(d))/\log d\le5/6\). The constants and finite-distance tests below depend on \(W\). The proof uses two different site averages. Averaging at the landing produces the angular mark. A possible eigenvalue of the landing-deleted operator near the mark then restricts **another** Gaussian potential to a short interval. The angular Jacobian makes that second restriction useful even when its center depends on the incoming angle.

⟨1⟩1. **Finite floor at the optimal base up to a stretched exponential.** Use a maximizing \(E_*\) in (21). Put \(m=\lceil d^{1/3}\rceil\), \(r=(|E_*|+\sqrt{2(m\log D_0'+\log(4mW))})/h,\ D_0'=4+(|E_*|+W)/h\). The error in replacing \(b_m\) by its capped integral is at most \(\Pr(\text{cap fails})\le (D_0')^{-m}/2\le b_m/2\): conditional on a fixed product and incoming plane, the full angular integral of inverse stretch is \(\le1\) by Cauchy–Schwarz. In (24) and (25), instead of \(u^{3/4}\) use
\[
 H_*=\max\{1,\sqrt{12(a_*/a_p)^2(u+1)C_W/p_W},\
 l_b\sqrt{2u\log(24u a_*^2/(p_Wa_p^2))}\}.
\]
The two discarded terms separately cost at most \(a_p^2p_W/12\). Use \(u,n,b,L_b,N,a_p,D_p\) of §9 at this choice, and call \(P_{\rm box}\) the boxed plateau for the half-plane. With \(L=d^2\) whenever \(d^2\ge n+1\), let
\[
 F_*=\frac{2e^{-1/2}}{\sqrt N}\,
 \frac{h\pi a_p^2 p_W\, [ (c l_\nu)^2 b_m/2]^u e^{-6H_*}}
 {192 D_p^2 L_b^2(n+1+2h^2D_{\rm ext}^2)}.
 \tag{28}
\]
Then \(P_{\rm box}\ge F_*\). At fixed \(W,h\), the loss in \(\log(F_*/\Lambda^d)\) from below is at most of order \(d^{2/3}(1+\log d)^{3/2}\). For this order assertion, \(u=O(d^{2/3})\), \(r=O(\sqrt m)\), \(l_b=O(m(1+\log d))\), \(H_*=O(d^{2/3}(1+\log d)^{3/2})\); \(b_m\ge\Lambda^m\min e_{E_*}/\max e_{E_*}\), and \(|um-d|\le 2ku+b+1\). All numerical allowances for use at finite \(d\) are the expression (28).

⟨1⟩2. **Uniform smoothing of some fixed number of columns.** On the compact band \([-K_0,K_0]\) of §9.6 there exist explicitly prescribed \(k_s,B_s,L_s>0\), \(k_s\) an integer, such that on nonnegative measurable fields
\[
 L_s\int H\,d\omega \ \le\ \mathcal V_E^{k_s}H\ \le\ B_s\int H\,d\omega . \tag{29}
\]
The upper bound is needed for arbitrary fields, including port data of merely bounded fiber \(L^2\) norm. Here are details giving finite constants for this regularization. Normalize Haar volume \(dg\) on \(G\) by left translation of the Euclidean tangent metric at identity. Take \(k\) from (22), \(l=2+4(1+kD_g)\), \(p=l/(l-1)\), \(k_s=kl,\ b_g=2D_g+6\). Let \(f\) be the Haar density of the \(k\)-word for the product input majorant \(\prod hM e^{K_0^2/2-h^2w_i^2/4}\,dw_i\), with one factor per scalar input. It dominates the actual law since \((hw+E)^2\ge h^2w^2/2-E^2\). Set
\[
 B_s=\max\{1,\ \|(1+\|g\|)^{b_g}f\|_{L^p(dg)}^{\,l}
                  \int_G \|g\|(1+\|g\|)^{-b_g}\,dg\},\qquad
 L_s=(c_{\min}l_\nu)^l ,
 \tag{30}
\]
where \(c_{\min}\) is (22) using \(K_0\) for \(|E|\). The density in (30) is an explicit coarea integral: divide the integral of the input density over the regular fiber of \(P\), with induced Euclidean measure, by its normal Jacobian **inside** that integral and divide the result by the Haar-to-induced-volume density at the output. The normal Jacobian is the product of the \(D_g\) nonzero singular values of \(dP\). The Haar-to-induced-volume density is the tangent volume change under left multiplication by \(g^{-1}\).

⟨2⟩1. **Finiteness of (30).** Choose a nonidentically zero active determinant \(J\) of the \(D_g\) projected output coordinates with respect to \(D_g\) input coordinates. Existence was proved in §9.1; its degree is at most \(kD_g\). For clarity, the following verifies the \(L^p\) integrability even near critical values. Insert any fixed polynomial growth weight in the pushforward density. For fixed inactive inputs the projected map has at most \(k^{D_g}\) *regular* preimages at a given output by the polynomial Bézout bound for isolated nonsingular solutions. By the area formula and \((\sum_{i=1}^{t}a_i)^p\le t^{p-1}\sum a_i^p\), the \(p\)-th integral of its projected density is bounded by \(k^{D_g(p-1)}\) times the integral of the \(p\)-th input density times \(|J|^{1-p}\) in the active inputs. Average the inactive inputs by Jensen with their normalized Gaussian law, keeping its finite total mass as a constant multiplier. Polynomial growth is absorbed in half the Gaussian decay. A Gaussian integral of \(|J|^{-(p-1)}\) with any positive Gaussian decay is finite: factor the polynomial in one scalar variable, use Hölder on the factors with exponent their count, and \(|x-z|\ge |x-\Re z|\). For a real center and any bounded Gaussian density the near-pole integral is at most its supremum times \(2/(1-kD_g(p-1))\), the complementary probability at most one for a normalized density. Iterate on the leading coefficient polynomial in the remaining variables. A nonzero constant terminates the induction, and exceptional vanishing leading coefficients have zero measure. Thus projected densities, even with arbitrary fixed polynomial weights on the input, belong to \(L^p\).

If \(a\) is the corresponding density on the embedded group with respect to induced volume and \(a_I\) its projection, then \(a(g)\le a_I(g_I)\) almost everywhere under this measure: coordinate projection has tangent Jacobian at most one, and is regular on the image of the nonvanishing active determinant. Integrating \(a^{p-1}\) against the original measure proves the same \(L^p\) bound on the group. The conversion factor in either direction between Haar and induced volume is at most \(\|g\|^{D_g}\) because left multiplication by \(g\) and its inverse have that tangent volume bound. This proves the claimed weighted norm is finite. For the other integral in (30), the induced volume of \(\{\|g\|\le t\}\) for \(t\ge1\) is at most
\({4W^2\choose D_g}^{3/2}2^{4W^2}(2t)^{D_g}\): choose at each point a coordinate projection with tangent Jacobian at least \({4W^2\choose D_g}^{-1/2}\) by Cauchy–Binet, then apply the area formula for each projection. The regular fibers have at most \(2^{4W^2}\) points, by the isolated-solution Bézout bound for the quadratic symplectic equations together with the fixed coordinates (independent generic linear combinations of those equations suffice locally at regular points). Haar volume costs at most one more \(t^{D_g}\). Summing on dyadic shells proves integrability.

⟨2⟩2. The group is unimodular (the adjoint determinant on the connected semisimple group is one), and \(1+\|g\|\) is submultiplicative. Young's convolution inequality \(l\) times with \(p=l/(l-1)\) bounds the \(k_s\)-word density by \(\|(1+\|g\|)^{b_g}f\|_p^l(1+\|g\|)^{-b_g}\). This majorant is bi-\(K\)-invariant, so the scalar averaging argument of (23) gives the upper inequality in (29), bounding its inverse first stretch by \(\|g\|\). For the lower inequality retain the seam submeasure on each \(k\)-word. This proves (29) including uniformity in energy. In particular with \(\int e_E=1\), \(R_s=B_s/L_s\) bounds \(\max e_E/\min e_E\). Define \(D_c=4+(K_0+W)/h\); then \(D_c^{-1}\le\lambda(E)\le\Lambda\).

⟨1⟩3. **A quadratic tilted bound uniform in energy.** Denote (20) with weight \(-1+t\) by \(\mathcal V_{E,t}\). In the following formulas \(V=4+(K_0+\max_i|v_i|)/h\) for one Gaussian column. Put
\[
 A_1=R_s(D_c\mathbb E V^3)^{k_s},\quad p_0=L_s/B_s,\quad
 G_1=2A_1/p_0,\quad C_2=8 A_1 e^{2(A_1+2G_1)},\quad
 C_1= R_s e^{2G_1}(D_c\mathbb E V^3)^{k_s}.
\]
Then for \(j\ge0,\ |t|\le1/2\),
\[
 \|\mathcal V_{E,t}^{\,j}1\|_\infty\le C_1\,\lambda(E)^j e^{C_2j t^2}. \tag{31}
\]

⟨2⟩1. Use the Markov law on one \(k_s\)-block obtained by multiplying its angular weight by \(e_E({\rm out})/[\lambda^{k_s} e_E({\rm in})]\). It integrates to one by the eigenfunction equation. Its endpoint transition \(P\) dominates \(p_0 e_E\,d\omega\) by (29). The \(Y=\log\) quotient stretch in this block satisfies \(\mathbb E_P e^{2|Y|}\le A_1\) from the product of the \(k_s\) norm bounds. Subtract the common transition at mass \(p_0\); the remainder has mass \(1-p_0\). Thus probability laws contract in total variation by \(1-p_0\) each step and converge by a geometric Cauchy bound to a unique invariant probability \(\beta_0\) (if \(p_0=1\), one step suffices). Put \(m(s)=\mathbb E_P[Y\mid s]\), \(m_0=\int m\,d\beta_0\). Then \(g_1=\sum_{i\ge0}P^i(m-m_0)\) has supremum norm \(\le G_1\) and solves \((I-P)g_1=m-m_0\).

⟨2⟩2. The increment \(Z=Y-m_0+g_1({\rm out})-g_1({\rm in})\) has conditional mean zero and \(\mathbb E_P e^{2|Z|}\le A_1 e^{2(A_1+2G_1)}\). Taylor expansion with \(|Z|^2 e^{|Z|/2}\le4 e^{2|Z|}\) gives \(\mathbb E_P e^{tZ}\le e^{C_2t^2}\). Consequently the sum of displacements divided by the number of blocks tends in probability to \(m_0\), uniformly in the initial state (sum the conditional variances, then add the bounded telescoping term). For initial Haar flags, the unnormalized critical weighted measure on any number of blocks differs after normalization from this Markov law by a bounded density ratio, at most \(R_s^2\), from the two endpoint eigenfunction factors. But its total displacement is symmetric in law by the angular identity of §8.4 applied to the full product conditional on its incoming passive plane and integrated in input angle. A symmetric law concentrating at \(m_0\) forces \(m_0=0\). Iterating the exponential bound and paying \(e^{2G_1}\) for endpoint changes gives (31) at complete blocks. Fewer than \(k_s\) remaining steps cost at most \((\mathbb E V^3)^{k_s}\) and \(\lambda^{-k_s}\le D_c^{k_s}\), proving the printed version.

⟨1⟩4. **Only a small part of a marked row can see a large partial quotient matrix.** We give finite-distance bounds to specify all onsets in (27). Choose \(s_1\) with \(5/6<s_1<\min(1,\gamma)\), for instance their midpoint with \(5/6\); put \(s_0=(2/3+2s_1-1)/2\), \(H=d^{s_1},\ H_0=d^{s_0}\). Let \(L=d^2,\ N=(2L+1)W,\ d\le n\le2d\), \(F_{\max}=M(1+1/h)\), \(m_f=\int f_h\,d\theta/\pi\), \(V_d=4+(K_0+d)/h,\ D_p'=V_d+h e^{H_0}\), \(C_3= (1+B_s)R_s D_c^{k_s}\). Use \(d\ge k_s+2,\ k_s\log V_d\le H/2\), \(t=H/[16(C_2+1)d]\le1/2\).

Discard samples with any \(|v_i|>d\) at total **squared** cost at most \(2N e^{-d^2/2}\) for the entire site projection. On the compact band discard exteriors of the marked segment with either resolvent norm above \(e^{H_0}\). At a given energy their probability is \(\le2MN e^{-H_0}\) by Wegner. Independently of the exteriors the absolute-mark density is \(\le h\pi a_*^2 C_3 \lambda^{n-1}\): apply the upper smoothing in (29) to the last \(k_s\) interior columns on the terminal field with fiber norm \(\le a_*\); bound the remaining positive iterates on continuous bounded scalar majorants by \(R_s\lambda^{n-1-k_s}\). This gives a discarded density \(\le h\pi a_*^2 C_3 \lambda^{n-1}2MN e^{-H_0}\). On the retained configurations both initial port chart norms and inverses are \(\le D_p'\); to use independence below simply discard bad **passive endpoint columns** before releasing the interior potential cap for upper estimates.

For each cut and each half-product traveling from its corresponding port, discard if its quotient norm exceeds \(e^H\). There are at most \(2(n+1)\) tests. Here is a bound per test, valid for either orientation:
\[
 h\pi D_p' F_{\max} C_3 a_* C_1(32/t)\,
 \lambda^{n-1}\exp[-tH/8]. \tag{32}
\]
To see this for a prefix of \(j\) columns, shorten to \(j'=\min(j,n-1-k_s)\). With the potential cap, its quotient norm must exceed \(e^{H/2}\) because the removed product costs at most \(V_d^{k_s}\). Drop the cap in the remaining positive integral, and use the fresh suffix smoothing just proved to bound its angular terminal function uniformly by \(C_3 a_* \lambda^{n-1-j'}\). The initial function is at most \(D_p' F_{\max}\). For a single area map of norm \(D\ge1\), let \(I_t\) be its mean inverse-\((1-t)\) stretch in input angle. Directly \(I_t\ge D^{-1+t}\) for \(0<t\le1/2\), and \(I_0\le 4(1+\log D)/D\): in singular coordinates split where the absolute expanding-axis component is \(\le D^{-2}\) (probability \(\le D^{-2}\), inverse stretch \(\le D\)); outside use \(1/(D|\cos\theta|)\) and integrate the secant, giving at most \(2\log(2D^2)/D\). It follows \(I_0\le(32/t)e^{-tH/4}I_t\) for \(D>e^{H/2}\), bounding \((1+\log D)D^{-t/2}\le 4/t\). Now (31) and \(C_2 j' t^2\le tH/8\) give (32). For a backward prefix use the swapped inverse blocks, whose laws, quotient metrics and port estimates coincide. In particular (32) concerns the norm of the **two-dimensional quotient** over the indicated passive plane, consistently with the four-dimensional counterexample in §8.

⟨1⟩5. **Isolation of a typical marked level by a second site integral.** Put \(\delta=e^{-32H}\), assume \(\delta e^{H_0}\le1/2\), and set
\[
 D_y=4N(1+8h^2e^{2H_0})\delta,\quad
 Z=1+e^{2H}(D_p')^2 F_{\max}/\min(1,m_f),\quad C_4=(1+F_{\max}+a_* R_s)^2 .
\]
On the retained set the squared-mark density at a given landing for marks having a different level within \(\delta\) is at most
\[
 h\pi C_4 Z^2 D_c^2\,\lambda^{n-1}\,N
       \sqrt{D_y\max(1,M,1/(\pi h))}. \tag{33}
\]

⟨2⟩1. By interlacing the operator with the terminal site \(x\) deleted has an eigenvalue \(E'\) within \(\delta\) of the real marking energy \(E\). Its unit eigenvector has squared mass on the segment columns at least \(1/(1+8h^2e^{2H_0})\). Indeed both exterior inverse norms at \(E'\) are \(\le2e^{H_0}\) by the resolvent identity, and each extension from a segment endpoint column costs at most \(2h e^{H_0}\) in norm. At some remaining site \(y\) on these columns the squared component is \(\ge1/[N(1+8h^2e^{2H_0})]\). At \(E+i\delta\) the imaginary diagonal resolvent at \(y\) for the \(x\)-deleted operator is therefore at least \(1/[2N(1+8h^2e^{2H_0})\delta]\) by its spectral sum. A scalar Schur complement shows this restricts \(v_y\) to an interval of length \(D_y\), centered at the real part of a shift depending on the remaining potentials, with \(v_x\) absent. We may sum over all \(\le N\) witnesses. No condition on where an eigenfunction is centered was used.

⟨2⟩2. First take \(0<y_1<n\). At the entrance to column \(y_1\) use the angular variable \(\theta\) from the **left-passive quotient**, and from the far side use the right-passive quotient, propagated backwards from the right port. Let their sample angular densities be \(f_1,f_2\). The intervening map \(B_y\) includes the one fresh column and the join, is area-preserving, and is independent of the angular variable. With both other half-products and all but \(v_y\) in the column fixed, the integral is the pairing of \(f_1,U_{B_y} f_2\) by §8. The incoming angle determines the original physical left port direction by inverting its quotient transfer and chart. Thus \(v_o=h\tan\theta_{\rm physical}\) is fixed at each incoming angle **independently of \(v_y\)**. In the deleted operator the only remaining dependence of the admissible interval's center on the angles is through this \(v_o\). In particular the interval can be imposed before integrating \(v_y\) for each fixed incoming angle.

Each of the two densities on the retained halves satisfies \(\|f_i\|_\infty\le Z\int f_i\,d\theta/\pi\). In fact transporting the physical function through its chart and half-product costs at most \(D_p'e^H\) in the supremum and at most that same factor in the reciprocal lower bound for its integral. For fixed half-products these are just the two angular change-of-variables formulas. With both densities replaced by these positive constant majorants, Cauchy–Schwarz in the **joint** measure \(d\theta/\pi\,\rho(v_y)dv_y\) costs at most \(\sqrt{M D_y}\): the indicator has this \(L^2\) bound by integration first at fixed angle, and \(\|B_y e_\theta\|^{-1}\) has joint \(L^2\) norm one by integration first at fixed \(v_y\). Singular joins on null sets have no effect. This argument retains the angle dependence of the short interval. Now release the good-half restrictions on the two nonnegative angular means. They are independent on the two sides. Their expectations, conditional on their source port data, are at most \(a_*R_s\lambda^{j_i}\), because they test \(\mathcal V_E^{j_i}1\) against a port function of normalized \(L^2\) norm at most \(a_*\), with \(j_1+j_2=n-2\). This gives the claimed cost per interior witness.

⟨2⟩3. At \(y_1=0,\ y\ne o\), use the **physical** left angle, so \(v_o\) is again fixed, and include the left chart and join in \(B_y\); the whole interior is propagated backwards from the right. Bound the fixed physical \(f_h\) by \(F_{\max}\) and use only the right-side density ratio \(Z\). This proves the same upper bound with \(\sqrt{MD_y}\). At \(y=o\) there is no fresh Gaussian integral beyond the port integration: the shift of the deleted diagonal is independent of \(v_o\). The physical angular fraction where \(h\tan\theta\) lies in its interval is at most \(D_y/(\pi h)\) since \(d\theta/dv_o\le1/h\). Cauchy–Schwarz uses the same unit \(L^2\) angular norm; the map from the physical port is independent of \(v_o\). At \(y_1=n,\ y\ne x\), use the incoming angle after all interior propagation from the left, and compose the join and the right chart into \(B_y\). Its output function is the fixed physical \(f_h\); the source potential is fixed by the incoming angle independently of \(v_y\). These three cases give (33), allowing \(D_c^2\) for the missing column powers. When transferring the indicator to a cut it is only the *slope*, not the length of the physical solution, that specifies \(v_o\). This is why the passive lift singularity does not enter (33).

⟨1⟩6. **Finite distance and horizon tests.** The following explicit upper bound \(D_{\rm bad}\) is for the expected **sum of squared omitted marks** across all landings in the box. Set
\[
 \begin{split}
 J_1={}&h\pi a_*^2 C_3(2MN e^{-H_0}+e^{-H}),\\
 J_2={}&2(2d+1)h\pi D_p' F_{\max} C_3 a_* C_1(32/t)\,e^{-tH/8},\\
 J_3={}&h\pi C_4 Z^2 D_c^2 N\sqrt{D_y\max(1,M,1/(\pi h))},\\
 D_{\rm bad}={}&2N e^{-d^2/2}+2d M q_0^d/(1-q_0)+2e^{-(K_0+d-4h)^2/2}\\
 &+2K_0 W h\pi a_*^2 C_3\Lambda^{2d}/(1-\Lambda)
 +2K_0 W(d+1)\Lambda^{d-1}(J_1+J_2+J_3).
 \end{split} \tag{34}
\]
Here \(t=H/[16(C_2+1)d]\) in \(J_2\). The first line of allowances in \(D_{\rm bad}\) discards large site potentials and the entire high-energy plateau as in §9.6. For distant landings \(n>2d\) use the smoothed absolute-mark bound of step 4 and sum the geometric series. On the retained distances and band, in addition to the stated bad events omit absolute endpoint products \(<e^{-H}\); their squared mass is bounded by \(e^{-H}\) times the absolute-mark density. All uses of absolute marks as upper bounds for squared marks use \(|u_j(o)u_j(x)|\le1\). This proves (34).

For a good level the difference from one of its ordinary normalized time row has absolute value at most \(e^H/(S\delta)\). This follows by expanding the row, using \(|\operatorname{sinc}(S\Delta)|\le1/(S|\Delta|)\) and \(\sum_k|u_k(o)u_k(x)|\le1\). The omitted rows have total absolute ordinary contribution at most \(N\sqrt{D_{\rm bad}P_{\rm box}}\): for each landing, truncate one factor of the time-dependent amplitude to omitted levels; the squared norm is bounded by \(N\) times their summed squared marks, and the full factor costs \(N\) times its summed squared marks. Apply Cauchy–Schwarz in time, disorder and landings. Subtract their diagonal terms as well. Hence for \(e^{d^\gamma}\le S\le e^{\beta d^2/4}\) an explicit full-geometry relative error is
\[
 \frac{e^{33H-d^\gamma}+D_{\rm bad}/F_*+N\sqrt{D_{\rm bad}/F_*}
       +(4h\sqrt U e^{-\beta d^2/4}+C e^{-\beta d^2/8})/F_*}
 {1-C e^{-\beta d^2/8}/F_*}. \tag{35}
\]
Use the test \(C e^{-\beta d^2/8}<F_*\). For comparisons using (10) with the full transverse box in (34), include the sufficient test \(d^2\ge W\), so the centered square contains all rows. For the rest, \(S\ge e^{\beta d^2/4}\), use \(D_*(1+\beta d^2/4)^4 e^{-\beta d^2/4}/F_d\) from (13) once \(\beta d^2/4\ge3\), since that bound decreases with \(S\). The printed tests and bounds permit arbitrary fixed accuracy with explicit constants. To verify the limit, \(2s_1-1>s_0>2/3\), so the loss in (28) is dominated both by \(H_0\) and by \(tH/8-H_0\). The factors of \(D_p'\) contribute at most \(H_0+\log(1+h+V_d)\) each in the log. In \(J_3\) the gain \(16H\) from the interval dominates \(4H\) from \(Z^2\) and all multiples of \(H_0\). The distant landings have gain \(-d\log\Lambda>0\) and the tail band has \(q_0<\Lambda\). These strict exponent comparisons survive the finite powers of \(N,d\), proving (27). This proof of a strip time bound needs no deterministic lower level spacing and gives no width-uniform \(5/6\) for the lattice.

## 11. Polynomial plateau floor and the late half of the square-root law

**Statement.** At every fixed strip width and disorder, for every \(\gamma>1/2\),
\[
 \sup_{\log(\sigma T)\ge d^\gamma}|f_{W,d}(T)-1|\ \longrightarrow\ 0 .
 \tag{36}
\]
The improvement over §10 comes from a polynomial floor at the *exact* base \(\Lambda\). The construction rotates independent pieces cut out by the minorant (22), rather than rotating the physical Gaussian sample at a random angular maximum. All probabilities in the construction are integrals, not Monte Carlo estimates.

⟨1⟩1. **Splitting into pieces with independent outgoing flags.** Fix \(E_*\) maximizing (21), and group \(k\) columns at a time with the seam length from (22). Split each \(k\)-word law into the two positive measures \(S=c\nu_0,\ R=\mu^{*k}-S\), lifting to column paths as in §9.1. In this section \(S,R\) inside a word are measures, not a time or a radius. Write \(\Delta=\Lambda^k,\ s=c l_\nu,\ a=s/R_s,\ B_0=k\log(4+R_{\rm cap})\), where \(R_{\rm cap}\) is the cap in (22). For initial invariant flag, the angular ground-state change of measure as in §10.3, now over \(k\) columns, bounds the unnormalized critical weight on any marked-path event of length \(j\) grouped steps by \(R_s\Delta^j\) times its Markov probability. It applies also with the \(R/S\) labels retained. In that Markov law the probability of the \(S\) choice is \(\ge a\), since it equals \(s/(\Delta e_E({\rm in}))\) when \(\int e_E=1\). For the sum \(X\) of the \(k\) logarithms of the single-column norm bounds \(V\) in §10.3, the Markov conditional expectation of \(e^X\) is at most \(A_2=R_s(D_c\mathbb E V^2)^k\). On an \(S\) step use the alternative deterministic log product bound \(B_0\) instead of \(X\); the encoded paths satisfy the centered control cap regardless of \(V\).

Set \(t_0=a/[2(1+A_2)]\). The one-step Markov kernel restricted to \(R\) and weighted by \(e^{t_0X}\) has mass at most \(1-a/2\) by convexity \(e^{t_0X}-1\le t_0(e^X-1)\). A completed piece has word \(R^{j-1}S\) and proxy height \(V_{\rm piece}=\sum_{\rm preceding\ R}X+B_0\). For paths of total grouped length \(2m\), ending in an \(S\) step, the critical mass of those with any piece proxy \(>B\) is at most
\[
 R_s\Delta^{2m}(2m)(2/a)e^{B_0-t_0 B}. \tag{37}
\]
Indeed allow every starting index, bound the \(S\) step's weighted probability by \(e^{B_0}\), sum \((1-a/2)^{j-1}\), and use the Markov bound on the remaining unconstrained steps. This estimate does not require independence of pieces in the changed Markov law.

⟨1⟩2. **Balanced displacement at deterministic length.** In a half of \(m\) grouped steps with initial invariant flag, retain the last step as \(S\). Its critical mass is at least \(s\Delta^{m-1}/R_s\ge a\Delta^m\) by positivity of the eigenfunction. The total log displacement in this half has symmetric critical law: condition on its full product and incoming plane, integrate the incoming angle, and use §8's exact evenness identity. Moreover after its last \(S\) the outgoing flag has invariant probability independently of the displacement and all earlier height data, since left \(K\)-multiplication of this last product preserves its norm on the incoming quotient and randomizes the output. This remains true if one records the proxy \(B_0\) for the last step instead of recording its individual controls. Take \(D_1=1+\log(2R_s A_2/a)\). Outside \([-mD_1,mD_1]\) the mass is at most \(R_s\Delta^m(A_2e^{-D_1})^m\le a\Delta^m/2\), using \(|Y|\le X\) and the unsplit Markov bound. For two consecutive such halves, group the first displacement and the negative of the second into the same unit-width bin. By the independence just proved and symmetry the corresponding mass is at least \(p_m\Delta^{2m}\) with
\[
 p_m=a^2/[4(2D_1m+3)].
\]
Thus in **all** words of length \(2m\) ending with \(S\), a mass at least this large has total displacement in \([-1,1]\).

⟨1⟩3. **Rotation with an explicit cost.** Take
\[
 B_m=t_0^{-1}\,[B_0+\log(8mR_s/(a p_m))].
\]
By (37) discarding any piece with proxy above \(B_m\) costs at most half the last floor. In the remaining balanced words ending with \(S\), rotate the *whole pieces* at a largest preterminal partial sum of their displacements. The rotated seam partial sums are all \(\le1\), including at wraparound. To verify the measure inequality behind this rotation, condition on the number of pieces. In the unnormalized critical measure with initial Haar flag, the joint measure of their lengths, displacements and proxies is the product of their individual submeasures: at each \(S\) the outgoing flag is independent Haar, even conditioned on the statistics listed, by step 2. Thus cyclic permutations preserve this measure and its restrictions on total length, displacement and maximal proxy. Each orbit has at most \(2m\) starting positions and at least one good one. This proves an open-word critical mass at least \(\Delta^{2m}p_m/(4m)\), with every left log height at every column \(\le1+B_m\) and final height in \([-1,1]\). The within-piece conclusion uses the proxy bound on all partial product and inverse norms. One may impose just the constraints on seam heights and proxies, so the final outgoing flag is still independent Haar. A lower bound on the minimum intermediate height would cost more and is unnecessary for the plateau.

⟨1⟩4. **Restore the physical ports.** Use \(n-1=(2m+2)k\) interior columns, with one additional \(S\) block at each end. Choose \(m=\max(1,\lceil(d-1)/(2k)\rceil)\), so \(n\ge d\) and \(n-d\le4k+1\) for \(d\ge2\). Use the same exterior event, \(D_p,a_p,a_*,D_{\rm ext}\) and restricted port functions as in §9. Condition on these exterior data. The left \(S\) block sends its measure to \(s m_L\,d\omega\); the right \(S\) block viewed backwards gives \(s m_R\,d\omega\). Its backward sublaw has product distribution \(c\nu_0\) after swapping pair coordinates; its columns have the same deterministic bound \(B_0\) for all partial products in either direction. At the join just before the right \(S\) block, the two independent passive planes and the mean angular densities are invariant by the preceding steps. Restricting that join to \(s(F,G)\ge1/2\) costs only the fixed factor \(p_W/3\) including its inverse-stretch weight. Therefore good absolute mass is at least \(h\pi\Lambda^{n-1}b_{\rm abs}\), where the conservative choice
\[
 b_{\rm abs}=a_p^2 s^2 p_m p_W/(12m)
\]
uses \(\Delta^{2m}\ge\Lambda^{n-1}\). The extra left seam shifts the log displacement by at most \(B_0\). Thus the left quotient norms through that join, starting with unit left quotient, are \(\le e^{2B_0+B_m+1}\) and at the join its norm is \(\ge e^{-B_0-1}\). These scalar controls do not yet bound the physical lifts.

⟨1⟩5. **All intermediate lifts have polynomial cost.** Let
\[
 \epsilon_W=1/[16W^2(W+1)],\qquad D_W=\mathbb E_{\rm Haar}s(F,G)^{-\epsilon_W},
 \qquad
 b_{\rm cut}=\min\{1/2,[b_{\rm abs}/(2(n+1)a_*^2 C_3^2 D_W)]^{1/\epsilon_W}\}.
\]
The Haar integral is finite: the Cayley-coordinate determinant of §9.4 is a rational function with numerator degree at most \(2W(W-1)\) (each real entry has numerator and denominator degree at most \(2W\)). In any bounded chart apply the negative-polynomial-moment argument of §10.2 to this numerator, since its degree times \(\epsilon_W\) is less than one. The compact-domain integral is dominated by a multiple of a Gaussian integral. For \(W=1\) take \(D_W=1\).

At each cut in the original unrestricted interior law, the absolute mass with \(s(F,G)<b_{\rm cut}\) is at most \(h\pi a_*^2 C_3^2\Lambda^{n-1}D_W b_{\rm cut}^{\epsilon_W}\) if \(n-1\ge2k_s\). In fact a side with \(j\ge k_s\) columns sends its initial angular measure to one dominated by \(a_* B_s R_s \Lambda^{j-k_s}d\omega\) by testing a nonnegative function, applying (29) at the outgoing end, then the eigenfunction comparison. If both sides are long, integrate their two dominating measures as in §9.4. If one side is shorter, hold its passive plane fixed, use the other side's uniform measure, and bound the angular pairing by the short side's unitarily preserved fiber norm \(a_*\) via Cauchy–Schwarz. The factor \(D_c^{k_s}\) in each \(C_3\) includes even the cost of dropping short-side decay. Rotational invariance and Markov's inequality give the stated bad-plane probability. This unrestricted bound upper bounds exceptions in every sublaw just constructed. Summing over the cuts leaves at least \(h\pi\Lambda^{n-1}b_{\rm abs}/2\) of absolute mass.

Through the join before the last block the physical lifts therefore have norm \(\le(1+1/b_{\rm cut})e^{2B_0+B_m+1}\). Within the final block also allow its full product bound \(e^{B_0}\). Set \(K_{\rm lift}=(1+1/b_{\rm cut}) e^{3B_0+B_m+1}\). At the distinguished join the right quotient has norm \(\ge e^{-B_0-1}/3\); propagating it to the right endpoint inside the last block costs at most \(e^{B_0}\) from below. The physical slope restrictions give \(|s_Ls_R|\ge e^{-2B_0-1}/(6D_p^2)\). The squared full norm costs at most \(K_{\rm lift}^2(n+1+2h^2D_{\rm ext}^2)\). After exterior probability and energy integration the boxed plateau thus obeys the polynomial floor
\[
 F_{\rm poly}=
 \frac{2e^{-1/2}}{\sqrt N}\,
 \frac{h\pi\Lambda^{n-1} b_{\rm abs}\, e^{-2B_0-1}}
 {24 D_p^2 K_{\rm lift}^2(n+1+2h^2D_{\rm ext}^2)}\ \le P_{\rm box}. \tag{38}
\]
Here \(L=d^2,\ d^2\ge n+1\). Every factor dividing \(\Lambda^d\) has at most polynomial growth in \(d+1\): \(p_m^{-1}\) is linear, \(b_{\rm abs}^{-1}\) is quadratic, \(b_{\rm cut}^{-1}\) is at most a constant times \((d+1)^{3/\epsilon_W}\), \(B_m\) grows at most \(2t_0^{-1}\log(d+1)\) plus a constant, and \(N=(2d^2+1)W\). Equation (38) retains the full constants.

⟨1⟩6. **Applying the late-time estimate.** In §10 steps 4–6 take any \(1/2<s_1<\min(1,\gamma)\), \(s_0=s_1-1/2>0\). Use (38) for \(F_*\) in (35). Equation (32) saves \(\exp[-d^{2s_1-1}/(128(C_2+1))]\) before the \(D_p'\) factor, whereas \(H_0=d^{s_0}\) has the strictly smaller power. The good-row error and every other term of (34) now vanish even after division by the polynomial floor and multiplication by any fixed power of \(d\). This proves (36). In particular all distance and time requirements for a growing-width application of this **upper** bound are explicit: use (7) or (10), (22), (29)–(35), (38) with that width, require the displayed side conditions, and require the bound (35) and the larger-time bound following it to tend to zero. This supplies no power or logarithmic growth of \(W\) for the square-root upper bound; the constants in the group regularization and in the power in (38) are width dependent.

## 12. On a fixed strip the zero-width Abel rate equals the plateau rate

**Statement.** For every fixed \(W,h\),
\[
 r_{W,0}^{\rm A}(h)=r_W(h). \tag{39}
\]
This theorem takes distance to infinity **before** sending Abel width to zero. The plane version of this interchange remains open. The proof uses ideal transmitting contacts and a joining allowance independent of sufficiently small positive \(\eta\).

⟨1⟩1. **Real contact transmission.** In pair coordinates put \((u_{j+1},u_j)=2^{-1/2}(a_j+b_j,-i a_j+i b_j)\). At the two ends of a finite segment its scattering matrix maps the incoming pair \((a_{\rm left},b_{\rm right})\) to \((b_{\rm left},a_{\rm right})\). Denote its blocks by \(\left(\begin{smallmatrix}r&t'\\t&r'\end{smallmatrix}\right)\), using local symbols in this section only. The equations for incoming data give the slab inverse with \(-ihI\) added on each end (twice if the ends coincide), and \(t=2hG^{\rm contacts}_{n,1}\) when \(b_{\rm right}=0\). Indeed the left boundary value is \(i u_1-i\sqrt2 a_{\rm left}\) and the right outgoing value is \(i u_n\). For \(\eta>0\) the inverses exist by dissipation. At real energy a null vector has zero end amplitudes by taking imaginary parts, then vanishes by the recurrence. The scattering matrix is a contraction: subtract the flux \(\|a_j\|^2-\|b_j\|^2\) at the right boundary from that at the left, obtaining \(2\eta\sum_{j=1}^n\|u_j\|^2/h\) by telescoping the imaginary parts of the column equations. It is unitary at real energy.

At real energy the transfer \(g\) admits a decomposition \(K_1\operatorname{diag}(e^{x_1},\ldots,e^{x_W},e^{-x_1},\ldots,e^{-x_W})K_2\), \(x_1\ge\cdots\ge x_W\ge0\), \(K_i\in K\). To see this diagonalize \(g^t g\): the symplectic identity pairs its orthonormal eigenvectors above one with their \(\mathbb J\) images at reciprocal eigenvalues. In its unit eigenspace choose orthonormal complex pairs. Its positive square root is symplectic by this diagonalization, and the orthogonal polar factor is symplectic. In the flux basis a compact factor acts by \((U,\overline U)\), with \(U\) unitary, producing no reflection, left-to-right transmission \(U\), right-to-left \(U^t\). Solving \(b_{\rm right}=0\) for the diagonal stretch factor gives \(t=\operatorname{diag}(1/\cosh x_i)\), since the diagonal and off-diagonal flux blocks are \(\cosh x_i,\sinh x_i\). Thus \(\|t(0)\|_F^2\ge e^{-2x_W}\).

⟨1⟩2. **The weakest stretch can be small at the marked exponential cost.** For a fixed real \(g\) let \(B_t(g)=\int\|g^{[F]}e\|^{-1+t}d\omega\). Then for \(0<t\le1/2\),
\[
 B_0(g)\le e^{-x_W}[1+W(x_1+x_W)],\qquad B_t(g)\ge e^{-(1-t)x_W}/W .
\]
Indeed a flag specifies a Lagrangian \(L\) and a hyperplane \(F\) within it; the uniform law first chooses uniform \(L\), then uniform real unit normal \(e\) modulo sign in \(L\). The quotient stretch is the height of \(g e\) over \(gF\), whose reciprocal is \(\|(g|_L)^{-*}e\|\) using Euclidean volume within \(gL\). The least stretch on \(L\) is at most \(e^{x_W}\) by the singular-value min-max principle, giving the lower inequality after averaging an absolute coordinate of the unit normal to power \(1-t\), whose mean is at least its mean square \(1/W\). For the upper inequality the least stretch is at least \(e^{x_W}m(P_X|L)\), where \(X\) is the expanding input Lagrangian, and also at least \(e^{-x_1}\). For Haar \(L\), \(\Pr\{m(P_X|L)<u\}\le Wu,\ 0\le u\le1\). In fact fix \(X=\mathbb R^W\) in complex coordinates and \(L=V\mathbb R^W\), \(V\) unitary. Insert an independent Haar scalar phase. The squared singular values of \(\Re(e^{i\phi}V)\) are the eigenvalues of \((I+\Re(e^{2i\phi}V^t V))/2\). The real and imaginary parts of the symmetric unitary \(V^t V\) commute, hence a real orthogonal basis gives values \(\cos^2(\phi+\theta_j)\). The angular probability for each absolute cosine to be \(<u\) is \(2\arcsin(u)/\pi\le u\). Integrating the union bound up to the cap \(e^{x_1+x_W}\) for the reciprocal proves the first inequality.

In an \(m\)-column block the Haar average of \(B_0\) is \(b_m\ge\lambda(E)^m/R_s\) on the compact band used above. Discard \(\max|v_i|>m\), at cost \(\le2mW e^{-m^2/2}\) since \(B_0(g)\le1\). On the rest \(x_1\le L_m=m\log[4+(K_0+m)/h]\). Discard \(x_W>m^{3/4}\) at cost at most
\[
 W(1+2W L_m) C_1\lambda(E)^m
       \exp[C_2mt^2-t m^{3/4}]
\]
by the two inequalities and (31). Take \(t=\min(1/2,m^{-1/4}/[2(1+C_2)])\). For all \(m\) at which the sum of the two discarded bounds is \(\le\lambda(E)^m/(2R_s)\), the probability of the retained set is \(\ge\lambda(E)^m/(2R_s)\) since \(B_0\le1\). Those tests hold eventually. In particular
\[
 \mathbb E\|t_m(0)\|_F^2\ge e^{-2m^{3/4}}\lambda(E)^m/(2R_s). \tag{40}
\]

⟨1⟩3. **A join retaining a single transmitting mode.** Put \(C_J=100(1+W)2^{2W}\), \(\epsilon=1/(4 C_J\sqrt W)\) and restrict the seam law (22) to \(\|g\|\le1+\epsilon\), of mass \(c p_\epsilon,\ p_\epsilon=\nu_0\{\|g\|\le1+\epsilon\}>0\). Its orthogonal polar factor \(K_U\) is Haar in \(K\), by left invariance. The real product differs from this factor in operator norm by at most \(\epsilon\), by reciprocal singular values. For
\[
 0<\eta/h\le\min(1,\epsilon/[k(5+R_{\rm cap})^{k-1}])
\]
the same \(k\)-column Gaussian path at \(E+i\eta\) differs from its real product by at most \(\epsilon\), by telescoping and its cap on each factor. Its scattering matrix consequently differs in norm by at most \(20\epsilon\) from the reflectionless compact scattering matrix. Indeed in unitary flux coordinates write the transfer as \(\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\); the scattering matrix has blocks \(-D^{-1}C,D^{-1}, A-BD^{-1}C, BD^{-1}\). Here \(\|D^{-1}\|\le1/(1-2\epsilon)\), \(\|B\|,\|C\|\le2\epsilon\), and the difference of the two inverse diagonal blocks costs at most \(2\epsilon/(1-2\epsilon)\). Summing the four block differences gives the stated allowance.

For arbitrary left and right segments let \(t_L,t_R\) be their forward transmissions and \(r_L',r_R\) their interior-facing reflections. If \(S_c\) is the seam scattering matrix, set \(D=I-\operatorname{diag}(r_L',r_R)S_c\). The two waves incident on the seam are \(D^{-1}(t_L a_{\rm left},0)^t\), and the total transmission numerator after multiplication by \(\det D\) is
\[
 t_R[t_c\ \ r_c']\,\operatorname{adj}(D)\binom{I}{0}\,t_L .
\]
These equations follow by reflecting the two outgoing seam waves back from the two segments. For \(\eta>0\) the facing reflections have norm strictly below one (a nonzero one-sided incidence cannot give zero interior solution, by the endpoint equations and the positive flux loss). Thus \(D\) is invertible, and \(|\det D|\le2^{2W}\). For the ideal seam \(K_U\) the middle numerator is \(U\operatorname{adj}(I-r_L' U^t r_R U)\) by block elimination, also by polynomial continuity if a block is singular. Replace \(U\) by \(e^{i\phi}U\) and divide off \(e^{i\phi}\); the numerator is a polynomial in \(e^{2i\phi}\) with constant coefficient \(t_R U t_L\). Angular orthogonality and Haar averaging give mean squared Frobenius norm at least \(\|t_R\|_F^2\|t_L\|_F^2/W\), since \(\mathbb E U t_Lt_L^* U^*=\|t_L\|_F^2 I/W\).

The change of the numerator for the actual seam is bounded by \(C_J\epsilon\|t_R\|_F\|t_L\|_F\): both \(D\)'s have norm \(\le2\), their difference costs \(20\epsilon\); adjugates are transposed \((2W-1)\)-st exterior powers up to orthogonal sign factors, so their difference costs at most \((2W-1)2^{2W-2}20\epsilon\) by tensor telescoping. The outgoing seam row has norm \(\le1\). Reverse triangle inequality in the probability \(L^2\) norm and the determinant bound therefore give, with \(\mathcal T_m(\eta)=\mathbb E\|t_m(\eta)\|_F^2\),
\[
 \mathcal T_{p+k+q}(\eta)\ \ge\
 c_J\,\mathcal T_p(\eta)\mathcal T_q(\eta),\qquad
 c_J=c p_\epsilon/(4W\,2^{4W}). \tag{41}
\]
The bound holds conditionally on both outside segments before averaging. Both the cap and the real sublaw are taken on the fresh Gaussian columns; no random complex compact rotation is postulated at positive width.

⟨1⟩4. **Take limits in the required order.** At fixed positive \(\eta\), adding each ideal contact to a bare slab multiplies its transmission on the corresponding side by a factor with both norm and inverse norm at most \(1+h/\eta\) by the resolvent identity (the unloaded and loaded inverses have norm \(\le1/\eta\)). Thus \(\lim_m\mathcal T_m(\eta)^{1/m}=\lambda_W(E,\eta)\) by §3. Iterate (41) at a fixed block length \(m\), taking the number of blocks to infinity first. This gives \(\lambda_W(E,\eta)\ge[c_J\mathcal T_m(\eta)]^{1/(m+k)}\). At fixed \(m\), the contact inverse exists at real energy samplewise by step 1 and scattering is contractive, so dominated convergence gives \(\mathcal T_m(\eta)\to\mathcal T_m(0)\). Now send \(m\to\infty\) using (40) at \(E=E_*\). The Abel rate formula in §3 yields \(r_{W,0}^{\rm A}\le-\log\Lambda\). The converse is §6.3, proving (39). This gluing cost is specifically for finite \(W\); (41) does not give a dimension-free contact lower bound on \(\ell^2(\mathbb Z)\).

## 13. The small gaps at width two and the missing early-time estimate

**Statement.** In the box \(L=d^2\), mark a landing \(x_1\ge d\) and a level with probability proportional to the **annealed squared marks** (divide their expected sum by \(P_{\rm box}\)). Write \(\Delta_j\) for the distance to the nearest other level in scaled energy. For every fixed \(W,h\), every \(0<\alpha<1/2<\gamma\),
\[
 \Pr_{\rm mark}\{e^{-d^\gamma}<\Delta_j<e^{-d^\alpha}\}\longrightarrow1. \tag{42}
\]
The exceptions even cost less than any inverse power of \(d\) times the plateau. This is a level-resolution statement. The ordinary first crossing also involves signed contributions from the nearby spectral subspace.

⟨1⟩1. **Small radial range loses a factor per block of order \(H^2\).** With \(\nu_0\) of (22), put
\[
 v_\nu=l_\nu^{-1}\int\!\int\|g^{[F]}e\|^{-1}
           (\log\|g^{[F]}e\|)^2\,d\omega\,d\nu_0>0,\quad
 a_0=c_{\min}l_\nu/R_s .
\]
Positivity holds on an open set: at a coordinate passive plane take a diagonal symplectic matrix stretching its last quotient coordinate by \(3/2\), and take the unit line in that coordinate. The tilted seam displacement is symmetric, with modulus \(\le\log2\). Its characteristic function is real and for \(|t|\le1\) belongs to \([0,1-v_\nu t^2/4]\), by the cosine bound. In the ground-state norm \(\|H/e_E\|_\infty\), the \(k\)-column transfer with imaginary tilt \(it\) therefore has norm at most \(\lambda(E)^k(1-a_0 v_\nu t^2/4)\). In fact split \(R+S\) as in §11.1, dominate the remainder by its untilted kernel, and observe that the seam kernel multiplied by its characteristic function is exact in every fiber by bi-invariance. Its ground-state transition has mass \(\ge a_0\).

For \(H=d^\alpha\ge1\) put \(j_H=\lceil 2^{16}\pi(1+H)^2/(a_0v_\nu)\rceil\). For a block of \(k j_H\) columns, restricting its total displacement \(s\) to \([-4H,4H]\) costs a norm factor at most \(1/2\) beyond \(\lambda(E)^{k j_H}\), in that same norm. Indeed \(4\sinc^2(s/(8H))\) dominates the indicator; it is the transform of four times a triangular probability density supported on \([-1/(4H),1/(4H)]\) with maximum \(4H\) before multiplication. Dominate the positive restricted kernel by this positive multiplier, then integrate the complex tilted powers. The norm multiplier is at most \(16H\int_{\mathbb R}e^{-j_H a_0v_\nu t^2/4}\,dt\le1/2\). If a whole trajectory has range \(\le4H\), each disjoint complete block satisfies this restriction. Reserve \(k_s\) columns for terminal smoothing. The absolute-mark density of these trajectories is consequently \(\le h\pi a_*^2 C_3 \lambda^{n-1}2^{-\lfloor(n-1-k_s)/(k j_H)\rfloor}\) at \(n\ge1+k_s\), by composing the positive block bounds. The range here is for the left quotient log stretch over all column steps, including the initial zero.

⟨1⟩2. **A deep minimum gives two quasimodes.** Use the compact band and \(d\le n\le2d\); allowances for their complements and for large potentials are the first terms of (34). Discard absolute marks below \(e^{-H/10}\) at squared cost \(\le e^{-H/10}\) times the absolute-mark density. Discard either exterior norm above \(e^{H/10}\) at density cost \(\le2MN e^{-H/10} h\pi a_*^2 C_3\lambda^{n-1}\), and any cut with passive transversality \(s(F,G)<e^{-H/10}\) at cost \(\le(n+1) h\pi a_*^2 C_3^2\lambda^{n-1}D_W e^{-\epsilon_W H/10}\), by the unrestricted estimate of §11.5. Discard also the range-\(\le4H\) event of step 1. Each of these density bounds integrates over at most \(2K_0 W(d+1)\) energy-length times landing count. After division by (38) every cost beats every inverse polynomial because \(\alpha>0,\ 1-2\alpha>0\). This gives finite numerical allowances for any prescribed precision.

For a normalized remaining marked eigenvector both endpoint moduli are at least \(e^{-H/10}\). Its initial quotient norm is \(\ge e^{-H/10}/(V_d+h e^{H/10})\ge e^{-H/2}\) as soon as \(V_d+h e^{H/10}\le e^{2H/5}\). Every subsequent quotient norm is \(\le1\), by orthogonal projection of a two-column pair of a normalized state. Hence the upper excursion is \(\le H/2\); the retained range forces some relative log height \(<-3H\). At that cut the full pair norm is \(\le(1+e^{H/10}) e^{-3H}\le e^{-2H}\) for \(H\ge2\). Split the eigenvector at the corresponding column bond into its left and right pieces. They have disjoint support, each has norm \(\ge e^{-H/10}\), and each has residual under \(\widetilde H-E\) of norm \(\le h e^{-2H}\), by the two boundary components. On their two-dimensional span the residual on any unit vector is at most \(\sqrt2 h e^{-19H/10}\). When this is \(<e^{-H}\), the spectral projection on \((E-e^{-H},E+e^{-H})\) has rank at least two: otherwise a unit vector of the span perpendicular to the projection violates the residual bound by the spectral theorem. This gives the upper bound on the gap in (42). For the lower bound use (33)–(34) and (38) with \(1/2<s_1<\min(1,\gamma)\), so \(e^{-d^\gamma}<e^{-32d^{s_1}}\) eventually. This completes the two-sided gap law without treating a small gap as an early-time cancellation.

⟨1⟩3. **Exact remaining signed term.** Here is a sufficient analytic estimate for the open early-time side solely on the finite strip problems above. For each retained mark take the first cut satisfying the full-pair bound of step 2. Let \(D_j\) be the orthogonal projection onto the two normalized disjoint pieces; it is computable from the real marked solution in (18). Let \(B_{\eta,j}=\eta^2[(\widetilde H-E_j)^2+\eta^2]^{-1}\). For each \(0<\alpha<1/2\), it suffices to prove
\[
 \sup_{e^{-d^\alpha}\le\eta\le1}
 \frac{\left|\mathbb E\sum_{\rm retained\ } b_j
  \langle x|(I-D_j)B_{\eta,j}(I-D_j)|o\rangle\right|}{P_{\rm box}}
 \longrightarrow0 ,\qquad b_j=u_j(o)u_j(x). \tag{43}
\]
The sum includes the landings. The average in (43) is exactly the signed version of the two-port integral (18) with that observable inserted; the only additional inverse is at complex energy, tridiagonal in the column index. Its width is \(2W\) in the transfer representation, also when the strip has just two rows.

Indeed the boxed Abel probability at mean time \(1/\eta\) is exactly \(\mathbb E\sum b_j\langle x|B_{\eta,j}|o\rangle\) by integrating each cosine (the resolvent convention is Abel width \(\eta/2\)). Omitted signed rows cost at most \(N\sqrt{D_{\rm omitted}P_{\rm box}}\) by the time-pair Cauchy–Schwarz argument of §10.6. On the good span \(\|(I-B_{\eta,j})D_j\|\le\sqrt2 h e^{-19H/10}/\eta\) by applying the spectral theorem to the residual. As \((D_j)_{xo}=0\), the difference from (43) per signed prefactor has modulus \(\le3\sqrt2 h e^{-19H/10}/\eta\): expand into the two cross blocks and the compression to \(D_j\). The expected absolute marks of retained rows sum to at most \(2K_0 W(d+1)h\pi a_*^2 C_3\Lambda^{d-1}\). With \(\eta\ge e^{-H}\), the error divided by (38) tends to zero. The Abel cut error from (12)'s instantaneous proof is \(\le8h\sqrt U\,e^{-\beta d^2/2}/\eta\). The ordinary window of length \(S=1/\eta\) costs at most \(\mathrm e\) times this Abel probability, by positivity. For \(S\le1\) use the factorial bound in §6.2. These inequalities prove sufficiency of (43) for the exponent lower bound. On a two-dimensional near-level space the complementary block would be small if its whole spectrum were far from the marking energy; (42) gives no such exclusion of further levels.

⟨1⟩4. **An explicit unbounded transverse schedule for the late estimate.** For fixed \(h,\gamma>1/2\) choose \(s_1,s_0\) as in §11.6. At integer \(d\), take the largest \(j\le d\) such that at **every** integer width \(1\le w\le j\) all side conditions for (35) with (38) hold and both its error bounds (moderate and very large \(S\)) are at most \(1/j\); use zero if the set is empty. This defines \(W_*(d;h,\gamma)\) from the displayed integrals and scalar comparisons. It tends to infinity: for each fixed \(j\) there are just \(j\) eventually successful tests. Uniform late convergence in (36) holds for every \(1\le W(d)\le W_*(d;h,\gamma)\) eventually. This diagonal schedule comes with no assertion that it reaches \(c\log d\); in particular it supplies no overlap with the sufficient **linear** geometric width in (16).

⟨1⟩5. **Explicit square-root scales with logarithmic allowances.** Here is a quantitative refinement that uses the polynomial floor directly. All quantities below use the width under consideration. Put
\[
 A_d=2+d+N+\Lambda^{d-1}/F_{\rm poly},\quad
 H_0=100\log A_d,\quad
 H_+=100H_0+\sqrt{32768(C_2+1)dH_0},\quad
 B_\nu=1+2^{18}\pi/(a_0 v_\nu),\quad
 H_-=\sqrt{d/(1000k B_\nu\log A_d)}.
\]
For fixed \(W,h\) these formulas give \(H_+=O(\sqrt{d\log(d+1)})\) and \(H_-^{-1}=O(\sqrt{\log(d+1)/d})\). This follows because (38) bounds \(A_d\) by a polynomial at fixed width and \(A_d\ge d+2\). They yield
\[
 \sup_{\log(\sigma T)\ge34H_+}|f_{W,d}(T)-1|\longrightarrow0,\qquad
 \Pr_{\rm mark}\{e^{-32H_+}<\Delta_j<e^{-H_-}\}\longrightarrow1 . \tag{44}
\]

For the first bound use \(H=H_+\) in (32)–(35), replacing \(d^\gamma\) by \(34H_+\) and \(F_*\) by (38). The proofs of those inequalities used only their displayed size tests on \(H,H_0,t,\delta,V_d\); the power choices were for taking limits. The new choices satisfy \(tH/8\ge256H_0\), \(H\ge100H_0\), and eventually \(t\le1/2,\ k_s\log V_d\le H/2,\ \delta e^{H_0}\le1/2\). For explicit verification of the remaining power counts, in (34) divide the last line of band costs by \(F_*\): each of \(d+1,N,\Lambda^{d-1}/F_*\) is \(\le A_d\). Also \(D_p'\le [4+(K_0+1)/h+h]A_d e^{H_0}\) and \(1/t\le16(C_2+1)A_d\) when \(H\ge1\). Then \(N^2\) times the normalized \(J_1,J_2,J_3\) contributions are bounded, respectively, by fixed width-dependent multiples of \(A_d^5(e^{-H_0}+e^{-H})\), \(A_d^7e^{-255H_0}\), and \(A_d^{10}e^{-12H+5H_0}\), with their full constants retained by (33)–(35). The distant-landing and energy exceptions still have exponential or Gaussian gains. Thus (35) tends to zero; its finite-distance accuracy test and the large-time alternative below it apply unchanged. This argument also gives the lower gap bound in (44).

For the upper gap bound use \(H=H_-\) in steps 1 and 2 of this section. Once \(H_-\ge1\) and \(d-1-k_s\ge d/2\), the prescribed \(j_H\) is \(\le B_\nu H^2\) and the number of complete killed blocks is \(\ge500\log A_d-1\). The normalized range exception is therefore at most \(2K_0 W(d+1)h\pi a_*^2 C_3(\Lambda^{d-1}/F_*)\,2^{1-500\log A_d}\). All other exceptions from step 2 have a positive fixed multiple of \(H_-\) in the decaying exponential, which beats every power of \(A_d\) at fixed \(W\). Tests \(V_d+h e^{H_-/10}\le e^{2H_-/5}\) and \(\sqrt2h e^{-19H_-/10}<e^{-H_-}\) specify the quasimode comparison at finite distance.

## 14. Checks

1. **Riccati, Gramian and tail identities.** On an open six-column, two-row rectangle at \(h=2/5\), use the rational diagonals in the first script below. Direct inversion at \(-3/11\) and at \(-3/11+i/3\) reproduces the surface, full Gramian and tagged landing Gramian at every one of the six cuts. At positive height it also gives \(\Im A=(\eta/h)F\). The two-port Schur map has determinant one and reproduces input directions \((1,0),(0,1),(2,-3)\) with exact rational arithmetic. On a five-column ladder the script verifies both eigenvectors used for the small-gap example and the identity \(2(\sqrt{h^2+\varepsilon^2}-h)=2\varepsilon^2/(\sqrt{h^2+\varepsilon^2}+h)\) at \(\varepsilon=1/20\).
2. **Scattering, quotient and group dimension.** On the two-row strip the second script verifies the three-segment joining identity, including the sign and factor \(2h\) in the Green transmission, at \(h=1,z=1/3+i/5\) by two independent inversions. It also checks conservation of symplectic area for an explicit join of two passive lines in four dimensions. At an eight-column rational word it evaluates its sixteen exact control derivatives as vectors of sixteen matrix entries. Their rank is \(10=2(2\cdot2+1)=\dim\mathrm{Sp}(4,\mathbb R)\). This tests the submersion assertion on one word; §9.1 supplies the general proof.
3. **Normalizations.** For a scalar compact rotation the quotient weight is one. For each area-preserving two-dimensional map \(b\), the angle change in §8.3 gives \(\pi^{-1}\int\|be_\theta\|^{-2}\,d\theta=1\) and the upper bound \(h\int f_h^2\,d\theta=\int\rho^2=1/(2\sqrt\pi)\). For a diagonal symplectic stretch with parameter \(x\), the flux-basis blocks are \(\cosh x,\sinh x\), and the transmission identity used in §12 reduces to \(\cosh x-\sinh^2 x/\cosh x=1/\cosh x\). The cutoff in (11) gives the same strictly positive per-distance floor at a transverse edge as on an interior row.
4. **Reproduction.** Both commands below exited successfully. All arithmetic tests are deterministic. No sampled test enters any estimate.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch21/check_exact.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch21/check_scattering.py
```

**Reading record.** I read the relevant full-text statements and proofs/discussion in §§1 and 3 of Davide Macera and Sasha Sodin, *Anderson localisation for quasi-one-dimensional random operators*, including Theorems 1 and 3, Corollary 3.2 and Proposition 3.3, equation (28). Their localization and least-stretch results enter §§4–5; their algebraic group criterion enters §9.1. Their deviation constants do not enter a numerical formula here. [Full text, arXiv:2110.00097](https://arxiv.org/pdf/2110.00097)

For the project inputs I used the node statements and the proof parts identified at their points of use, especially h-spatial for finite induced graphs, f-cut (d) for ordinary dephasing, s-energy and s-remainder for the high-energy tails, and b-shell and b-walk for the small-disorder-parameter bracket. I checked the relevant derivation and referee findings in REPORT12 and REVIEW12. I read REPORT16 for the chain comparison and the obstructions in its last section. The strip argument derives the one-angle identities, centering, polynomial floor and gap estimates directly. REVIEW16 judges the chain time exponent correct after repair. The chain's early-time cofactor inequality is specific to one channel.

## 15. What failed and what is there instead

1. The endpoint norm of the real Riccati recursion can become arbitrarily large under its own stationary law. Propagating the tagged quadratic form consequently gives radius one in its stationary supremum norm, as (6) proves. The two-port integral instead attaches a scalar inverse stretch to a line in a two-dimensional quotient. Its eigenvalue records the spatial decay, and the unused transverse directions enter the estimates through angles between passive planes.
2. On two rows a spectator solution can grow exponentially while the marked one stays bounded, and two well-marked finite-rectangle levels can be arbitrarily close at a fixed length (§8). The replacement is an annealed statement with a specified weight. The matching powers of the negative log gap in (42) follow by controlling both excessively small gaps and insufficient quotient fluctuations. The time observable also uses signs of endpoint products.
3. The last distinction has a direct algebraic test. In four real dimensions set \(l=(e_1+e_2)/\sqrt2\), \(r=(e_3+e_4)/\sqrt2\), \(w=(e_1-e_2+e_3-e_4)/2\), and \(z=(e_1-e_2-e_3+e_4)/2\). Assign energies \(0,\delta,2\delta,1\) to the orthonormal basis \((l+r)/\sqrt2,(l-r)/\sqrt2,w,z\), with \(0<\delta<1/2\). Mark the zero level with endpoints 1 and 4; its product is \(1/4\). The two split pieces span \(D=ll^t+rr^t\); each normalized piece has residual \(\delta/\sqrt2\). With \(b_\eta(t)=\eta^2/(t^2+\eta^2)\), the complementary matrix element in (43), before its signed prefactor, is \([b_\eta(1)-b_\eta(2\delta)]/4\to-1/4\) if \(\eta\to0\) and \(\delta/\eta\to0\). Thus even simple spectrum, an arbitrarily small gap and two accurate split quasimodes do not bound this matrix element by themselves. This calculation tests that linear-algebra implication only. Equation (43) still admits cancellation or extra suppression after strip disorder averaging.
4. The relative strip-to-plane comparison (16) pays an inverse plateau. At fixed disorder the proved sufficient width is linear in distance; the constants in the critical transfer estimates give the much slower unspecified growth scale of §13.4. The comparison supplies the lattice envelopes along a joint exhaustion. To compare the ordered limits one needs new width control at large distance.

## 16. What to do next

The odds below are my subjective assessments, separate from the proved bounds.

1. For the two-row strip I put 60% on the matching lower crossing exponent for all fixed couplings. The next finite problem is (43). In the one-channel proof positive-height endpoint Green entries are bounded using scalar subinterval determinants. On the ladder, the endpoint cofactor also depends on the passive line. A candidate approach is to control that cofactor at nearby complex energies on the retained trajectories of §13, or to bound the signed complementary projection there. Either estimate must absorb the explicit polynomial loss in (38).
2. I put 35% on obtaining a certified \(c(h)\log d\) growing-width range for (36) by improving these estimates. The dependence to remove is visible in (22) and (30), which regularize the distribution on the whole symplectic group, and in the power \(1/\epsilon_W\) in (38). Bounds acting directly on the passive planes and the quotient would test whether the full cost of group regularization is necessary.
3. I put 50% on equality of \(\lim_{W\to\infty}r_W(h)\) and the zero-width lattice Abel rate throughout the certified regime. The needed order of limits is explicit in (16) and (39). A uniform joining lower bound that pays for the transmitted channel and has subexponential cost in the block length would give a way to test this conjecture. No monotonicity in the number of open rows is known from these arguments.
4. For the lattice at fixed \(h\le20/237\), (14) gives only a ballistic lower bound on \(JT_f\) and a linear upper bound on \(\log(JT_f)\). I put 25% on a strict improvement of either **power of the log time** by combining a strip argument with transverse confinement alone. A proof needs estimates at the widths used for relative comparison, or a smaller transverse width sufficient for that observable.
