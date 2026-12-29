# A current test at a single energy and a diffusive obstruction to continuous mass

29 December 2026. Working proof, unrefereed. This uses the local geometry and current identity of [the nested cutoffs argument](nested-cut.md). It does **not** use its analytic estimate of the Fermi column. The implications for the whole plateau also use [the first passing size](windows.md#a-length-estimate-with-no-loss-in-the-power). Background is [REVIEW58 A1, me-spectral](../../REVIEW58.md) and site averaging. See the [audit notice](../../../../consolidation/audit/PENDING5.md). All times are in hopping units.

## Statements

Take $K=-A_\phi+\operatorname{diag}q$ on the infinite plane with $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$ and $B_d=\{x:|x|_\infty\le d\}$. Write $X_i$ for the two coordinates, $V_i=\mathrm i[K,X_i]$, and $\mathcal T(F)=\mathbb E F_{oo}$ for covariant operators. For real $E$ and $\eta>0$ put
$$
 \begin{aligned}
 G_\eta(E)&=(K-E+i\eta)^{-1},&
 Q_\eta(E)&=\eta\big((K-E)^2+\eta^2\big)^{-1},\\
 \mathcal C(E,\eta)&=\sum_{i=1}^2\mathcal T(V_i Q_\eta V_i Q_\eta)
             =\eta^2\sum_x |x|_2^2\mathbb E|G_\eta(E)_{xo}|^2 .
 \end{aligned}                                                      \tag{1}
$$
This defines a longitudinal current correlation with Lorentzian broadening. The equality will be proved below. No limit in the broadening is assumed. The finite-square probability $p_n(E)$ refers to the same core test as in [the nested cutoffs argument](nested-cut.md#statements).

**Theorem 1 (derived here).** Put $B=2^{16}$. Fix any integer $p\ge6$ and define
$$
  c_p=2^{-480-64p},\qquad
  J(u)=\left\lceil\frac{2u+8}{p-3}\right\rceil,\qquad
  N_u=B^{u+J(u)+1}\quad(u\ge8,\ u\ \text{integral}).
$$
For each such $u$ let $\mathcal F_u=\{E:p_{N_u}(E)\ge10^{-8}\}$. At any fixed real $E$, for integer $k\ge8$,
$$
 c_p\sum_{u=k}^{2k-1}\mathbf1_{\mathcal F_u}(E)
        \le \sum_{v=k}^{(2+2p)k}\mathcal C(E,B^{-v}).               \tag{2}
$$
Consequently at **each** persistent failure, meaning $p_n(E)\ge10^{-8}$ for every $n\ge10^6$, the right side is at least $kc_p$ for every $k$. In particular
$$
 \limsup_{\eta\downarrow0}\mathcal C(E,\eta)\ge c_p/(2+2p),\qquad
 \liminf_{z\to\infty}\frac1{\log z}
      \int_{1/z}^1\mathcal C(E,\eta)\,\frac{d\eta}{\eta}
     \ge \frac{c_p\log2}{4(2+2p)\log B}.                           \tag{3}
$$
On the other hand local exponential decay of expected spectral total variation implies $\mathcal C(E,\eta)=O(\eta^{1/2})$. With [HALL Theorem 6](../proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates), vanishing of (1) as $\eta\downarrow0$ is therefore equivalent to exponential dynamical localisation nearby. The positive lower bounds at a persistent failure require no HALL implication. In particular [the three smaller windows](windows.md#location-and-weight) supply three such points within their own draft dependencies. This argument gives neither a positive pointwise lower limit nor convergence of the current at those points.

**Theorem 2 (derived here).** Define
$$
 \begin{gathered}
   U_s=e^{-isK},\quad
   M_2(s)=\sum_x|x|_2^2\mathbb E |(U_s)_{xo}|^2,\quad
   A(T)=\frac{2}{T^2}\int_0^\infty e^{-2s/T}M_2(s)\,ds,\\
   P(E)=\mathbf1_{(-\infty,E]}(K),\qquad
   I(d)=\int_{\mathbb R}\mathbb E\|\chi_{B_d^c}P(E)\delta_o\|^2\,dE .
 \end{gathered}
$$
Use the three intervals $\mathcal J^\sharp$ of [the windows note](windows.md), the first size $T_*(E)=\inf\{n\ge10^6:p_n(E)<10^{-7}\}$, and their surviving length $L_*(t)=|\{E\in\mathcal J^\sharp:T_*(E)>t\}|$. Then for all integers $k\ge8$,
$$
 \begin{split}
 c_p k L_*(B^{4k})
  &\le \pi\sum_{v=k}^{(2+2p)k} A(B^v),\\
 c_p k L_*(B^{4k})
  &\le 2^{12}\sum_{a=k}^{4k} B^{2a}\, I(B^a/2).
 \end{split}                                                       \tag{4}
$$
Both estimates hold with $kL_*(B^{4k})$ on the left replaced by the larger $\sum_{u=k}^{2k-1}|\mathcal F_u|$. Either right side divided by $k$ having zero lower limit suffices for full mass. In particular **any one** of
$$
       \frac1T\int_0^T M_2(s)\,ds=o(T),\qquad
       A(T)=o(1),\qquad I(d)=o(d^{-2})                              \tag{5}
$$
implies $D(R)\to0$, almost sure pure point spectrum and trace-norm convergence of the averaged channel on every fixed trace-class input, using [the windows note, Proposition 2](windows.md#a-length-estimate-with-no-loss-in-the-power). Here $D(R)$ includes all continuous mass. No upper estimate in (5) is proved here.

**Power version.** If $\delta>0$ and any one of
$$
     \frac1T\int_0^T M_2(s)\,ds=O(T^{1-\delta}),\qquad
     A(T)=O(T^{-\delta}),\qquad I(d)=O(d^{-2-\delta})               \tag{6}
$$
holds, then
$$
             D(R)=O(R^{-\beta}),\qquad
                    \beta=\delta\frac{p-3}{p-1}.                   \tag{7}
$$
Thus any $\beta<\delta$ with $\beta>0$ can be obtained by a fixed choice of $p$. Already $p=6,\delta=1/6$ gives $\beta=1/10$ with no logarithmic loss. The first estimate in (6) at that value asks for a time-averaged second moment of order at most $T^{5/6}$.

**Converse obstruction.** Write $d_{\rm c}$ for the expected continuous mass seen from the origin. If $d_{\rm c}>0$, for each $k\ge8$ there is $T=B^v$, $k\le v\le(2+2p)k$, such that
$$
  A(T)\ge \frac{c_p d_{\rm c}}{\pi W(2+2p)}=:a_*,\qquad
                         W=5/\sqrt{2\pi}.                          \tag{8}
$$
At that $T$, for every $0<\alpha\le1$, $b=4\lceil2/\alpha\rceil$, **every** interval $J'$ of length $H\ge T$ satisfies
$$
 \big|\{s\in J':M_2(s)\le a_* T/(4b^2)\}\big|<\alpha H .           \tag{9}
$$
In particular a continuous component would force at least linear size of the second moment along a sequence of time scales, even in this time-quantile sense. The positions of the scales are not fixed in advance. The claim is about the disorder mean and does not give a samplewise diffusion law.

## Proof of Theorem 1

### 1. Operator identities

⟨1⟩1. **The two expressions in (1).** On finite vectors $V_i$ has only the two bonds in direction $i$ and extends to a bounded self-adjoint operator of norm at most two. All factors in the trace are covariant. The functional $\mathcal T$ is cyclic on products of bounded covariant operators of uniformly bounded norm. For two factors expand the diagonal entry into a sum, using row and column Cauchy–Schwarz for absolute integrability. Translate the summand at displacement $x$ by $-x$. The magnetic phases cancel, giving the reversed product at displacement $-x$. Grouping factors gives cyclicity for longer products.

⟨2⟩1. Clip $X_i$ at $\pm b$ and denote the bounded multiplier by $X_i^{(b)}$. It preserves the domain of $K$. With $G=G_\eta(E)$,
$$
          [X_i^{(b)},G]=G[K,X_i^{(b)}]G .
$$
The middle factor has norm at most two and converges strongly to $-iV_i$ by testing finite vectors and using the uniform bound. Take the root column and let $b\to\infty$. Hence the squared norm of that column with weight $x_i^2$ is the squared norm of $G V_i G\delta_o$. Taking expectations and cycling in
$\eta^2\mathcal T(G^* V_i G^*G V_i G)$ gives (1) since $G$ is normal and $\eta G^*G=Q_\eta$.

⟨2⟩2. The trace of $V_i Q V_i Q'$ is nonnegative for bounded positive covariant $Q,Q'$ by cycling the positive square roots. The trace is thus monotone separately in $Q$ and $Q'$ at this fixed $V_i$. If $\eta\le\eta'\le2\eta$, scalar comparison gives $Q_{\eta'}\ge Q_\eta/2$. Consequently $\mathcal C(E,\eta')\ge\mathcal C(E,\eta)/4$ on that interval.

### 2. A forced resolvent block

⟨1⟩2. **The spatial restriction.** Let $\mathcal C_L(E,\eta)$ denote the last expression of (1) restricted to the shell
$$
                   \mathcal R_L=\{x:L/2<|x|_\infty<4L\}.
$$
For every $u\ge8$ and $E\in\mathcal F_u$ there is an integer $1\le j\le J(u)$ such that
$$
                  \mathcal C_{B^{u+j}}(E,B^{-u-pj})>c_p.           \tag{10}
$$
We give the parameter changes in the nested cutoffs proof explicitly. Its geometry is independent of the Fermi estimates.

⟨2⟩1. Put $r=B^u$, $L_j=B^jr$, $t_j=B^{-pj}/r$, $J=J(u)$ and $N=N_u=L_{J+1}$. Suppose that for each $1\le j\le J$, with failure probability at most $2^{-256}$, for both signs,
$$
 \|\chi_{\{3L_j/2<|x|_\infty<5L_j/2\}}
        (K-E\pm i t_j)^{-1}\chi_{B_{L_j}}\|
                \le \epsilon_p/t_j,\qquad \epsilon_p=2^{-32p-108}. \tag{11}
$$
No event common to the different $j$ is required. We claim $p_N(E)<10^{-8}$. In [the nested cutoffs proof, steps 2–3](nested-cut.md#proof-of-theorem-1) use the local contraction threshold $a=2^{-16p-32}$ with these heights, sums of grid probabilities and the same $B$. The same geometric construction works for the resulting good squares. In step 4, $t_0=1/r$ and $t_{j-1}/t_j=B^p$, so
$$
                   8B^p(36a+(18a)^2)<1 .
$$
Thus the bound $8t_j$ for the current holds as there. In step 5 the only needed inverse block is from $B_{L_j}$ to the actual tube. This is a restriction of (11) by (6) in that proof. Since $8B^p\epsilon_p\le a$, (5) follows there. In detail the geometric failure still costs at most $2^{84}2^{-400}$ for two bad children on disjoint site sets, so the resulting local failure probabilities remain at most $2^{-200}$. At the final size
$$
              t_J N^3=B^{3+2u-(p-3)J}\le B^{-5}=2^{-80}.
$$
The same real inverse estimate and current argument of step 6 there give the claim.

⟨2⟩2. Hence for $E\in\mathcal F_u$ at some $j$ the probability of a violation in (11) for at least one sign is greater than $2^{-256}$. Sum the squared Hilbert–Schmidt norms of the two indicated blocks multiplied by $t_j$, and take expectations. The result exceeds $2^{-256}\epsilon_p^2$. All displacements belong to $\mathcal R_{L_j}$. For a fixed input site, the expected sum over this full shell is the corresponding root sum by covariance. The two signs give equal sums by adjunction and reversal of displacements. With $L=L_j$ we obtain
$$
 2^{-256}\epsilon_p^2
       <2(2L+1)^2\frac4{L^2}\mathcal C_L(E,t_j)
       \le72\mathcal C_L(E,t_j).
$$
This proves (10) since $72<2^8$. Every application uses a fixed energy. No event about all energies of one sample is assumed.

⟨1⟩3. **Counting distinct pairs of scales.** For every $u$ in the given range, $J(u)\le u$ since $p\ge6$ and $u\ge8$. Put $a=u+j$, $v=u+pj$. The pairs $(a,v)$ are all distinct, since $v-a=(p-1)j$. Their bounds are $k\le a\le4k$, $k\le v\le(2+2p)k$. At a fixed $v$ all shells $\mathcal R_{B^a}$ are disjoint since $B>8$. Sum (10), or simply sum all candidate nonnegative terms for each $u$. This proves (2). In particular $kc_p$ is a lower bound for the right side at a persistent failure. This count retains the spatial shell when several starting sizes lead to the same inverse height.

⟨2⟩1. The number of indices $v$ is at most $(2+2p)k$, giving the first part of (3). For the second integrate over the disjoint intervals $[B^{-v},2 B^{-v}]$ using step 1.2. Take $k=\lfloor\log_B z/(2+2p)\rfloor$ so all intervals lie in $[1/z,1]$ for large $z$. The integral is at least $(\log2)k c_p/4$ and division gives (3).

⟨1⟩4. **Regular energies.** Choose a smooth function $0\le\psi\le1$ supported in a bounded regular interval and equal to one on a neighbourhood of $E$. The multiplier $\eta G_\eta(E)\psi(K)$ has modulus at most one. For each entry its expected squared modulus is at most $C e^{-w|x|_1}$ for the root column by the total variation bound. The sum of the same expected squares is at most $\pi W\eta$ by site averaging. Taking a geometric mean of the individual bounds $C e^{-w|x|_1}$ and $\pi W\eta$ and summing with weight $|x|_2^2$ costs $O(\sqrt\eta)$.

⟨2⟩1. The complementary multiplier $\eta g_\eta(K)$ uses $g_\eta(y)=(1-\psi(y))/(y-E+i\eta)$. Its first and third derivatives are integrable uniformly for $0<\eta\le1$ by the fixed gap around $E$ in their support and inverse powers at infinity. Thus $\|\widehat {g_\eta'}\|_1$ is uniformly bounded by splitting at one and integrating by parts twice. The clipped-coordinate commutator proof in [the nested cutoffs note, Corollary 3](nested-cut.md#proof-of-corollary-3) bounds the weighted squared column of the complementary multiplier by $O(\eta^2)$. Combine both parts by the triangle inequality. If (1) tends to zero, (3) rules out persistent failure, yielding a finite pass at some $n\ge10^6$. HALL Theorem 6 then gives regularity. **QED** by ⟨1⟩1–4.


## Proof of Theorem 2

### 1. Two ways to sum the forced blocks

⟨1⟩1. **Time integral.** Write $M_{2,L}$ for the second moment restricted to $\mathcal R_L$. By the spectral theorem
$$
          G_\eta(E)=-i\int_0^\infty e^{is(K-E)}e^{-\eta s}\,ds .
$$
For each site apply Plancherel in $E$ and sum by Tonelli. The shell is symmetric, so adjunction and covariance replace negative time by positive time after this sum in expectation. Thus
$$
 \int_{\mathbb R}\mathcal C_L(E,\eta)\,dE
              =2\pi\eta^2\int_0^\infty e^{-2\eta s}M_{2,L}(s)\,ds . \tag{12}
$$
This holds on the whole lattice as well, giving $\pi A(1/\eta)$. To see finiteness, the Duhamel formula for the clipped coordinates in the proof of Theorem 1 bounds the norm of their commutators with $U_s$ by $2|s|$ each. Monotone convergence on the root column gives $M_2(s)\le8s^2$. The set $\mathcal F_u$ is Borel by the compact-sphere argument for the finite test. Integrating (2) over the whole line now proves the first inequality of (4) with $\sum|\mathcal F_u|$ in place of $kL_*(B^{4k})$.

⟨1⟩2. **Fermi integral.** For $x\ne o$ the entry measure $\mu_{xo}$ has total mass zero and finite first absolute moment by spectral Cauchy–Schwarz and $\delta_o\in\operatorname{Dom}K$. Its cumulative function $P(E)_{xo}$ is integrable since one may subtract $\mathbf1_{0\le E}$ inside the integral defining that function, with cost at most $\int |y|\,d|\mu_{xo}|(y)$. It is bounded by one and tends to zero at both ends. Integrating by parts, its Fourier transform at $s\ne0$ equals $(U_s)_{xo}/(is)$ in the convention of [the fourth-moment proof](cut-fourth.md#proof-of-theorem-1). Plancherel, Tonelli and the same time reversal on the full shell give
$$
 \int_0^\infty M_{2,L}(s)\frac{ds}{s^2}
       =\pi\int_{\mathbb R}\sum_{x\in\mathcal R_L}
                     |x|_2^2\mathbb E|P(E)_{xo}|^2\,dE
       \le32\pi L^2 I(L/2).                                       \tag{13}
$$
The unweighted exterior version is finite since the probability outside a positive radius is at most $\min(1,8s^2)$ at time $s$. These arguments concern the full lower half-line projection at each cut.

⟨2⟩1. For fixed $s>0$ the numbers $z=s B^{-v}$, $v\in\mathbb Z$, form a geometric sequence. The sum of $z^2 e^{-2z}$ is at most three. For $z\le1$ sum the squares for a bound below two. For $z>1$ use $z^2 e^{-2z}\le3/(4z)$ from the exponential series, giving a sum below one. Consequently
$$
    \sum_{v\in\mathbb Z}\int_{\mathbb R}\mathcal C_L(E,B^{-v})\,dE
             \le 6\pi\int_0^\infty M_{2,L}(s)\frac{ds}{s^2}
             \le 2^{12} L^2 I(L/2).
$$
Use (12)–(13) and $192\pi^2<2^{12}$. Return to the pairs $(a,v)$ of Theorem 1, step 3. Group by $a$ this time. For each $a$ the corresponding $v$ are distinct, so the last bound sums their costs with $L=B^a$. This gives the second inequality in (4) with the larger left side. The two summations use different consequences of keeping both indices.

⟨1⟩3. **Surviving length and full mass.** For $k\le u<2k$, $N_u\le B^{4k}$ since $J(u)\le u$. Every energy in $\mathcal J^\sharp$ still waiting at $B^{4k}$ belongs to each of the $k$ sets $\mathcal F_u$, by $N_u\ge10^6$ and $10^{-7}>10^{-8}$. This proves (4). A subsequence with the stated zero lower limit forces $L_*(t)\to0$ by monotonicity. For the consequences use [the windows note, Proposition 2](windows.md#a-length-estimate-with-no-loss-in-the-power). In particular no passage from an atomic estimate alone to a claim on continuous mass is involved.

⟨2⟩1. The second or third hypothesis of (5) makes the corresponding average in (4) tend to zero. For the first put $F(x)=\int_0^x M_2(s)\,ds$. By Tonelli,
$$
                 A(T)=\frac4{T^3}\int_0^\infty e^{-2x/T}F(x)\,dx .
$$
If $F(x)=o(x^2)$, split at a sufficiently large fixed $x$ and use $\int_0^\infty e^{-2x/T} x^2\,dx=T^3/4$ on the large part. This gives $A(T)=o(1)$. Likewise $F(x)=O(x^{2-\delta})$ gives $A(T)=O(T^{-\delta})$ for $0<\delta\le2$ by scaling. Larger $\delta$ in this hypothesis would force $F=0$ by monotonicity, also sufficient. Conversely $A(T)\ge 2e^{-2}F(T)/T^2$ by restriction to $[0,T]$. This proves all implications of (5) and the equivalence of the two time estimates within each of (5) and (6).

### 2. Rates and time quantiles

⟨1⟩4. **Power estimate.** At a single $u$ integrate the candidates of (10) using (12), then enlarge the shell to all sites. Under the second hypothesis of (6), for all sufficiently large $u$ this gives
$$
 c_p|\mathcal F_u|
     \le\pi\sum_{j=1}^{J(u)} A(B^{u+pj})
     \le \frac{\pi C B^{-\delta u}}{B^{p\delta}-1}
$$
when $A(T)\le C T^{-\delta}$. Under the third hypothesis of (6), instead use step 2.1 of this proof at $L=B^{u+j}$ and sum in $j$. For $I(d)\le C d^{-2-\delta}$ this gives
$$
 c_p|\mathcal F_u|\le
             \frac{2^{14+\delta} C B^{-\delta u}}{B^\delta-1}.
$$
The first hypothesis reduces to the second by step 3.1. For all sufficiently large real $t$ choose $u$ with $N_u\le t<N_{u+1}$. Since $\{T_*>t\}$ in the three windows is contained in $\mathcal F_u$,
$$
 L_*(t)\le |\mathcal F_u|=O(B^{-\delta u})=O(t^{-\beta}).
$$
Indeed $N_{u+1}\le B^{(p-1)u/(p-3)+8}$ from the ceiling and $p\ge6$. Apply [the windows note (7)](windows.md#a-length-estimate-with-no-loss-in-the-power) with any $q>\beta$. This proves (7).

⟨1⟩5. **The continuous obstruction.** By [the windows note, Proposition 1](windows.md#location-and-weight), all continuous mass is carried by $T_*=\infty$ in those windows. The mean site density is bounded by $W$. Therefore $L_*(t)\ge d_{\rm c}/W$ at every $t$. There are at most $(2+2p)k$ terms in the first sum of (4), proving (8).

⟨2⟩1. The function $\sqrt{M_2(s)}$ is even and subadditive. Indeed the commutator with each coordinate is a bounded covariant operator by the Duhamel argument in step 1, obtained in the strong limit of clipped-coordinate commutators. To justify the limit, use strong convergence of $[K,X_i^{(b)}]$ on the integrand and the uniform bound there. The kernel of the limit multiplies each entry by the coordinate difference, so it is covariant. Its squared norm in the trace $\mathcal T(F^*F)$ is the corresponding weighted root sum. Apply the commutator product rule to $U_{s+s'}=U_sU_{s'}$ and the triangle inequality for the two coordinates together. Left and right multiplication by a covariant unitary preserve this norm by cyclicity, giving the assertion. Adjoint symmetry gives evenness. The function is measurable by the entry expression.

⟨2⟩2. Suppose the sublevel set in (9) has measure at least $\alpha H$. By the interval difference argument in [the quadratic-window proof, Corollary 2, step 1](quadratic-clock.md#time-quantiles-at-the-same-power-of-the-radius), every $s\in[0,H]$ is a sum of at most $b$ signed elements of that set. Subadditivity gives $M_2(s)\le a_*T/4$ there. For $s\ge0$ split into at most $1+s/H$ subintervals of length at most $H$ to get $M_2(s)\le(1+s/T)^2 a_*T/4$ since $H\ge T$. This contradicts (8), as
$$
              A(T)\le\frac{a_*}4
                \int_0^\infty 2e^{-2x}(1+x)^2\,dx
                       =\frac58 a_* .
$$
This proves (9).

⟨1⟩6. **QED** by ⟨1⟩1–5. The obstruction in (8)–(9) applies also with any positive lower bound for $L_*(t)$ substituted for $d_{\rm c}/W$. In particular a positive-length exceptional set would force the same conclusion even if its spectral type were unknown.
