# Can energy localisation of the escape force a coherent channel of finite rank?

Research draft, 27 December 2026. All new conclusions below await independent checking. No change of status in the record.

**What this note contributes.** In the magnetic Gaussian plane one can separate two problems. A scalar probability must select small energy windows. Within each window a deterministic local observable, summed over its magnetic translates, must have small variance *after spectral compression*. This variance is a one-particle quantity that involves neither the displacement threshold nor the far-field channel. The estimates below give a uniform-in-time reduction with explicit errors. They work also at the borderline window width $1/R$. They do not postulate independent endpoint samples or a trivial random commutant. They locate a possible extra contribution at a single time, the coherent interference of distinct energies. A short time average removes it without a spectral variance assumption between distinct energies.

**Status.** Sections 1–3 give unrefereed deterministic and disorder-averaged estimates. The transfer in §4 is conditional. In particular neither concentration on four shrinking windows nor vanishing compressed variance is asserted at the benchmark. The energy scale $R^{-a}$ in §4 is an assumption on the escape. It does not enter the finite estimates.

## 1. Notation and three elementary bounds

Use [the plan](../PLAN.md) on the infinite plane with arbitrary flux and $\lambda>0$. Write $\tau(C)=\mathbb E C_{oo}$ for the trace per site on bounded covariant kernels and $\|C\|_2^2=\tau(C^*C)$, with $\|C\|$ the essential supremum of the operator norm. We use **me-spectral**, **me-moments** and **mt-channel** from [REVIEW58, §6, A1, A3, A15](../../REVIEW58.md) for covariance, the limit against compact probes, trace cyclicity, the site spectral averaging bound $N(I)=\tau(P_I)\le W|I|$ with $W=(\sqrt{2\pi}\lambda)^{-1}$, and the spectral definition of the plateau. Here $P_I=\mathbf1_I(K)$, $U_u=\exp(-iuK)$ and
$$
 D_r(I)=N(I)-\mathbb E\sum_{x\in B_r}\sum_{e\in I}
                           |P_{\{e\}}(x,o)|^2,\qquad
 B_r=\{x:|x|_\infty\le r\}.
$$
Each sum over $e$ is over the atoms of the sample. In $D_r$ the continuous part contributes its full mass. Real radii mean their integer parts.

For a fixed finite matrix $A$, let
$$
 a=\mathcal L(A)=\sum_{y\in\mathbb Z^2}T_y A T_y^*,\qquad
 m_A=\sum_{i,j}|A_{ij}|,\qquad
 l_A=\max\{|i|_\infty:i\text{ is in the support of }A\}
$$
with $l_0=0$ for the zero matrix. A similar convention applies to $B$ and $b$. For bounded covariant $V$ put
$$
 S_r(V)=\mathbb E\sum_{|x|_\infty>r}|V(x,o)|^2,\qquad
 L_{R,g}(B,A;V)=\mathbb E\sum_x g(x/R)^2\operatorname{Tr}(B_x V A V^*).
$$
A mask $g$ is real, smooth on $\mathbb R^2$, $0\le g\le1$, equal to zero for $|y|_\infty\le c$ for some $c>0$, and one off a compact set. A sharp exterior is allowed when explicitly stated. All estimates for $L$ with a sharp exterior use the square in the plan. The coordinate $R$ will be a positive integer. Put
$$
 V^g(x,y)=g((x-y)/R)V(x,y),\quad
 \widehat h(k)=(2\pi)^{-2}\int e^{-ik\cdot y}(1-g(y))\,dy,
$$
$$
 M_g=1+\int|\widehat h(k)|\,dk,\qquad
 J_g=\int |k|_1|\widehat h(k)|\,dk,\qquad
 L_g=\sup_y\|\nabla g(y)\|_1 .
$$

### Lemma 1. Lifting a local probe

The lift is a positive linear map into deterministic finite-range covariant kernels, $\mathcal L(P_o)=1$, $\|a\|\le m_A$ and
$$
 \tau(aC)=\mathbb E\operatorname{Tr}(A C) \quad\text{for bounded covariant } C.
 \tag{1}
$$
Further $\|V^g\|\le M_g\|V\|$, $\|V^g\|_2^2\le S_{cR}(V)$, and
$$
 \left|L_{R,g}(B,A;V)-\tau(bV^g a (V^g)^*)\right|
 \le \frac{2L_g(l_A+l_B)}{R}\,m_A m_B\, S_{cR-l_A-l_B}(V)
 \tag{2}
$$
when $cR>l_A+l_B$. Both expressions are absolutely defined. For any two bounded covariant kernels $V,V'$ the difference of the two trace expressions is at most
$$
 m_A m_B\|(V-V')^g\|_2\,(\|V^g\|_2+\|(V')^g\|_2).
 \tag{3}
$$

**Proof.**

⟨1⟩1. A lifted matrix unit $|i\rangle\langle j|$ has one entry of modulus one in each row and column, with displacement $i-j$. The partial sums over any exhaustion converge strongly on finite vectors and then on all vectors since their norms are at most one. For a finite matrix the triangle bound gives the asserted norm and covariance follows because the projective phase cancels in conjugations. Positivity follows by summing positive quadratic forms. On the diagonal site projection the translates sum to the identity. In $\tau(aC)$ the term from $(i,j)$ has translate $-i$. Translate the product back by $i$ and use covariance of the law. This gives $A_{ij}\mathbb E C_{ji}$, proving (1).

⟨1⟩2. Write $\alpha_q(V)=e^{iq\cdot X}V e^{-iq\cdot X}$, where $X$ denotes the two position coordinates. The phases only depend on displacement, so this preserves covariance. Fourier inversion gives
$$
 V^g=V-\int\widehat h(k)\alpha_{k/R}(V)\,dk .
$$
Here $1-g$ is smooth with compact support. Repeated integration by parts gives finite $M_g,J_g$. Integrating matrix coefficients defines a bounded operator of the claimed norm. The trace Hilbert norm follows from the root column and the support of $g$.

⟨1⟩3. Expand $\tau(bV^g a(V^g)^*)$ into entries. A pair $B_{ij},A_{kl}$ contributes the same summands as in $L$, with $g(x/R)^2$ replaced by
$$
         g((x+j-k)/R)\,g((x+i-l)/R).
