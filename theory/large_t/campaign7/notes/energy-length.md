# From a finite Fermi column to the full plateau

29 December 2026. Working synthesis, unrefereed. The finite approximation is derived below. The consequences use [Two homogeneous solutions](two-solutions.md) and [HALL Theorems 6, 7 and 9](../proofs/HALL.md), all drafts. The proposition gives an alternative **sufficient condition** for the plateau milestone. No estimate verifying the condition at the benchmark has been obtained.

## What to measure

Take the magnetic plane of [the campaign](../PLAN.md). Write $W=5/\sqrt{2\pi}$, $B=1024$, $g=(1+\sqrt3)/2$ and let $\mathcal J$ be the three closed intervals remaining in $[-2-\sqrt3,2+\sqrt3]$ after removing the open intervals of radius $.003$ about $\pm g$. Write $P(E)=\mathbf1_{(-\infty,E]}(K)$ and $P^t(E)$ for the corresponding projection of the open square $B_t$. Extend finite columns by zero. Define
$$
 \mathcal B_m(E)=\mathbb E\|\chi_{B_m^c}P(E)\delta_o\|^2,\qquad
 F_{m,t}(E)=\mathbb E\|\chi_{B_m^c}P^t(E)\delta_o\|^2 .
$$
The plateau measure $D_R(I)$ counts the continuous part in full and the atomic mass outside $B_R$, as in [the finite tests](../../../../docs/finite-window-tests.md). In particular $D(R)=D_R(\mathbb R)$.

For integers $j\ge27$ set
$$
 m_j=2^{2j},\quad
 b_j=2^{-370}m_j^{-9/2}(2j)^{-21},\quad
 t_j=2^{14}/b_j,\quad n_j=2^{46}(2j)^5 2^{3j}.
$$
These are very large theoretical scales. Only $b_j$ is nonintegral. Define
$$
 \Omega_j=\{E\in\mathcal J:F_{m_j,t_j}(E)>b_j/4\},\qquad
 V_j(I)=|I\cap\Omega_j|,\qquad V_j=V_j(\mathcal J).
$$
The expectation is taken **before** thresholding. No minimisation over boundary data or choice of exceptional centres enters this observable.

**Proposition (conditional on the named drafts).**

1. The sets $\Omega_j$ are finite unions of intervals relative to $\mathcal J$. Their indicators converge pointwise on $\mathcal J$ to that of the exceptional set $\mathcal S$ in HALL. In particular $V_j\to|\mathcal S|$. If $\liminf_j V_j=0$, the plane has almost surely pure point spectrum, $D(R)\to0$ and the averaged channel converges in trace norm on every fixed trace-class input.
2. No nesting of the $\Omega_j$ is needed. If $V_j\le C n_j^{-\beta}$ for $j\ge j_0\ge27$ and $0<\beta\le1$, then $D(R)=O(R^{-\beta})$ with the explicit bound (5) below.
3. In particular the $1/10$ milestone follows from
$$
 V_j\le C' m_j^{-3/20}(2j)^{-1/2}\quad(j\ge j_0).
                                                                    \tag{1}
$$
A sufficient scalar estimate for (1) is
$$
 \int_{\mathcal J} F_{m_j,t_j}(E)^{1/100}\,dE
        \le C'' m_j^{-39/200}(2j)^{-71/100}\quad(j\ge j_0).         \tag{2}
$$
Neither estimate is assumed in the qualitative implication. No claim is made that pure point spectrum implies $|\mathcal S|=0$.

## Proof

⟨1⟩1. **Finite approximation (derived here).** For all integers $t\ge m\ge1$ and real $E$,
$$
 \left|\sqrt{\mathcal B_m(E)}-\sqrt{F_{m,t}(E)}\right|
              \le 17/\sqrt t .                                     \tag{3}
$$
Use [REVIEW58 A1, me-spectral](../../REVIEW58.md) for the mean site density bound $W<2$ on the plane. On a finite square the same estimate follows by integrating the imaginary part of the conditional diagonal resolvent $(q_x-\zeta)^{-1}$ divided by $\pi$, since $\zeta$ is independent of $q_x$ with positive imaginary part. Test against continuous compactly supported functions and send the height to zero, using the Poisson kernel and unit site mass.

