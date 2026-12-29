# From one Fermi cut to a range of resolvent heights

29 December 2026. Working proof, unrefereed. This supplies the main input to [Descent from a single cut](fermi-descent.md). It uses the model, covariance and spectral averaging of [REVIEW58 A1, me-spectral](../../REVIEW58.md). See the [audit notice](../../../../consolidation/audit/PENDING5.md). The argument is on the plane, with no hypothesis on spectral type.

## Statement

Let $K=-A_\phi+\operatorname{diag}q$ on $\ell^2(\mathbb Z^2)$, $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$. Write $B_d=\{x:|x|_\infty\le d\}$. Fix **any** real $E$ and use
$$
 H=K-E,\qquad P_E=\mathbf1_{(-\infty,0]}(H),\qquad S=1-2P_E,\qquad
 \mathcal B_r(E)=\mathbb E\|\chi_{B_r^c}P_E\delta_o\|^2 .
$$
For an integer $r\ge2$ write $\ell=\lceil\log_2 r\rceil$. Use an integer $h$ satisfying
$$
 100+4\log_2\ell\le h\le(\ell-1)/128,\qquad
              m=2^h,\quad L=rm,\quad d=rm^2.                       \tag{1}
$$
In particular $r\ge m^{128}$.

**Theorem 1 (derived here).** Suppose
$$
                      r^2\mathcal B_r(E)\le m^{-2^{40}}.           \tag{2}
$$
With probability at least $1-m^{-8}$, for **all** real $|t|\ge r^{-8}$ and all site sets $X,Y\subset B_{8rm^4}$ at mutual sup distance greater than $d$,
$$
          \|\chi_X\,t(H+it)^{-1}\chi_Y\|\le m^{-1/2}.              \tag{3}
$$
The hypothesis is a squared column tail at a single real energy. It does not impose a Fermi estimate at any neighbouring energy.

**Idea.** For a real spatial profile $V$ supported around the input square, take the logarithms of $\tau\pm i(H-zV)$ on opposite half-disks in a complex shift variable $z$. Their jump on the real diameter is a smoothed spectral sign. On the circular arcs the imaginary potential attenuates propagation. In two dimensions the profile $1/(r+\text{distance})$ accumulates a logarithmic attenuation while its squared Gaussian shift cost is also logarithmic. A weighted Cauchy formula therefore makes the *real* logarithm local. After taking a logarithm, the multipliers for different inverse heights are translates of the same two scalar functions.

## Proof

⟨1⟩1. **Domains and the logarithm.** Set $\tau=r^{-16}$ and
$$
              A=\tfrac12\log(H^2+\tau^2),\qquad
              A_0=\tfrac12\log((\operatorname{diag}q-E)^2+\tau^2).
$$
These are self-adjoint by spectral calculus, with $A-A_0$ extending to a bounded operator of norm at most $64\ell$, and with equal domains.

⟨2⟩1. For a self-adjoint $D$ write $L_\pm(D)=\log(\tau\pm iD)$ using the scalar branch with imaginary part in $(-\pi/2,\pi/2)$. On $\operatorname{Dom} D$ it is the limit of
$$
        \int_0^T\left((1+v)^{-1}-(v+\tau\pm iD)^{-1}\right)\,dv
                                                                \tag{4}
$$
as $T\to\infty$. Integrate the scalar identity and use the spectral theorem. For convergence on this domain the norm of the integrand on a vector $f$ for $v\ge1$ is at most $(\|f\|+\|Df\|)/v^2$, by bringing the two fractions to a common denominator. The difference of (4) for $H$ and for the diagonal part converges in operator norm. Up to $v=1$ the integrand difference has norm at most $2/(v+\tau)$, and above one it has norm at most $4/v^2$ by the inverse identity. This costs $2\log((1+\tau)/\tau)+4\le64\ell$. The average of the two signs gives $A$ and $A_0$. The domain of the original diagonal is common to $H$ and its diagonal part by bounded hopping. It is a core for both real logarithms by spectral truncation of the corresponding self-adjoint operator. The bounded symmetric difference on this core therefore gives the asserted domain equality and bound by closure.