$$
Indeed the $B$ translate must be $-i$ and the $A$ translate can be any $y$. Conjugate the entire product by $T_{-y}$, so the translate of $B$ becomes $x=-i-y$, and the root diagonal entry becomes the $x+i$ diagonal entry. The magnetic scalar phases cancel in this diagonal entry, and the phases internal to $B_x$ are retained. The unmasked amplitude factors are $V(x+j,k)$ and $\overline{V(x+i,l)}$. Their absolute product summed in $x$ and averaged is at most $\|V\|_2^2$ by Cauchy–Schwarz and translation of each column. This proves absolute summability and justifies expansion also by truncation. For the trace product the same argument applies with each multiplier bounded by one.

⟨1⟩4. The difference of the two weights in step 3 is bounded by $2L_g(l_A+l_B)/R$. When it is nonzero, either $|x|_\infty>cR$ or both displaced factors are nonzero. In either case both displacements exceed $cR-l_A-l_B$. Applying the same Cauchy–Schwarz bound on these displacements gives (2). Finally telescope the trace product in its two factors, using tracial Cauchy–Schwarz and $\|C D\|_2,\|D C\|_2\le\|C\|\,\|D\|_2$ for bounded covariant kernels. This gives (3).

⟨1⟩5. QED by steps 1–4.

### Lemma 2. Passing from spectral leakage to all times

For each Borel set $I$, any bounded Borel $h$ with $|h|\le1$ supported in $I$, and every integer $r\ge1$,
$$
 S_{3r}(h(K))\le18D_r(I).
 \tag{4}
$$
Consequently one can trim the same spectral set at *every* clock time, also for the difference between the full and energy-filtered evolution. The proof extends the strip argument of **mw-short**, [A18](../../REVIEW58.md), to arbitrary filters and keeps the continuous part explicit.

**Proof.**

⟨1⟩1. For the vertical strip define a rectangular operator $Y$ with label $(y,e)$ and entries $Y_{x,(y,e)}=P_{\{e\}}(x,y)$ for atoms in $I$. Then $YY^*=P_I P_{\rm pp}$ by orthogonality and strong summation. The operator norm is at most one. Measurability follows from the atom enumeration of A3. Translations permute the energy labels and act magnetically on sites. Let $D$ multiply the label by $h(e)$. The atomic contribution is $YDY^*$. Put
$$
 L=\mathbb E\sum_{|x|_\infty>r}\sum_{e\in I}|P_{\{e\}}(x,o)|^2,\qquad
 d=\tau(P_I(1-P_{\rm pp})),\qquad D_r(I)=L+d .
$$

⟨1⟩2. Multiply entries of $Y$ by the trapezoid in vertical displacement which is one through $r$, linear to zero at $2r$, then zero. Denote the result by $Y'$. It has norm at most $\sqrt 3$. Indeed the integer trapezoid is the cross-correlation of interval indicators of lengths $3r,r$ with equal centres divided by $r$. Their Fourier product has normalised $L^1$ norm at most $\sqrt{3r\,r}/r$ by Cauchy–Schwarz and Parseval. The multiplier acts by an integral of phase conjugations on sites and labels. For $Y''$ use the sharp cutoff through $r$, a bounded multiplier by summing $2r+1$ single diagonals. The mean squared row of $Y-Y'$ at the origin and mean squared norm of $(Y-Y'')^*\delta_o$ are at most $L$ by self-adjointness of each atomic projection and the squared cutoff error.

