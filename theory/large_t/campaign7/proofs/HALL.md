# The central split and the surviving energies at one third

Campaign 7 working proof, unrefereed. This file concerns the plane at flux
$2\pi/3$ and iid Gaussian diagonal of standard deviation $1/5$.

## Executive summary by status

* **Derived here, unrefereed.** Theorems 4 and 7 show that exponential mean decay of the **single** Fermi projection at $E$ is equivalent to local exponential dynamical localisation about $E$ for this Hamiltonian. For $|E|\le4$, a squared column tail of mean at most $5\cdot10^{-11}m^{-124}$ at just one integer $m\ge10^{16}$ gives $p_{m^5}(E)<10^{-8}$. Every exceptional energy forces the probability and mean lower bounds (23) at all those radii. The proof shifts the Gaussian field in a square, propagates the positive absolute Hamiltonians there and excludes ten disjoint small resonances.
* **Derived here, unrefereed.** Theorem 3 enlarges the inner regular strips to half-width $.017$ and lowers the exterior threshold to $1+\sqrt3+.600$, with explicit exponential bounds. Theorem 8 gives net changes $+1,-2,+1$ in the remaining open windows. Theorem 9 bounds component loss in the nested finite tests and gives an annular escape bound (27) with a sixth-power error. The numerical ingredients inherited from A4 have its original computer-assisted scope.
* **Refuted with scope.** By Theorem 1 neither proposed central pass can hold at $4\le n\le23$. This is an exact transfer calculation at zero energy. It does not exclude larger sizes.
* **Conditional.** By Theorem 6 a central pass at $10^{-8}$ gives the regular closed interval of radius $1/(125n)$ and explicit rates. Corollary 10 assumes a central pass and four shrinking interval covers. It derives the exact count and signs. Under a power bound on those widths it also gives a quantitative localisation length and scalar tightness (29).
* **Open.** I have neither proved nor disproved four isolated changes for the benchmark. A single double change at zero, extra inactive or cancelling points and extended exceptional components all remain possible. No four-interval rate, even with no prescribed power, is established. The $1/3$ challenge remains open.

## Conventions

Write $K=K_0+q$ with $K_0=-A_\phi$ in the dictionary Landau gauge,
$q_x=\lambda v_x$, $\lambda=1/5$, $v_x$ independent standard normal.
Write $M=1/\sqrt{2\pi}$, $W=M/\lambda<2$, $B_r=\{|x|_\infty\le r\}$,
$G(z)=(K-z)^{-1}$ and $\mathsf P_I=\mathbf1_I(K)$.
All operators act on the plane unless a finite constraint or compression is specified.
Use natural logarithms except where a base is indicated. The real diagonal is self-adjoint on its maximal multiplication domain, with finitely supported core by truncation. Hopping has row and column sums of moduli four, hence is bounded self-adjoint and preserves that core property under addition. Open restrictions converge in strong resolvent sense by A1 (me-spectral), giving measurable spectral kernels by bounded continuous approximation and monotone classes. A1 (me-spectral) gives the cyclic trace $\mathcal T$ per site, magnetic covariance, $\mathbb E\mu_y(I)\le W|I|$ and the escape
$$
 D_R(I)=\mathcal T(\mathsf P_I)-\sum_{x\in B_R}\mathbb E\sum_{e\in I}|\mathsf P_{\{e\}}(x,o)|^2.
$$
This is additive and counts continuous mass in full. Atoms are almost surely simple by A3 (me-moments). The plane precedes all time limits, with $u=Jt$ and fixed integer $R\ge0$ for the plateau, then $R$ may increase. No equality of opposite directed propagators in a sample is assumed.

## 1. A direct zero-energy obstruction to small test sizes

For $n\ge4$ an integer define
$$
 X_n(E)=\max\{\|\chi_{B_n}f\|:\ f\in\ell^2(B_{4n}),\
 \|f\|=1,\ (K-E)f=0\text{ on } B_{4n-1}\},\qquad
 p_n(E)=\Pr\{X_n(E)>1/(1024n)\}.
$$
The constraint matrix has more columns than rows. The kernel projection is the limit of $(1+jC^*C)^{-1}$ as $j\to\infty$ for that matrix $C$, so its restricted operator norm is Borel and the maximum is attained. Only the diagonal on $B_{4n-1}$ enters.

**Theorem 1 (derived here, unrefereed).** Put $c_j=(j+1)(1+\mathbf1_{j\equiv2\bmod3})$ for $j\ge0$ and
$$
 m_j=c_j+\tfrac1{25}\sum_{a=0}^{j-1} c_{j-a-1}m_a,\qquad
 L_n=\sum_{j=0}^{4n}m_j+\sum_{j=0}^{4n-2}m_j .
$$
For every integer $n\ge4$,
$$
 p_n(0)\ \ge\ 1-\frac{L_n}{(4n-2)(1024n)^2}.
 \tag{1}
$$
In particular $p_n(0)>0.91$ through $n=20$ and $p_n(0)>0.16$ through $n=23$. The proposed $10^{-8}$ pass and even the $10^{-7}$ pass fail throughout these sizes. This uses all bands and no prior localisation input.

⟨1⟩1. On vertical lines of first coordinate $j$ write the unknown as a sequence $y_j$ on the vertical line. Prescribe $y_{-1}=0,\ y_0=\delta_0$. Continue in both directions by
$$
 y_{j+1}+y_{j-1}=(a_j+q_j)y_j,
 \qquad a_j(\theta)=-2\cos(\theta-j\phi)
$$
where $a_j$ is in vertical Fourier representation with negative exponent and $q_j$ multiplies by the site energies in position representation. These equations are exactly $Ky=0$ by the two oriented vertical phases and the real horizontal hops. Each slice has finite support. The positive branch starts at $0$ and the negative branch starts at $-2$ with $y_{-2}=-\delta_0$. At distance $k$ from the start in either branch the support is in $[-k,k]$, and for $k\ge1$ each endpoint has modulus one. Indeed only the one outward vertical hop from its predecessor can reach it. Restricting to $B_{4n}$ therefore gives a trial before normalisation, with squared core norm at least $(1+2n)+(1+2(n-2))=4n-2$.

⟨1⟩2. The clean evolution of a single impulse at any slice, with previous slice zero and in either direction, has squared norm $c_k$ after $k$ steps. Here and below a unit impulse is at one vertical site.

⟨2⟩1. Let $a,b,c$ denote the three successive Fourier multipliers starting at that slice. Their sum vanishes and $D=abc-a-b-c=-2\cos(3\theta)$. The one-step matrix for $a$ is $\left(\begin{smallmatrix}a&-1\\1&0\end{smallmatrix}\right)$. The three-step product has trace $D$ and determinant one, including for cyclic rotations. Its characteristic identity gives the recurrence $P_{k+6}=DP_{k+3}-P_k$ for the clean multiplier of the evolved impulse. The first six values by multiplication are
$$
 1,\ a,\ ab-1,\ D+b,\ aD+1,\ (ab-1)D.
$$
Thus with $U_{-1}=0,\ U_j=(-1)^j\sum_{b'=0}^j e^{3i(j-2b')\theta}$ for $j\ge0$, satisfying $U_{j+1}=DU_j-U_{j-1}$,
$$
 P_{3j}=U_j+bU_{j-1},\quad
 P_{3j+1}=aU_j+U_{j-1},\quad
 P_{3j+2}=(ab-1)U_j .
$$

⟨2⟩2. Within each $U_j$ the harmonics are six apart. Multiplication by $a$ or $b$ shifts by $\pm1$ with unimodular coefficients, so the two summands in either of the first two formulas have disjoint frequencies modulo three. In the last formula $ab-1$ has constant coefficient $2\cos\phi-1=-2$ and coefficients of modulus one at $\pm2$. These three translates are disjoint. Parseval gives $3j+1,3j+2,6j+6$ respectively, with no change for a vertical translate.

⟨1⟩3. In either branch the expected squared norm of the slice at distance $j$ equals $m_j$. Indeed, expand the random evolution as the clean one plus the sum of clean responses to the impulses $q_a y_a$ inserted one step after each earlier slice, now indexing slices by their branch distance. This identity follows by linear superposition in the clean recurrence. The initial sign does not matter. All terms have finite second moments as finite polynomials. Conditional on the past, $y_a$ is fixed and the fresh diagonal is independent and centred. Cross terms vanish on conditioning on the past of the later insertion. Within an insertion distinct sites are uncorrelated, giving conditional expected squared norm $c_{j-a-1}\|y_a\|^2/25$ by ⟨1⟩2. This proves the claimed recursion. No such cancellation is assumed for an optimally chosen boundary vector.

⟨1⟩4. The restricted trial's expected squared norm is $L_n$. Failure of the strict event in $p_n(0)$ requires squared norm at least $(4n-2)(1024n)^2$ by ⟨1⟩1. Apply Markov. For the finite rational checks the following exact loop suffices, also in [verify.py](../checks/HALL/verify.py). Set $a_j'=25^j c_j+\sum_{k<j}25^{j-1-k}c_{j-1-k}a_k'$ successively for $j=0,\ldots,92$. In $100L_n$ use $m_j=a_j'/25^j$ and compare with $(4n-2)(1024n)^2$ times $9$ for $4\le n\le20$ and $84$ for $21\le n\le23$ by clearing $25^{4n}$. Each comparison is strict in the indicated direction.

⟨1⟩5. **QED** by ⟨1⟩1–4. This particular estimate becomes vacuous eventually. Indeed $c_j\ge1$ gives $m_j\ge(26/25)^j$ by induction. Growth of a trial's *mean* norm supplies no upper bound on the best normalised core fraction.

## 2. Wider regions of exponential dynamical localisation

Use the constants
$$
 L=1+\sqrt3,\qquad g=L/2,\qquad \Delta=(3-\sqrt3)/2,\qquad
 b_c=.575,\qquad a_c=.149,\qquad s=2/3.
$$
Only in this section allow the coupling to vary through $0\le\lambda'\le1/5$ to compare the markers. In formulas involving this path use $q_x=\lambda'v_x$ and the corresponding $K,G$. The conclusions about random spectral type below are at $1/5$.

**Lemma 2 (clipping with a variable share of the positive form).** For any $0<\theta\le1$ there is a bounded real diagonal $V_c$ with $|V_c(x)|\le|q_x|$ and
$$
 \|V_cf\|^2\le b_c^2\|f\|^2+
 \theta a_c\sum_{\{x,y\}}|f_x+f_y|^2,\qquad
 \mathbb E |(q_x-V_c(x))G_{xy}(z)|^s
 \le .00386(.02614)^\theta\,\mathbb E|G_{xy}(z)|^s.                 \tag{2}
$$
Here bonds are unordered pairs at displacements $\pm3e_1,\pm3e_2$, $f\in\ell^2$, $z\notin\mathbb R$, $x,y$ arbitrary. Moreover $|V_c(x)|^2\le\min(.927,.04v_x^2)$ and $V_c(x)$ uses only $x+3\mathbb Z^2$. The numerical inputs for (2) are the overflow and four-direction inequalities of A4 (me-certificate), [REPORT58 §3A steps 2–4 and (3.4)](../../REPORT58.md), within the verification limits of REVIEW58 §0. In particular the single-site enclosures in the old integer programs are used as recorded, with no claim of an independent second implementation. The new scalar comparisons in §§1–2 are checked in [verify.py](../checks/HALL/verify.py).

