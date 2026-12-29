# Logarithmic growth at every exceptional Fermi cut

29 December 2026. Working proof, unrefereed. This strengthens the single-cut obstruction in [the nested cutoffs proof](nested-cut.md). Its main inputs are [the forced blocks at different heights](current-transport.md#proof-of-theorem-1) and [the matrix Hilbert transform and contour estimates](cut-fourth.md#proof-of-theorem-1). The argument establishing growth does not require the conversion from a finite-square pass to an interval of localisation. See [REVIEW58 A1, me-spectral](../../REVIEW58.md) and the [audit notice](../../../../consolidation/audit/PENDING5.md).

## Statement

Take the infinite plane $K=-A_\phi+\operatorname{diag}q$, $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$. Write $d(x)=|x|_\infty$, $B_r=\{x:d(x)\le r\}$, $H=K-E$,
$$
 P=\mathbf1_{(-\infty,0]}(H),\qquad S=1-2P,\qquad
 \mathcal B_r(E)=\mathbb E\|\chi_{B_r^c}P\delta_o\|^2,\qquad
 m=2^{256},\quad \nu=m^{-2^{50}}.
$$
The test probability $p_n(E)$ is for a unit vector on $B_{4n}$ solving $H f=0$ on $B_{4n-1}$ with core norm on $B_n$ greater than $1/(1024n)$.

**Theorem 1 (derived here).** Suppose $E$ is a persistent failure, that is, $p_n(E)\ge10^{-8}$ for every $n\ge10^6$. Then for **every** integer $k\ge2^{62}$,
$$
 \begin{split}
 \sum_{i=7k}^{64k} 4^i \mathcal B_{2^i}(E)&\ge\nu k,\\
 \mathbb E\sum_{2^{7k}<d(x)\le 2^{256k}} d(x)^2|P(x,o)|^2
                         &\ge\nu k/2.
 \end{split}                                              \tag{1}
$$
In particular, at every such **single prescribed cut**,
$$
 \begin{split}
 \liminf_{z\to\infty}
    \frac{\mathbb E\sum_{d(x)\le z}d(x)^2|P(x,o)|^2}{\log_2 z}
          &\ge \nu/1024,\\
 \mathbb E\sum_x \frac{d(x)^2}{1+\log_2(1+d(x))}|P(x,o)|^2
          &=\infty .
 \end{split}                                              \tag{2}
$$
By [HALL Theorem 6](../proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates) and [the nested cutoffs note, Corollary 3](nested-cut.md#proof-of-corollary-3), finiteness of the second expression, or even a zero lower limit in the first, would imply local exponential dynamical localisation. Conversely such localisation gives finiteness of the ordinary Fermi second moment. The bounds in (1) apply at the fixed energies in [the three smaller windows](windows.md#location-and-weight) within their stated dependencies. These conclusions leave open whether the bound on each individual dyadic tail can be made proportional to $4^{-i}$ at all large $i$.

**Idea.** Distinct starting sizes force distinct pairs of spatial scale and inverse height. Several heights can occur at the same spatial scale. To count all of them, split each logarithm commutator into an error small in operator norm and a part with controlled sum of fourth powers of singular values. On this second part first discard the small singular values, then use an estimate summable over heights in squared Hilbert–Schmidt norm. The use of a fourth power first is important for summing the smaller spatial scales.

## Proof of Theorem 1

### 1. What must be counted

⟨1⟩1. Put $B=2^{16}$ and $\delta=2^{-300}$. For each $u=k,\ldots,2k-1$ the proof of [the forced block estimate (10)–(11)](current-transport.md#proof-of-theorem-1) at $p=6$ gives $1\le j\le\lceil(2u+8)/3\rceil\le u$ with the following property. Put
$$
     a=u+j,\quad v=u+6j,\quad L=B^a,\quad t_v=B^{-v},
       \quad \psi_L(x)=\big(1-2\operatorname{dist}_\infty(x,B_L)/L\big)_+ .
$$
Then
$$
             \Pr\big\{\|[t_v(H+it_v)^{-1},\psi_L]\|>\delta\big\}
                           >2^{-256}.                              \tag{3}
$$
Indeed the block there is between $B_L$ and $3L/2<d(x)<5L/2$, where the cutoff takes the values one and zero. Either sign in the violation of the block estimate gives (3) by adjunction. The constant there is $2^{-32\cdot6-108}=\delta$. At each $u$ choose one witnessing $j$ deterministically. All $k$ pairs $(a,v)$ are distinct by $v-a=5j$. They have $k\le a\le4k$, $t_v\ge L^{-6}$. Let $n_a$ count the chosen pairs with a given $a$. Thus $\sum_a n_a=k$. No shared disorder event has been inferred from (3).

### 2. A fourth power for the part of the commutator that matters

⟨1⟩2. **Claim.** At a fixed such $L=2^n$, $n=16a$, use $\tau=L^{-16}$, $A=\frac12\log(H^2+\tau^2)$ and $\psi=\psi_L$. There is an event $\mathcal E_L$ with failure probability below $2^{-258}$ and a decomposition
$$
       [A,\psi]=D_0+D,\qquad [S,\psi]=F_0+F
$$
such that on this event $\|D_0\|+\|F_0\|\le2^{-400}$ and
$$
 \mathbb E\mathbf1_{\mathcal E_L}(\|D\|_4^4+\|F\|_4^4)
 \le m^{2^{49}}\sum_d\frac dL
               \left(s^2\mathcal B_s(E)+s^2\tau\right),\qquad
      d=2^i,\quad \lfloor n/2\rfloor\le i\le n,\quad s=d/m.         \tag{4}
$$
Here $\|T\|_p^p=\operatorname{Tr}|T|^p$ denotes the Schatten norm to power $p$. There is no hypothesis on the size of the Fermi column. Both terms in the decomposition will be finite rank. Write $b_s=s^2\mathcal B_s(E)+s^2\tau$.

⟨2⟩1. **One spatial block.** Take $x\in s\mathbb Z^2\cap B_{16L}$ and use the square $X=x+B_s$ and exterior $Y=(x+B_d)^c$. Use the shift $V$ and coordinate $c$ of [the fourth-moment proof, step 2.1](cut-fourth.md#proof-of-theorem-1) at this $s,x$. Denote its precision by $\gamma=5\|V\|_2$ to avoid conflict with $D$. Then $1\le\gamma^2\le2^{37}\log m$, $c$ is Gaussian of density $p(c)=\gamma e^{-\gamma^2c^2/2}/\sqrt{2\pi}$, independent of the orthogonal variables. Put
$$
 l=\log_2(L/s),\qquad \mathcal E_{d,x}=\{|\gamma c|\le8\sqrt l\}.
$$
Intersect all these events to form $\mathcal E_L$. Each failure costs at most $2e^{-32l}$ by the Gaussian exponential bound. For fixed $l$ there are at most $2^{12}2^{2l}$ centres, so summing over the distinct $l\ge256$ costs at most $\sum_{l\ge256} 2^{13-30l}<2^{-258}$.

⟨2⟩2. For the block $M=\chi_X A\chi_Y$ split its singular values at $\theta=2^{11}m^{-24}$. Write $M=M_0+M_1$ with singular values $\min(\sigma_i,\theta)$ in $M_0$ and $(\sigma_i-\theta)_+$ in $M_1$, using the same left and right vectors. These are measurable operations, for instance $M_1=g(MM^*)M$ with $g(t)=(1-\theta/\sqrt t)_+$ for $t>0$ and $g(0)=0$. We have
$$
 \begin{split}
 \|M_0\|&\le\theta,\\
 \mathbb E\mathbf1_{\mathcal E_{d,x}}\left(
       \|M_1\|_4^4+\|\chi_X S\chi_Y\|_4^4\right)
          &\le m^{2^{48}}(L/s)^{1/2} b_s .
 \end{split}                                              \tag{5}
$$

⟨3⟩1. First use a finite subset of $Y$. In the notation of [the fourth-moment proof, steps 2–5](cut-fourth.md#proof-of-theorem-1), the jump obeys $\|J\|\le\pi$ and $\mathbb E\|J\|_{\rm HS}^2\le 2^{13} b_s$ by the same direct calculation in step 2.3 there before inserting the smallness premise. For $c\in I_b=[b-1/2,b+1/2]$, $b\in\mathbb Z$, the Cauchy formula of step 4 there gives $M$ as the sum of a block of norm at most $\theta$ and a scalar of modulus at most $m^8$ times $TF_b(c)$, where $T$ is the Hilbert transform and $F_b=\mathbf1_{|c-b|\le1}\exp(-32(\log m)(c-b)^2)J(c)$. Thus $\|M_1\|_4^4\le m^{32}\|TF_b(c)\|_4^4$. Indeed each singular value of a sum is at most the corresponding singular value of one summand plus the norm of the other, by restricting to the orthogonal complement of the first $i-1$ right singular vectors for the $i$-th estimate.

⟨3⟩2. For any interval $I_b$ meeting the constraint on $c$ we have $|b|\le8\sqrt l/\gamma+1$. The density ratio satisfies
$$
 \frac{\max_{I_b}p}{\min_{[b-1,b+1]}p}
 \le e^{2\gamma^2(|b|+1)}
 \le e^{l/4+260\gamma^2}
 \le (L/s)^{1/2}m^{2^{46}}.
$$
Use $16\gamma\sqrt l\le l/4+256\gamma^2$, $\log 2>1/2$ and $260\cdot2^{37}<2^{46}$. At fixed orthogonal variables integrate over the allowed $c$ in $I_b$, bound its density by the numerator, apply the $p=4$ case of (3) in the fourth-moment proof, then restore the Gaussian density on the support of $F_b$ using the denominator. This costs $3^4$ times the displayed ratio and bounds the integral of $\|TF_b\|_4^4$ by that constant times the Gaussian integral of $\|J\|_4^4$ on $[b-1,b+1]$. These latter intervals have multiplicity at most three. Sum and average over the orthogonal variables using $\|J\|_4^4\le\pi^2\|J\|_{\rm HS}^2$. The sign block has fourth Schatten power at most its squared Hilbert–Schmidt norm, of expectation at most $36s^2\mathcal B_s(E)$. These estimates give (5) with room since $3^5\pi^2 2^{13}<2^{25}$.

⟨3⟩3. Exhaust $Y$ by finite subsets. All blocks have a fixed finite output space. Their restrictions converge in operator norm by summing the finitely many squared row tails, with each row square summable by boundedness of the off-diagonal block. Continuity of the singular values and Fatou's lemma give (5) on the full exterior.

⟨1⟩3. **Assembling (4).** Use exactly the tile partition in [the fourth-moment proof, step 6](cut-fourth.md#proof-of-theorem-1), with $d$ as in (4). Treat the smallest adjacent tile pairs as an operator-norm error, of combined size at most $54(64n+1)2^{-n/2}$. For every other pair at spatial scale $d$ use (5) on each output subtile of side $s$ and its required inputs. Use restrictions of $M_0,M_1$ as the two parts of the logarithm block. For the exterior terms with the cutoff on the input side use the adjoints of the same choices. Both singular value norms and operator norms decrease under the restrictions. The sign block goes entirely in the fourth-power estimate except at the smallest adjacent pairs.

⟨2⟩1. The error from the small operator parts at level $d$ is at most $2^{11}(d/L)m^2\theta$, also for $d=L$. Indeed step 6 of the fourth-moment proof uses only a uniform block bound, summing over $m^2$ subtiles for an output tile. Here the bound is $\theta$. Since $\sum_d d/L\le2$ and $n\ge2^{62}$, this gives the claimed combined bound $2^{-400}$ including the smallest adjacent pairs.

⟨2⟩2. For $d<L$, group blocks by the relative tile offset (at most $11^2$ choices) and the position of the output subtile (at most $m^2$ choices). Only tile pairs meeting the support of $\psi$ on at least one side need be included. For a fixed group, the output subtiles are disjoint and the input tiles are disjoint. Thus their fourth Schatten powers add. Subtract the value of $\psi$ at the output tile origin before taking the two terms of a commutator. Their combined norm costs at most $14d/L$ times the corresponding block norm as in the tile proof. This estimate holds in Schatten norm since multiplication by a bounded operator on either side costs at most its norm, by the singular value characterisation used in step 2.2.1. Each output subtile appears for at most $11^2$ offsets. The fourth power of the sum of the group norms costs at most $(11^2 m^2)^3$ times the sum of their fourth powers by Hölder. For $d=L$, use the full nonadjacent input union for each relevant subtile with the cutoff on the output. There are at most $16^2 m^2$ individual terms, then their adjoints for the other orientation. Use the same inequality directly with at most $2^9m^2$ groups and multiplication norm one.

⟨2⟩3. Denote the two resulting operators at this level by $D_d,F_d$. Using (5) and the count of centres in step 2.1,
$$
 \begin{split}
 \mathbb E\mathbf1_{\mathcal E_L}
       \big(\|D_d\|_4^4+\|F_d\|_4^4\big)
  &\le 2^{64}m^6(d/L)^4(L/s)^2 m^{2^{48}}(L/s)^{1/2} b_s\\
  &\le m^{2^{48}+10}(d/L)^{3/2} b_s .
 \end{split}
$$
For the first constant use $(2^9)^3\,2^8\,14^4\,2^{12}<2^{64}$, allowing $2^8$ repeats per subtile. The second uses $s=d/m$ and $2^{64}\le m$. All these operators have finite rank since at every scale the relevant tiles are finite in number, with a finite end even in the exterior terms. To sum the levels, for either list of norms $z_d$ use
$$
  \left(\sum_d z_d\right)^4\le
       \left(\sum_d(d/L)^{1/6}\right)^3\sum_d(L/d)^{1/2}z_d^4 .
$$
The first sum is at most $16$ by geometric summation. The resulting bound is (4), with $D=\sum_d D_d$ and $F=\sum_d F_d$.


### 3. Counting many heights at one spatial scale

⟨1⟩4. **Linear commutator maps.** For $h=f,g$ where
$$
          f(x)=e^x/(1+e^{2x}),\qquad g(x)=1/(1+e^{2x}),
$$
write $b_v=\log t_v=-v\log B$ and define
$$
 \mathcal L_{h,v}(Y)=\frac{1}{2\pi}\int_{\mathbb R}
      \widehat {h'}(u)e^{-iub_v}\int_0^1
             e^{i(1-y)uA}Y e^{iyuA}\,dy\,du .
$$
The Fourier convention is that of [the logarithm argument, step 6](cut-log.md#proof). Its derivative estimate gives $\|\widehat {h'}\|_1/(2\pi)\le16$. Thus these strong integrals have norm at most $16\|Y\|$. On $Y=[A,\psi]$, Duhamel and Fourier inversion as there give $[h(A-b_v),\psi]$. Put
$$
       \Phi_v(Y,Z)=S\mathcal L_{f,v}(Y)-i\mathcal L_{g,v}(Y)
                             +Z f(A-b_v) .
$$
Then
$$
 \begin{split}
 \|\Phi_v(Y,Z)\|&\le32\|Y\|+\|Z\|,\\
 \sum_{v\in\mathbb Z}\|\Phi_v(Y,Z)\|_2^2
                         &\le2^7(\|Y\|_2^2+\|Z\|_2^2).
 \end{split}                                                       \tag{6}
$$
The second assertion is for Hilbert–Schmidt inputs.

⟨2⟩1. To prove the second assertion, first approximate $A$ by a finite-valued spectral step function of $A$ with spectral projections $P_i$ and values $\lambda_i$. In the $(i,j)$ block the inner integral and Fourier inversion give the multiplier
$$
             \int_0^1 h'\big((1-y)\lambda_i+y\lambda_j-b_v\big)\,dy
$$
on $P_i Y P_j$. For $h=f,g$ use $|h'(x)|\le2e^{-|x|}$. Since the $b_v$ have spacing greater than one, $\sum_v |h'(x-b_v)|^2\le 8/(1-e^{-2})<16$ uniformly by summing separately on either side. The same bound holds for $f$ in place of $h'$. Jensen and orthogonality of blocks in Hilbert–Schmidt norm give a bound $16\|Y\|_2^2$ for the sum for each $\mathcal L_{h,v}$, and $16\|Z\|_2^2$ for the last term. Sum three terms by Cauchy–Schwarz and use $\|S\|\le1$.

⟨2⟩2. Take step functions converging pointwise to the identity, for example truncate to $[-b,b]$ and round down to the grid $1/b$ for positive integers $b$. The corresponding unitaries and their adjoints converge strongly by spectral calculus. Against a Hilbert–Schmidt factor on either side this gives convergence in Hilbert–Schmidt norm by finite-rank approximation. Dominated convergence for the Fourier integrals, whose integrands have integrable Hilbert–Schmidt bounds, yields convergence at each $v$. The same argument applies to the bounded multiplier $f$. Fatou proves (6).

⟨1⟩5. **How many heights can pass (3).** At a height in (3) the norm difference between $[t_v(H+it_v)^{-1},\psi]$ and $\Phi_v([A,\psi],[S,\psi])$ is at most $6\tau/t_v\le6L^{-10}$ by [the logarithm argument, step 6](cut-log.md#proof). It uses the two real functions in step 4 and the sign $S$. On $\mathcal E_L$ discard $D_0,F_0$, costing at most $33\cdot2^{-400}$ by (6). In $D,F$ retain only singular values greater than $2^{-310}$, giving $D',F'$ respectively. The discarded parts together cost at most $33\cdot2^{-310}$ in (6)'s operator estimate. The three errors total less than $\delta/2$, and
$$
                    \|D'\|_2^2+\|F'\|_2^2
                       \le2^{620}(\|D\|_4^4+\|F\|_4^4).
$$

⟨2⟩1. On $\mathcal E_L$ every violation inside the braces in (3) forces $\|\Phi_v(D',F')\|_2>\delta/2$. Consequently the **number** of violations among the chosen $v$ for this $a$ is at most
$$
              2^{602+7+620}(\|D\|_4^4+\|F\|_4^4)
$$
by (6). The inputs to $\Phi_v$ are the same at all these heights. By (3) the expected count on $\mathcal E_L$ is greater than or equal to $2^{-257}n_a$, since each probability loses less than $2^{-258}$ in intersecting with this event. Applying (4) gives
$$
       n_a\le 2^{1486}m^{2^{49}}\sum_d\frac dL
                                  \left(s^2\mathcal B_s(E)+s^2\tau\right).
                                                                    \tag{7}
$$
The use of the event before summing removes any need for control of fourth moments in very remote Gaussian intervals.

### 4. Summation and the spatial moment

⟨1⟩6. **Summing the sizes.** Sum (7) for $k\le a\le4k$. For any fixed dyadic $d$ the sum of $d/L$ over eligible $L=B^a\ge d$ is at most two. The radii $s=d/m$ lie between $2^{8k-256}$ and $2^{64k-256}$, hence in the range of (1). At each $L$, $s^2\tau\le L^{-14}$ and the sum of $d/L$ over $d$ is at most two. Since $\sum_a n_a=k$,
$$
 k\le 2^{1486}m^{2^{49}}
     \left(2\sum_{i=7k}^{64k}4^i\mathcal B_{2^i}(E)
                               +8k\, B^{-14 k}\right).
$$
The last term including its prefactor is at most $k/2$ since $k\ge2^{62}$ and $\log_2(m^{2^{49}})=2^{57}$. This gives the first line of (1) with $\nu=m^{-2^{50}}$.

⟨1⟩7. **Truncating in space.** At displacement $h=d(x)$ the sum of the weights $4^i$ in (1) over $2^i<h$ vanishes for $h\le 2^{7k}$ and otherwise is at most $(4/3)\min(h^2,2^{128 k})$. The general bound $\mathcal B_b(E)\le 289/b$ follows immediately from [the open-square comparison (3)](energy-length.md#proof) with the open radius equal to $b$, since its own column vanishes outside $B_b$. Thus the part with $h>2^{256 k}$ costs at most $(4/3)289\cdot 2^{-128 k}\le \nu k/4$. The first line of (1) now bounds the moment on the indicated annulus below by $(3/4)(3/4)\nu k\ge\nu k/2$, establishing the second line.

⟨2⟩1. For the lower limit in (2) take $k=\lfloor(\log_2 z)/256\rfloor$ at large $z$. The lower bound $\nu k/2$ suffices. For the weighted divergence take $k=2^{62}64^b$ for successive positive integers $b$. The annuli are disjoint by $7\cdot64>256$. Throughout each the denominator is at most $256k+2$, so every annulus contributes at least $\nu/516$. This proves (2).

⟨1⟩8. **QED** by ⟨1⟩1–7 and the stated HALL dependency for the interpretation via regularity. Neither summation assumes that a typical sign of a current, a spectral branch or a Hall jump is present at the chosen point.
