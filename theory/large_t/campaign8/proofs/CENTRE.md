# The zero-energy cut at one third

Campaign 8. Research working draft, unrefereed. This file changes no project status.

## Setting and target

On the plane let $K_\lambda=K_0+q$, $K_0=-A_{2\pi/3}$ in the Landau gauge of
[NORTH_STAR](../../../../NORTH_STAR.md), $q_x=\lambda v_x$ for iid standard real normal
$v_x$, $u=Jt$. The requested coupling is $\lambda=1/5$. For a deterministic $E$
write $B_n=\{x:|x|_\infty\le n\}$ and
$$
 X_n(E)=\max_{\|f\|_{B_{4n}}=1,\ (K_\lambda-E)f=0\text{ on } B_{4n-1}}
                 \|f\|_{B_n},\qquad
 p_n(E;\lambda)=\Pr\{X_n(E)>1/(1024n)\}.
$$
The maximum is over the finite square with a free outer layer. The projector
onto the nullspace of a matrix $C$ is $\lim_{k\to\infty}(1+kC^*C)^{-1}$.
Thus $X_n$ is Borel by the restricted projector norm. The constraint uses
$(8n-1)^2$ active site variables. Only these enter comparisons of Gaussian laws.

Call a cut regular when on some bounded open neighbourhood the expected
total variation of each spectral entry is bounded by $C e^{-w|x-y|_1}$
with $C,w>0$ uniform in the pair. Regularity implies the corresponding bound
for the supremum of filtered propagators over $u\in\mathbb R$. For positive
$\lambda$ the self-adjoint domain is that of multiplication by $v$ since
hopping is bounded. The finitely supported vectors are a core by truncation.
The checkerboard $\Gamma\delta_x=(-1)^{x_1+x_2}\delta_x$ gives
$K_\lambda(-v)=-\Gamma K_\lambda(v)\Gamma$. In particular $p_n$ is even in
$E$ and the regular set is reflection invariant. These identities alone
supply no regularity.

The decisive open test is a genuine upper bound at zero. The requested
$10^{-8}$ is a sufficient margin in
[Campaign 7 HALL §4](../../campaign7/proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates).
The [second-moment criterion](../../campaign7/notes/second-moment.md) uses the
full continuous mass in $D_r([-1/r,1/r])$. The [current](../../campaign7/notes/current-transport.md)
and [Fermi](../../campaign7/notes/fermi-growth.md) tests involve expectations of
squared moduli. Replacing these by squares of means, or replacing a Fermi
moment by its signed Chern marker, would invalidate the inference.

All comparisons to Campaign 6 or 7 are to unrefereed drafts unless rederived.
For the accepted record use [REVIEW58 §§0,6](../../REVIEW58.md) and
[the audit notice](../../../../consolidation/audit/PENDING5.md). In particular
the gap certificates retain the referee's qualification on the two integer
enclosures. No unaudited preprint is an input.

## 1. A fixed-cut upper bound on the plane

**Theorem 1 (derived here, unrefereed).** Fix *any* $\lambda>0$, any real
constant flux $\phi$ and any deterministic $E\in\mathbb R$. In this theorem
use $K=-A_\phi+q$, $q_x\sim N(0,\lambda^2)$ iid. Put
$$
 \begin{gathered}
 G_s=(K-E-is)^{-1},\quad Q_s=\Im G_s=sG_s^*G_s,\quad
 V_i=i[K,X_i],\quad \mathcal T(C)=\mathbb E C_{oo},\quad W=(\lambda\sqrt{2\pi})^{-1},\\
 \mathcal C(E,s)=\sum_{i=1}^2\mathcal T(V_i Q_s V_i Q_s),\qquad
 P=\mathbf1_{(-\infty,E]}(K),\quad
 \mathcal B_r(E)=\mathbb E\sum_{|x|_\infty>r}|P_{xo}|^2 .
 \end{gathered}
$$
For each such choice,
$$
 \begin{split}
 \lim_{s\downarrow0}s\mathcal C(E,s)&=0,\qquad
 \mathcal C(E,s)=s^2\sum_x |x|_2^2\mathbb E |(G_s)_{xo}|^2,\\
 \lim_{r\to\infty} r\mathcal B_r(E)&=0,\qquad
 \lim_{r\to\infty}\frac1r\mathbb E
       \sum_{|x|_\infty\le r}|x|_\infty^2|P_{xo}|^2=0 .
 \end{split}                                                     \tag{1}
$$
All energies are fixed before the limit, including zero. There is no
exceptional null set of *energies*. There is no uniform modulus in $E$ or
$\lambda$ asserted here. For $r\ge1$ and $a>0$ the quantitative estimate is
$$
 \sqrt{r\mathcal B_r(E)}
 \le \frac{\sqrt{8Wa}}{\pi}
      +\frac1\pi\int_{a}^{\infty}
            \sqrt{(v/r)\mathcal C(E,v/r)}\,\frac{dv}{v^{3/2}},
 \qquad 0\le s\mathcal C(E,s)\le8\pi W.                         \tag{2}
