# Diffusive scales from local spectral data

Campaign 6 · analytical synthesis, unrefereed. This chapter concerns the infinite Gaussian plane of the plan at \(\phi=2\pi/3\), \(\lambda=1/5\), in hopping time \(u\). Write \(K=K_\phi\), \(U(u)=e^{-iuK}\), \(p_x(u)=\mathbb E|U(u)_{xo}|^2\), \(p(r,u)=\sum_{|x|_\infty>r}p_x(u)\), \(D(r)=D_{\lfloor r\rfloor}(\mathbb R)=P_{\lfloor r\rfloor}(\infty)\). For a Borel energy set \(I\), write \(P_I=\mathsf P_I\), \(N(I)=\mathcal T(P_I)\), \(\Pi_I(x)=\mathbb E\sum_{E\in I}|P_{\{E\}}(x,o)|^2\). In particular
\[
 D_r(I)=N(I)-\sum_{x\in B_r}\Pi_I(x),\qquad
 A_{r,n}(I)=D_r(I)-D_n(I)=\sum_{r<|x|_\infty\le n}\Pi_I(x).
\]
The first quantity counts the continuous mass as escaped. The second uses only atoms. Set \(W=5/\sqrt{2\pi}\), \(b_0=25\pi/2\), \(m_n=(2n+1)^2\).

## Executive summary

* **Derived here, unrefereed.** A moving spectral interval carrying atomic mass in a single spatial annulus forces a lower bound in every translated time window. The estimate in §1 uses no assumption on the full plateau, its remote tail or the spectral type outside the interval.
* **Conditional.** A band of length \(O(R^{-a})\) carrying \(\gtrsim R^{-a}\) atomic mass between \(R\) and a fixed multiple of \(R\) suffices for the predicted diffusive lower moment orders in windows. Its existence at the benchmark is unresolved.
* **Open.** Full mass, a positive plateau exponent and a unique instantaneous scaling profile have not been established here. No rank or number of transitions is assumed.

## 1. A local annulus forces transport

We use me-spectral (REVIEW58 §6 A1), me-moments (A3, simplicity), and mk-escape (A9(i), the two-site determinant bound). The proofs below combine the positive pair estimates of I1 and I2 with the concentrated-band argument in ADVISER. There are two useful changes. The loss of control at very distant sites cancels in a difference of two radii. A projection in **temporal frequency**, applied to a compact observation, transfers the band signal to the unfiltered launch even when most of that launch is in other bands.

For a real nonnegative time density \(w\), put
\[
 p_{w,I}(x)=\int w(u)\,\mathbb E|(U(u)P_I)_{xo}|^2du,
 \qquad p_{w,I}(r;{\rm out})=\sum_{x\notin B_r}p_{w,I}(x).
\]
The Fourier convention is \(\widehat w(g)=\int e^{-iug}w(u)du\).

**Lemma 1 (positive comparison inside a band).** Suppose \(I\) is a bounded interval, \(w\) a probability density, and \(|\widehat w(g)|\le k(g)\) with \(k(0)=1\), \(k\ge0\) the transform of a probability density. Assume \(k(g)\le\min(1,(h/|g|)^2)\) for \(g\ne0\). For integers \(n\ge r\ge0\),
\[
 p_{w,I}(r;{\rm out})\ge A_{r,n}(I)-8 b_0(m_n-1)|I|h.                \tag{1}
\]
For any spatial restriction within \(B_n\), the sum of absolute site differences from \(\Pi_I\) is at most \(D_n(I)+8 b_0(m_n-1)|I|h\).

⟨1⟩1. The real diagonal is self-adjoint on its multiplication domain with the finite vectors as a core by truncation. Hermitian hopping has norm at most four by the row and column sums. The bounded perturbation theorem gives the same domain and core for \(K\). The measurable finite-volume resolvents converge strongly by A1, hence continuous functional calculus and the monotone class argument give measurable spectral entries. For a finite set of sites the matrix spectral measure has positive semidefinite density relative to the sum of its diagonal measures, by positivity tested on countably many rational complex vectors. In particular every entry has variation at most one by Cauchy–Schwarz. Expectations and product integrals below are measurable, first on rectangles then by bounded monotone extension.

