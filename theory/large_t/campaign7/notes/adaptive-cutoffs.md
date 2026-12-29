# A seven-halves obstruction from a single cut

29 December 2026. Working proof, unrefereed. This strengthens the range-of-radii result in [Two homogeneous solutions](two-solutions.md), referred to as **T**. The proof uses the deterministic arguments and finite-dimensional integrations in T with the modifications specified below. All the notation for the fixed plane, the Fermi column tail $\mathcal B_r(E)$ and the probability $p_n(E)$ is as in T.

## Result

**Theorem (derived here, unrefereed).** Fix $|E|\le4$. Let $j\ge16$ be an integer. If
$$
 \mathcal B_{2^s}(E)\le 2^{-450}2^{-7s/2}s^{-24}
                  \qquad(2j\le s\le5j,\ s\text{ integral}),          \tag{A}
$$
then, with $\ell=4j$ and $N=2^{46}\ell^5 2^{5j}$, one has $p_N(E)<10^{-8}$.
In particular, failure of the pass at every size implies
$$
 \mathbb E\sum_{|x|_\infty\ge2}|x|_\infty^{7/2}
       \lceil\log_2 |x|_\infty\rceil^{24}
       |\mathbf1_{(-\infty,E]}(K)_{xo}|^2=\infty.                  \tag{B}
$$
Thus a tail $O(r^{-7/2-\eta})$ for **any** $\eta>0$ would suffice for a pass at the cut. The result requires no energy average and uses neither a prior spectral type nor a count of transitions.

**Mechanism.** A bound on the sum of all long entries in a large square can be expensive. We group entries by length and by pairs of tiles. If one pair costs too much in operator norm, we require our cutoffs to have the same value throughout both tiles. The price is their diameter. A sum of diameters controls how far a cutoff can spread, even if the pairs are all aligned. The construction also has to keep the gradient away from groups of local resonances.

## Proof

⟨1⟩1. **Scales and two different errors.** Assume (A) and set
$$
 b=2^j,\quad k=b^2,\quad m=b^4,\quad R=b^5,\quad
 \delta=2^{-40}\ell^{-4}b^{-8},\quad
 L=2^{30}\ell^2 R,\quad h=2^{12}\ell^2 L,\quad N=16\ell h ,
$$
$$
 \Delta=2^{16}\ell\delta,\qquad
 \varepsilon=2^{-60}N^{-1/2}\ell^{-3},\qquad
 \zeta=2^{-102}\ell^{-6} b^{-7/2},\qquad
 \alpha_*=\zeta/(\delta L).
$$
The error for a boundary layer will be $\varepsilon$. Only the smaller error $\zeta$ is used in the estimate for a shifted sign projection. Here $k$ is smaller than the range in T. We replace T (2)–(5) and the use of $\alpha$ in T (7).

⟨2⟩1. Use $D,Q,D_\sigma,P_\sigma,A_\sigma,R_\sigma,C$ as in T ⟨1⟩2, including its domain and measurability arguments. In particular $C=P_+-P_-$ and $1-C=R_++R_-$. We have
$$
 \begin{gathered}
 N\le 2^{3\ell},\quad 45N\delta\le1,\quad
 \log_2(2\ell/\delta)\le4\ell,\quad
 2^{-3\ell}\le\varepsilon,\quad 4\zeta\le\varepsilon,\\
 \delta L^2=2^{20}k,\quad \delta L\le1,\quad
 \alpha_*=2^{-92}\ell^{-4} b^{-1/2}\le2^{-73}.
 \end{gathered}                                                     \tag{C}
$$
Indeed $\ell\ge64$, $\log_2 N=46+5\log_2\ell+5\ell/4$, $45N\delta=45\cdot 2^6\ell b^{-3}$, $\log_2(2\ell/\delta)=41+5\log_2\ell+2\ell$ and $\varepsilon=2^{-83}\ell^{-11/2}b^{-5/2}$. These comparisons hold at $64$ and improve thereafter by logarithmic differentiation. Also $R/L=2^{-30}\ell^{-2}$ and $m\le R$.

⟨1⟩2. **Cost of the sets on which cutoffs must be constant.** At each dyadic scale $r=2^s$, $2j\le s<5j$, tile the plane by $r$-site squares per side with origins in $r\mathbb Z^2$. For a projection $P'$ and each ordered pair of tiles, restrict its matrix to that pair and retain only entries with $r<|x-y|_\infty\le2r$ and at least one endpoint in $B_{4N}$. Denote the resulting Hilbert–Schmidt norm by $a'$. There are at most $25$ relevant tile partners for each row or column tile at this scale. Indeed the origins have sup distance at most $2r$.