⟨2⟩2. On two disjoint site sets, the off-diagonal blocks of (4) converge in operator norm, using the same subtraction of the diagonal. All blocks below with one finite end agree with their usual compressions, extended by continuity if necessary. Entries and block norms are measurable by finite-support approximation, real spectral calculus and countable dense sets. Bounded site multipliers preserve the diagonal domain and that of $A$.

⟨1⟩2. **The spatial shift.** For a centre $x$ put $X_0=x+B_r$, $Y_0=(x+B_L)^c$, $\rho(y)=|y-x|_\infty$, and take the nonnegative diagonal
$$
                 V(y)=\frac{2^{14}}{r+\rho(y)}\mathbf1_{\rho(y)\le L}.
$$
For real $|a|\le1$ the density ratio of $q-aV$ relative to $q$ has second norm at most $m^{2^{36}}$. Indeed
$$
 \sum_y V(y)^2
 \le 2^{28}\left(1+8\sum_{n=1}^L\frac1{r+n}\right)
 \le 2^{28}(1+8\log(1+m))\le 20\cdot 2^{28}\log m .
$$
Complete squares in the finite Gaussian shift to get the second norm $\exp(25 a^2\sum V^2/2)$ and use $250\cdot 2^{28}<2^{36}$. Consequently
$$
   \mathbb E\|\chi_{X_0}\mathbf1_{(-\infty,0]}(H-aV)\chi_{Y_0}\|
       \le 3m^{2^{36}} r\sqrt{\mathcal B_r(E)} .                   \tag{5}
$$
Use Cauchy–Schwarz against the likelihood ratio. Under the original law the squared Hilbert–Schmidt norm has mean at most $(2r+1)^2\mathcal B_r(E)$ by Hermitian symmetry, covariance and separation greater than $r$.

⟨1⟩3. **Functions on two half-disks.** Use the upper half-disk for $+$ and the lower one for $-$, of radius one, including their boundaries. Put
$$
 R_\pm(z,v)=(v+\tau\pm i(H-zV))^{-1},\qquad
 C_\pm(z)=-\int_0^\infty \chi_{X_0}R_\pm(z,v)\chi_{Y_0}\,dv .
$$
These are analytic on the interiors and continuous through the respective closures. Indeed the real part of the denominator form is $(v+\tau)\|f\|^2+|\Im z|\langle f,Vf\rangle$. The same lower bound holds for the adjoint, so the closed operator is invertible with norm of the inverse at most $(v+\tau)^{-1}$ by closed and dense range. The inverse identity gives local analyticity. For $v\ge1$ subtracting the diagonal inverse in the block gives a bound $4/v^2$, justifying the integral. The positive $\tau$ also gives analytic extensions to a neighbourhood of each closed half-disk by a norm-convergent inverse series. For real $a$ the two values are the blocks of $L_\pm(H-aV)$ by (4).

⟨2⟩1. **Jump.** For $a\in[-1,1]$,
$$
 \mathbb E\|C_+(a)-C_-(a)\|
       \le 6\pi m^{2^{36}}r\sqrt{\mathcal B_r(E)}+24r\sqrt{\tau}
       \le m^{-40}.                                                \tag{6}
$$
The scalar difference is $2i\arctan(y/\tau)$. Its difference from $i\pi(1-2\mathbf1_{y\le0})$ has modulus at most $\min(\pi,2\tau/|y|)$, with the value at zero bounded by $\pi$. The integral of the square of this bound is at most $(2\pi^2+8)\tau<32\tau$ by splitting at $\tau$. The mean site measure for $H-aV$ has density at most $W=5/\sqrt{2\pi}<2$. This follows also with shifted means by conditioning the one-site Schur inverse, integrating its positive imaginary part divided by $\pi$ against a density bounded by $W$, and using Poisson approximation on compact tests. The expected squared row norm of the scalar error is therefore at most $64\tau$. Sum over $X_0$ and take square roots. The remaining sign costs twice $\pi$ times (5), since the identity has zero off-diagonal block. Apply (1)–(2) for the last bound.

⟨2⟩2. **Attenuation.** Write $y_*=|\Im z|$. Then
$$
                 \|C_\pm(z)\|\le 64\ell\,m^{-128 y_*}.             \tag{7}
$$
Use the real bounded weight
$$
 w(y)=256y_*\max\!\left(0,\log\frac{r+\min(\rho(y),L)}{2r}\right).
