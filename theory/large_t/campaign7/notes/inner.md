# An inner strip of half-width 0.032

29 December 2026. Working proof, unrefereed. This continues [HALL §2](../proofs/HALL.md) and the retained-diagonal estimate for the [exterior](exterior.md). Use [REVIEW58 A1, me-spectral, A3, me-moments and A4, me-certificate](../../REVIEW58.md) with the [pending audit](../../../../consolidation/audit/PENDING5.md). We use A4's one-site percentages, truncated second moment, overflow coefficient and four-direction bound with the computer-assisted scope specified by the referee. The [new exact comparisons](../checks/inner.py) cover the calculations below. A separate [rerun](../RETURNS.md#checks) of the four original programs reproduced their archived output.

## Result

Work with $K=K_0+\operatorname{diag}q$, $K_0=-A_\phi$ on the infinite plane, $\phi=2\pi/3$, iid $q_x=.2 v_x$ for standard normal $v_x$. Let
$$
   d=1+\sqrt3,\qquad g=d/2,\qquad \Delta=(3-\sqrt3)/2,\qquad
   p(t)=t^3-6t,\qquad s=2/3.
$$

**Theorem (derived here, unrefereed).** For every real $E$ with $||E|-g|\le .032$, every nonzero real $\eta$ and every site $y$,
$$
 \sum_x e^{.00005|x-y|_1}\mathbb E
     |(K-E-i\eta)^{-1}_{xy}|^{2/3}\le 1200000 .                      \tag{1}
$$
In particular the two closed strips are pure point almost surely and have exponentially decaying expected spectral total variation by A3. This is a fixed-coupling result. The decay rates of A4 on the $.003$ strips and HALL on the $.017$ strips are stronger. The new strips are more than ten times as wide as the A4 strips at the benchmark.

The estimate uses the original A4 clipping rule without changing the overflow threshold. On many sites the clipping proof consumes only part of the local quadratic form. Those unused terms control the sum of the fractional powers of a resolvent column. A separate estimate on the clean cubic controls the cost of the source of the column.

## Proof

⟨1⟩1. **The unused terms.** By symmetry it is enough to take $|E+g|\le .032$. Set $H_0=K_0+g$, $\mathcal L=4-p(K_0)$. The A4 clean identity gives $\|K_0\|=d$, $H_0^2\ge\Delta^2$ and
$$
     \mathcal L=(d-K_0)(H_0^2-\Delta^2),\qquad
     \langle f,\mathcal Lf\rangle=\sum_{\{x,y\}:x\sim_3 y}|f_x+f_y|^2 .
$$
Here $x\sim_3 y$ means a displacement of three along an axis. The first identity follows by polynomial multiplication and the second by the length-three translation formula in [Exterior step 1](exterior.md). Each component of this graph is a square lattice.

⟨2⟩1. Take $b=.575$, $a=.149$. Call $x$ high if $|q_x|>b$, otherwise low. Write $m_x$ for the number of high neighbours in this graph, $\nu_x=(b^2-q_x^2)_+$ and $L_l(u)=a u/(la+u)$ for $l\ge1$. For a low site $x$ with $m_x\ge1$ put
$$
 U_x=\nu_x+\sum_{y\sim_3 x:\ y\ {\rm low},\ m_y=0} L_4(\nu_y).
$$
For each $j$ compute $\varrho_j=\sum_{x\sim_3 j:\ x\ {\rm low}}L_{m_x}(U_x)$ with the counts taken **as if $j$ were high**. Clip $q_j$ at magnitude $\sqrt{b^2+\varrho_j}$ with the original sign, obtaining $V_j$. Put $D'_j=q_j-V_j$. Then $\varrho_j$ is independent of $q_j$, depends only on sites within three graph steps, and $V$ is a bounded real diagonal since $\varrho_j\le4a$. This is precisely A4's clipping at coupling $.2$.

⟨2⟩2. On the actual field define $J_y=0$ if $m_y>0$, and otherwise let $J_y$ count the neighbours $x\sim_3 y$ for which **all three other neighbours** of $x$ are low. This definition ignores the value at $y$. Set
$$
                  U'_y=\nu_y J_y/4 .
$$
The resulting form bound is
$$
               V^2\ \le\ b^2+a\mathcal L-\operatorname{diag}U'.    \tag{2}
$$
Indeed $a|f_y+f_x|^2+(u/l)|f_y|^2\ge L_l(u)|f_x|^2$ by completing a square. A low $y$ with no high neighbour first supplies one fourth of its budget to each neighbouring low $x$ with $m_x\ge1$, using their common edge. The $J_y$ other shares are unused. A low $x$ with $m_x\ge1$ then distributes $U_x$ equally to its high neighbours by the same inequality. These edges are separate from the first ones. Each actual high site has at most the resulting excess $\varrho_j$ in $V_j^2-b^2$, and a low site has $V_y^2-b^2=-\nu_y$. Summation gives (2) on finite supports, hence everywhere by boundedness.

