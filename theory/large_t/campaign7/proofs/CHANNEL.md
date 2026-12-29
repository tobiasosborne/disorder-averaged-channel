# CHANNEL · Local spectral data and the instantaneous clock

Campaign 7 working proof, unrefereed. The model and response are those of [the magnetic conjecture](../../campaign6/PLAN.md). No change of status in the record.

## Executive status and proof order

* **Derived here (unrefereed).** At every deterministic energy the complex entries converge in probability, the two zero-one tests give exactly three branches, and all ordinary spectral functionals exist with strictly positive density on nonzero positive probes (Theorems 6–8). The compact-set version of the penalised test uses one size at a given accuracy. It does not locate the branch. Lemma 1 controls the energy derivative of an entire spatial cutoff with no factor for the number of retained sites. Theorem 10 gives a moving-shell bound from positivity and temporal curvature. Theorem 21 gives an alternative between real boundary everywhere in the pointwise probabilistic sense and a logarithm-free inverse-square mean on all sufficiently long quadratic intervals.
* **Conditional.** Under the power upper and either $a<1/2$ or (8), existence of the integer Abel limits (20) forces a unique continuous shape. The early test (21) gives the instantaneous limit (Theorem 11). With (8), sector limits in (49) and the decay (50), both the early and late endpoints follow. The desired branch at the centres then gives the sharp bilinear law (43). Rank and common dilation still require the tests of Corollaries 20 and 22. For the leading Euclidean coefficient (39) we use the static early bound in Theorem 18 and a coordinate version of (20). Theorem 21 also gives the expected window lower from (6) alone on its scale.
* **Refuted, with scope.** Exact finite-radius symmetry fails at almost every scaled time simultaneously over all positive integer radii, for the explicit mixed probe (34). Its leading skew disappears given continuous site scaling. Corollary 5 excludes $a>\sqrt2$ under a matching narrow annulus and power upper, including equality with (8). With that annulus and power upper the whole proposed upper moment hierarchy excludes $a>1$. These are restrictions on hypotheses and exponents. No refutation of limiting rank four at small exponents follows.
* **Open.** The branch at actual deterministic obstructions, concentration there, the scalar means, four positive independent sectors, common dilation, the actual second-moment law and the relative $1/10$ saving remain unresolved. Proposition 19 is quantitative only under explicit stronger integral and regularity estimates.

## Conventions and inputs

Work on the plane throughout. Write $K=K_\phi=-A_\phi+\operatorname{diag}q$, $q_x=v_x/5$ independent, $\phi=2\pi/3$ in the dictionary's Landau gauge, $\lambda=1/5$, $p(q)=W\exp(-q^2/(2\lambda^2))$, $W=1/(\sqrt{2\pi}\lambda)$. Use $U_u=\exp(-iuK)$, $u=Jt$, $G(z)=(K-z)^{-1}$ and $B_n=\{|x|_\infty\le n\}$. Magnetic translates of probes use the dictionary's magnetic translations, denoted here by $T_x$. All radii are real with lattice inequalities interpreted literally unless declared integral. Inner products are linear on the right. Every energy specified below is deterministic. Null sets may depend on it.

The authority for magnetic inputs is [REVIEW58 §6](../../REVIEW58.md) as required by [PENDING5](../../../../consolidation/audit/PENDING5.md). In particular A1 **me-spectral** gives magnetic covariance, the tracial state $\mathcal T(C)=\mathbb E C_{oo}$ on bounded covariant operators and conditional site averaging. A3 **me-moments** gives simplicity. A15 **mt-channel** identifies the plateau. We write $D_R(I)$ as in A1, charging continuous mass in full. At the plateau the local bilinear form itself counts atoms only. The two coincide for site probes under full mass. No Campaign 6 draft or restart calculation is a recorded input.

For clarity write $\mathsf P_I=\mathbf1_I(K)$, $\omega_{xy}(I)=(\mathsf P_I)_{xy}$, $\mu_x=\omega_{xx}$, $P_x=\delta_x\delta_x^*$ and
\[
 \Pi_I(x,o)=\mathbb E\sum_{t\in I}|\omega_{xo}(\{t\})|^2,\qquad
 D_j(I)=\mathcal T(\mathsf P_I)-\sum_{x\in B_j}\Pi_I(x,o).
\]
The sum uses the countable atoms, and $\Pi$ without subscript uses the whole line. For a fixed finite-support matrix $B$ put $B_x=T_xBT_x^*$, $T_x\delta_y=e^{i\phi x_1y_2}\delta_{x+y}$. The finite-time response is $K_{R,u}(B,A)=\sum_{x\notin B_R}\mathbb E\operatorname{Tr}(B_x U_u A U_u^*)$, and $K_{R,\infty}$ uses the sum of atomic projection pairings on the two legs instead. The Euclidean moments are $m_q(u/J)=\sum_x |x|_2^q\,\mathbb E |(U_u)_{xo}|^2$. Local probes are deterministic and fixed as the radius grows. The scalar $A_x(E,\eta)$ in §1 is distinguished from a probe translate by its energy and height arguments.

On any fixed induced deletion the hopping norm is at most four by row and column sums. The diagonal multiplication domain gives self-adjointness, is unchanged by bounded perturbations, and admits the finite support core by truncation. Open exhaustion on this core gives strong resolvent convergence by testing first on its dense nonreal resolvent denominator image and using the uniform inverse bound. Hence spectral entries are measurable by bounded Borel functional calculus. Positive unbounded scalar integrals are obtained by increasing truncations.


## 1. Energy variation without a volume factor

Here and below $r(x)=|x|_\infty$, $E\in\mathbb R$, $\eta>0$. Put
\[
 A_x(E,\eta)=\frac{\eta}{\pi}\mathbb E|G(E+i\eta)_{xo}|^2,\quad
 N(E,\eta)=\sum_x A_x,\qquad T_m(E,\eta)=\sum_{r(x)>m}A_x .
\]
Thus $N=\mathbb E\Im G_{oo}/\pi\le W$ by A1 and $\Im G=\eta G^*G$. Write $\mathcal Q_m(\eta)=\int_{\mathbb R}T_m(E,\eta)\,dE$. Define for integer $r\ge1$
\[
 f_r(x)=\prod_{i=1}^2(1-|x_i|/r)_+,\qquad
 B(r,E,\eta)=N(E,\eta)-\sum_x f_r(x) A_x(E,\eta).
\]
In particular $T_r\le B$ and $0\le 1-f_r(x)\le 2r(x)/r$. A more useful compact cutoff is
\[
 b_r(j)=r^{-1}\sum_{h'=0}^{r-1}\mathbf1_{[-r,2r-1]}(j+h'),\quad
 l_r(x)=b_r(x_1)b_r(x_2),\quad
 H_r(E,\eta)=N-\sum_x l_r(x) A_x.
\]
It satisfies $T_{2r}\le H_r\le T_r$. The first cutoff is included to distinguish the cost of a long first moment near the origin. We use $H_r$ for the main estimate.

### Lemma 1. A differential inequality on every energy interval

For every integer $n\ge 2r$,
\[
 |\partial_E H_r(E,\eta)|\le \frac{(4n+2)W}{\lambda}
                           +\frac{7}{\eta}T_n(E,\eta).
 \tag{1}
\]
For $B$ one may replace $7$ by $3$. In particular the cost in the second term is independent of the number of sites retained. This strengthens the sum of separate entry estimates of [N2 §2](../../campaign6/proofs/N2.md).

**Proof.**

⟨1⟩1. Write $G=G(E+i\eta)$ in this proof. Differentiate the random quantity defining $H_r$ while increasing all $q_y$ in $B_{2n}$ at unit speed along with $E$. The derivative of $G$ is $G\chi_{B_{2n}^c}G$ by the bounded perturbation inverse formula. The derivative of the expectation in energy alone is the expectation of the combined derivative minus the expectation of the field derivatives. At fixed height the integrands and their derivatives are bounded by deterministic resolvent norm bounds, so differentiation and Gaussian integration by parts apply. The latter term in absolute value is bounded by
\[
 \lambda^{-2}\mathbb E\left[\frac{\Im G_{oo}}\pi
                       \left|\sum_{y\in B_{2n}}q_y\right|\right]
 \le (4n+2)W/\lambda.
\]
Indeed the random exterior quantity lies between zero and $\Im G_{oo}/\pi$. Conditional integration in the root gives at most $W$ without the root factor and at most $\sup_t |t|p(t)\le\lambda W$ with $|q_o|$. The remaining sum has mean absolute value at most $\lambda(4n+1)$ by its variance.

⟨1⟩2. The combined derivative of the expected total $N$ costs at most $T_n/\eta$. Use $\pi^{-1}\mathbb E |(G\chi_{B_{2n}^c}G)_{oo}|$ and Cauchy–Schwarz. The mean row and column squared tails at equal radius coincide by translation and reversal of the displacement in the sum. No sample symmetry is assumed.

⟨1⟩3. For a displacement multiplier $l$ write $G[l]_{xy}=l(x-y)G_{xy}$. The compensated derivative of the inner sum, after expectation, is
\[
 \frac{2\eta}{\pi}\Re\mathcal T\left(
     G[l_r]^* G[\mathbf1_{r(\cdot)>n}] G[\mathbf1_{r(\cdot)>2n}]
                              \right).
\]
Indeed the intermediate index $y$ has $r(y)>2n$ and the final $x$ has $r(x)<2r\le n$, so $r(x-y)>n$. The sharp tails are bounded covariant operators by subtraction of finitely many displacement diagonals. The sum in $y$ converges absolutely by the row and column bounds.

⟨2⟩1. We have $\|G[l_r]\|\le3/\eta$. The Fourier series of $b_r$ is a product of the interval sums of lengths $3r,r$ up to conjugation, divided by $r$. Its $L^1$ norm with normalized Haar measure is at most $\sqrt3$ by Parseval and Cauchy–Schwarz. The product over the coordinates costs at most three. Fourier inversion realizes the multiplier as an integral of unitary diagonal conjugations against this series. For $f_r$ the corresponding cost is one by using two intervals of equal length.

⟨2⟩2. Each remaining factor has $\mathcal T$-square norm at most $\pi T_n/\eta$, meaning $\mathcal T(C^*C)$ for that factor $C$. Tracial Cauchy–Schwarz and ⟨2⟩1 therefore bound the derivative in ⟨1⟩3 by $6T_n/\eta$, or $2T_n/\eta$ for $f_r$. QED by ⟨1⟩1–3.

### Lemma 2. A lower test directly on the imaginary part

Let $I$ be a bounded interval, $m>R\ge0$ integers, $A_{R,m}(I)=D_R(I)-D_m(I)$ and $I^\eta=I+[-\eta,\eta]$. Then
\[
 \int_{I^\eta} T_R(E,\eta)\,dE
 \ \ge\ \frac{A_{R,m}(I)}{2\pi}
          -\pi W^2 (2m+1)^2\eta |I^\eta|.
 \tag{2}
\]
Moreover for $\chi_m=\mathbf1_{B_m^c}$ and every Borel energy set $J'$,
\[
 \int_{\mathbb R}\frac{\eta}{\pi}\mathbb E
       \|\chi_m G(E+i\eta)\mathsf P_{J'}\delta_o\|^2\,dE
 =2\eta\int_0^\infty e^{-2\eta u}\mathbb E
             \|\chi_m U_u\mathsf P_{J'}\delta_o\|^2\,du .
 \tag{3}
\]

**Proof.**

⟨1⟩1. Write $Y=\Im G=(G-G^*)/(2i)$. For $x\ne o$ the expectation of $\det Y|_{\{o,x\}}$ is at most $\pi^2 W^2$. To check this version of the two-site estimate, minimize the $Y$-form on $\delta_o+c\delta_x$. Its minimum is the determinant divided by $Y_{xx}>0$. Taking $c=-G_{xo}/G_{xx}$ makes the resolvent vector vanish at $x$. Its remaining coordinates are the deleted resolvent column from $o$, by the rows outside $x$. Hence this trial form equals $\Im G^{(x)}_{oo}$ by $Y=\eta G^*G$. Condition first at $x$, integrating $Y_{xx}$ to at most $\pi W$ by the Schur denominator, then at $o$ on the deletion with the same bound. The Poisson denominator has positive width at least $\eta$ in both cases. This rederives the smooth determinant estimate used by [SCALES §1](../../campaign6/synthesis/SCALES.md).

⟨1⟩2. For the symmetric annulus in (2), its sum of $\mathbb E|G_{xo}|^2$ dominates the sum of $\mathbb E|Y_{xo}|^2$ by convexity, stationarity and reversal of displacements. At each site of the annulus use ⟨1⟩1 to bound the latter expectation below by $\mathbb E[Y_{xx}Y_{oo}]-\pi^2W^2$. In the product of positive spectral integrals retain just the common atoms in $I$. At each atom $t$ the product of projection diagonals dominates $|\mathsf P_{\{t\}}(x,o)|^2$ by positivity. Its coefficient, integrated over $[t-\eta,t+\eta]$ including the prefactor $\eta/\pi$, is at least $1/(2\pi)$ since each Poisson numerator divided by its denominator is at least $1/(2\eta)$. Tonelli and the annular identity in A1 give (2). Continuous mass cancels in $A_{R,m}$.

⟨1⟩3. The resolvent on the spectral subspace is the strong integral $i\int_0^\infty e^{iuE-\eta u}U_u\mathsf P_{J'}\,du$ by scalar spectral integration. Apply entrywise Plancherel with Lebesgue frequency and factor $1/(2\pi)$, then Tonelli. QED for (2)–(3) by ⟨1⟩1–3.


### Lemma 3. Uniform filter and separated-energy costs

For every integer $m\ge1$, Borel $J'$ and bounded Borel $g$ with $|g|\le\mathbf1_{J'}$,
\[
 \mathbb E\|\chi_{3m}g(K)\delta_o\|^2\le17D_m(J').
 \tag{4}
\]
In particular $\mathcal Q_{3m}\le17D_m(\mathbb R)$ at all heights. For a finite interval $V'$, $h'>0$, $V'^{h'}=V'+[-h',h']$,
\[
 \int_{V'} T_{3m}(E,\eta)dE
 \le 34D_m(V'^{h'})+
 \frac{34\eta |V'|}{\pi(h')^2}D_m(\mathbb R).
 \tag{5}
\]

**Proof.**

⟨1⟩1. We verify the filter argument of [FACTORISATION §7](../../campaign6/synthesis/FACTORISATION.md). In each field put $Y_{x,(y,t)}=\mathsf P_{\{t\}}(x,y)$ for atoms $t\in J'$ and $y\in\mathbb Z^2$. This gives a contraction from the label space to the plane since $YY^*=\mathsf P_{J'}\mathsf P_{\rm pp}$. Multiplying labels by $g(t)$ gives a contraction $D'$ with $Y D' Y^*=g(K)\mathsf P_{\rm pp}$. Sums involving atoms are measurable, for instance by enumerating atoms of a probability mixture of the site spectral measures with strictly positive summable weights of sum one. Quantiles at the countably many rational levels list all atoms, after discarding nonatoms and repetitions by the measurable singleton masses. Covariance of site products follows because label permutations have no effect on the sums.

⟨1⟩2. Form $Y'$ using multiplier $l_m(x-y)$ and $Y''$ using $\mathbf1_{r(x-y)\le m}$. As in Lemma 1, $\|Y'\|\le3$ by using phases at the sites and at the site coordinates of labels. The sharp truncation too is bounded for each $m$ by its finite Fourier series. Both discarded parts have expected squared root row norm at most $S=\sum_{r(x)>m}\Pi_{J'}(x,o)$ by Hermitian symmetry of each projection. Expand
\[
 Y D'Y^*=(Y-Y')D'Y^*+Y'D'(Y-Y'')^*+Y'D'(Y'')^* .
\]
The first term has expected squared root row norm at most $S$, hence the same bound on its column by translation. The second has expected squared root column norm at most $9S$ and the third has range at most $3m$ in displacement. In the field-averaged Hilbert norm the atomic tail costs at most $4\sqrt S$. The continuous part adds at most $\sqrt{D_m(J')-S}$ by spectral calculus. Squaring by Cauchy–Schwarz gives (4).

⟨1⟩3. Formula (3) and (4) give the full integral bound also with a spectral restriction. Split the column on $V'^{h'}$ and its complement at cost two on squares. On the first use that integral bound. On the second use (4) at each $E\in V'$ with the multiplier $h'(t-E-i\eta)^{-1}\mathbf1_{t\notin V'^{h'}}$, bounded by one. This proves (5). QED by ⟨1⟩1–3.