⟨1⟩2. Write \(\mu_x=\omega_{xx}\), \(\omega=\omega_{xo}\) and
\[
 \nu_x=\tfrac12\mathbb E(\mu_x\otimes\mu_o+\mu_o\otimes\mu_x),
 \qquad \Delta_x=\nu_x-\mathbb E\Re(\omega\otimes\bar\omega).
\]
The expected variation of \(\omega\otimes\bar\omega\) is dominated by \(\nu_x\), since the geometric mean of the interchanged diagonal product densities bounds the absolute density and is at most their arithmetic mean. Thus \(\Delta_x\ge0\), and \(\Delta_o=0\). Simplicity gives \(\nu_x\{E=E'\in I\}=\Pi_I(x)\), also for the complex product, by Fubini on the sample atoms. For every \(s>0\),
\[
 \Delta_x\{E,E'\in I,\ |E-E'|\le s\}\le4 b_0 |I|s.
\]
Indeed cover these pairs by squares of two consecutive cells of the length-\(s\) grid intersected with \(I\), with deterministic endpoints null by A1. The intervals have multiplicity at most two and length at most \(2s\). The mass on each square is the expected two-site determinant, bounded by A9(i). Integrating this bound over \(0<v<1\) at \(s=h/\sqrt v\) gives \(\int_{I^2} k(E-E')d\Delta_x\le8 b_0|I|h\).

⟨1⟩3. Put \(c_x=\int_{I^2} k(E-E')d\nu_x\). The previous step gives
\[
              c_x\ge\Pi_I(x),\qquad
 |p_{w,I}(x)-\Pi_I(x)|\le c_x-\Pi_I(x),\qquad
 \sum_{x\in B_n}c_x\le N(I)+8 b_0(m_n-1)|I|h .
\]
For the middle bound subtract the diagonal before taking absolute values. For the last bound, the real product part is the nonnegative site law at the density with transform \(k\), by spectral calculus and Fubini on finite variation. Its total is \(N(I)\) by unitarity and Tonelli. Summing the middle bound through \(n\) proves the absolute-error assertion. Since \(p_{w,I}(x)\le c_x\), the inside sum through \(r\) is at most the last upper bound minus \(A_{r,n}(I)\). Subtraction from \(N(I)\) gives (1). QED by ⟨1⟩1–3.

**Theorem 2 (pointwise comparison in temporal frequency).** Fix a real time centre \(u_0\) and length \(L>0\). Put
\[
 f(v)=\sqrt3(1-2|v|)_+,\qquad
 g_z(E)=\sqrt{L/(2\pi)}e^{-iu_0(E-z)}\widehat f(L(E-z)),
 \qquad j_z(E)=|g_z(E)|^2 .
\]
For a measure \(B\) on energy write \(j_z B=\int j_z(E)dB(E)\). Define the nonnegative frequency density
\[
 H_r(z)=\mathbb E\sum_{x\notin B_r}|g_z(K)_{xo}|^2 .
\]
For every \(z\in\mathbb R\) and integers \(n\ge r\ge0\),
\[
 \begin{split}
 j_z A_{r,n}-\frac{24b_0(m_n-1)}{\pi L}
       &\le H_r(z)\le (1+\mathbf1_{u_0\ne0})j_z D_r+\frac{24b_0(m_r-1)}{\pi L},\\
 \int H_r(z)dz&=\int f(v)^2p(r,u_0+Lv)\,dv .
 \end{split}                                                       \tag{2}
\]
In particular for **any** Borel set \(I\), including many tiny components, and \(h>\sqrt{12}\), define \(I^{+}=\{z:\operatorname{dist}(z,I)\le h/L\}\). The ordinary window \(J'=[u_0-L/2,u_0+L/2]\) satisfies
\[
 \boxed{\quad
 \frac3L\int_{J'}p(r,u)du\ \ge (1-12/h^2) A_{r,n}(I)
       -\frac{24b_0(m_n-1)}{\pi L}|I^{+}|.\quad}                   \tag{3}
\]
The comparison holds without assumptions on spectral type. Only the frequency cost on the chosen set is paid. There is no estimate on the mass outside \(B_n\) in (3).

⟨1⟩1. A fixed-height two-site determinant bound is needed. Let \(Y=\Im (K-z-i\eta)^{-1}\), \(\eta>0\), and let \(Y^{(x)}\) denote the analogous operator after deleting site \(x\). For \(x\ne o\),
\[
 \mathbb E\det Y|_{\{o,x\}}\le\pi^2 W^2=b_0.
\]
Here and below the determinant is of the compression.

⟨2⟩1. Write \(G=(K-z-i\eta)^{-1}\). Its diagonal imaginary part is strictly positive by \(Y=\eta G^*G\). The minimum of the \(Y\)-form on \(\delta_o+c\delta_x\) is the determinant divided by \(Y_{xx}\), by completing the square. For \(c=-G_{xo}/G_{xx}\) the resolvent applied to the vector vanishes at \(x\). Solving its complementary equation shows that the trial form is \(Y^{(x)}_{oo}\).

⟨2⟩2. The Schur complement at \(x\) gives \(G_{xx}=(\lambda v_x-\zeta)^{-1}\), with \(\Im\zeta\ge\eta\), independent of \(v_x\). Indeed the complementary resolvent is evaluated on the fixed hopping column, with positive imaginary part. The bounded density and the Poisson integral give \(\mathbb E_{v_x}Y_{xx}\le\pi W\). The deleted factor is fixed in that average. Repeat at \(o\) on the deletion. Both equations use only bounded couplings to the removed sites on the original multiplication domain. This proves the bound.

⟨1⟩2. Write \(a_z(E)=|g_z(E)|\). Direct integration gives \(\widehat f(v)=(\sqrt3/2)\operatorname{sinc}^2(v/4)\), with the quotient \(\sin x/x\) extended at zero. Using \(\min(1,t^{-2})\le2/(1+t^2)\) and \(\eta=4/L\),
\[
 0\le a_z(K)\le 2\sqrt{3L/(8\pi)}\,\eta Y .
\]
By eigenvalue monotonicity on the compression and ⟨1⟩1,
\[
 0\le\mathbb E\det a_z(K)|_{\{o,x\}}
 \le 24 b_0/(\pi L) \quad (x\ne o).                               \tag{4}
\]

⟨1⟩3. Put \(c_x(z)=\mathbb E[a_z(K)_{xx} a_z(K)_{oo}]\). The diagonal and off-diagonal argument of Lemma 1 gives
\[
 |\mathbb E|g_z(K)_{xo}|^2-j_z\Pi_{\cdot}(x)|
      \le c_x(z)-j_z\Pi_{\cdot}(x).
\]
Here \(\Pi_{\cdot}(x)\) is the measure \(I\mapsto\Pi_I(x)\). Summing \(c_x(z)\) through \(n\) costs at most \(j_z N+24b_0(m_n-1)/(\pi L)\) by (4), since the comparison squares \(|a_z(K)_{xo}|^2\) have total \((a_z(K)^2)_{oo}\), with the square taken before the matrix entry. Subtract the annulus as in Lemma 1 to obtain the lower bound. For the upper bound use also
\[
 \mathbb E |g_z(K)_{xo}|^2\ge j_z\Pi_{\cdot}(x)
       -\mathbb E\det a_z(K)|_{\{o,x\}}
\]
**only at zero phase** \(u_0=0\), when the square equals that for \(a_z(K)\). For general centres the absolute-error estimate through \(r\) above gives \(H_r(z)\le 2j_zD_r+24b_0(m_r-1)/(\pi L)\). These are the two versions of the upper bound.

⟨1⟩4. With Fourier phase \(e^{izu}\) in time, \(g_z(K)\delta_o\) is the unitary Fourier transform of \(L^{-1/2}f((u-u_0)/L)U(u)\delta_o\) by spectral calculus and Fubini. The return and exterior identities follow by Plancherel and Tonelli. The measure \(j_z(E)dz\) has mass one and second moment about \(E\) equal to \(12/L^2\) since \(\|f\|_2=1\) and \(\|f'\|_2^2=12\), using the weak derivative of the continuous extension. Integrate the lower bound on \(I^+\), retain the energies in \(I\) by positivity, apply Chebyshev and use \(f^2\le3\). This proves (3). QED by ⟨1⟩1–4.

**Corollary 3 (a sufficient static test).** Fix integers \(m\ge2,R_0\ge1\), \(0<a\le2\) and \(d,H>0\). For each integer \(R\ge R_0\), suppose there is one deterministic moving interval \(I_R\) with
\[
                 |I_R|\le H R^{-a},\qquad A_{R,mR}(I_R)\ge d R^{-a}.     \tag{5}
\]
Then, for every interval of length \(L\ge A R^2\),
\[
 \frac1L\int_{J'}p(R,u)du\ge c R^{-a},\qquad
 A=\max\{1,864 b_0 m^2(H+12)/(\pi d)\},\qquad c=d/12 .                \tag{6}
\]
The same conclusion holds when the interval in (5) is replaced by any set whose \(6/(A R^2)\) neighbourhood has length at most \((H+12)R^{-a}\). If one instead assumes the adviser's \(D(R)\le C R^{-a}\) and \(D_R(I_R)\ge d' R^{-a}\), one can take \(m=\max(2,\lceil(2C/d')^{1/a}\rceil)\) and \(d=d'/2\).

⟨1⟩1. Apply (3) with \(h=6\), \(r=R,n=mR\). The first term is at least \(2dR^{-a}/3\), and the cost is at most \(216 b_0 m^2(H+12)R^{-a}/(\pi A)\le d R^{-a}/4\) since \(m_{mR}\le9m^2 R^2\). Divide by three. For the last implication subtract \(D_{mR}(I_R)\le D(mR)\le d'R^{-a}/2\). QED by Theorem 2.

## 2. A finite test at the diffusive scale and the instantaneous alternative

There is a stronger use of (2). For \(u_0=0\) denote \(H_R\) by \(H_R^0\) and put
\[
      \mathcal B(R,L)=\int_{\mathbb R}
      \left(H_R^0(z)-\frac{24b_0(m_R-1)}{\pi L}\right)_+ dz .
\]
The positive part is taken **after** disorder averaging. For \(A>0,L=A R^2\) use the open square of radius
\[
              N_R=R+1+\lceil 2e L+8\log(2R)\rceil .                 \tag{7}
\]
A superscript \({\rm fin}\) means this square with induced bonds and independent Gaussian sites, with output zero elsewhere. In particular \(H_R^{0,{\rm fin}}\) uses just the entire matrix function \(\sqrt{3L/(8\pi)}\operatorname{sinc}^2(L(K^{\rm fin}-z)/4)\). There is no diagonal spectral test or eigenvalue matching between volumes.

**Theorem 4 (local criterion with no plateau hypothesis).** For every \(A>0,R\ge1\) and every translated interval \(J'\) of length \(L=A R^2\),
\[
 \begin{split}
 \frac3L\int_{J'}p(R,u)du
      &\ge\mathcal B(R,L)\ge \mathcal B^{\rm fin}(R,L)-4(2R)^{-8},\\
 D(R)&\ge\mathcal B(R,L).
 \end{split}                                                       \tag{8}
\]
Under (5) and the choice of \(A\) in (6), one has \(\mathcal B^{\rm fin}(R,L)\ge (d/4)R^{-a}-4(2R)^{-8}\). Thus the finite test can serve in place of (5). Even in the absence of (5), its passage with \(\mathcal B^{\rm fin}(R,A R^2)\ge b R^{-a}\) eventually implies (6) at all sufficiently large radii with \(c=b/12\). At every fixed radius, the integral is a deterministically approximable function of the finite matrix.

⟨1⟩1. By (4) and the diagonal product comparison in Theorem 2 ⟨1⟩3, the inside probability at any centre is at most the inside probability at zero centre plus \(24b_0(m_R-1)/(\pi L)\) at each \(z\). The totals are identical at all centres. Thus \(H_R(z)\) dominates the positive part in \(\mathcal B\) pointwise. At zero centre (2) bounds the same positive part by \(j_zD_R\). Integration gives the two plane estimates. At zero centre the annular sum of \(|a_z(K)_{xo}|^2\) dominates \(j_z A_{R,n}\) minus just the determinants at sites of that annulus. This follows site by site from \(c_x(z)\ge j_z\Pi_{\cdot}(x)\) and (4). The remaining charge in the positive part counts only the inside sites. Integrating over \(I^+\) as in Theorem 2 gives
\[
 \mathcal B(R,L)\ge (1-12/h^2)A_{R,n}(I)
                  -24 b_0(m_n-1)|I^+|/(\pi L).
\]
With \(h=6\) and the estimates in Corollary 3 this is at least \((2/3-1/4)dR^{-a}\ge(d/4)R^{-a}\).

⟨1⟩2. In the interaction picture of the real diagonal the hopping is strongly continuous, with norm at most four and nearest-neighbour range. Iterating the integral equation gives an absolutely converging series on each vector with order-\(j\) norm bound \((4|u|)^j/j!\), by simplex volume. The equation holds first on the common domain by differentiating the two groups there, then by density. Through order \(N_R\) the two central columns agree by support. Each later term may be multiplied by \(e^{j-N_R-1}\) in an upper bound. The difference of the columns therefore has norm at most \(2e^{4e|u|-N_R-1}\le2(2R)^{-8}\) for \(|u|\le L/2\), samplewise in the common coupling. Weight by the normalized time amplitude in Theorem 2. Plancherel bounds the frequency-column difference in \(L^2\) by the same number. Cauchy–Schwarz on the difference of the squared exterior norms now costs at most \(4(2R)^{-8}\) in integrated absolute density error since both full norms are one. The positive part is 1-Lipschitz. This proves the finite comparison in both directions. The mean error for the plain site probability at each such time is at most \(4(2R)^{-8}\) as well.

⟨1⟩3. Once the error is at most \(b R^{-a}/2\), (8) gives the mean bound \(b R^{-a}/6\) for intervals of the stated length. Tiling a longer interval by whole such intervals covers at least half its length. This proves (6) with the stated constant.

⟨1⟩4. For explicit deterministic enclosures, the tail beyond \(|z|>Z\) costs at most \((4+\lambda^2+12/L^2)/Z^2\) by the second moment in Theorem 2 and \(\mathbb E\|K^{\rm fin}\delta_o\|^2\le4+\lambda^2\). Discarding fields with a coordinate exceeding \(V'\) in modulus costs at most \(m_{N_R}/(V')^2\) by the unit integrated mass and the Gaussian second moment. At fixed \(z\), the vector given by the Fourier integral has norm at most \(\sqrt{L/(2\pi)}\) by Cauchy–Schwarz. If \(z\) and all site values change by at most \(\epsilon\), Duhamel on the finite matrices bounds the vector change by that same norm bound times \((L/2)(1+\lambda)\epsilon\). Thus a mesh with those coordinate errors costs at most \(2Z L^2(1+\lambda)\epsilon/(2\pi)\) in the truncated integral, using exact Gaussian cell masses. The entire sinc function, its removable zero value and the Gaussian integrals admit ordinary power series with the exponential series majorant on compact sets. This yields arbitrarily precise enclosures without a sampled input. QED by ⟨1⟩1–4.

**Lemma 5 (a shift estimate).** For integers \(r,h\ge1\), real \(u,v\),
\[
 \sqrt{p(r+3h,u+v)}
   \le\sqrt{p(r,u)}+(1+r/h)\sqrt{p(h,v)}.                           \tag{9}
\]
For a deterministic finitely supported vector \(\psi\) and \(p^\psi(r,u)=\mathbb E\|\chi_{B_r^c}U(u)\psi\|^2\), replace both probabilities containing \(u\) by \(p^\psi\) and multiply the last square root by \(\|\psi\|_1\). Also \(p(4r,u)\le10D(r)\) at every time.

⟨1⟩1. On a covariant operator \(X\), keep an entry of displacement \(y\) with multiplier
\[
 \prod_{i=1}^2
 \frac{\#\{n\in[-h,h]\cap\mathbb Z:n+y_i\in[-r-h,r+h]\}}{2h+1}.
\]
This operation \(S_{r,h}\) has operator norm at most \((2r+2h+1)/(2h+1)\le1+r/h\). In one coordinate it is an integral of diagonal phase conjugations against the normalized Fourier kernel, the product of the interval Fourier sums divided by \(2h+1\). The normalized \(L^1\) norm is at most the square root of the displayed norm bound by Cauchy–Schwarz and orthogonality. Multiply the two costs. The multiplier lies in \([0,1]\), is one through \(r\) and zero beyond \(r+2h\).

⟨1⟩2. Write \(\|X\|_{2,\mathcal T}^2=\mathbb E\|X\delta_o\|^2\). Left and right multiplication by bounded covariant operators costs their uniform norm by trace cyclicity (A1). Truncate \(U(v)\) sharply at displacement \(h\) to \(V'\), bounded by the finite number of allowed diagonals. Multiply \(U(u)\) on the left by the diagonal cutoff \(F\) given by the multiplier in ⟨1⟩1 on the absolute landing coordinate. Then \(V'F U(u)\psi\) is supported on \(B_{r+3h}\), and \(U(v)(1-F)U(u)\psi\) costs at most \(\sqrt{p^\psi(r,u)}\) in the field-averaged norm. Represent \(F\) as the Fourier integral of diagonal unitaries \(Z_q=e^{iq\cdot X}\) at the same \(L^1\) cost as in ⟨1⟩1. For \(Y=U(v)-V'\), the vector \(Y Z_q U(u)\delta_i\) has mean squared norm \(p(h,v)\), since \(Z_q^*Y Z_q\) is covariant (scalar translation phases cancel), and right multiplication by \(U(u)\) is isometric for the trace norm of order two. Apply Minkowski to the Fourier integral and the input columns. This proves the claimed coefficient for \(Y F U(u)\psi\). Summing the two error norms gives the vector bound and in particular (9) for \(\psi=\delta_o\).

⟨1⟩3. Put \(r=h\), split \(u=(u-v)+v\), and square (9) with \((x+2y)^2\le2x^2+8y^2\). Average in \(v\) over \([0,T']\), \(T'\to\infty\). The site probability is even in time since conjugation by the checkerboard sign reverses hopping and reversing the Gaussian field preserves its law. Translation of a bounded time average costs at most \(2|u|/T'\). Thus both means tend to \(D(r)\) by A1, including the continuous part. QED by ⟨1⟩1–3.

**Theorem 6 (moment lower orders and a single early test).** Assume only (6) at all sufficiently large integers \(R\), with \(0<a\le2\). For \(q>0\) write \(M_q(u)=\sum_x |x|_2^q p_x(u)\). In every window of length \(L\), let \(N'=\lfloor\sqrt{L/A}\rfloor\), and let \(R_1\ge1\) be an onset in (6). For \(N'\ge R_1\),
\[
 \operatorname{mean} M_q\ge c\sum_{R=R_1}^{N'}
       ((R+1)^q-R^q)R^{-a}.                                        \tag{10}
\]
Thus the orders from below are constant for \(q<a\), logarithmic for \(q=a\), and \(L^{(q-a)/2}\) for \(q>a\). Exponential means starting at any time obey (10) with factor \(e^{-1}\).

There is a direct instantaneous implication. Suppose for **one** \(\delta>0\), eventually
\[
 \frac1{\delta R^2}\int_0^{\delta R^2}p(\lfloor R/2\rfloor,v)dv
               \le (c/8)R^{-a}.                                   \tag{11}
\]
Set \(M'=\lceil 2A/\delta\rceil+1\). For every sufficiently large integer \(R\) and every \(u\in[\delta R^2/2,\delta R^2]\),
\[
             p(\lfloor R/(40 M')\rfloor,u)
                   \ge \frac{c}{400(M')^4}R^{-a}.                  \tag{12}
\]
In particular every sufficiently large individual time has the predicted lower order for \(q>a\). This step needs neither an upper moment nor a rate of early decay. Condition (11) itself can use a finite open square by (7) with \(L=2\delta R^2\), the displayed finite error and a strict margin. Its failure at arbitrarily small \(\delta\) gives a quantitative alternative of substantial early escape.

⟨1⟩1. Tonelli and the finite telescoping sum for the sup radius give (10), since the Euclidean radius dominates it. Each increment is at least \(q\min(1,2^{q-1})R^{q-1}\) by integration. For \(q<a\) keep the first term, for \(q=a\) use the harmonic sum at least \(\log((N'+1)/R_1)\), and for \(q>a\) one may use directly \(c(N')^{q-a}\) from the last-radius escape bound. The exponential density on its first interval is at least \(1/(eL)\). All finite times have finite moments, since the path expansion of Theorem 4 gives \(p(r,u)\le e^{2(4e|u|-r-1)}\). Splitting shells at \(\lceil8e(1+|u|)\rceil\) gives at most polynomial growth for exponential integration.

⟨1⟩2. Put \(r=\lfloor R/2\rfloor\), \(h=\lfloor R/6\rfloor\) and \(d_1=\lfloor R/(40M')\rfloor\), taking \(R\ge80M'\). Then \(r+3h\le R\), \(1+r/h\le5\) and \(3M'd_1\le h\). Iterating (9) at integer multiples of \(u\) gives for \(1\le j\le M'\)
\[
 \sqrt{p(h,ju)}
 \le \sqrt{p(3jd_1,ju)}
 \le \Big(1+\sum_{i=1}^{j-1}(1+3i)\Big)\sqrt{p(d_1,u)}
 \le2(M')^2\sqrt{p(d_1,u)} .
\]
The induction starts by monotonicity at \(j=1\) and uses (9) with radii \(3id_1,d_1\). For \(j=0\) the left side vanishes.

⟨1⟩3. Tile the interval \([0,M'u]\) by periods of length \(u\). For \(0\le v\le u\), (9) with times \(v,ju\) gives
\[
 p(R,v+ju)\le2p(r,v)+200(M')^4 p(d_1,u).
\]
The first term averaged over one period costs at most \((c/2)R^{-a}\) by (11) and \(u\ge\delta R^2/2\). Since \(M'u\ge A R^2\), compare with (6) to obtain (12). At large positive \(u\) take \(R=\lceil\sqrt{u/\delta}\rceil\), which lies in the prescribed regime, and \(d_1\ge R/(80M')\). Thus \(M_q(u)\ge c (u/\delta)^{(q-a)/2}/(400(M')^4(80M')^q)\) for \(q>a\). Evenness handles negative times. No instantaneous logarithmic estimate at \(q=a\) is inferred. QED by ⟨1⟩1–3.

## 3. Positive energy pairs and a finite upper test at adjacent times

Here the two clocks are exponential, with **mean** \(L\) and \(4L\). Put
\[
 p_L(x)=\int_0^\infty e^{-s} p_x(Ls)\,ds,\quad
 Q(r,L)=\sum_{x\notin B_r}p_L(x),\quad
 k_L(g)=(1+L^2g^2)^{-1}.
\]
In this notation \(p_L\) with site argument is the exponential law and \(p_x\) with real time argument is the instantaneous law. Write \(\Pi(x)=\Pi_{\mathbb R}(x)\), \(d_0=1-\sum_x\Pi(x)\).

**Lemma 7 (positive spectral coupling).** For \(q\in\mathbb T^2\) there are probability measures \(S_q\) on real energy pairs, with both marginals \(N\), such that for bounded Borel \(f_1,f_2\)
\[
 \int f_1(E)\overline{f_2(E')}\,dS_q
   =\sum_x e^{-iq\cdot x}\mathbb E[(f_1(K))_{xo}\overline{(f_2(K))_{xo}}].
                                                                    \tag{13}
\]
They are measurable in \(q\), and for almost every \(q\) the diagonal mass is \(\sum_x e^{-iq\cdot x}\Pi(x)\). For every even probability density \(\rho\) on \(\mathbb R^2\) put \(w(x)=1-\widehat\rho(x)\) and \(g=E-E'\). Then
\[
 \begin{split}
 \int\rho(q)\, S_q\{g\ne0\}\,dq&=d_0+\sum_x w(x)\Pi(x),\\
 \iint\rho(q)(1-\cos(ug))\,dS_q\,dq&=\sum_x w(x)p_x(u),\\
 \iint\rho(q)(1-k_L(g))\,dS_q\,dq&=\sum_x w(x)p_L(x).
 \end{split}                                                       \tag{14}
\]
Here momentum is read modulo \(2\pi\). In particular the last quantity is nondecreasing to the first, and the same three equalities hold by linearity for signed even integrable densities of integral one.

⟨1⟩1. On Hilbert–Schmidt operators use the joint spectral measure of left and right multiplication by spectral projections of \(K\). It exists as the tensor product of the original and conjugate spectral measures under the rank-one tensor identification, with countable additivity first on simple tensors then by density. Take its expected vector measure on
\[
     |\Lambda|^{-1/2}\sum_{y\in\Lambda}e^{iq\cdot y}|y\rangle\langle y|
\]
for a finite square \(\Lambda\), using the plane field. This vector has norm one. The product test in (13) yields the right side with the additional factor \(|\Lambda\cap(\Lambda-x)|/|\Lambda|\). In fact tracing multiplies the input coefficient by the conjugate output coefficient, and simultaneous translation cancels both magnetic phases.

⟨1⟩2. The series is absolutely bounded by \(\|f_1\|_{L^2(N)}\|f_2\|_{L^2(N)}\) by Cauchy–Schwarz on the expected column norms, so the factors may be sent to one along expanding squares. The finite-square laws have marginals \(N\) by setting one function to one. Hence they are uniformly tight by the union bound. Equivalently, on compactly supported continuous tests approximate uniformly by finite sums of products and apply positive Riesz representation. Products of cutoffs tending to one recover mass one by the marginal bound. With one factor continuous and compactly supported, extend the other to bounded Borel tests by bounded pointwise convergence and monotone classes, then exchange the factors. The series extension uses the same \(L^2(N)\) bound. This proves (13) and both marginals.

⟨1⟩3. Measurability in \(q\) holds first on rectangles by the series and then on all Borel sets by bounded monotone extension. The Fourier coefficient obtained with \(e^{iq\cdot x}\) and normalized Haar measure equals \(\mathbb E(\omega_{xo}\otimes\bar\omega_{xo})\) as a measure, first on rectangles by (13), then by finite variation and uniqueness. Its diagonal mass is \(\Pi(x)\) by Fubini over the common atoms. The Fourier series of these masses is absolutely convergent, so Fourier uniqueness for integrable functions gives the diagonal identity almost everywhere. One cannot apply it at an exceptional momentum without further work. In particular at zero momentum (13) gives the diagonal coupling, even if \(d_0>0\).

⟨1⟩4. Integrate the diagonal identity, and take real parts in (13) for \(f_1=f_2=e^{-iuE}\). Integrating the cosine against the exponential clock gives \(k_L\) by scalar integration. Finite variation, unit total probability and Fubini justify all three integrals. The final limit uses monotone convergence off the diagonal. QED by ⟨1⟩1–4.

Take \(w_r(x)=1-\exp(-|x|_2^2/(2r^2))\) in (14), corresponding to a centred Gaussian momentum with covariance \(r^{-2}\mathbf 1\). Write
\[
 B_r(L)=\sum_x w_r(x)p_L(x),\quad
 B_r(\infty)=d_0+\sum_x w_r(x)\Pi(x),\qquad
 b_r(L)=L\partial_L B_r(L).
\]
Here \(B_r\) with time argument is a scalar, distinct from the spatial box. Use \(R_n=2^n,\ L_n=R_n^2\), \(n\ge1\), and \(R_0=1\) in this section. Define
\[
 Y_n=\max\left\{B_{R_n}(L_n),\ \max_{0\le j\le n} b_{R_j}(L_n)\right\}.       \tag{15}
\]
All terms use the **same clock**. They have finite counterparts in one open square of radius
\[
 H_n=16\log(2R_n),\qquad N_n=R_n+1+\lceil4eL_n H_n+H_n\rceil
                                                                    \tag{16}
\]
where \(H_n\) is the time cutoff in units of the mean and \(N_n\) is the radius. The derivative holds the square and detector fixed.

**Theorem 8 (a finite test for some power).** The following statements are equivalent at the benchmark.
* \(D(r)=O(r^{-a})\) for some \(a>0\).
* \(Y_n^{\rm fin}=O(2^{-bn})\) for some \(b>0\).

The second statement with \(0<b\le 2\) gives the **same exponent** \(b\) for the plateau, full mass and a uniform instantaneous upper bound \(p(r,u)=O(r^{-b})\). In reverse any \(0<a<2\) gives \(b=2a/(2+a)\). There is no claim of equality between the optimal exponents. The finite inputs are Gaussian integrals of rational functions with no real poles. A finite list of inequalities at one height per scale suffices. No eigenvalue tests, distant spatial upper bound or tail condition at later clocks are part of (15).

⟨1⟩1. Differentiate (14) on compact intervals of positive means. The logarithmic derivative of \(1-k_L(g)\) is \(2t^2/(1+t^2)^2\), \(t=Lg\), in the sense of differentiation with respect to \(\log L\). It is bounded by \(1/2\), so differentiation passes through the finite measure. The ratio of \(k_L-k_{4L}\) to this derivative for \(t\ne0\) is \((15/2)(1+t^2)/(1+16t^2)\). Both functions vanish at zero. Thus
\[
 0\le(15/32)b_r(L)\le B_r(4L)-B_r(L)\le(15/2)b_r(L).
                                                                    \tag{17}
\]

⟨1⟩2. The two time weights for the finite computation in the original time variable are \(e^{-u/L}/L\) and \((u/L-1)e^{-u/L}/L\) on \(u>0\). Differentiation is dominated on compact mean intervals by an integrable exponential times a linear polynomial. Theorem 4 ⟨1⟩2 through time \(L_n H_n\) and the trivial bound two later give for each test in (15) the error
\[
 8e^{-H_n}+2(H_n+2)e^{-H_n}\le R_n^{-6}.
\]
Indeed integrate the common weight \((1+s)e^{-s}\) in scaled time, and use \(H_n\le32 R_n\). Maxima preserve this error.

⟨2⟩1. On a finite square put \(\mathscr L(X)=K^{\rm fin}X-XK^{\rm fin}\) on matrices. It is self-adjoint in the Hilbert–Schmidt norm. Integrating its unitary group shows the mean matrix from the site input is \((1+iL\mathscr L)^{-1}P_o\). Its logarithmic derivative is \(((1+iL\mathscr L)^{-2}-(1+iL\mathscr L)^{-1})P_o\). Here \(P_o=|o\rangle\langle o|\). Pair with the fixed diagonal \(w_r\). These formulas are rational in the Gaussian coordinates and have no real poles since the real part of each denominator eigenvalue is one.

⟨2⟩2. For deterministic enclosures the Gaussian truncation to fields of modulus at most \(V'\) costs at most \(2m_{N_n}/(V')^2\) by the time weights. Approximating all retained coordinates to \(\epsilon\) changes a probability at time \(u\) by at most \(2\lambda |u|\epsilon\) by Duhamel and the contraction bound. Integration costs at most \(6\lambda L_n\epsilon\). This gives enclosures by finite Gaussian cell integration. Positivity (17) is used only in the plane.

⟨1⟩3. Suppose \(Y_n^{\rm fin}\le C_0 R_n^{-b}\) from some index onward and \(0<b\le2\). Fix any such \(n\). Sum (17) at the **fixed detector** \(r=R_n\) over all subsequent means, using (15)–(16) and the limit in (14). This gives
\[
 (1-e^{-1/2})D(R_n)\le B_{R_n}(\infty)
 \le (C_0+1)\left(1+\frac{15}{2(1-2^{-b})}\right)R_n^{-b}.           \tag{18}
\]
The left inequality includes \(d_0\) and uses \(|x|_2>R_n\) outside the square. Between consecutive radii monotonicity costs at most \(2^b\). A larger assumed exponent can first be reduced to two. Since \(D(r)\downarrow d_0\), full mass follows. The continuous projection has expected diagonal zero at every site by covariance, so vanishes almost surely by positivity and countability. The instantaneous bound follows from Lemma 5.

⟨1⟩4. Conversely take \(D(r)\le C r^{-a}\) for all real \(r>0\), increasing \(C\ge1\) over bounded radii, with \(0<a<2\). There is full mass. Using \(w_r(x)\le\min(1,|x|_\infty^2/r^2)\), Tonelli gives
\[
 B_r(L)\le B_r(\infty)\le\int_0^1 2vD(rv)dv\le 2Cr^{-a}/(2-a).
\]
To bound **all** the smaller-detector changes a one-sided estimate at a single site suffices.

⟨2⟩1. With \(\eta=1/(2L)\) and \(Y(z)=\Im (K-z-i\eta)^{-1}\), Lemma 1 and the first conditional average in Theorem 2 give
\[
 \int k_L(g)d\Delta_x
   =\frac{2\eta}{\pi}\int_{\mathbb R}\mathbb E\det Y(z)|_{\{o,x\}}\,dz
   \le \pi W/L
\]
for \(x\ne o\), and the left side is zero at the origin. Indeed the convolution of \(\eta/(z^2+\eta^2)\) with itself equals \(\pi k_L(z)/(2\eta)\), by Fourier inversion of \(\pi e^{-\eta |u|}\) and multiplication. The absolute integrals are finite by this bounded convolution and the product variation bound. The deleted diagonal imaginary part integrates to \(\pi\) by spectral calculus and Tonelli, giving the constant after the first conditional average.

⟨2⟩2. Evenness in time from Lemma 5 makes the site multiplier of the exponential clock \(k_L\). Since \(0\le k_L-k_{4L}\le k_L\), subtracting the two site averages and using \(\nu_x\ge0\) gives \(p_{4L}(x)-p_L(x)\le\pi W/L\). Thus for any \(r>0\) and integer \(h\ge1\)
\[
 B_r(4L)-B_r(L)\le \pi W m_h/L+Q(h,4L).
\]
On the inside sum only the positive increases and on the exterior drop the earlier law. Independently of \(L\), Lemma 5 gives \(Q(h,4L)\le10 C 8^a h^{-a}\) by taking \(\lfloor h/4\rfloor\) for \(h\ge8\) and the unit bound otherwise.

⟨2⟩3. Take \(h=\lceil L^{1/(2+a)}\rceil\), so \(m_h\le25L^{2/(2+a)}\) for \(L\ge1\). By (17) and the finite error one may take
\[
 Y_n^{\rm fin}\le\left(1+\frac{2C}{2-a}
     +\frac{32}{15}(25\pi W+10 C 8^a)\right)R_n^{-2a/(2+a)} .
\]
Any original positive upper exponent can be reduced to one in \((0,2)\). QED by ⟨1⟩1–4.

## 4. Late averages for the entire local response from scalar concentration

The next result supplies late matching with **no assumption about the coherent rank, decay of coherent gap measures or a rate of convergence to the plateau**. Only a scalar spatial annulus needs energy localization. In the notation of the plan put
\[
 e_x(u)=\operatorname{Tr}(B_x\mathcal U_u(A)),\qquad
 e_x(\infty)=\operatorname{Tr}(B_x\Psi(A)),\qquad
 C_{BA}=\left(\sum|B_{ij}|\right)\left(\sum|A_{ij}|\right).
\]
Here \(A,B\) are any fixed local matrices and their supports lie in the square of integer radius \(d/2\), \(d\) an even nonnegative integer. The conclusion controls absolute differences **summed over the exterior translates**, before any choice of angular test.

**Lemma 9 (filtered columns).** Suppose \(b_z(E)\) are jointly Borel, bounded individually in \(E\), with \(z\) in a sigma-finite measure space and
\(\int |b_z(E)|^2dz\le\kappa\mathbf1_I(E)\) for all real \(E\). For integer \(r\ge1\),
\[
 \int\mathbb E\|\chi_{B_{4r}^c} b_z(K)\delta_o\|^2 dz\le9\kappa D_r(I).         \tag{19}
\]
A single multiplier is allowed by using counting measure.

⟨1⟩1. For each real \(v\) factor \(b_z(K)=(P_I U(v))(b_z(K)U(-v))\) for almost every \(z\) on the spectral support. To avoid any exceptional-set issue replace the multipliers by \(\mathbf1_I b_z\) first. The integrated squared column change is zero by Tonelli with \(N\). Decompose as in Lemma 5 with \(r=h\), truncating \(P_I U(v)\) at displacement \(r\) with error \(Y(v)\), and using the absolute landing cutoff \(F\) of that lemma on the second factor.

⟨1⟩2. The averaged squared norm of the term with \(1-F\) is bounded at each \(v\) by the integrated exterior squared column of \(b_z(K)U(-v)\) at \(r\), since the left operator is contractive. For the other error use the Fourier integral of \(F\) at cost at most two. For each Fourier unitary \(Z_q\), cyclicity on covariant operators gives
\[
 \int\mathbb E\|Y(v)Z_q b_z(K)U(-v)\delta_o\|^2 dz
 \le\kappa\|Y(v)\|_{2,\mathcal T}^2.
\]
Indeed conjugate \(Y(v)\) by \(Z_q\) as in Lemma 5, cycle the right factors and integrate \(|b_z|^2(K)\) in the sense that their integral is at most \(\kappa\mathbf1\) by the spectral theorem. All traces can first be written as positive squared column or row sums, so Tonelli applies.

⟨1⟩3. Average over \(0\le v\le T\) and let \(T\to\infty\). For each bounded multiplier the time mean inside a fixed square converges to the atomic sum weighted by the squared modulus of the multiplier. Integrate the phase on the product of the two finite spectral measures and use bounded convergence to retain the diagonal, as in Lemma 1. Subtract the inside from the time-independent total. Integration in \(z\) passes by domination by \(\int|b_z|^2dN\), integrable with total at most \(\kappa\). Hence the first error has limiting squared upper bound \(\kappa D_r(I)\). The trace norm squared of \(Y(v)\) averages to \(D_r(I)\) by the same calculation with \(P_I\). In the joint norm over time, field and \(z\), the two errors therefore cost at most \((1+2)\sqrt{\kappa D_r(I)}\) in the limit. The retained product is supported inside \(B_{4r}\), and the original column is independent of \(v\). QED by ⟨1⟩1–3.

**Theorem 10 (uniform late matching).** Let \(n\ge R\ge d+4\) be integers, \(r=\lfloor(R-d)/4\rfloor\), \(t=\lfloor(n-d)/4\rfloor\). For the amplitude \(f\) in Theorem 2, any centre \(u_0\), any \(L,h>0\), any Borel \(I\), with \(I^+\) as in (3),
\[
\begin{split}
 &\sum_{|x|_\infty>R}\left|\int f(v)^2 e_x(u_0+Lv)\,dv-e_x(\infty)\right|\\
 &\qquad\le C_{BA}\left[
 11D(t)+\frac{24b_0(m_{n+d}-1)}{\pi L}|I^+|
 +10\left(\sqrt{D_r(I^c)}+\frac{\sqrt{12}}h\sqrt{D_r(I)}\right)^2\right].
\end{split}                                                       \tag{20}
\]
In particular suppose \(d_0=0\), \(0<a\le2\), and for each \(\epsilon>0\) there is a finite \(H_\epsilon\) such that at every sufficiently large integer \(R\) one can choose a deterministic Borel set \(I_R\) with
\[
 |\{z:\operatorname{dist}(z,I_R)\le R^{-2}\}|\le H_\epsilon R^{-a},\qquad
 A_{R,2R}(I_R^c)\le\epsilon R^{-a}.                                 \tag{21}
\]
Then \(D(R)=O(R^{-a})\) and
\[
 \boxed{\ {}
 \lim_{S\to\infty}\limsup_{R\to\infty}\ {}
 R^a\!\sup_{u_0\in\mathbb R,\ L\ge S R^2}
 \sum_{|x|_\infty>R}
 \left|\frac1L\int_{u_0}^{u_0+L} e_x(u)du-e_x(\infty)\right|=0 .
 \ }                                                               \tag{22}
\]
No common centres across scales are needed. Full mass is a separate hypothesis in (21)–(22). It can for example be supplied by \(B^{\rm fin}_{R_n}(L_n)\to0\) and summability in \(n\) of \(\max_{j\le n}|b_{R_j}^{\rm fin}(L_n)|\), by (17), the finite errors and the telescoping in (18), without a specified power. Estimate (20) itself uses neither full mass nor (21).

⟨1⟩1. Expand in matrix units. Each summand is a fixed magnetic phase of modulus one times a product of an entry from \(i\) to \(x+b\) and a conjugated entry from \(j\) to \(x+c\). Each of the four possible input/output offsets has sup norm at most \(d\). The polarization of Theorem 2's Plancherel identity replaces the time average by the integral of the corresponding products of \(g_z(K)\) entries. By \(\int j_z(E)dz=1\) the plateau product can likewise be written as the integral of its atomic diagonal with weight \(j_z\). Absolute integrability after summing in \(x\) follows by Cauchy–Schwarz and the unit integrated column norms. The magnetic translation phases remain external to these estimates.

⟨1⟩2. Work on \(R<|x|_\infty\le n\) and \(z\in I^+\). After subtracting the atomic diagonal only \(E\ne E'\) remains. On this set the absolute product of entry densities is dominated, by the positive spectral matrix in Lemma 1, by the geometric mean of the densities of
\[
     \mu_{x+b}(dE)\mu_j(dE'),\qquad \mu_i(dE)\mu_{x+c}(dE').
\]
Use the common dominating trace measure on these finitely many sites. Multiply by \(a_z(E)a_z(E')\), apply Cauchy–Schwarz including expectation and the sum over \(x\). Each factor before the square root is bounded by
\[
 \sum_{y\in B_{n+d}}\left(c_y(z)-j_z\Pi_{\cdot}(y)\right)
      \le j_zD_{n+d}+24b_0(m_{n+d}-1)/(\pi L).
\]
Indeed the displacements are injective translates, covariance identifies the two diagonal products, and simplicity identifies their common-energy contribution. The final bound is Theorem 2 ⟨1⟩3. Integrating charges at most \(D_{n+d}\) and the displayed frequency cost in (20).

⟨1⟩3. On \(z\notin I^+\), split each column at energies in \(I^c\) and \(I\). The integrated squared multiplier bounds there are one and \(12/h^2\), respectively, by Theorem 2. Lemma 9 and Minkowski thus bound each exterior column norm over field, translates and these frequencies by
\[
      3\left(\sqrt{D_r(I^c)}+\sqrt{12D_r(I)}/h\right).
\]
The exterior translates have displacements exceeding \(4r\). For the plateau use the same reasoning directly on the atomic sums with coefficient one in place of three. Cauchy–Schwarz on the two products gives the factor ten. For all frequencies beyond the spatial radius \(n\) instead, (19) and the atomic bound cost \(9D(t)+D(t)\) in total. Add \(D_{n+d}\le D(t)\) and sum the absolute matrix coefficients. This gives (20).

⟨1⟩4. With \(\epsilon=1\) in (21), the annular mass is at most \((WH_1+1)R^{-a}\) by the density bound for \(N\). Sum the dyadic annuli, using \(d_0=0\) to obtain \(D(R)\le C R^{-a}\) eventually, \(C=(WH_1+1)/(1-2^{-a})\).

⟨2⟩1. For a fixed integer \(J\ge1\) and general \(\epsilon\), take \(I=\bigcup_{j=0}^{J-1}I_{2^jr}\) in (20). Then
\[
 D_r(I^c)\le\left(\epsilon/(1-2^{-a})+C2^{-Ja}\right)r^{-a},\qquad
 |I^+|\le H_\epsilon r^{-a}/(1-2^{-a})
\]
once \(h/L\le(2^{J-1}r)^{-2}\). The last static remainder is the mass beyond the last annulus. This is a finite union for every use of the estimate.

⟨2⟩2. For all sufficiently large \(R\) one has \(r\ge R/8\). Take \(n=mR\) with \(m\ge1\) fixed integral, so \(t\ge mR/8\). In (20) times \(R^a\), the first term is at most \(11C(8/m)^a\). The last term is bounded by
\[
  20\cdot8^a\left(\epsilon/(1-2^{-a})+C2^{-Ja}+12C/h^2\right).
\]
For fixed \(m,J,h,\epsilon\) and \(L\ge SR^2\), the middle term is at most \(864 b_0 m^2 8^a H_\epsilon/(\pi S(1-2^{-a}))\) once the neighbourhood condition holds, in particular for \(S\ge h4^J\) and \(R\ge d\). First send \(S\to\infty\) after the radius upper limit, then take \(m,J,h\) large and \(\epsilon\) small. This proves (22) for the normalized weight \(f^2\) centred anywhere.

⟨1⟩5. For every time \(u\) the unaveraged exterior absolute sum is at most \(9C_{BA}D(r)\) by (19) and Cauchy–Schwarz, and at infinity at most \(C_{BA}D(r)\). Average the smooth means of length \(\theta L\) over centres uniform on the desired interval, for fixed \(0<\theta<1\). The resulting time weight is a convolution. Its \(L^1\) distance from the uniform density is at most \(\theta\), since translating that density by \(v\) costs at most \(2|v|/L\) and the shifts have modulus at most \(\theta L/2\). The smooth-mean assertion applies with \(\theta S\to\infty\), and the additional scaled cost is at most \(9C_{BA}8^a C\theta\). Let \(\theta\downarrow0\). QED by ⟨1⟩1–5.

**Corollary 11 (automatic plateau and late endpoint).** Assume full mass and (21). For a fixed local pair suppose \(R^aK_{R,sR^2}(B,A)\) converges in integrals on each finite positive time interval to a locally integrable \(G_{BA}(s)\). Then \(R^a K_{R,\infty}(B,A)\) has an ordinary limit \(A_{BA}\), determined by
\[
 A_{BA}=\lim_{S\to\infty}\frac1S\int_0^S G_{BA}(s)\,ds.
\]
If this convergence of integrals is given for positive pairs with continuous profiles, then \(G_{BA}(s)\to A_{BA}\) as \(s\to\infty\) for each such pair and their finite linear combinations. The assertion uses no positivity of an individual coherent entry in a matrix-unit expansion.

⟨1⟩1. By (19), the scaled responses are bounded uniformly in all times and sufficiently large radii, and the scaled plateaux are bounded as well. Thus the limits of interval integrals extend to zero by the same uniform bound. Apply (22) on \([0,SR^2]\) and take a convergent subsequence of scaled plateaux. Its limit differs from the displayed mean of \(G_{BA}\) by at most the upper limit error in (22) at \(S\), tending to zero. This proves both convergence and uniqueness by boundedness.

⟨1⟩2. For positive matrices each translated trace is nonnegative, so increasing the radius decreases the response at fixed time. Compare \(R\) to \(R'=\lfloor cR\rfloor\) for \(c>1\) and integrate in scaled time on any finite interval. On the second side change to the scaled variable \(s(R/R')^2\). The endpoints vary by a vanishing amount at uniformly bounded cost. Taking limits gives \(G_{BA}(s)\ge c^{-a} G_{BA}(s/c^2)\) in interval integrals, hence everywhere by continuity. Equivalently \(s^{a/2}G_{BA}(s)\) is nondecreasing.

⟨1⟩3. Fix \(0<\theta<1\). The means on both \([s,(1+\theta)s]\) and \([(1-\theta)s,s]\) tend to \(A_{BA}\) by subtraction of the means from zero. The first is at least \((1+\theta)^{-a/2}G_{BA}(s)\), the second at most \((1-\theta)^{-a/2}G_{BA}(s)\). Let \(s\to\infty\) and then \(\theta\downarrow0\). Extend by linearity. QED by ⟨1⟩1–3.

## 5. Removing a clock without a fast-tail estimate

In the rest of the chapter \(a>0\). All limits in the first hypotheses below are along integer radii. All locally uniform conclusions include moving scaled times and real radii, with the detector always using the floor.

**Theorem 12 (one site endpoint).** Let \(G\) be a bounded continuous nonnegative function on \([0,\infty)\), \(G(0)=0\). If for each positive integer \(j\),
\[
     R^a Q(R,R^2/j)\longrightarrow j\int_0^\infty e^{-js}G(s)\,ds,            \tag{23}
\]
then \(R^a p(R,sR^2)\to G(s)\) locally uniformly for \(s\ge0\). No static upper bound, tightness of a signed gap law or moment estimate is required. The same implication holds for \(p^\psi\) in Lemma 5 with its own continuous profile and its own tests in (23), provided the site tests also hold. These are the responses with a site detector, and by time reversal and covariance the analogous assertion with a site input uses the reversed-time vector tests.

⟨1⟩1. For the site or a tested vector write \(F_R(s)=R^a p^\psi(R,sR^2)\), \(G_\psi\) for its proposed limit. Push \(e^{-s}F_R(s)ds\) to \([0,1]\) by \(s\mapsto e^{-s}\). Every nonnegative integer moment converges by (23), including the mass. Polynomial approximation on \([0,1]\) gives weak convergence to the pushforward with \(G_\psi\) in place of \(F_R\). Its finite-time endpoints have no atoms. Approximating interval indicators above and below by continuous functions and undoing the bounded weight on compact intervals gives convergence of unweighted integrals there. Nonnegativity also permits moving endpoints tending to fixed finite values by bracketing.

⟨2⟩1. Consequently, if \(r_R/R\to c>0\), the same integral convergence for \(R^a p^\psi(r_R,sR^2)\) has limit \(c^{-a}G_\psi(s/c^2)\). Indeed scale first at the integer \(\lfloor r_R\rfloor\) and change variables. The moving endpoints are covered by ⟨1⟩1. This reasoning also permits noninteger \(R\) in the conclusion.

⟨1⟩2. For arbitrary \(s_R\to s\ge0\), fix \(0<\epsilon<1/6\), put \(h=\lfloor\epsilon R\rfloor\), \(k=\lfloor R\rfloor\). Use (9) with times \((s_R+v)R^2,-vR^2\) and radii \(k-3h,h\), then with times \(s_R R^2,vR^2\) and radii \(k,h\). In the normalized \(L^2\) norm on \(0<v<\delta\), Minkowski bounds \(\sqrt{R^a p^\psi(R,s_RR^2)}\) above by the square root of the average at \(k-3h\) at the shifted times plus an error, and below by the square root of the analogous average at \(k+3h\) minus that error. By evenness of the site response, for large \(R\) both errors are at most
\[
 (1+2/\epsilon)\|\psi\|_1
    \left(\delta^{-1}\int_0^\delta R^a p(h,vR^2)dv\right)^{1/2}.
\]
At fixed \(\epsilon\) this tends to zero in the ordered limits \(R\to\infty\), \(\delta\downarrow0\) by ⟨1⟩1–⟨2⟩1 and \(G(0)=0\).

⟨1⟩3. In the same limits the main terms are \((1\mp3\epsilon)^{-a/2}\sqrt{G_\psi(s/(1\mp3\epsilon)^2)}\) by continuity. Send \(\epsilon\downarrow0\) to squeeze. Sequential compactness of the time intervals gives local uniformity, since any violating sequence has a convergent subsequence of scaled times. For a site input and output \(|\psi\rangle\langle\psi|\), translating the pair back by \(-x\) and taking the adjoint gives the summed vector probability at time \(-u\) by covariance. The proof for these tests uses (9) with both times negated, leaving the site error unchanged. Spectral decomposition of finite matrices extends the implication to linear combinations of treated vector probes. QED by ⟨1⟩1–3.

**Corollary 13 (energy resolution at the diffusive scale).** Suppose the conclusion of Theorem 12 holds and \(D(R)=O(R^{-a})\). For a treated vector define \(I_{y,\eta}=[y,y+\eta]\). For **any** sequence \(\eta=\eta_R>0\) with \(R^2\eta_R\to\infty\),
\[
 \frac{R^a}{\eta}\int_{\mathbb R}
  \mathbb E\|\chi_{B_R^c}U(sR^2)P_{I_{y,\eta}}\psi\|^2dy\longrightarrow G_\psi(s) .    \tag{24}
\]
The convergence is locally uniform on positive times. It includes the site and, for the site, zero. For example \(\eta=R^{-a}\) works throughout \(0<a<2\). In particular there is no need for \(R\eta\to\infty\). This is an averaged interval placement, with no identification of individual energy contributions.

⟨1⟩1. The normalized overlap in \(y\) of two such intervals in energy is \((1-|g|/\eta)_+\). It is the Fourier transform of the probability density \(\eta\operatorname{sinc}^2(\eta u/2)/(2\pi)\), by taking the autocorrelation of an interval and applying Plancherel. Consequently the left side equals the convolution of \(R^a p^\psi(R,\cdot\, R^2)\) in scaled time with the same density at parameter \(R^2\eta\). Apply spectral calculus first to a single site, using the bounded overlap and finite variations, then sum by Tonelli.

⟨1⟩2. For all real times the scaled vector probabilities are uniformly bounded at large \(R\) by Minkowski on its finitely many columns, covariance and Lemma 5, since a fixed shift of the detector changes its inner radius by a bounded amount. The convolution densities are dilates of one integrable probability density and hence concentrate at zero. On compact subintervals of positive times use local uniform convergence and uniform continuity of the profile for small shifts, then the uniform bound on the complement. Evenness supplies both sides of zero in the site case. QED by ⟨1⟩1–2.

## 6. A positive spectral converse and cancellation at the square boundary

For \(p=(p_1,p_2)\in\mathbb R^2\) write
\[
 q_R(p)=((p_1+p_2)/(2R),(p_1-p_2)/(2R)),\qquad
 \rho(v)=\frac1{\pi(1+v^2)},\qquad \rho_*(v)=\frac{2\rho(v)}{1+v^2},\qquad
 \tau=\rho-\rho_* .
\]
Use one of these two fixed momentum densities, with the indicated range of exponents,
\[
 \sigma_1=\rho\otimes\rho\quad(0<a<1),\qquad
 \sigma_2=\rho_*\otimes\rho_*-\tau\otimes\tau\quad(0<a<2).
\]
The first is positive. The second is signed. Both have integral one and \(\int\tau=0\). For \(k=1,2\), define an even real measure on scaled gaps by
\[
 \mathfrak m_{k,R}=R^a\int_{\mathbb R^2}\sigma_k(p)\,
 (R^2g)_*\big(\mathbf1_{g\ne0}S_{q_R(p)}\big)\,dp,\qquad
 \xi_k(r)=r^{k-1}e^{-r}\quad(r>0).
\]
The sign of the gap is immaterial here. Evenness follows from (13) by complex conjugation and replacing \(q\) by \(-q\), which interchanges the energies. For a finite signed measure \(\mu\), \(\|\mu\|_{\rm var}\) denotes its total variation mass.

**Lemma 14 (the signed law has bounded variation after scaling).** Both laws satisfy
\[
 \begin{split}
 \mathfrak m_{k,R}(\mathbb R)&=R^a\int_0^\infty\xi_k(r)D(Rr)dr,\\
 \int(1-\cos(sy))d\mathfrak m_{k,R}(y)&=R^a\int_0^\infty\xi_k(r)p(Rr,sR^2)dr .
 \end{split}                                                       \tag{25}
\]
Suppose \(D(r)\le C r^{-a}\) for \(r>0\), \(0<a<2\). Put \(C'=4C/(2-a)\). Then
\[
 \|\mathfrak m_{2,R}\|_{\rm var}\le C'
 \left[\iint \rho_*(v)\rho_*(w)(|v|+|w|)^a dv\,dw
       +6\left(\int |v|^{a/2}|\tau(v)|dv\right)^2\right].          \tag{26}
\]
In particular the bound stays finite in the previously problematic range \(1\le a<2\). Bounding the original signed density in absolute value before cancelling the axis terms would lose this range.

⟨1⟩1. Fourier inversion of \(e^{-|t|}\) gives the characteristic function of \(\rho\). Differentiating the scaled Cauchy density \(b/[\pi(b^2+v^2)]\) at \(b=1\) gives \(\tau\), with integrable domination by a fixed multiple of \(\rho\) for \(1/2\le b\le2\). Thus \(\widehat\tau(t)=-|t|e^{-|t|}\) and \(\widehat\rho_*(t)=(1+|t|)e^{-|t|}\). The two transformed spatial multipliers at \(q_R\) are \(e^{-z}\) and \((1+z)e^{-z}\), since \(z=|x|_\infty/R=(|x_1+x_2|+|x_1-x_2|)/(2R)\). Their losses from one equal \(\int_0^z\xi_k(r)dr\). Apply (14) and Tonelli to these nonnegative spatial losses, keeping the defect in the first identity. The momentum law is absolutely continuous after periodization. This proves (25) without the power hypothesis.

⟨1⟩2. The power bound implies full mass as in Theorem 8. Write \(S_q^\circ=\mathbf1_{g\ne0}S_q\) and \(Z_q=e^{iq\cdot X}\). At **every** momentum the measure \(S_q^\circ\) is the expected squared norm on ordered unequal energies of
\[
             V_q(E,E')=P_{\{E'\}} Z_q^* P_{\{E\}}\delta_o .
\]
In this formula the norm includes counting the sample atoms. Its squared total norm is
\[
       l(q)=\sum_x(1-\cos(q\cdot x))\Pi(x).
\]

⟨2⟩1. On a rectangle \(I\times J\), (13) equals \(\mathcal T(P_I Z_q P_J Z_q^*)\) by expanding at the origin and translating each displacement to its negative. For a partition of \(I\) into grid cells \(C_i\), use cyclicity for the covariant operators \(P_{C_i}\) and \(Z_q P_J Z_q^*\) to get \(\sum_i\mathbb E\|P_J Z_q^* P_{C_i}\delta_o\|^2\). The terms are nonnegative and total at most one. For each sample the orthogonal array of input pieces tends under mesh refinement, in this squared-norm sum, to the array of singleton pieces. Indeed keep finitely many atoms first, eventually separated, then the omitted array has squared norm at most the omitted site mass before or after either contraction. Minkowski and exhaustion prove the assertion. Dominated convergence gives the expected sum, and orthogonality at the output gives the claimed pair law before the unequal-energy restriction.

⟨2⟩2. Measurability of these sums follows also by listing all atoms through the quantiles of \(\sum_y c_y\mu_y\) with positive summable weights of sum one. Use rational probability levels strictly inside the jumps, testing the jump by shrinking intervals, and omit repeated values. This lists each visible atom of any site. Equality of the measures on rectangles extends by uniqueness. The diagonal Fourier identity of Lemma 7 now holds everywhere, since the total off-diagonal mass is continuous in \(q\) by the norm bound in the next step (or by dominated convergence in this array). The Fourier series is continuous by absolute summability and real by evenness of \(\Pi\), which follows by translating the adjoint entry. This proves the formula for \(l\).

⟨1⟩3. On the common array with the field included in the norm, orthogonality at the output gives
\[
 \|V_{p+q}-V_p\|^2\le
 \mathbb E\sum_E\|(Z_q^*-1)P_{\{E\}}\delta_o\|^2=2l(q).
\]
Here the extra unitary \(Z_p^*\) disappears on dropping the output restriction. For any two vector arrays the variation distance of their squared-norm measures is at most the norm of their difference times the sum of their norms, by Cauchy–Schwarz. Therefore
\[
 \|S_{p+q}^\circ-S_p^\circ-S_q^\circ\|_{\rm var}
 \le 2\sqrt{2l(p)l(q)}+3l(q)\le 6\sqrt{l(p)l(q)}
                                                                    \tag{27}
\]
where for the last bound label the smaller of the two losses by \(l(q)\), using symmetry. This includes zero losses. The momenta in (27) are arbitrary, including those on either diagonal line.

⟨1⟩4. With \(d'=|v|+|w|>0\), the elementary bound \(1-\cos t\le2\min(1,t^2)\) and the radial integral of Theorem 8 give
\[
        l(q_R(v,w))\le C'(d'/R)^a .
\]
This holds also at zero. In the \(\tau\otimes\tau\) term subtract \(S_{q_R(v,0)}^\circ+S_{q_R(0,w)}^\circ\) before integration, since each integrates to zero against the other factor. Apply (27), then push forward in the gap variable, which cannot increase variation. The remaining positive product term costs the integral of the preceding loss estimate. This proves (26). The two integrals converge since \(\rho_*\) has fourth-power decay and \(|\tau|\le\rho\) has second-power decay. QED by ⟨1⟩1–4.

**Theorem 15 (sharp spectral converse).** Fix \(k\in\{1,2\}\), \(0<a<k\), \(A_*>0\). Let \(G\) be bounded continuous and nonnegative on \([0,\infty)\), with \(G(0)=0\), \(G(s)\to A_*\) as \(s\to\infty\). Write
\[
 M=A_*\Gamma(k-a),\qquad
 H(s)=\int_0^\infty \xi_k(r)r^{-a}G(|s|/r^2)\,dr .
\]
The following are equivalent.

1. \(R^aD(R)\to A_*\) and \(R^a p(R,sR^2)\to G(s)\) for every fixed \(s>0\).
2. The measures \(\mathfrak m_{k,R}\) converge weakly against bounded continuous functions to a finite even real measure of mass \(M\) and Fourier transform \(M-H(s)\).
3. The masses converge to \(M\) and for each positive rational \(\ell\),
\[
 \int\frac{\ell^2 y^2}{1+\ell^2 y^2}\,d\mathfrak m_{k,R}(y)
       \longrightarrow \int_0^\infty e^{-v}H(\ell v)dv .                \tag{28}
\]

The dynamical conclusion in fact holds locally uniformly, including zero and moving real radii. The measures in the second condition are automatically tight **in variation** as \(R\to\infty\). The limit has no atom at zero. For \(k=1\) it is positive, so \(M-H\) must be positive definite. The theorem tests the whole site profile, including arbitrary sums of dilations, without separating them.

⟨1⟩1. Assume condition 1. As in Theorem 8 take \(D(r)\le Cr^{-a}\) at all real \(r>0\). Then \(p(r,u)\le C_1 r^{-a}\) for all times, for example \(C_1=10\cdot 8^a C\) by Lemma 5. Dominated convergence gives (23) and Theorem 12 supplies moving radii and times. In (25) the two radial integrands after scaling are dominated by \(C_1\xi_k(r)r^{-a}\), integrable since \(a<k\). Hence the mass tends to \(M\) and the cosine transform tends to \(M-H(s)\) at every real \(s\).

⟨1⟩2. To justify variation tightness consider the positive measures
\[
      \mu_{R,p}=R^a(R^2 g)_* S^\circ_{q_R(p)} .
\]
For each fixed momentum parameter \(p\) these are bounded in mass by Lemma 14 and tight in the large-radius limit.

⟨2⟩1. For \(d'=|p_1|+|p_2|>0\), (13) and \(1-\cos t\le2\min(1,t^2)\) give
\[
 \int(1-\cos(sy))d\mu_{R,p}\le
    4\int_0^1 v R^a p(Rv/d',sR^2)dv .
\]
For clarity, the last \(p(\cdot,\cdot)\) is the site probability. At \(d'=0\) the measure is zero. The right side converges by the domination \(4C_1(d')^a v^{1-a}\), and its limit tends to zero as \(s\to0\) by continuity of \(G\) at zero. For \(\delta>0\), the mass outside \([-2/\delta,2/\delta]\) is at most twice the mean of this cosine loss for \(0<s<\delta\), since \(1-\operatorname{sinc}(\delta y)\ge1/2\) there. Pass to the radius upper limit by the same domination, then let \(\delta\downarrow0\). This proves tightness.

⟨2⟩2. For \(k=1\) integrate this assertion with the mass bound \(C'(d')^a\), integrable against the Cauchy product since \(a<1\). For \(k=2\) use the positive \(\rho_*\) product and the subtracted mixed difference of Lemma 14. For each fixed \(p\) the variation tail of the latter is bounded by the sum of the three positive tails, each tight by ⟨2⟩1. Uniformly in \(R\) it is also dominated by \(6C'|p_1p_2|^{a/2}\) by (27), integrable against \(|\tau|\otimes|\tau|\). Reverse Fatou with these majorants followed by dominated convergence proves variation tightness. This is where the cancellation is needed.

⟨1⟩3. Uniformly bounded variation and tightness permit extraction from every subsequence by applying compact weak extraction separately to positive and negative parts on the compactified line. The tail bounds exclude endpoint mass and permit testing all bounded continuous functions by cutoff. Equivalently compact extraction follows by a diagonal subsequence on countably many dense continuous functions and positive Riesz representation. The transforms just obtained identify all limits by Fourier inversion on smooth compactly supported tests and Fubini with finite variation. Hence condition 2 holds. The transform vanishes at infinity by domination in \(H\). Averaging it on symmetric intervals tending to the whole line and using bounded convergence of the sinc kernels shows that the limiting atom at zero vanishes. Integrating \(1-\cos(\ell vy)\) against \(e^{-v}dv\) gives the bounded continuous test in (28), proving condition 3 from condition 2.

⟨1⟩4. Assume condition 3 alone. The mass identity in (25) is nonnegative even for the signed law and dominates \(R^a D(R)\int_0^1\xi_k(r)dr\). Thus \(D(r)\le Cr^{-a}\) for real \(r>0\) after enlarging \(C\), and the previous instantaneous bound applies. The variation norms are now uniformly bounded by (25) for \(k=1\) and (26) for \(k=2\). In (28) a varying positive parameter approaching the tested value costs at most half the absolute change in its logarithm times this uniform norm, by the derivative estimate of (17).

⟨2⟩1. Fix any positive integer \(j\). On an arbitrary sequence of real radii tending to infinity consider the decreasing functions of \(r>0\)
\[
 R^aD(Rr),\qquad R^a Q(Rr,R^2/j).
\]
Both are bounded by \(C_1 r^{-a}\). Their integrals against \(t^k r^{k-1}e^{-tr}dr\) converge for every integer \(t\ge1\) to those of the respective continuous functions
\[
 A_*r^{-a},\qquad r^{-a}\int_0^\infty e^{-v}G(v/(jr^2))dv .
\]
Indeed take \(R'=\lfloor R/t\rfloor\), \(t_R=R/R'\) for sufficiently large \(R\). Replace \(t\) in the weight by \(t_R\) at vanishing cost by the integrable majorant \(C_1(2t)^k r^{k-1-a}e^{-tr/2}\). Changing variables \(r'=t_R r\) gives \(t_R^a\) times the mass in (25) at \(R'\), or the left side in (28) at \(R'\) multiplied by \(t_R^a\) with \(\ell=t_R^2/j\). The latter tends to the test at the rational \(t^2/j\) by ⟨1⟩4. The claimed limits follow by substitution into \(M,H\). The exchange in (28) uses a finite signed measure at each radius.

⟨2⟩2. Extract each decreasing family on positive rational radii and bracket by monotonicity to obtain a further subsequence converging at every continuity point of a monotone function. There are at most countably many exceptions, since each jump contains a distinct rational in its open range. The majorant above passes every Laplace integral to these limits. For each difference from its proposed continuous limit, multiply by \(r^{k-1}e^{-r}dr\) and push to \([0,1]\) by \(r\mapsto e^{-r}\). This finite signed measure has every polynomial moment zero by the integer tests, hence vanishes by uniform approximation. The original functions agree almost everywhere. Bracket \(r=1\) between arbitrarily close good points and use continuity of the proposed functions. Every subsequence permits this extraction, proving both limits at one for the full sequence.

⟨1⟩5. The first limit at one is the plateau assertion, and the second for all \(j\) gives (23). Apply Theorem 12. This proves condition 1, with no tail assumption added to condition 3. QED by ⟨1⟩1–5.