⟨1⟩2. **Weighted inverse.** Let $z=E+i\eta$, $G_c=(K_0+V-z)^{-1}$ and $G=(K-z)^{-1}$. On the maximal diagonal domain $G=G_c-G_cD'G$ on columns, with the multiplication $D'G\delta_y$ square summable. All entries are measurable by open exhaustion on the finitely supported core. For a fixed source $j$ use $k=.0078$, and conjugate the clipped denominator by $e^{k r_l(x)}$ on the left and its inverse on the right, where $r_l(x)=\operatorname{dist}(|x-j|_1,2l\mathbb Z)$ for positive integer $l$. The change $T$ in $K_0$ has norm at most $d(e^k-1)$. Indeed each bond increment is $\pm1$. The change is $(\cosh k-1)K_0+\sinh k\,B$ where $B_{xy}=(r_l(x)-r_l(y))(K_0)_{xy}$. Conjugate $K_0$ by $i^{r_l}$ and divide by $i$ to get $B$ of norm $d$.

⟨2⟩1. Set $H=H_0-i\eta$, $f=e^{k r_l} G_c\delta_j$, $t=.09$, $a_1=(1+t)a=.16241$, $g_0=.00075$, $h=.00625$. The folded equation gives
$$
 \|Hf-\delta_j\|^2=\|(V+T-(E+g))f\|^2
       \le(1+t)\|V f\|^2+(1+1/t)\cdot .0534^2\|f\|^2
$$
since $.032+2.73206(k+k^2/(2(1-k)))<.0534$. Also
$$
    \Delta^2-(1+t)(b^2+.0534^2/t)>g_0+h,\qquad 2d a_1<1 .
