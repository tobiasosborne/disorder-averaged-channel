# A scale-independent bound for the logarithm at one Fermi cut

29 December 2026. Working proof, unrefereed. This strengthens the analytic part of [the logarithm argument](cut-log.md). It is used in [the nested cutoffs proof](nested-cut.md). The background on the plane, magnetic covariance and site averaging is [REVIEW58 A1, me-spectral](../../REVIEW58.md). See the [audit notice](../../../../consolidation/audit/PENDING5.md).

## Statement

Take $K=-A_\phi+\operatorname{diag}q$ on the infinite plane with $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$ and $B_d=\{x:|x|_\infty\le d\}$. Fix any real $E$ and write
$$
 H=K-E,\qquad P=\mathbf1_{(-\infty,0]}(H),\qquad S=1-2P,\qquad
 \mathcal B_d(E)=\mathbb E\|\chi_{B_d^c}P\delta_o\|^2 .
$$
Use the constants
$$
                 m=2^{256},\qquad \nu=m^{-2^{50}}.
$$

**Theorem 1 (derived here).** Suppose $L=2^n$ with an integer $n\ge2^{62}$. Assume
$$
 s^2\mathcal B_s(E)\le\nu\qquad
 \left(s=\frac{2^k}{m},\quad \lfloor n/2\rfloor\le k\le n\right).
                                                                    \tag{1}
$$
With probability at least $1-2^{-256}$, simultaneously for every real $|t|\ge L^{-6}$ and all site sets $X,Y\subset B_{4L}$ at mutual sup distance greater than $L/2$,
$$
                  \|\chi_X\,t(H+it)^{-1}\chi_Y\|\le 2^{-300}.        \tag{2}
$$
All the Fermi estimates are at the same $E$. The small number $\nu$ is independent of $L$. The test concerns the original infinite operator.

**Idea.** Use a fourth moment of the off-diagonal operator norm of the logarithm. Averaging the Cauchy formula in the real Gaussian shift coordinate removes the singular integral loss. The imaginary potential on the input square controls the low part of the logarithm even when the real regularisation is very small. A dyadic sum of the resulting block bounds controls a commutator on scale $L$. The fourth moment pays for the maximum over the two-dimensional grid at each scale.

## Proof of Theorem 1

### 1. A matrix Hilbert transform estimate

⟨1⟩1. Write $T$ for the scalar Hilbert transform on the line, acting entrywise on matrices. Use kernel $1/(\pi x)$ in principal value and Fourier convention $\widehat f(\xi)=\int e^{-ix\xi}f(x)\,dx$. For $p=2,4,8$ put
$$
       \|F\|_{p,p}^p=\int_{\mathbb R}\operatorname{Tr}|F(x)|^p\,dx ,
       \qquad |M|=(M^*M)^{1/2}.
$$
For any finite rectangular matrix function of compact support, piecewise smooth with finite one-sided limits,
$$
                 \|TF\|_{p,p}\le C_p\|F\|_{p,p},
                 \qquad (C_2,C_4,C_8)=(1,3,7).                    \tag{3}
$$
The constants do not depend on either dimension.

⟨2⟩1. For smooth compactly supported scalar inputs $T$ has multiplier $-i\,\operatorname{sign}\xi$. Indeed the multiplier with the extra factor $e^{-a|\xi|}$, $a>0$, has inverse transform $x/[\pi(x^2+a^2)]$ by integrating the two half-lines. Convolution converges in $L^2$ by Plancherel and at each smooth point to the principal value by subtracting the value there in a symmetric neighbourhood. This also identifies the principal value at interior smooth points of the piecewise smooth inputs in (3). Plancherel gives $C_2=1$.

⟨2⟩2. For smooth compactly supported matrix inputs with compatible dimensions,
$$
                 (TF)(TG)=FG+T\big((TF)G+F(TG)\big).
$$
In the product Fourier integral this follows from
$-\operatorname{sign}a\operatorname{sign}b=1-\operatorname{sign}(a+b)(\operatorname{sign}a+\operatorname{sign}b)$
away from the null lines. The transformed factors are integrable and square integrable, so the products and multiplier identities hold in $L^2$. The transform commutes with the pointwise adjoint.

