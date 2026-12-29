# The ordinary second moment at a single Fermi cut

29 December 2026. Working proof, unrefereed. This addresses the endpoint left open in [the earlier single-cut descent](fermi-descent.md). It uses [the fourth-moment estimate](cut-fourth.md) and site averaging as in [REVIEW58 A1, me-spectral](../../REVIEW58.md). The implication from a finite pass to exponential dynamical localisation uses [HALL Theorem 6](../proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates), also a draft. See the [audit notice](../../../../consolidation/audit/PENDING5.md).

## Statements

On the infinite plane take $K=-A_\phi+\operatorname{diag}q$, $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$ and $B_d=\{x:|x|_\infty\le d\}$. Fix a real $E$. Use
$$
 H=K-E,\qquad P=\mathbf1_{(-\infty,0]}(H),\qquad
 \mathcal B_s(E)=\mathbb E\|\chi_{B_s^c}P\delta_o\|^2 .
$$
Let $p_n(E)$ be the probability that a unit vector on $B_{4n}$ solves $H f=0$ on $B_{4n-1}$ with core norm on $B_n$ greater than $1/(1024n)$.

**Theorem 1 (derived here).** Put $B=2^{16}$, $m=2^{256}$ and $\nu=m^{-2^{50}}$. For each integer $\ell\ge2^{62}$ set
$$
 \begin{gathered}
 R=2^\ell,\quad r=(mR)^2,\quad L_j=B^jr,\quad
 t_j=B^{-6j}/r,\quad J=\lceil(\log_2 r)/16\rceil,\quad N=L_{J+1}.
 \end{gathered}                                                     \tag{1}
$$
In particular $N\le B^2m^4R^4$. Then
$$
 \boxed{\quad
   \big[s^2\mathcal B_s(E)\le\nu\ \text{at every dyadic }s\in[R,R^5]\big]
               \quad\Longrightarrow\quad p_N(E)<10^{-8}.
       \quad}                                                       \tag{2}
$$
Here and below dyadic radii are integer powers of two. No neighbourhood of $E$ is tested.

**Corollary 2.** At every $E$ failing $p_n(E)<10^{-8}$ for every $n\ge10^6$,
$$
 \limsup_{s\to\infty}s^2\mathcal B_s(E)\ge \nu,\qquad
 \mathbb E\sum_x
     \frac{|x|_\infty^2\,|P(x,o)|^2}
          {1+\log_2(1+\log_2(1+|x|_\infty))}=\infty.               \tag{3}
$$
Thus even the ordinary Fermi second moment at **one cut**, if finite, forces a finite pass there. The second moment in [the plateau criterion](second-moment.md) uses atom-by-atom squares on a neighbourhood and charges continuous mass in full. Those two quantities need not agree. The subsequent [growth theorem](fermi-growth.md) improves (3) to a logarithmic lower bound for the moment inside a growing square.

**Corollary 3 (conditional on HALL Theorem 6).** The following conditions at $E$ are equivalent.

1. The Fermi moment $\mathbb E\sum_x |x|_\infty^2|P(x,o)|^2$ is finite.
2. One has $\mathcal B_s(E)=o(s^{-2})$.
3. For some $\ell$ the tests on the left of (2) hold.
4. For some $n\ge4$ one has $p_n(E)<10^{-8}$.
5. The expected total variations of the spectral matrix entries decay exponentially with site separation on some open interval about $E$.

