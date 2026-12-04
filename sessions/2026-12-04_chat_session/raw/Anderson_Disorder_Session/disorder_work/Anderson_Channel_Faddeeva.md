## A two-frequency formula valid at any disorder strength

The full channel has a second representation with just **two real integrals**. The dimension of this quadrature stays fixed at every hopping order. All dependence on the disorder distribution comes through its one-site Stieltjes transform. This alternative also applies to independent site fields with any common real probability law $\mu$, including distributions without moments. Use the same hopping $-JA$ and write $D=2d$ for the coordination number. If $\eta>D|J|$ and $t>0$, set $z=E+i\eta$, $w=E'-i\eta$, and define $g(z)=\int(z-h)^{-1}d\mu(h)$.

For nonnegative integers $a,b$ let $M_{0,0}=1$. Compute the other functions by
$$
\begin{aligned}
M_{a,0}&=\frac{(-1)^{a-1}}{(a-1)!}\partial_z^{a-1}g(z) &&(a\ge1),\\
M_{0,b}&=\frac{(-1)^{b-1}}{(b-1)!}\partial_w^{b-1}g(w) &&(b\ge1),\\
M_{a,b}&=\frac{(-1)^{a+b-2}}{(a-1)!(b-1)!}
  \partial_z^{a-1}\partial_w^{b-1}
  \frac{g(w)-g(z)}{z-w} &&(a,b\ge1).
\end{aligned}
$$
In the Gaussian case $W>0$, for $\operatorname{Im}z>0$ the standard Gaussian Cauchy integral gives
$$
g(z)=-\frac{i}{W}\sqrt{\frac{\pi}{2}}\,
 w_{\rm F}\!\left(\frac{z}{\sqrt{2}\,W}\right),\qquad
w_{\rm F}(\xi)=e^{-\xi^2}\operatorname{erfc}(-i\xi),
$$
with $g(w)=\overline{g(\bar w)}$ in the lower half-plane. One can take as the defining upper-half-plane integral $w_{\rm F}(\xi)=(i/\pi)\int_{\mathbb R}e^{-s^2}/(\xi-s)\,ds$; rescaling the Gaussian verifies the formula. When $W=0$ use $g(z)=1/z$.

Let $\alpha$ run over ordinary nearest-neighbour hopping walks $u\leadsto x$ and $\beta$ over walks $y\leadsto v$. Denote their lengths by $m,n$ and their site visit counts, **including both endpoints** (the zero-length walk counts once), by $a_j,b_j$. Set
$$
F_{\alpha,\beta}(z,w)=\prod_{j:a_j+b_j>0}M_{a_j,b_j}(z,w).
$$

**Theorem F (two-frequency formula).**
$$
\boxed{\displaystyle
K_{xy;uv}(t)=
 \frac{e^{2\eta t}}{4\pi^2t^2}
 \sum_{\alpha,\beta}(-J)^{m+n}
 \int_{\mathbb R^2} e^{-i(E-E')t}
  \partial_z\partial_w F_{\alpha,\beta}(z,w)\,dE\,dE'.}
\tag{F1}
$$
Every term is a two-dimensional integral of an explicit finite product and its derivatives. The sum of integrals of absolute values is finite. Retaining $m+n\le N$ incurs entrywise error at most
$$
\frac{e^{2\eta t}}{4\eta^2t^2}
 \sum_{h>N}\binom{h+3}{3}
       \left(\frac{D|J|}{\eta}\right)^h .
\tag{F2}
$$
The estimate is independent of the potential law, its width, the volume, and the four positions. Return to the identity channel at $t=0$.

**Proof.**

$\langle1\rangle1.$ Write $R(z)=(z-H)^{-1}$ and $R_0(z)=(z-\operatorname{diag}h)^{-1}$. Since $\|R_0(z)JA\|\le D|J|/\eta<1$, the resolvent identity gives an operator-norm-convergent Neumann series. A path $\alpha$ contributes $(-J)^m\prod_j(z-h_j)^{-a_j}$. The lower-half-plane resolvent is treated identically. Products at a site have mean $M_{a,b}$: when $a=b=1$ this follows by partial fractions, and repeated differentiation gives the stated formulas. All derivatives at nonreal arguments may be passed through expectation because the inverse distances from the real axis are bounded. Independence across distinct sites then gives $F_{\alpha,\beta}$.

$\langle1\rangle2.$ For real $\lambda$ and $t>0$, contour integration of the double pole, or differentiation of the elementary exponential Fourier transform, gives
$$
\int_{\mathbb R} e^{-iEt}\partial_z(z-\lambda)^{-1}dE
   =2\pi t\, e^{-\eta t}e^{-it\lambda}.
$$
With $w=E'-i\eta$ and the conjugate Fourier sign, the result is $2\pi t e^{-\eta t}e^{it\lambda}$. The integrals are absolutely convergent, bounded in absolute integral by $\pi/\eta$. For a matrix element the complex scalar spectral measure has total variation at most $1$, by Cauchy–Schwarz for orthogonal spectral projections. Spectral integration therefore proves these inversion formulas for the differentiated matrix resolvents, including in infinite volume. Multiply the inversions and average.

$\langle1\rangle3.$ A $z$ derivative of the individual upper path product produces $m+1$ summands with a total of $m+2$ denominator factors in each. Bound $m$ factors by $\eta^{-1}$ each. The remaining two satisfy
$$
\int_{\mathbb R}|E+i\eta-h_j|^{-1}|E+i\eta-h_k|^{-1}\,dE
 \le \frac{\pi}{\eta}
$$
by Cauchy–Schwarz, for arbitrary real $h_j,h_k$ including equality. Hence the upper absolute integral is at most $(m+1)\pi/\eta^{m+1}$, and the lower one is at most $(n+1)\pi/\eta^{n+1}$. These bounds apply before disorder averaging. Each starting point admits at most $D^m$ walks of length $m$. Summing the product bound and using $\sum_{m=0}^h(m+1)(h-m+1)=\binom{h+3}{3}$ proves absolute convergence and (F2), and justifies all exchanges in (F1). $\square$

The site counts make explicit how repeated visits to the same impurity couple the two histories. Even in the solvable Cauchy one-particle example, $g(z)=1/(z+i\gamma)$ above the axis and $g(w)=1/(w-i\gamma)$ below it. The displayed partial fraction then gives $M_{1,1}=g(z)g(w)[1+2i\gamma/(z-w)]$. Replacing the two-branch average by the product of two single-branch averages loses this term. The Gaussian formula likewise retains all repeated-visit correlations.
