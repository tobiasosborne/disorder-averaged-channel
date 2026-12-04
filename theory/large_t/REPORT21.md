# Open Gaussian strips at fixed disorder

## 1. Summary

1. **PROVED.** For every integer \(W\ge1\), every \(h>0\), and every launch row, the plateau rate exists and equals \(r_W(h)=-\log\max_E\lambda(E)\). Here \(\lambda(E)\) is a positive top eigenvalue of the explicit quotient transfer (20), on flags consisting of an isotropic \((W-1)\)-plane and a line in its two-dimensional symplectic quotient. The proof of (21) gives the landing marks a subexponential normalization cost using independent blocks with randomized transverse directions. At positive Abel width the distinct matrix operator (1) gives \(r_W^{\rm A}(h,\eta)=-\log\max_E\lambda_W(E,\eta)\).
2. **PROVED.** At zero width the strip plateau itself is the matrix coefficient (6) of a positive contraction. Its state consists of a real symmetric surface matrix and a positive definite matrix measuring the norm in the attached half-strip. On the natural stationary \(L^\infty\) space this transfer has spectral radius **one**, for every \(E\) for which the stationary law is constructed. The plateau nevertheless decays exponentially. Thus using its unweighted spectral radius for the plateau is **REFUTED**. This includes \(W=2\).
3. **PROVED.** For all fixed \(W,h\), all launch rows and all \(d\ge1\),
   \[
   F_d=c_h B_h^{-2d}\le Q_{W,d}(\infty)\le U e^{-\beta d}.
   \]
   The floor constants (11) are independent of \(W\). The positive \(\beta,U\) in (9) have explicit dependence on \(W,h\) through finite Gaussian integrals and a series with tail at most \(2^{-N}\). At \(\sigma/J\ge11.85\), (10) replaces these by closed constants independent of \(W\) and applies on the lattice. At every strip disorder \(r_{W,-}\le r_{W,+}\le r^{\rm A}_{W,0}\le2\operatorname{arsinh}(\sqrt{1+4h^2}/(2h))\).
4. **PROVED.** For \(0<f<1\), the first ordinary-window crossing on any fixed strip satisfies the finite-distance bounds (14). In particular \(\liminf JT_f/d\ge1/(\mathrm e B_h)\) and \(\limsup d^{-1}\log(JT_f)\le2\log B_h\). In the certified range these hold uniformly for **arbitrary** \(W=W(d)\), and on the lattice. Equation (13) gives an absolute dephasing error for \(\sigma T\ge2\).
5. **PROVED.** In the certified range, a centered open strip with both edges at least \(L\) rows from the launch agrees with the lattice to \(2C e^{-\beta L/8}\) in plateau and to \(A e^{-\beta L/16}\) in ordinary-window probability **uniformly over all horizons and distances**. Equation (16) gives relative precision, hence equality of the two spatial envelopes along a linear-width exhaustion, with explicit slope. At \(\ell\ge e^{10000}\) the strip and lattice plateau envelopes, and their zero-width Abel rate limits, all lie in the same interval (17), even for a fixed two-row strip.
6. **REFUTED.** The proposed deterministic control of the full transfer and of the level gap by a single bounded marked trajectory fails on the two-row strip. Section 8 gives the transfer growth factor \((3+\sqrt5)/2\) and a separate exact finite-rectangle gap \(2(\sqrt{h^2+\varepsilon^2}-h)\). Both examples use the strip hopping in the brief.
7. **CONJECTURE** (60% subjective for every fixed \(W\ge2,h>0\)). The first-crossing log-time exponent is \(1/2\). The iterated limit of \(r_W\) at fixed disorder, its monotonicity in \(W\), and equality to a lattice plateau or Abel rate remain open. No strictly positive lower power or strictly sublinear upper power for the **lattice** log time is established here.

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
Its spectral radius \(\lambda_W(E,\eta)>0\) is an eigenvalue with a nonzero positive semidefinite eigenfield. Summary 1 holds and, putting \(a_\eta=\log(1+\eta/(8h))\),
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
Then the expected probability in \(\{|x_1|\ge L\}\) is \(\le U e^{-\beta L}\) for all times, \(L\ge1\). For any band and any \(0<s<1\), the squared band amplitude at \(x\) is bounded by \(\sum_{E_j\in I}|u_j(o)|^{2-s}|u_j(x)|^s\) for normalized eigenvectors: apply Hölder with exponents \(2/(2-s),2/s\) to the products, or interpolate between that sum and \(\sum|u_j(x)|^2\le1\); the former sum is itself \(\le1\) by Hölder. Its expectation is the root-averaged integral of \(\rho(\Re\xi)|w_x|^s\), by change from the root potential to each marked eigenvalue with Jacobian \(1/|u_j(o)|^2\) (s-rate, proof of (a)). For the central band, sum step 3 over both tails. For \(E_0\le |E|\le E_0+\sqrt{2L}\), use s-energy (c), the cavity \(3/4\)-moment tail \(q^L/(1-q)\) on finite induced graphs: its proof iterates the row inequality over at most four neighbors, and the horizontal tail is contained in the spatial exterior. For the remaining energies use the root spectral mass bound \(2 e^{-L}\) of s-remainder (f). Squaring the sum of the three band amplitudes costs a factor at most three; \(\sqrt{2L}e^{-kL/2}\le\sqrt{2/k}\). This proves (9) uniformly on finite longitudinal boxes. Fixed-time exhaustion (bounded hopping and strong resolvent convergence on the finite-support core) passes it to the full strip.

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