$$
Thus $A=H_0^2-\Delta^2-a_1\mathcal L+g_0\ge g_0$ by step 1. Expanding the preceding square and using (2) yields
$$
 \sum_x(h+(1+t)U'_x)|f(x)|^2
 \le 2\Re\langle H f,\delta_j\rangle-1-\langle f,(A+\eta^2) f\rangle.
$$

⟨2⟩2. Complete the square in the positive operator $A+\eta^2$. The right side is at most
$$
 \langle\delta_j,H(A+\eta^2)^{-1}H^*\delta_j\rangle-1
 =\left\langle\delta_j,
    \frac{\Delta^2-g_0+a_1\mathcal L}{A+\eta^2}\delta_j\right\rangle
 \le\left\langle\delta_j,
    \frac{\Delta^2-g_0+a_1\mathcal L}{A}\delta_j\right\rangle .
                                                                    \tag{3}
$$
The equality uses commutation of the clean polynomials. The last numerator is nonnegative. It is important that the unit source norm was subtracted in (3).

⟨1⟩3. **A clean diagonal bound of $5.05$.** In the A4 three-site Fourier decomposition, $\mathcal L$ is scalar $r\in[0,8]$ and the three eigenvalues $x_i$ of $K_0$ are the roots of $p(x_i)=4-r$. Magnetic covariance makes the diagonal in (3) the average of a third of the fibre trace. As in [Exterior step 2](exterior.md), write $\langle\cdot\rangle$ for the scalar probability average over $r$.

⟨2⟩1. Put $c_0=g_0-a_1 r$, $u=3d^2-6$. For $r>0$, $A$ on the $i$th eigenvalue equals $r/(d-x_i)+c_0$ by step 1. From the cubic and $p(d)=4$,
$$
 \prod_i \big(r+c_0(d-x_i)\big)
      =r\big(r^2+3d c_0r+u c_0^2+c_0^3\big).
$$
Differentiate logarithmically in $c_0$ at fixed $r$ and then use its assigned value. Thus the integrand in (3) after the fibre trace is
$$
 F(r)=
 \frac{(\Delta^2-g_0+a_1 r)(dr+\tfrac23 u c_0+c_0^2)}
      {r^2+3d c_0r+u c_0^2+c_0^3}
 \le \frac4{.01+r}+1.55+.225r .                                   \tag{4}
$$
At $r=0$ use continuity of the trace of the gapped finite inverse, or the formula by its right limit.

⟨2⟩2. Here is a polynomial certificate for the inequality. Let $d_-=2.73205$, $d_+=2.73206$, $u_\pm=3d_\pm^2-6$. Expansion and $\Delta^2<.402$ give a lower bound $Y$ for the denominator and an upper bound $X$ for the numerator, where
$$
 \begin{split}
 Y={}&u_-g_0^2+g_0^3+(3d_- g_0-2u_+a_1g_0-3a_1g_0^2)r\\
     &+(1-3d_+a_1+u_-a_1^2+3g_0a_1^2)r^2-a_1^3r^3,\\
 X={}&(.402-g_0+a_1r)
 \big(\tfrac23u_+g_0+g_0^2+(d_+-\tfrac23u_-a_1-2g_0a_1)r+a_1^2r^2\big).
 \end{split}
$$
For $Q=Y$ and $Q=(4+(1.55+.225r)(r+.01))Y-(r+.01)X$, respectively of degrees $3,5$, the coefficients of $(1+y)^{\deg Q} Q((l+h'y)/(1+y))$ are strictly positive for each $(l,h')=(0,1),(1,4),(4,8)$ by rational expansion. Equivalently, writing $Q=\sum Q_i r^i$, sum $Q_i(l+h'y)^i(1+y)^{\deg Q-i}$ as in the [check](../checks/inner.py). As $y$ traverses $[0,\infty)$ and its limit, this proves positivity on all three closed intervals and hence (4).

⟨2⟩3. The length-three walk count in Exterior step 2 gives $\langle r\rangle=4$, $\langle(4-r)^{2i}\rangle=\binom{2i}{i}^2\le16^i/(3i+1)$ and vanishing odd moments. For $z_*=16/4.01^2$ expand geometrically, keeping the first twenty terms exactly, and use $\log(1/(1-z_*))<5.31$ by the exponential through degree twenty. Then
$$
 \left\langle\frac1{.01+r}\right\rangle
 \le\frac{1+5.31/3-
     \sum_{i=1}^{20}(1/(3i)-\binom{2i}{i}^2/16^i)z_*^i}{4.01}
 <.650 .
$$
Together (3) and (4) are bounded above by $4\cdot.650+1.55+4\cdot.225=5.05$. Remove the fold by Fatou in step 2 to obtain
$$
 \sum_x e^{2k|x-j|_1}(h+(1+t)U'_x)|G_c(x,j)|^2\le5.05.               \tag{5}
$$

⟨1⟩4. **How often a share is available.** For the fixed column $j$ tilt by either $F'=1$ or $F'=|D'_j G_{jy}|^s$, normalized by its mean if positive, and write $\mathbb E_*$ for this expectation. A zero mean gives a trivial estimate in step 5. The tilt is integrable since $D'_j$ is bounded in modulus by $|q_j|$ and the nonreal inverse norm is bounded. Outside the three-step graph ball of $j$, the conditional law of any $v_x$ given all other coordinates is of A4's form, proportional to
$$
      e^{-v^2/2}|c_1v+c_2|^s/|v-z'|^s .
$$
Indeed $D'_j$ is independent of that variable, and single-site Schur inversion makes $G_{jy}$ an affine ratio. The standard Gaussian itself is such a law by taking cancelling factors. Consequently outside that ball $\mathbb E_*[\min(v_x^2,24)\mid\text{others}]\le3$ and the conditional probabilities of $|v_x|>i/8$, $18\le i\le23$, are at most $25,21,17,14,11,8$ percent respectively.

⟨2⟩1. Put $D_x''=(h/(h+(1+t)U'_x))^{1/2}$. At a site $x$ outside the five-step ball of $j$, all the variables through two steps of $x$ meet the conditional bounds. Fix the variables off $x$. Then $J_x$ is fixed, including for fields where $x$ is high. With $n=J_x$ the conditional expectation of $D_x''$ is bounded, in order $n=0,\ldots,4$, by
$$
                     b_n'=1,\ .405,\ .327,\ .290,\ .267 .          \tag{6}
$$
To see this take $v=\min(v_x^2,24)$, $v_i=(i/8)^2$, and write
$$
 z_n(v)=\sqrt{\frac{h}{h+(1+t)(n/4)(b^2-v/25)_+}} .
$$
It is increasing and convex up to $v_{23}$, then constant. For $n>0$ take the affine line $l(v)$ joining upward roundings of $z_n(0)$ and $z_n(v_{18})$ to multiples of $10^{-6}$, using $\lfloor10^6 z_n\rfloor+1$ for the integer numerator. The line dominates through $v_{18}$ by convexity and is increasing. For $19\le i\le23$ let $R_i$ be the maximum of zero and the excesses of the similarly rounded values over the line at $v_{19},\ldots,v_i$. On $[v_{18},v_i]$ the excess is at most $R_i$ by convexity on each piece. Past $v_{23}$ it can only decrease. Apply the moment bound to the line and round the nondecreasing excess bound up by the conditional tails. The resulting bound is
$$
       l(3)+.04R_{19}+.04R_{20}+.03R_{21}+.03R_{22}+.11R_{23}.
$$
The last coefficient includes all mass above $v_{22}$. The four evaluations give (6), using rational square-root comparisons. For $n=0$ the value is exactly one.

⟨2⟩2. The bound $b'_{J_x}$ is increasing in every neighbouring high flag. Integrate one flag at a time, replacing it by an independent Bernoulli of parameter $.08$ via the uniform conditional inequality. This is domination for increasing functions of the flags. It uses no independence in the tilted field. A high flag among the four first neighbours forces $J_x=0$. Otherwise label the eight graph sites at distance two cyclically by $0,\ldots,7$, with even indices on the axes. For a subset $A$ of their high indices put
$$
        n(A)=\#\{0\le i<4:\{2i-1,2i,2i+1\}\cap A=\varnothing\},
$$
where indices are reduced modulo eight. These are precisely the available directions. We obtain the finite bound
$$
 \mathbb E_* D_x''
 \le 1-.92^4\sum_{A\subset\{0,\ldots,7\}}
        .08^{|A|}.92^{8-|A|}(1-b'_{n(A)}) < .503 .                  \tag{7}
$$
The sum is checked by the 256 terms in [inner.py](../checks/inner.py).

⟨1⟩5. **The two costs of a column.** Write $w=.00005$, $\theta=k-3w/2$, $B=1+2/(e^\theta-1)$ and $T_j=B^{-2}\sum_x e^{-\theta|x-j|_1}D_x''$. The weights sum to one. The five-step graph ball contains $61$ sites. There use $D_x''\le1$. Elsewhere use (7). Thus $\mathbb E_* T_j\le .503+61\theta^2/4<.505$ since $B^{-1}=\tanh(\theta/2)\le\theta/2$. Apply Hölder with exponents $3,3/2$ to (5) and use concavity of the $2/3$-power under the tilt. For either $F'$ in step 4,
$$
 \begin{split}
 \mathbb E\left[F'\sum_x e^{w|x-j|_1}|G_c(x,j)|^s\right]
 &\le\left(\frac{5.05}{h} B^4\right)^{1/3}
                (\mathbb E_* T_j)^{2/3}\mathbb E F'\\
 &\le 9810\,\mathbb E F' .
 \end{split}                                                       \tag{8}
$$
The last bound uses $B\le1+2/\theta$.

⟨2⟩1. Separately, by conditional integration at $j$, $G_{jy}$ has constant numerator over $\lambda v_j-\zeta$ for a fixed complex $\zeta$. The threshold in units of $\lambda$ is $\Gamma'=\sqrt{b^2+\varrho_j}/\lambda\ge23/8$. The single-site overflow estimate of A4, in the form of REPORT58 (3.4), gives
$$
 \mathbb E_{v_j}|D'_j G_{jy}|^s
 \le (2\pi)^{-1/2}\,2.49
       \left(\frac{\lambda^2}{23/8}\right)^{1/3}
       e^{-(23/8)^2/2} e^{-\varrho_j/.08}
       \mathbb E_{v_j}|G_{jy}|^s .
$$
The prefactor before the last exponential is below $.00386$. Under the tilt $|G_{jy}|^s/\mathbb E|G_{jy}|^s$ the off-site conditional laws have the same affine ratio form. The A4 four-direction estimate for exactly the rule in step 1 gives the weighted expectation of $e^{-\varrho_j/.08}$ at most $.02614$. Consequently
$$
                 \mathbb E |D'_j G_{jy}|^s
                   \le .000101\,\mathbb E |G_{jy}|^s .              \tag{9}
$$
If the tilt has zero mass the bound is immediate. The clipping rule in (9) is unchanged because (2) counts only shares never used to pay a high neighbour.

⟨1⟩6. **Absorb the remainder.** The expected sum $Z_l=\sum_x e^{w\min(|x-y|_1,l)}\mathbb E |G_{xy}|^s$ is finite for fixed height and $l$. Indeed the same fold at exponent $\log(1+|\eta|/8)$ changes hopping by at most $|\eta|/2$ by row and column sums. The inverse norm is bounded by $2/|\eta|$ by the Neumann series. Fatou and Hölder with zero target exponent give a finite unweighted sum. The resolvent identity in step 2 has absolutely convergent intermediate sums by Cauchy–Schwarz. Raise to power $s$, use subadditivity, Tonelli and $\min(|x-y|_1,l)\le |x-j|_1+\min(|j-y|_1,l)$. Applying (8) and then (9) gives
$$
           Z_l\le9810+9810\cdot .000101\,Z_l .
$$
The resulting bound is below $1200000$ by division. Remove the truncation by monotone convergence. Checkerboard conjugation followed by negation and $q\mapsto-q$ gives the other strip by reversing height. The domains are unchanged and the Gaussian law is symmetric. Apply A3 for the spectral consequences.

⟨1⟩7. **QED** by ⟨1⟩1–6. This enlarges the two established localised regions around the gap centres. It does not show that the region between the two predicted central transitions is localised, or that those transitions are distinct.