⟨2⟩3. For $p=2,4$ the product inequality $\|FG\|_{p,p}\le\|F\|_{2p,2p}\|G\|_{2p,2p}$ follows pointwise and then by integral Cauchy–Schwarz. For $p=2$ use trace Cauchy–Schwarz on $U=F^*F,V=GG^*$. For $p=4$ use
$\operatorname{Tr}(UVUV)\le\operatorname{Tr}(U^2V^2)\le(\operatorname{Tr}U^4\operatorname{Tr}V^4)^{1/2}$
by two such applications. Apply step 1.2 with $F^*,F$. The result is
$$
       \|TF\|_{2p,2p}^2\le
        \|F\|_{2p,2p}^2+2C_p\|TF\|_{2p,2p}\|F\|_{2p,2p}.
$$
For smooth compactly supported inputs all norms here are finite by Fourier inversion and $L^2$. The inequality gives $C_{2p}=1+2C_p$ as an upper bound. Approximation by smooth compactly supported inputs in all three norms agrees with the $L^2$ transform and proves (3). Only finite matrices are needed below.

### 2. Analytic comparison on one pair of sets

⟨1⟩2. **The block to be estimated.** Put $\tau=L^{-16}$ and
$$
 A=\tfrac12\log(H^2+\tau^2),\qquad
 A_0=\tfrac12\log((\operatorname{diag}q-E)^2+\tau^2).