⟨1⟩2. **Dephasing and crossing.** At \(L=\lceil(16/\beta)\log S\rceil\) the first error in (12) is \(\le C/S^2\), and the second is \(\le4h\sqrt U/S^7\). The bound on the box size \(N(L)\le [3m_0(1+16/\beta)(1+\log S)]^2\) now gives (13). For the early estimate, cut just before each column \(j=1,\ldots,d\). In the right part the homogeneous evolution is unitary and the source on the first column has norm bounded by \(h\) times the state norm in columns \(\ge j-1\). Starting from the bound one at \(j=0\), time integration inductively gives tail norm \(\le(hu)^d/d!\). The ordinary window is at most \((JT)^{2d}/[(2d+1)(d!)^2]\). At a crossing it is at least \(f F_d\). For the other side insert \(\log S=X+8\log(1+X)+16\) into (13): \(1+\log S\le17(1+X)\), and \(17^4<e^{16}\). Thus the error is strictly smaller than \((1-f)F_d\). Continuity, zero initial escape, and the positive floor give a first crossing. Taking limits in (14) gives Summary 4 by Stirling's formula. Equations (9) and (11) also prove \(\beta\le r_{W,-}\le r_{W,+}\le2\log B_h\).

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
The two-dimensional quotient is essential in the proof. In particular (21) uses a different operator from the one of radius one in (6). The argument below proves an exponential rate, without a polynomial prefactor at the optimal base.

⟨1⟩1. **Regular laws on the group.** Write \(G=\mathrm{Sp}(2W,\mathbb R)\), \(K=G\cap O(2W)\simeq U(W)\), \(D_g=W(2W+1)\), and let \(\mu_E\) be the column matrix law. \(K\) acts transitively on the flags: extend an orthonormal real frame of \(F\) by a unit representative of the line in \(V_F\); this isotropic orthonormal \(W\)-frame is a complex unitary basis. Use \(K\)-invariant probability on planes and normalized angle \(d\theta/\pi\) in each fiber; their product is the invariant flag probability \(\omega\).

There is a finite convolution power with a density on \(G\). More strongly, a fixed finite block with bounded controls \(w_i=(v_i-E)/h\) dominates a positive multiple of the following bi-\(K\)-invariant probability \(\nu_0\): normalized induced Euclidean volume on \(\mathscr D=\{g\in G:\|g\|\le2\}\) in matrix coordinates. This measure is invariant also under reversal \(g\mapsto Sg^{-1}S\) where \(S(x,y)=(y,x)\), since symplectic inversion is transpose conjugated by orthogonal matrices. Here and below a domination of product laws can be lifted to a subprobability on column sequences: multiply the original path density by the Radon–Nikodym derivative, evaluated at the product.