⟨1⟩3. Expand
$$
 Y D Y^*=(Y-Y')D Y^*+Y'D(Y-Y'')^*+Y'D(Y'')^* .
$$
The last product has vertical range at most $3r$. In the first product the mean squared row at the origin is at most $L$ by contraction and equals its mean squared column by covariance. The second product has mean squared column at most $3L$. The continuous term of $h(K)$ costs at most $d$ in mean squared column. The triangle inequality and Cauchy–Schwarz bound the square root of the vertical exterior probability by
$$
 (1+\sqrt3)\sqrt L+\sqrt d\le 3\sqrt{L+d}.
$$
The same argument in the horizontal coordinate is identical, as phase conjugations only use the coordinate difference. The union of the two exteriors gives (4).

⟨1⟩4. QED by steps 1–3.

## 2. A masked energy interval is still nearly in the interval

### Lemma 3. Spectral enlargement

Let $I=[e-d,e+d]$ with $d>0$, $Q=P_{[e-d-\gamma,e+d+\gamma]}$ with $\gamma>0$, $P=P_I$, and $V=h(K)$ with $|h|\le\mathbf1_I$. Then
$$
 \|V^g-QV^gQ\|_2\le
           \frac{4J_g\sqrt{N(I)}}{R\gamma}.
 \tag{5}
$$
Neither the clock nor a boundary value of a resolvent occurs on the right.

**Proof.**

⟨1⟩1. The conjugate $K_q=\alpha_q(K)$ has the same diagonal and the same domain as $K$, since the phase commutes with the unbounded real multiplication operator. The two horizontal and two vertical entries in each row and column of their difference have total modulus at most $2|q|_1$. Therefore $\|K-K_q\|\le2|q|_1$. Put $P_q=\alpha_q(P)$. It is a spectral projection of $K_q$ and $(K_q-e)P_q$ is bounded with norm at most $d$. In particular $KP_q$ is bounded. The trace of $P_q$ is $N(I)$ by the diagonal formula.

⟨1⟩2. By spectral support and step 1,
$$
 (d+\gamma)\|(1-Q)P_q\|_2
 \le \|(1-Q)(K-e)P_q\|_2
 \le 2|q|_1\sqrt{N(I)}+d\|(1-Q)P_q\|_2 .
$$
For the first inequality apply the spectral theorem to each root column outside the enlarged interval. For the last term in the second use $(K_q-e)P_q=P_q(K_q-e)P_q$ and right multiplication in the tracial norm. Thus $\|(1-Q)P_q\|_2\le2|q|_1\sqrt{N(I)}/\gamma$. The same bound holds for $P_q(1-Q)$ by adjunction.

⟨1⟩3. Both ends of $\alpha_q(V)$ lie in $P_q$ and it is a contraction. Use step 2 in
$\alpha_q(V)-Q\alpha_q(V)Q=(1-Q)\alpha_q(V)+Q\alpha_q(V)(1-Q)$.
The original $V$ already lies in $Q$ on both sides. Integrate the difference against $|\widehat h(k)|$ from Lemma 1 with $q=k/R$ to get (5). In this formula the Fourier transform always refers to $1-g$, independently of the spectral function $h$. The tracial norm triangle inequality for the integral follows also by applying Minkowski in the space of random root columns.

⟨1⟩4. QED by steps 1–3.

## 3. The finite estimate, including interference between different energies

Take $p$ distinct centres $e_i$, disjoint half-width $d$ intervals $I_i$ as in Lemma 3 and enlarged projections $Q_i$ with the same $\gamma$, also disjoint. Set
$$
 V_i=U_u P_{I_i},\quad Z_i=V_i^g,\quad Y_i=Q_iZ_i Q_i,\quad
 n_i=\sqrt{N(I_i)},\quad n=\sum_i n_i,\quad
 J=\mathbb R\setminus\bigcup_i I_i,\quad
 z=\sqrt{18D_{\lfloor cR/3\rfloor}(J)},\quad b_0=\frac{4J_g}{R\gamma}.
$$
Assume $cR\ge3$ and $cR>l_A+l_B$. The letter $J$ in this section denotes a spectral set only. Time remains in hopping units. For real functionals $\alpha_i$ on local Hermitian matrices suppose $|\alpha_i(A)|\le m_A$, and likewise for $B$. Write
$$
 v_i(A)=\|Q_i(a-\alpha_i(A)1)Q_i\|_2,\qquad
 v_{ij}(A)=\|Q_i a Q_j\|_2 \quad(i\ne j).
$$
The diagonal variance can be small even if the ordinary variance of $a$ in the energy window is large.

### Proposition 4. A quantitative replacement of the two probes

For $V=U_u$,
$$
 \left|L_{R,g}(B,A;V)
       -\sum_i \alpha_i(B)\alpha_i(A)\|Z_i\|_2^2\right|
 \le E_1+E_2+E_3+E_4+E_5,
 \tag{6}
$$
where
$$
 \begin{aligned}
 E_1&=\frac{2L_g(l_A+l_B)}{R}m_A m_B S_{cR-l_A-l_B}(V),\\
 E_2&=m_A m_B z(2n+z),\\
 E_3&=4m_A m_B b_0 n^2,\\
 E_4&=M_g\sum_i n_i\big[m_B v_i(A)+m_A v_i(B)\big],\\
 E_5&=M_g^2\sum_{i\ne j} v_{ij}(A)v_{ji}(B).
 \end{aligned}
$$
The time-independent right side obtained by substituting $18D_{\lfloor(cR-l_A-l_B)/3\rfloor}(\mathbb R)$ for the last factor of $E_1$ is valid when the floor is at least one. At the plateau take the ordinary time means of the left-side expressions *before* subtraction and absolute value. Then (6) holds with the time-independent right side and $E_5=0$. The plateau interpretation of $\|Z_i\|_2^2$ is
$$
 N(I_i)-\sum_x(1-g(x/R)^2)
              \mathbb E\sum_{e\in I_i}|P_{\{e\}}(x,o)|^2 .
 \tag{7}
$$
The interpretation of the first term for signed probes uses the ordinary mean of the full masked response. With full mass this is just the response of $\Psi$.

**Proof.**

⟨1⟩1. Apply (2), and drop $U_uP_J$ in the trace by (3). Lemma 2 shows $\|(U_uP_J)^g\|_2\le z$. The elementary inequality $\|Z_i\|_2\le n_i$ follows from the site norm and $g\le1$. The sum of the two retained and untrimmed norms is at most $2n+z$. Thus the combined cost is at most $E_1+E_2$.

⟨1⟩2. In the retained trace replace $\sum Z_i$ by $\sum Y_i$. By (5) the difference has norm of order two at most $b_0 n$, and each sum has that norm at most $n$. The cost is at most $2m_A m_B b_0 n^2$ by telescoping. The replacement of $\|Y_i\|_2^2$ by $\|Z_i\|_2^2$ in the eventual diagonal main term costs at most $2m_A m_B b_0\sum_i n_i^2$. Both are covered by $E_3$.

⟨1⟩3. In the diagonal term $\tau(bY_i aY_i^*)$ both test kernels can be compressed by $Q_i$ on both sides, by support and cyclicity. Replacing the first $a$ by its scalar costs at most
$v_i(A)\|Y_i^* bY_i\|_2\le v_i(A)M_g m_B n_i$.
Then replacing $b$ costs at most $m_A v_i(B) M_g n_i$ by the same argument. In the term $\tau(bY_i aY_j^*)$ with $i\ne j$, compress to $Q_j bQ_i$ and $Q_i aQ_j$. Tracial Cauchy–Schwarz and $\|Y_i\|,\|Y_j\|\le M_g$ give $E_5$ upon summation. Steps 1–3 prove the finite-time estimate and Lemma 2 gives the stated uniform replacement in $E_1$.

⟨1⟩4. At the plateau it is necessary to remove cross terms without presupposing dephasing of a sum over an infinite exterior. In the trace with the $Y_i$ inserted, average over $0\le u\le L$. Each $\tau(bY_i aY_j^*)$ with $i\ne j$ tends to zero as $L\to\infty$.

⟨2⟩1. Expand the two masks as the finite Fourier measures of Lemma 1, each of total variation at most $M_g$. For each pair of frequencies the integrand in the trace is, after cycling, of the form
$$
         \tau(C e^{-iuK_q}P_{I_i}(K_q)\,D\,
                         P_{I_j}(K_{q'})e^{iuK_{q'}}).
$$
Here $C,D$ are bounded covariant kernels independent of $u$ (the $Q_i,Q_j$ remain in them), with $\|C\|\le m_B,\|D\|\le m_A$. The tracial Hilbert space is the completion in $\|\,\cdot\,\|_2$. Left multiplication by the spectral projections of $K_q$ and right multiplication by those of $K_{q'}$ give commuting projection measures there. Indeed the operations are contractive. Countable additivity on bounded kernels follows by strong convergence on the random root column and dominated convergence, using adjunction for the right side. Density extends it to the completion.

⟨2⟩2. By the joint spectral theorem for commuting projection measures, the expression is an integral of $e^{-iu(E-E')}$ over $I_i\times I_j$ against the complex matrix element of the joint measure between $C^*$ and $D$. Its total variation is at most $m_B m_A$ by Cauchy–Schwarz on disjoint spectral sets. The ordinary mean has modulus at most
$2m_A m_B/(L\,\mathrm{dist}(I_i,I_j))$ for separated intervals. The assumed disjoint enlarged closed intervals guarantee positive separation. Integrate the bound against the two finite Fourier measures. All integrals are measurable by strong continuity of the phases and the functional calculus under conjugation. This proves step 4, uniformly also in the starting time.

⟨1⟩5. For $\|Z_i\|_2^2$ subtract the finite inside sum from the fixed total $N(I_i)$. Each inside mean has the atomic limit by the product spectral measure and bounded convergence. This gives (7). With full mass the same expression equals the atomic weighted sum by Tonelli.

⟨2⟩1. For the total unmasked bilinear response $\sum_x\mathbb E\operatorname{Tr}(B_x U_u A U_u^*)=\tau(bU_u aU_u^*)$ by the expansion of Lemma 1 with unit weights. Its ordinary mean exists by the same joint spectral theorem as in step 4, now keeping the diagonal of the joint measure. Subtract the finitely many entries weighted by $1-g^2$. Thus the first mean in (6) always exists. If there is full mass, **mt-channel** gives trace-norm convergence on $A$ at individual times, and the detector sum $\sum_x g(x/R)^2 B_x$ is bounded by $m_B$ by the matrix-unit proof of Lemma 1. Its pairing with the limit equals the sum of the pairings by strong convergence of the uniformly bounded partial sums and trace-class approximation. This proves the claimed identification without an exchange of the large-distance and large-time limits.

⟨1⟩6. QED by steps 1–5.

### Corollary 5. A small clock window eliminates $E_5$

Average the left of (6) **inside** the absolute value over any interval of length $\ell>0$. Use the uniform bound on $E_1$ when applicable. Then $E_5$ can be replaced by
$$
 \sum_{i\ne j}
   \min\left\{m_A m_B n_i n_j,\
   m_A m_B n_i n_j\left(\frac{2}{\ell|e_i-e_j|}+d\ell\right)\right\}.
 \tag{8}
$$

**Proof.**

⟨1⟩1. For an offset $v\in[0,\ell]$ from any starting time $u$,
$\|Y_i(u+v)-e^{-ive_i}Y_i(u)\|_2\le vd\, n_i$
by the spectral theorem, the entrywise norm contraction of the mask and compression. The trace changes from its central phase multiple by at most $2vd\,m_A m_B n_i n_j$ by telescoping.

⟨1⟩2. Average this error and the central phase. Their costs are respectively $d\ell\,m_A m_B n_i n_j$ and at most $2m_A m_B n_i n_j/(\ell|e_i-e_j|)$. Alternatively the trivial estimate at each time is $m_A m_B n_i n_j$. Insert these bounds in Proposition 4, step 3. QED.

## 4. A transfer theorem for the sharp square

Fix finitely many distinct real energies $e_1,\ldots,e_p$ and $0<a_*\le1$. In this note $a_*$ is the exponent denoted by $a$ in the plan. Let $\delta=R^{-a_*}$, $I_i(M,R)=[e_i-M\delta,e_i+M\delta]$, $M\ge1$, and $J(M,R)$ their joint complement. For fixed $M$, all intervals and any fixed multiple enlargements are disjoint for all sufficiently large $R$. Let $Q_i(t)=P_{[e_i-t,e_i+t]}$ for $t>0$. For fixed positive real linear functionals $\alpha_i$ on local Hermitian matrices assume $\alpha_i(P_o)=1$ and $|\alpha_i(A)|\le m_A$.

The spatial hypothesis is the following concentration for every $\rho>0$.
$$
 \lim_{M\to\infty}\limsup_{R\to\infty}\delta^{-1}
                  D_{\lfloor \rho R\rfloor}(J(M,R))=0 .
 \tag{C}
$$
This is a statement on the scalar plateau, including its defect. The variance hypothesis for a probe is
$$
 \lim_{t\downarrow0}\frac{\|Q_i(t)(a-\alpha_i(A)1)Q_i(t)\|_2^2}{t}=0
             \quad (1\le i\le p).
 \tag{V}
$$
For an instantaneous response, one sufficient extra hypothesis, imposed on the two probes in the product form given, is
$$
 \lim_{t\downarrow0}\frac{\|Q_i(t)a Q_j(t)\|_2\,
                         \|Q_j(t)b Q_i(t)\|_2}{t}=0\quad(i\ne j).
 \tag{X}
$$

Take one of the following observation rules, with $\mathcal A_R$ denoting either evaluation or averaging.

* The plateau. The scalar term $s_{i,R}(r,M)$ below is $D_{\lfloor rR\rfloor}(I_i(M,R))$.
* Any sequence of individual times $u_R$. The scalar term is $S_{rR}(U_{u_R}P_{I_i(M,R)})$.
* Any interval starting at $u_R$ of length $\ell_R$ with $\ell_R\to\infty$ and $\ell_R\delta\to0$. Use the ordinary average of the preceding scalar term. The interval length can be as small as $\log(2+R)$.

Assume that for $r$ in a neighbourhood of 1 there are real $s_i(r)$ continuous at 1 and satisfying
$$
 \lim_{M\to\infty}\limsup_{R\to\infty}
          |\delta^{-1}s_{i,R}(r,M)-s_i(r)|=0 .
 \tag{S}
$$
The rule may be different in different applications. No comparison between the scalar limits at different clocks is implicit in this formulation.

### Theorem 6. Transfer from scalar transport to arbitrary coherent probes

Under (C), (S), (V) for $A,B$ and **only for the single-time rule** (X), one has
$$
 \lim_{R\to\infty}\delta^{-1}\mathcal A_R K_{R,u}(B,A)
             =\sum_i s_i(1)\alpha_i(B)\alpha_i(A).
 \tag{9}
$$
For sharp cutoffs we require (V), and where applicable (X), on the positive and negative parts of the two probes as well. If the hypotheses hold for a spanning collection only, it suffices to prove (9) on that collection of positive probes and extend by linearity. In the plateau case, (C) by itself already implies full mass. Consequently the word plateau in this theorem has its original meaning for both probes. All $s_i(1)$ are nonnegative. If they are positive and the $\alpha_i$ are independent on local matrices, the rank is exactly $p$.

**Proof.**

⟨1⟩1. For each $\rho>0$, hypothesis (C) supplies a fixed $M_0$ with eventual $D_{\lfloor\rho R\rfloor}(J(M_0,R))\le2\delta$. Since $N(I_i)\le2WM_0\delta$,
$$
 D_{\lfloor\rho R\rfloor}(\mathbb R)
            \le (2+2WpM_0)\delta
 \tag{10}
$$
eventually. In particular its continuous mass vanishes, and full mass follows from **me-spectral**, **mt-channel**, A1 and A15. At any smooth mask with fixed $c>0$, (4) and (10) imply $S_{cR-l_A-l_B}(U_u)=O(\delta)$ uniformly in $u$, using $\rho=c/4$ once $R$ is large enough. A constant is $18(2+2WpM_0)$ for this choice of $\rho$.

⟨1⟩2. Fix a mask $g$. Apply (6) with $d=M\delta$, $\gamma=L\delta$ for fixed $M,L\ge1$. We detail the error limits after division by $\delta$. First, $E_1/\delta\to0$ by step 1. Although the crude estimate $n\le p\sqrt{2WM\delta}$ grows with $M$ after normalisation, the cost of dropping the complement can be bounded independently of this factor.

⟨2⟩1. In step 1 of Proposition 4, write $V=U_u$ and $V'=\sum_i V_i$. Then $\|V^g\|_2\le C_c\sqrt{\delta}$ for $C_c=\sqrt{18(2+2WpM_0)}$, and $\|(V')^g\|_2\le C_c\sqrt{\delta}+z$. Thus by (3) we may replace $E_2$ by $m_A m_B z(2C_c\sqrt{\delta}+z)$. Taking $\limsup_R$ and then $M\to\infty$ makes its normalised value vanish by (C) at $\rho=c/3$. This order of limits would be unjustified with an unbounded factor $\sqrt M$ and no rate in (C).

⟨2⟩2. The normalised $E_3$ is bounded above by
$32m_A m_B J_g p^2 W M/(LR\delta)$.
Since $R\delta\ge1$, the $\limsup_R$ vanishes as $L\to\infty$ for each fixed $M$. For fixed $M,L$, the compressed interval radius is $(M+L)\delta$. Thus (V) gives $v_i(A),v_i(B)=o(\sqrt{\delta})$ and $E_4=o(\delta)$. The corresponding $E_5=o(\delta)$ follows from (X) for a single time. At the plateau it is zero by Proposition 4 and for the clock window (8) gives the same little-oh estimate at every fixed $M$.

⟨2⟩3. The scalar masked term is independent of $L$. Hence fixing $M$, taking $\limsup_R$ and then $L\to\infty$ removes the width error even at $a_*=1$. Now let $M\to\infty$. The masked response agrees to $o(\delta)$ in this iterated sense with the sum of the masked scalar terms with coefficients $\alpha_i(B)\alpha_i(A)$.

⟨1⟩3. Suppose first that $A,B$ are positive. Choose $0<\epsilon<1/2$ so that $1\pm\epsilon$ lie in the neighbourhood of (S). Smooth masks $g_-,g_+$ can be chosen with
$$
 \mathbf1_{\{|y|_\infty>1+\epsilon\}}\le g_-^2
       \le\mathbf1_{\{|y|_\infty>1\}}\le g_+^2
       \le\mathbf1_{\{|y|_\infty>1-\epsilon\}} .
$$
For instance, convolve the exterior indicators at $1\pm\epsilon/2$ with a nonnegative smooth probability density supported in the open square of radius $\epsilon/4$ to obtain $g_\mp$. These masks vanish on a common positive square. Positivity of each summand in the local response and the scalar terms gives the two sandwiches. For the plateau use full mass from step 1 in (7). By step 2 and (S), the sharp normalised response has lower limit at least $\sum_i\alpha_i(B)\alpha_i(A)s_i(1+\epsilon)$ and upper limit at most the corresponding sum at $1-\epsilon$. First the mask is fixed, then $R$ grows, then the spectral enlargement and the window multiplier grow in the order of step 2, and only last does $\epsilon$ decrease. Continuity proves (9).

⟨1⟩4. Split any Hermitian local probe into its two positive spectral parts on its finite support and use bilinearity. Alternatively use the positive spanning collection as stated. A limit of nonnegative scalar terms is nonnegative. Independence means the map $A\mapsto(\alpha_i(A))_{i=1}^p$ has full range in $\mathbb R^p$, since otherwise a nonzero annihilating functional gives a linear dependence. Taking preimages of the standard basis displays a diagonal matrix with the $p$ positive entries $s_i(1)$. Equation (9) gives the opposite rank bound. QED by steps 1–4.

### Corollary 7. A single time slip suffices to describe the possible failure

Under the hypotheses of Theorem 6 except (X), suppose (S) holds at individual times for a given sequence $u_R$. Then (9) holds for every allowed clock window starting there. The scalar limit itself is insensitive to such a window, and the difference between the single-time coherent response and (9) can only arise from the distinct-energy terms of Proposition 4.

**Proof.**

⟨1⟩1. For a fixed $M$, $0\le v\le\ell_R$ and any sharp exterior, the site exterior norm of
$U_{u_R+v}P_{I_i}-e^{-ive_i}U_{u_R}P_{I_i}$
is at most $vM\delta\sqrt{N(I_i)}$ by the same spectral estimate as in Corollary 5. The difference of squared exterior norms is bounded by $2vM\delta N(I_i)$, so after normalisation it tends to zero uniformly in $v$ for each fixed $M$. This transfers (S) with its stated order of limits.

⟨1⟩2. Apply Theorem 6 to this window. For a single time the masked expansion in steps 1–3 of Proposition 4 has all errors except the distinct-energy terms tending to zero in the specified order. At a sharp square one can also control the change of mask directly without (X). For a finite probe pair, the absolute contribution of centres $x$ with $(1-\epsilon)R<|x|_\infty\le(1+\epsilon)R$ is bounded by $m_A m_B$ times the scalar site mass in the annulus enlarged by $l_A+l_B$ on each side. Indeed expand matrix units and use Cauchy–Schwarz as in Lemma 1. The sharp scalar site limit holds at the relevant bounding radii by (V) and (X) for the identity lift of $P_o$ (the off-diagonal compressions vanish). For this last argument at radii other than 1 one can sandwich the annulus directly between smooth masks with transitions inside $1\pm2\epsilon$ and $1\pm3\epsilon$, using step 2 of Theorem 6 and (S) at those radii. More explicitly, upper bound the mass by the mask at radius $1-2\epsilon$ minus that at $1+2\epsilon$, each transition of width $<\epsilon/2$, and use the scalar terms at $1-3\epsilon$ and $1+3\epsilon$ as upper and lower bounds. Its normalised upper limit is at most $\sum_i[s_i(1-3\epsilon)-s_i(1+3\epsilon)]$, tending to zero by continuity at 1. This justifies the sharp-cutoff assertion as well. QED.

## 5. Two unconditional facts about the window variance

These facts depend on the independent Gaussian law on the actual plane. The second uses a common shift of the four neighbours twice, first at distance one and then at distance two. The argument works with complex magnetic hopping. The use of a common Gaussian shift is related to [REPORT60, §§3,12A](../../REPORT60.md), a source of ideas only. The estimates here are derived independently.

### Lemma 8. Normalisation at every energy

Let $B\ge1$ and define
$$
      w_B=(1-1/\sqrt{2\pi})W
        \exp[-(B+64/\lambda)^2/(2\lambda^2)] .
$$
For every Borel $I\subset[-B,B]$,
$$
          w_B |I|\le N(I)\le W|I|.
 \tag{11}
$$
In particular, if (V) holds at an energy $e_i$, then $\alpha_i(A)$ must be the mean local spectral functional of the plan at $e_i$. This includes existence at that energy.

**Proof.**

⟨1⟩1. On a finite open square containing the root and its four neighbours, condition on the exterior of the root. With $K^{(o)}$ the root-deleted restriction and $c$ the vector of the four hopping entries from the root, $\|c\|^2=4$, one has
$$
 G_{oo}(E+i\eta)=
 \big(\theta_o-E-i\eta-\langle c,(K^{(o)}-E-i\eta)^{-1}c\rangle\big)^{-1},
 \qquad\theta_x=\lambda v_x .
$$
Conditionally in the single Gaussian $\theta_o$, the mean of $\pi^{-1}\Im G_{oo}$ is a Poisson average of its density $\rho_\lambda(t)=W\exp(-t^2/(2\lambda^2))$, bounded by $W$. Away from the finite spectrum of $K^{(o)}$, as $\eta\downarrow0$ this tends to $\rho_\lambda(E+\langle c,(K^{(o)}-E)^{-1}c\rangle)$. Integration against compact continuous tests and bounded convergence identify the conditional density almost everywhere, since the Poisson-smoothed site measure converges weakly to the site measure. All formulae here are in hopping units.

⟨1⟩2. Write the four neighbour energies as their common arithmetic mean $t$ plus their centred residuals. The mean is independent of the residuals and the other sites, with density at most $2W$ by Gaussian orthogonality. Eliminate the remaining sites at a real $E$ outside their finite spectrum. The quadratic form in step 1 becomes $\langle c,(tI-Z)^{-1}c\rangle$ with $Z$ Hermitian of size four and independent of $t$. The excluded real energies have zero Lebesgue measure for each exterior. The probability of $t$ lying within $\lambda/16$ of any eigenvalue of $Z$ is at most $4(2\lambda/16)2W=1/\sqrt{2\pi}$. Else the quadratic form has modulus at most $64/\lambda$. Averaging the density in step 1 therefore gives the lower bound in (11) in the finite square.

⟨1⟩3. Open squares increase to the infinite lattice in strong resolvent sense by A1. Passing the inequalities against nonnegative continuous tests compactly supported in $(-B,B)$ to the limit gives (11) in the open interval by regularity. Neither endpoint has mass by the upper bound of A1. This proves (11).

⟨1⟩4. With $Q=Q_i(t)$, (1), cyclicity and tracial Cauchy–Schwarz give
$$
 \left|\frac{\mathbb E\operatorname{Tr}(AQ)}{\tau(Q)}-\alpha_i(A)\right|
    \le \frac{\|Q(a-\alpha_i(A)1)Q\|_2}{\sqrt{\tau(Q)}}.
$$
Take $B>|e_i|+1$ and use (11) and (V). QED by steps 1–4.

### Theorem 9. Small compressed kinetic variance forces small return

Let $K_0=-A_\phi$ be the deterministic hopping. This is the lift of the local Hermitian matrix $A_0=(K_0P_o+P_oK_0)/2$ by covariance. Fix $B\ge1$, real $\beta$ and a Borel set $I\subset[-B,B]$ of positive Lebesgue measure. Define
$$
 \begin{aligned}
 \mathcal V_I(\beta)&=\|P_I(K_0-\beta)P_I\|_2^2,\qquad
 y=\mathcal V_I(\beta)/(W|I|),\\
 H_B&=3(5+\lambda+B)+12\lambda+768\sqrt8\,W,\\
 C_*&=1000(1+W),\qquad C_B=1+11H_B C_*^{8/9},\\
 \mathcal I(I)&=\mathbb E\sum_{E\in I}|P_{\{E\}}(o,o)|^2 .
 \end{aligned}
$$
Then, at every flux and every $\lambda>0$,
$$
 \frac{\mathcal I(I)}{W|I|}\le \min\{1,C_B\, y^{1/19}\},\qquad
 D_r(I)\ge N(I)-(2\lfloor r\rfloor+1)^2 \mathcal I(I)\quad(r\ge0).
 \tag{12}
$$
In particular (V) for the *single* probe $A_0$ implies $D_r([e-t,e+t])/N([e-t,e+t])\to1$ as $t\downarrow0$ for every fixed $r$. No spectral type at $e$ or in its neighbourhood is assumed. The estimate does not give a rate for $r\to\infty$ without a rate of variance decay.

**Proof.**

⟨1⟩1. For a normalised atomic eigenvector $f$ put $m_f=|f(o)|^2$ and $\kappa_f=\langle f,K_0 f\rangle$. Almost sure simplicity and measurability follow from **me-moments**, A3. We first have
$$
 \mathbb E\sum_{E_f\in I}m_f|\kappa_f-\beta|^2\le\mathcal V_I(\beta).
 \tag{13}
$$

⟨2⟩1. Put $D=P_I(K_0-\beta)P_I$. By Cauchy–Schwarz the summand is bounded by $m_f\|Df\|^2$. Transport the nonnegative quantity $\sum_{E_f\in I}|f(x)|^2 |(Df)(z)|^2$ from $x$ to $z$. Its mean outgoing sum at the root equals the mean incoming sum by translation covariance, Tonelli and cancellation of all magnetic phases. The incoming sum is $\mathbb E\sum_{E_f\in I}|(Df)(o)|^2\le\tau(DD^*)$ by Bessel. This proves (13).

⟨1⟩2. We will prove the following bound, uniform in $\beta$, for $0<m\le1$ and $\xi>0$.
$$
 \mathbb E\sum_{E_f\in I}m_f\mathbf1_{\{m_f\ge m,\ |\kappa_f-\beta|\le\xi\}}
 \le W|I|\,9 H_B C_*^{8/9}(\xi/m)^{1/9}.
 \tag{14}
$$
The main issue is conditioning at a real energy in the spectrum. We work with compatible solutions and never require a bounded real-energy inverse of the exterior.

⟨2⟩1. Partition the sites into $\{o\}$, the first two Manhattan shells $N,S$ of sizes four and eight, and the exterior $D_0$. With the order just given, write the operator in blocks
$$
 K=\begin{pmatrix}
 \theta_o & c^* & 0 & 0\\
 c & t I+F & T^* & 0\\
 0 & T & sI+G & L^*\\
 0 & 0 & L & H
 \end{pmatrix}.
$$
Here $t,s$ are the respective shell means of the energies $\theta_x=\lambda v_x$, and $F,G$ include the centred diagonal residuals and within-shell hopping. The variables $t,s$ are independent centred Gaussians of variances $\lambda^2/4,\lambda^2/8$, and independent of all residuals, the exterior and the root. We have $\|c\|^2=4$ and $\|T\|,\|L\|\le4$ by the hopping norm.

⟨2⟩2. Fix the variables off the root and a real $E$ which is not an eigenvalue of $H$, an exclusion of at most countably many energies for each exterior. Define the finite-dimensional subspace
$$
 \mathcal M=\{w\in\mathbb C^S:Lw\in\mathrm{Ran}(H-E)\}.
$$
For $w\in\mathcal M$ let $Dw$ here denote the unique vector in the domain of $H$ solving $(H-E)Dw=-Lw$. In this and the next three substeps the letter $D$ denotes this linear map only. It is bounded on its finite-dimensional domain. Write $P$ for the orthogonal projection onto $\mathcal M$. The matrix
$$
 Z_S=P(E-G-L^*D)|_{\mathcal M}
$$
is Hermitian on $\mathcal M$. Indeed $\langle Lw,Dw'\rangle=-\langle(H-E)Dw,Dw'\rangle$ is Hermitian in $w,w'$. Both $\mathcal M$ and $Z_S$ are independent of $t,s$.

⟨3⟩1. These objects are measurable in the energy and the variables outside the two means. To see it, form the finite positive matrices
$$
 B_n=L^*\mathbf1_{\{|H-E|\ge1/n\}}(H-E)^{-2}L
$$
using the bounded spectral multiplier zero in the excluded interval. Their forms increase and $\mathcal M=\{w:\sup_n\langle w,B_n w\rangle<\infty\}$ by the spectral theorem and injectivity of $H-E$. The limit $C=\lim_n(1+B_n)^{-1}$ exists as a decreasing sequence of finite matrices. Its range is precisely $\mathcal M$. Indeed for fixed $k$ and $n\ge k$,
$(1+B_n)^{-1} B_k(1+B_n)^{-1}\le1$,
so $\mathrm{Ran}(C)\subseteq\mathcal M$. If $w\in\ker C$ and $v\in\mathcal M$, then
$|\langle w,v\rangle|^2\le\langle w,(1+B_n)^{-1}w\rangle\langle v,(1+B_n)v\rangle\to0$.
This proves the reverse inclusion. Thus $P=\mathbf1_{(0,\infty)}(C)$ is measurable. The maps
$-\mathbf1_{\{|H-E|\ge1/n\}}(H-E)^{-1}LP$
converge on every vector to $DP$, proving measurability. The spectral multipliers are measurable by bounded Borel functional calculus and approximation, using the same open-restriction argument as A1 on the exterior. The point spectrum exclusion is measurable by singleton projections on all countably many site vectors, using shrinking intervals. These details also apply when $\mathcal M=\{0\}$.

⟨2⟩3. For an eigenvector at $E$ with nonzero root, scale its root to one and denote its shell coordinates by $u,w$. The exterior coordinate is $Dw$ and $w\in\mathcal M$. Compressing the $S$ equation to $\mathcal M$ gives
$$
 w=R_S u,\qquad R_S=-(sI_{\mathcal M}-Z_S)^{-1}PT
$$
except when $s$ is one of at most eight real numbers at fixed $E$ and residual variables. For the zero subspace use $R_S=0$ and distance to its spectrum $+\infty$. The equation on $N$ is now
$$
 (tI-Z)u=-c,\qquad Z=E-F-T^*R_S .
$$
The matrix $Z$ is Hermitian and independent of $t$. Except for its at most four eigenvalues $t$ the solution is uniquely prescribed. These exceptional sets have zero measure with respect to the product of Lebesgue energy and exterior Gaussian law by Fubini, first disposing of the exterior point spectrum, then $s$, then $t$. The ignored part of the $S$ equation need not be satisfied by every constructed vector. Only necessity for an actual eigenvector is used.

⟨2⟩4. The random number $H_0=\max(1,\lambda,\|Z\|)$, at almost every fixed $E\in[-B,B]$, satisfies
$$
            \mathbb P(H_0>h)\le H_B/h,\qquad h>0 .
 \tag{15}
$$
Indeed from step 3
$$
 \|Z\|\le B+4+\max_{x\in N}|\theta_x-t|
              +16/\mathrm{dist}(s,\mathrm{spec}\, Z_S).
$$
For $h\ge3(5+\lambda+B)$ the probability that the residual maximum exceeds $h/3$ is at most $12\lambda/h$ by the sum of four first moments, each at most $\lambda$ by its variance. The probability that the distance is smaller than $48/h$ is at most $16(48/h)\sqrt8 W$ by conditioning on the residuals and exterior, since $s$ has bounded density $\sqrt8 W$. For smaller $h$ the claim is trivial. This proves (15).

⟨2⟩5. For fixed $E$ and these same variables, including $s$ but excluding $t$ and the root, put
$$
 Q(t)=\det(tI-Z),\quad p(t)=-\operatorname{adj}(tI-Z)c,\quad
 q(t)=\big(Q(t),\,p(t),\,R_Sp(t),\,DR_Sp(t)\big).
$$
This is a Hilbert-space-valued polynomial of degree four. It coincides at every admissible eigenvalue with the root-normalised eigenvector multiplied by $Q(t)$. The highest coefficient is $\delta_o$, and the next coefficient has root coordinate $-\mathrm{tr}\,Z$ and first shell $-c$. Therefore the real polynomial
$$
          P_\beta(t)=\langle q(t),(K_0-\beta)q(t)\rangle
$$
has degree at most eight with top two coefficients, for $t^8,t^7$ respectively,
$$
                  -\beta,\qquad -8+2\beta\,\mathrm{tr}\,Z .
 \tag{16}
$$
Only the first shell enters the hopping term here. This computation uses the real parameter $t$ and the adjoint, with no transpose symmetry. At an atom counted in (14) necessarily
$$
              |P_\beta(t)|\le \xi\,|Q(t)|^2/m.
 \tag{17}
$$
In fact $\|q(t)\|^2=|Q(t)|^2/m_f$ there. Crucially, (17) only depends on the variables **off** the root.

⟨2⟩6. Bound its Gaussian probability. On the ring $nH_0\le|t|<(n+1)H_0$, $n=0,1,\ldots$, put $d=(n+1)H_0$. Then $|Q(t)|\le(2d)^4$. One coefficient of the rescaled polynomial $P_\beta(dx)$ has modulus at least $d^7/2$. This follows from the eighth coefficient if $|\beta|\ge1/(2d)$, and otherwise from the seventh using $|\mathrm{tr}\,Z|\le4d$ in (16).

⟨3⟩1. On any subset of $[-1,1]$ of length $l>0$ where a polynomial of degree at most eight has modulus at most $b$, every coefficient has modulus at most $9\cdot2^8(18/l)^8 b$. Greedily choose nine points separated by $l/18$, possible since eight removed intervals occupy at most $16l/18$. Each Lagrange numerator has coefficient sum in modulus at most $2^8$ and each denominator has modulus at least $(l/18)^8$. This proves the bound, including polynomials of lower degree.

⟨3⟩2. Apply this to (17) with $b=\xi(2d)^8/m$. The possible rescaled length is at most
$18(18\cdot 2^{16}d\xi/m)^{1/8}\le144(d\xi/m)^{1/8}$.
Return to $t$ and use its density bound $2W e^{-2n^2}$ on the ring since $H_0\ge\lambda$. Summing gives a probability bounded by
$$
      \min\{1,C_*H_0^{9/8}(\xi/m)^{1/8}\}.
$$
Indeed $\sum_{n\ge0}(n+1)^{9/8}e^{-2n^2}\le\sum_{n\ge0}(n+1)^2 4^{-n}<3$, and $288\cdot3<1000$. This sum uses independence of $t$ from $H_0$ and the polynomial coefficients.

⟨2⟩7. Integrate the last bound using (15). For $a'>0$ the expectation of $\min(1,a'H_0^{9/8})$ is at most
$\int_0^1 H_B(a'/v)^{8/9}\,dv=9H_B(a')^{8/9}$.
Take $a'=C_*(\xi/m)^{1/8}$. For almost every $E\in I$ the exterior probability of the necessary event (17) is thus at most $9H_B C_*^{8/9}(\xi/m)^{1/9}$. The exceptional exterior-energy sets in step 3 together have product measure zero. Conditional averaging of the root spectral measure, bounded by $W\,dE$ in A1, discards them and upper bounds the weighted atom sum by the integral of the necessary event. All functions used in that event are jointly measurable by step 2. Tonelli proves (14).

⟨1⟩3. Split $\mathcal I(I)=\mathbb E\sum_{E_f\in I} m_f^2$ according to $|\kappa_f-\beta|>\xi$ or its complement. The first cost is at most $\mathcal V_I(\beta)/\xi^2$ by (13) and $m_f\le1$. In the second use $m_f^2=\int_0^1 m_f\mathbf1_{\{m_f\ge m\}}\,dm$. Integrating (14), and using $9\int_0^1 m^{-1/9}dm=81/8<11$, gives
$$
 \mathcal I(I)/(W|I|)\le y/\xi^2+11H_B C_*^{8/9}\xi^{1/9}.
$$
For $y>0$ put $\xi=y^{9/19}$, and for $y=0$ let $\xi\downarrow0$. This proves the power in (12). The trivial bound follows from $m_f\le1$ and (11).

⟨1⟩4. For each landing $x$, positivity of the singleton projections gives $|P_{\{E\}}(x,o)|^2\le P_{\{E\}}(x,x)P_{\{E\}}(o,o)$. Cauchy–Schwarz in the sum and expectation and then translation invariance bound the result by $\mathcal I(I)$. Sum over $B_r$ in the definition of $D_r$. For centred intervals shrink $t$, applying (11), (12) and (V). QED by steps 1–4.