### Theorem 4. A distant tail forced by a narrow atomic annulus

Let $R\ge4$ be an integer, $b>0$, $m_0\ge2$ an integer, $0<d\le W$. Suppose for some interval $I$ of length at most $b$,
\[
 D_R(I)-D_{m_0 R}(I)\ge db .
 \tag{6}
\]
Write $r=\lfloor R/2\rfloor$, $c=d/(12\pi)$,
$\gamma=d/(108\pi^2 W^2m_0^2)$ and take **any**
$0<\eta\le\min(b,\gamma R^{-2})$. Put $Q=\mathcal Q_r(\eta)$. Then
\[
 Q\ge 3cb,\qquad
 n\ge2r,\quad nQ\le c^2\lambda/(48W)
 \quad\Longrightarrow\quad
 \mathcal Q_n(\eta)\ge c\eta/28
 \tag{7}
\]
for integer $n$. Thus if $Q$ is small enough, the signal also forces transport at distance proportional to $1/Q$. Nothing in (6) requires full mass, a prescribed centre, regularity, reality or a phase limit.

**Proof.**

⟨1⟩1. By (2), $(2m_0R+1)^2\le9m_0^2R^2$, $|I^\eta|\le3b$ and the choice of $\gamma$,
\[
 \int_{I^\eta}H_r(E,\eta)dE\ge db/(4\pi)=3cb.
\]
Use $2r\le R$ and $H_r\ge T_{2r}$. Hence $Q\ge3cb$ and there is a point $E_0$ of this interval with $H_r(E_0,\eta)\ge c$ by continuity (endpoints may be included).

⟨1⟩2. In either direction from that point, some $E_1$ within distance $2Q/c$ has $H_r(E_1,\eta)\le c/2$ by the integral bound. The integrated Gaussian term of (1) is at most $12nWQ/(c\lambda)\le c/4$. The variation is at least $c/2$, so the integral of $T_n$ on that very segment is at least $c\eta/28$. This implies (7). QED by ⟨1⟩1–2.

### Corollary 5. Exponent restrictions, including the equality case

Suppose along an unbounded sequence of integral $R$ that (6) holds with fixed $m_0,d$ and $b=B_0R^{-a}$, $0<a<2$, $B_0>0$. Assume $D_j(\mathbb R)\le C j^{-a}$ for all integers $j\ge1$, $C\ge1$.

1. Necessarily $a\le\sqrt2$. If for a fixed finite nonempty set $\mathcal E$ one also has
\[
 \lim_{L\to\infty}\limsup_{j\to\infty}
 j^aD_j(\{\operatorname{dist}(E,\mathcal E)>L j^{-a}\})=0,
 \tag{8}
\]
then **$a<\sqrt2$**.
2. If for some $q>a$ the instantaneous Euclidean moment satisfies
$m_q(u/J)\le C_q(1+u^{(q-a)/2})$ for all $u\ge0$, then
\[
                  a\le (q+2)/(q+1).
 \tag{9}
\]
In particular the proposed second-moment law requires $a\le4/3$ and the whole proposed upper moment hierarchy requires $a\le1$. These restrictions concern a narrow annulus as specified in (6). The power laws for the unfiltered channel alone do not include (6).

**Proof.**

⟨1⟩1. For $a\le1$ the assertions hold directly. Otherwise choose $\eta=\gamma R^{-2}$ for sufficiently large $R$. Lemma 3 gives $Q\le C'R^{-a}$ with $C'=17\cdot 12^a C$ using $\lfloor r/3\rfloor\ge R/12$ for all $R\ge24$. Set $\alpha=c^2\lambda/(96W C')$ and $n=\lfloor\alpha R^a\rfloor$. Eventually $n\ge 2r$ and $\lfloor n/3\rfloor\ge\alpha R^a/6$. Thus (7) and (4) give
\[
 c\gamma R^{-2}/28\ \le\ \mathcal Q_n(\eta)
       \ \le\ 17 C (6/\alpha)^a R^{-a^2}.
\]
This excludes $a>\sqrt2$.

⟨1⟩2. At equality the segment in the proof of (7) can be kept away from the finite set. Put $\delta=3c/(8W|\mathcal E|)$. Removing all $\delta b$ neighbourhoods of its points from $I^\eta$ costs at most $3cb/4$ in the integral of $H_r$, since $N\le W$. The remaining integral exceeds $(c/2)3b$, so choose $E_0$ there with $H_r\ge c/2$. Use the direction away from the nearest point of $\mathcal E$ and length $4Q/c$. For all sufficiently large $R$ the whole segment $V'$ stays at distance at least $\delta b$ from the set. Indeed its length tends to zero and the distinct points have a positive minimum separation if there is more than one. There is a point with $H_r\le c/4$ in the segment. Use $n=\lfloor\alpha R^a/4\rfloor$ so that the Gaussian cost is at most $24 nWQ/(c\lambda)\le c/8$. Thus $\int_{V'} T_n\ge c\eta/56$.