⟨2⟩1. Select the pair if
$$
 a'>k/(128\ell r)\quad\text{or}\quad
 (r\ge m\ \text{and}\ a'>\varepsilon/(128\ell)).
$$
For every selected pair take the union of the two tiles. At $r\ge m$ include all sites at sup distance at most $8\ell m$ from this union as well. Call each resulting set a selected set. It has diameter at most $20\ell r$. Write $J(P')$ for the sum of these diameters with multiplicity over scales and pairs. Only finitely many of the pairs can contribute.

⟨2⟩2. For the unshifted $P$ of T, the expected sum of $(a')^2$ at scale $r$ is at most $162N^2\mathcal B_r$ by self-adjointness, magnetic covariance and the two choices of endpoint. We use [REVIEW58 A1, me-spectral](../../REVIEW58.md) with the [pending audit](../../../../consolidation/audit/PENDING5.md). Each selected pair costs at most $20\ell r$ times $(128\ell)^2((r/k)^2+\mathbf1_{r\ge m}\varepsilon^{-2})(a')^2$, even when the selection tests overlap. Hence
$$
 \begin{aligned}
 \mathbb E J(P)
 &\le2^{26}\ell^3N^2\,2^{-450}(2/\ell)^{24}
           (4k^{-5/2}+2\varepsilon^{-2}m^{-5/2})\\
 &\le 2^{-140}R .
 \end{aligned}                                                      \tag{D}
$$
For the first line use $20\cdot128^2\cdot162<2^{26}$, $s\ge\ell/2$ and the dyadic sums of $r^{-1/2}/k^2$ and $r^{-5/2}$ beginning at $k$ and $m$, respectively. For the second, the parenthesis is at most $2^{168}\ell^{11}b^{-5}$ and $N^2=2^{92}\ell^{10}b^{10}$.

⟨2⟩3. For each sign impose $J(P_\sigma)\le R/2$ and
$$
 \sum_{x\in B_{4N}}\sum_{|y-x|_\infty>m}|(P_\sigma)_{yx}|^2
 \le 2^{-80},\qquad
 \sum_{x\in B_{4N}}\sum_{|y-x|_\infty>R}|(P_\sigma)_{yx}|^2
 \le\zeta^2.                                                       \tag{E}
$$
Also impose $\max_{B_{4N}}|q_x|\le\ell$. Denote the full event by $\mathcal G_*$. Its failure costs less than $2^{-44}$. Indeed for the unshifted field the diameter condition costs at most $2^{-139}$. Each sum has expectation at most $81N^2\,2^{-450}(2/\ell)^{24}$ times $m^{-7/2}$ or $R^{-7/2}$ respectively. Markov gives costs at most $2^{-247}$ and $2^{-123}$, by $m^{-7/2}=b^{-14}$, $R^{-7/2}=b^{-35/2}$ and $\zeta^2=2^{-204}\ell^{-12}b^{-7}$. Apply Cauchy–Schwarz to the union for each shifted law as in T ⟨1⟩2, using (C). The maximum costs at most $162N^2 e^{-25\ell^2/2}<2^{-60}$. On $\mathcal G_*$ the combined diameter sum over the two signs is at most $R$.

⟨1⟩3. **Commutators and rows.** On $\mathcal G_*$ use cutoffs $0\le\theta\le1$ constant on all selected sets and constant outside $B_{4N}$. If $\theta$ has Lipschitz constant $1/L$, then
$$
 \|[\theta,R_\sigma]v\|
 \le32(k/L)\|\chi_{\mathcal V}v\|+2\zeta\|v\|,                    \tag{F}
$$
where $\mathcal V$ contains every site within $2R$ of $\operatorname{supp}\theta$. Also let $V$ be any subset of $B_{4N}$ disjoint from both tiles of every selected pair at scales $r\ge m$, for either sign. Between rows in $V$ and input sites **outside the nine neighbouring $m$-tiles of the row tile** (including the row tile among the nine), the resulting matrix of $C$ has norm at most $2\varepsilon$.

⟨2⟩1. For (F) take the nine neighbouring $k$-tile blocks exactly as in T (5), costing at most $27k/L$ on inputs in $\mathcal V$. All remaining entries have distance $>k$. At distances through $R$ split these remaining entries by the dyadic scales of ⟨1⟩2. Selected blocks cost zero in the commutator. For unselected blocks the Hilbert–Schmidt bound on that scale, also after discarding any entries already counted, is at most $(2r/L) k/(128\ell r)$. These blocks use at most $25$ neighbours on either side. Summing operator norms over the at most $\ell$ scales costs at most $(50/128) k/L$ on $\mathcal V$. This uses the row and column Cauchy–Schwarz argument of T (5). The distance $>R$ part costs at most $2\zeta$ by (E) and self-adjointness. This proves (F).

⟨2⟩2. For the assertion about $V$, all contributing distances exceed $m$. Through distance $R$, no selected block has contributing rows. Each sign therefore costs at most $25\ell\varepsilon/(128\ell)$, using the second selection threshold. The two tails together cost at most $2\zeta$ since the rows lie in $B_{4N}$. This proves the claimed $2\varepsilon$ bound.

⟨1⟩4. **Propagation through the modified cutoffs.** For $X\subset B_{2N}$ and $F$ supported in $B_{4N}$ with $DF=0$ within distance $10\ell L$ of $X$, one has
$$
 \|\chi_X R_\sigma F\|\le2^{-8\ell}\|R_\sigma F\|+
            64\alpha_*(\|R_\sigma F\|+L\|DF\|).                   \tag{G}
$$
In this step allow free jumps within each selected set, paying the sup distance for ordinary steps. The infimum of path costs from a nonempty finite set $A$ is denoted by $d_A^0$. Shortcuts remove repeated jumps within any single set, even if distinct sets overlap. Thus $\operatorname{dist}_\infty(x,A)\le d_A^0(x)+R$. This function is one-Lipschitz and constant on every selected set.

⟨2⟩1. In T ⟨1⟩3 use $X_s$ as defined there and $\theta=(1-d_{X_s}^0/L)_+$. The cutoff equals one on $X_s$ and has support in $X_{s+L+R}$. Since $3R<L$, all inputs of the first term of (F) are in $X_{s+2L}$. For $s=0,2L,\ldots,2L(4\ell-1)$ the output support is also inside $B_{4N}$ and more than $R$ from $\operatorname{supp}DF$. Hence $\|\theta R_\sigma DF\|\le\zeta\|DF\|$ by (E).

⟨2⟩2. The positivity calculation in T ⟨1⟩3 now uses (F) in place of (5). Its two bounds on the hopping commutators use only the Lipschitz constant and the inclusion of active endpoints in $X_{s+2L}$, which still holds. In the notation $G=\|R_\sigma F\|$, $V_s=\|\chi_{X_s}R_\sigma F\|$, $v=V_{s+2L}$, it gives
$$
 V_s^2\le
 \left(\frac{130k}{\delta L^2}+\frac{2048k^2}{L^2}\right)v^2
 +\alpha_*(L\|DF\|+8G)v+8\zeta^2G^2.
$$
The coefficient is below $1/256$ by (C) and $k\delta\le1$. The square-root bound and $4\ell$ iterations in T give (G), since $\zeta\le\alpha_*$.

⟨1⟩5. **The joint resonance estimate still holds.** Keep $S=B_{3N}$, the $m$-tiles $T_z$ meeting $B_{5N/2}$ and the badness criterion $\|\chi_{T_z}C\|>1/512$ of T. For every fixed list of $a$ origins at mutual distances $>8m$,
$$
 \Pr\{\mathcal G_* \ \text{and all listed origins are bad}\}
 \le(2^{-14}\ell^{-3})^a .                                         \tag{H}
$$

⟨2⟩1. T (6) still holds on $\mathcal G_*$ since its proof uses only the diagonal maximum, $|E|\le4$, the shift and the logarithmic comparison in (C). In T ⟨1⟩5 choose the same unit $u_i$ supported in the respective bad tiles, and truncate $Cu_i$ to $z_i+B_{2m}$. For the combinations $u,v$ there the first sum of (E) gives
$$
 \|Cu-v\|\le2^{-39}\|u\|,\qquad
 \|v\|\ge(1/512-2^{-39})\|u\|.
$$
In the next step the cutoff $\xi$ changes only at radii from $11N/4$ through $3N$. Every active input has distance $>R$ from $\operatorname{supp}u$, since $N/4-m>R$. Hence $\|[D,\xi]Cu\|\le32\zeta\|u\|/N$ by the **second** sum in (E) and the $4/N$ Lipschitz bound. With $w=\xi Cu$ as in T, this gives
$$
 \|(K^S-E)w\|\le(32\ell\delta+32\zeta/N)\|u\|\le33\ell\delta\|u\|
$$
by (C). For the spectral projection $\Pi$ in T (8),
$\|(1-\Pi)v\|\le(2^{-39}+33/2^{16})\|u\|\le\|v\|/2$.

⟨2⟩2. The remaining steps of T ⟨1⟩4–5 use the determinant of the compression of $\Pi$ on the resulting orthonormal vectors, its bound by the trace over coordinate wedges, and the unconditional diagonal integration in T (8). None conditions on $\mathcal G_*$. They give $(800m^2\Delta)^a$, implying (H). The scalar inverse bound T (9) holds with the same failure cost $2^{-32}$. Thus T ⟨1⟩6, steps ⟨2⟩1–2, apply verbatim with (H). Outside an additional event of probability below $2^{-60}$ on $\mathcal G_*$, the component unions of enlarged bad tiles have diameter at most $112\ell^2m$ and mutual separations exceeding $8\ell m$. We use these events together for the rest of the proof.

⟨1⟩6. **Combine both families of free jumps.** In T ⟨1⟩6, step ⟨2⟩3, allow free jumps within any component union and also within every selected set of ⟨1⟩2 for either sign. Denote the resulting distance from $A$ by $d_A$. Then
$$
 \operatorname{dist}_\infty(x,A)
 \le (1+14\ell)(d_A(x)+R)+112\ell^2m .                              \tag{I}
$$
In fact, shortcut repeated visits to each selected set. Changing its jumps to ordinary steps would increase the path cost by at most $R$ in total. Apply the distance bound T (11) for paths using only the component unions to the resulting path and take the infimum. This works even if a selected set connects several component unions.

⟨2⟩1. The function $(1-d_A/a)_+$ is $1/a$-Lipschitz and constant on all sets in both families. Both endpoints of any edge of change are at least $8\ell m$ from every bad origin and from each of the two tiles of every selected pair at scale $r\ge m$. Otherwise the full edge would lie in one of the enlarged sets. Consequently the $m$-tiles within $4\ell$ neighbour steps of any such endpoint are good and meet neither tile of any such pair, by $(4\ell+1)m<8\ell m$.

⟨2⟩2. The cutoffs $\psi,\theta_i$ of T ⟨1⟩7 now use $d_A$. All support and margin comparisons there hold because
$$
 \begin{aligned}
 (1+14\ell)\big(h/(256\ell)+R\big)+112\ell^2m+1&\le h/8,\\
 (1+14\ell)(L+R)+112\ell^2m+1&\le16\ell L .
 \end{aligned}
$$
For instance use $m\le R=2^{-30}\ell^{-2} L$ and $h=2^{12}\ell^2L$. In particular the supports of $\theta_i$ are in $B_{2N}$ and the cutoffs meet the hypotheses of (F).

⟨1⟩7. **Both solutions are small on the same boundary layer.** Use the annuli, $F_i=\theta_i f$, $b_i=DF_i$, changing edges and $t_i=\sum_\sigma\|\chi_{X_i}R_\sigma F_i\|$ of T ⟨1⟩7. Here $f$ has norm at most one and is homogeneous in the indicated open annulus. By ⟨1⟩6 the expanded endpoint sets in T (13) lie in good tiles and meet the row hypothesis on $V$ of ⟨1⟩3. Thus the near part has norm bound $3/512$ times the enlarged input norm exactly as in T. The remaining rows cost at most $2\varepsilon$ by ⟨1⟩3, step ⟨2⟩2. This gives both estimates of T (13), including
$$
 \|\chi_W f\|\le4\varepsilon+2t_0,\qquad
 L\|b_i\|\le16\varepsilon+8t_{i+1}\qquad(0\le i<4\ell).
$$

⟨2⟩1. By (F) and $F_i=\theta_i F_{i+1}$, the total of the two full projected norms at step $i$ is at most $t_{i+1}+64k/L+4\zeta$. By (G), whose source separation follows from the unchanged support margins,
$$
 t_i\le 2^{1-8\ell}
   +64\alpha_*(17t_{i+1}+64k/L+36\varepsilon)
 \le t_{i+1}/4+\varepsilon .
$$
Here $\alpha_* k/L=2^{-20}\zeta$ and (C) holds. Starting with $t_{4\ell}\le2$ gives $t_0\le2\varepsilon$ and hence $\|\chi_W f\|\le8\varepsilon$.

⟨2⟩2. This is precisely T (12), uniformly over the same trial vectors and inverse columns. The pairing in T ⟨1⟩8 costs $2^{60}\ell^2 N\varepsilon^2\le1/4$ at each layer since the Lipschitz constant of $\psi$ is unchanged. The $16\ell$ iterations and the union bound of T ⟨1⟩9 give $p_N(E)<2^{-44}+2^{-32}+2^{-60}<10^{-8}$.

⟨1⟩8. **QED** by ⟨1⟩1–7. If the moment in (B) were finite, its expected tails would tend to zero. At $2^s$ they dominate $2^{7s/2}s^{24}\mathcal B_{2^s}$. This would imply (A) for all large $j$. The same implication follows from a strictly larger upper power, because the resulting exponential in $s$ dominates $s^{24}$.

## Status

The [scalar comparisons](../checks/adaptive_cutoffs.py) are exact. The proof depends on the specified arguments in T, all unrefereed. Under [HALL Theorems 6–7](../proofs/HALL.md), (B) holds at each exceptional energy in $[-4,4]$. The logarithmic weight matters. Divergence in (B) alone would not prove divergence of the unweighted $7/2$ moment. We have no estimate at zero meeting (A).