⟨2⟩1. Write $a=t/16$ and convolve the lower step at zero with the probability kernel $a\,\operatorname{sinc}^2(ax/2)/(2\pi)$ where $\operatorname{sinc}(x)=\sin(x)/x$ with its continuous value at zero. Its mass is one by Plancherel on an interval and its Fourier multiplier is $(1-|v|/a)_+$ by the overlap of two intervals. As in HALL Proposition 11 the result is
$$
 f(x)=\tfrac12-\frac1\pi\int_0^a(1-v/a)\frac{\sin(vx)}v\,dv .
$$
This follows also by differentiation and the value at zero. The step error is at most $\min(1/2,2/(\pi a|x|))$ by symmetry and integration of the kernel tail. Its squared integral is at most $4/(\pi a)$ by splitting at $4/(\pi a)$. Hence the replacement of the step by $f$ for the column of either $K-E$ or $K^{B_t}-E$ costs at most $\sqrt{4W/(\pi a)}<7/\sqrt t$ in $L^2$ of the field with values in $\ell^2$.

⟨2⟩2. Couple the two columns using the same potential on $B_t$. In the interaction expansion about the diagonal the terms with at most $t$ hops coincide, since every path of that length starting at the origin stays in $B_t$. For either time sign the norm at order $l$ is bounded by $(4v)^l/l!$ by unitarity of the diagonal evolution and the volume of the ordered time simplex. The expansion follows by iterating the integral equation with bounded hopping, the remainder bounded by the next such term by unitarity. The sine integral is legitimate on the site vector by domain membership at $v=0$. Thus the difference of the smooth columns costs at most
$$
 \frac2\pi\sum_{l>t}\frac{(4a)^l}{l!\,l}
 \le\frac{8(3/4)^{t+1}}{\pi(t+1)}<3/\sqrt t
$$
by $l!\ge(l/e)^l$. Use the triangle inequality, outer coordinate restriction and the reverse triangle inequality for the two norms to obtain (3).

⟨1⟩2. **The sets converge.** Since $17/\sqrt{t_j}<\sqrt{b_j}/4$, (3) yields the inclusions on $\mathcal J$
$$
 \{\mathcal B_{m_j}>b_j\}\ \subset\ \Omega_j\
          \subset\ \{\mathcal B_{m_j}>b_j/16\}.
$$
On $\mathcal J\setminus\Omega_j$ the one-radius test of [Two homogeneous solutions](two-solutions.md) gives $p_{n_j}(E)<10^{-8}$ since $m_j\ge10^{16}$. Consequently $H_{n_j}=\{E\in\mathcal J:p_{n_j}(E)\ge10^{-7}\}\subset\Omega_j$. HALL Theorems 6–7 put every exceptional energy in every $H_{n_j}$ and give exponential mean decay of $P(E)$ at every regular cut. The latter implies eventual exclusion from $\Omega_j$ by the second inclusion, since each entry has modulus at most one and the exponential is summable with a halved rate. Dominated convergence gives the length limit.

⟨2⟩1. For fixed $m,t$ the finite expectation is real analytic in $E$. In the finite integral shift each diagonal by $-E$ so the bounded Borel integrand becomes the one at zero. The joint Gaussian density then extends to an entire function of the common shift, dominated on compact sets by a constant times a Gaussian of twice the original variance. Integration gives an entire extension by locally convergent differentiation or Morera's theorem. For fixed samples the off-core tail tends to zero at either infinite end of the energy axis since the finite projection tends to zero or identity. By bounded convergence the same holds for the mean. Hence the positive threshold cannot be identically attained. The finitely many roots on a compact set give the interval assertion.