$$
By [the logarithm argument, step 1](cut-log.md#proof), $A-A_0$ is bounded with norm at most $64n$ and the domains agree. Indeed the scalar resolvent integral there for $\log(\tau\pm iH)$ differs from its diagonal counterpart by an integral bounded by $2\log((1+\tau)/\tau)+4$. The common domain of the unlogged operators is a core for both real logarithms. We will use the commutator on this domain and its bounded extension.

Fix a tested $s$, a centre $x$, $X_0=x+B_s$ and $Y_0=(x+B_{ms})^c$. We claim
$$
   \mathbb E\big(\|\chi_{X_0}A\chi_{Y_0}\|
                  +\|\chi_{X_0}S\chi_{Y_0}\|\big)^4
                            \le m^{-64}.                            \tag{4}
$$
It suffices to prove the same bound for any finite $Y\subset Y_0$, then exhaust $Y_0$ and use monotone convergence of the norms. Both off-diagonal blocks are bounded. The finite blocks are measurable by spectral calculus as in the logarithm argument.

⟨2⟩1. **Gaussian coordinate.** Write $\rho(y)=|y-x|_\infty$ and
$$
  V(y)=\frac{2^{14}}{s+\rho(y)}\mathbf1_{\rho(y)\le ms},\qquad
  D^2=25\sum_y V(y)^2 .
$$
The square $X_0$ gives $D^2\ge1$. Counting $8j$ sites on a circle of radius $j\ge1$ gives
$$
  D^2\le25\cdot2^{28}(1+8\log(1+m))\le2^{37}\log m .
$$
Decompose the Gaussian diagonal as $q=q^\perp-cV$ with $c$ independent of $q^\perp$ and density $p(c)=D e^{-D^2c^2/2}/\sqrt{2\pi}$. This is orthogonal projection in the finitely many shifted coordinates. For the rest of the block argument put $H(c)=-A_\phi+\operatorname{diag}q^\perp-E-cV$, also for complex $c$.

⟨2⟩2. **Two logarithms.** In the upper half-plane for $+$ and lower for $-$, including the respective boundaries, use
$$
 C_\pm(c)=-\int_0^\infty
        \chi_{X_0}(v+\tau\pm iH(c))^{-1}\chi_Y\,dv .
$$
These are analytic across every compact subset of their closed half-planes. Indeed the real part of each denominator on its domain is bounded below by $v+\tau+|\Im c|V$ as a form, and the same holds for the adjoint. Closed and dense range gives bounded inversion. A norm inverse series extends this estimate locally with $\tau/2$ in place of $\tau$. For $v\ge1$ subtract the diagonal inverse in the block and use bounded hopping to obtain an integrable $4/v^2$ bound on the half-plane. This also supplies local uniform convergence after a small extension. At real $c$, the blocks are those of $\log(\tau\pm iH(c))$ by the scalar integral in [the logarithm argument (4)](cut-log.md#proof).

⟨2⟩3. **Jump.** For real $c$ put $J(c)=C_+(c)-C_-(c)$. Under the original Gaussian law,
$$
      \|J(c)\|\le\pi,\qquad
      \mathbb E\|J(c)\|_{\rm HS}^2\le 2^{13}\nu .                   \tag{5}
$$
The scalar jump is $2i\arctan(v/\tau)$ at spectral value $v$. Subtract $i\pi(1-2\mathbf1_{v\le0})$ there. The difference is bounded by $\min(\pi,2\tau/|v|)$ with the first bound at zero, and this majorant has squared integral at most $32\tau$ by splitting at $\tau$. The expected squared row norm of the error is at most $64\tau$ by the site density bound $5/\sqrt{2\pi}<2$ in A1. The expected squared Hilbert–Schmidt norm of the off-diagonal Fermi block is at most $9s^2\mathcal B_s(E)$ by covariance, symmetry and separation greater than $s$. Thus the left side in (5) is at most $2\cdot9s^2(4\pi^2\mathcal B_s(E)+64\tau)$. Here $s^2\tau\le L^{-14}\le\nu$ and (1) applies. These expectations average **both** $q^\perp$ and $c$. No density bound conditional on $q^\perp$ was used.


⟨1⟩3. **Uniform attenuation on the arcs.** For $y_*=|\Im c|\in(0,1]$ in the respective half-planes,
$$
            \|C_\pm(c)\|\le 256(1+|\log y_*|)\,m^{-128y_*}.         \tag{6}
$$
In particular the bound is integrable around a semicircle and is independent of $\tau$.

⟨2⟩1. For the inverse at $v\ge0$ use the real bounded site weight
$$
 w(y)=256y_*\max\!\left(0,\log\frac{s+\min(\rho(y),ms)}{2s}\right)
              +\frac{\min(v,1)}{64}\min\big((\rho(y)-s)_+,s\big).
$$
Conjugate the denominator by $e^{-w}$ on the left and $e^w$ on the right. Both preserve the domain. In a row at site $y$ the first summand changes across a bond by at most $512 y_*/(s+\rho(y))$ when $\rho(y)\le ms$ and by zero otherwise. The second changes by at most $\min(v,1)/64$. The total is less than one by the lower bound on $s$. Thus the absolute changes to the hopping have row and column sums at $y$ at most $y_*V(y)/4+\min(v,1)/8$, using $|e^u-1|\le2|u|$ there. The corresponding diagonal dominates the absolute form change by $2|f_i f_j|\le |f_i|^2+|f_j|^2$.

⟨2⟩2. The conjugated real part is at least $(v+\tau+y_*V)/2$. For the conjugated inverse applied to a unit source the output $f$ therefore satisfies
$$
 \|f\|\le2/(v+\tau),\qquad
 \|\chi_{X_0} f\|\le\frac{2}{\sqrt{(v+\tau)(v+\tau+y_*/s)}} .
$$
For the second inequality bound the real part against the source by $\|f\|$ and use $V\ge1/s$ on $X_0$. For $v\ge1$ diagonal subtraction instead bounds the conjugated off-diagonal block by $32/v^2$, since the conjugated hopping has norm at most $4e<16$. Undoing the conjugation costs a common factor at most
$m^{-128 y_*}e^{-s\min(v,1)/64}$,
since $w=0$ on $X_0$ and $(1+m)/2\ge\sqrt m$.

⟨2⟩3. Below $v=1$ change variables to $a=sv$, drop $\tau$ and bound the remaining integral by
$$
 2\int_0^\infty \frac{e^{-a/64}}{\sqrt{a(a+y_*)}}\,da
        \le2(2+|\log y_*|+64).
$$
Split at $y_*$ and $1$. Above $v=1$ the integral costs at most $32$. This gives (6). The factor from $X_0$ in step 3.2 is needed here even though no damping is imposed on $Y$.

### 3. The real diameter in Gaussian measure

⟨1⟩4. **Cauchy formula.** For each integer $b$ work conditionally on $q^\perp$. In the two half-disks with centre $b$ and radius one apply Cauchy's formula to $g(c-b)C_\pm(c)$ with $g(z)=\exp(-32(\log m)z^2)$. Put
$$
 F_b(c)=\mathbf1_{|c-b|\le1}\,g(c-b)J(c),\qquad
 I_b=[b-1/2,b+1/2].
$$
For $c\in I_b$ the real logarithm block of $H(c)$ satisfies
$$
 \left\|\frac{C_+(c)+C_-(c)}2\right\|
             \le 2^{11}m^{-24}+m^8\|(TF_b)(c)\| .                 \tag{7}
$$

⟨2⟩1. For evaluation at $c+i\epsilon$ add the two positively oriented boundary integrals with kernel $1/[2\pi i(z-c-i\epsilon)]$. The upper half contributes the value there, the lower contributes zero. The opposite orientations on the diameter give the jump. As $\epsilon\downarrow0$, its integral tends to $F_b(c)/2$ plus the principal value times $1/(2\pi i)$, as follows by subtracting $F_b(c)$ on a symmetric neighbourhood and integrating the constant explicitly. Move the half-jump to the left. The result is $g(c-b)(C_+(c)+C_-(c))/2$ on the left and the arc terms plus a scalar of modulus $1/2$ times $TF_b$ on the right. All identities hold entrywise. In particular (3) is applicable to the diameter term.

⟨2⟩2. On the arcs $|g(z-b)|=m^{-32+64|\Im z|^2}$. Combine (6) with $64y_*^2-128y_*\le0$. The limiting distance to $c$ is at least $1/2$, and the circular average of $|\log|\sin\theta||$ is at most one by $\sin\theta\ge2\theta/\pi$ on $[0,\pi/2]$. Thus the arc terms have norm at most $2^{10}m^{-32}$. On $I_b$, $g(c-b)\ge m^{-8}$. This proves (7).

⟨1⟩5. **Changing weights after the transform.** Write $p_b^-=\min_{|c-b|\le1}p(c)$ and let $\mathbb E_\perp$ average only the orthogonal variables. By (3) and (5),
$$
 \begin{split}
 \mathbb E_\perp\int_{\mathbb R}\|(TF_b)(c)\|^8\,dc
 &\le7^8\mathbb E_\perp\int_{\mathbb R}\operatorname{Tr}|F_b(c)|^8\,dc\\
 &\le7^8\pi^6 (p_b^-)^{-1}\,\mathbb E\|J(c)\|_{\rm HS}^2
 \le 2^{50}\nu/p_b^- .
 \end{split}                                                       \tag{8}
$$
Indeed $|g|\le1$ on the diameter, and the sum of the eighth powers of the singular values of $J(c)$ is bounded by $\pi^6$ times the sum of their squares.

⟨2⟩1. Apply Cauchy–Schwarz in $(q^\perp,c)$ with Lebesgue measure in $c$ to get
$$
 \mathbb E_\perp\int_{I_b}p(c)\|(TF_b)(c)\|^4\,dc
       \le 2^{25}\sqrt\nu
                \left(\frac{\int_{I_b}p(c)^2\,dc}{p_b^-}\right)^{1/2}.
$$
With $a=|b|$ the last square root is at most
$$
 \sqrt D\exp\left(-\tfrac{D^2}{4}
         \big(2(a-1/2)_+^2-(a+1)^2\big)\right)
       \le \sqrt D\,e^{3D^2} e^{-D^2 b^2/8}.
$$
Use $2(a-1/2)_+^2-(a+1)^2\ge a^2/2-9$. The sum over $b$ is at most $32e^{4D^2}\le 32m^{2^{39}}$, since $D\ge1$ and the Gaussian series is bounded by replacing $b^2$ by $|b|$ in its exponent. The use of a fourth moment after an eighth moment allows summation even on the remote Gaussian intervals.

⟨2⟩2. Combine with (7). For the sign block one has $\mathbb E\|\chi_{X_0}S\chi_Y\|^4\le 36\nu$, by its operator norm at most one and the Hilbert–Schmidt estimate in step 2.3. Hence the expectation in (4), first for finite $Y$, is at most
$$
 27\left(2^{44}m^{-96}+2^{30}m^{32+2^{39}}\sqrt\nu+36\nu\right)
                    \le m^{-64}.
$$
Use $(a+b+c)^4\le27(a^4+b^4+c^4)$ for nonnegative reals. The choices $m=2^{256}$ and $\sqrt\nu=m^{-2^{49}}$ give the last comparison. Exhaustion proves (4).

### 4. Summing the spatial scales

⟨1⟩6. **A uniform commutator.** For every real site multiplier $0\le\psi\le1$ supported in $B_{6L}$ with sup-distance Lipschitz constant $2/L$, we will bound
$$
                 \|[A,\psi]\|+\|[S,\psi]\|\le Q,\qquad
                        (\mathbb E Q^4)^{1/4}\le m^{-10}             \tag{9}
$$
by the same measurable $Q$. Use $A-A_0$ for the first commutator. All diagonal multipliers here preserve the domain.

⟨2⟩1. Tile by $d$-site squares with origins in $d\mathbb Z^2$, always using offsets $0,\ldots,d-1$ in each coordinate. Use dyadic $d$ from $d_0=2^{\lfloor n/2\rfloor}$ through $L$. Two $d$-tiles are adjacent if their origins have sup distance at most $d$, allowing equality of tiles. For pairs adjacent at $d_0$, the combined cost is at most $54(64n+1)d_0/L$. Indeed subtract the value of $\psi$ at the output origin on both sides. The oscillations are at most $2d_0/L$ and $4d_0/L$ on the output and input, with at most nine partners in either direction. A matrix of blocks of norm at most $a$ with at most $b$ partners per row and per column has norm at most $ab$ by squaring and Cauchy–Schwarz.

⟨2⟩2. Define $Z_d$ as the maximum of the sums of the two norms in (4) on the grid $s\mathbb Z^2\cap B_{16L}$, with $s=d/m$. There are at most $(33L/s)^2$ points. Taking a sum for the fourth power gives
$$
              (\mathbb E Z_d^4)^{1/4}
                       \le 8 (L/s)^{1/2}m^{-16}.                   \tag{10}
$$
For pairs nonadjacent at $d$ but adjacent at $2d$, $d<L$, there are at most $36$ partners in either direction. Origins have distance at most $5d$, and all point distances between tiles exceed $d$. For a term to contribute, at least one tile must meet the support of $\psi$, so the output tile lies inside $B_{16L}$. Subdivide it into $m^2$ tiles of side $s$. All input sites lie outside the square of radius $d$ about each subtile origin. Thus the sum of the two operator block norms is at most $m^2 Z_d$, by adding the subtile bounds. The diagonal subtraction makes no difference on these pairs. Subtracting the value at the output origin costs at most $14d/L$ for the two oscillations together. The combined commutator norms at this level are at most $2^{11}(d/L)m^2 Z_d$, allowing separate block sums for the two operators.

⟨2⟩3. For pairs nonadjacent at $L$ split each commutator into the two orientations with $\psi$ on one side. For the left multiplication only output tiles meeting $B_{6L}$ matter, of which there are at most $16^2$. The full union of inputs nonadjacent to that tile is outside every subtile's square of radius $L$. The same subdivision costs $m^2 Z_L$ per tile, and adjunction covers right multiplication. Thus $2^{11}m^2 Z_L$ suffices. For each of these block estimates one may test first on finitely supported vectors. The stated norm bound extends it to all vectors. This argument treats the entire unbounded exterior in one step. The three types of tile pairs partition all entries since adjacency persists on passing to parents.

⟨2⟩4. Let $Q$ be the sum of these bounds. Minkowski's inequality, (10) and $\sum_d(d/L)^{1/2}\le4$ give
$$
 \|Q\|_{L^4}
 \le54(64n+1)2^{-n/2}+2^{16}m^{-27/2}\le m^{-10}.
$$
For the first term use $n\ge2^{62}$ and $54(64n+1)\le2^{n/4}$, first at that endpoint and then by comparing consecutive ratios. This proves (9). The fourth power in (4) makes the dyadic series geometric.

⟨1⟩7. **Resolvents.** With failure probability at most $m^{-32}<2^{-256}$, (9) holds with $Q\le m^{-2}$. For $t>0$ the two real functions
$$
 f(x)=e^x/(1+e^{2x}),\qquad g_1(x)=1/(1+e^{2x})
$$
give the approximation $S f(A-\log t)-i g_1(A-\log t)$ to $t(H+it)^{-1}$ with error at most $3\tau/t$ in norm. By [the logarithm argument, step 6](cut-log.md#proof), each translated function has commutator norm at most $16\|[A,\psi]\|$. Its proof uses the integrable Fourier transform of the derivative and is uniform in the translation and $\tau$. Hence
$$
             \|[t(H+it)^{-1},\psi]\|\le33m^{-2}+6L^{-10}
                         \le 2^{-300} \quad (t\ge L^{-6}).
$$
For $X,Y$ in (2) with $X$ nonempty take $\psi=(1-2\operatorname{dist}_\infty(\cdot,X)/L)_+$. The block is a block of this commutator up to sign. Adjoint symmetry and interchange of the sets give the negative heights. Empty sets cost zero. The event used only the maxima in step 6 and holds simultaneously for all these choices.

⟨1⟩8. **QED** by ⟨1⟩1–7. The test uses a range of radii. For a strict power saving along just a subsequence one can instead use [the earlier single-radius argument](fermi-descent.md).