⟨2⟩1. Let \(T_*=T_E(E\mathbf1)\), so \(T_*^{\,p}=I,\ p=2(W+1)\) by the sine diagonalization in §4.5. Every upper diagonal shear is a one-column matrix times \(T_*^{-1}\); the negative shear is of the same form. Thus the group generated by \(T_*\) and the upper diagonal shears equals the semigroup of column words. It is Zariski dense by the Goldsheid criterion for these potentials used in Macera–Sodin §3.2 and Theorem 3 (conditions checked in §4.2). The linear span of all conjugates by this group of the infinitesimal upper diagonal shears is the entire symplectic Lie algebra. Indeed its stabilizer under the adjoint representation is algebraic, hence it is \(G\)-invariant, and the Lie algebra \(\mathfrak{sp}(2W,\mathbb R)\) is simple. It contains a nonzero shear. Choose \(D_g\) linearly independent conjugates. The product of their one-parameter subgroups, with parameters zero, is a submersion at the identity, by its derivative. Each one-parameter subgroup is a column word of fixed length divisible by \(p\): encode a shear using \(p\) factors, \(T_*\) by one, and its inverse by \(p-1\); a conjugating word and its inverse have total length \(0\bmod p\) with these encodings. Each parameter is an actual diagonal control in one factor. Thus for some multiple \(k_0\) of \(p\) the polynomial product map has a nonzero rank-\(D_g\) minor. Off its polynomial null set the map is a submersion, so the Gaussian pushforward at length \(k_0\) is absolutely continuous (cover the regular set by countably many inverse-function charts with the other inputs as parameters).

⟨2⟩2. The regular image of the word at identity contains a symmetric open neighborhood of identity. Its powers cover \(G\), since their union is an open subgroup of the connected real symplectic group. Compactness gives a single power containing \(\mathscr D\). Each such concatenation is still a submersion by varying its first regular word. This proves a common finite length \(k\) with a regular preimage of every \(g\in\mathscr D\), with all controls bounded by some finite \(R\) by compactness.

For clarity one explicit, if expensive, prescription for the seam length, potential cap and Gaussian minorant follows. It uses only \(W\) before inserting the Gaussian density. Enumerate finite rational charts and column lengths by increasing total binary description length (lexicographically within a length). Accept the first certificate of the following kind. For the polynomial word \(P(w)\) of length \(k\), give an integer \(R\), finitely many relatively open rational boxes intersected with \(G\) covering \(\mathscr D\), and for each resulting piece \(V\) give \(D_g\) output coordinates \(I\) that project it injectively with surface volume element \(\le L\,dy_I\). Give an integer \(L\ge1\) for the piece and rational open input boxes \(B_1,B_2\) in \((-R,R)^{kW}\) (product after coordinate permutation), with \(D_g\) active coordinates in \(B_1\). Require that for every \(y\in V\cap\mathscr D\) and every inactive input in \(B_2\) some active input maps to \(y\) with \(0<|\det\partial_{B_1} P_I|\le L\), with the upper bound holding throughout the input box. These tests are polynomial real quantifier tests: for the volume condition use an orthonormal tangent frame of \(g\,\mathfrak{sp}\) and require the selected projection determinant modulus \(\ge1/L\) everywhere on \(V\). Regular inverse charts and compactness in step 2 ensure a certificate. In inactive dimension zero assign volume one. Integrating over the inactive box and using change of variables with multiplicity on the active input gives density at least \(\mathrm{vol}(B_2)/L^2\) relative to induced surface volume, for Lebesgue inputs. In overlaps use the maximum of the lower bounds, or partition the covered set measurably. Consequently the restricted \(k\)-column law dominates \(c\,\nu_0\), where
\[
 c=\min\!\left(1,\ \mathrm{vol}_{D_g}(\mathscr D)
 [hM e^{-(|E|+hR)^2/2}]^{kW}
 \min_{\rm pieces}\mathrm{vol}(B_2)/L^2\right)>0 . \tag{22}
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