⟨2⟩2. If the limiting length is zero, the mean site measure gives $\mathcal S$ mass zero by A1. By covariance and countability the spectral projection there vanishes almost surely. On $\mathcal J\setminus\mathcal S$ one has a countable cover by regular intervals, each pure point by HALL Theorems 6–7 and [A3, me-moments](../../REVIEW58.md). The complementary region is covered by the recorded A2 (me-gap) and A4 (me-certificate) with A3. This uses the original computer-assisted limits and [pending audit](../../../../consolidation/audit/PENDING5.md). Take the countable intersection of full-probability events. The consequences for the plateau and channel are [A15, mt-channel](../../REVIEW58.md).

⟨1⟩3. **A quantitative comparison without nesting.** For $R\ge4Bn_{j_0}$ take the largest $J$ with $4Bn_J\le R$ and let $s_i=\lfloor\log_B(R/(4Bn_i))\rfloor$ for $j_0\le i\le J$. Put
$$
 u_s=(10/3)^{16}(3/10)^{16^{s+1}},\qquad
 e_R=(10/3)^{16}(4B^2/R)^{48}+10^6B^2(4B/R)^6.
$$
For every Borel $I\subset\mathcal J$,
$$
 D_R(I)\le W\left[
 V_J(I)+u_{s_{j_0}}|I|
 +\sum_{i=j_0+1}^J u_{s_i} V_{i-1}(I)+e_R|I|\right].                 \tag{4}
$$
Indeed charge $W$ per unit length on the set that has remained in every $\Omega_i$ through $J$ by A1 and $D_R\le\mathbb E\mu_o$. On the rest partition by the **first** $i$ at which the energy is outside $\Omega_i$. This set misses $H_{n_i}$ and for $i>j_0$ it lies in $\Omega_{i-1}$. Apply HALL (28) at starting size $n_i$ and enlargement number $s_i$, and use monotonicity from $4B^{s_i+1}n_i$ to $R$. Since $B^{s_i}n_i> R/(4B^2)$, both polynomial terms in (28) are bounded in sum by $e_R$. Their integral costs at most $e_R|I|$ by disjointness. This proves (4), including any continuous mass.

⟨1⟩4. **Power transfer.** Suppose $V_i\le C n_i^{-\beta}$ as in part 2. Let $A=\max(C,|\mathcal J| n_{j_0}^\beta)$. Then
$$
 D(R)\le W\left[10^5 A(40B/R)^\beta+e_R|\mathcal J|\right]
                       +C_{\rm out}e^{-w(R+1)/4},                  \tag{5}
$$
where $w=.002$, $M=1/\sqrt{2\pi}$ and
$C_{\rm out}=(2M5^{1/3}\cdot100000(10+4/w)+2)(1+8/w)^2$
as in [A17, mw-weight](../../REVIEW58.md) on the exterior with A2 and A4.

⟨2⟩1. We have $8\le n_{i+1}/n_i\le8(28/27)^5<10$. For $d=J-i$ this gives $s_i\ge\lfloor3d/10\rfloor$. The length multiplying $u_{s_i}$ in (4) is at most $A n_J^{-\beta}10^{d+1}$, also when $i=j_0$. For fixed $s=\lfloor3d/10\rfloor$ there are at most four choices of $d$ and $10^{d+1}\le10\cdot(10^{10/3})^{s+1}$. Since $u_0=1$, $u_{s+1}/u_s\le(3/10)^{240}$ and $10^{10/3}<2200$, the total coefficient including $V_J$ is at most
$$
 1+\frac{40\cdot2200}{1-2200(3/10)^{240}}<10^5 .
$$
Use $R<4Bn_{J+1}\le40Bn_J$ and add the exterior contribution to obtain (5).

⟨2⟩2. At $\beta=1/10$, (1) gives the length condition with $C=2^{46/10}C'$. On $\Omega_j$ the $1/100$ power exceeds $(b_j/4)^{1/100}$. Thus (2) implies (1) by Markov in energy with $C'=2^{372/100}C''$, since $39/200-9/200=3/20$ and $71/100-21/100=1/2$.

⟨1⟩5. **QED** by ⟨1⟩1–4. This reduction neither establishes (1) nor locates any transition. Its qualitative part needs no rate and its quantitative part needs no hypothesis about the number of exceptional energies.