$$
The second limit in (1) on Fermi tails improves a uniform $128/r$ at the
benchmark in [HALL Proposition 11](../../campaign7/proofs/HALL.md#8-testing-the-missing-upper-bound).
It does **not** give $o(r^{-2})$. The current saving excludes a
ballistic contribution at that one energy. A nonzero limiting longitudinal
current is compatible with (1).

**Proof plan and provenance.** The proof below includes the needed
fixed-energy boundary argument from [CHANNEL §2](../../campaign7/proofs/CHANNEL.md#2-boundary-values-both-zero-one-tests-and-local-fingerprints)
and an invariant-function argument as in
[FACTORISATION §4](../../campaign6/synthesis/FACTORISATION.md#4-invariant-labels-and-tilted-compressions).
The main additional difficulty is a possible *positive* imaginary part.
There we project a velocity onto exact solutions in a Hilbert space of
random rows. A Gaussian shift argument gives a vanishing lemma for a product
of two Green functions with the **same** boundary sign, one directly at the
boundary. It permits both signs of the rank-one perturbation law for the
projected row. Neither the existence of extended states nor the absence of
such states is a hypothesis. The proof of (1) is completed in §5.

### 1.1 Preliminaries

⟨1⟩1. Magnetic translations $T_y\delta_x=e^{i\phi y_1x_2}\delta_{x+y}$
give covariance $C(S_y q)=T_y^*C(q)T_y$ for the functions of $K$ under
$(S_y q)_x=q_{x+y}$. The diagonal translations of $X_i$ add constants, so
the velocities are covariant as well. Each velocity is self-adjoint of
norm at most two by its two bonds. Positive height resolvents have
measurable kernels by open exhaustion extended by the exterior diagonal.
Indeed the inverse equations agree eventually on the image of the
finitely supported core and the inverse norms are at most $1/s$. The same
holds after any fixed site deletion. Bounded continuous approximation and
monotone classes give measurable spectral kernels. For bounded covariant
operators of uniformly bounded norm the trace $\mathcal T$ is cyclic.
Expand a product's root entry, use row and column Cauchy–Schwarz and
translate each summand to put the other endpoint at zero. The Peierls
phases cancel. In particular $\mathcal T(V_i A V_i B)$ is nonnegative
for positive such $A,B$ by cycling their square roots, and monotone in
each separately.

⟨1⟩2. In the presence of arbitrary fixed nonnegative extra absorption and
fixed real shifts, for $s>0$ one has
$\mathbb E\Im (K+\operatorname{diag}w-E-is)^{-1}_{xx}\le\pi W$
if $\Im w\le0$ and $w$ is bounded. This holds also on deletions. The
complement inverse exists by the imaginary part bound, applied to the
operator and its adjoint on their common domain. Its imaginary part is
nonnegative by inverse subtraction. The diagonal entry at $x$ is
$(q_x-\zeta)^{-1}$ by Schur complementation, with $\Im\zeta\ge s$
independent of $q_x$. Integrate the Cauchy density of mass $\pi$.
The same reasoning works if the net absorption at every site is
$\ge s/2$. Integrating the unshifted estimate against continuous
compactly supported functions of energy and using the Poisson approximation
to the identity proves $\mathbb E\mu_x(dt)\le W\,dt$ for the spectral
measure at $x$. In particular the deterministic singleton $E$ has zero
projection almost surely by countability and positivity.

⟨1⟩3. Each positive height resolvent, including a bounded diagonal
perturbation with net absorption $\ge s/2$, satisfies
$$
       |G_{xy}|\le (4/s)\exp[-|x-y|_1\log(1+s/16)] .              \tag{3}
$$
Conjugate the denominator by the exponential of
$\log(1+s/16)\min(N,|\cdot-y|_1)$. The diagonal domain is preserved and
the hopping change has norm at most $4(s/16)=s/4$ by both absolute sums.
Invert by a Neumann series and let $N$ increase. The analogous estimate for
the adjoint follows by reversing the sign of the absorption. These bounds
are only used at a fixed positive height.

### 1.2 Boundary values at each prescribed energy

**Lemma 2.** On the plane or any fixed induced deletion, at the given $E$
each entry of $G_s$ converges in probability to a finite complex variable
$R_{xy}$ as $s\downarrow0$. One can take these limits jointly on a countable
collection of graphs and sites. On the plane $J=(R-R^*)/(2i)$ is positive
on finite blocks, with either $J=0$ almost surely or $J_{xx}>0$ for every
$x$ almost surely. All entries $R_{xy}$ on the plane are nonzero almost
surely. Here $R$ denotes a kernel, with no assertion of boundedness on
$\ell^2$. The symbol $J$ inside §§1–5 denotes this boundary kernel.

⟨1⟩1. For a finite vector $v$ supported through radius $k$, use
$$
 Y_s=\frac{1+i v^*G_s v}{1-i v^*G_s v}
     =1+2i v^*(K-E-is-ivv^*)^{-1}v .
$$
It is bounded by one in modulus by positivity. For $b>0$, integer
$m\ge8(k+1)$, $d=b\mathbf1_{B_m}$ on retained sites and
$S_dF=\int F(q+td)\,dt/[\pi(1+t^2)]$ we have
$$
             \|S_dY_s-Y_{s+b}\|_\infty\le8/(mb).
                                                                    \tag{4}
$$
⟨2⟩1. The function of $t$ is bounded by one in the lower half-plane and
analytic there by the bounded inverse perturbation formula. Substitution of
$t=-i(1+z)/(1-z)$ and the disk mean gives its value at $t=-i$, by bounded
convergence to the boundary. The two inverse denominators to compare now
have absorptions $s+d$ and $s+b$, besides $vv^*$. For either inverse $C$,
and $w=Cv$ or $C^*v$, the imaginary part identity gives
$\|\chi_{B_m}w\|^2 b\le |v^*w|-|v^*w|^2\le1/4$.

⟨2⟩2. Take a cutoff equal to one through radius $m/2$ and zero from
$3m/4$, linear in between. The two denominators multiplied on opposite
sides of this cutoff differ only by a commutator with hopping, supported
at both ends in $B_m$, of norm at most $16/m$ by absolute sums. Sandwich
between the two inverses and take the $v,v$ entry. The endpoint bounds
times two give (4).

⟨1⟩2. On the countable Gaussian product take a weak-star subsequential
limit $Y$ of $Y_s$ along $s\downarrow0$ using separability of $L^1$ and
duality. Translations by deterministic $h\in\ell^2$ have density
$$
     D_h(q)=\exp\{(\sum_x h_x q_x-\|h\|^2/2)/\lambda^2\},
            \qquad \|D_h\|_2=\exp(\|h\|^2/(2\lambda^2)).          \tag{5}
$$
For finite supports this is completion of squares. General $h$ follows
by convergence of the Gaussian sums in $L^2$, of the densities in $L^2$
by their mixed moment $\int D_hD_k=e^{\langle h,k\rangle/\lambda^2}$,
and equality on cylinder sets. At fixed $t,d$ the preadjoint action on
an $L^1$ test $g$ is $D_{td}(q)g(q-td)$ with unchanged norm, so its
Cauchy average is an $L^1$ test. Passing in (4) gives
$\|S_dY-Y_b\|_\infty\le8/(mb)$.

⟨2⟩1. If $h_j$ have bounded $\ell^2$ norms and each coordinate tends to
zero, then $F(q+h_j)-F(q)\to0$ in probability for every finite measurable
$F$. Indeed approximate in probability by bounded continuous cylinder
functions and use (5) with Cauchy–Schwarz on the approximation errors.
The cylinder approximation follows from truncation, density of finite
coordinate tests and ordinary Gaussian regularity in finite dimensions.
For bounded $F$ this also gives $L^1$ convergence.

⟨2⟩2. Fix $A>1$ and take $m=\lceil A/b\rceil$. At each fixed real $t$,
$td$ satisfies the preceding hypotheses as $b\downarrow0$. Thus $S_dY\to Y$
in $L^1$ by bounded convergence under the Cauchy integral. The remaining
error is bounded by $8/A$. Sending $A$ to infinity proves convergence of
$Y_s$ in $L^1$ through all heights.

⟨1⟩3. To invert the transform, condition off $\operatorname{supp}v$ and
on the centred differences there. On a nonempty support of size $j$ the
compressed inverse is $(tI-Z)^{-1}$ with $\Im Z\ge sI$, $t$ independent
normal of standard deviation $b=\lambda/\sqrt j$. For
$h(t)=v^*(tI-Z)^{-1}v$, the principal square root of $-ih$ has nonnegative
real part harmonic below the line, at least $|h|^{1/2}/\sqrt2$ on the
line. Its Cauchy average at width $b$ equals the real part at $-ib$ by
the disk mean (bounded at fixed $s$). This is at most $\|v\|/\sqrt b$.
The Gaussian density is at most twice that Cauchy density, since
$\sqrt{\pi/2}(1+y^2)e^{-y^2/2}\le2$. Thus
$\mathbb E|v^*G_s v|^{1/2}\le4\|v\|/\sqrt b$.
Fatou on an almost surely converging subsequence excludes $Y=-1$ with
positive probability. Invert and polarise with the sums of two site
vectors with coefficients $1,-1,i,-i$. This proves the claimed finite
limits, positivity and a uniform fractional bound for each entry.
By uniqueness of probability limits covariance passes to the kernels.

⟨1⟩4. On any fixed finite set $S$, the compression of $G_s$ is
$(\operatorname{diag}q_S-Z_s)^{-1}$. The boundary correction in $Z_s$
converges in probability by the preceding result on the complement,
since the coupling has finite support. Its limit is independent of
$q_S$. The determinant in the remaining variables has full diagonal
monomial with coefficient one, so is nonzero almost surely by Fubini
and induction for polynomials. This justifies inversion at the limit.
On the plane choose a square containing a shortest path from $x$ to
$y$ strictly inside. Send all off-path coordinates in the square to
$+\infty$ together while putting the path diagonals at $E+10$.
The complementary inverse in the square tends to zero by the finite
Neumann bound, leaving a chordless chain. Its endpoint inverse entry
has nonzero numerator given by the product of bond entries up to sign.
Thus the original numerator polynomial is nonzero almost surely.
This includes the diagonal case.

⟨1⟩5. Change $q_j$ by a real $t$, and put
$$
 L_j^+(t)=1-\frac{t}{1+tR_{jj}}R_{\cdot j}\delta_j^*,\qquad
 L_j^-(t)=1-\frac{t}{1+t\overline{R_{jj}}}(R^*)_{\cdot j}\delta_j^* .
$$
All formulas here are entrywise, with the single changed site included.
For fixed $t$, the law remains equivalent by (5), and the exceptional
denominator has probability zero by the independent site in the Schur
formula. Rank-one inversion and subtraction of adjoints give
$$
        J(q+t\delta_j)=L_j^\pm(t)J(q)L_j^\pm(t)^*.                \tag{6}
$$
Indeed at positive height both factorizations follow from
$G'-G'^*=(1+tG\delta_j\delta_j^*)^{-1}(G-G^*)
                 (1+t\delta_j\delta_j^*G^*)^{-1}$
and its version interchanging the signs. The limits pass in probability.

⟨2⟩1. The event $J_{jj}>0$ is unchanged by this variation. If it holds
and $J_{xx}=0$, the row at $x$ vanishes by positivity, so (6) makes
$J'_{xx}>0$ for nonzero $t$ since $R_{xj}\ne0$. If $J_{xx}>0$ its new
numerator after multiplication by $|1+tR_{jj}|^2$ is a polynomial with
positive constant term. Resampling $q_j$ therefore gives almost surely
no pair with $J_{jj}>0$ and $J_{xx}=0$, by Fubini and preservation of
law. The event of all zeros is translation invariant and has probability
zero or one, by approximating its indicator in $L^1$ by bounded cylinders
and translating the cylinders to disjoint coordinates. **QED** by
⟨1⟩1–5.

## 2. A product with two equal signs

**Lemma 3 (derived here).** Fix sites $x,y$, a velocity $V=V_i$, and
$s\downarrow0$. At the same $E$ as in Lemma 2, the expression
$$
          F_s=s(G_s V R)_{xy}                                      \tag{7}
$$
is well defined by absolute convergence almost surely at each $s$.
If $F_s$ converges in probability to a finite random variable, that variable
is zero. This also holds with both $G_s,R$ replaced by their adjoints.
More generally, along any sequence $s_n\downarrow0$, $\rho_n>0$, any
probability limit of $s_n(G_{s_n}V G_{\rho_n})_{xy}$ is zero.
In this last assertion the second energy may be a different fixed real
number. The hypothesis on the limit is strong convergence in probability,
not boundedness or convergence in law.

⟨1⟩1. By (3) and the uniform square-root bound of Lemma 2 step 3,
for fixed $s>0$ the product with $G_\rho$ on the right converges in
probability to that with $R$ as $\rho\downarrow0$. Indeed the expected
square root of the absolute sum outside any finite set is bounded by the
sum of the exponentially decreasing square-root bounds at positive $s$,
with at most two bonds per endpoint. Fatou applies at the boundary.
This proves absolute convergence and permits a diagonal choice of
$\rho_n>0$ along any sequence in (7). It suffices to treat the last
assertion. Complex conjugation covers negative signs since the same
bounds below hold for the conjugate hopping and velocity.

⟨1⟩2. Write $s=s_n\le1$, $\rho=\rho_n$ and fix a real $M\ge1$, independent
of both. With multiplication by $d$ denoted $D$, put
$$
     d_z=\frac{M s}{1+s^2|z-x|_2^2},\qquad
     G_b(t)=(K+tD-E_b-ib)^{-1},\qquad
     F(t)=s(G_s(t)V G_\rho(t))_{xy} .
$$
Here $E_b$ is the energy of the corresponding factor, with factors
distinguished even when their heights coincide. We use $t$ in the closed
lower half-plane. The positive heights ensure boundedness and analyticity
there, with bounds allowed to depend on the two heights. The shifts
$d$ tend to zero in each coordinate and $\|d\|_2\le 6M$.
Indeed inside radius $1/s$ there are at most $9/s^2$ sites. Outside use
shell count $8l$ and
$\sum_{l>1/s}l^{-3}\le1/(2\lfloor1/s\rfloor^2)\le2s^2$.
If $F(0)\to Y$ in probability, then for every fixed real $t$,
$$
                     F(t)\longrightarrow Y
                      \quad\text{in probability}.                 \tag{8}
$$
Apply (5) to the errors of $F(0)-Y$ translated by $td$, and Lemma 2
step 2.1 to $Y$ itself. This is the use of dimension two.

⟨1⟩3. **Two weighted endpoints.** Define a row $a(t)$, a column $b(t)$
and an operator $H(t)$ by
$$
 a(t)=s\delta_x^*G_s(t)V D^{-1/2},\qquad
 b(t)=D^{1/2}G_\rho(t)\delta_y,\qquad H(t)=D^{1/2}G_\rho(t)D^{1/2}.
$$
The row has its bounded extension from finite vectors. For
$\Im t\le1/(2M)$,
$$
   \|a(t)\|^2\le (24^2/M)\Im G_s(t)_{xx}.
                                                                    \tag{9}
$$
For real $c$, $\|b(c-i)\|^2\le\Im G_\rho(c-i)_{yy}$ by inverse
subtraction. Consequently
$$
                   \mathbb E|F(-i)|\le 24\pi W/\sqrt M .            \tag{10}
$$

⟨2⟩1. To prove (9), write $w=G_s(t)^*\delta_x$. The net absorption
is at least $s/2$, so $\|w\|^2\le 2\Im G_s(t)_{xx}/s$.
With $X_j'=X_j-x_j$, bounded clipping followed by the inverse commutator
identity gives $\|X_j'w\|\le4\|w\|/s$. Indeed the hopping commutator with
the clipped coordinate has norm at most two and the clipped coordinate
kills the source. Also $\|[X_j',V]\|\le2$ by the two velocity bonds.
Thus
$$
  \|a(t)\|^2=\frac{s}{M}
        \left(\|V w\|^2+s^2\sum_j\|X_j' V w\|^2\right)
      \le \frac{s}{M}(4+2\cdot10^2)\|w\|^2 .
$$
This gives (9). The row is analytic in the open region of this bound
by entrywise analyticity, finite vector approximation and local norm
bounds. One can also use (3) there to sum the analytic entries locally
uniformly in row norm. Equations (9) and the $b$ bound, Cauchy–Schwarz
and site averaging in §1.1 prove (10).

⟨1⟩4. **Real-axis control uniform in the heights.** Let
$d\mu_c(t)=dt/[\pi(1+(t-c)^2)]$. Then
$$
     \mathbb E\int |F(t)|^{1/2}\,d\mu_0(t)
       \le 640\sqrt{\pi W}\,M^{-1/4}(1+2\pi M).                    \tag{11}
$$
This bound avoids any moment assumption on $R$ beyond Lemma 2 and
does not estimate the norm of the second column at real $t$.

⟨2⟩1. For fixed vectors $u,v$ and fixed field,
$$
   \int |u^*H(t)v|^{1/2}\,d\mu_c(t)
            \le4\sqrt2\,\|u\|^{1/2}\|v\|^{1/2}.                    \tag{12}
$$
In fact $\Im H\ge0$ on this half-plane and $\|H(c-i)\|\le1$ by
$\Im H(c-i)\ge H(c-i)^*H(c-i)$.
Apply the square-root argument of Lemma 2 to the quadratic forms, with
centre $c$ and width one. Polarise on two unit vectors using four
combinations of norm at most two, and use subadditivity at exponent
$1/2$. This gives (12) also for vectors depending on the field but fixed
in the integral. The inverse identity gives
$$
          b(t)=b(c-i)-(t-c+i) H(t)b(c-i).
$$

⟨2⟩2. Set $r_0=1/(2M)$. On $|t-c|\le r_0/2$, expand
$a(t)=\sum_{j\ge0}a_j(t-c)^j$. The row-norm Cauchy formula at radius
$r_0$, (9) and site averaging give
$\mathbb E\|a_j\|^2\le r_0^{-2j}24^2\pi W/M$. The circle lies strictly
inside the analytic region of the inverse, since $d_z\le Ms$.
Use $|t-c+i|\le2$ in the formula for $b$ and (12) on each coefficient.
Subadditivity bounds the integral on this interval of $|F|^{1/2}$ against
$\mu_c$ by
$$
             9\sum_{j\ge0}(r_0/2)^{j/2}
                         (\|a_j\|\,\|b(c-i)\|)^{1/2}.
$$
Its expectation is at most $160\sqrt{\pi W} M^{-1/4}$, since
$9\sqrt{24}/(1-2^{-1/2})<160$. On the interval
$d\mu_0/d\mu_c\le4/(1+c^2)$ by $|t-c|\le1/4$.
Use the centres $c=k/(2M)$, $k\in\mathbb Z$, whose intervals cover the
line. Integral comparison gives $\sum_c(1+c^2)^{-1}\le1+2\pi M$.
This proves (11).

⟨1⟩5. By (8) and bounded convergence of the error probabilities,
$F(t)\to Y$ in probability for the product of the field law and $\mu_0$.
The bound (11) gives uniform integrability at exponent $1/4$, including
integrability of $|Y|^{1/2}$ by Fatou along a subsequence. Hence
$\mathbb E\int |F(t)-Y|^{1/4}d\mu_0(t)\to0$. For fixed field the
submean inequality on the disk gives
$$
            |F(-i)-Y|^{1/4}\le\int |F(t)-Y|^{1/4}d\mu_0(t).
$$
Indeed use $t=-i(1+z)/(1-z)$ and radial bounded convergence, legitimate
at fixed positive heights by $|F|\le2/\rho$. The disk inequality follows
also by taking the Laplacian of $(|F-Y|^2+\epsilon)^{1/8}$ and letting
$\epsilon\downarrow0$. Thus $F(-i)\to Y$ in probability. By (10) and
Fatou $\mathbb E|Y|\le24\pi W/\sqrt M$. This holds for every $M\ge1$,
whereas $Y$ was the probability limit at $t=0$ and does not depend on
$M$. Thus $Y=0$. **QED** by ⟨1⟩1–5.

**Sign check.** Using $G_\rho^*$ on the right with $G_s$ on the left
would put poles in the half-plane used at step 5. The proof does not
permit such a replacement. Omitting step 4 would leave convergence in
probability on the line without the integrability needed for the disk
inequality.

## 3. The positive imaginary alternative

**Lemma 4 (derived here).** Suppose $J_{xx}>0$ almost surely at each site.
Then for $V=V_i$ and $\sigma\in\{1,-1\}$,
$$
  G_s^+=G_s,\quad G_s^-=G_s^*,\quad R^+=R,\quad R^-=R^*,\qquad
  Y_s^\sigma=-i\sigma sG_s^\sigma V J\longrightarrow 0
            \quad\text{entrywise in } L^1(\mathbb P).             \tag{13}
$$
In this alternative $s\mathcal T(V Q_s V Q_s)\to0$.

⟨1⟩1. By Fatou $\mathbb E J_{xx}\le\pi W$. In fact $Q_s\to J$
entrywise in $L^1$. For a diagonal, the Schur centre $\zeta_s$ of §1.1
converges in probability to a finite $\zeta_0$ by Lemma 2 on the deletion.
The limiting denominator is nonzero almost surely by the independent site.
The present hypothesis implies $\Im\zeta_0>0$ almost surely. The conditional
Gaussian integral of $\Im(q_x-\zeta_s)^{-1}$ is bounded by $\pi W$ and
continuous at such $\zeta_0$. Thus the means of the nonnegative diagonals
converge to those of $J$, implying $L^1$ convergence by convergence in
probability and truncation. For off-diagonals use domination by half the
sum of the two diagonals, giving uniform integrability as well.

⟨1⟩2. **Existence of a common limit for the two signs.** For a covariant
kernel $A$ whose row at $o$ consists of bounded measurable functions at
finitely many fixed positions, take squared seminorm
$$
                 \|A\|_J^2=\mathbb E(A J A^*)_{oo}.
$$
Every such row has a unique covariant extension by magnetic translations,
since their scalar commutation factors cancel on conjugation. Factor out
the nullspace and complete. For all $x,y$ the map $A\mapsto(AJ)_{xy}$
extends into $L^1$, since its norm is at most
$\|A\|_J\sqrt{\mathbb E J_{yy}}$ by positivity, covariance and
Cauchy–Schwarz. This does not require $J$ to be an operator on $\ell^2$.

⟨2⟩1. Left multiplication by $K_0$ is bounded of norm at most four.
Each of the four bonds acts isometrically by covariance. Self-adjointness
follows by moving the finite hopping sum around the expected root entry
of $A J B^*$ using the same translation identity as in §1.1. All summands
are integrable by the preceding bounds. Left multiplication by the real
diagonal is multiplication of a row by $q_o$. It is self-adjoint on its
natural domain, as seen from the spectral projections multiplying by
$\mathbf1_{q_o\in I}$. They are contractive and countably additive strongly
on the dense rows by bounded convergence, hence on the completion.
Write $\widetilde K$ for their spectral integral plus the bounded hopping.

⟨2⟩2. At each fixed $s>0$ the covariant kernel $G_s^\sigma V$ defines
a vector of this Hilbert space, and equals
$(\widetilde K-E-i\sigma s)^{-1}V$. To check this, truncate its row in
the displacement. The uniform exponential envelope (3) and the uniform
mean bound on $J_{zz}$ give convergence in row norm by the triangle
inequality, also after multiplication by $q_o$. For the latter use
$\sup_z\mathbb E q_o^2 J_{zz}\le\pi W\lambda^2$ by conditioning at $z$
for $z\ne o$, and at $o$ using
$\sup_t t^2\rho_\lambda(t)\le W\lambda^2$ for the Gaussian density
$\rho_\lambda$. Both estimates follow first for $Q_s$ and then by Fatou.
Truncation also shows the image under $A\mapsto AJ$ is the usual
absolutely converging row product. The inverse equation passes term by
term since there are only four neighbours on the left. This proves the
claimed identity and handles the unbounded diagonal.

⟨2⟩3. By spectral calculus,
$-i\sigma s(\widetilde K-E-i\sigma s)^{-1}V$ converges in row norm to the
orthogonal projection of $V$ on $\ker(\widetilde K-E)$, with the same
limit for both signs. The entry maps therefore give a common $L^1$ limit
$Y$ of $Y_s^\sigma$. This argument concerns a projection on the space of
rows. Almost sure nullity of the plane spectral singleton would not
justify setting this projection to zero.

⟨1⟩3. **Finite changes determine a same-sign product.** Fix $j$ and real
$t\ne0$. Let primes denote evaluation at $q+t\delta_j$. Use $L=L_j^\sigma(t)$
of (6), and $L_s$ with $R^\sigma$ replaced by $G_s^\sigma$ there.
Write $\gamma=t/(1+tR^\sigma_{jj})$. By (6), the inverse update and
absolute convergence at fixed $s$,
$$
   L_s^{-1}(Y_s^\sigma)'(L^*)^{-1}
      =Y_s^\sigma-\gamma\,
          \big(-i\sigma sG_s^\sigma V R^\sigma\big)_{\cdot j}
                                   J_{j\cdot}.                     \tag{14}
$$
The inverses multiplying the left side are identity plus a single
column or row. All products involving them outside the positive-height
Green function use finite sums entry by entry. Within the other
products (3), Lemma 2 step 3 and the $J$ bound give absolute
convergence. For instance insert $G_s'=L_sG_s$ and $J'=LJL^*$,
and expand the middle $L=1-\gamma R^\sigma_{\cdot j}\delta_j^*$.

⟨2⟩1. By (5) the convergence on the primed field also holds in
probability. The left side of (14) converges in probability entry by
entry and $J_{jj}>0$. Taking just column $j$ of this identity with
$t=1$ shows every entry of $s(G_s^\sigma V R^\sigma)_{\cdot j}$ has
a finite probability limit. By Lemma 3 that limit is zero. Inserting
this in (14) for every fixed $t$ gives the simultaneous laws
$$
              Y(q+t\delta_j)=
              L_j^+(t) Y(q)L_j^+(t)^*
             =L_j^-(t) Y(q)L_j^-(t)^*.                            \tag{15}
$$
For countably many rational $t$ and sites take the same full set.
A nonzero limiting imaginary part at the varied site was essential in
this step.

⟨1⟩4. **Both laws force a scalar.** The two right sides of (15) are
rational functions of $t$ with no real poles. Equate derivatives at zero,
using $R-R^*=2iJ$. For all $x,y,j$,
$$
                J_{xj}Y_{jy}=Y_{xj}J_{jy}.                       \tag{16}
$$
Putting $x=j$ or $y=j$ gives $Y_{xj}=h_j J_{xj}$ and
$Y_{jy}=h_j J_{jy}$ where $h_j=Y_{jj}/J_{jj}$. Hence $h_x=h_j$
whenever $J_{xj}\ne0$.

⟨2⟩1. If $J_{xj}=0$ at the original field, apply (6) and (15)
with $t=1$, $\gamma=1/(1+R_{jj})$. The new $J'_{xj}$ is
$-\gamma R_{xj}J_{jj}/(1+\overline{R_{jj}})\ne0$ by Lemma 2.
The new ratios at $x,j$ are therefore equal by (16) and equivalence
of the shifted law. At $j$ the ratio is unchanged. At $x$ the two
new diagonals are
$$
 J'_{xx}=J_{xx}+|\gamma R_{xj}|^2J_{jj},\qquad
 Y'_{xx}=Y_{xx}+|\gamma R_{xj}|^2Y_{jj}
$$
since the original cross entries vanish. Substitution gives $h_x=h_j$
also in this case.

⟨2⟩2. The common finite ratio is invariant under translations by
covariance of $Y,J$. Thus it is constant almost surely by iid ergodicity
as in Lemma 2, applied to rational sublevel sets of real and imaginary
parts. Inversion $x\mapsto -x$ preserves the Landau-gauge hopping and
the law, and sends $V$ to $-V$. It therefore reverses the root ratio,
by the definitions and uniqueness of the probability limit. The constant
is zero. This proves (13).

⟨1⟩5. For $0<s\le b$ the scalar bound $s Q_s\le b Q_b$ and §1.1 give
$$
    0\le s\mathcal T(V Q_s V Q_s)
        \le \mathbb E(V b Q_b V Q_s)_{oo}.
$$
At fixed $b$, step 1 and (3) allow passage to $J$ on the right, by
absolute summation of a uniform exponential envelope times $\pi W$.
But $b Q_b V J=(Y_b^++Y_b^-)/2$. The root pairing with $V$ involves
just two entries and tends to zero by (13) as $b\downarrow0$.
**QED** by ⟨1⟩1–5.

## 4. The real boundary alternative

**Lemma 5.** Suppose $J=0$ almost surely. For every coordinate velocity
$V=V_i$, $s\mathcal T(V Q_s V Q_s)\to0$. More precisely, for *any*
covariant self-adjoint kernels $A_s$ with
$-c Q_s\le A_s\le c Q_s$ for some fixed finite $c\ge0$, one has
$\mathbb E(V A_s)_{oo}\to0$.
This proof includes the case of a nonsummable retuned column.

⟨1⟩1. **The root measure.** The one-site formula gives
$G_s(y,y)=1/(q_y-\zeta_{y,s})$, where $\zeta_{y,s}$ depends only on
the exterior of $y$. Its probability limit $\zeta_y$ is finite and real
by Lemma 2 and the present hypothesis. Define $\nu_y$ by drawing the
exterior in its original law, multiplying that law by
$\pi\rho_\lambda(\zeta_y)$ and setting $q_y=\zeta_y$.
The exterior marginal of $\nu_y$ is equivalent to product measure.
On bounded continuous cylinder tests,
$$
             Q_s(y,y)\,d\mathbb P\ \longrightarrow\ d\nu_y.
                                                                    \tag{17}
$$
In fact the conditional integral at $y$ is convolution with a Cauchy
density times $\pi$. The centre and width converge in probability to
$\zeta_y$ and zero. Along any almost surely converging subsequence the
conditional integral converges by continuity, with absolute bound
$\pi W$ times the test norm. This proves (17).

⟨2⟩1. Put $u^{(y)}_x=R_{xy}/R_{yy}$ in the original law, using the
version independent of $q_y$ given by Schur complementation, so
$u^{(y)}_y=1$. The row ratio
$\overline{R_{yx}/R_{yy}}$ agrees with this on the exterior law
since $R=R^*$. Their positive-height analogues $u_+,u_-$ respectively
are likewise independent of $q_y$ by the same Schur complement and
converge in probability. For each fixed pair,
$$
       Q_s(x,y)\,d\mathbb P\ \longrightarrow\
                         u^{(y)}_x\,d\nu_y.                        \tag{18}
$$
Indeed at positive height,
$$
 Q_s(x,y)=\frac{u_++u_-}{2}Q_s(y,y)
         +\frac{u_+-u_-}{2i}\Re G_s(y,y).
$$
For a bounded cylinder test $f$ with bounded first derivatives, the
conditional integral at $y$ of $f\Re G_s(y,y)$ is bounded in absolute
value by
$2\sup |\partial_{q_y}(f\rho_\lambda)|+\|f\|_\infty$.
On the interval of radius one about $\Re\zeta_{y,s}$ subtract the value
of $f\rho_\lambda$ at that centre by oddness of the kernel and use the
derivative bound. Outside, the real kernel is at most one in modulus.
The second term thus tends to zero in probability after this conditional
integration. The first converges by step 1 and the exterior ratios.
The **whole** integrated entry is uniformly integrable on the exterior:
on an exterior event $D$ its absolute integral is at most
$\|f\|_\infty\pi W\sqrt{\Pr(D)}$ by
$|Q_s(x,y)|^2\le Q_s(x,x)Q_s(y,y)$ and conditional averaging at $y$.
This proves (18) on these tests. One can first use smooth tests continuous
on the compactified coordinate lines $[-\infty,\infty]$. They are
uniformly dense in continuous cylinder tests there by taking polynomials
in $\arctan q_x$ on finitely many coordinates. This will suffice below.

⟨2⟩2. The $u^{(y)}_x$ are nonzero $\nu_y$-almost everywhere by Lemma 2
and the exterior equivalence. For $x\ne y$, eliminate the complement of
$\{x,y\}$ and take the limit as in Lemma 2, step 4. With $x$ first the
limiting denominator is
$$
          \begin{pmatrix}q_x-a&-b\\-\bar b&q_y-d\end{pmatrix},
               \qquad a,d\in\mathbb R,\quad b\ne0.
$$
It is Hermitian since its inverse is, and the off-diagonal entry is
nonzero almost surely by Lemma 2. All three parameters are measurable off
both sites. Then
$$
  \zeta_y=d+|b|^2/(q_x-a),\qquad u^{(y)}_x=b/(q_x-a),\qquad
             d\nu_x=|u^{(y)}_x|^2\,d\nu_y .                       \tag{19}
$$
For the last identity substitute $q_y=d+|b|^2/(q_x-a)$ in the formula
for $\nu_x$, separately on the two half-lines. The derivative in
modulus is $|b|^2/(q_x-a)^2$, both Gaussian densities are retained,
and the inverse relation is exactly the other graph. All exterior null
sets used here are also null for the indicated graph projections.

⟨1⟩2. **Rank one and covariance.** Put $\nu=\nu_o$, $u=u^{(o)}$,
$r_x=|u_x|^2$. The limiting matrix of measures of $Q_s$ is
$uu^* d\nu$. Indeed it is positive by testing finite blocks against
nonnegative continuous functions, then by regularity on the compactified
countable product. By (18) its column at $o$ is $u\,d\nu$, and by
(19) its diagonals are $r_x\,d\nu$. In every finite block containing
$o$, subtraction of the outer product of that column from the density
leaves a positive matrix with zero diagonal by the scalar Schur
complement. Thus the remainder vanishes. The measures live on the
original product since the diagonals do, and off-diagonal variation is
bounded by half the sum of corresponding diagonal measures.

⟨2⟩1. From any sequence of the $A_s$ extract a subsequence of entry
measures on the compactified product, using the uniform variation bounds
coming from $0\le cQ_s\pm A_s\le2cQ_s$ and a countable dense set of
continuous tests. The limiting density relative to $\nu$ lies between
$-cuu^*$ and $cuu^*$ on finite blocks. It must be $h uu^*$ with one
real $|h|\le c$ given by the root entry. All finite-block statements
hold together by countability. Translation of (17)–(19) and of the
tested $A_s$ gives
$$
        (S_y)_*(r_y\nu)=\nu,\qquad
        r_{x+y}=r_y(r_x\circ S_y),\qquad h\circ S_y=h
                                      \quad\nu\text{-a.e.}           \tag{20}
$$
Indeed translate the entries at $y$ to the root, first on continuous
tests, then on Borel sets by uniqueness of measures. Apply the first
formula also to the diagonal at a displaced $x$, and to the limiting
root of $A_s$, to obtain the other two. Positivity of $r_y$ gives
equivalence of the shifted measures. For the full column relation,
translation gives $T_y^*uu^*T_y=r_y (u\circ S_y)(u\circ S_y)^*$
by the same calculation at each pair of entries. This keeps the
magnetic phases in the column.

⟨2⟩2. On the graph $(K-E)u=0$ entrywise. Divide the column equation
at positive height by its root entry. The off-root terms have the
exterior limits of step 1.1 and the remaining row becomes zero when
$q_o=\zeta_o$. This assertion passes through the probability limits
using only finitely many terms per equation.

⟨1⟩3. **Summability alternative.** Either $\sum_x r_x<\infty$ almost
surely under $\nu$, or it diverges almost surely. To check this condition
on the original exterior all but one nonroot variable $t=q_j$. Each
$u_x$ is a ratio with an affine numerator in $t$ and one common affine
denominator for all $x$. Indeed $u$ off the root is the resolvent of the
root deletion applied to the fixed column $A_\phi(\cdot,o)$ on that
deletion, at the limiting upper boundary. Eliminate also $j$ and use the
rank-one formula at positive height. Every coefficient has a finite
probability limit by Lemma 2 on the double deletion, with the denominator
$t-\zeta$ for a finite exterior-measurable $\zeta$. Thus the assertion
holds off a null set by uniqueness of limits and Fubini, jointly for all
$x$. Square summability at two distinct regular $t$ implies it for
every regular $t$ by linear interpolation of the numerators. Otherwise
the conditional probability is zero. Consequently the summability
event is unchanged almost surely under resampling any nonroot variable.
Finite replacements and independence make it independent of every
finite cylinder and hence of itself. Transfer the resulting zero-one
statement by exterior equivalence.

⟨1⟩4. **Divergent case.** Here $h$ must be constant. We give the
argument because $\nu$ need not be invariant without the weights. For
$F\ge0$ put
$$
    A_L F=\frac{\sum_{y\in B_L}r_y F(S_yq)}
                        {\sum_{y\in B_L}r_y}.
$$
By (20), $\int A_L F\,d\nu\le4\int F\,d\nu$. In fact after the
change of root the multiplier of $F$ is
$\sum_{z\in B_L}r_z/(\sum_{x\in z+B_L}r_x)$ with $z=-y$.
Partition the square by the two coordinate signs assigning zero to the
nonpositive side. Each denominator contains the mass of its entire
piece, proving the bound.

⟨2⟩1. For an invariant indicator $F$ approximate it within $2^{-k}$
in $L^1(\nu/\nu(1))$ by cylinder functions $f_k$ in $[0,1]$.
Fix a nonroot $j$. For each $k$ omit from the numerator of $A_Lf_k$
all summands where the translated cylinder depends on $q_o$ or $q_j$.
There are finitely many for fixed $k$, and their relative mass tends
to zero by divergence. Choose $L=L_k$ giving expected relative mass
at most $2^{-k}$ in the normalised law. Since $A_L F=F$, the modified
averages converge almost surely to $F$ by the summable errors.

⟨2⟩2. Insert the root graph and hold all other exterior variables
except $t=q_j$ fixed. The remaining cylinder coefficients are independent
of $t$. By step 3 the modified averages are ratios $P_k(t)/Q_k(t)$ of
polynomials of degree at most two with $0\le P_k\le Q_k$, after
cancelling the squared common denominator. Normalise both by the supremum
of $Q_k$ on $[-1,1]$, positive because the denominator sum contains
$r_o=1$ before cancellation. Take a subsequence converging in coefficients
by finite-dimensional norm equivalence, with denominator limit $Q$
nonzero. For almost every such exterior this ratio converges to the
indicator at almost every $t$ by Fubini and equivalence of the exterior
measure. Hence $P(P-Q)$ vanishes identically and $P=0$ or $P=Q$.
The indicator is constant in $t$ almost everywhere. Apply the replacement
argument of step 3 to every $j$ and then apply this to rational sublevel
sets of $h$. This proves constancy.

⟨2⟩3. Now $\int h(Vu)_o\,d\nu=0$. Indeed the field integral without
$h$ is the limit of $\mathbb E(VQ_s)_{oo}$ by (18), and this is zero
by inversion symmetry at every height. This handles the divergent case.

⟨1⟩5. **Summable case.** Write $L=\sum_x r_x$. The vector $u$ lies in
the domain of $K$ since it solves the equation entrywise and hopping is
bounded. The expectation of the velocity in $u$ is zero: replace $X_i$
by its bounded clipping, which preserves the diagonal domain, compute
the commutator on the eigenvector, and pass in the uniformly bounded
commutator by strong convergence. Thus $u^*Vu=0$ for each such vector.
For any integrable $F$ on the graph, (20) gives
$$
              \int\sum_y \frac{r_y}{L} F(S_y q)\,d\nu
                          =\int F\,d\nu .
$$
Indeed $L\circ S_y=L/r_y$ and $(1/L)\circ S_{-y}=r_{-y}/L$.
Use Tonelli for nonnegative tests, then absolute integrability.
Take $F=h(Vu)_o$, integrable by (19) and the two velocity bonds.
The full translation law in step 2.1 gives
$r_y F(S_y q)=h\overline{u_y}(Vu)_y$.
The sum divided by $L$ thus vanishes pointwise, proving
$\int h(Vu)_o\,d\nu=0$ also in this case.

⟨1⟩6. Pair the extracted limit of $A_s$ with the two bonds of $V$.
Steps 4–5 give zero for every subsequential limit, hence the asserted
limit. Take $A_s=sQ_s V Q_s$. It has
$-2Q_s\le A_s\le2Q_s$ since $sQ_s^2\le Q_s$. **QED** by ⟨1⟩1–6.

## 5. Proof of Theorem 1

⟨1⟩1. By Lemma 2 the hypotheses of either Lemma 4 or Lemma 5 hold.
Together these give $s\mathcal C(E,s)\to0$. For any $s>0$ the two
summands are nonnegative by §1.1. The bound $s Q_s\le1$ gives
$s\mathcal C(E,s)\le8\mathcal T(Q_s)\le8\pi W$. The clipped coordinate
commutator identity from Lemma 3 step 3.1 here yields
$$
           X_i G_s\delta_o=-iG_s V_i G_s\delta_o .
$$
Indeed $[X_i,G_s]=G_s[K,X_i]G_s$ with the clipped version first.
The clipped hopping commutators converge strongly and are uniformly
bounded. The square of the column norm on the right, averaged and
multiplied by $s^2$, is $\mathcal T(V_i Q_s V_i Q_s)$ by cyclicity
and normality. Sum in $i$. The same squared spatial sum holds for the
adjoint by covariance and reversing the displacement.

⟨1⟩2. **Fermi step.** The scalar representation
$$
    P=\tfrac12-\frac1\pi\int_0^\infty \Re G_t\,dt
$$
holds in the strong sense of truncating at both ends by integrating
$(b-E)/((b-E)^2+t^2)$ and using the spectral theorem. The singleton
has zero projection almost surely. For $b_0=a/r$, the part
$0<t<b_0$ on $\delta_o$ has mean squared norm, including the factor
$1/\pi$, at most
$$
     \frac{W}{\pi^2}\int_{\mathbb R}
             \min(2,b_0/|y|)^2\,dy=\frac{8 W b_0}{\pi^2}.
$$
Indeed integrate the scalar kernel first to get the arctangent, bounded
by both $\pi/2$ and $b_0/|y|$, then use site averaging from §1.1.

⟨2⟩1. For the part $t\ge b_0$ restrict the output to the exterior of
$B_r$. The $L^2(\mathbb P;\ell^2)$ norm of the restricted real-part
column is at most $\sqrt{\mathcal C(E,t)}/(tr)$ by step 1 and the
triangle inequality on the two signs. This is integrable at infinity by
the uniform bound there. The integral triangle inequality, multiplication
by $\sqrt r$ and substitution $v=rt$ give (2). For any fixed $a>0$
dominated convergence with integrable bound
$\sqrt{8\pi W}\,v^{-3/2}$ makes the integral tend to zero.
Now send $a\downarrow0$. This proves $r\mathcal B_r(E)\to0$.
Finally the truncated second moment is bounded above by
$\sum_{k=0}^{r-1}(2k+1)\mathcal B_k(E)$ for integer $r$ by expanding
the integer square. The summands tend to zero. Divide by $r$ and use
Cesàro convergence, extending to real $r$ by flooring.

⟨1⟩3. **QED** by ⟨1⟩1–2 and Lemmas 2–5. The proof uses no exchange of
a plane and a torus, no symmetry of directed propagators within a sample
and no Hall information.

**A second formulation.** For the spectral projection
$P_s=\mathbf1_{[E-s,E+s]}(K)$,
$$
             s^{-1}\mathcal T( P_s V_i P_s V_i )\longrightarrow0.
                                                                    \tag{21}
$$
This follows by monotonicity on the two positive factors and
$P_s\le2s Q_s$. It controls the average squared norm of the compressed
velocity, with both energies restricted to the same window. In particular
this conclusion is about a nonnegative quantity even when the expected
signed current already vanishes by inversion. At $E=0$ it holds without
selecting a branch or postulating a split.

**Consistency check.** The factor $s$ on the current in (1) is essential
to this argument. In Lemma 4 step 5 the available domination is
$sQ_s\le bQ_b$ for fixed $b$ and all $0<s\le b$. Replacing the left
side by $Q_s$ would require a constant at least $b/s$ at the cut.
In Lemma 5 the same loss occurs in $sQ_s^2\le Q_s$. The current
criterion of [Campaign 7](../../campaign7/notes/current-transport.md)
would need a saving on $\mathcal C$ itself. None of the estimates above
contradicts a positive logarithmic average of $\mathcal C$.

## 6. Uniformity, including changes of coupling and flux

**Theorem 6 (derived here).** For $0<\gamma\le\Lambda<\infty$, all the
limits in (1) and (21) are uniform jointly over
$$
          E\in\mathbb R,\qquad \phi\in\mathbb R,
                       \qquad \gamma\le\lambda\le\Lambda .
                                                                    \tag{22}
$$
This supplies no numerical rate. In particular there is no assertion
uniform down to the clean model. All fields in this section are coupled
using the same standard normals $v$ and $q=\lambda v$.

⟨1⟩1. **Continuity with one tested energy.** Consider any converging
sequence $(E_n,\phi_n,\lambda_n)\to(E,\phi,\lambda)$ in (22) and any
$s_n\downarrow0$, allowing arbitrary sequences tending to zero. Write
$Q^{[n]}$ for the varying $Q_{s_n}$. As matrix measures on the field of
standard normals,
$$
 Q^{[n]}d\mathbb P\ \longrightarrow       \begin{cases}
           J\,d\mathbb P &\text{in the positive case at the limit},\\
           uu^*\,d\nu &\text{in the real case at the limit}.
       \end{cases}                                                \tag{23}
$$
Here $\nu$ from Lemma 5 is pushed to the field $v=q/\lambda$, and
convergence is weak on the compactified product, entry by entry. We
include the tested extension of the Cayley argument of
[CHANNEL Theorems 7–8](../../campaign7/proofs/CHANNEL.md#theorem-7-a-single-finite-size-test-on-compact-energy-sets).
At a positive limiting imaginary part, convergence of the unaveraged
resolvent in probability along the parameter sequence is not needed.

⟨2⟩1. For a fixed finite vector $w$ let $Y^{[n]}$ be the transform in
Lemma 2 with vector $w$ at the varying parameters. For every integer
$j\ge1$, $(Y^{[n]})^j$ converges weak-star to $Y_0^j$ with $Y_0$ the
fixed-parameter boundary transform. Indeed the screening estimate (4)
holds for the $j$th powers with error $8j/(mb)$ by the disk mean and
the difference of powers. In the $v$ variables the shift direction is
$b\mathbf1_{B_m}/\lambda_n$. For fixed $m,b$ its Cauchy-averaging
preadjoints converge strongly on $L^1$ to the limiting preadjoint. At fixed
real shift multiplier this follows on bounded continuous cylinders by
(5), $L^2$ continuity of the densities and bounded convergence. Extend
by the preadjoint norm one and integrate in the multiplier. At fixed
height $b>0$ the comparison transform at $s_n+b$ converges pointwise,
since the operators converge on the common finite support core and
the inverse norms are uniformly bounded. Pass to any extracted weak-star
limit of the powers. Its Cauchy average differs from $Y_b^j$ by at most
$8j/(mb)$. Send $b$ to zero with $m=\lceil A/b\rceil$, then $A$ to
infinity as in Lemma 2 step 2. This identifies the weak-star limit
uniquely as claimed.

⟨2⟩2. Write $h=w^*G_s w$ at any of the parameters, with $s>0$.
For $d>0$, $h_d=h/(1-id h)$ is a uniform limit of polynomials in the
Cayley transform on the closed disk. In fact the inverse transform gives
the rational function
$$
               h_d=\frac{-i(Y-1)}{(1+d)+(1-d)Y}.
$$
The denominator admits a geometric series for its reciprocal there.
For a real finitely supported array $a$, test against
$F(v)=\exp(i\sum a_xv_x)$. If $w$ has support of size $m\ge1$ then
$$
       |\mathbb E F(h-h_d)|
          \le d\|w\|^4\exp\{m/(2\gamma^2)+\|a\|_1/\gamma\}.
                                                                    \tag{24}
$$
Condition as in Lemma 2 step 3 on the exterior and centred differences
of the $q$ coordinates in the support. Shift the integration line of their
Gaussian mean from $\mathbb R$ to $\mathbb R-i$. The compression is
$(tI-Z)^{-1}$ and $\Im h\ge0$ throughout the strip. Hence the denominators
$1-id h$ have modulus at least one. The vertical sides tend to zero by
Gaussian decay and the fixed bound $\|w\|^2/s$ on $h$. On the new line
$|h|\le\|w\|^2$, $|h-h_d|\le d\|w\|^4$. The two remaining factors in
(24) are the costs of shifting the density and the test, respectively.

⟨2⟩3. Step 1 for the powers, followed by (24) and $d\downarrow0$,
shows that $\mathbb E F h$ along the varying sequence and at fixed limiting
parameters with height tending to zero have identical limits. Indeed both
are within the right side of (24) of the same limit for $h_d$. Conjugate
the tests as needed and polarise to get the same conclusion for $Q$.
For the diagonal measures the uniform bounds
$$
      \mathbb E Q_s(x,x)\le\pi W_* ,\qquad
      \mathbb E v_j^2 Q_s(x,x)\le\pi W_* ,\qquad
                     W_*=(\gamma\sqrt{2\pi})^{-1}
$$
follow as in Lemma 4 step 2.2. The off-diagonal measures are dominated
in variation by half the two diagonals. Thus every subsequential weak
limit on the compactified product is supported on the finite-coordinate
lines, and the Fourier tests pass to it by continuous truncation on
their finite supports, with errors bounded by the second moments.
Uniqueness for these tests follows from Fourier uniqueness on each
finite product (convolve with an arbitrarily narrow Gaussian and invert
its integrable transform), then cylinder uniqueness. At the fixed
parameters the limits were identified in Lemmas 4–5. This proves (23).

⟨1⟩2. **The current in bounded parameter ranges.** In the real case
at the limiting parameters, repeat Lemma 5 from step 2.1 using (23)
and $A_n=s_n Q^{[n]} V_i^{[n]} Q^{[n]}$. The covariance passes to the
limit on each finite displacement because the magnetic phases converge.
Domination by $2Q^{[n]}$ holds at every $n$. The same scalar $h$ argument
on the limiting graph gives
$\lim_n\mathbb E(V_i^{[n]} A_n)_{oo}=0$.

⟨2⟩1. In the positive case, use Lemma 4 step 5 with fixed $b>0$ and
$n$ large enough that $s_n\le b$. The upper bound tends to
$\mathbb E(V_i bQ_b V_i J)_{oo}$ at the limiting parameters. Indeed first
truncate the product by (3) at height $b$ and the uniform variation
bounds of step 1.3. Each remaining entry of $V_i^{[n]} bQ_b^{[n]} V_i^{[n]}$
is uniformly approximable by continuous cylinder functions on the
compactified field, converging with the parameters. To see this, cut
bonds at a sufficiently large square, using (3) and the inverse identity
to bound the error by a constant depending on $b$ and the fixed entry
times the perimeter times an exponentially decreasing function of the
distance to the cut. In the finite square, coordinates going to either
infinity decouple by Schur complementation. The block inverse on those
coordinates tends to zero by factoring its diagonal, since $\lambda_n\ge
\gamma$ and all hopping entries are uniformly bounded. The remaining
inverse is continuous by its nonzero height. This proves the claimed
continuous extensions and uniform parameter convergence by compactness.
Now apply (23). Sending $b\downarrow0$ gives zero by Lemma 4.

⟨1⟩3. **Remote energy.** For $E\ne0$ and any $s>0$,
$$
 \mathcal T(Q_s(E))
 \le \frac4{|E|}+\pi W_*
 \left(\frac{16}{\sqrt{\gamma |E|}}
                    +e^{-E^2/(32\Lambda^2)}\right).               \tag{25}
$$
In the root Schur formula the correction to $E+is$ has expected square
root of modulus at most $8\sqrt{2/\gamma}$ by Lemma 2 step 3 applied
to the four-site vector of norm two on the root deletion. Thus the
probability of a correction larger in modulus than $|E|/2$ is at most
$16/\sqrt{\gamma |E|}$. On this exterior event use site averaging.
On its complement the real part of the centre has modulus at least
$|E|/2$. For $|q_o|\le |E|/4$ use the inverse distance bound, and
outside this range bound the density by $W_* e^{-E^2/(32\Lambda^2)}$
in the Cauchy integral. This gives (25).

⟨1⟩4. The bound $s\mathcal C\le8\mathcal T(Q_s)$ handles $|E|\to
\infty$ by (25). Otherwise a sequence contradicting uniform convergence
has a subsequence of converging parameters since the flux is periodic.
Step 2 rules this out. Use (2) with the uniform constant $W_*$ and
the same integral domination as in §5 to get the uniform Fermi tail.
The Cesàro and sharp window bounds there are uniform as well.
**QED** by ⟨1⟩1–4.

## 7. A directed-scattering obstruction at zero under the full Gaussian law

This section tests a possible route to a small $p_n(0)$. At zero the
law is invariant under a checkerboard transformation reversing the
scattering direction. One might try to exploit this symmetry for an
averaged decrease of the quadratic port energy. The following sign check
uses the actual flux and integrates **all** the site variables. The
conditional identity is also in
[Campaign 6 A1 §9](../../campaign6/proofs/A1.md#9-planar-capacity-after-exact-conditional-gaussian-averaging)
with a conditional counterexample away from zero. We derive the needed
identity on this patch. The sign below holds even after matching the
single reference port to the exact Gaussian mean.

**Proposition 7 (derived here).** Use an open unit plaquette, flux
$2\pi/3$, iid $q_x\sim N(0,\lambda^2)$ and $f(x)=x_1-x_2$. Retain unit
ports at $(1,0),(0,1),(1,1)$, with values $1,-1,0$ respectively.
In the reference experiment give $o$ one port, with $f(o)=0$, real
site value and positive absorption specified in step 1 below. In the
closed experiment use the true Gaussian site at $o$ and no port there.
For either system the port scattering matrix and its energy are
$$
 S=1+2iY^*(K_{\rm patch}-E-iYY^*)^{-1}Y,\qquad
 \mathcal E_S(f)=\tfrac12\sum_{j,k}|S_{jk}|^2(f_j-f_k)^2 ,
$$
where $Y$ sends a port to the corresponding site vector times the square
root of its absorption. For every $|E|\le 1/10$ and $0<\lambda\le1/4$,
$$
  \mathbb E\mathcal E_{\rm closed}(f)
          -\mathbb E\mathcal E_{\rm ref}(f)
           > \tfrac7{100}\lambda^4 .                              \tag{26}
$$
At $(E,\lambda)=(0,1/5)$ the difference exceeds $14/10^5$.
This refutes a one-step averaged decrease for arbitrary finite patches
and affine data. It does not refute a large-square estimate, a multistep
estimate with cancellations or localisation.

⟨1⟩1. **The exact reference.** In the order of the three retained
sites above put $a,b,c$ equal to their site variables minus $E$, and
put $d=q_o-E$. Up to diagonal gauges and possibly conjugating all bonds,
write
$$
  \omega=(-1+i\sqrt3)/2,\quad h_0=(1,1,0)^t,\quad
  M=\begin{pmatrix}
     a-i&0&-\omega\\
     0&b-i&-1\\
     -\bar\omega&-1&c-i
  \end{pmatrix},\qquad
  \zeta=h_0^*M^{-1}h_0,\qquad g=\Im\zeta>0 .
$$
Indeed any three bonds on a tree can be gauged to unit hopping, leaving
the flux on the fourth. Reversing the flux interchanges transposed
scattering matrices and preserves both energies. Since $\Im M=-1$,
$$
  h=M^{-1}h_0,\quad k=M^{-*}h_0,\qquad
                   g=\|h\|^2=\|k\|^2 .
$$
Given $a,b,c$, take $s_d=(d-\zeta)^{-1}$,
$m=\mathbb E_d s_d$, $v_* =\mathbb E_d|s_d-m|^2$. Choose the reference
root diagonal including the subtraction of $E$ and the absorption to
be $\zeta+1/m$. Its imaginary part is $-g v_*/|m|^2<0$, since
$\Im m=g\mathbb E_d|s_d|^2>0$ and $s_d$ is nonconstant.

⟨2⟩1. Both inverses exist by $g>0$ and the Schur formula. The two
scattering matrices are unitary by subtracting the inverse and its
adjoint, using $\Im G=G^*YY^*G$. The closed compression on retained
ports is $S_d=1+2i M^{-1}+2i h k^*s_d$. That of the reference is
$\mathbb E_d S_d$ by its choice. With $F=\operatorname{diag}(1,-1,0)$,
the energy on either system equals
$\operatorname{tr}(F^2-F S_{\rm comp} F S_{\rm comp}^*)$ by the row
and column sums and $f(o)=0$. Thus the conditional energy change is
$$
                  -4v_*(h^*Fh)(k^*Fk).
$$
All energies are bounded by $8$ by unitarity and the range of $f$.

⟨1⟩2. **Cofactors.** Write $D=\det M$ and $Q_d=D(d-\zeta)$. Then
$$
 \begin{split}
 D&=(a-i)(b-i)(c-i)-(a-i)-(b-i),\\
 Q_d&=dD-(c-i)(a+b-2i)+3,\\
 U&=(b-a)((a+b)(c^2+1)-3c),\qquad H=\sqrt3(a+b+2c),\\
 |D|^2 h^* Fh&=U-H,\qquad |D|^2 k^*Fk=U+H .
 \end{split}                                                       \tag{27}
$$
For the first two use determinant expansion or a Schur complement.
In $D h$ the first two entries are
$(b-i)(c-i)-1+\omega$ and $(a-i)(c-i)-1+\bar\omega$.
Subtract their squared moduli, and repeat with $i$ reversed in the
diagonal variables for $\bar D k$. This gives (27).
For $d'$ an independent copy of $d$, the variance identity
$v_*=\tfrac12\mathbb E_{d,d'}|s_d-s_{d'}|^2$ now gives the full
change as
$$
      2\mathbb E\frac{(d-d')^2 (H^2-U^2)}
                            {|Q_d|^2|Q_{d'}|^2}.                  \tag{28}
$$
The two squares in the numerator have different behaviour. At $E=0$
the odd term $H$ has zero mean but enters **squared**.

⟨1⟩3. **Denominators and a weighted mean.** Uniformly in the five
variables,
$$
                |Q_d|\ge g|D|\ge
                         4/\sqrt{1+(a^2+b^2)/3}.
                                                                    \tag{29}
$$
Cauchy–Schwarz gives $g\ge\|h_0\|^4/\|M^*h_0\|^2=4/(3+a^2+b^2)$.
On expanding,
$$
 |D|^2=(1+a^2)(1+b^2)c^2-2(a+b)(1+ab)c
                  +4(a+b)^2+(3-ab)^2 .
$$
Minimise in $c$ using $(1+ab)^2\le(1+a^2)(1+b^2)$ to obtain
$|D|^2\ge9+3(a^2+b^2)+a^2 b^2$. This proves (29), and in particular
both terms in (28) are integrable.

⟨2⟩1. Define the nonnegative weight $w=(d-d')^2 H^2$ and numbers
$$
    A=\mathbb E w,\qquad B=\mathbb E w |Q_d|^2,\qquad
    C=\mathbb E (d-d')^2 U^2 (1+(a^2+b^2)/3)^2 .
$$
Under the probability with density $w/A$ the two squared denominators
have identical means $B/A$. Their product is at most the square of
their arithmetic mean. Jensen's inequality for the inverse square,
followed by (29) for the term being subtracted, bounds (28) below by
$$
                         2A^3/B^2-C/128.                           \tag{30}
$$

⟨1⟩4. **Exact scalar calculation.** Put $z=\lambda^2$.
All five diagonals are independent $N(-E,z)$. Direct multiplication gives
$A=36z^2+96E^2 z$. For clarity the remaining arithmetic is given by the
following finite recurrence and bounds, reproducible in
[the exact check](../checks/CENTRE/plaquette.py). On each monomial
$\prod t_i^{m_i}$ replace it by $\prod L_{m_i}$, with
$$
      L_0=1,\quad L_1=-E,\quad
             L_{k+1}=-E L_k+kz L_{k-1} .
$$
This recurrence follows from one Gaussian integration by parts.
For each polynomial $P$ in the first column, after this replacement
and collection, sum its positive coefficients of $E^i z^j$ weighted
by $10^{-i}16^{-j}$. All powers of $E$ are even by simultaneous sign
reversal. The divisions below cancel factors, as is also seen by the
centred Gaussian differences $d-d'$ and $b-a$ in the relevant squares.
Writing $B_0=B|_{E=0}$ the resulting upper bounds are

| $P$ | Positive coefficient sum with weights | Strict upper bound |
| --- | ---: | ---: |
| $B_0/z^2$ | $7823499/8192$ | $956$ |
| $(B-B_0)/(E^2 z)$ | $15529050529269/6400000000$ | $2427$ |
| $C/z^2$ | $2456194476337/720000000000$ | $7/2$ |

For example the first polynomial is
$900+816z+1008z^2+312z^3+216z^4$.
Consequently $B<27 A$, $C<(7/2)z^2$ in the claimed range, and
$72/27^2-7/256>7/100$. At the specified point the three exact values are
$$
            A=36/625,\quad B=364950516/244140625,\quad
                         C=19583828/6103515625 .
$$
Substitution in (30) gives the stronger stated bound.

⟨1⟩5. **QED** by ⟨1⟩1–4. This uses one open cycle and the physical
Gaussian distribution on it. The reference is fitted conditionally,
with its fitting rule specified before any integration at the root.
No assumption of independent fitted reference ports at different sites
is made.

## 8. What survives a shrinking window in the positive case

The unresolved positive alternative at zero permits a stronger conclusion
than the current estimate alone. It distinguishes coherent solutions at
one energy from those at different energies, and also distinguishes a
nonzero spatial frequency. This uses the plane Gaussian law. No
prescription of the spectral type on any neighbourhood is made.

**Theorem 8 (derived here).** Suppose $J=\Im R$ of Lemma 2 has positive
diagonal almost surely at $E$. Use the row Hilbert space of Lemma 4,
step 2, and set $D_k\delta_x=e^{ik\cdot x}\delta_x$ for
$k\in\mathbb R^2/(2\pi\mathbb Z)^2$. Write $K(k)=D_k K D_k^*$.
Use the same left action construction as there to define
$\widetilde K(k)$ in this row space, which is built using the **untwisted**
$J$ at $E$. Then for every deterministic $E'\in\mathbb R$,
$$
  \ker(\widetilde K(k)-E')=
       \begin{cases}
          \mathbb C\,1 & k=0,\ E'=E,\\
          \{0\} &\text{otherwise}.
       \end{cases}                                                \tag{31}
$$
The vector $1$ is the identity kernel. This is a statement on a space
of random rows with a spectral weight, not a claim of an eigenvector at
$E$ in the original site Hilbert space.

⟨1⟩1. **A dense set.** Each shift by a single displacement, with the
magnetic phases fixed by covariance, is a unitary $U_z$ with row at
the origin $\delta_z^*$. Use the covariant operators
$$
     A=\operatorname{diag}
           \big(e^{i\langle a,S_x q\rangle}\big)_{x\in\mathbb Z^2}U_z
                                                                    \tag{32}
$$
for real finitely supported $a$ and any $z\in\mathbb Z^2$. Their span
is dense in the row space. At each position $z$ this is density of
character functions in $L^2(J_{zz}d\mathbb P)$, by the Fourier and
cylinder uniqueness argument of §6 step 1.3 applied to any orthogonal
function times this finite measure. Finite sums and the row triangle
inequality give density. Also, the maps from a row $B$ to all entries
of $BJ$ are jointly injective. For a finite row $C$ the inner product
linear in $B$ is $\mathbb E(BJ C^*)_{oo}$. Zero entries make this zero
on all such $C$ by continuity, proving injectivity.

⟨1⟩2. **Extension of Lemma 3.** Replace the first Green function by
that of $K(k)$ at $E'$, the second by the untwisted one at $E$, and $V$
by (32). The conclusion on same-sign products remains valid, including
a right boundary factor. Here are the details that change in Lemma 3.

⟨2⟩1. With its direction $d$, use
$$
      A(t)=e^{-i M s\|a\|_1 t} A(q+td)
$$
in the analytic product. On the lower half-plane its norm is at most
one, since $|\langle a,S_x d\rangle|\le Ms\|a\|_1$.
For each fixed real $t$ the extra prefactor tends to one, so (8)
continues to hold by translation of the actual random coefficient.
On $\Im t\le1/(2M)$, $\|A(t)\|\le e^{s\|a\|_1}\le2$ for all sufficiently
small $s$, and $\|[X_j,A(t)]\|\le2|z_j|$.
These are bounded analytic families on the interior by the exponential
series with bounded diagonal generator. The conjugate case uses the
conjugate coefficients and the lower half-plane argument for the
conjugated inverse.

⟨2⟩2. The twisted hopping has unchanged absolute row sums and coordinate
commutator bounds. In (9) use $A(t)^*w$ in place of $Vw$, costing at
most $8+2|z_j|$ in the bound on $s\|X_j'A(t)^*w\|/\|w\|$.
Thus (9)–(10) hold with $24(1+|z|_\infty)$ in place of $24$.
The right column is unchanged in the proof of (11), and the row
coefficient estimates just multiply its right side by
$(1+|z|_\infty)^{1/2}$. The summability of the product with the right
boundary follows from (3) and Lemma 2 as before, since (32) has one entry
per row of modulus one on real fields. Step 5 of Lemma 3 now gives the
assertion.

⟨1⟩3. **Finite changes.** Fix $A$ in (32), and put
$G_{1,s}^\sigma=(K(k)-E'-i\sigma s)^{-1}$,
$R_1^\sigma=D_k R^\sigma(E')D_k^*$, $J_1=\Im R_1^+$.
Let $R_0^\sigma=R^\sigma(E)$ and $J_0=J$.
Put $Y_s^\sigma=-i\sigma s G_{1,s}^\sigma A J$.
Exactly as in Lemma 4 step 2, these two signs have a common entrywise
$L^1$ limit $Y$, equal to the entry maps for the projection of $A$ on
the left side of (31). Here $A$ has bounded coefficients and only a
fixed displacement, so the domain and truncation checks there apply
with that displacement shifted. In particular $Y$ is covariant, since
multiplication by the phase of a displacement preserves covariance.

⟨2⟩1. Write $L_1,L_0$ for the two updates using $R_1^\sigma,R_0^\sigma$
at $j$ and real change $t$, and $L_{1,s}$ for the positive-height
version with sign $\sigma$. Use a prime for a field change in this step.
The exact counterpart of (14) is
$$
 \begin{split}
 L_{1,s}^{-1}(Y_s^\sigma)'(L_0^*)^{-1}
   &=Y_s^\sigma-\frac{t}{1+t(R_0^\sigma)_{jj}}
       (-i\sigma sG_{1,s}^\sigma A R_0^\sigma)_{\cdot j}J_{j\cdot}\\
   &\hspace{8mm}-i\sigma sG_{1,s}^\sigma(A'-A)L_0 J.
 \end{split}
$$
Only finitely many entries of $A'-A$ can be nonzero, at rows $x$ with
$j-x\in\operatorname{supp} a$. Thus the last term converges entrywise
in probability to zero by the finite boundary limits. As in (14) use
column $j$ at $t=1$ and $J_{jj}>0$ to infer existence in probability
of the same-sign product limit. Step 2 forces it to vanish. Consequently
$$
                  Y'=L_1^+Y L_0^{+*}=L_1^-Y L_0^{-*}.
$$
Equating rational derivatives as in (16) gives
$$
                     (J_1)_{xj}Y_{jy}=Y_{xj}J_{jy}.                \tag{33}
$$

⟨1⟩4. **Distinct energies.** If $E'\ne E$ then
$(J_1)_{jj}\ne J_{jj}$ almost surely. This holds immediately if
$J_1=0$. Otherwise both diagonal entries are Poisson functions of the
same real $q_j$, with parameters the two upper-half-plane Schur centres.
The twists do not affect these centres. They are distinct almost surely.
Indeed condition off $j$ and its four neighbours, and on the neighbours'
centred differences. With the common neighbour mean $t$ free, the two
centres are rational functions
$e+b^*(tI-Z_e)^{-1}b$, for $e=E',E$, $b=A_\phi(\cdot,j)$ on the
neighbours. Use Lemma 2 on the deletion of all five sites and the Schur
formula as in its step 4. The matrices $Z_e$ are finite and independent
of $t$. The rational functions have distinct limits at infinity, so
coincide only on a null set. Finally two Poisson functions of $q_j$
are identical only if the widths agree by the leading coefficient
and the real centres agree by the linear term in the cross-multiplied
quadratics. Conditional on the exterior the Gaussian law gives
probability zero of equality. Taking $x=y=j$ in (33) gives $Y_{jj}=0$,
then taking $y=j$ gives all columns zero.

⟨1⟩5. **Equal energies.** Now (33) gives
$$
          Y_{xj}=h_x J_{xj}
                  =e^{ik\cdot(x-j)}h_j J_{xj},\qquad
                   h_x=Y_{xx}/J_{xx}.
$$
When $J_{xj}=0$ use the same shift of $q_j$ by one as in Lemma 4
step 4.1. The new $J'_{xj}$ is nonzero and the new ratio at $j$ is
unchanged. In the new diagonal at $x$ the increment for $J$ is
$|R_{xj}/(1+R_{jj})|^2 J_{jj}$. For $Y$ the increment is this quantity
times $e^{ik\cdot(x-j)}h_j$. Substituting
$h'_x=e^{ik\cdot(x-j)}h'_j$ yields the same relation before the change.
Thus $h_o(S_x q)=e^{ik\cdot x}h_o(q)$ almost surely for all $x$.

⟨2⟩1. The modulus of $h_o$ is invariant and finite hence constant
almost surely. If $k\ne0$ its mean is zero by any translation with
nontrivial phase. The iid action is mixing for bounded functions, by
approximating them in $L^2$ by finite cylinders and translating by
$|x|_\infty\to\infty$. Thus $\mathbb E\bar h_o(h_o\circ S_x)\to0$.
Its modulus equals $\mathbb E|h_o|^2$, which must vanish. If $k=0$ the
ratio is itself invariant and is constant.

⟨1⟩6. **Projection.** The identity row is in the domain of
$\widetilde K(0)$ by the second moment check of Lemma 4 step 2.2.
The boundary equation $(K-E)J=0$ holds entrywise by inverse subtraction
and Lemma 2, since $sG_s\to0$ in probability entry by entry. Hence
$1$ is a nonzero eigenvector by injectivity and $\mathbb E J_{oo}>0$.
Steps 3–5 and injectivity give the asserted range inclusions on the dense
span in step 1. Continuity of the orthogonal projection proves (31)
on the entire space. **QED** by ⟨1⟩1–6.

## Stopping point

Stopped on instruction. All new proofs here are unrefereed. The claimed
unconditional plane estimates are (1), (21) and their uniform version
(22). Section 8 is a separate argument conditional on a positive
imaginary boundary at the given energy. It has not been independently
checked. Section 7 tests only a finite-patch averaging mechanism.

The central conjecture is **incomplete**. The estimates give
$s\mathcal C(0,s)\to0$ and $r\mathcal B_r(0)\to0$. They do not give
$\mathcal C(0,s)\to0$ or $r^2\mathcal B_r(0)\to0$, a finite square pass
or a finite plateau certificate. Neither regularity nor a double
transition at zero is established. The zero-index interval, its width,
the nearest mobility edges and their length laws remain unresolved.
