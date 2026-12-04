## A single scaled error function suffices at each accuracy

The two Fourier integrals in Theorem F can both be removed. This yields finite special-function expressions converging to the entire channel in diamond norm. At each truncation there is only one nonalgebraic value to evaluate, independently of the size of the spatial region and the number of scattering events. The expressions can be expensive and ill-conditioned at high truncation orders.

Use the walk counts and $F_{\alpha,\beta}$ from Theorem F. Let $t>0$, set $z=iN/t$, $w=-iN/t$, take an integer $N>D|J|t$ and a total hopping cutoff $M\ge0$. Define the following explicit kernel:
$$
\begin{aligned}
K^{[N,M]}_{xy;uv}(t)
 ={}&\frac{(N/t)^{2N}}{[(N-1)!]^2}
 \sum_{\substack{\alpha:u\leadsto x,\ \beta:y\leadsto v\\
                  |\alpha|+|\beta|\le M}}
    (-J)^{|\alpha|+|\beta|}\\[-2pt]
 &{}\times
 \left.\partial_z^{N-1}\partial_w^{N-1}
         F_{\alpha,\beta}(z,w)\right|_{z=iN/t,\ w=-iN/t}.
\end{aligned}
\tag{E1}
$$
Call the associated map $\Phi_t^{[N,M]}$. Each requested entry has only finitely many summands. Put $a=D|J|t$ and $C=(D|J|)^2+2D|J|W+\sqrt3\,W^2$.

**Theorem E.** For iid centered Gaussian onsite disorder,
$$
\|\Phi_t-\Phi_t^{[N,M]}\|_\diamond
 \le \frac{t^2 C}{N}
 +\sum_{h>M}\binom{2N+h-1}{h}(a/N)^h.
\tag{E2}
$$
For $N\ge4a$ the second term is at most $2^{-M-1}e^{8a}$. For $W>0$, (E1) uses rational arithmetic in $i,J,W,N/t$, numerical constants, and the single scalar
$$
\operatorname{erfcx}\!\left(\frac{N}{\sqrt2 Wt}\right)
=e^{N^2/(2W^2t^2)}
  \operatorname{erfc}\!\left(\frac{N}{\sqrt2 Wt}\right).
\tag{E3}
$$
For instance, take any integer $N_0\ge\max(1,4a)$, set $N_l=2^lN_0$, $M_l=M_0+l$, and let $A_l=\Phi_t^{[N_l,M_l]}$. Then the *single* series
$$
                   \Phi_t=A_0+\sum_{l\ge1}(A_l-A_{l-1})
\tag{E4}
$$
converges absolutely in diamond norm, with error at stage $l$ at most
$2^{-l}[t^2 C/N_0+2^{-M_0-1}e^{8a}]$. At $W=0$ the Bessel expression in Theorem 3 applies directly.

**Proof.**

$\langle1\rangle1.$ Let $U=e^{-itH}$ and $C_N=(1+itH/N)^{-N}$. Both are contractions. For real $\lambda$, $(1+it\lambda/N)^{-N}$ is the characteristic function at $t\lambda$ of a gamma random variable with shape $N$, rate $N$, mean $1$ and variance $1/N$. Taylor's inequality $|e^{-iy}-1+iy|\le y^2/2$ about the mean implies
$$
 |e^{-it\lambda}-(1+it\lambda/N)^{-N}|
       \le t^2\lambda^2/(2N).
$$

$\langle2\rangle1a.$ In $L^2(\Omega;\mathcal H)$ and for a deterministic finite-support unit vector $\psi$, expand $H^2\psi$ as the sum of hopping squared, the two ordered mixed products, and the squared random diagonal. The norms of these four terms are at most $(D|J|)^2$, $D|J|W$, $D|J|W$, and $\sqrt3 W^2$, respectively, by independence from the deterministic input, $\mathbb E h_j^2=W^2$, $\mathbb E h_j^4=3W^4$, and $\|A\|\le D$. Minkowski gives $(\mathbb E\|H^2\psi\|^2)^{1/2}\le C$. The spectral theorem and the scalar inequality then give $(\mathbb E\|(U-C_N)\psi\|^2)^{1/2}\le t^2 C/(2N)$.

$\langle2\rangle1b.$ Regard $V\psi(\omega)=U(\omega)\psi$ and $V_N\psi(\omega)=C_N(\omega)\psi$ as contractions from $\mathcal H$ to $L^2(\Omega;\mathcal H)$. Their norm difference is at most $t^2 C/(2N)$ by density and the previous step. The two averaged maps are partial traces of $V\rho V^*$ and $V_N\rho V_N^*$. Their diamond distance is at most $2\|V-V_N\|$, by the ideal inequality for trace norms also after adjoining any ancilla. This proves the first term of (E2).

$\langle1\rangle2.$ As $C_N=z^N R(z)^N$ and $R(z)^N=(-1)^{N-1}\partial_z^{N-1}R(z)/(N-1)!$, the averaged rational-propagator kernel is (E1) without its finite hop cutoff. Indeed the product of the opposite-branch derivative signs is $+1$ and $z^Nw^N=(N/t)^{2N}$. Theorem F's independent-site factorization can be differentiated termwise: at the evaluation points the distances from the real axis strictly exceed $D|J|$, so the Neumann series is uniformly convergent on a complex neighborhood.

$\langle2\rangle2a.$ To bound the complete-map truncation error, expand each of the $N$ resolvent factors in $C_N$ in its convergent hopping Neumann series, keeping the diagonal resolvents exact. The coefficient operator containing a total of $m$ hops has norm at most $\binom{N+m-1}{m}(a/N)^m$ in every sample. The binomial coefficient counts distributions of the $m$ hopping events among the $N$ factors; the factor $|z|^N$ exactly compensates the $N$ mandatory resolvent norms. The same bound holds on the other branch. For fixed $m,n$ the averaged two-sided multiplication therefore has diamond norm bounded by the product of the two bounds. The kernel of these operators is exactly the corresponding group in (E1), since they are the same coefficients in the norm-convergent power series in hopping.

$\langle2\rangle2b.$ The convolution of the two binomial generating functions is $(1-s)^{-2N}$. Its tail gives the second term of (E2). If $N\ge4a$, multiplying the summands in the tail by $2^{h-M-1}\ge1$ bounds it by $2^{-M-1}(1-2a/N)^{-2N}\le2^{-M-1}e^{8a}$, since $-\log(1-x)\le2x$ for $0\le x\le1/2$.

$\langle1\rangle3.$ Gaussian integration by parts gives $W^2g'(z)+zg(z)=1$. All derivatives are obtained recursively by differentiating this ordinary differential equation. The lower-half-plane value is the complex conjugate of the upper-half-plane value, and the latter is $-i\sqrt{\pi/2}\operatorname{erfcx}(N/(\sqrt2 Wt))/W$. Because $z\ne w$, the mixed quotient in Theorem F entails only rational arithmetic and its derivatives at these points. For the dyadic sequence (E2) gives the stated approximation error; $\|A_l-A_{l-1}\|_\diamond$ is bounded by the sum of two successive errors, proving absolute convergence of (E4). $\square$