$$
Conjugate the denominator by $e^{-w}$ on the left and $e^w$ on the right. Only the hopping changes. For adjacent sites with one endpoint $y$, the weight difference is zero if $\rho(y)>L$ and otherwise at most $512 y_* /(r+\rho(y))$ by the derivative of the logarithm and the distance bound of one. This is below one. Since $|e^u-1|\le2|u|$ there for real $u$, the sums of the absolute hopping changes in the row and column at $y$ are at most $4096y_* /(r+\rho(y))$ inside the support and zero outside. Thus the absolute form change is at most $y_*\langle f,Vf\rangle/4$ by $2|f_i f_j|\le |f_i|^2+|f_j|^2$. The new inverse has norm at most $(v+\tau)^{-1}$ by the same real-part bound. Both diagonal weights preserve the domain.

⟨3⟩1. The input on $Y_0$ carries the factor $e^{-w}\le m^{-128y_*}$ when undoing the conjugation, and $e^w=1$ on $X_0$, since $(1+m)/2\ge\sqrt m$. For $v\ge1$ one can first subtract the diagonal inverse of the conjugated matrix. Its conjugated hopping norm is at most $4e<16$ by the row and column bounds. This gives
$$
  \|\chi_{X_0}R_\pm(z,v)\chi_{Y_0}\|
    \le m^{-128 y_*}\min\big((v+\tau)^{-1},16(v+\tau)^{-2}\big).
$$
The second estimate holds for every $v$ by the diagonal subtraction. Integration below and above one costs at most $\log((1+\tau)/\tau)+16\le64\ell$, proving (7).


⟨1⟩4. **Cauchy formula across the cut.** We claim, for every centre $x$,
$$
  \mathbb E\big(\|\chi_{X_0}A\chi_{Y_0}\|+
                 \|\chi_{X_0}S\chi_{Y_0}\|\big)\le 2^{12}\ell\,m^{-32}.
                                                                    \tag{8}
$$

⟨2⟩1. Put $\xi=r^{-24}$ and $g(z)=\exp(-32(\log m)z^2)$. Integrate $g(z)C_\pm(z)/(z-i\xi)$ over the two positively oriented half-disk boundaries and add. Cauchy's formula gives $2\pi i g(i\xi)C_+(i\xi)$. On the real diameter the contribution is the jump with the common weight, since the orientations are opposite. On each circular arc $|g(z)|=m^{-32+64y_*^2}$, so (7) bounds $|g(z)|\|C_\pm(z)\|$ by $64\ell m^{-32}$. Also $|g(i\xi)|\ge1$, the arc denominators are at least $1/2$ and $|g|\le1$ on the diameter. Using (6) and
$$
      \int_{-1}^1\frac{da}{|a-i\xi|}
                   \le 2+2\log(1/\xi)\le 64\ell
$$
gives $\mathbb E\|C_+(i\xi)\|\le 2^8\ell m^{-32}$. These contour identities follow on scalar matrix elements and the uniform integrable norm bounds give the stated operator estimate. The evaluation at $-i\xi$ gives the same estimate for $C_-(-i\xi)$.

⟨2⟩2. By the inverse identity and integration the difference from $C_\pm(0)$ costs at most $\xi\|V\|/\tau\le r^{-8}$. Average the two unshifted logarithms to get the block of $A$. Use (5) at $a=0$ for the block of $S$. This proves (8). No almost-sure control at every point of the real diameter is required.

⟨1⟩5. **A common commutator bound.** Take every $x\in r\mathbb Z^2\cap B_{12rm^4}$ and require the sum over these centres of the two norms in (8) to be at most $m^{-8}$. There are at most $625m^8$ centres. By Markov the failure probability is at most $625\cdot2^{12}\ell\,m^{-16}\le m^{-8}$. On this event let $\psi$ be an arbitrary real site multiplier, $0\le\psi\le1$, supported on $B_{9rm^4}$ with Lipschitz constant $1/d$ in sup distance. Then
$$
                 \|[A,\psi]\|+\|[S,\psi]\|\le2^{12}\ell/m.          \tag{9}
$$