⟨1⟩1. Call a site high if $|v_x|>23/8$ and low otherwise. Let $u_x=(b_c^2-.04v_x^2)_+$, $m_x$ the number of high neighbours in the bond graph, $L_j(u)=a_c u/(ja_c+u)$ for $j\ge1$. At a low site with $m_x\ge1$ put
$$
 U_x=u_x+\sum_{y\sim x:\ y\ {\rm low},\,m_y=0} L_4(u_y).
$$
At each site $z'$ compute $R_{z'}'=\sum_{x\sim z':\ x\ {\rm low}}L_{m_x}(U_x)$ as if $z'$ were high. It is independent of $v_{z'}$. Truncate $q_{z'}$ in magnitude at $\sqrt{b_c^2+\theta R_{z'}'}$ preserving its sign. Low sites are unchanged. Since $L_j\le a_c$, $b_c^2+4a_c<.927$.

⟨1⟩2. The form bound follows from completing squares. Indeed
$$
 a_c|f_y+f_x|^2+(u/j)|f_y|^2\ge L_j(u)|f_x|^2.
$$
From a low $y$ with no high neighbour use at most four shares of $u_y$ to supply the $L_4$ terms above. Then from each low site with $m_x\ge1$ give equal shares of its $U_x$ to the high neighbours. No bond or budget is used twice. This bounds $\sum_{\rm high}R_{z'}'|f_{z'}|^2$ by $a_c$ times the bond sum plus the total low-site budget $\sum_{\rm low}u_x|f_x|^2$. Multiply by $\theta$. The unused low-site budget is nonnegative. This proves the form bound, initially on finite supports and by boundedness on all vectors.

⟨1⟩3. At positive coupling condition off the site $x$. Single-site Schur inversion makes $|G_{xy}|^s$ a constant times $|v_x-z'|^{-s}$ for a fixed complex pole. This is valid on the plane by bounded coupling to the self-adjoint deletion, which has the same multiplication domain there. The A4 overflow inequality (3.4) bounds the conditional moment ratio for $|q_x-V_c(x)|^s$ by
$$
 M\,2.49\,(\lambda'^2/(23/8))^{1/3}\exp[-(b_c^2+\theta R_x')/(2\lambda'^2)]
 \le .00386\,e^{-\theta R_x'/.08}.
$$
Indeed $e^{-(23/8)^2/2}<.0161$ by summing the positive exponential through degree 16, and $.4\cdot2.49\cdot .0161(8/575)^{1/3}<.00386$ by cubing. Zero tilt mass or zero coupling needs no ratio.

⟨1⟩4. With the probability tilt $|G_{xy}|^s/\mathbb E|G_{xy}|^s$ the other one-site densities are proportional to $e^{-v^2/2}|c_1v+c_2|^s/|v-z'|^s$ by rank-one inversion. The A4 four-direction bound is precisely $\mathbb E_{\rm tilt} e^{-R_x'/.08}<.02614$ for the budgets in ⟨1⟩1. Its applicability uses the conditional tails in A4 and monotonicity of $e^{-R_x'/.08}$ in every other modulus. Indeed increasing a modulus decreases that budget or removes a low site and only increases relevant counts. Thus the independent upper discretisation of REPORT58 bounds the tilted expectation by successive conditioning, without requiring the tilted sites to be independent. Apply concavity of $r^\theta$ to this expectation. Combining with ⟨1⟩3 gives (2). **QED** by ⟨1⟩1–4.

**Theorem 3 (derived here, unrefereed).** Put $b_*=L+.600$ and $\epsilon_*=.017$. Uniformly for $\lambda'\in[0,1/5]$, either sign of nonzero height and every launch $y$,
$$
 \sum_x e^{w|x-y|_1}\mathbb E |G_{xy}(E+i\eta)|^{2/3}\le B_*,
 \quad
 \begin{array}{c|cc}
 \text{energy}& w & B_*\\ \hline
 ||E|-g|\le\epsilon_* & .0002 & 320000\\
 |E|\ge b_* & .001 & 20000 .
 \end{array}                                                       \tag{3}
$$
At the benchmark on every bounded Borel subset $I$ of a row,
$\mathsf P_I=\mathsf P_I\mathsf P_{\rm pp}$ almost surely and
$$
 \mathbb E\sup_{u\in\mathbb R}
 |(e^{-iuK}\mathsf P_I)_{xy}|\le\mathbb E|\omega_{xy}|(I)
 \le 2M5^{1/3}|I|B_*e^{-w|x-y|_1}.
 \tag{4}
$$
In particular this increases the half-width $.003$ of the closed inner strips in A4 and lowers the exterior threshold $L+1$ of A10 (mk-third). Even the smaller clean distances allowed by A2 (me-gap) cannot reach $.600$ at coupling $.2$, since $\lambda_g(.600)<.2$. The proof uses A3 (me-moments), the clean data and tilted inequalities in A4, and Lemma 2.

⟨1⟩1. Here are the clean identities. Put $p(t')=(t')^3-6t'$. In the horizontal three-site cell with Fourier variables $k,l$, the fibre of $K_0$ has diagonal $-2\cos(l-2\pi r/3)$ for $r=0,1,2$ and off-diagonal entries $-1$ with wrap $-e^{-ik}$ in row zero and its adjoint in column zero. The characteristic determinant is $p(t')+2\cos k+2\cos(3l)$ by expansion. Hence $p(K_0)$ is minus the sum of ordinary translations by the four bond steps of Lemma 2, by the matrix characteristic identity. By A4 the spectrum lies in $[-L,L]$ and avoids $(-g-\Delta,-g+\Delta)$. In particular
$$
 \|(K_0+g)f\|^2\ge\Delta^2\|f\|^2+.182\sum_{\{x,y\}}|f_x+f_y|^2,\qquad
 L-K_0\ge .059(4-p(K_0)).
 \tag{5}
$$
Indeed $4-p(t')=(L-t')((t'+g)^2-\Delta^2)$, the middle factor $(t'+g)^2-\Delta^2=(t'+2)(t'+\sqrt3-1)$ lies between zero and $4.733\cdot3.466$ on the spectrum, $2L\cdot .182<1$, and the bond sum is the form of $4-p(K_0)$. Here the three-step translations have unit phase because $3\phi=2\pi$.

⟨1⟩2. Write $G_c=(K_0+V_c-z)^{-1}$ and $D_x=q_x-V_c(x)$. For each row we will bound
$$
 \mathbb E\left[F'\sum_j e^{w|j-x|_1}|G_c(j,x)|^s\right]
 \le C_c\,\mathbb E F',\quad F'=1\ \text{or}\ |D_xG_{xy}|^s .
 \tag{6}
$$
Then the full sum is at most $C_c/(1-C_c b')$ if $C_c b'<1$, with $b'=.00386(.02614)^\theta$.

⟨2⟩1. Indeed $G=G_c-G_c D G$ on each column, since the column belongs to the multiplication domain. Use the triangle inequality at power $s$ and truncate the weight exponent's distance at $N$. The truncated distance obeys $\min(|j-y|_1,N)\le |j-x|_1+\min(|x-y|_1,N)$. Apply Tonelli, (6) and (2) in this order. The truncated full sum is finite at fixed height. For example conjugate by $e^{k\min(|j-y|_1,n)}$ for $4(e^k-1)<|\eta|/2$. This preserves the multiplication domain and changes hopping by at most $4(e^k-1)$ in norm, hence by a Neumann series gives column entries bounded by $(2/|\eta|)e^{-k|j-y|_1}$ on sending $n$ to infinity. Absorb at each $N$ and remove the truncation by monotone convergence.

⟨2⟩2. To prove (6) conjugate by $e^{kr(j)}$ where $r$ folds $|j-x|_1$ into the triangular wave between zero and an integer height $n$, with slopes $\pm1$ and period $2n$. Thus $r(x)=0$. Every nearest-neighbour difference is $\pm1$. The change $T_k$ in hopping is $(\cosh k-1)K_0+\sinh k\,B_r$ with $B_r(j,l)=(r(j)-r(l))K_0(j,l)$ skew-adjoint and of norm $L$ by conjugation by $i^r$ and division by $i$. Thus $\|T_k\|\le L(e^k-1)$ and its self-adjoint part costs at most $L(\cosh k-1)$. If the weighted column norm has mean at most $N_c$ in the law tilted by $F'$, then
$$
 C_c=N_c^s(1+2/(k-w/s))^{2-s}\quad(k>w/s)
 \tag{7}
$$
suffices. Apply Fatou as the folds recede, then Hölder with exponents $2/s$ and $2/(2-s)$ and concavity. Here $2s/(2-s)=1$ and $\sum_{j\in\mathbb Z}e^{-a|j|}\le1+2/a$ for $a>0$. A zero tilt mass is trivial.

⟨1⟩3. For $E\ge L+.600$ use $\theta=.45$, $k=.094$. From $v\le b_c+(v^2-b_c^2)/(2b_c)$ for real $v$, (2) and (5) give
$$
 K_0+V_c\le K_0+b_c+\frac{.45a_c}{2b_c}(4-p(K_0))\le L+b_c.
$$
Here $.45a_c/(2b_c)<.059$. This one-sided form comparison permits use of just the self-adjoint part of $T_k$. The real part of $z-K_0-V_c-T_k$ is at least $.025-L(\cosh k-1)>.0125$ times the identity, using $\cosh k-1\le k^2/(2(1-k^2))$. Cauchy–Schwarz bounds the inverse norm by $80$ (existence also follows by bounded similarity at each fold). Thus $C_c\le1200$ by (7), since $80^2(1+2/.0925)^4<1200^3$. Also $(.02614)^9<(.2)^{20}$, giving $C_cb'<.927$ and the asserted $B_*$.

⟨1⟩4. For $|E+g|\le.017$ use $\theta=1,\ k=.010$. By (5) and $.182(b_c/\Delta)^2>a_c$,
$\|V_cf\|\le (b_c/\Delta)\|(K_0+g)f\|$.
Consequently the folded inverse norm is bounded by $1/g_c$ where
$$
 g_c=\Delta-b_c-.017-L(e^k-1)>.01448 .
$$
Indeed multiply the perturbation $V_c-(E+g)+T_k$ on the right by $(K_0+g-i\eta)^{-1}$ and apply the spectral theorem and a Neumann series. Use $\Delta>.63397$, $L<2.733$ and $e^k-1\le k+k^2/(2(1-k))$.

⟨2⟩1. We need the clean vector $f=(K_0+g)^{-1}\delta_x$. It has $\|f\|<.76$ and $\|\chi_{x+3\mathbb Z^2}f\|<.05$. For details put $P=p(-g)>5.647$ and let $I_j$ be the Haar integral of $(P+2\cos k'+2\cos(3l))^{-j}$ for $j=1,2$ on the $2\pi$ torus. By magnetic translation invariance the diagonal of the inverse square equals a third of the integrated fibre trace. Twice differentiating the logarithm of the determinant with a minus sign gives
$$
 \|f\|^2=(6g I_1+(3g^2-6)^2 I_2)/3.
$$
The polynomial inverse $(K_0^2-gK_0+g^2-6)(p(K_0)-P)^{-1}$ compresses to $(g^2-2)(p(K_0)-P)^{-1}$ on this sublattice by the one- and two-step displacements. The squared restricted norm is therefore $(g^2-2)^2 I_2$. For explicit upper sums use $p_0=5.647$, $r_0=16/p_0^2$,
$$
 I_j\le p_0^{-j}\left[
 \sum_{i=0}^{20}\binom{2i+j-1}{j-1}\binom{2i}i^2p_0^{-2i}
 +r_0^{21}\left(\frac{1+42(j-1)}{1-r_0}
 +\frac{2(j-1)r_0}{(1-r_0)^2}\right)\right].
$$
The even moments are the displayed central binomial squares by taking the constant term in the four plane waves (sum $\binom{2i}i\sum_{b'=0}^i\binom i{b'}^2$), the odd ones vanish by a sign shift and $16^i$ bounds the tail moments. The upper sums give $(6\cdot1.367 I_1+.403^2 I_2)/3<.76^2$ and $I_2<.27^2$, with $|g^2-2|<.14$.

⟨2⟩2. In either tilted law in (6) the mean square of $\|V_cf\|$ is at most $.268^2$. Indeed outside $x+3\mathbb Z^2$ the factor $|D_x|^s$ is independent of the varying coordinate, and the remaining single-site tilt is the A4 affine ratio of Lemma 2. Thus $\mathbb E_{\rm tilt} V_c(j)^2\le.04\,\mathbb E_{\rm tilt}\min(v_j^2,24)\le.12$ there. On the sublattice use $.927$. Combine $.12\cdot .76^2+.927\cdot .05^2<.268^2$. The unweighted Gaussian law satisfies the same bounds.

⟨2⟩3. For $|\eta|\le.04$ apply the folded inverse once to the residual of the clean column $f$ at the real cut (its entries may be complex). The mean norm of $(V_c-(E+g)-i\eta)f$ is bounded by $\sqrt{(.268+.017\cdot.76)^2+(.04\cdot.76)^2}<.283$ since the diagonal before the imaginary shift is real. Hence one may take
$$
 N_c=.76+\frac{.283+.76 L(e^k-1)}{g_c}<21.8.
$$
It follows that $C_c\le9600$ by $21.8^2(1+2/.0097)^4<9600^3$. Now $b'<.000101$ and $9600/(1-9600\cdot.000101)<320000$.

⟨2⟩4. For $|\eta|\ge.04$ conjugate the full operator at $k=.0075$. Since $L(e^k-1)<.021$, its folded inverse norm is at most $1/.019$. The same Hölder inequality gives $(1/.019)^s(1+2/.0072)^{2-s}<320000$ directly, without clipping.

⟨1⟩5. The checkerboard $\Gamma\delta_x=(-1)^{x_1+x_2}\delta_x$ gives $K(-v)=-\Gamma K(v)\Gamma$ on the unchanged domain. The law is symmetric, so the two opposite energy ranges follow with reversed height. This proves (3). Apply A3 for the bounded Borel spectral statement. The time supremum is measurable by continuity and restriction to rational times. **QED** by ⟨1⟩1–5.

## 3. A real-space test at a single Fermi cut

The issue here is whether the *projection*, as opposed to its integer, can conceal an exceptional energy. The argument below uses bounded-range hopping twice, on the two shifted Hamiltonians and on the final small resonant squares. It uses no fractional-moment estimate at the energy being tested.

Write $P(E)=\mathsf P_{(-\infty,E]}$ and
$$
 \mathcal B_m(E)=\mathbb E\sum_{|x|_\infty>m}|P(E)_{xo}|^2 .
$$

**Theorem 4 (derived here, unrefereed).** At the stated Gaussian benchmark, for every deterministic $|E|\le4$ and integer $m\ge10^{16}$,
$$
 \mathcal B_m(E)\le 5\cdot10^{-11}m^{-124}
 \quad\Longrightarrow\quad
 p_{m^5}(E)<10^{-8}.
 \tag{8}
$$
More precisely, if $Y_m(E)=\sum_{|x|_\infty>m}|P(E)_{xo}|^2$, then
$$
 p_{m^5}(E)\le162m^{10}\Pr\{Y_m(E)>m^{-114}\}+10^{-12}.
 \tag{8a}
$$
In particular this is a test of the central probability using just the fixed cut $P(0)$. It does not assume a neighbourhood of localised cuts. The high power is a sufficient bound. The only recorded input needed here is covariance in A1 (me-spectral).

⟨1⟩1. Fix $n=m^5$, $\delta=m^{-6}$, $Q=\chi_{B_{4n}}$, $D=K-E$. For signs $\sigma'\in\{+1,-1\}$ put
$$
 D_{\sigma'}=D-\sigma'\delta Q,\quad
 P_{\sigma'}=\mathbf1_{(-\infty,0]}(D_{\sigma'}),\quad
 A_{\sigma'}=|D_{\sigma'}|=(1-2P_{\sigma'})D_{\sigma'} .
$$
Both $D_{\sigma'}$ and $A_{\sigma'}$ have the original multiplication domain. The two sign projections preserve that domain, since they commute with the corresponding spectral generator and the shifts are bounded. The $A_{\sigma'}$ are positive. Write $+$ and $-$ for the two subscripts. Use $\chi_U$ for projection onto a set.

⟨2⟩1. Except with probability at most $162m^{10}\Pr\{Y_m(E)>m^{-114}\}+100/m$ the following hold simultaneously.
$$
 \max_{x\in B_{4n}} |q_x|\le m^{1/4}/2,\qquad
 \|\chi_{(x+B_m)^c} P_{\pm}\delta_x\|\le m^{-57}
 \quad(x\in B_{4n}).                                                \tag{9}
$$
Indeed for the unshifted cut the column event fails somewhere with probability at most $81m^{10}\Pr\{Y_m(E)>m^{-114}\}$ by covariance and the union bound. Shifting the Gaussian field only on $B_{4n}$ costs at most $45/m$ in absolute probability for each sign. The shift in standard deviation units has length $\delta\sqrt{|B_{4n}|}/\lambda\le45/m$. Project onto its direction, condition on the independent orthogonal part and on the exterior, and integrate the difference of the two one-dimensional Gaussian densities on the half-line where it is positive. Its integral is at most the length of the shift times $M<1$. The diagonal event costs at most $162m^{10}\exp(-25\sqrt m/8)<1/m$ by the Gaussian exponential moment bound. The cutoff $Q$ is deterministic. We do not condition the remaining estimates on independence under (9).

⟨2⟩2. We give deterministic estimates on (9). Let $\Lambda=B_{3n}$, $U=B_{2n}$, $V'=B_{\lfloor5n/2\rfloor}$ and $a_\pm=\chi_\Lambda A_\pm\chi_\Lambda$ acting on $\ell^2(\Lambda)$. These positive matrices have norm at most $m^{1/4}$, since $\|A_\pm\chi_\Lambda\|=\|D_\pm\chi_\Lambda\|\le m^{1/4}/2+4+4+\delta\le m^{1/4}$. For each $x\in\Lambda$ the norm of the column of $A_\pm$ beyond $x+B_{2m}$ is at most $2m^{1/4}m^{-57}$. Indeed $D_\pm\delta_x$ is supported on $x+B_1$ with sum of absolute entries at most $m^{1/4}$ and the left factor $1-2P_\pm$ satisfies (9). Consequently deleting all entries of $a_\pm$ beyond range $2m$ costs at most $m^{-51}$ in norm, by the Hilbert–Schmidt bound $2m^{1/4}m^{-57}\sqrt{|\Lambda|}$. Also
$$
 \|\chi_{V'} A_\pm\chi_{\Lambda^c}\|\le m^{-51},
 \quad \|\chi_{V'}P_\pm\chi_{B_{4n-1}^c}\|\le m^{-51}.              \tag{10}
$$
These are the bounds on the adjoint columns, using the indicated separations. Products of this type with an unbounded operator denote the bounded extensions obtained by adjunction from finite columns.

⟨1⟩2. Positive heat operators on the compression barely propagate from $U$ to $\Lambda\setminus V'$ up to parameter $m^{25/4}$. For either $a=a_\pm$, uniformly for $0\le v\le m^{25/4}$,
$$
 \|\chi_U e^{-va}\chi_{\Lambda\setminus V'}\|
 +\|\chi_U a e^{-va}\chi_{\Lambda\setminus V'}\|\le m^{-44}.         \tag{11}
$$

⟨2⟩1. Let $a'$ be the range-$2m$ truncation of $a$ plus $m^{-51}$ times the identity. Then $0\le a'\le2m^{1/4}$, $\|a'-a\|\le2m^{-51}$. The integral of the derivative of $e^{-(v-b')a}e^{-b'a'}$ over $0\le b'\le v$ bounds the heat difference by $2v m^{-51}$. With a generator on the left the error is at most $2m^{-51}(1+m^{1/4}v)$ by adding and subtracting $ae^{-va'}$.

⟨2⟩2. For $0\le x\le2m^{1/4}$ write $1-x/m^{1/4}=\cos\alpha'$. Then $e^{-vx}$ is the expectation of $\cos(S\alpha')$, where $S$ is the sum of an independent Poisson number of mean $vm^{1/4}$ of independent symmetric unit signs. This follows by conditioning on the number and summing the exponential series. Restricting to $|S|\le m^{7/2}$ gives a polynomial in $x$ of degree at most $m^{7/2}$ by the cosine recurrence. The omitted probability is at most
$$
 2\exp[-m^{7/2}b'+vm^{1/4}(\cosh b'-1)]\le2e^{-\sqrt m/4}<m^{-51},
 \qquad b'=1/(2m^3),
$$
by the exponential moment and $\cosh b'-1\le (b')^2$. The polynomial in $a'$ and its product with $a'$ have range at most $2m(m^{7/2}+1)<n/2$. They vanish between the indicated sets. The approximation errors in norm are at most $m^{-51}$ and $2m^{1/4}m^{-51}$ by the spectral theorem. Together with ⟨2⟩1 this proves (11). The positivity is essential for the square-root dependence of the propagation distance on the heat parameter.

⟨1⟩3. Put $C=P_+-P_-$. For every unit trial $f$ for $X_n(E)$, extended by zero,
$$
 \|\chi_U(f-Cf)\|\le m^{-36}.                                      \tag{12}
$$
Indeed $b'=Df$ vanishes on $B_{4n-1}$, with $\|b'\|\le m^{1/4}$. Put $R_+=1-P_+$ and $R_-=P_-$. Since $Qf=f$,
$$
 (A_++\delta)R_+f=R_+b',\qquad (A_-+\delta)R_-f=-R_-b'.
$$
Compress each equation to $\Lambda$. The right side after moving the exterior term to the right has norm at most $2m^{1/4}$ and restriction to $V'$ of norm at most $2m^{1/4}m^{-51}$ by (10). For $a=a_+$ or $a_-$ use $(a+\delta)^{-1}=\int_0^\infty e^{-v\delta}e^{-va}\,dv$. Up to $m^{25/4}$ use (11) on the far part and the contraction bound on the near part. The rest costs at most $2m^{1/4}\delta^{-1}e^{-m^{1/4}}$. Summing the two resulting bounds gives (12), since $R_++R_-=1-C$.

⟨1⟩4. An independent consequence of the same localisation is
$$
 \|\chi_U DC\chi_U\|\le m^{-23/4}.
 \tag{13}
$$
The difference of projections must furnish approximate zero modes. This step controls the error caused by the exterior even though the full projections need not commute with each other.

⟨2⟩1. Write $Z=P_+(1-P_-)$, $Z'=(1-P_+)P_-$, so $C=Z-Z'$. On the common domain,
$$
 A_+ Z+Z A_-=2\delta P_+ Q (1-P_-),\qquad
 A_+ Z'+Z' A_-=-2\delta(1-P_+)Q P_- .
$$
For example the first left side equals $P_+(-D_++D_-)(1-P_-)$. For either product $Z''$ let $z'=\chi_\Lambda Z''\chi_\Lambda$ on $\Lambda$. Then $a_+z'+z'a_-=Y+Y_1+Y_2$, with $\|Y\|\le2\delta$ from the compressed right side and
$$
 Y_1=-\chi_\Lambda A_+\chi_{\Lambda^c} Z''\chi_\Lambda,\qquad
 Y_2=-\chi_\Lambda Z''\chi_{\Lambda^c} A_-\chi_\Lambda .
$$
Both have norm at most $m^{1/4}$ and $\|\chi_{V'}Y_1\|,\|Y_2\chi_{V'}\|\le m^{-51}$ by (10).

⟨2⟩2. Integrate the negative derivative of $e^{-va_+}z'e^{-va_-}$ up to $v_0=\delta^{-1}$ and multiply on the left by $a_+$. The endpoint costs at most $\delta$ by $\|a_+ e^{-va_+}\|\le\min(m,1/v)$. Between $\chi_U$ on the two sides the integral for $Y$ costs at most $2\delta(1+\log(mv_0))$. For $Y_1$ split its left side on $V'$ and $\Lambda\setminus V'$, and for $Y_2$ split its right side there. By (11) and the norm bounds each integrand costs at most $m\,m^{-51}+m^2 m^{-44}$. Thus
$$
 \|\chi_U A_+ Z''\chi_U\|
 \le \delta+2\delta(1+7\log m)+2v_0(m^{-50}+m^{-42})+m^{-51}.
$$
The last term restores the exterior part of $A_+ Z''$ by (10). Now $D Z=-A_+ Z+\delta QZ$ and $D Z'=A_+ Z'+\delta QZ'$. Adding the bounds and $2\delta$ proves (13) since $10+28\log m<m^{1/4}$ in this range.

⟨1⟩5. We extract resonant squares in the original field. Put $b_m=\lfloor m^{5/4}\rfloor$. Suppose $f$ is a trial as above and $|f_x|\ge m^{-30}$ at $|x|_\infty\le 3n/2$. Then there is a site $z'\in m\mathbb Z^2$ with
$$
 |x-z'|_\infty\le 2b_m,\qquad
 \operatorname{dist}(E,\operatorname{spec}K^{z'+B_{2m}})\le m^{-9/2} .
 \tag{14}
$$
Here and below superscripts mean open compressions.

⟨2⟩1. Starting at $x$, move to any point of the translated $B_m$ with modulus more than double the current one while possible. There are fewer than $1+30\log_2 m<m^{1/4}/2$ moves by the unit norm (the ratio of the middle to the right side is decreasing for $m\ge10^{16}$). At the final site $y$, all neighbours in $y+B_m$ have modulus at most $2|f_y|$, and $|f_y|\ge m^{-30}$. By (9), (12) and self-adjointness of $C$,
$$
 |f_y|\le m^{-36}+2m^{-57}+2(2m+1)|f_y|\|\chi_{y+B_m} C\delta_y\|.
$$
Hence the last column norm is at least $1/(12m)$.

⟨2⟩2. Pick $z'$ on the indicated grid within distance $m$ of $y$. Then $|x-z'|_\infty\le2b_m$ and $y+B_m\subset z'+B_{2m}\subset U$. Apply $K^{z'+B_{2m}}-E$ to the column $C\delta_y$ restricted to this larger square. The result has norm at most $m^{-23/4}+8m^{-57}$ by (13), since the omitted tail couples back only through hopping of norm at most four. The spectral theorem gives (14) after division by $1/(12m)$, using $24<m^{1/4}$.

⟨1⟩6. Two finite-volume exclusions finish the probability estimate. For any deterministic finite induced square $S$ and $a>0$,
$$
 \Pr\{\operatorname{dist}(E,\operatorname{spec}K^S)\le a\}\le 4a|S|.
 \tag{15}
$$
Indeed conditional on all other sites, the diagonal resolvent at a site of $S$ at positive height has form $(q_x-\zeta)^{-1}$ with independent centre of positive imaginary part. Its imaginary part divided by $\pi$ averages to at most $W$ by the Poisson kernel. Testing against continuous compactly supported functions and sending the height down gives mean site density bounded by $W$ by bounded convergence against the finite spectral measure. Sum over sites and use $W<2$.

⟨2⟩1. For each $x\in B_n$ take ten radii $r_i=10i b_m$, $1\le i\le10$. Exclude the existence of some such $x$ and ten grid centres satisfying the spectral inequality in (14), one within $2b_m$ in radial distance of each $r_i+1$ about $x$. Distinct such centres have sup distance at least $6b_m>4m$, so the ten open squares are independent *before* imposing (9). All centres are within $103b_m$ of $x$ and there are at most $(206 b_m/m+2)^2\le10^5m^{1/2}$ grid choices per radius. By (15) the cost is at most
$$
 9m^{10}\left(10^5m^{1/2}\cdot100m^{-5/2}\right)^{10}
 =9\cdot10^{70}m^{-10}.
$$
Also exclude any $x\in B_n$ and any $i$ with $\operatorname{dist}(E,\operatorname{spec}K^{x+B_{r_i}})\le m^{-15}$. The cost is at most $9m^{10}\cdot10\cdot4\cdot201^2m^{5/2}m^{-15}$.

⟨2⟩2. On the remaining event, if $X_n(E)>1/(1024n)$, a witnessing unit vector has some $x\in B_n$ with $|f_x|>1/(1024n(2n+1))>m^{-11}$. At least one of the ten layers at radius $r_i+1$ about $x$ has modulus below $m^{-30}$ everywhere. Otherwise apply (14) at one site per layer, inside $B_{3n/2}$ since $100 b_m+1<n/2$. This gives the excluded ten centres. Restrict the homogeneous equation to $x+B_{r_i}$ at a successful radius. The residual is at most $4\sqrt{8(100 b_m+1)}\,m^{-30}$ and its trial norm exceeds $m^{-11}$, giving a spectral distance at most $4\sqrt{8(100 b_m+1)}\,m^{-19}<m^{-15}$.

⟨1⟩7. **QED.** The last distance contradicts the second exclusion in ⟨1⟩6. By $m\ge10^{16}$ the additional costs satisfy $100/m+9\cdot10^{70}m^{-10}+360\cdot201^2m^{-5/2}<10^{-12}$, giving (8a). Under the hypothesis of (8), Markov bounds the first term of (8a) by $162\cdot5\cdot10^{-11}$, giving the strict pass. Steps ⟨1⟩1–5 used exactly the same event for every trial. This proves (8) without selecting a random optimal trial measurably.

## 4. From one pass to a regular interval, with explicit rates

Say that $E$ is **regular** if some bounded open interval $I$ about $E$ satisfies $\mathbb E|\omega_{xy}|(I)\le C e^{-w|x-y|_1}$ for every pair of sites with some $C,w>0$. Write $\mathcal S$ for the complement of the regular set. For the restart threshold use $\tau_*=10^{-7}$, $B=1024$, $A_0'=10^6$, and $H_n=\{E\in\mathcal J:p_n(E)\ge\tau_*\}$ with the original three closed windows $\mathcal J=[-L-1,-g-.003]\cup[-g+.003,g-.003]\cup[g+.003,L+1]$ of A10 (mk-third). The following derivation uses the annulus idea of [the restart note](../../../../docs/finite-window-tests.md) and the finite-resolvent strategy of [B2](../../campaign6/proofs/B2.md). We give the estimates independently.

**Lemma 5 (enlargement).** For every real $E$ and integer $n\ge4$, put $N=Bn$. Then
$$
 p_N(E)\le (A_0'p_n(E))^{16}+6000N^{-6}.
 \tag{16}
$$
In a good family, as specified below, the mass norm of any solution on the two layers of radii $r,r+1$ at the family's midpoint $r$ is bounded by $1000(5/N)^{16}$ times its full norm. The probability that no family is good is at most $(A_0'p_n(E))^{16}$, and the good-family test uses only sites strictly between radii $N,4N$. In particular the $H_n$ decrease under $n\mapsto Bn$. If $p_n(E)\le 2.5\tau_*$, then for $j\ge1$ and $n_j=B^j n$,
$$
 3\cdot10^6 p_{n_j}(E)\le
 \max\{(3\cdot10^6 p_n(E))^{16^j},n_j^{-3}\}.
 \tag{17}
$$

⟨1⟩1. On $2n\mathbb Z^2$ take sixteen families with radii from $(a_j-64)n$ to $(a_j+64)n$, $a_j=1216+160j$, $j=0,\ldots,15$. They contain $260a_j\le940160$ centres by summing $8l$ over 65 consecutive grid radii centred at $a_j/2$. Declare a family good if each translated $X_n$ is at most $1/N$. All boxes lie strictly in the stated annulus, and different families use disjoint sites since $160>2(64+4)$. A1 gives the same probability at each centre under the magnetic translation. Union bounds within a family and independence across families give the probability claim.

⟨1⟩2. For a solution on the required interiors let $m_z$ be its norm on $z+B_n$. At a good centre $m_z\le(5/N)\max m_{z'}$ over grid centres within $4n$, since their 25 small boxes cover $z+B_{4n}$. This includes the zero restriction. Cover the two indicated layers at $r=a_jn$ by centres within $2n$ in radius. Sixteen iterations are valid since $2+4\cdot15<64$. The terminal norms are bounded by the full norm. Summing squares over at most $10^6$ starting centres proves the layer claim.

⟨1⟩3. Exclude distances less than $N^{-8}$ to the spectra of the sixteen open boxes $B_r$, at total cost at most $16\cdot4(9N)^2 N^{-8}$ by (15). For a unit trial on $B_{4N}$, restriction to a good $B_r$ incurs residual at most $4000(5/N)^{16}$ by the hopping norm and the preceding step. Invert there to bound the norm on $B_N$ by $4000\cdot5^{16}N^{-8}\le 1/(BN)$ since $N\ge4096$. This gives (16).

⟨1⟩4. With $x_j=3\cdot10^6p_{n_j}(E)$, (16) gives $x_{j+1}\le\max(x_j^{16},n_{j+1}^{-3})$ because $6\cdot10^6<3^{16}$ and $36\cdot10^9<4096^3$. For $j\ge1$, $n_j^{16}\ge n_{j+1}$. This proves (17) by iteration. Also $x_0\le.75$ gives $x_1<.3$, proving the nesting with slack. **QED** by ⟨1⟩1–4.

**Theorem 6 (derived here, unrefereed).** For a real $E$ with $p_n(E)\le2\tau_*$ for some $n\ge4$, put
$$
 j=8+\lceil\log_{16}(\log(2n))\rceil,\quad l=B^j n,\quad m=2^{24}l,\quad
 w_n=\frac{\log m}{1000m},\quad C_n'=1000m(1+2/w_n)^2 .
 \tag{18}
$$
Throughout $|E'-E|\le 1/(4000n)$ the bound (3) holds with $w=w_n$, $B_*=C_n'$ at all nonzero heights. In particular (4) holds there. For $p_n(0)\le10^{-8}$, every $|E|\le1/(125n)$ has $p_n(E)<\tau_*$, and the same bounds hold on that entire interval. These implications are uniform in the indicated energies, without asserting a common sample event. Inputs are Lemma 5, (15), A1 and A3.

⟨1⟩1. On the finite diagonal entering $X_n$, changing the energy by $v$ translates the Gaussian law with standardised displacement of length $u'=(8n-1)|v|/\lambda\le45n|v|$. For any $q'>1$, Hölder with the likelihood ratio gives
$$
 p_n(E+v)\le p_n(E)^{1-1/q'} \exp((q'-1)(u')^2/2).
 \tag{19}
$$
The ratio is the exponential of a centred normal of variance $(u')^2$ minus half that variance. For $p_n(E)\le2\tau_*$, $|v|\le1/(2000n)$ use $q'=200$ to get $p_n(E+v)\le2.5\tau_*$ since $\log(1/(2\tau_*))/200+199(.0225)^2/2<.14<\log(5/4)$. For the central statement use $q'=16$ and $|u'|\le.36$, since $\log(10^8)/16+15(.36)^2/2<2.2<\log 10$.

⟨1⟩2. Fix any real $s'$ with $p_n(s')\le2.5\tau_*$. We first obtain a very small open-square inverse at this real argument.

⟨2⟩1. Formula (17) implies $p_l(s')\le l^{-2}$. Indeed $l\ge2^{80}$, $16^j\ge16^8\log(2n)$, $\log l\le100\log(2n)$ by (18), and $\log(4/3)>1/4$. For the last enlargement $m=2^{24}l$ use 256 families of centres in $2l\mathbb Z^2$ with radii from $(a_i-4096)l$ to $(a_i+4096)l$, $a_i=2^{25}+16384i$, $0\le i<256$. Their boxes of radius $4l$ are strictly between radii $m,4m$, and families are independent since $16384>2(4096+4)$. Each has at most $(9\cdot2^{24})^2<2^{56}$ centres. The probability no family passes at threshold $1/(Bl)$ is at most $(2^{56}l^{-2})^{256}\le m^{-256}$ by $l\ge2^{80}$.

⟨2⟩2. Exclude distances less than $m^{-210}$ for $B_{4m}$ and the 256 open squares of radii $a_i l$ at cost $257\cdot4(9m)^2 m^{-210}$ by (15). The total exception including ⟨2⟩1 is at most $m^{-200}$. At a good family repeat the 25-square inequality of Lemma 5 for 1024 steps, allowed by $2+4\cdot1023<4096$. The layer norm is at most $2^{28}(5/(Bl))^{1024}$ times the trial norm. As $5/(Bl)\le m^{-3/4}$, inverting at the chosen inner square shows $X_m(s')\le4\cdot2^{28}m^{210-768}\le m^{-550}$. For a source on the rim of $B_{4m}$ the real inverse column has norm at most $m^{210}$ and solves the interior equations. Thus its entry at zero has modulus at most $m^{-340}$.

⟨2⟩3. On any deterministic finite induced graph at a fixed real argument, every entry $f$ of the inverse has
$$
 \Pr(|f|>a\mid\text{off the endpoints})\le\min(1,16/a),\qquad
 \mathbb E |f|^{3/4}\mathbf1_D\le32\Pr(D)^{1/4}.                    \tag{20}
$$
Indeed invert after deleting the endpoints. All such real inverses exist almost surely by the nonzero full diagonal monomial of the determinant. Condition also on the difference of the two endpoint variables. Their common mean adds a scalar of density at most $\sqrt2W$ to a Hermitian two-dimensional Schur matrix. Its inverse norm exceeds $a$ only on two intervals of length $2/a$. The diagonal case has one interval and density at most $W$. Integrate $(3/4)a^{-1/4}\min(\Pr(D),16/a)$ to get the second inequality, also conditionally with the conditional probability. From ⟨2⟩2 and (20) every origin-to-rim entry in $B_{4m}$ therefore has mean $3/4$ power at most $m^{-255}+32m^{-50}\le m^{-40}$. Adjunction at a *real* nonspectral argument gives the reverse entry bound.

⟨1⟩3. Here is the full real-energy iteration. For $p=1/4$ every such inverse entry obeys at every site $i$
$$
 \mathbb E_{v_i}|q_i f|^p\le100\,\mathbb E_{v_i}|f|^p .             \tag{21}
$$

⟨2⟩1. By rank-one inversion $f$ is zero or proportional to $(av_i+b')/(v_i-c')$ with $\max(|a|,|b'|)=1$. Multiply the two moments of the ratio by $(1+|c'|)^p$. The unweighted moment is at least $\rho(1)5^{-p}>1/10$ since on $[-1,1]$ the numerator exceeds $1/5$ on length at least one (for $|a|\ge1/2$ the excluded interval has length at most $4/5$, otherwise the numerator is at least $1/2$). For the weighted one use $\lambda<1$, $(1+|c'|)/|v_i-c'|\le1+(1+|v_i|)/|v_i-c'|$, $3p\le1$ and Cauchy–Schwarz. This gives
$\mathbb E(1+|v_i|)(1+|v_i-c'|^{-p})\le2(1+\sqrt{1+4M})<6$, integrating first within distance one of the real part of the pole. This proves (21).

⟨2⟩2. In a larger finite open square write $G'$ for its real inverse at $s'$. For $S=x+B_{4m}$, $S^+=x+B_{4m+1}$ contained in that square and $y\notin S$, restrict the column at $y$ to $S$. Its entry at $x$ is bounded in modulus by the sum of $|G^S_{xa}G'_{vy}|$ over the $4(8m+1)$ outward edges $(a,v)$. Resample independently all variables in $S^+$ and use hats for the new field. Then
$$
 G'_{vy}=\widehat G'_{vy}
 +\sum_{i\in S^+}G'_{vi}(\widehat q_i-q_i)\widehat G'_{iy}.
$$
Raise to power $p$ using subadditivity. Conditional on fresh variables and the exterior, the first product costs at most $m^{-40/3}|\widehat G'_{vy}|^p$ by ⟨1⟩2 and magnetic translation. For each summand Hölder with exponents $3,3,3$ over old variables in $S^+$ bounds the product by
$m^{-40/3}32^{1/3}(1+|\widehat q_i|^p)|\widehat G'_{iy}|^p$. Both old endpoints $v,i$ are free in (20), and $\mathbb E|q_i|^{3p}\le1$ by the second moment. Apply (21) in the fresh field. Thus
$$
 \mathbb E|G'_{xy}|^p\le m^{-5}\max_{v\in S^+}\mathbb E|G'_{vy}|^p
$$
since $4(8m+1)(1+(8m+3)^2\,32^{1/3}101)m^{-40/3}\le m^{-5}$.

⟨2⟩3. Starting at the origin, for $r=|y|_\infty$ in any centred larger square containing $y$, iterate $\lfloor r/(4m+1)\rfloor$ times. At each prior step the collar fits and the target remains exterior, by the maximal travel $4m+1$ per step. Terminate by (20). Interpolating with the $3/4$ moment at $2/3=(1/6)p+(5/6)(3/4)$ gives
$$
 \mathbb E|G'_{oy}(s')|^{2/3}\le32 m^{-(5/6)\lfloor r/(4m+1)\rfloor}
 \le32 m\,m^{-r/(6m)}.
 \tag{22}
$$

⟨1⟩4. For $|E'-E|\le1/(4000n)$, (22) holds at each real argument within $\delta'=1/(4000n)$ of $E'$ by (19). At $0<|\eta|\le\delta'$ the same expectation at $E'+i\eta$ is at most $32m\,m^{-r/(12m)}$.

⟨2⟩1. For a fixed finite graph the scalar inverse entry $f$ is rational with at most simple real poles. Its logarithmic modulus at $E'+i\eta$ is at most the Poisson mean of the boundary logarithm unless identically zero, in which case the desired bound is trivial. To see this map the disk by $z\mapsto E'+i\eta(1+z)/(1-z)$. Factor the resulting rational function into linear factors. The mean of $\log|e^{i\theta}-a|$ is $\log\max(1,|a|)$ by the log series inside the circle and factoring out $a$ outside. At unit modulus take a radial limit by domination by a constant plus $|\log|\theta-\arg a||$ using circular distance. Comparing with the value at zero proves the bound since there are no poles in the disk. Change variables on the boundary for the Poisson measure of width $|\eta|$.

⟨2⟩2. The real interval of radius $\delta'$ has Poisson mass $b'=2\arctan(\delta'/|\eta|)/\pi\ge1/2$. For the $2/3$ power exponentiate the log inequality using Jensen separately on that interval and its complement. Take expectation using Hölder with powers $1/b',1/(1-b')$ and Tonelli. The first conditional arithmetic mean is bounded after averaging by (22), the second by 32 from (20). This gives the asserted estimate. Both signs of the height are covered.

⟨1⟩5. Pass to the plane by A1 and Fatou, and use adjunction at the opposite height for columns. Since $|y|_1\le2r$ the small-height estimate is at most $32m e^{-2w_n|y|_1}$. At larger heights the truncated exponential conjugation of Theorem 3 ⟨1⟩2 with $k=\log(1+\delta'/8)\ge\delta'/16$ bounds the $2/3$ power by $(2/\delta')^{2/3}e^{-2k|y|_1/3}$. Here $k\ge3w_n$ since $m/n\ge2^{104}\log(2n)^{5/2}$ and $\log m\le120\log(2n)$. Also $(2/\delta')^{2/3}\le1000m$. Sum against the weight in (3) using the geometric series. A3 gives (4). The central case follows by applying the result with each point of the stated interval as reference using (19). **QED** by ⟨1⟩1–5.

## 5. Identification of the survivors and a necessary transport bound

**Theorem 7 (derived here, unrefereed).** At the benchmark, for each fixed $E\in\mathbb R$ the following conditions are equivalent.

1. $E\notin\mathcal S$.
2. On some bounded open interval $I$ about $E$ the time supremum in (4) has an exponential bound with some finite prefactor and positive rate.
3. On such an $I$, $D_R(I)\le C e^{-wR}$ for every integer $R\ge0$ for some $C,w>0$.
4. The single Fermi projection $P(E)$ has $\mathbb E |P(E)_{xy}|\le C e^{-w|x-y|_1}$ for every $x,y$ for some $C,w>0$.
5. $\mathcal B_m(E)\le 5\cdot10^{-11}m^{-124}$ for at least one integer $m\ge10^{16}$.
6. $p_n(E)\le2\tau_*$ at at least one integer $n\ge4$.
7. Equation (3) holds at $E$ with some finite $B_*\ge1$, $0<w\le.1$, uniformly over nonzero heights and launch sites.

In particular $\mathcal S$ is exactly the intersection of $H_{B^j n_0}$ over $j\ge0$ for any integer $n_0\ge4$. Each $E\in\mathcal S$ has, at **every** $m\ge10^{16}$, the necessary lower bound
$$
 \Pr\{Y_m(E)>m^{-114}\}>10^{-9}m^{-10},\qquad \mathcal B_m(E)>10^{-9}m^{-124}.                                          \tag{23}
$$
This distinguishes cut localisation from vanishing cut index. Inputs are Theorems 3, 4, 6, Lemma 5, A1 and A3. The converse from a single cut depends on the independent-site law and finite-range equation here.

⟨1⟩1. Item 1 gives 2 since spectral total variation dominates each filtered time entry. For 2 to 3, the time average of a squared filtered entry tends after expectation to its sum of squared atom entries. Indeed integrate the time phase against the spectral entry measure and its conjugate, of variation at most one by spectral Cauchy–Schwarz on partitions. The Cesàro kernel of the phase is bounded by one and tends to the energy-diagonal indicator. Apply dominated convergence, evaluating diagonal mass by Fubini. Subtract the sum over $B_R$ from the total time-independent mean norm square. A time-supremum bound with constants $C,w$ bounds the resulting escape by $C(1+4/w)^2 e^{-w(R+1)/2}$ using $|(\exp(-iuK)\mathsf P_I)_{xo}|\le1$.

⟨2⟩1. Item 3 implies 1 directly. The continuous part on $I$ vanishes since $D_R$ charges it in full, at every site by covariance and countability. For $r=|x-y|_\infty>0$ choose $k=\lfloor(r-1)/2\rfloor$. For a normalised eigenvector in $I$, at least one of the two launch squares of radius $k$ has mass at most half. Partition the eigenvectors according to this choice, breaking ties in favour of $x$. In the first class the sum of squared amplitudes at $x$ is bounded by twice the sum of launch weights there times the mass outside $x+B_k$. Its mean is at most $2D_k(I)$ by simplicity and covariance. The sum of squared amplitudes at $y$ is at most one. Apply Cauchy–Schwarz to the sum of moduli of the entry products and then in expectation. Interchange the sites for the second class. Thus the mean variation is at most $2\sqrt{2C}\,e^{-wk/2}$, exponentially decreasing since $k\ge |x-y|_1/4-1$. The coincident case costs one. All such sums are measurable, for instance by enumerating atoms of a strictly positive summable probability mixture of site measures at rational quantiles, retaining positive singleton masses once and using the first nonzero site column normalised at each atom. The quantiles and singleton masses are Borel by approximation on rational intervals.

⟨1⟩2. Item 1 implies 4. Choose $a>0$ with $[E-a,E+a]\subset I$. For $r=|x-y|_1\ge1$ smooth the lower step by a centred Gaussian of variance $1/r$, giving multiplier
$$
 f_r(b')=\tfrac12-\frac1\pi\int_0^\infty
 e^{-v^2/(2r)}\frac{\sin(v(b'-E))}{v}\,dv.
$$
This identity follows by differentiation and the Gaussian Fourier integral with value $1/2$ at $E$. Outside $I$ the uniform step error is at most $e^{-ra^2/2}$ by the Gaussian exponential bound. Inside $I$ use item 1 on the error multiplier bounded by one.

⟨2⟩1. For the smooth part use the interaction expansion about the diagonal. Each of the two time signs has entry bounded by $\sum_{j\ge r}(4v)^j/j!$ for $v\ge0$, since the diagonal evolution is unitary and diagonal, each hopping costs at most four and fewer than $r$ hops cannot connect the sites. This expansion follows by iterating the integral equation with bounded hopping, the remainder bounded by the next factorial term using unitary evolution. The sine integral is legitimate on each site by its membership in the domain and the Gaussian decay at infinity. Up to $v_0=r/(16e)$ the integrated bound with $dv/v$ is at most $\sum_{j\ge r}4^{-j}$ by $j!\ge(j/e)^j$. Beyond it the unitary bound gives at most $(r/v_0^2)e^{-v_0^2/(2r)}$ since $1/v\le v/v_0^2$. Both decrease exponentially. This proves 4 with a locally uniform envelope by retaining half the energy margin $a$ on a neighbourhood.

⟨1⟩3. From 4, $\mathcal B_m(E)\le C(1+4/w)^2 e^{-w(m+1)/2}$ since each modulus is at most one. Thus 5 follows. For $|E|\le4$, Theorem 4 gives 6 from 5, and Theorem 6 gives 7 from 6. For $|E|>4$ item 7 already holds by Theorem 3.

⟨1⟩4. From 7 we have the quantitative converse
$$
 p_n(E)\le (4096n)^{2/3}(2n+1)^2 B_* e^{-w(3n-1)}.                      \tag{24}
$$
Indeed, for a trial $f$ for $X_n$ let $f'$ be its restriction to $B_{4n-1}$ extended by zero. Then $(K-E)f'$ has norm at most four by the commutator with that indicator (the two off-blocks each have norm at most four and have orthogonal inputs and outputs). Its support is in the two layers at $4n-1,4n$. If $X_n(E)>1/(1024n)$, inversion at height $\eta>0$ gives a block from these layers to $B_n$ with norm at least $(X_n-\|\eta G(E+i\eta)\chi_{B_{4n-1}}\|)/4$. For each fixed $E$ the second term in the numerator vanishes almost surely as $\eta\downarrow0$ by A1, the spectral theorem and finite rank on the right. Thus the liminf of the block norm exceeds $1/(4096n)$ on the warning event. Its $2/3$ power is bounded by the sum of entry $2/3$ powers by Hilbert–Schmidt comparison. Every displacement has length at least $3n-1$, so Fatou along $\eta=1/j$ and item 7 for rows by adjunction at the opposite height give (24).

⟨1⟩5. Thus 7 implies 6 eventually at all large sizes, including outside $[-4,4]$, and 6 implies 1 by Theorem 6 and A3. This closes the equivalence. Theorem 3 and the equivalence put $\mathcal S$ inside $\mathcal J$. By 6 every exceptional point belongs to every $H_n$, and (24) eventually removes each regular point. Lemma 5 supplies nesting. The sets are compact by continuity from Gaussian translation of a bounded finite event. On $\mathcal S$ the first bound of (23) follows from (8a) and $p_{m^5}(E)>2\cdot10^{-7}$, since $\mathcal S\subset [-4,4]$. The second follows by integration. **QED** by ⟨1⟩1–5.

## 6. Signed changes, quantitative separation and the contrary case

**Theorem 8 (derived here, unrefereed).** Write
$$
 I_-^*=(-b_*,-g-\epsilon_*),\quad I_0^*=(-g+\epsilon_*,g-\epsilon_*),
 \quad I_+^*=(g+\epsilon_*,b_*).
$$
The closed set $\mathcal S$ is compact, reflection invariant, contained in the union of these three disjoint open intervals and meets each. On the regular set the cut integer $C(E)=\mathfrak c(P(E))$ is odd and locally constant. The net changes across the intervals in order are $+1,-2,+1$. Its total variation over finite lists of regular cuts is in $4\mathbb N\cup\{\infty\}$, with minimum four.

If $p_n(0)\le10^{-8}$ then the middle interval contains exceptions in each of $(-g+\epsilon_*,-1/(125n))$ and $(1/(125n),g-\epsilon_*)$. The two outer intervals and these two middle intervals give explicit separation. Even without the pass, if there are exactly four exceptions they are nonzero and the jumps in increasing order are $+1,-1,-1,+1$. If there are exactly three, they have jumps $+1,-2,+1$, with the double jump at zero and the single-cut lower bound (23) there. In the latter case the middle projection $\mathsf P_{[-b',b']}$ at every $0<b'<g-\epsilon_*$ satisfies
$$
 \sum_{|x|_2>r}|x|_2^2\mathbb E|\mathsf P_{[-b',b']}(x,o)|^2
 \ \ge\ 2/\pi-2Wb' r^2\qquad (r\ge0).                            \tag{25}
$$
In particular violation of (23) at zero or of (25) at one radius and energy forces at least four distinct exceptions. A violation of (23) at zero also gives regularity there. Inputs are Theorems 3, 6, 7, A1, A3, A4 and A5 (mk-marker). We verify the clean sign to avoid any reliance on the unresolved transcription of the congruence in A6 (mk-clean).

⟨1⟩1. By Theorem 7 and (3), the closed strips and exterior are regular, as are all points beyond them. The locally uniform cut envelopes from Theorem 7 ⟨1⟩2 or Theorem 6 and A3 permit use of A5. At every deterministic cut the projection has no atom there almost surely by A1 at countably many sites and positivity. Thus entries are continuous in probability as the cut approaches that value, by spectral calculus. A5 gives an integer locally constant on the regular set. The checkerboard identity of Theorem 3 maps $P(E)$ to the complement of $P(-E)$ up to diagonal conjugation in law, preserving the envelope. Covariance is preserved since translating the checkerboard introduces only a scalar. The phases cancel in the marker products and complementing negates the marker by A5. This proves reflection invariance and oddness. The coupling-uniform (3) and A5 identify the strip and exterior indices with the clean ones. Outside they are zero since the clean projections are zero or identity.

⟨1⟩2. The lower clean strip has index $+1$. Here is the full orientation computation. Use the horizontal cell Fourier transform with phase $e^{-i(jk+x_2l)}$ for $x_1=3j+r$, $r=0,1,2$. The orthonormal Fourier basis gives the unitary identification using normalised Haar measure. Write $d_r=-2\cos(l-2\pi r/3)$ and let
$$
 L'(k,l)=\begin{pmatrix}
 d_0&-1&-e^{-ik}\\ -1&d_1&-1\\-e^{ik}&-1&d_2
 \end{pmatrix}.
$$
The wrap entry and vertical phases follow directly from the forward hops. Its lowest projection $p$ is smooth periodic by a contour in the clean gap. Every fibre level belongs to the plane spectrum by testing the eigenvector on shrinking momentum balls. The rank below the cut is constant by continuity and equals one at $(\pi,\pi)$, where the three eigenvalues are $-2,1-\sqrt3,1+\sqrt3$ by the determinant in Theorem 3.

⟨2⟩1. In these coordinates the two commutators with position are $3i p_k+[D',p]$ and $i p_l$, $D'=\operatorname{diag}(0,1,2)$, from differentiating on smooth periodic vectors. The trace per site is one third the integrated matrix trace by magnetic covariance of the diagonal entries. The term $\operatorname{tr}p[[D',p],p_l]$ equals $-\partial_l\operatorname{tr}(D'p)$ by taking the range/kernel blocks of $p$ and using $pp_lp=0=(1-p)p_l(1-p)$. Its integral vanishes by periodicity. The A5 marker is consequently $(2\pi i)^{-1}\int\operatorname{tr}p[p_k,p_l]\,dk\,dl$, oriented by $dk\wedge dl$.

⟨2⟩2. The section $p(1,0,0)^t$ vanishes only at $(\pi,\pi)$. Indeed a lowest eigenvector with first entry zero can be normalised to $(0,1,z')^t$, since both first entries zero would force the third zero. The equations give $z'=-e^{ik}$ and real eigenvalue $d_1-z'=d_2-1/z'$. Thus $z'=\pm1$ and $l=0$ or $\pi$. At $l=0$ the energies $0,2$ miss the lowest band, while at $\pi$ only $z'=1$ gives the required $-2$. This gives the stated point.

⟨2⟩3. Near the point use the smooth lowest vector $w'=(w_0,1,w_2)^t$ from projecting the second basis vector and dividing by its second entry, which at the point is $1/2$. In coordinates $\alpha'=k-\pi,\ \beta'=l-\pi$ its eigenvalue differential is zero by pairing the differentiated equation with $(0,1,1)^t$ (the last two diagonal derivatives are $\sqrt3,-\sqrt3$). The first two row differentials give $4\,dw_0+dw_2=i\,d\alpha'$ and $dw_0+dw_2=\sqrt3\,d\beta'$. Thus $w_0=(i\alpha'-\sqrt3\beta')/3+o(\sqrt{\alpha'^2+\beta'^2})$. Its winding on a sufficiently small positively oriented circle is $+1$ by linear homotopy to the leading term of modulus at least the radius divided by three, then deforming $\sqrt3$ to one.

⟨2⟩4. Use $s'=w'/\|w'\|$ on the disk and the normalised first section on its complement. On their overlap the latter equals $s'\zeta$ for $\zeta=\overline{w_0}/|w_0|$. For any local unit section $s'$ substitution of $p=s's'^*$ gives $\operatorname{tr}p[p_k,p_l]=\partial_k(s'^*\partial_l s')-\partial_l(s'^*\partial_k s')$ since the scalar connection products cancel. Stokes therefore integrates the curvature to the integral of $-\zeta^{-1}d\zeta$ around the disk. Dividing by $2\pi i$ gives the negative of the winding $-1$, giving $+1$ in the project convention.

⟨1⟩3. Oddness gives $-1$ on the other strip. Connectedness and local constancy force exceptions in each intervening interval. For any finite ordered list of regular cuts we can only increase the variation by adjoining reflected cuts and the anchors $-b_*,-g,g,b_*$ and including zero if regular. Let the values on the resulting nonpositive side be $0=d_0,d_1,\ldots,d_j$ starting in the exterior (allow earlier added exterior cuts). Then the sum is $2(\sum_{i=1}^j|d_i-d_{i-1}|+|d_j|)$ by reflection. The expression in parentheses is even by reducing modulo two. The anchors give four. The supremum over these lists therefore has the stated form. No activity of each component has been assumed.

⟨1⟩4. The central pass gives a regular closed interval by Theorem 6, with value zero by oddness and connectedness. Between its endpoints and the two strips the changes are both $-1$. Without a central pass, exactly three or four points would still require equal outer counts by reflection and at least one middle point. Hence the counts would be $1,1,1$ or $1,2,1$. A singleton middle point is zero and a pair is nonzero and reflected. Isolated exceptions have constant values on adjacent regular intervals, and mirror jumps agree by oddness. Telescoping between the anchors yields the lists and excludes silent points in these two finite cases.

⟨1⟩5. Suppose only zero is exceptional in the middle. At either symmetric cut $\pm b'$ in the statement the integer agrees with the corresponding strip. By A5 additivity and deterministic endpoint nullity the projection $Q'=\mathsf P_{[-b',b']}$ has marker $-2$. Its kernel satisfies an exponential envelope as a difference of two regular cuts. For $D_j'=[X_j,Q']$, the commutator is skew-adjoint in matrix entries and off-diagonal in range and kernel, by differentiating $Q'^2=Q'$ entrywise. Exponential mean decay and bounded entries give absolute convergence in mean of the sums with polynomial factors by Hölder. In the trace norm $\|Y\|_2^2=\mathcal T(Y^*Y)$, $\|D_j'Q'\|_2^2=\|D_j'\|_2^2/2$ by the two adjoint blocks. These identities also follow by truncating the commutator kernel at finite displacement, where A1 applies to bounded operators, and taking the mean-square limit (multiplication by a projection is contractive there). Hence
$$
 2=|\mathfrak c(Q')|\le4\pi\|D_1'Q'\|_2\|D_2'Q'\|_2
 \le\pi\sum_x |x|_2^2\mathbb E|Q'(x,o)|^2.
$$
The omitted part of radius $r$ costs at most $r^2\mathcal T(Q')\le2Wb'r^2$ by A1 and projection Parseval. This proves (25). **QED** by ⟨1⟩1–5 and Theorem 7 for (23).

**Independent check on the unsplit case.** For the *actual* plane (23) rules out a rapidly localised $P(0)$ coexisting with that double change. This is stronger than the integer test $C(0)=0$ whenever defined. The reason is the two shifted positive operators in (12)–(13). In a model with unbounded hopping range one loses the implication from a cut column to the heat bound (11) and the residual bound in (14). Thus the auxiliary examples of [B1 §§7–9](../../campaign6/proofs/B1.md) are not counterexamples to (8). No property of their spectra was used here.

## 7. Geometry and escape outside the surviving sets

**Theorem 9 (derived here, unrefereed).** For every integer $n\ge10^6$ the set $H_n$ is a finite union of compact intervals, possibly including singletons, contained in the three open windows of Theorem 8. Define $V_n=|H_n|$ and let $k_n$ count components of $H_n$ meeting $H_{Bn}$. Then
$$
 H_{Bn}+[-1/(2000n),1/(2000n)]\subset H_n,\qquad
 V_n-V_{Bn}\ge k_n/(1000n).
 \tag{26}
$$
In particular on each progression $n_i=B^i n_0$, $n_0\ge10^6$, one has $\sum_i k_{n_i}/n_i\le1000V_{n_0}$ and $k_{n_i}=o(n_i)$. A point of $\mathcal S$ requires a whole interval of radius $1/(2000n)$ inside $H_n$. These are restrictions on collapse and component counts. They allow positive limiting volume.

For every $n\ge4$ and Borel $I\subset\mathcal J$ one has the independent annulus estimate
$$
 D_{4Bn}(I)\le W\left[
 \int_I\min(1,(p_n(E)/\tau_*)^{16})\,dE+
 10^6 B^2(Bn)^{-6}|I|\right].                                    \tag{27}
$$
In particular, for $i\ge0$, $n_i=B^i n$,
$$
 D_{4Bn_i}(I\setminus H_n)\le
 W |I|\left[(10/3)^{16}(.3)^{16^{i+1}}
       +(10/3)^{16} n_i^{-48}+10^6 B^2(Bn_i)^{-6}\right].
 \tag{28}
$$
The radial error in (27) has power six, in comparison with power three in the proposed one-size bound of the restart note. This proof uses open annuli avoiding the root and needs no least-norm identity. Inputs are Theorems 3, 6, 7, Lemma 5, (15), A1 and A3.

⟨1⟩1. By (24) and (3), $p_n<\tau_*$ at all energies of the two rows in (3) for $n\ge10^6$. For example $(4096n)^{2/3}(2n+1)^2\cdot320000\,e^{-.0002(3n-1)}<10^{-7}$ at $10^6$ by taking logarithms and its logarithmic derivative is negative thereafter. By finite Gaussian translation $p_n$ is real analytic: its value at displacement $u'$ in signed standard deviation units is an expectation of the fixed indicator times $\exp(u'Z-(u')^2/2)$ for a standard normal $Z$. On complex disks $|u'|\le c$ use the integrable majorant $\exp(c|Z|+c^2/2)$ to integrate the power series. It cannot be identically $\tau_*$ by the strict exterior estimate. Hence the threshold equation has finitely many roots on the compact $\mathcal J$ by isolated zeros. This proves the interval assertion.

⟨2⟩1. For a point $E$ of $H_{Bn}$, any energy $E'$ within $1/(2000n)$ belongs to $\mathcal J$ since the new windows have a margin at least $.014$ there. If $p_n(E')\le\tau_*$, (19) as in Theorem 6 gives $p_n(E)\le2.5\tau_*$. This contradicts the strict enlargement in Lemma 5. Thus the closed neighbourhood is retained. Each occupied component loses at least the two end intervals of length $1/(2000n)$, up to endpoints, proving (26). Sum over the progression and telescope. Theorem 7 puts every exception in $H_{Bn}$.

⟨1⟩2. Fix $E\notin H_n$ in $\mathcal J$. For each $i\ge0$ use the sixteen families at $n_i$ of Lemma 5. Write $N_i=Bn_i$. A failure to find any good family at scale $i$ has probability at most $(A_0'p_{n_i})^{16}$. By (17), and $x_0=3\cdot10^6p_n\le.3$,
$$
 \sum_{i\ge0}(A_0'p_{n_i})^{16}
 \le 2(A_0'p_n)^{16}+2N_0^{-48}.
$$
Indeed $A_0'p_{n_i}\le\max(x_0^{16^i},n_i^{-3})/3$ for $i\ge1$. The successive ratios of the first powers $x_0^{16^{i+1}}$ are at most $.3^{240}$ for $x_0>0$ (at zero all vanish); sum the other geometric series from $i=1$.

⟨2⟩1. For each of the $16^2$ choices of radii $r_i,r_{i+1}$ from the two families at consecutive sizes exclude distance less than $N_i^{-8}$ from the spectrum of the open annulus $B_{r_{i+1}}\setminus B_{r_i}$. It has at most $(9BN_i)^2$ sites. The proof of (15) is unchanged on this finite induced set, by single-site Schur inversion. Summing the costs over $i$ gives at most $10^5 B^2 N_0^{-6}$ since $256\cdot4\cdot81/(1-B^{-6})<10^5$. All of these exclusions and family tests avoid $q_o$. Dependence between the tests at different radii is immaterial.

⟨2⟩2. Outside these events choose one good family at each size, in increasing order of its index, with midpoint radius $r_i$. For any normalised eigenvector at $E$ the norm on the annulus is bounded by
$$
 8000\cdot 5^{16}N_i^{-8}
$$
by the two layer bounds of Lemma 5, hopping norm four and inversion of the annulus equation. These radii strictly increase and tend to infinity. The annuli cover the exterior of $B_{4Bn}$ since $r_0<4Bn$. Sum their squared norm bounds. The result is at most $N_0^{-6}$ since $(8000\cdot5^{16})^2/(1-B^{-16})<4096^{10}$. No constraints are imposed at the origin.

⟨1⟩3. To pass to spectral marks, on $\mathcal J\setminus H_n$ the spectral subspace is almost surely pure point by Theorem 6 and A3, or by covering the regular set by countably many intervals and Theorem 7. On simple atoms $D_R$ weights the exterior eigenvector mass by the site measure. Thus at good marks charge the last bound of ⟨2⟩2, at failed marks charge one. These marks are Borel tests of $E$ and the off-root field by finite determinants and countably many kernel norms. A1 bounds their joint measure under $\mathbb E\mu_o(dE)$ by $W\,dE\,d\widehat{\mathbb P}$, with the hat omitting $q_o$: apply the conditional density bound first to rectangles and extend by integration of simple functions or the monotone class theorem. This use of an independent root is why open annuli were chosen. On $H_n$ charge the whole site measure, including any continuous part. Combining ⟨1⟩2–3 and $2(A_0'\tau_*)^{16}\le1$ proves (27). Substitute (17) on $I\setminus H_n$ at size $n_i$ to get (28), also for $i=0$ by the unit bound. **QED** by ⟨1⟩1–3.

**Corollary 10 (conditional on a cover, proved implication).** For any integer $n_0\ge10^6$ set $n_i=B^i n_0$. Suppose one central pass $p_{n'}(0)\le10^{-8}$ holds, and $H_{n_i}$ eventually has a cover by four intervals whose widths tend to zero. Then the four-point assertion, signs, exclusions, exponential localisation locally off them and almost sure full mass all follow. Conversely four points alone imply both hypotheses for every such progression, without a rate.

If in addition all widths are bounded by $C n_i^{-\beta}$ with $C>0,\ \beta>0$ from some index onward, then $\beta\le1$. For the four resulting points $Z$, from some fixed index $i_0$ onward the following estimates hold.

* At distance $a>0$ or more from $Z$ inside $\mathcal J$, one may use (18) with the first $n_i$, $i\ge i_0$, exceeding $(C/a)^{1/\beta}$. In particular the inverse exponential rate can be taken of order $a^{-1/\beta}\log^{3/2}(2+1/a)$ as $a\downarrow0$, with explicit bound below. For $\beta=1/3$ this gives every slightly larger power than three.
* $D_R(\mathbb R)=O(R^{-\beta})$ and
$$
 \lim_{L'\to\infty}\limsup_{R\to\infty}
 R^\beta D_R\{E:\operatorname{dist}(E,Z)>L'R^{-\beta}\}=0 .
 \tag{29}
$$
No lower power, scalar profile or coherent rank conclusion is made. The only extra recorded input is A17 (mw-weight) on $\mathcal J^c$.

⟨1⟩1. The central pass and Theorem 8 give four distinct exceptions. Any five fixed points have a positive minimum separation and by Theorem 7 must all be covered, impossible for small widths. Theorem 8 gives the signs. Theorem 7 and A3 give pure point spectrum off this finite set by a countable open subcover, and deterministic singletons have zero spectral projection almost surely by A1 at every site. Conversely a four-point set excludes zero by Theorem 8. Hence (24) eventually gives the central pass. The nested compact sets have intersection $Z$ by Theorem 7, so any open neighbourhood of $Z$ eventually contains them (otherwise take a converging subsequence of missed points). Use four intervals of arbitrarily small widths.

⟨1⟩2. Eventually each cover interval contains one distinct point, since all four lie in every $H_{n_i}$ and the intervals are shorter than half the minimum separation. Thus $H_{n_i}$ is within distance $C n_i^{-\beta}$ of $Z$. Formula (26) requires width at least $1/(1000n_i)$ about each point, giving $\beta\le1$. Choose $i_0$ with this assignment valid thereafter and put $N_a=\max(n_{i_0},B(C/a)^{1/\beta})$. The specified first scale $n_i$ is at most $N_a$ and all the indicated energies have $p_{n_i}<\tau_*$. By (18) the common inverse rate is bounded by
$$
 1/w_{n_i}\le 2000\cdot 2^{24}B^9 N_a\log^{3/2}(2N_a),
$$
since $m\le 2^{24}B^9 n_i\log^{5/2}(2n_i)$ and $\log m\ge\tfrac12\log(2n_i)$. For any $\epsilon'>0$, $\log^{3/2}(2N)\le(3/(2e\epsilon'))^{3/2}(2N)^{\epsilon'}$ by maximisation. This supplies explicit power bounds. The prefactor is (18) and (4).

⟨1⟩3. For $R\ge4Bn_{i_0}$ take the largest $j$ with $4Bn_j\le R$, so $R<4B^2 n_j$. Decompose $\mathcal J$ into $H_{n_j}$, the differences $H_{n_{j-i-1}}\setminus H_{n_{j-i}}$ for $0\le i<j-i_0$, and the exterior of $H_{n_{i_0}}$. Use $D_R\le D_{4Bn_j}$. On the innermost set charge $4WC n_j^{-\beta}$. For a difference use (28) starting at $n_{j-i}$ with its length at most $4C B^{(i+1)\beta}n_j^{-\beta}$. The error terms common to all these applications other than
$u_i=(10/3)^{16}(.3)^{16^{i+1}}$
sum to at most
$$
 W|\mathcal J|\left[(10/3)^{16}n_j^{-48}+10^6 B^2(Bn_j)^{-6}\right]
$$
by disjointness. For the last exterior use $W|\mathcal J|u_{j-i_0}$ plus its share of that error. The series $\sum_{i\ge0}B^{(i+1)\beta}u_i$ is bounded by $B^\beta u_0/(1-B(.3)^{240})$ since $\beta\le1$, and $n_j^\beta u_{j-i_0}\le n_{i_0}^\beta u_0$ with limit zero. Outside $\mathcal J$, A17 gives $D_R\le C_{\rm tail}e^{-w'(R+1)/4}$ with $w'=.002$, $B_{\rm loc}=100000$, $C_{\rm tail}=(2M5^{1/3}B_{\rm loc}(10+4/w')+2)(1+8/w')^2$ using the two rows of A2 and A4. These estimates give the claimed upper power.

⟨1⟩4. For (29), fix an integer $b'\ge1$. For $L'>C(4B^2)^\beta B^{b'\beta}$ the innermost set and the first $b'$ differences in ⟨1⟩3 eventually do not meet the set in (29). Multiply by $R^\beta$ and take the upper limit to leave at most $4WC(4B^2)^\beta\sum_{i\ge b'}B^{(i+1)\beta}u_i$. Send $b'$ to infinity. This proves the stated order of limits. **QED** by ⟨1⟩1–4.

## 8. Testing the missing upper bound

**Proposition 11 (derived here, unrefereed).** At the actual benchmark, including $E=0$, for every real $E$ and every integer $m\ge1$,
$$
 \mathcal B_m(E)\le \min(1,128/m).
 \tag{30}
$$
This direct estimate of the real-space test uses only A1, the hopping range and the norm bound. It falls well short of (8).

⟨1⟩1. Put $b'=m/16$ and convolve the lower step at zero with the probability kernel
$k(x)=b'\operatorname{sinc}^2(b'x/2)/(2\pi)$, $\operatorname{sinc}(x)=\sin(x)/x$ with its continuous value at zero. Its mass is one by Plancherel for an interval indicator. Direct integration of the triangular Fourier multiplier, or differentiating and matching at zero, gives the smoothed function
$$
 f(x)=\tfrac12-\frac1\pi\int_0^{b'}(1-v/b')\frac{\sin(vx)}v\,dv .
$$
The absolute step error is at most $\min(1/2,2/(\pi b'|x|))$ by evenness and integrating the bound $2/(\pi b'x^2)$ on the density tail. Squaring and splitting at $4/(\pi b')$ gives integral at most $4/(\pi b')$. By A1 the expected squared norm of $(P(E)-f(K-E))\delta_o$ is at most $4W/(\pi b')$.

⟨1⟩2. The interaction expansion in Theorem 7 ⟨1⟩2 gives a column **norm** estimate outside $B_m$, since every term of order at most $m$ is supported in $B_m$ and the remaining operator norms are summable. Hence the exterior norm for $f(K-E)\delta_o$ is at most
$$
 \pi^{-1}\sum_{j>m}\frac{(4b')^j}{j! j}
 \le \frac{(3/4)^{m+1}}{\pi(1-3/4)}
$$
using $e<3$. The sine integral is justified on the site vector as before. The squared triangle bound gives
$\mathcal B_m(E)\le8W/(\pi b')+32(3/4)^{2m+2}/\pi^2\le128/m$ using $m(9/16)^m\le\sum_{j\ge1}j(9/16)^j=144/49$. Projection contractivity gives the other bound. **QED** by ⟨1⟩1–2.

At zero the mean column norm squared of the *whole* projection is exactly $1/2$ by the checkerboard identity and A1. Thus (8) asks that the mean mass **inside** one square reach $1/2-5\cdot10^{-11}m^{-124}$. Estimate (30) proves convergence of that mass, with a much larger allowed deficit. The $1/m$ term comes from charging the entire site measure in the energy resolution of the finite propagation cutoff. In the opposite direction (1) only tests a single freely propagated solution, whose expected norm grows exponentially. Neither bound decides a large-scale central pass.


## 9. Dependency audit, challenges and first missing estimates

Recorded inputs are read from [REVIEW58 §6](../../REVIEW58.md) with [PENDING5](../../../../consolidation/audit/PENDING5.md). Section 7 of the review does not supply an upper transport exponent, full mass or the bulk count. No outside specialised theorem, edge statement, assumed critical law or earlier unrefereed proof is used as a premise.

| Part | Dependencies and scope |
|---|---|
| Theorem 1 | Direct transfer with independent fresh slices in both directions. The integer check is confined to the stated finite sizes. |
| Lemma 2 and Theorem 3 | A4 (me-certificate) for the clean bands, conditional Gaussian inequalities and four-direction upper bound. See also REPORT58 §§3A–3C for their definitions. The old tail, capped moment and overflow enclosures are inherited at REVIEW58 §0's limited verification scope. A3 (me-moments) for conversion to spectral statements. A2 (me-gap) and A10 (mk-third) for comparison. |
| Theorem 4 | A1 (me-spectral) for translation of the column law. Shifted projection estimates precede the deterministic argument. The final square probabilities use the original product law. In particular there is no conditional independence claim given either shifted projection. |
| Lemma 5 and Theorem 6 | A1 (me-spectral), A3 (me-moments), (15) derived locally. The real inverse estimates are finite-volume statements. Only nonreal estimates are passed to the plane. |
| Theorem 7 | Theorems 3, 4, 6, Lemma 5, A1 (me-spectral) and A3 (me-moments). The pointwise implication from the cut to probability in Theorem 4 needs no pre-existing exponential theorem. |
| Theorem 8 | Theorems 3, 6, 7 and A5 (mk-marker) with A1, A3, A4 as above. The sign is computed by the oriented fibre, independent of the reading of A6 (mk-clean). The assertion about variation counts regular-cut values only. |
| Theorem 9 and Corollary 10 | Lemma 5, Theorems 3, 6–8, (15), A1, A3 and the exterior bound A17 (mw-weight) using A2 (me-gap) and A4 (me-certificate). No use of a supposed response rank or of a count of escape sectors. |
| Proposition 11 | A1 (me-spectral) and the bounded-hopping expansion derived in Theorem 7. |

The earlier [HALL Theorems 5, 7D and Corollary 9](../../campaign6/synthesis/HALL.md), [B1](../../campaign6/proofs/B1.md), [B2](../../campaign6/proofs/B2.md), [finite tests](../../../../docs/finite-window-tests.md) and [restart plan](../../../../docs/attack-plan.md) motivate the comparisons. The present sign calculation, finite criterion, count and annulus estimate include their own proofs. In particular the finite integer variation alone does not bound the number of zero changes. Theorem 4 uses a property absent from the auxiliary examples, namely a bounded nearest-neighbour residual under a spatial cut combined with independent diagonal averaging.

[The exact checks](../checks/HALL/verify.py) run with Python 3 and the standard library. They cover the transfer recurrence, the new scalar gap comparisons, selected heat and probability margins and annulus constants. They neither evaluate the old Gaussian integer enclosures again nor test a sampled disorder event. All new derivations require independent refereeing.

**First missing estimates.** The split would follow from $p_n(0)\le10^{-8}$ at one integer $n\ge24$ by Theorems 6 and 8. An independent sufficient target in Theorem 4 is $\Pr\{Y_m(0)>m^{-114}\}\le5\cdot10^{-11}m^{-10}$ at one $m\ge10^{16}$. No upper estimate obtained here approaches this scale. Conversely, $0\in H_{B^j n_0}$ for unbounded $j$ would contradict exactly four exceptions by Theorems 7–8. Neither finite-size failure through 23 nor a zero integer proves this persistence. For the upper count, (26) controls length lost per occupied component, without a lower bound on the fraction lost or control of the diameter of a persisting component. The missing independent estimate in Corollary 10 is that eventually four intervals of arbitrarily small widths cover all survivors. The requested power version would require widths at most $C n_i^{-1/3}$ with one finite $C$. Until these estimates or a different decisive argument are available, the four-point assertion and its channel consequences remain open.