The weakened moment in (3) can also replace item 1. This identifies the same regular energies as [the local second-moment equivalence](second-moment.md#statements). It does not show that the cut at zero passes, that there are four exceptional points, or that their set has zero length.

**Idea.** Use a local test of contraction for homogeneous solutions at height $t_j$. A good large square allows one cluster of bad smaller squares. Move the boundary of a cutoff around that cluster, then refine only near the new boundary. This produces a single cutoff whose changing edges are surrounded by good squares at every smaller size. To estimate its current, split each solution into a global approximate eigenvector and a remainder homogeneous at the current height. Apply the previous current bound to terms containing a remainder. Both solutions in each such term still solve homogeneous equations on the smaller region. This propagates a bound proportional to the new height at a fixed ratio of spatial scales.

## Proof of Theorem 1

### 1. Local tests

⟨1⟩1. **Heights and the input.** We have $r\le B^J\le Br$, $N\le B^2r^2$, $t_0=1/r$, $t_{j-1}/t_j=B^6=2^{96}$ and $t_j\ge L_j^{-6}$. At any $1\le j\le J$ apply [the fourth-moment theorem](cut-fourth.md#statement) with $L=L_j$. Indeed all the tested radii lie between $\sqrt{L_j}/(2m)\ge R$ and $L_J/m\le Bm^3 R^4\le R^5$. Thus about the origin, with failure probability at most $2^{-256}$, simultaneously for both signs,
$$
 \|\chi_X (H\pm it_j)^{-1}\chi_Y\|\le 2^{-300}/t_j
 \quad\left(
 X,Y\subset B_{4L_j},\ \operatorname{dist}_\infty(X,Y)> L_j/2
 \right).                                                         \tag{4}
$$
Magnetic covariance gives the same probability at any fixed translated centre. The event in (4) uses the entire plane. We use its probability for one implication at a time.

⟨1⟩2. **Good squares.** Put $a=2^{-128}$. Define local events at every $z\in\mathbb Z^2$ and $1\le j\le J$. The first requirement for a good level $j$ square at $z$ is that, for either sign and every vector $u$ on $z+B_{4L_j}$ with $(H\pm it_j)u=0$ on $z+B_{4L_j-1}$,
$$
                  \|\chi_{z+B_{L_j}} u\|
                       \le a\|\chi_{z+B_{4L_j}}u\| .               \tag{5}
$$
The second requirement at $j\ge2$ is the following geometric condition $\mathcal D_j(z)$. Among the level $j-1$ squares with centres
$$
             z'\in(z+L_{j-1}\mathbb Z^2)\cap(z+B_{6L_j}),
$$
there are no two bad ones at mutual centre distance greater than $16L_{j-1}$. Bad means failure of either requirement at that level. Take $\mathcal D_1$ automatic. Also define $\mathcal D_{J+1}(z)$ by the same rule, using level $J$ good squares, without defining any further contraction.

⟨2⟩1. The level $j$ tests are Borel and depend only on $z+B_{8L_j}$. For (5) restrict to unit vectors and express any violation by a countable union of positive non-strict margins, projecting closed conditions over a compact sphere. Every lower-level support fits in the indicated square by $6L_j+8L_{j-1}\le8L_j$. Induction proves the claim. Consequently at a fixed level the goodness events of two centres more than $16L_j$ apart are independent. Their probabilities do not depend on $z$ by the relative grids and magnetic translations.

### 2. One boundary that works at all smaller sizes

⟨1⟩3. **Construction.** Fix $1\le h\le J+1$ and assume $\mathcal D_h(o)$. Write $L=L_h$. We construct a cutoff $\psi$ equal to one on $B_L$ and zero outside $B_{3L}$, with $0\le\psi\le1$ and Lipschitz constant $1/r$ in sup distance. There will be a nonempty finite set $V$ and nested tubes
$$
 T_j=\{x:\operatorname{dist}_\infty(x,V)\le16 L_j\},\quad
 0\le j<h,\qquad
 T_{h-1}\subset\{x:3L/2<|x|_\infty<5L/2\}.                         \tag{6}
$$
Both endpoints of every changing edge of $\psi$ lie in $T_0$. For $1\le j<h$, all centres $z\in L_j\mathbb Z^2$ at distance at most $L_j$ from $T_{j-1}$ are good at level $j$, and their $z+B_{4L_j}$ lie inside $T_j$ with at least one layer to spare.

⟨2⟩1. For a finite set $S$ let $\partial S$ consist of **both** endpoints of every nearest-neighbour edge across which $\mathbf1_S$ changes. Begin with $S_h=B_{2L}$, $V_h=\partial S_h$. Construct $S_k$ for $k=h-1,\ldots,1$ with $V_k=\partial S_k$. We maintain
$$
  V_k\subset V_{k+1}^{+181L_k},\quad
  S_k\mathbin{\triangle} S_{k+1}\subset V_{k+1}^{+181L_k},\quad
  \operatorname{dist}_\infty(z,V_k)>40L_k
           \ \text{for every bad }z\in L_k\mathbb Z^2 .           \tag{7}
$$
A superscript $+d$ means the closed sup neighbourhood of radius $d$. No connectedness of a boundary is required.

⟨2⟩2. At step $k$ list all bad grid centres of level $k$ within $1000L_k$ of $V_{k+1}$. Any two centres in the list at distance at most $1000L_k$ must in fact be within $16L_k$. At the first step both are in $B_{6L}$ since $2L+1+1000L_{h-1}<6L$, and this follows from $\mathcal D_h(o)$. At later steps choose a point of $V_{k+1}$ nearest the first centre and a level $k+1$ grid centre within $L_{k+1}$ of that point. This grid centre is good by (7) for $k+1$. The two listed centres are within $L_{k+1}+2000L_k<6L_{k+1}$ of it and belong to its relative child grid by divisibility. Its geometric condition gives the claim.

⟨2⟩3. Distance at most $16L_k$ is therefore an equivalence relation on the list, by the triangle inequality and $32<1000$. Distinct classes are separated by more than $1000L_k$. Select every class coming within $100L_k$ of $V_{k+1}$, choose one representative $z$ in each selected class, and remove all the squares $z+B_{64L_k}$ from $S_{k+1}$ to obtain $S_k$. The representative is within $116L_k$ of $V_{k+1}$. Removed sites are within $180L_k$ and new boundary endpoints within $181L_k$ of $V_{k+1}$. This proves the first two parts of (7).

⟨3⟩1. Every endpoint in $V_k$ has distance at least $64L_k$ from each selected representative, since a site strictly inside the removed square and all its neighbours are outside $S_k$. Thus selected bad centres are at distance at least $48L_k$. Unselected listed centres were more than $100L_k$ from the old boundary and more than $1000L_k$ from each selected representative. A new endpoint is either old or within $64L_k+1$ of a representative. Bad centres off the list were more than $1000L_k$ from the old boundary. These facts give the last part of (7).

⟨2⟩4. The total displacement from $V_h$ is at most $181\sum_{k=1}^{h-1} L_k< L/128$. More generally every point of $V_1$ lies within $L_j/128$ of $V_j$ for $1\le j<h$. These comparisons use $181/(B-1)<1/128$. All the sets still contain $B_L$ and are contained in $B_{2L}$ since changes stay near the initial boundary. Set $V=V_1$ and
$$
                \psi(x)=\big(1-\operatorname{dist}_\infty(x,S_1)/r\big)_+ .
$$
When $h=1$ the starting set is already $S_1$. It is finite and nonempty, so $V$ is nonempty. This gives the announced support, values and Lipschitz constant. On any changing edge the endpoint farther from $S_1$ is exterior and is at distance at most $r$ from $S_1$, since the distances are integers differing by at most one. Join it to a nearest site of $S_1$ by a nearest-neighbour path within the lattice rectangle between them. The path lies in the sup ball of radius $r$ about that endpoint and meets $\partial S_1$. Thus both endpoints lie within $r+1$ of $V$.

⟨2⟩5. The bounds $L/128+16L_{h-1}+1<L/2$ and $V_h\subset\{2L\le |x|_\infty\le2L+1\}$ give (6). Every centre needed at level $j$ has distance at most $L_j+16L_{j-1}+L_j/128<40L_j$ to $V_j$, hence is good by (7). Its entire square $z+B_{4L_j}$ lies within $5L_j+16L_{j-1}<16L_j-1$ of $V$. This proves all requirements of the construction.


### 3. Propagating the current on that boundary

⟨1⟩4. **Induction in height.** Use the same $\psi$ from step 3 throughout. At each $0\le j<h$ take vectors $f,w$ on $T_j$ satisfying $(H+i\omega)f=0$ and $(H+i\omega')w=0$ on its strict interior, meaning the sites with all nearest neighbours in $T_j$. The real offsets may be chosen independently, with $|\omega|,|\omega'|\le t_j$. We claim
$$
     |\mathcal C(w,f)|:=|\langle w,[K,\psi]f\rangle|
             \le 8t_j\|\chi_{T_j}w\|\|\chi_{T_j}f\|.                \tag{8}
$$
In this formula $\mathcal C$ denotes the sesquilinear pairing before taking absolute values. All entries of the commutator are supported on endpoints in $T_0$. Vectors may be extended by zero when a full-plane expression is needed. The inner product is linear on the right.

⟨2⟩1. At $j=0$ the hopping and Lipschitz bound give row and column sums of absolute values at most $4/r=4t_0$. For the step from $j-1$ to $j$ normalise both norms on the right of (8) to one, with zero norms trivial. Write $F=\chi_{T_j}f$ extended by zero. Choose $\sigma=t_j$ for $\omega\ge0$ and $-t_j$ otherwise. Put
$$
        f_0=i(\sigma-\omega)(H+i\sigma)^{-1}F,\qquad
        f_1=F-f_0 .
$$
By the spectral theorem $\|f_0\|\le1$, $\|Hf_0\|\le t_j$ and $\|f_1\|\le2$. On the strict interior of $T_j$ one has $(H+i\sigma)f_1=0$ exactly by the equation of $f$. Construct $w_0,w_1$ from $w$ in the same manner with the sign chosen from $\omega'$.

⟨2⟩2. The cores of the good squares described at the end of step 3 cover $T_{j-1}$. On each, (5) applies to $f_1$ since the entire larger square is inside the strict interior of $T_j$. The larger squares have multiplicity at most $9^2$ on the grid. Squaring, summing and taking square roots gives
$$
          \|\chi_{T_{j-1}} f_1\|,\ \|\chi_{T_{j-1}} w_1\|
                         \le 18a .
$$
This step uses homogeneity of the remainders at the signed heights, without an estimate of the real inverse.

⟨2⟩3. The global vectors $w_0,f_0$ lie in the domain of $H$, which is preserved by $\psi$. Hence
$$
      |\mathcal C(w_0,f_0)|=
       |\langle H w_0,\psi f_0\rangle-\langle w_0,\psi H f_0\rangle|
                        \le2t_j .
$$
On the common support of the pairing we have the exact identity
$$
 \mathcal C(w,f)
  =\mathcal C(w_0,f_0)+\mathcal C(w_1,f)
                  +\mathcal C(w,f_1)-\mathcal C(w_1,f_1).
$$
For each of the last three terms **both** arguments are homogeneous on the strict interior of $T_{j-1}$, at offsets bounded by $t_j\le t_{j-1}$. This would not be true of $f_0$ or $w_0$ separately. Apply the induction hypothesis to these three pairings. Their combined cost is at most
$$
               8t_{j-1}\big(36a+(18a)^2\big)<t_j ,
$$
since $t_{j-1}/t_j=2^{96}$ and $a=2^{-128}$. Together these estimates prove (8). This is the reason to retain a single cutoff for all heights.

### 4. Probability induction and a real square

⟨1⟩5. **Failure probabilities.** At every level $1\le h\le J$ and every centre the bad probability is at most $2^{-200}$. At $1\le h\le J+1$ the failure probability of $\mathcal D_h(o)$ is at most $2^{-316}$.

⟨2⟩1. At $h=1$ the geometric test is automatic. Otherwise, assuming the preceding level's probability bound, the number of child centres is at most $(12B+1)^2<2^{42}$. A witnessing pair for geometric failure has disjoint site supports by step 2.1, so a union bound gives
$$
                  \Pr(\mathcal D_h(o)^c)\le2^{84}2^{-400}=2^{-316}.
$$
No estimate on the correlation of the full-plane inverse events is required.

⟨2⟩2. For $h\le J$ intersect $\mathcal D_h(o)$ with the event (4) at $j=h$. Put $L=L_h$ and take $f$ as in (5), centred at zero, with offset $\sigma=\pm t_h$. For a unit $v$ supported on $B_L$ let $w=(H-i\sigma)^{-1}v$. The cutoff $\psi$ of step 3 is one on the support of $v$ and vanishes outside $B_{3L}$, so for $f$ extended by zero
$$
       |\langle v,f\rangle|
       =|\langle w,(H+i\sigma)\psi f\rangle|
       =|\mathcal C(w,f)|.
$$
Here $\psi(H+i\sigma)f=0$ because the homogeneous equation holds at every site in the support of $\psi$. Both homogeneous equations hold on the strict interior of $T_{h-1}$ since it is off the source. By (6), the separation between $T_{h-1}$ and $B_L$ exceeds $L/2$. Apply (4), which is simultaneous for the possibly field-dependent tube, and (8) to get
$$
   |\langle v,f\rangle|
       \le 8t_{h-1}\frac{2^{-300}}{t_h}\|\chi_{B_{4L}} f\|
       \le a\|\chi_{B_{4L}} f\| .
$$
Take the supremum in $v$. Both signs were included, so (5) follows. The total failure probability is at most $2^{-316}+2^{-256}<2^{-200}$. Translation gives the same estimate at each centre. This proves the probability induction, including the final geometric test by step 5.1.

⟨1⟩6. **Real energy.** At $N=L_{J+1}$ demand $\mathcal D_{J+1}(o)$ and the open inverse bound
$$
             \|(K^{B_{4N}}-E)^{-1}\|\le 2^{42}N^2 .
$$
The second event fails with probability at most $324\cdot2^{-42}$ by finite spectral averaging. Indeed conditioning all but one diagonal variable bounds the mean site density by $5/\sqrt{2\pi}<2$ via its scalar Schur inverse, as in [the second-moment proof, step 4](second-moment.md#proof-of-theorem-1). Sum over at most $81N^2$ sites on the interval of radius $2^{-42}N^{-2}$ and use the eigenvalue count.

⟨2⟩1. Take a unit real-energy homogeneous trial $f$ for $p_N(E)$ and a unit source $v$ in $B_N$. Use $w=(K^{B_{4N}}-E)^{-1}v$. The identity in step 5.2 is now on the open square, at zero offset. The cutoff and its commutator are supported strictly inside that square and (8) only uses values there. Therefore
$$
          |\langle v,f\rangle|
             \le 8t_J 2^{42}N^2\le 1/(1024N).
$$
Indeed $t_J N^3=B^3r^2 B^{-3J}\le B^3/r\le 2^{-80}$ by (1). Supremising gives the required core estimate. Hence $p_N(E)\le2^{-316}+324\cdot2^{-42}<10^{-8}$.

⟨1⟩7. **QED** by ⟨1⟩1–6. The square tests used as independent events are local. Condition (4) enters only through an unconditional bound on the failure probability of a local test.

## Proof of Corollary 2

⟨1⟩1. By contraposition of (2) there is a dyadic $s\in[R,R^5]$ with $s^2\mathcal B_s(E)>\nu$ for every $\ell\ge2^{62}$. This gives the first assertion. In fact put $\ell_k=2^{62}6^k$, $k\ge1$. Choose one such $s_k$ for $\ell=\ell_k$ in each of these disjoint ranges. Then $s_{k+1}\ge 2s_k$ and
$$
            \sum_{k\ge1}\frac{s_k^2\mathcal B_{s_k}(E)}{k}=\infty .
$$

⟨1⟩2. For a displacement $d=|x|_\infty$ with at least one $s_k<d$, let $j$ be the last such index. The weights $s_k^2/k$ increase by at least two at each step. Thus their sum up to $j$ is at most $2s_j^2/j$. For the comparison with the denominator in (3), the function
$$
           x\longmapsto x^2/\big(1+\log_2(1+\log_2(1+x))\big)
$$
is increasing for $x\ge2$, by differentiation using $\log 2>1/2$ and $1+\log_2(1+x)\ge2$. At $x=s_j\le 2^{5\ell_j}$ its denominator is at most $80j$ by $\ell_j=2^{62}6^j$. Consequently the sum of weights is at most $160$ times the displayed function at $d$. For sites with no eligible index the sum is zero. Apply Tonelli to the divergent series of step 1. This proves the second assertion and its implication for the ordinary moment. **QED** by ⟨1⟩1–2.

## Proof of Corollary 3

⟨1⟩1. The tail of a finite ordinary moment bounds $s^2\mathcal B_s(E)$ and tends to zero, proving $1\Rightarrow2$. Then $2\Rightarrow3$ by taking $\ell$ large. Theorem 1 proves $3\Rightarrow4$, and HALL Theorem 6 with [REVIEW58 A3, me-moments](../../REVIEW58.md) gives $4\Rightarrow5$.

⟨1⟩2. For $5\Rightarrow1$ take a smooth function $u$ equal to one below $E-\epsilon$ and zero above $E+\epsilon$ with $0\le u\le1$ and smooth compactly supported derivative, choosing $\epsilon>0$ so the closed transition interval belongs to the regular neighbourhood. The difference $P-u(K)$ is a bounded multiplier supported there, so its expected squared entries are bounded by the exponential variation bound. The factor $u(K)$ has a finite second moment uniformly in the field, as follows.

⟨2⟩1. For a coordinate $i$ and $b\ge1$ let $M_b$ be multiplication by the coordinate clipped to $[-b,b]$. The commutator $[K,M_b]$ has norm at most four by nearest-neighbour hopping and the common domain is preserved. On that domain use Fourier inversion for $u'$ and integrate, as in [the logarithm argument, step 6](cut-log.md#proof). Differentiating the conjugated coordinate and integrating gives
$$
 \|[u(K),M_b]\|\le\frac{4}{2\pi}\|\widehat {u'}\|_1<\infty .
$$
The integrability follows by two integrations by parts. Applying the commutator to $\delta_o$ gives a bound on the squared column weighted by the squared clipped coordinate. Let $b\to\infty$ by monotone convergence and sum the two coordinates. Since $|x|_\infty^2\le |x|_2^2$, combining the two multiplier estimates gives item 1.

⟨1⟩3. Finiteness of the weakened moment gives item 4 by Corollary 2. Item 1 implies that finiteness by domination. **QED** by ⟨1⟩1–3. The reverse implication from one cut to an interval uses the draft HALL step only after the finite test has passed.