⟨2⟩1. It suffices to use $A-A_0$ in the first commutator. Tile by $L$-site squares with origins in $L\mathbb Z^2$. For tiles with origins at distance at most $L$, subtract the value of $\psi$ at the output origin on both sides. The oscillations are at most $L/d$ on the output and $2L/d$ on the input. Each block thus costs at most $3L/d$ times the operator norm. There are at most nine such blocks per row and column of tiles, so Cauchy–Schwarz bounds the sum operator by $27L/d$ times the norm. This costs a combined $27(64\ell+1)/m$.

⟨2⟩2. For all other tile pairs the distance between point sites is greater than $L$. In the term with $\psi$ on the left retain only output tiles meeting its support. Subdivide each such tile into $r$-site squares using $m=L/r$, with origins $x$ among the tested centres. The possible inputs for the far blocks are outside $x+B_L$. Thus the row operator from the union of those tiles to the subtile costs at most the corresponding norm in (8), using the fact that the diagonal subtraction has no such entries. Sum these costs. Use the adjoint for the term with $\psi$ on the right, since the tile relation is symmetric. The total additional cost over both operators is at most $2m^{-8}$, proving (9). All commutators with $A$ here are bounded extensions from its domain.

⟨1⟩6. **Return to inverse heights.** Let
$$
       f(x)=\frac{e^x}{1+e^{2x}},\qquad g_1(x)=\frac1{1+e^{2x}}.
$$
For either $u=f,g_1$ and every real $a$,
$$
       \|[u(A-a),\psi]\|\le16\|[A,\psi]\|.                           \tag{10}
$$

⟨2⟩1. With transform $\widehat v(t)=\int e^{-itx}v(x)\,dx$, $\|\widehat{u'}\|_1\le 2\|u'\|_1+2\|u'''\|_1$ by splitting at one and integrating by parts twice. The derivatives vanish at infinity. In fact $f'=-f\tanh x$, $f''=f(2\tanh^2 x-1)$, $|f'''|\le11f$, $g_1'=-2f^2$ and $|g_1'''|\le8f^2$. Use $f\le e^{-|x|}$. These bounds give $\|\widehat{u'}\|_1/(2\pi)<16$. Fourier inversion and integration on a real segment give
$$
       u(y)-u(0)=\frac1{2\pi}\int_{\mathbb R}
          \widehat{u'}(t)\frac{e^{ity}-1}{it}\,dt .
$$
On $\operatorname{Dom} A$ the same formula holds strongly for $y=A-a$ by the scalar bound $|(e^{ity}-1)/t|\le |y|$ and spectral calculus. Use domain preservation by $\psi$ and $\|[e^{it(A-a)},\psi]\|\le |t|\|[A,\psi]\|$ by differentiating the conjugation on the domain and integrating. The commutator integral is therefore norm bounded as claimed, and density gives (10).

⟨2⟩2. For $t>0$ the two real multipliers of $t(H+it)^{-1}$ are $tH/(H^2+t^2)$ and $-t^2/(H^2+t^2)$. Replacing $|H|$ by $(H^2+\tau^2)^{1/2}$ in their scalar magnitude arguments while retaining the sign $S$ gives
$$
             S f(A-\log t)-i g_1(A-\log t).
$$
The replacement costs at most $3\tau/t$ in norm by the derivatives of $z/(1+z^2)$ and $1/(1+z^2)$ on $z\ge0$. This includes a possible zero since the original real numerator vanishes there. For $t\ge r^{-8}$, (9)–(10) and the product commutator give
$$
     \|[t(H+it)^{-1},\psi]\|
       \le 33\cdot2^{12}\ell/m+6r^{-8}\le m^{-1/2}.
$$
The last comparison uses $m\ge2^{100}\ell^4$ and $r\ge m^{128}$. Adjunction handles the other sign.

⟨2⟩3. For nonempty $X,Y$ in (3) take $\psi=(1-\operatorname{dist}_\infty(\cdot,X)/d)_+$. It is one on $X$, zero on $Y$ and supported in $B_{9rm^4}$ by (1). The indicated block is, up to sign, the corresponding block of the commutator. Empty sets cost zero. Since (9) was simultaneous and the subsequent argument deterministic, this proves all statements of (3) on the single event of step 5.

⟨1⟩7. **QED** by ⟨1⟩1–6. The proof uses Gaussian shifts on finite sets and never changes the mean of the entire infinite field.