⟨2⟩1. Apply (5) with $m=\lfloor n/3\rfloor$, $h'=\delta b/2$. The set $V'^{h'}$ has distance at least $\delta b/2$ from $\mathcal E$, and $b m^a\to\infty$ since $a>1$. By first taking the upper limit along the sequence at fixed $L$ in (8) and then increasing $L$, its cost $D_m(V'^{h'})=o(m^{-a})=o(R^{-2})$ at equality. The second term of (5), divided by $\eta$, tends to zero by $|V'|\le4C'R^{-a}/c$ and $m^{-a}/b\to0$. This contradicts the segment bound.

⟨1⟩3. For (9) use the original $n$ in ⟨1⟩1. Markov's inequality and (3), writing $\beta=(q-a)/2$, give
\[
 \mathcal Q_n(\eta)\le C_q n^{-q}
        (1+\Gamma(1+\beta)(2\eta)^{-\beta}).
\]
Since $n\ge \alpha R^a/2$ eventually, the upper bound is at most
$C_q(2/\alpha)^q[1+\Gamma(1+\beta)(2\gamma)^{-\beta}] R^{q-a-aq}$.
Comparing with (7) yields (9). Let $q$ grow for the hierarchy. QED by ⟨1⟩1–3.

**Annulus implication used below.** If (8) holds with $0<a<2$ and $\limsup_R R^a D_R(\mathbb R)>0$, it supplies (6) on a sequence, with the power upper in Corollary 5.

⟨1⟩1. (8) at a single sufficiently large $L$ with outside scaled cost at most one eventually gives the power upper with eventual constant $1+2W L|\mathcal E|$ by A1, hence full mass by A15. Enlarge $C$ for the finitely many remaining radii.

⟨1⟩2. Choose $d_0>0$ with $R^aD_R(\mathbb R)\ge d_0$ along a sequence, increase $L$ to make the outside cost at most $d_0/4$ eventually, and take integer $m_0\ge2$ with $C m_0^{-a}\le d_0/4$. The annular difference in the union is at least $(d_0/2)R^{-a}$, so one interval works with $B_0=2L$ and $d=d_0/(4L|\mathcal E|)$. QED by ⟨1⟩1–2. No claim that all four windows contribute is made.


## 2. Boundary values, both zero-one tests and local fingerprints

This section checks [M1 §§2–3](../../campaign6/proofs/M1.md) and [the penalised test](../../../../docs/finite-window-tests.md) independently. The screening argument below uses one commutator without an exponential weight. A finite-block argument for the probes allows a nonzero limiting imaginary part.

### Theorem 6. Entrywise limits and the imaginary alternative

For each fixed $e\in\mathbb R$ the entries of $G(e+i\eta)$ on any fixed induced deletion, including the plane, converge in probability as $\eta\downarrow0$ to finite complex random variables. Denote the matrix by $G^+$ and its operator imaginary part on finite blocks by $J^+$. It is positive semidefinite. On the plane either it is identically zero almost surely or every diagonal is strictly positive almost surely. This does not claim existence as a bounded operator on the plane.

**Proof.**

⟨1⟩1. Fix a nonzero finite vector $v$ supported through radius $k$, and let $P_v=vv^*$. For $s>0$ put
\[
 Y_s=\frac{1+i v^*G(e+is)v}{1-i v^*G(e+is)v}
     =1+2i v^*(K-e-is-iP_v)^{-1}v .
\]
This follows by the rank-one inverse formula. The first fraction has modulus at most one by the sign of the imaginary part. For $r'>0$, $m\ge 8(k+1)$ and $d'=r'\mathbf1_{B_m}$ restricted to retained sites define
\[
 S_{d'}F(q)=\int F(q+t d')\,\frac{dt}{\pi(1+t^2)}.
\]
Then
\[
                 \|S_{d'}Y_s-Y_{s+r'}\|_\infty\le 8/(mr').
 \tag{10}
\]

⟨2⟩1. As a function of $t$ in the closed lower half-plane, the shifted fraction is continuous, bounded by one and holomorphic in the interior. Indeed the shifted denominator operator has imaginary part at most $-s$, its adjoint the reversed bound. The closed range and zero adjoint kernel imply surjectivity, and the bounded perturbation inverse formula gives holomorphy. The same applies with the additional $-iP_v$. The disk mean with $t=-i(1+z)/(1-z)$ and bounded convergence to the boundary evaluates the integral at $t=-i$. Only $z=1$ lacks a required boundary value and the angular measure pushes to the displayed Cauchy law.

⟨2⟩2. Write $C_j=(K-e-iD_j-iP_v)^{-1}$ where $D_1=s+\operatorname{diag}d'$ and $D_2=s+r'$ are multiplication operators. For $w=C_jv$ or $C_j^*v$, the imaginary-part identity gives
$\|D_j^{1/2}w\|^2\le |v^*w|-|v^*w|^2\le1/4$.
Use a diagonal cutoff $\chi$ equal to one through radius $m/2$ and zero from $3m/4$, linear in between. In $C_1^{-1}\chi-\chi C_2^{-1}$ only the hopping commutator remains, of norm at most $16/m$ by absolute row and column sums. Both ends are in $B_m$. Sandwich by $v^* C_1$ and $C_2v$, each restricted vector of norm at most $1/(2\sqrt{r'})$, and multiply by two. This yields (10).

⟨1⟩2. On the countable product a bounded sequence has a weak-star subsequence in $L^\infty$ by diagonal extraction on dense $L^1$ tests and duality. Take such a limit $Y$ along $s_j\downarrow0$. At fixed $d'$, $S_{d'}$ preserves weak-star convergence. Indeed for a finite shift $u'$ the translated law has density
\[
 R_{u'}(q)=\exp((u'\cdot q-\|u'\|^2/2)/\lambda^2),\qquad
 \|R_{u'}\|_2=\exp(\|u'\|^2/(2\lambda^2)).
\]
The translated preadjoint test is $R_{u'}(q)g(q-u')$, of unchanged $L^1$ norm, so its Cauchy mixture is integrable. Passage in (10), with the other term converging at positive height by the resolvent identity, gives $\|S_{d'}Y-Y_{r'}\|_\infty\le8/(mr')$.

⟨2⟩1. At fixed $L\ge1$ put $m=\lceil L/r'\rceil$, $0<r'\le1$, so $\|d'\|\le2L+3$ and every coordinate tends to zero. For any continuous cylinder $a'$ of modulus at most one, the translated values converge pointwise at fixed $t$. Approximate $Y$ by such $a'$ in product $L^2$, possible by cylinder density, finite-dimensional regularity and projection to the unit disk. For $T'>0$ split the Cauchy integral at $|t|=T'$. Cauchy–Schwarz with the preceding density gives
\[
 \limsup_{r'\downarrow0}\|S_{d'}Y-Y\|_1\le
 (1+\exp((T')^2(2L+3)^2/(2\lambda^2)))\|Y-a'\|_2+4/(\pi T').
\]
Send the approximation error to zero, then $T'$ to infinity. Boundedness gives $L^2$ convergence. The remaining error in (10) is at most $8/L$. Send $L$ to infinity. Thus $Y_s$ converges strongly through all heights.

⟨1⟩3. To invert the transform, condition on the exterior of $\operatorname{supp}v$ and on its centered site differences. On this set of size $j$ the compression of the original resolvent has form $(tI-Z)^{-1}$ where $t$ is the independent mean Gaussian of standard deviation $\delta=\lambda/\sqrt j$ and $\Im Z\ge s I$, by Schur complementation. Put $h'(t)=v^*(tI-Z)^{-1}v$. The real part of $\sqrt{-i h'(t)}$ with the principal branch is harmonic below the line, dominates $\sqrt{|h'(t)|/2}$ at real $t$, and at $-i\delta$ is at most $\|v\|/\sqrt\delta$. The disk mean as above, scaled by $\delta$, gives a Cauchy average bound on $\sqrt{|h'|}$. The Gaussian density is at most twice that Cauchy density, since $\sqrt{\pi/2}(1+y^2)e^{-y^2/2}\le2$. Thus $\mathbb E\sqrt{|h'|}\le4\|v\|/\sqrt\delta$, uniformly in $s$. Along an almost surely converging subsequence Fatou excludes $Y=-1$ on a set of positive probability by $1+Y_s=2/(1-i h')$. The inverse is continuous elsewhere. Polarize with site vectors, their sums and sums with coefficient $i$ to recover both orders of each entry. Positivity on finite blocks passes to the limit. Use a countable intersection for the sites.

⟨1⟩4. On the plane every limiting entry $G^+_{xy}$ is nonzero almost surely. Take a fixed square containing a shortest path from $x$ to $y$ strictly in its interior. Elimination of the exterior at positive height gives a finite inverse with the interior diagonal variables and a boundary correction independent of them. The correction converges in probability by the deletion result, since the coupling has finite support. Its limiting determinant in the inverse denominator has full diagonal monomial coefficient one. Nonzero complex polynomials vanish on a null set of real inputs by induction and Fubini. Thus inversion is legitimate at almost every sample. For any fixed finite boundary correction send all off-path potentials to a common value tending to $+\infty$ and take path potentials $e+10$. The off-path inverse tends to zero by the finite Neumann series estimate for a large scalar plus a fixed matrix. The chordless path remains invertible, and its end-to-end entry has numerator the nonzero product of its successive bonds up to sign by cofactor expansion. This applies also to a singleton with empty product one. Hence the numerator is a nonzero polynomial too.

⟨1⟩5. For $C=G^+$, resample one site $y$ with real change $t$ and put $D'=1-t C_{\cdot y}\delta_y^*/(1+t C_{yy})$ on any finite block containing $y$. The updated entries are $C'=D'C$ by the nonreal inverse identity and joint convergence in probability of old and new fields. The denominator is nonzero for almost every fresh variable. Subtract the adjoint, multiplying by $1+t C\delta_y\delta_y^*$ and its adjoint to verify $J'=D'J^+(D')^*$. If $J^+_{yy}>0$, then $J'_{yy}>0$. If $J^+_{xx}=0$ its row vanishes by positivity and $J'_{xx}=|t C_{xy}/(1+t C_{yy})|^2J^+_{yy}>0$ almost surely on that event. If $J^+_{xx}>0$, the numerator after multiplying by $|1+t C_{yy}|^2$ is a polynomial with positive constant term and vanishes only on a null set. The event $J^+_{yy}>0$ is unchanged by resampling. Since the new field has the original law, no positive diagonal can coexist with a zero one, by countability. The event all diagonals vanish is translation invariant modulo null sets by uniqueness of the probability limit. Its variance is zero by approximating the indicator in $L^1$ by bounded cylinder functions and translating each approximant to disjoint coordinates. QED by ⟨1⟩1–5.

### Theorem 7. A single finite-size test on compact energy sets

Delete $o$, write $D=K^{(o)}-e$, let $b_o=A_\phi(\cdot,o)$ on the deletion, and put
\[
 L_\eta=1+\|(D-i\eta)^{-1}b_o\|^2,\quad
 \zeta_\eta=e+i\eta+b_o^*(D-i\eta)^{-1}b_o,\quad
 Z_m=1+\min_{\operatorname{supp}v\subset B_m\setminus\{o\}}
                 \{\|v\|^2+m^2\|Dv-b_o\|^2\}.
\]
The residual is on the entire deletion. Write $\widehat{\Pr}$ for the exterior law. For every $m\ge1$,
\[
 L_{1/m}\le Z_m\le 25 L_{1/m}.
 \tag{11}
\]
At each $e$, exactly one of the following holds.

* $L_0=\lim_{\eta\downarrow0}L_\eta$ is finite almost surely (finite branch).
* $L_0=\infty$ almost surely and $\Im\zeta_\eta\to0$ in probability (desired branch).
* $\Im\zeta_\eta\to Y>0$ in probability with $Y$ finite and strictly positive almost surely (positive branch).

In fact **on any compact set $S$ contained in the desired branch**, for every integer $k\ge2$ there exists $m_*(k,S)>k^2$ such that
\[
 \inf_{e\in S}\widehat{\Pr}(k<Z_m(e)<m/k)>1-1/k
 \qquad(m\ge m_*(k,S)).
 \tag{12}
\]
Conversely even one such size per $k,e$ implies the desired branch there. The same common size at fixed $k$ eventually covers any nested compact supersets with intersection $S$. No claim of a known onset is made.

**Proof.**

⟨1⟩1. Unrestricted minimization by spectral calculus gives value $L_{1/m}$ with trial vector $D(D^2+m^{-2})^{-1}b_o$ in the domain. For an upper bound multiply that minimizer by $(1-(r(x)-1)/m)_+$, which preserves $b_o$ and has commutator norm at most $4/m$. If the original norm and scaled residual are $a',c'$, the new cost is bounded by $1+(a')^2+(c'+4a')^2\le25(1+(a')^2+(c')^2)$. This proves (11). The finite minimum is continuous in the sites and energy by positive definite matrix inversion.

⟨1⟩2. The Schur identity gives $G_{oo}=(q_o-\zeta_\eta)^{-1}$ and $\Im\zeta_\eta=\eta L_\eta$. By Theorem 6 the centre has a finite probability limit $\zeta_0$, independent of $q_o$, and the limiting denominator is nonzero almost surely by the continuous root law. Thus $\Im\zeta_0$ obeys the stated zero-one alternative. On the full and deleted spaces $e$ is almost surely not an eigenvalue by integrating the imaginary resolvent at each site to at most $\pi W$ and multiplying by height before passing to the singleton. Spectral inversion gives $L_0<\infty$ precisely when $Dw=b_o$ has a domain solution. This is equivalent almost surely to $\delta_o\in\operatorname{Ran}(K-e)$, hence $\int |t-e|^{-2}\mu_o(dt)<\infty$. Indeed the full solution must have nonzero root value by injectivity of $D$ and division gives the deleted equation. Conversely $(1,w)/(q_o-e-b_o^*w)$ solves the full equation almost surely, by conditional integration. In each spectral inversion the domain follows from $t/(t-e)=1+e/(t-e)$.

⟨2⟩1. Resampling any one exterior coordinate preserves the solvability event almost surely. At fixed remaining field use the solution set of all rows except that coordinate $y$, independent of $q_y$. Its image under $w\mapsto(w_y,(Dw)_y-q_y w_y-(b_o)_y)$ is empty or a complex affine subspace of $\mathbb C^2$. The remaining row asks that it intersect $v=-q_y u$ in these two coordinates $(u,v)$. A point off the origin works at most once, a line avoiding zero works except possibly in its parallel direction, and a set containing zero works always. The event is measurable by the monotone limit defining $L_0$. Fubini and the Gaussian law give the resampling assertion. Replacing finitely many coordinates in succession gives an equal indicator independent of their original values, hence independence of every cylinder and of itself. This proves the alternatives.

⟨1⟩3. We need uniformity for the upper cutoff. For the bounded transform $Y_s$ of Theorem 6 the joint weak continuity statement is
\[
 e_j\to e,\quad s_j\downarrow0
 \quad\Longrightarrow\quad
 Y_{s_j}(e_j)\longrightarrow Y_0(e)\quad\text{weak-star}.
 \tag{13}
\]
Take any extracted weak-star limit $Y'$. At fixed $r',m$ the estimate (10) passes to $Y'$ and $Y_{r'}(e)$, since the latter comparison is continuous in energy and height away from zero. The same escaping-translation argument in Theorem 6 ⟨1⟩2 yields $Y'=Y_0(e)$ in $L^2$. Every subsequence has this limit. If the root diagonal limit at $e$ is real, then $|Y_0(e)|=1$ for $v=\delta_o$ and expanding the squared $L^2$ distance upgrades (13) to strong convergence. The inverse formula then gives $\Im\zeta_{s_j}(e_j)\to0$ in probability, since the limiting $G^+_{oo}(e)$ is nonzero. This argument allows arbitrary positive heights tending to zero, by subsequences.

⟨1⟩4. If $e_j\to e$ in the desired branch and $m_j\to\infty$, then for each fixed $s>0$ eventually $L_{1/m_j}(e_j)\ge L_s(e_j)\to L_s(e)$ almost surely by norm continuity. Taking $s\downarrow0$ along a countable sequence proves divergence almost surely. By ⟨1⟩3, (11) also gives $Z_{m_j}(e_j)/m_j\to0$ in probability. Compactness proves (12) by contradiction. In the finite branch $\widehat{\Pr}(Z_m>k)\le\widehat{\Pr}(25L_0>k)\to0$ uniformly in $m$. In the positive branch any $m_k>k^2$ gives $\widehat{\Pr}(Z_{m_k}/m_k<1/k)\to0$ by (11) and ⟨1⟩2. Finally the strict probability test defines an open set at fixed $k,m$ by Fatou and continuity. The one open set containing $S$ contains the nested compact supersets eventually, by subsequence compactness. QED by ⟨1⟩1–4.


### Theorem 8. Ordinary fingerprints exist at every energy

For every fixed Hermitian local $A$ the expectation $\mathbb E\operatorname{Tr}(A\mathsf P_{dt})$ has a continuous density $s_A(e)$ on the real line. The ordinary spectral functional of the conjecture exists at each prescribed $e$, on **all three branches**, and is
\[
 f_e(A)=s_A(e)/s_{P_o}(e).
\]
It is strictly positive on nonzero positive local probes, normalized at every site and satisfies $|f_e(A)|\le\sum_{x,y}|A_{xy}|$. An explicit lower bound for $A=vv^*$ with $\|v\|=1$ is as follows. Let $S$ consist of the support and all its nearest neighbours, $j=|S|$, $\delta=\lambda/\sqrt j$, $D_*=|e|+7$, $l=2D_*$ and $p_\delta$ the centered Gaussian density of standard deviation $\delta$. Then
\[
           s_{vv^*}(e)\ge \frac{3p_\delta(l)}{4D_*^2}.
 \tag{14}
\]

**Proof.**

⟨1⟩1. On $S$ condition on the exterior and on centered differences as in Theorem 6. Write $G|_S=(tI-Z)^{-1}$ for the compression and $t$ for the common Gaussian mean. For each fixed $e$ the random $Z$ converges in probability to a finite matrix $Z_0$ with nonnegative imaginary part as $\eta\downarrow0$, by the exterior version of Theorem 6. In the conditional integral for the mean resolvent shift $t$ to $t-i$. This is legitimate by integration around rectangles in the lower half-plane, the inverse bound $1/\eta$ there and Gaussian decay on the vertical sides. The shifted inverse norm is at most one, and the shifted density has absolute integral $\exp(1/(2\delta^2))$. Thus the conditional Poisson density
\[
 h_\eta(e)=\frac1\pi\Im\int p_\delta(t-i)
                   v^*((t-i)I-Z)^{-1}v\,dt
\]
converges in probability to the same expression with $Z_0$. The deterministic integral is continuous on matrices with nonnegative imaginary part by dominated convergence. Uniform boundedness gives existence of the averaged limit, denoted $s_{vv^*}(e)$. On the real line before contour shifting the conditional measure
\[
                 \frac{1}{\pi}\Im v^*(tI-Z)^{-1}v\,dt
\]
has mass one. Indeed its Cauchy convolution at scale $a'>0$ and center zero is $\pi^{-1}\Im v^*(-ia'I-Z)^{-1}v$ by the disk mean. Multiply by $\pi a'$ and use monotone convergence as $a'\to\infty$ and the finite-matrix inverse expansion. Thus $h_\eta\le p_\delta(0)$.

⟨1⟩2. The averaged limit is continuous even though Theorem 6 does not claim strong continuity in $e$. To see this, for $z$ in the unit disk put $g(z)=-i(z-1)/(z+1)$, the inverse of the Cayley transform used above. For $0<\alpha'<1$, $g(\alpha' z)$ is a uniform limit of polynomials in $z$ on the closed disk. All positive integer powers of the transform satisfy (13) with their corresponding powers at the limit. In fact the disk evaluation of ⟨2⟩1 of Theorem 6 applies to the power as well and the screening error (10) is multiplied by at most the degree by telescoping. Its limit at fixed $e$ is already known by strong convergence. Thus $\mathbb E g(\alpha'Y_{s_j}(e_j))\to\mathbb E g(\alpha'Y_0(e))$ under the sequences in (13).

⟨2⟩1. Removing $\alpha'$ must be justified on **averages**, since a real boundary value may lose the entire imaginary part. Use the same common shift $t-i$ as in ⟨1⟩1 before removing it. At a positive height $g(\alpha'Y_s)$ is holomorphic in the lower half-plane of $t$, bounded by $(1+\alpha')/(1-\alpha')$. At the shifted arguments $h'=v^*((t-i)I-Z)^{-1}v$ has modulus at most one and nonnegative imaginary part. There $|1+Y_s|=2/|1-i h'|\ge1$, so for $\alpha'\ge1/2$,
\[
 |g(\alpha'Y_s)-h'|\le4(1-\alpha').
\]
The shifted density cost is $\exp(1/(2\delta^2))$. Hence uniformly in $E\in\mathbb R,s>0$ the averaged original resolvent differs from the averaged truncated inverse by at most $4(1-\alpha')\exp(1/(2\delta^2))$. Apply this bound both on the varying sequence of ⟨1⟩2 and at fixed $e$ before taking height to zero, then let $\alpha'\uparrow1$. This gives the joint limit at $(e,0)$ of the averaged resolvent. For a varying sequence of real boundary points choose a positive height $<1/j'$ at its $j'$th point attaining an error below $1/j'$ to the fixed-point limit. The joint limit proves continuity.

⟨1⟩3. Test the positive-height Poisson densities against continuous compactly supported functions. Dominated convergence using $p_\delta(0)$ and Poisson approximation on finite measures identify the limiting density with that of the averaged spectral measure. Polarization and finite linearity give the same conclusion for all probes.

⟨1⟩4. Let $0<\eta\le1$. For $C=-iI-Z$ and $Y'=-\Im C\ge I$ one has $\Im C^{-1}=C^{-1}Y'(C^{-1})^*$. Its inverse form on $v$ is at most $\|Cv\|^2$. By Cauchy–Schwarz, $\Im v^* C^{-1}v\ge1/\|Cv\|^2$. The exterior Schur correction annihilates $v$ because all its neighbours belong to $S$. The remaining deterministic part of $Cv$ is $(-A_{\phi,S}-e-i(1+\eta))v$ and the centered diagonal has mean zero and variance at most $\lambda^2$ per entry. Hence $\mathbb E\|Cv\|^2\le(|e|+4)^2+4+\lambda^2\le D_*^2$. The mass-one measure in ⟨1⟩1 integrates $(1+t^2)^{-1}$ to $\Im v^* C^{-1}v$, whose expectation is at least $D_*^{-2}$ by Jensen. The part outside $[-l,l]$ costs at most $1/(4D_*^2)$. The expected mass inside is at least $3/(4D_*^2)$. Multiply by $p_\delta(l)$ and send the height to zero to get (14).

⟨1⟩5. Stationarity gives identical site densities. Positivity on finite blocks and two-site Cauchy–Schwarz after normalization give the entry bound. Continuity and a positive denominator identify every ratio by shrinking intervals, even arbitrary positive-length Borel subsets of intervals shrinking to $e$. QED by ⟨1⟩1–5.

## 3. Testing the branches using positive transport

### Theorem 9. An unconditional local obstruction and a two-sided transfer

Fix $e$. Define the bounded reflection loss
\[
 d_e(\eta)=\mathbb E[1-|Y_\eta|^2],\qquad v=\delta_o
\]
with Theorem 6's convention. Its limit $d_e(0)$ exists. It is positive exactly in the positive branch. There put $d'=d_e(0)$ and $r=\lfloor\sqrt{d'/(1600\pi W\eta)}\rfloor$. For all sufficiently small $\eta$ we have
\[
 H_r(e,\eta)\ge d'/(16\pi).
 \tag{15}
\]
In the finite branch $H_r(e,\eta)\to0$ along every joint sequence $r\to\infty$, $\eta\to0$. Consequently the following tests apply.

1. For constants $C\ge1,\ a>\sqrt2$, if $D_j(\mathbb R)\le Cj^{-a}$ for all $j\ge1$, the boundary is real at every prescribed energy. The same holds at $a=\sqrt2$ under (8). This assertion alone does not force the desired branch.
2. Suppose (6) holds along some sequence $R\to\infty$ with fixed $m_0,d$, $b=b_R\to0$, $I\subset[e-B'b,e+B'b]$ for fixed $B'\ge1$, and $0<\eta_R\le\min(b,\gamma R^{-2})$. Suppose there are integers $n_R\to\infty$ such that
\[
 \frac{(4n_R+2)W}{\lambda}(B'+1)b+
       \frac7{\eta_R}\int_{e-(B'+1)b}^{e+(B'+1)b}
                              T_{n_R}(E,\eta_R)\,dE
              \le d/(24\pi)
 \tag{16}
\]
along this sequence. Then $L_0=\infty$ almost surely at $e$. This step needs no assumption on $d_e(0)$.

**Proof.**

⟨1⟩1. By Theorem 6 and bounded convergence in probability the loss converges, with the classification following from $1-|Y_\eta|^2=4\Im G_{oo}/|1-iG_{oo}|^2$. For $C_\eta=(K-e-i\eta-iP_o)^{-1}$ and $h=C_\eta\delta_o$,
\[
 d_e(\eta)=4\eta\mathbb E\|h\|^2,\quad
 |h_x|\le|G_{xo}|,\quad
 \mathbb E|h_x|^2\le\mathbb E\Im(C_\eta)_{xx}\le\pi W.
\]
Use the rank-one formula, $\Im C_\eta=C_\eta(\eta+P_o)C_\eta^*$, and the Schur denominator at $x$ with the other absorptions retained, of width at least $\eta$. At sufficiently small height $r\ge1$, $d_e(\eta)\ge d'/2$ and the cost in $B_{2r}$ is at most $4\eta(4r+1)^2\pi W\le d'/16$. Thus $4\pi H_r\ge d'/4$, giving (15).

⟨1⟩2. On the finite branch $w_\eta=(1,(D-i\eta)^{-1}b_o)$ converges in Hilbert norm to $w_0=(1,D^{-1}b_o)$ almost surely by dominated spectral convergence. Conditioning in $G\delta_o=w_\eta/(q_o-\zeta_\eta)$ gives
\[
 A_x(e,\eta)=\widehat{\mathbb E}\left[
    \frac{|w_\eta(x)|^2}{L_\eta}
    (p*\mathcal P_{\eta L_\eta})(\Re\zeta_\eta)\right],\qquad
 \mathcal P_y(t)=\frac{y}{\pi(t^2+y^2)} .
\]
The density factor is bounded by $W$. Therefore the exterior sum tends to zero by strong convergence and dominated convergence on the exterior. Since $H_r\le T_r$, this proves the second claim. Conversely (6) gives $H_{\lfloor\min(R,n_R)/2\rfloor}\ge d/(12\pi)$ somewhere in $I^{\eta_R}$ by (2) and $H_j\ge T_R$ when $2j\le R$. Integrate (1) back to $e$ and use (16). The surviving lower bound $d/(24\pi)$ precludes the finite branch by this step.

⟨1⟩3. To exclude the positive branch under the first test use (15) with $\eta=d'/(1600\pi W r^2)$ for integer $r\to\infty$ and write $c'=d'/(16\pi)$. We have $\mathcal Q_r\le C''r^{-a}$ with $C''=17\cdot6^a C$ when $r\ge6$ by Lemma 3. Thus there is a point in $[e,e+B''r^{-a}]$ with $H_r\le c'/2$ where $B''=4 C''/c'$. We will control the entire difference to this point.

⟨2⟩1. Partition that one-sided interval, excluding $e$, into pieces $V_j=[e+t_j/2,e+t_j]$, $t_j=B''r^{-a}2^{-j}$ for $j\ge0$. Use a different integer
\[
 n_j=\lfloor\epsilon r^a2^{j/2}\rfloor,\qquad
 \epsilon=\frac{c'\lambda(1-2^{-1/2})}{48WB''}.
\]
Eventually $n_j\ge2r$ and $\lfloor n_j/3\rfloor\ge(\epsilon/6)r^a2^{j/2}$ for every $j$. Sum (1) over these pieces. The total Gaussian cost is at most $6W\epsilon B''/(\lambda(1-2^{-1/2}))=c'/8$. At fixed $r,\eta$ the function is continuously differentiable by dominated resolvent differentiation, so the countable partition controls the whole variation to the endpoint.

⟨2⟩2. For the other cost we have
\[
 \eta^{-1}\int_{V_j}T_{n_j}
 \le (1600\pi W/d')17C(6/\epsilon)^a\,r^{2-a^2}2^{-ja/2}.
\]
For $a>\sqrt2$ this gives a vanishing sum. At equality it gives a summable majorant. At each fixed $j$ apply (5) with $h'=t_j/4$, $m=\lfloor n_j/3\rfloor$. For large $r$ the enlarged interval is at distance at least $t_j/4$ from any member of the finite set in (8), whether or not $e$ belongs to that set. As $t_jm^a\to\infty$, (8) gives $D_m(V_j^{h'})=o(r^{-2})$ by the ordered limits of Corollary 5. The remaining term in (5) divided by $\eta$ is at most $272 C m^{-a}/(\pi t_j)\to0$. Summable domination gives a vanishing sum also in this case. Thus the variation is eventually smaller than $c'/2$, a contradiction. QED by ⟨1⟩1–3.

**Limitation.** The two tests cannot simply be combined to prove the conjecture. The narrow annulus at high exponents already contradicts the required tail control in Corollary 5. At the proposed small exponents one may take $n_R$ as small as needed, but taking $n_R$ of order $1/b$ still leaves the integrated exterior term divided by the much smaller height. The transfer addresses the [J1](../../campaign6/proofs/J1.md) imaginary obstruction and [J2](../../campaign6/proofs/J2.md) finite-column obstruction separately. It evaluates the actual deterministic energy before any small-height limit. The annulus in [N1](../../campaign6/proofs/N1.md) is handled here by direct positivity of the imaginary matrix in (2), and the entrywise estimate of [N2](../../campaign6/proofs/N2.md) by (1). Neither the tuned-column norm nor an averaged transport lower has been identified with an inverse moment in the untuned sample.


## 4. A moving square rules out jumps in time

A weak time limit need not come with a continuous candidate profile. The following test uses curvature of the trajectory $R\sqrt s$ and positivity in temporal frequency. It works before choosing any profile. It also works for a single coordinate, which will let us treat the Euclidean coefficient without assuming angular isotropy.

For a fixed Borel set $I$ (allowed to depend on $R$ in the estimates), let
\[
 p_x^I(u)=\mathbb E|(U_u\mathsf P_I)_{xo}|^2,\quad
 N_I=\mathcal T(\mathsf P_I),\qquad
 p^I(r,u)=\sum_{Z(x)>r}p_x^I(u).
\]
Here $Z(x)$ denotes either $|x|_\infty$ or $|x_1|$. Use $p^{\rm all}$ for $I=\mathbb R$. In bounds involving $D_j$ its square convention never changes.

### Theorem 10. A uniform estimate on moving shells

Fix $0<l<h'<\infty$ and $0<v_0\le v_1<\infty$. Put $B_0'=1+h'+32(h')^{3/4}/\sqrt{v_0}$. For $v_0\le v\le v_1$, $R\ge1$, $0<\epsilon<\min(1,v_0\sqrt l/2)$,
\[
 \int_l^{h'}\sum_{|Z(x)/R-v\sqrt s|\le\epsilon}
                    p_x^I(sR^2)\,ds
       \le 128 B_0'\sqrt\epsilon\, N_I .
 \tag{17}
\]
Suppose $0<a<2$ and $D_j(\mathbb R)\le Cj^{-a}$ for integers $j\ge1$, $C\ge1$. There are two ways to get a vanishing bound after multiplication by $R^a$.

* For $0<a<1/2$ one may bound the scaled left side by
\[
 \frac{4096\, B_0' 2^a C}{(2-a)(1/2-a)}
                 \epsilon^{1/2-a}
 \tag{18}
\]
without energy tightness.
* For every $0<a<2$ under (8) the scaled left side tends to zero in the ordered upper limits $R\to\infty$, $\epsilon\downarrow0$, uniformly in $v,I$. This includes the unfiltered column. The power bound then follows from (8) as above.

**Proof.**

⟨1⟩1. For each real $k$ and either coordinate $i$, the function
\[
 C_k(s)=\sum_x\cos(k x_i/R)\,p_x^I(sR^2)
\]
is the Fourier transform of a positive finite measure of mass at most $N_I$. To verify it, let $Q$ be a large finite square, $V_Q$ multiplication by $\mathbf1_Q(x)e^{ik x_i/R}/\sqrt{|Q|}$ and use the Hilbert–Schmidt vector $\mathsf P_I V_Q\mathsf P_I$. Its autocorrelation under conjugation by $U_{sR^2}$ is a Fourier transform of a positive measure by the spectral theorem on the Hilbert–Schmidt space (equivalently, left and right spectral multiplications on the tensor product). Its mean squared norm is at most $N_I$ by dropping one projection and summing the other site's diagonals. Expanding the averaged autocorrelation gives the exponential in place of the cosine up to sign, with the extra factor $|Q\cap(Q-x)|/|Q|$ by magnetic covariance. Take the average of $k,-k$ and exhaust. For completeness, the gap measures before exhaustion are uniformly tight at fixed $R$. Either energy marginal on a set $J'$ is bounded after averaging by $\mathcal T(\mathsf P_{I\cap J'})$ by dropping the other projection. Thus either use weak subsequence extraction on the two energies or approximate compactly supported continuous tests by sums of products and use the marginal bounds. The limiting autocorrelation is as claimed by absolute summability of the probabilities at fixed time.

⟨1⟩2. Uniformly for $g\in\mathbb R$, $k\ne0$,
\[
 \left|\int_l^{h'} e^{i(gs-kv\sqrt s)}ds\right|
                 \le B_0'\min(1,|k|^{-1/2}).
\]
The phase derivative is monotone and its second derivative has modulus at least $b'=|k|v_0/(4(h')^{3/2})$. Remove the region where the first derivative has modulus below $\sqrt{b'}$, of length at most $2/\sqrt{b'}$. On each remaining interval integration by parts costs at most $3/\sqrt{b'}$ by monotonicity of the reciprocal. The trivial length bound covers small $k$ and zero. Multiply by $C_k(s)$ and integrate its representing measure from ⟨1⟩1 to obtain the same bound times $N_I$.

⟨1⟩3. Put $\psi(z)=(1-|z|/2)_+$. Its Fourier transform is $2\operatorname{sinc}^2 k$, bounded by $2\min(1,k^{-2})$. For one coordinate the shell indicator is bounded by twice the sum of $\psi((\pm x_i/R-v\sqrt s)/\epsilon)$. Fourier inversion gives the cosine combination from ⟨1⟩1, and Fubini holds by the integrable transform and bounded total probabilities. For the square sum both coordinate bounds. In particular the left side in (17) is at most
\[
  \frac{8 B_0' N_I}{2\pi}
          \int_{\mathbb R}2\epsilon\min(1,|\epsilon k|^{-2})
                           \min(1,|k|^{-1/2})\,dk .
\]
Substitute $t=\epsilon k$ and integrate separately at $|t|=1$ using $\min(1,|k|^{-1/2})\le |k|^{-1/2}$. This gives (17) with slack.

⟨1⟩4. For (18), first subtract $N_I$ from $C_k$ in the inversion. The lost spatial term is zero since both bumps vanish at $x_i=0$. The total variation cost is at most twice
\[
 \mathcal L(k)=N_I-\sum_x\cos(kx_i/R)\Pi_I(x,o).
\]
Indeed the zero-frequency mass of the positive measure equals the displayed cosine sum by Cesàro averaging, first for finitely many $x$ by spectral products and then under the full-mass assumption. To justify the latter step, (4) makes the omitted tail uniformly small in time as the spatial cutoff grows. Full mass follows from $D_j\to0$ and A15. Thus the remaining positive part has mass at most $\mathcal L(k)$ and the change at zero has magnitude $\mathcal L(k)\ge0$. Extending the assumed bound to real $y>0$ costs $2^a$ by flooring and the unit bound. Consequently
\[
 \mathcal L(k)\le2\sum_x\min(1,(|k|r(x)/R)^2)\Pi(x,o)
       \le\frac{4\cdot 2^a C}{2-a}(|k|/R)^a
\]
by integrating the tail against $2t\,dt$ on $(0,1)$, with the case $k=0$ immediate. Repeat ⟨1⟩3 with $2\mathcal L(k)$ instead of $N_I$. The integral of $\min(1,|t|^{-2})|t|^{a-1/2}$ over the real line is $2/(a+1/2)+2/(3/2-a)$, so this argument actually gives a finite constant for $a<3/2$ but the power of $\epsilon$ is useful only below $1/2$. This proves (18).

⟨1⟩5. For (8) split $I$ into its part at distance at most $LR^{-a}$ from $\mathcal E$ and the remaining part, at cost two on squares. The former has $N$-mass at most $2W|\mathcal E| L R^{-a}$ by A1. The latter on the shell costs at most $17D_m(\{\operatorname{dist}(E,\mathcal E)>LR^{-a}\})$ at every time by (4), with $m=\lfloor Rv_0\sqrt l/8\rfloor$ for sufficiently large $R$. In fact $Z(x)>Rv_0\sqrt l/2$ there. Thus the scaled sum integrated over $s$ costs at most
\[
 512 B_0' W|\mathcal E| L\sqrt\epsilon+
 34(h'-l)R^aD_m(\{\operatorname{dist}(E,\mathcal E)>LR^{-a}\}).
 \tag{19}
\]
Since $m/R\ge v_0\sqrt l/16$ eventually, take the upper limit in $R$, then $\epsilon\downarrow0$ for fixed $L$, then $L\to\infty$ in (8) with multiplier $L(v_0\sqrt l/16)^a$. QED by ⟨1⟩1–5.

### Theorem 11. From countably many means to sharp times, with no supplied shape

Let $0<a<2$, $D_j(\mathbb R)\le Cj^{-a}$ as in Theorem 10. Assume either $a<1/2$ or (8). Fix any Borel $I$ and either $Z$ as above. Along all positive integers $R$ assume the **existence** of the finite limits
\[
 b_j^I=\lim_{R\to\infty}\int_0^\infty j e^{-js}
                  R^a p^I(R,sR^2)\,ds,\qquad j=1,2,\ldots .
 \tag{20}
\]
There is then a unique bounded continuous nonnegative $G_I$ on $(0,\infty)$ with these transforms. The function $s^{a/2}G_I(s)$ is nondecreasing. When $a<1/2$, it is locally Hölder of exponent $1/2-a$.

If in addition
\[
 \lim_{\delta\downarrow0}\limsup_{R\to\infty}
       \frac1\delta\int_0^\delta R^a p^{\rm all}(R,vR^2)\,dv=0,
 \tag{21}
\]
then
\[
     R^a p^I(R,sR^2)\longrightarrow G_I(s)
 \tag{22}
\]
locally uniformly in $s>0$, also through real radii. For (21) the same $Z$ is meant, and the square test suffices for either choice. A bound $m_2(u/J)\le C_2(1+u^{1-a/2})$ for all $u\ge0$ suffices for (21). The argument removes the continuous-shape premise in the time inversion of [SCALES §5](../../campaign6/synthesis/SCALES.md) in the indicated regimes. It does not derive (20).

**Proof.**

⟨1⟩1. By (4) and flooring, $p^I(r,u)\le C_1 r^{-a}$ for all real $r>0,u$, $C_1=17\cdot6^a C$. This also bounds the coordinate test. For integer $R$ the functions in (20) without their exponential weights are bounded by $C_1$. Extract a weak-star subsequence on $(0,\infty)$ as in Theorem 6. The limit $G$ is unique almost everywhere. Indeed $y=e^{-s}$ changes the differences of (20) to polynomial moments of the bounded difference at $-\log y$ against $dy$ on $(0,1)$, and polynomials approximate continuous functions uniformly. Thus the entire sequence converges in integrals on every compact subinterval, also with moving endpoints tending to fixed finite values by uniform boundedness. For $r_R/R\to c>0$ the same conclusion for $R^a p^I(r_R,sR^2)$ has limit $c^{-a}G(s/c^2)$ by rescaling at $\lfloor r_R\rfloor$ and changing variables. This argument includes real base radii.

⟨1⟩2. Monotonicity of tails implies $G(s)\ge c^{-a}G(s/c^2)$ almost everywhere for each $c>1$. Thus $s^{a/2}G(s)$ has a nondecreasing version. In detail let $g(z)=e^{az/2}G(e^z)$. All positive translates dominate $g$ almost everywhere. Integrate in the shift and apply Fubini, giving ordered values on almost all ordered pairs. Averages on two disjoint ordered intervals are therefore ordered. At Lebesgue points the same order follows by shrinking the intervals. Extend the ordered values by right limits, which change at most countably many Lebesgue-point values. Denote the resulting nondecreasing version in variable $s$ by $H(s)$ and put $G_I(s)=s^{-a/2}H(s)$ provisionally. All bounds and integral identities still hold.

⟨1⟩3. On $1\le s\le2$ and $0<c_1<c_2$, the limit of
\[
 \int_1^2 R^a[p^I(c_1R\sqrt s,sR^2)-p^I(c_2R\sqrt s,sR^2)]\,ds
 =:\mathcal M_R(c_1,c_2)
\]
is
\[
 \left(\int_1^2 s^{-a/2}ds\right)
          [H(c_1^{-2})-H(c_2^{-2})]
 \tag{23}
\]
provided both arguments of $H$ are continuity points. To see it, bracket each moving radius by the fixed lower and upper radii on each subinterval of a finite partition of $[1,2]$. Apply ⟨1⟩1 there and refine the partition to zero mesh. For each radius coefficient $c$, the limiting integrand tends to $(c\sqrt s)^{-a}G_I(c^{-2})=s^{-a/2}H(c^{-2})$ by continuity at the indicated argument. Uniform domination on this compact set proves the bracket limits coincide.

⟨2⟩1. For $c_1,c_2$ in any fixed compact positive interval with small difference, the observed moving annulus is inside the shell of (17) with $v=(c_1+c_2)/2$ and $\epsilon=c_2-c_1$. Apply (18) or (19). Consequently the right side of (23) goes to zero uniformly as the difference goes to zero through such continuity points. A jump could be bracketed by continuity points, so there is no jump. The Hölder estimate under (18) follows explicitly by dividing that bound by $\int_1^2s^{-a/2}ds$ and using $|t_1^{-1/2}-t_2^{-1/2}|\le |t_1-t_2|/(2 t_{\min}^{3/2})$ for $t_i\ge t_{\min}>0$. This proves the continuous representative and its uniqueness before (21).

⟨1⟩4. For positive integer $r,h_0$ and all real $u,w$ we have
\[
 \sqrt{p^I(r+3h_0,u+w)}
 \le\sqrt{p^I(r,u)}+(1+r/h_0)\sqrt{p^{\rm all}(h_0,w)} .
 \tag{24}
\]
Here is a proof also for the noncompact coordinate detector. Use the multiplier of Lemma 3 on the absolute landing coordinate, with the one-dimensional factor now
$h_0^{-1}\sum_{d'=0}^{h_0-1}\mathbf1_{[-r,r+h_0-1]}(x_i+d')$.
Use both coordinates for the square and just the first for the coordinate detector. It lies between zero and one, is one through $r$, and zero beyond $r+h_0$. Its Fourier $L^1$ cost is at most $1+2r/h_0$ for the square. To obtain the coefficient in (24), instead use length $2h_0$ in this definition, replacing every $h_0$ in the factor by $2h_0$. The support now extends through $r+2h_0$ and the cost is at most $1+r/h_0$ by Parseval. Call the resulting multiplication $F'$. Factor the packet as $U_w U_u\mathsf P_I\delta_o$. The term with $1-F'$ inserted costs at most the first term on the right. With $F'$ inserted, the displacement-$h_0$ truncation of $U_w$ cannot reach past $r+3h_0$. For the coordinate version a sharp truncation in just that displacement is bounded by the finite Fourier series in that variable. If $Y'$ is the discarded part, its $\mathcal T$-square norm is $p^{\rm all}(h_0,w)$. For every diagonal phase $Z_q(x)=e^{iq\cdot x}$, $Z_q^*Y' Z_q$ is covariant, so
$\mathbb E\|Y'Z_q U_u\mathsf P_I\delta_o\|^2\le p^{\rm all}(h_0,w)$
by right contraction in the tracial norm. Minkowski in the Fourier integral proves (24).

⟨1⟩5. Given real $R\to\infty$ and $s_R\to s>0$, put $k=\lfloor R\rfloor$, $h_0=\lfloor\epsilon R\rfloor$ with $0<\epsilon<1/6$. Use (24) first with $r=k-3h_0$ to bound the target at $s_R R^2$ by the shifted time $(s_R+v)R^2$ and increment $-vR^2$, then with $r=k$ in the reverse direction. Take normalized $L^2$ norms over $0<v<\delta$ after multiplying by $R^{a/2}$. The errors are at most
\[
 (1+2/\epsilon)
  \left(\frac1\delta\int_0^\delta R^a p^{\rm all}(h_0,vR^2)\,dv\right)^{1/2}
\]
eventually, using evenness by adjunction and reversal of displacements in the symmetric exterior. At fixed $\epsilon$ the error vanishes in the upper limit $R\to\infty$ followed by $\delta\downarrow0$ by (21) at $h_0$ and a time rescaling (the interval length is at most $4\delta/\epsilon^2$). The main terms tend in the same limits by ⟨1⟩1 to $(1\mp3\epsilon)^{-a/2}\sqrt{G_I(s/(1\mp3\epsilon)^2)}$. Send $\epsilon\downarrow0$. This squeezes the target and proves local uniformity by sequential compactness. Finally the asserted second-moment sufficient condition follows from $R^a p^{\rm all}(R,vR^2)\le C_2(R^{a-2}+v^{1-a/2})$. QED by ⟨1⟩1–5.


## 5. What can be identified on the escaping component

Return to the sharp square and write $S_yq=(q_{x+y})_x$, so $T_y^*K(q)T_y=K(S_yq)$. For $s'>0$ put $I_{s'}=[e-s',e+s']$, $M_{s'}=\mathsf P_{I_{s'}}/(2s')$. In this section $s'$ is an energy width. Use $P=P_o$ and $\|A\|_{\rm ent}=\sum|A_{ij}|$. The argument below verifies the measure and invariance steps needed for the sharp-cut route of [FACTORISATION](../../campaign6/synthesis/FACTORISATION.md). We retain the form of the residual when the finite branch occurs.

### Lemma 12. The field seen at a deterministic energy

At each $e$, the site measures $M_{s'}(o,o)d\mathbb P$ converge weakly on bounded continuous cylinder tests to
\[
  \nu(F)=\widehat{\mathbb E}\int
      F(t,q_{\ne o})p(t)\,d\mathcal C_{\Re\zeta_0,\Im\zeta_0}(t),
 \tag{25}
\]
where $\mathcal C_{a,b}$ is the law of $a+bX$ for standard Cauchy $X$. Its mass is $n_e=s_P(e)>0$. In the positive branch it is equivalent to product measure. In either real branch it is carried on the graph $q_o=\zeta_0$, and on each finite site block
\[
 M_{s'}(x,y)d\mathbb P\ \longrightarrow\ u_x\bar u_y\,d\nu,\qquad
 u_o=1,\quad u_{o^c}=G^{(o),+}b_o .
 \tag{26}
\]
Every $u_x$ is finite and nonzero almost surely under $\nu$. For distinct energies the limiting site laws are mutually singular whenever at least one branch is real.

**Proof.**

⟨1⟩1. For the Poisson kernel at $e+i\eta$ divided by $\pi$ the site test is exactly the right side of (25) with $\zeta_\eta$. Use the Schur formula and integrate in $q_o$. It converges as claimed by Theorem 6 with an independent Cauchy variable and bounded convergence in probability. For matrix entries on a finite square $S$ in the real branch write $G|_S=(tI-Z_\eta)^{-1}$ as in Theorem 8. The limit $Z_0$ is Hermitian since $G^+|_S$ is Hermitian and invertible by the diagonal determinant proof of Theorem 6. Along any subsequence extract further almost sure convergence of $Z_\eta$.

⟨2⟩1. At each such retained field the matrix measures $\pi^{-1}\Im(tI-Z_\eta)^{-1}dt$ converge weakly to the projection measure of $Z_0$. Their masses are the identity by Theorem 8. Convolution at any real point with the Poisson kernel of width $b>0$ just replaces $t$ by that point minus $ib$ by the disk mean. This gives convergence against each such kernel by continuity of inversion. Integrate against a continuous compact test in the point, then let $b\downarrow0$ using uniform Poisson approximation of that test and the mass bound. This proves convergence on compact tests. The desired conditional tests include the Gaussian density of the common mean and therefore vanish at infinity. Integrate by bounded convergence over the retained field. This argument also handles complex probes by polarization.

⟨2⟩2. The conditional matrix limit is supported at the eigenvalues of $Z_0$ as values of the common mean. They are simple almost surely. With the exterior fixed, the discriminant is a nonzero polynomial in the centered diagonal variables, seen by taking large pairwise distinct diagonal values of sum zero, for which the fixed exterior correction cannot close their separations. The centered Gaussian is nondegenerate on that hyperplane. Each conditional measure on the full field thus has matrix density of rank one relative to its trace, since the retained variables and mean are recoverable from the field, and different eigenvalues select disjoint graphs.

⟨1⟩2. All Poisson limits here give the same symmetric-interval limits. In fact for a fixed bounded cylinder test the corresponding energy measure of a matrix entry has variation bounded by $W\|F\|_\infty\,dt$ by spectral Cauchy–Schwarz on partitions and A1. Symmetric averaging in the rescaled variable $(t-e)/s'$ can be approximated in $L^1$ by linear combinations of Poisson kernels with fixed positive relative widths. To verify this, take successive differences in $b^2$ of $(x^2+b^2)^{-1}$ at $b=1$. The derivatives are dominated near one by $j!(x^2+1/2)^{-1-j}$ at order $j$. Thus every $(1+x^2)^{-k}$ for integer $k\ge1$ is in the closed span. Approximate $(1+x^2)$ times an even compact continuous test uniformly by polynomials in $(1+x^2)^{-1}$ on $[0,1]$, then divide by $1+x^2$. Continuous approximation of $\mathbf1_{[-1,1]}/2$ finishes the proof. All positive-height kernel limits were independent of the fixed relative width. This establishes (25) and the matrix limit. In the positive branch the density in (25) with respect to the original law is strictly positive and finite by Theorem 7. In a real branch its exterior marginal is $p(\zeta_0)d\widehat{\mathbb P}$, equivalent to the exterior product law.

⟨1⟩3. On the root graph, solve the finite singular matrix equation $(tI-Z_0)u_S=0$ from ⟨1⟩1 by fixing root coordinate one. The complementary minor is invertible almost surely under that graph law. It is the inverse denominator in the deletion of $o$, with the same boundary correction whenever $o$ is strictly inside $S$. The full diagonal monomial argument applies on the exterior product, hence on its equivalent tilted law. Consequently the remaining coordinates are precisely $G^{(o),+}b_o$ on $S\setminus\{o\}$, by taking the deleted Schur limit. For any interior $x$ choose $S$ containing a shortest path strictly inside. Sending every variable off that path except the root to infinity and using the path inverse as in Theorem 6 shows the Cramer numerator at $x$ is nonzero as a polynomial. The deleted path starts at the unique neighbour on the path and the source there has modulus one. Thus $u_x\ne0$ almost surely.

⟨2⟩1. To exclude trace mass invisible from $o$, repeat this argument with each site of any fixed test block as root, enlarging the conditioning square to contain all the chosen paths strictly inside. The diagonal limit measure for each such site gives full mass to its own graph, and there the density direction has nonzero $o$ coordinate. Rank one therefore makes all these diagonal measures equivalent. Taking countably many test blocks proves (26). Translation changes phases in the entries but leaves the diagonal measures translated without a phase.

⟨1⟩4. A real graph is null under product measure. For two real graphs condition also on the centered differences of the four neighbours and keep their common mean $t$ free. Eliminating the further exterior shows each graph value is $e+b^*(tI-Z_e)^{-1}b$ with $b$ the four components of $b_o$, and a finite $Z_e$ independent of $t$, by Theorem 6 on the deletion of the five sites. Each rational function tends to its own energy at infinity, so equality away from the poles occurs only at finitely many $t$ for distinct energies. The common mean has a density and both graph exterior marginals are equivalent to the original law. QED by ⟨1⟩1–4.

### Lemma 13. Rerooting and the sharp boundary

Assume the desired branch at $e$. Let $V$ denote either $g(K)$ with $|g|\le\mathbf1_{I_{s'}}$ or the family $V_\alpha=\mathsf P_{\{\alpha\}}$ over the atoms in $I_{s'}$, allowing a deterministic subset of the interval. Use a single label in the first case. Set $\pi_V(x)=\mathbb E\sum_\alpha |V_\alpha(x,o)|^2$. Then for either coordinate $i$,
\[
                 \sup_{V,j\in\mathbb Z}\ \sum_{x_i=j}\pi_V(x)=o(s').
 \tag{27}
\]
For every fixed positive local $B$ of entry norm at most one, every sequence of $R\ge0$ and $s'\downarrow0$, every subsequential field limit of
\[
 Q=\frac1{2s'}\sum_\alpha V_\alpha^*
             \left(\sum_{r(x)>R}B_x\right)V_\alpha
 \tag{28}
\]
against cylinder tests is $h uu^*d\nu$ with a **constant** $0\le h\le1$.

**Proof.**

⟨1⟩1. Any random $0\le Q\le M_{s'}$ admits subsequential entrywise limits on cylinder tests with densities $h uu^*$ relative to $\nu$ for some measurable $0\le h\le1$. Indeed compactify each coordinate to a closed interval with two added endpoints, and extract on the compact countable product by testing on a countable dense set of continuous functions and using representation by finite measures. Each variation is dominated by the half-sum of the corresponding diagonal measures of $M_{s'}$. Their limits from (26) put no mass on added endpoints, by cylinder uniqueness. Cutoff on the finitely many coordinates of a cylinder extends convergence to bounded continuous tests there. Positive order on all finite blocks passes to the limit by continuous nonnegative tests and a countable dense collection of vectors. Radon–Nikodym derivatives are between zero and $uu^*$, which forces the claimed multiple by Cauchy–Schwarz. This extraction works jointly for countable lists. For a countable family summing to at most $M_{s'}$ the labels sum to at most one by passing all finite subsums. In (28) domination holds since each matrix unit of $B$ sums over translates to a partial shift of modulus-one phases, converging strongly by squared column summability on vectors, and $\sum V_\alpha^*V_\alpha\le\mathsf P_{I_{s'}}$.

⟨1⟩2. Put $r_y'=|u_y|^2$. Translation of (26) yields
\[
 (S_y)_*(r_y'\nu)=\nu,\qquad
 r_{x+y}'=r_y'(r_x'\circ S_y).
 \tag{29}
\]
The second identity follows by composing shifts and uniqueness of densities, since $r_y'>0$. Thus also $(S_y)_*\nu=r_{-y}'\nu$. In the desired branch $\sum_y r_y'=\infty$ almost surely. Otherwise the deleted column, satisfying its equation entrywise by convergence in probability of the finitely many terms per row, would solve $Dw=b_o$ in the domain. Indeed square summability and bounded hopping would put the diagonal product in $\ell^2$. This contradicts Theorem 7 by equivalence of exterior measures.

⟨2⟩1. For either $H=\mathbb Z^2$ or a coordinate axis, $\sum_{y\in H}r_y'$ is finite almost surely or infinite almost surely. Vary one nonroot variable $t=q_j$. Almost surely over all other exterior variables every $u_y$ has an affine numerator in $t$ with a **common** affine denominator. To see it eliminate outside a fixed square containing $o,j$ strictly inside, in the deletion of $o$. Within the square use the inverse by cofactors as in Lemma 12. Outside it use the limiting exterior resolvent applied to the finite coupling times the inner solution, by the nonreal Schur identity. The denominator is nonzero off at most one value almost surely, by the determinant argument and Fubini. If the sequence of numerators on $H$ is square summable at two distinct regular values, linear interpolation gives summability at every value. Otherwise the event has zero conditional probability. Apply the finite replacement argument of Theorem 7 on the exterior product.

⟨2⟩2. When this sum diverges, bounded $H$-invariant functions are constant modulo $\nu$. It suffices to prove it for indicators $F$ by level sets. Use $D_L=[-L,L]^d\cap H$ in the $d$ group coordinates, $d=1,2$, and define $A_L F=\sum_{y\in D_L}r'_y F(S_yq)/\sum_{y\in D_L}r'_y$. For $F\ge0$,
\[
                    \int A_L F\,d\nu\le 2^d\int F\,d\nu.
\]
Indeed shifting each term by (29) yields multiplier $\sum_{z\in D_L}r'_z/(\sum_{x\in z+D_L}r'_x)$. Partition each coordinate into its nonpositive and positive portions. Each resulting piece contributes at most one since each denominator contains its piece's entire mass.

⟨2⟩3. For an invariant indicator $F$, approximate in $L^1(\nu/n_e)$ by cylinder functions in $[0,1]$ within $2^{-k}$, using density of the cylinder algebra. In their weighted averages omit numerator terms using either $q_o$ or $q_j$ in the shifted cylinder. There are finitely many for fixed $k$, so choose $L_k$ making the omitted relative weight at most $2^{-k}$ in mean by divergence. The modified averages converge almost surely to $F$ by the summable errors of ⟨2⟩2 and $A_LF=F$. After inserting the graph root, for almost every remaining exterior they are ratios $P_k(t)/Q_k(t)$ of real polynomials of degree at most two with $0\le P_k\le Q_k$, by cancellation of the common squared denominator. Normalize the pairs by the supremum of $Q_k$ on $[-1,1]$. A coefficient-convergent subsequence exists by finite-dimensional norm equivalence, with denominator limit $Q$ nonzero. Its ratio is an indicator almost everywhere, so $P(P-Q)$ vanishes identically. Thus $P=0$ or $P=Q$, and $F$ is constant in $t$ almost everywhere. Replace each exterior coordinate as in Theorem 7 and use equivalence to obtain constancy.

⟨1⟩3. Along any sequence of lines $x_i=j$ pull back multiplication by the lines $x_i=j+l$ as in (28) for all $l\in\mathbb Z$. The resulting $Q_l$ sum to at most $M_{s'}$. Extract labels $h_l$ as in ⟨1⟩1. Translation yields $h_l\circ S_{-y}=h_{l-y_i}$ by applying (29) to the exact equality of the tested diagonal at $y$ with test $F(S_yq)$ and that at $o$ with line shifted by $-y_i$ and test $F(q)$. Thus $h_l=h_0\circ S_y$ when $y_i=l$.

⟨2⟩1. If the sum along $H=\{y:y_i=0\}$ diverges, $h_0$ is constant by ⟨1⟩2 and therefore zero because $\sum_l h_l\le1$. Otherwise $v_l'=\sum_{y_i=l}r'_y$ is finite and strictly positive almost surely for every $l$, by (29) and countability. With $F=h_0/v_0'$ one gets
$\sum_y F(S_yq)=\sum_l h_l\sum_{y_i=l}r'_y/v_l'\le1$.
Integration and (29) give $\int F\sum_y r'_{-y}d\nu\le n_e$. The whole-plane divergence forces $F=0$. Hence $h_0=0$ in both cases. This proves (27) by contradiction along arbitrary sequences.

⟨1⟩4. For (28), translating the root by a fixed $y$ changes the mask only in a shell of width $2r(y)$. On expanding the entries of $B$ and applying Cauchy–Schwarz to the sum over labels, field and displacements, the cost in a bounded cylinder test of norm one is at most
\[
 \frac{\|B\|_{\rm ent}}{2s'}
 \sum_{R-r(y)-d<r(x)\le R+r(y)+d}\pi_V(x)
\]
where $B$ is supported on $B_d$. Indeed each of the two squared entries has its displacement shifted by at most $d$ after reanchoring. This is $o(1)$ by covering the shell with at most $8(r(y)+d+1)$ coordinate lines and using (27). Passing to the limit as for the line gives $(S_y)_*(r'_y h\nu)=h\nu$. By (29) the label is invariant, hence constant by ⟨1⟩2. QED by ⟨1⟩1–4.


### Theorem 14. Sharp transfer and what replaces it in a failed branch

For fixed local Hermitian $A,B$ let $C_R(V;B,A)$ denote the far response $\sum_{r(x)>R}\mathbb E\sum_\alpha\operatorname{Tr}(B_x V_\alpha A V_\alpha^*)$. On the desired branch, uniformly in $R\ge0$ and all choices in Lemma 13,
\[
 C_R(V;B,A)=f_e(B)f_e(A)C_R(V;P,P)+o(s').
 \tag{30}
\]
If (8) holds with $0<a<2$ and all its finitely many centres meet that test, choose any fixed partition into Borel sectors $J_i$ containing neighbourhoods of their respective centres $e_i$. For every $u\in\mathbb R$ use $V_i=U_u\mathsf P_{J_i}$, or at the plateau take the atoms in $J_i$. Then
\[
 K_{R,u}(B,A)=\sum_i f_{e_i}(B) f_{e_i}(A) C_R(V_i;P,P)+o(R^{-a})
 \tag{31}
\]
uniformly in $u$, including the plateau.

For a **finite branch** at one energy take one family as in Lemma 13 along a sequence $s'\downarrow0$, $R\ge0$ possibly varying, requiring only that for each fixed $k$ the $\pi_V$-mass of $R-k<r(x)\le R+k$ be $o(s')$. If $C_R(V;P,P)/(2s')\to b'>0$, all subsequential normalized response limits $L(B,A)=\lim C_R(V;B,A)/(2s')$ have the following description. Write
\[
 \psi=u/\|u\|,\quad m_A=\langle\psi,(\sum_y A_y)\psi\rangle,\qquad
 A^\circ=A-f_e(A)P .
\]
There are invariant labels $h_B,\tilde h_A$ linear on fixed probe lists, between zero and the corresponding entry norm on positive probes, with
\[
 \begin{split}
 L(B,A)&=\int h_B m_A\,d\nu=\int\tilde h_A m_B\,d\nu,\\
 L(P,A^\circ)&=\int h_P(m_A-f_e(A))\,d\nu,\qquad
 L(B^\circ,P)=\int\tilde h_P(m_B-f_e(B))\,d\nu,\\
 L(B^\circ,A^\circ)&=\int(h_B-f_e(B)h_P)(m_A-f_e(A))\,d\nu .
 \end{split}
 \tag{32}
\]
Thus both weighted marginals and the last integral must vanish on centered probes for the product assertion. For the atomic family the last test reduces by polarization to $B=A$. No positivity on signed quadratic pairings is asserted. In the **positive branch**, under the same sequence hypotheses, the same extraction has matrix densities $H_B,\tilde H_A$ in place of labels, with
$0\le H_B\le\|B\|_{\rm ent}J^+/\pi$ on positive probes and likewise for the other end. In that case $L(B,A)=\mathbb E\operatorname{Tr}(A H_B)=\mathbb E\operatorname{Tr}(B\tilde H_A)$, using finite block pairings. The centered residual is $\mathbb E\operatorname{Tr}(A^\circ(H_B-f_e(B)H_P))$. Neither failure description presupposes a proof of equality to the ordinary fingerprint.

**Proof.**

⟨1⟩1. On a single interval, expand into matrix units. For probes supported on $B_d$ and two families $V,W'$ with the same labels, the absolute sum with different legs $V_\alpha A(W_\alpha')^*$ is bounded by
\[
 \|A\|_{\rm ent}\|B\|_{\rm ent}
   \left(\sum_{r(x)>R-2d}\pi_V(x)\right)^{1/2}
   \left(\sum_{r(x)>R-2d}\pi_{W'}(x)\right)^{1/2}.
 \tag{33}
\]
Each of the two squared entries shifts the displacement by at most $2d$ after taking expectations by covariance. Cauchy–Schwarz over displacements, field and labels gives (33), including absolute convergence. For a common family cycle the finite rank trace, translate by $-x$ and relabel $-x$ as $x$. This gives the exact reversal $C_R(V;B,A)=C_R(V^*;A,B)$, with $V^*$ the adjoint family. At real times it reverses $u$.

⟨1⟩2. On the desired branch apply (28) for positive $B$, scaling by its entry norm. Its constant label and (26) give $C_R(V;B,A)-f_e(A)C_R(V;B,P)=o(s')$ along every extracted sequence. Diagonal extraction on a countable Hermitian basis and positive and negative spectral parts suffices for arbitrary fixed probes by linearity. Uniformity follows by taking a sequence violating the assertion. Apply the result to the adjoint family and reverse back. This proves (30).

⟨1⟩3. Different real centres separate even at individual times. The column product between their two spectral restrictions with bounded test $\sum_{r(x)>R}B_x$ has each local entry bounded by $\|B\|_{\rm ent}$ times the geometric mean of the corresponding two site projection diagonals. After division by $2s'$, any subsequential weak limit of this nonnegative majorant is absolutely continuous with respect to both limiting diagonal laws. Indeed test against nonnegative continuous functions on the compactification and apply Cauchy–Schwarz, then extend the integral inequality to Borel sets by regular approximation in the sum of the three measures. These two limits are singular by Lemma 12, including after changing either anchor by a fixed site since (26) gives equivalent diagonal laws. Thus the majorant has vanishing mass. The same holds for a real and a positive centre by equivalence to product in the latter case. This proof would not separate two positive centres.

⟨2⟩1. For (31), by (8) take $D_j(\mathbb R)\le Cj^{-a}$ as in Corollary 5. At $m=\lfloor R/4\rfloor$ put $O=\{\operatorname{dist}(E,\mathcal E)>L R^{-a}\}$. For large $R$, $R-2d\ge3m$, $m\ge R/5$. Omitting $O$ on both legs costs at most
\[
       34\|A\|_{\rm ent}\|B\|_{\rm ent}\sqrt{D_m(\mathbb R) D_m(O)}
\]
by telescoping and (4), (33), with the same bound valid directly for the atoms. The identical bound with both norms one holds for each scalar term. For fixed $L$ the kept intervals are eventually separate inside their respective sectors. Use (30) and ⟨1⟩3 there, at $s'=LR^{-a}$. After scaling and taking the radius upper limit, send $L\to\infty$ in (8) at $m$ with multiplier $L/5^a$. This proves (31) since $|f_e(A)|\le\|A\|_{\rm ent}$.

⟨1⟩4. On the finite branch $\|u\|<\infty$ by strong convergence of the deleted column. Extraction and the shell comparison in Lemma 13 ⟨1⟩1,4 still give invariant labels for (28). For the reverse family the shell assumption follows from $\pi_{V^*}(x)=\pi_V(-x)$ by stationarity. Labels are linear by uniqueness of the density of each extracted matrix measure. Translation of (26), testing all entries, gives
$u(S_yq)=T_y^*u(q)/u_y(q)$
on the graph, since the rank-one matrices agree after normalization at the root and $T_y\delta_o=\delta_y$. Thus $\|u(S_yq)\|^2=\|u(q)\|^2/r'_y(q)$. Pairing the labels with each term of $m_A$ gives
\[
 \int h_B\langle\psi,A_y\psi\rangle\,d\nu
 =\int h_B\frac{r'_{-y}}{\|u\|^2}u^*Au\,d\nu .
\]
Indeed insert the preceding vector relation and change variables by (29), leaving the old factor $1/\|u\|^2$ evaluated at $S_{-y}q$. Sum first on positive probes by Tonelli, then by linearity. The sum of the right sides is $\int h_B u^*Au\,d\nu$. This integral represents the extracted response by (28). Taking the adjoint family gives the other representation, and $m_P=1$ gives (32). The plateau equality under interchange is exact by ⟨1⟩1, so real polarization applies there.

⟨1⟩5. In the positive branch the measure limit of $M_{s'}$ on each block is $J^+\,d\mathbb P/\pi$. Indeed $\Im G_{xx}/\pi$ converges in probability and its expectation converges to the mean of the limit by (25) and the limiting Schur formula at $x$. For nonnegative variables this gives $L^1$ convergence by dominated convergence of their minima with the limit. The off-diagonals follow by uniform integrability from the half-sum of diagonals and probability convergence. Use the same Poisson approximation as in Lemma 12. Extraction under this dominating matrix as in Lemma 13 ⟨1⟩1 gives the stated matrix order, and (28) and reversal identify the two pairings. Centering is linear. Finally the expansion
\[
 L(B,A)-b'f_e(B)f_e(A)
 =L(B^\circ,A^\circ)+f_e(B)L(P,A^\circ)+f_e(A)L(B^\circ,P)
\]
proves necessity and sufficiency of all three tests by taking a site probe at one end and then subtracting. QED by ⟨1⟩1–5.

### Proposition 15. A genuinely skew site and coherence experiment

Let $P=P_o$ and $C=-i[K,P]=i[A_\phi,P]$, a deterministic Hermitian combination of the four adjacent coherences. For every integer $R\ge0$ and real $u$, with $p_R(u)=p^{\rm all}(R,u)$ for the square,
\[
 K_{R,u}(P,C)=p_R'(u)=-K_{R,u}(C,P),\qquad f_e(C)=0.
 \tag{34}
\]
There is a full Lebesgue measure set of $s>0$ on which the skew entry is nonzero at $u=sR^2$ **for every integer $R\ge1$**. On any compact positive $s$-interval on which the scaled site tails converge locally uniformly to a continuous shape (also on a neighbourhood of that interval), the scaled skew entry tends uniformly to zero. Its integral in scaled time between any fixed endpoints has modulus at most $R^{-2}$ before the $R^a$ scaling.

**Proof.**

⟨1⟩1. The derivative of $U_u P U_u^*$ is $U_u C U_u^*$ in trace norm because $K\delta_o$ is a fixed finite vector in each sample and the potential commutator vanishes. Its trace norm is bounded by $\|C\|_1$ (trace norm). Test on the exterior projection and integrate. Trace reversal in (33) gives the other entry at $-u$. Evenness of $p_R$ follows from adjunction and stationarity as in (24). For any spectral projection the pairing with $C$ vanishes by commuting with $K$ on the domain and testing against the root. This proves (34).

⟨1⟩2. The function $p_R$ is real analytic. Here is a justification for the unbounded field. For $n\ge1$, $K^n\delta_o$ is supported on $B_n$. Its norm is at most $(4+\max_{B_n}|q_x|)^n$ by iterating the compressed matrix through order $n$. Thus its field $L^2$ norm is bounded by
\[
   [4+(2n+1)^{1/n}\lambda\sqrt{2n}]^n
    \le[4+3\lambda\sqrt{2n}]^n
\]
using the Gaussian even moment $\lambda^{2n}(2n-1)!!$ and Minkowski. The exponential series on the root therefore converges in this Hilbert norm on each complex disk by $n!\ge(n/\mathrm e)^n$. On the real line the spectral Taylor remainder in vector norm is at most $|u|^{n+1}\|K^{n+1}\delta_o\|/(n+1)!$. Squaring the projected vector norm gives a real analytic function by absolute series multiplication. It vanishes at zero and is nonconstant because at $(R+1,0)$ the first nonzero vector coefficient is the unique shortest path, of modulus $1/(R+1)!$. Hence its derivative has isolated real zeros, by the first nonzero Taylor coefficient at any zero and connectedness. Remove the countable union of scaled zero sets.

⟨1⟩3. Integration of (34) gives the claimed integral bound by $0\le p_R\le1$. For the pointwise upper bound differentiate against the exterior projection. The current is a sum over crossing bonds, each of modulus at most the sum of the two site probabilities by $2|zw|\le |z|^2+|w|^2$. The potential commutes with the projection and hopping has degree four. Hence
$|p_R'|\le4(p_{R-1}-p_{R+1})$ for $R\ge1$. At $u=sR^2$ rescale the two radii separately and use the stated continuous convergence to make this difference $o(R^{-a})$. QED by ⟨1⟩1–3.

This refutes exact finite-radius symmetry for the actual Hamiltonian. The limiting conjecture remains open. The **total** mixed site reading of this particular current probe can be small even if its individual terms are large. Auxiliary models with long bonds in [RANK §§2–6](../../campaign6/synthesis/RANK.md) do not enter the proof.


## 6. The clock, the Euclidean coefficient and rate accounting

### Lemma 16. Shifted quadratic windows from one moving annulus

Assume (6) at some integer $R\ge24$, $b=B_0R^{-a}$ with $0<a<2$, and $D_j(\mathbb R)\le Cj^{-a}$ as in Corollary 5. Take $r,c,\gamma,C'$ there and $\eta=\gamma/R^2\le b$. Define
\[
 L_*=\frac{R^2}{2\gamma}\log\!\left(\frac{2C'}{3cB_0}\right),
 \qquad j=\lfloor r/4\rfloor .
\]
Then every shifted interval of length $L\ge2 L_*$ satisfies
\[
 \frac1L\int_{u_0}^{u_0+L}p^{\rm all}(j,u)\,du
                         \ge cB_0 R^{-a}/12
 \tag{35}
\]
for the square. No instantaneous lower bound is inferred from this lemma.

**Proof.**

⟨1⟩1. By (3), (4) and (7), the exponential average of $p^{\rm all}(r,u)$ is at least $3cB_0 R^{-a}$, and the integrand before weighting is at most $C'R^{-a}$. Thus $C'\ge3cB_0$, the logarithm is positive and the contribution from $u>L_*$ is at most $(3cB_0/2)R^{-a}$. Some $u'\in[0,L_*]$ gives probability at least $(3cB_0/2)R^{-a}$.

⟨1⟩2. In (24) take both radii $j$ and split $u'=v+(u'-v)$. Average the squared inequality by Minkowski for $v$ uniform in the intersection of the observation interval and its translate by $u'$, of length at least $L/2$. By evenness both factors on the right have mean squares bounded by twice the desired window mean. Thus $p^{\rm all}(r,u')\le p^{\rm all}(4j,u')\le18$ times that mean. QED by ⟨1⟩1–2.

### Lemma 17. The late endpoint needs no separate sector limit

Assume (8) and $0<a<2$. Fix a partition sector $J_i$ from Theorem 14, without any local branch assumption. For the square, if (20) holds with $I=J_i$, then the plateau coefficient
\[
 w_i=\lim_{R\to\infty}R^aD_R(J_i)
\]
exists and $\lim_{s\to\infty}G_{J_i}(s)=w_i$. In particular $w_i>0$ whenever $\limsup_R R^a D_R(J_i)>0$. The early test (21) is unnecessary here.

**Proof.**

⟨1⟩1. First let $I$ be a bounded interval and average the restricted probabilities on $u>0$ with density $e^{-u/L}/L$, denoting this operation by $\mathcal A_L$. Put $k(g)=(1+L^2g^2)^{-1}$. On symmetric spatial sets we can equivalently average both signs of $u$ with equal weights, since adjunction of the propagated projection and translation reverse the displacement. Then for integers $n\ge R$ we have
\[
 |\mathcal A_L p^I(R,\cdot)-D_R(I)|
 \le D_n(I)+8 b_2 (2n+1)^2 |I|/L,\qquad
 b_2=\pi/(2\lambda^2).
 \tag{36}
\]

⟨2⟩1. For each $x$ use the positive measure
$\nu_x=\mathbb E(\mu_x\otimes\mu_o+\mu_o\otimes\mu_x)/2$
and the complex measure $\omega_x'=\mathbb E(\omega_{xo}\otimes\bar\omega_{xo})$. The latter has variation dominated by $\nu_x$. In each sample take densities of the two-site positive matrix measure relative to the sum of its diagonals, apply the geometric mean inequality to the off-diagonal entries and then the arithmetic mean inequality on the two axes. This also proves positivity of $\Delta_x=\nu_x-\Re\omega_x'$. The diagonal mass of both product laws on $I^2$ is $\Pi_I(x,o)$ by simplicity (A3) and Fubini over the countable atoms. At $o$ the difference measure is zero.

⟨2⟩2. On the square of any deterministic interval $J'$, $\Delta_x$ has mass equal to the expected two-site determinant, bounded by $b_2|J'|^2$ by [REVIEW58 A9(i)](../../REVIEW58.md), **mk-escape**. Cover the pairs in $I^2$ at gap at most $t'>0$ by squares of two consecutive cells of mesh $t'$ intersected with $I$. Endpoints are null by A1, the intervals have multiplicity at most two and length at most $2t'$. Thus their total cost is at most $4 b_2 |I|t'$. Integrate the layer bound for $k(g)$ over $y\in(0,1)$, using $|g|\le1/(L\sqrt y)$ when $k(g)>y$. This gives $\int_{I^2} k\,d\Delta_x\le 8b_2|I|/L$.

⟨2⟩3. The symmetrized average at $x$ equals $\int_{I^2} k\,d\Re\omega_x'$ by spectral calculus, with Fourier transform of the two-sided exponential weight equal to $k$. Its difference from $\Pi_I(x,o)$ in modulus is at most $\int_{I^2} k\,d\nu_x-\Pi_I(x,o)$ by removing the common diagonal first. Sum the nonnegative majorants up to $n$ and use ⟨2⟩2. The summed averaged probabilities cost at most $N_I$. Thus the difference on the inner square through $R$ has the asserted bound. Subtraction from $N_I$ proves (36).

⟨1⟩2. As in Corollary 5, (8) implies a power bound $D_j(\mathbb R)\le Cj^{-a}$. At $m=\lfloor R/4\rfloor$ restrict $J_i$ to $I=[e_i-HR^{-a},e_i+HR^{-a}]$, $H$ fixed and $R$ sufficiently large. The scaled error in the instantaneous square tail is at most
$34 R^a\sqrt{D_m(\mathbb R) D_m(O)}$
by (4) and telescoping as in (33), where $O$ is the complement of all the $H R^{-a}$ windows. The scaled plateau change costs at most $R^a D_m(O)$. Both vanish in the radius upper limit then $H\to\infty$ by (8). For $n=k'R$ with fixed integer $k'\ge1$ and $L=S R^2$, the scaled right side in (36) is at most $C(k')^{-a}+144 b_2(k')^2H/S$. Thus
\[
 \lim_{S\to\infty}\limsup_{R\to\infty}
 R^a|\mathcal A_{S R^2}p^{J_i}(R,\cdot)-D_R(J_i)|=0 .
 \tag{37}
\]
Indeed first fix large $k',H$ for the static errors, then increase $S$.

⟨1⟩3. Theorem 11 ⟨1⟩1–3 gives convergence of the scaled averages for every $S>0$ to $\int_0^\infty e^{-v}G_{J_i}(Sv)\,dv$. The bounded scaled plateaux have just one accumulation point by (37), and this integral tends to that point $w_i$ as $S\to\infty$. For any diverging sequence $S$ apply the same statement at $S/j$ for all positive integers $j$. The polynomial moment argument in Theorem 11 gives weak-star convergence of $G_{J_i}(S v)$ to the constant $w_i$ on compact intervals in $v$. Now $v^{a/2}G_{J_i}(S v)$ is nondecreasing. Bound its value at one by its averages on $[1-\epsilon,1]$ and $[1,1+\epsilon]$, pass to the limit then let $\epsilon\downarrow0$. This gives $G_{J_i}(S)\to w_i$. QED by ⟨1⟩1–3.

### Theorem 18. A static early bound and the leading moment

For positive integers $j$ put
\[
 \mathcal I_j=\int_{\mathbb R}\mathbb E
     \|\chi_j\mathsf P_{(-\infty,E]}\delta_o\|^2\,dE.
\]
At the benchmark with no extra assumptions,
\[
 \mathcal I_j=\frac1\pi\int_0^\infty p^{\rm all}(j,u)\,\frac{du}{u^2},
 \qquad p^{\rm all}(4j,u)\le9\pi u\,\mathcal I_j \quad(u>0)
 \tag{38}
\]
for the square. Now suppose $D_j(\mathbb R)\le C j^{-a}$, $0<a<2$, $C\ge1$, and $\mathcal I_j\le C_I j^{-a-2}$ for all such $j$. Then (21) holds and the fast part of the second moment is uniformly integrable on the diffusive scale. Assume further that either $a<1/2$ or (8) holds. Suppose also that (20) holds for $I=\mathbb R$ and $Z(x)=|x_1|$, and write its profile as $G_1$. Then
\[
 \lim_{u\to\infty}\frac{m_2(u/J)}{u^{1-a/2}}
   = 4\int_0^\infty r^{1-a}G_1(r^{-2})\,dr
   = 2\int_0^\infty s^{a/2-2}G_1(s)\,ds .
 \tag{39}
\]
The coefficient is positive if one of the coordinate means in (20) is positive. Positivity also follows from (6) at unbounded radii with $b=B_0R^{-a}$ and fixed $m_0,d,B_0$.

**Proof.**

⟨1⟩1. For $x\ne o$ the entry of the cut projection is a bounded integrable primitive in $E$ of $\omega_{xo}$. Its total spectral mass is zero. On the positive half-line use the complementary ray, on the negative one use the original ray. The absolute integral is at most $\int |E|\,d|\omega_{xo}|$, finite by spectral Cauchy–Schwarz and the second moment at the root on its finite-support domain. The distributional derivative identity and Plancherel give the integral of the squared modulus as $(2\pi)^{-1}\int |(U_u)_{xo}|^2du/u^2$. Sum and average by Tonelli, using evenness of the mean exterior. The integral is finite by the unit probability bound at infinity and $\|(U_u-1)\delta_o\|^2\le u^2\|K\delta_o\|^2$ with expectation at most $u^2(4+\lambda^2)$. In (24) take $r=h_0=j$, split $u=v+(u-v)$ and use Minkowski over $v$ uniform on $[0,u]$. The right side squared costs at most $9u^{-1}\int_0^u p^{\rm all}(j,v)dv$. Use $v^2\le u^2$ to obtain (38). This checks the mechanism of [ADVISER, static test](../../campaign6/ADVISER.md) with a different spatial factor.

⟨1⟩2. For $r\ge8$, (38) and Theorem 11 give
\[
 p^{\rm all}(r,u)\le
 \min(C_1r^{-a}, C_3u r^{-a-2}),\quad
 C_1=17\cdot 6^a C,\qquad C_3=9\pi\,8^{a+2}C_I
 \tag{40}
\]
by taking $\lfloor r/4\rfloor\ge r/8$. The first bound holds for every $r>0$. This gives (21) immediately. The Euclidean tail beyond $r$ costs at most the square tail beyond $r/\sqrt2$. For $d'=D'\sqrt u\ge8\sqrt2$ its second moment above $d'$ is bounded by the threshold squared times the tail plus the integral of $2r$ times the tail from $d'$ to infinity, by Tonelli. The result divided by $u^{1-a/2}$ is at most
$2^{1+a/2} C_3(1+2/a)(D')^{-a}$.
This proves uniform integrability at large times.

⟨1⟩3. The quarter-turn unitary $\delta_x\mapsto e^{-i\phi x_1x_2}\delta_{(-x_2,x_1)}$ preserves the hopping by direct substitution on the two bonds and permutes the field. Thus the mean squared coordinates agree, and the full moment is four times $\int_0^\infty r\,p^{\rm all}(r,u)\,dr$ using the coordinate detector. Rescale $r$ by $\sqrt u$. For each fixed rescaled radius $r>0$ use (22) at base $r\sqrt u$ and scaled time $r^{-2}$. Near zero the rescaled integrand is bounded by $C_1r^{1-a}$, and beyond one it is bounded by $C_3r^{-1-a}$ once $u\ge64$, since the square dominates the coordinate. Dominated convergence and substitution give (39). Nonnegativity and continuity imply the first positivity criterion. Under (6), the square exponential mean at $r'=\lfloor R/2\rfloor$ with height $\gamma/R^2$ is at least $3c B_0 R^{-a}$ by Theorem 4. The union bound and quarter-turn symmetry imply at least half that amount for the coordinate. By Theorem 11 ⟨1⟩1 at $r'$, the rescaled means converge with the varying rate $2\gamma(r'/R)^2\to\gamma/2$ by boundedness and $L^1$ continuity of the exponential kernels. Thus $G_1$ is not identically zero. QED by ⟨1⟩1–3.


### Proposition 19. A finite error bound for removing the time average

Assume the power bounds of Theorem 18. Fix $0<s_0<s_1<\infty$ and one sector $I$ as in Theorem 11. Put $\kappa=(a+5)/10$. For a nonnegative function $G$ on $[s_0/4,4(s_1+1)]$ bounded by $C_1$ with Lipschitz constant $M'>0$, suppose for all integers $j\ge j_0$ and all subintervals $V'$ of that compact interval,
\[
 \left|\int_{V'}\left(j^a p^I(j,sj^2)-G(s)\right)\,ds\right|
                   \le C_4 j^{-\kappa}.
 \tag{41}
\]
For every integer $R\ge\max(6^{10},2j_0)$ the pointwise error on $[s_0,s_1]$ is bounded by
\[
 |R^a p^I(R,sR^2)-G(s)|\le
 \left[8 C_4+48 C_1+(4+48s_1)M'
         +4\sqrt{C_1}\,C_5\right]R^{-1/10},
 \qquad C_5=\sqrt{9+36\cdot2^{a+2} C_3/(2-a)}.
 \tag{42}
\]
This is a sufficient estimate on time integrals. Neither (41) nor Lipschitz regularity at the benchmark has been proved here.

**Proof.**

⟨1⟩1. Put $h_0=\lfloor R^{9/10}\rfloor$, $\delta=R^{-(a+4)/10}$, $j_\pm=R\pm3h_0$. Write $X=R^ap^I(R,sR^2)$ and $Y_\pm$ for the means of $R^a p^I(j_\pm,(s+v)R^2)$ over $0<v<\delta$. We show
\[
 \sqrt{Y_+}-E'\le\sqrt X\le\sqrt{Y_-}+E',\qquad E'=C_5 R^{-1/10}.
\]

⟨2⟩1. For a sharper increment estimate than (24) set $\tau(k)=(1-|k|/h_0)_+$ on the integers and
\[
 l(x)=\prod_{i=1}^2\frac{\sum_k\tau(k)\tau(k+x_i)}{\sum_k\tau(k)^2}.
\]
It lies in $[0,1]$, is supported on $B_{2h_0}$ and satisfies $1-l(x)\le3r(x)^2/h_0^2$. Indeed $\sum\tau^2=(2h_0^2+1)/(3h_0)$ and the squared first difference sums to $2/h_0$. Bound each translation difference norm by the number of steps times the first difference norm and divide its square by $2\sum\tau^2$ for the defect of each factor. Its Fourier series is nonnegative, being a normalized product of squared moduli, with Haar integral one. Thus $U_w[l]$ is a contraction by the phase integral of Lemma 1. In $U_w U_u\mathsf P_I$ the term with $U_w[l]$ only sees the part of the second column beyond radius $r$ when tested past $r+3h_0$, for either detector. The other term has squared root column norm in field average at most $\mathcal T((U_w-U_w[l])^*(U_w-U_w[l]))$ by right contraction.

⟨2⟩2. By the multiplier defect, the trace just obtained is at most nine times the expectation of $\min(1,r(x)^4/h_0^4)$ against the full site law at time $w$. Integrating the tail against $4t^3/h_0^4$ over $0<t<h_0$, use the unit bound up to eight and (40) for the square above eight. After scaling by $R^a$, for $|w|\le\delta R^2$ this gives
\[
 9 R^a(8/h_0)^4+\frac{36 C_3}{2-a}\delta (R/h_0)^{a+2}
 \le C_5^2 R^{-1/5}.
\]
Indeed $h_0\ge R^{9/10}/2$, $a<2$ and $16^4\le R^{7/5}$ in the given range. Apply the two time splits of Theorem 11 ⟨1⟩5 and Minkowski to get the claimed square-root inequalities. The three square roots are at most $2\sqrt{C_1}$ by $j_\pm\ge R/2$. Multiply any positive difference by the sum of its square roots to pass to squares at cost at most $4\sqrt{C_1}E'$.

⟨1⟩2. Write $z=j_\pm/R\in[1/2,3/2]$. Substitution and (41) replace $Y_\pm$ by the mean of $z^{-a}G((s+v)/z^2)$ with error at most $C_4 z^{2-a-\kappa} R^{-\kappa}/\delta\le8 C_4 R^{-1/10}$. The shifted arguments stay in the declared compact interval. On this range $|z^{-a}-1|$ and $|z^{-2}-1|$ are at most $16|z-1|\le48 R^{-1/10}$ by the mean value theorem. The remaining shift therefore costs at most $[48 C_1+(4+48s_1)M']R^{-1/10}$. QED by ⟨1⟩1–2.

## 7. Rank, common shape and independence tests at the proposed centres

### Corollary 20. Exact consequences for the local bilinear form

Assume (8) with $0<a<2$, $\mathcal E=\{-e_2,-e_1,e_1,e_2\}$, $0<e_1<e_2$, all in the desired branch. Assume (20) for each fixed partition sector and (21) for the square. Then for each pair of fixed local Hermitian probes the scaled pointwise response converges locally uniformly on $(0,\infty)$ to
\[
 \sum_i G_{J_i}(s)f_{e_i}(B)f_{e_i}(A),
 \qquad
 \lim_{R\to\infty}R^a K_{R,\infty}(B,A)
       =\sum_i w_i f_{e_i}(B)f_{e_i}(A)
 \tag{43}
\]
where the index here runs over the four signed energies. Every $G_{J_i}$ is continuous and nonnegative with late limit $w_i$. Opposite energies have the same profiles and weights. If all $w_i>0$, the common dilation test is precisely equality of the normalized profiles of the two positive centres after one constant positive rescaling of $s$. Both weights, independence and this equality remain to be checked.

More explicitly let $\Theta A=\Gamma A\Gamma$, $\Gamma\delta_x=(-1)^{x_1+x_2}\delta_x$. Define
\[
 L_i^\pm(A)=\tfrac12(f_{e_i}(A)\pm f_{e_i}(\Theta A)),\qquad i=1,2
\]
using just the positive energies. The four functionals are independent if and only if $L_1^+\ne L_2^+$ and $L_1^-,L_2^-$ are linearly independent. A sufficient finite test uses $C_0=-A_\phi$,
$A_j=(P C_0^j+C_0^j P)/2$, $j=0,1,2,3$. It reads
\[
 f_{e_1}(A_2)\ne f_{e_2}(A_2),\qquad
 f_{e_1}(A_1)f_{e_2}(A_3)\ne f_{e_2}(A_1)f_{e_1}(A_3).
 \tag{44}
\]
For each observation in (43), the real rank is the dimension of the span of the functionals with **strictly positive** coefficients there. In particular full plateau rank entails full rank at sufficiently late fixed scaled times, without giving rank at arbitrarily early positive times.

**Proof.**

⟨1⟩1. Apply (31), Theorem 11 and Lemma 17. Replacing the partition by another containing neighbourhoods of the same labelled centres changes a scaled sector coefficient by $o(1)$ by (4) and Cauchy–Schwarz as in Theorem 14 ⟨2⟩1 of step 3. Thus take reflected pairs of sectors up to the null endpoint at zero. Since $\Gamma K(q)\Gamma=-K(-q)$, reflection of the energy sends $f_e$ to $f_e\circ\Theta$ and a restricted site probability to the paired one at reversed time. The probability summed over the square exterior is even by adjunction and reversal of displacements, also with a spectral projection. The Gaussian law is symmetric. This proves equality of paired profiles and weights. If positive, choose the first normalized profile as the common one with dilation one. The second matches by a dilation exactly under the stated test.

⟨1⟩2. Sums and differences of paired rows give two rows in each of the disjoint parity spaces. The even ones take value one on $P$, so their dependence is precisely equality. The stated odd criterion is the remaining block condition. Each $A_j$ has parity $(-1)^j$ by nearest-neighbour hopping, and $A_0=P$, so (44) gives separate invertible two-by-two blocks. It is a sufficient test, with no numerical evaluations presumed. A vanishing determinant on these particular probes would leave the general test open. At zero energy the odd functional necessarily vanishes.

⟨1⟩3. Each limiting form is a Gram product of the evaluations weighted by the square roots of its nonnegative coefficients. Its rank is the dimension of the image of this evaluation map since a basis of that finite-dimensional image comes from a finite probe list and has nonsingular Gram matrix. This equals the dimension of the span of the nonzero weighted rows. Positivity at all sufficiently late times follows for each positive weight from its late limit. QED by ⟨1⟩1–3.

**Explicit rate audit.** Formula (42) would give the requested saving for the scalar sharp clock. The local transfers (27), (30) and (31) have no polynomial modulus here. For example in (31) the discarded part after scaling is bounded by $34(1+|\mathcal E|)\|A\|_{\rm ent}\|B\|_{\rm ent}\sqrt{5^a C R^a D_m(O)}$. Even for this term alone the Cauchy–Schwarz route to the requested saving would use $R^a D_m(O)\le C_6 R^{-1/5}$ at a chosen multiplier $L=L_R$ with separate intervals. The remaining within-window errors would then have to be bounded at these growing multipliers, and the plateau coefficients would need their own rate. A qualitative limit with $L$ fixed before the radius limit gives none of these bounds.


## 8. A compact time test at one energy

### Theorem 21. A logarithm-free alternative for quadratic intervals

Use the square. For an integer $j\ge1$ let
\[
 M(j,L)=\inf_{u_0\in\mathbb R}
      L^{-1}\int_{u_0}^{u_0+L}p^{\rm all}(j,u)\,du.
\]
At arbitrary $\eta>0$ assume $T_{4j}(e_i,\eta)\ge c$ for $m$ deterministic energies, $0<c\le W$. Put $\beta=\tfrac14\sqrt{c/W}$ and take the energies at pairwise distances at least $2\beta\eta$. Then
\[
 L\ge(2/\eta)\log(4\sqrt{W/c})
 \quad\Longrightarrow\quad M(j,L)\ge m\beta c\eta/36 .
 \tag{45}
\]
In particular fix $0<d_*\le1$, $\gamma_*=d_* /(1600\pi W)$,
$c=d_* /(8\pi)$, $\eta=\gamma_* /(4j^2)$. At these parameters the hypothesis follows from $d_{e_i}(\eta)\ge d_*$ with the same separation. If **a single deterministic energy** lies in the positive branch, take $d_*=d_e(0)/2$ there. For all sufficiently large $j$,
\[
 M(j,L)\ge\frac{\beta c\gamma_*}{144j^2}
 \quad\text{for all}\quad
 L\ge \frac{8j^2}{\gamma_*}\log(4\sqrt{W/c}).
 \tag{46}
\]
In particular, either every prescribed energy has real boundary (the two real cases of Theorem 7), or the logarithm in the height of [K2, Theorem 8](../../campaign6/proofs/K2.md) can be removed for the mean with a possibly different constant in the clock. This is an inclusive alternative. No plateau upper or pure point hypothesis enters. A sequence $j\to\infty$ with $L_j/j^2\to\infty$ and $j^2M(j,L_j)\to0$ would force real boundary at **every** prescribed energy.

There is also a version with (6) alone. For integer $R\ge4$, $j=\lfloor R/4\rfloor$, $c,\gamma$ as in Theorem 4, $0<\eta\le\min(b,\gamma/R^2)$,
\[
 L\ge (2/\eta)\log(2\sqrt{W/c})
 \quad\Longrightarrow\quad M(j,L)\ge cb/24 .
 \tag{47}
\]
Thus at $b=B_0R^{-a}$, $0<a<2$, the expected order of the lower estimate already follows from a single annulus on one scale, without the global upper of Lemma 16.

**Proof.**

⟨1⟩1. Use the root column of $G(E+i\eta)$ in $L^2(\Pr;\ell^2)$, normalized by $\sqrt{\eta/\pi}$, of norm at most $\sqrt W$ by A1. Truncate its scalar time integral in Lemma 2 to $0\le u\le L/2$. The discarded normalized vector is precisely the original one multiplied by $e^{(iE-\eta)L/2} U_{L/2}$ samplewise. Its norm is at most $e^{-\eta L/2}\sqrt W$, also after exterior restriction. Write $T^{[L]}$ for the squared norm retained after restriction to the exterior of $B_{4j}$. Plancherel as in (3) and the overlap argument of Lemma 16 ⟨1⟩2 give
\[
 \int_{\mathbb R}T^{[L]}(E)dE
  =2\eta\int_0^{L/2}e^{-2\eta u}p^{\rm all}(4j,u)\,du
  \le18 M(j,L).
 \tag{48}
\]
The bound holds for every translated interval before taking the infimum. Here and below $T^{[L]}$ depends on $j,\eta$. All integrations use square-integrable vector transforms, since the finite interval has finite weighted norm.

⟨1⟩2. By the resolvent identity and the nonreal operator bound, the difference of the full normalized columns at $E$ and $e_i$ has norm at most $\sqrt W|E-e_i|/\eta$. For $|E-e_i|\le\beta\eta$ the norm outside $B_{4j}$ is thus at least $3\sqrt c/4$. The truncation in (45) costs at most $\sqrt c/4$, giving $T^{[L]}\ge c/4$ on these intervals. Sum their lengths, ignoring intersections of length zero, and apply (48) to obtain (45).

⟨1⟩3. With the choices in (46), Theorem 9 ⟨1⟩1 bounds the part of $d_{e_i}(\eta)$ in $B_{4j}$ by $4\eta(8j+1)^2\pi W\le d_*/16$. The remaining part is at most $4\pi T_{4j}$ there. This gives the stated test, since $d_*-d_*/16\ge d_*/2$. At one positive energy the limiting loss is strictly positive by Theorem 9. Take $m=1$ and substitute the height. The contrapositive follows because every parameter in (46) is then fixed independently of $j$. No common samplewise null set over an uncountable collection is asserted.

⟨1⟩4. For (47), (2) and the choice of $\eta$ give $\int_{I^\eta}T_{4j}\ge 3cb$ since $4j\le R$. In the additional $L^2$ norm over $I^\eta$ the discarded column now costs at most $\sqrt{3bW}e^{-\eta L/2}\le\sqrt{3bc}/2$. By the triangle inequality $\int_{I^\eta} T^{[L]}\ge3bc/4$. Divide by 18 in (48). QED by ⟨1⟩1–4.

**Scope.** The log removal in (46) uses the branch opposite to the one wanted for factorisation. The test (47) is compatible with the desired branch and allows the intervals to move. Neither result verifies that either input occurs at the benchmark. In particular a failure of (46) for every choice of fixed positive constants in a quadratic clock would still leave the finite-column alternative.


## 9. A countable resolvent test including the early endpoint

### Corollary 22. Recovery and exact positivity tests without a profile input

Assume (8) with $0<a<2$ and a fixed partition into $N'$ sectors as in Theorem 14, with **arbitrary branches**. For the square at each integer $R\ge1$ put
\[
 b_R^I(t)=R^a\int_{\mathbb R}
  \frac{\eta}{\pi}\mathbb E\|\chi_R G(E+i\eta)\mathsf P_I\delta_o\|^2\,dE,
 \qquad \eta=t/(2R^2).
 \tag{49}
\]
Suppose the finite limits $b^I(j)=\lim_R b_R^I(j)$ exist for the sectors $I$ and all integers $j\ge1$. Then these limits also exist at every $t>0$. In particular there is no need to specify a profile in advance. The sole extra condition
\[
                \lim_{j\to\infty}\max_I b^I(j)=0
 \tag{50}
\]
implies (21), locally uniform (22) for every sector and $G_I(0+)=0$. The plateau and late limits are $w_I=b^I(0+)$, even without (50). Define $\sigma_I=\inf\{s>0:G_I(s)>0\}$, taking $\inf\emptyset=\infty$. Then
\[
    \lim_{j\to\infty} b^I(j)^{1/j}=\exp(-\sigma_I).
 \tag{51}
\]
Thus a positive plateau alone leaves open a possible initial interval of zero leading response. When the four branches are desired and (50) holds, rank four at every positive time and at the plateau is equivalent to independent rows, all $w_I>0$ and all limits in (51) equal to one. For sectors $I,I'$ of positive late weights the common shape test with dilation $D>0$ is
\[
 \frac{b^{I'}(j)}{w_{I'}}=\frac{b^I(j/D)}{w_I}\quad(j\ge1)
 \quad\Longleftrightarrow\quad
 \frac{G_{I'}(s)}{w_{I'}}=\frac{G_I(Ds)}{w_I}\quad(s>0).
 \tag{52}
\]
For the rank statement take the four signed centres and partition in Corollary 20.

**Proof.**

⟨1⟩1. By (3) the expressions at integers are exactly (20). Theorem 11 ⟨1⟩1–3 gives the unique continuous representative and convergence at all $t>0$, with
$b^I(t)=\int_0^\infty t e^{-ts} G_I(s)\,ds$.
By Lemma 17 and dominated convergence after $s\mapsto ts$, $b^I(0+)=w_I$. Every assertion here uses the radius limit before the limit of rate parameters.

⟨1⟩2. The sector columns add to the full column. Squared Cauchy–Schwarz costs at most $N'$ times the sum of their squared norms on the exterior. For $0<\delta<1/2$ take $j=\lfloor1/\delta\rfloor$. On $[0,\delta]$ one has $je^{-js}\ge1/(2\mathrm e\delta)$. The inner upper limit in (21) is thus at most $2\mathrm e(N')^2\max_I b^I(j)$, proving the assertion by (50). Apply Theorem 11. For $s<1/2$ the same rate $j=\lfloor1/s\rfloor$ gives
$b^I(j)\ge 2^{-1-a/2}e^{-2}G_I(s)$
by integrating from $s$ to $2s$ and using monotonicity of $v^{a/2}G_I(v)$. This proves the claimed early limit.

⟨1⟩3. In (51) the upper bound follows from $G_I\le C_1$ and support above $\sigma_I$. The identically zero case follows at once. Otherwise each positive value at $s'$ has a right interval of positive length on which the profile exceeds half that value. Integrating there gives a lower limit at least $\exp(-s')$ after taking $j$th roots. Take the supremum over such $s'$. The positivity set is upward closed by the same monotonicity. Now (43) and the Gram argument prove the rank equivalence. Finally substitution gives the forward calculation from the profiles to (52)'s transform test. Conversely equality of these integer integrals gives equality almost everywhere by the polynomial argument of Theorem 11 and then everywhere by continuity. QED by ⟨1⟩1–3.

The hypotheses about limits in (49) and the bound in (50) are genuine outstanding estimates. No Hall count or zero-one statement in this file supplies them.


## Dependency audit and first missing estimates

1. **Recorded material.** [REVIEW58 §6](../../REVIEW58.md) A1 **me-spectral** supplies the plane trace, translation and spectral facts in the conventions. A3 **me-moments** is used for simplicity on the diagonal of the two-energy measure in Lemma 17. A9(i) **mk-escape** gives its interval determinant bound at distinct sites. A15 **mt-channel** supplies the meaning of the plateau and full mass. The fractional-moment, gap and Hall conclusions of other items are not invoked to pick a centre or supply local spectral information. The ordinary self-adjoint spectral theorem, Gaussian integration, Fourier analysis and basic measure theory are used in their usual forms. No specialised outside result is imported.
2. **Local test.** Theorems 6–8 are independent of (1)–(9). For the transfer at one energy, Theorem 9 uses Theorems 6–7 and the estimates of §1. The loss test in Theorem 21 uses only Theorem 9 ⟨1⟩1 and the compact-time argument with (24). Lemma 12 uses Theorems 6–8, and Lemma 13 uses the additional divergence of the deleted column. Theorem 14 depends on this divergence for (30), then only on (8) and the uniform filter bound for the additional step (31). The finite-branch version (32) requires negligible fixed thickness shells as stated. Neither branch failure is ruled out by the mixed probe.
3. **Clock.** Theorem 10 (17) needs only covariance and positivity. Its scaled versions use (4) or the energy split (19). Theorem 11 takes (20) as an input and uses (21) only for the last passage to sharp times. Lemma 17 uses (8), (20) and the recorded determinant estimate. Corollary 22 supplies (21) from (50) using finitely many sectors. No local branch is needed for that step. Theorem 18 needs the static power bound in addition to the plateau upper and the coordinate transform limits for (39), with the exponent or concentration restriction specified there. Proposition 19 does not infer a rate for any input, in particular the energy and local errors of §7. All uses of concentration take the radius limit at fixed multiplier first. Every limit at a deterministic energy is taken after infinite volume.
4. **Earlier drafts.** The comparisons with M1, N1/N2, J1/J2, K2, FACTORISATION, RANK, SCALES and ADVISER identify the questions or mechanisms rechecked above. None of their unrefereed conclusions serves as a premise. The finite-width independence and analytic tests in [FINGERPRINTS](../../campaign6/synthesis/FINGERPRINTS.md) are not used to infer (44). The Euclidean coefficient uses the one-coordinate detector because quarter-turn symmetry alone gives no conversion of a square tail into an exact Euclidean moment.

**First missing estimates.** On the clock side, even at the first positive rate in (49) we lack a common limit over radii at the proposed scale. The full scalar route needs (8), all those integer-rate limits and (50). For moment control a separate missing upper bound is $\sup_{j\ge1} j^{a+2}\mathcal I_j<\infty$ in (38). For the local test, fix just **one** surviving prescribed energy $e$. The smallest outstanding two-sided estimate for this route is, for each integer $k\ge2$, **one** finite $m>k^2$ such that
\[
 \widehat{\Pr}(Z_m(e)\le k)+\widehat{\Pr}(Z_m(e)\ge m/k)\le 1/k .
\]
Indeed the converse proof of Theorem 7 works with non-strict probability threshold as well. This would exclude finite norm in Lemma 13 ⟨1⟩2 and nonzero imaginary part in Lemma 12 ⟨1⟩1, the two distinct uses needed to force (30) at that centre. Neither side has been proved on the surviving Hall set.
