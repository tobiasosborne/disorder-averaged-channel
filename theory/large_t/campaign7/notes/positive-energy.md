# A smaller sufficient Fermi exponent from the form of the absolute value

29 December 2026. Working proof, unrefereed. This continues [Adaptive cutoffs](adaptive-cutoffs.md), denoted by A, and [Two homogeneous solutions](two-solutions.md), denoted by T. The present proof uses their deterministic cutoff, projection and determinant arguments with all changes given below. It uses [REVIEW58 A1, me-spectral](../../REVIEW58.md) with the [pending audit](../../../../consolidation/audit/PENDING5.md). Interpretation via the exceptional set is conditional on [HALL Theorems 6–7](../proofs/HALL.md), also drafts.

## The statement

Take $K=-A_\phi+\operatorname{diag}q$ on the infinite plane with $\phi=2\pi/3$ and independent $q_x\sim N(0,1/25)$. Write $D=K-E$, $P=\mathbf1_{(-\infty,E]}(K)$, $B_j=\{x:|x|_\infty\le j\}$ and
$$
 \mathcal B_j(E)=\mathbb E\|\chi_{B_j^c}P\delta_o\|^2.
$$
Write $p_n(E)$ for the probability that a unit vector on $B_{4n}$ solves $Df=0$ on $B_{4n-1}$ with core norm on $B_n$ greater than $1/(1024n)$.

**Theorem (derived here, unrefereed).** Define
$$
 \alpha=\frac{9+\sqrt{17}}4,\qquad
 \mu=\frac1{\alpha-2}=\frac{\sqrt{17}-1}4,\qquad
 \kappa=2(1-\mu)=\frac1{\alpha-1}.
$$
Fix $|E|\le4$, an integer $\ell\ge128$ and set $R=2^\ell$, $m=2^{\lfloor\mu\ell\rfloor}$, $k=(R/m)^2$, $N=2^{46}\ell^5 R$. If
$$
        \mathcal B_{2^s}(E)\le 2^{-650} 2^{-\alpha s}s^{-32}
 \quad(\log_2 k\le s\le\ell,\quad s\text{ integral}),                \tag{1}
$$
then $p_N(E)<10^{-8}$. In particular an upper power strictly greater than $\alpha$ at the single cut suffices. Failure at all sizes forces
$$
 \mathbb E\sum_{|x|_\infty\ge2}|x|_\infty^\alpha
       \lceil\log_2|x|_\infty\rceil^{32}|P_{xo}|^2=\infty.           \tag{2}
$$

The main change is in the final pairing of T. On the layer of a real cutoff $a$, two solutions have norm of order $\varepsilon$. The direct estimate of the current uses $\varepsilon^2$ times a single gradient. Instead we estimate the positive form $\langle af,|D|af\rangle$ separately for each solution. Commuting the spectral sign through the cutoff gives two gradients. One of them costs up to a factor $m$ in the estimate below. This permits $\varepsilon$ of order $m^{-1/2}$ up to logarithms, in place of $N^{-1/2}$. The cutoff has to control the unshifted projection too.

## Proof

⟨1⟩1. **Scales.** Use
$$
 \begin{gathered}
 \delta=2^{-40}\ell^{-4}m^{-2},\quad
 L=2^{30}\ell^2 R,\quad h=2^{12}\ell^2 L,\quad
 N=16\ell h,\quad M=h/(256\ell)=2^{34}\ell^3 R,\\
 \Delta=2^{16}\ell\delta,\qquad
 \varepsilon=2^{-110}\ell^{-9}m^{-1/2},\quad
 \zeta=2^{-160}\ell^{-12}\sqrt m/R,\qquad
 \alpha_*=\zeta/(\delta L)=2^{-150}\ell^{-10}\sqrt m/k .
 \end{gathered}
$$
Here $h$ is a spatial length local to this note. Using $\mu\in(3/4,4/5)$ gives $R^{3/4}/2<m\le R^{4/5}$, $R^{2/5}\le k<4R^{1/2}$, $\sqrt m\le k\le m\le R$. The relations used in A (C) hold here as well,
$$
 \begin{gathered}
 N\le 2^{3\ell},\quad45N\delta\le1,\quad
 \log_2(2\ell/\delta)\le4\ell,\quad
 2^{-3\ell}\le\varepsilon,\quad4\zeta\le\varepsilon,\\
 \delta L^2=2^{20}k,\qquad\delta L\le1,\qquad
 \alpha_*\le2^{-73},\quad \zeta\le\alpha_*,\quad
 \alpha_* k/L=2^{-20}\zeta.
 \end{gathered}                                              \tag{3}
$$
Indeed $45N\delta<45\cdot 2^8\ell R^{-1/2}$, $\log_2(2\ell/\delta)\le41+5\log_2\ell+2\ell$ and $-\log_2\varepsilon\le110+9\log_2\ell+\ell/2$. These bounds and $\log_2 N=46+5\log_2\ell+\ell$ suffice at $128$ and improve thereafter by logarithmic differentiation. The remaining comparisons follow by substitution. In particular $0<\delta<1$.

⟨1⟩2. **The common event.** Keep $Q=\chi_{B_{4N}}$, $D_\sigma=D-\sigma\delta Q$, $P_\sigma=\mathbf1_{(-\infty,0]}(D_\sigma)$, $R_+=1-P_+$, $R_-=P_-$, $C=P_+-P_-$ for $\sigma=\pm1$ as in T. The generators have the common maximal diagonal domain by bounded hopping, all their spectral projections preserve it and bounded diagonal cutoffs preserve it. Define $S=1-2P$. Then $S$ commutes with $D$ and $SD=|D|$, also at a kernel. The finite-square and projection events below are measurable as in T ⟨1⟩2.

⟨2⟩1. Perform the ordered tile selection of A ⟨1⟩2 on **each of $P,P_+,P_-$**. At a dyadic $k\le r<R$ take $r$-site squares per side. In each ordered pair let $a'$ be the Hilbert–Schmidt norm of the part at distances $(r,2r]$ with at least one endpoint in $B_{4N}$. There are at most $25$ partners per tile in either direction. Select if
$$
 a'>\frac{k}{128\ell r}
 \qquad\text{or}\qquad
 \left(r\ge m\ \text{and}\ a'>\frac{\varepsilon m}{128\ell r}\right). \tag{4}
$$
The second threshold is smaller than the corresponding threshold in A when $r>m$. Take the union of each selected pair, enlarged by sup distance $8\ell m$ when $r\ge m$. Its diameter is at most $20\ell r$. For each projection $P'$ write $J(P')$ for the sum of these diameters with multiplicity.

⟨2⟩2. Under the original law for $P$, covariance gives the scale sum of $\mathbb E(a')^2$ at most $162N^2\mathcal B_r(E)$. Since $s=\log_2 r\ge\ell/4$ and $2^{3-\alpha}<7/8$ (use $\alpha>13/4$), sum the two geometric series starting at $k,m$. By (1),
$$
 \begin{aligned}
 \mathbb E J(P)
 &\le2^{26}\ell^3 N^2\,2^{-650}(4/\ell)^{32}
             \,8\big(k^{1-\alpha}+\varepsilon^{-2}m^{1-\alpha}\big)\\
 &\le 2^{-200} R .
 \end{aligned}                                                      \tag{5}
$$
Indeed $20\cdot128^2\cdot162<2^{26}$, $k^{1-\alpha}\le R^{-1}$ and $m^{2-\alpha}\le4/R$ by the definitions of $\kappa,\mu$ and rounding. Thus the parenthesis is at most $2^{223}\ell^{18}/R$. The exponents in the last bound are $26+92-650+64+3+223=-242$ and $3+10-32+18=-1$.

⟨2⟩3. For each of the three projections require $J(P')\le R/4$ and
$$
 \sum_{x\in B_{4N}}\sum_{|y-x|_\infty>m}|P'_{yx}|^2\le2^{-80},
 \qquad
 \sum_{x\in B_{4N}}\sum_{|y-x|_\infty>R}|P'_{yx}|^2\le\zeta^2 .     \tag{6}
$$
Also require $\max_{B_{4N}}|q_x|\le\ell$. Call the event $\mathcal G$. The unshifted failure probabilities of the three projection tests are at most $2^{-198}$, $2^{-407}$ and $2^{-215}$, respectively. For the last two use Markov on $81N^2 2^{-650} s^{-32}2^{-\alpha s}$ at $s=\log_2 m$ or $s=\ell$. In the first comparison use $s\ge\ell/4$ and $R^2m^{-\alpha}\le1$. In the second use $s=\ell$ exactly and $R^{4-\alpha}/m\le2R^{-1/20}$ by $\alpha+\mu>4+1/20$. The constant exponent after division by $\zeta^2$ is at most $7+92-650+320+1=-230$ and $\ell^2 R^{-1/20}\le2^{8}$ for $\ell\ge128$ by logarithmic differentiation. For the shifted laws the Gaussian likelihood ratio has second moment at most $e$ by $45N\delta\le1$ as in T. Thus each shifted union probability is at most $\sqrt{e}$ times the square root of the unshifted union probability. The failure probability of the maximum bound is at most $162N^2 e^{-25\ell^2/2}<2^{-60}$. In particular $\Pr(\mathcal G^c)<2^{-44}$. The combined diameter sum on $\mathcal G$ is at most $R$.

⟨1⟩3. **Boundary layers with an extra buffer.** Outside a failure event of probability less than $2^{-44}+2^{-32}+2^{-60}$, for every integer $N\le r\le2N-h$ there is a real cutoff $0\le\psi_r\le1$ equal to one on $B_r$ and zero from radius $r+h$ onward, of Lipschitz constant $1/M$ in sup distance. It is constant on every selected set of each of the three projections. Its changing nearest-neighbour edges have endpoint set $W_r$ contained in
$$
      \big\{x:\big||x|_\infty-(r+h/2)\big|\le h/16\big\}.
$$
For every $f$ of norm at most one satisfying $Df=0$ on $r<|x|_\infty<r+h$, one has
$$
       \|\chi_{W_r^{+3m}} f\|\le8\varepsilon .                        \tag{7}
$$
The superscript here takes the lattice sup neighbourhood of a spatial set. On the same event $\|(K^{B_{3N}}-E)^{-1}\|\le2^{40}N^2$.

⟨2⟩1. We detail how to use A ⟨1⟩3–7, in particular where the new exponents enter. Its two deterministic commutator and far-row estimates still hold. The first uses $a'\le k/(128\ell r')$ for unselected pairs of length scale $r'$ and the second uses $a'\le\varepsilon/(128\ell)$ above $m$, both consequences of (4). The number of dyadic levels is at most $\ell$. By (6), the long tail costs $2\zeta$ for a commutator and $\zeta$ for a single separated compression. Free jumps within all selected sets have total diameter at most $R$. Enlarging the family to include the unshifted $P$ therefore preserves the cutoff distance estimate. The positivity estimate A (G) applies with the present $\alpha_*$ because (3) gives its contraction coefficient
$$
 130k/(\delta L^2)+2048 k^2/L^2
     \le(130+2048)2^{-20}<1/256.
$$
Its residual term is $64\alpha_*(\|R_\sigma F\|+L\|DF\|)$, with the same $2^{-8\ell}\|R_\sigma F\|$ term after iteration. The supports used there still have $3R<L$.

⟨2⟩2. In A ⟨1⟩5, T (6) gives $\|\chi_{B_{3N}}DC\|\le32\ell\delta$ by (3). The truncation cost of the disjoint trial vectors is at most $2^{-39}$ by the first inequality of (6), and $N/4-m>R$ makes the second applicable at the outer boundary. The additional residual there satisfies $32\zeta/N\le\ell\delta$ by (3). The joint spectral averaging in T (8) thus gives the same bound $(800 m^2\Delta)^a\le(2^{-14}\ell^{-3})^a$ for $a$ separated bad origins on $\mathcal G$. Here badness means $\|\chi_{T_z} C\|>1/512$ on an $m$-tile with origin $z$ as in T. The estimate uses the unconditional determinant integral, even though the event includes the unshifted projection now. The scalar inverse failure costs at most $2^{-32}$ by site averaging in $B_{3N}$, since $2W(6N+1)^2/(2^{40}N^2)<2^{-32}$. By the path count in T ⟨1⟩6, which needs only $N\le2^{3\ell}$ and $\ell\ge54$, an extra failure probability at most $2^{-60}$ suffices to get the enlarged bad components of diameter at most $112\ell^2m$ and mutual separations exceeding $8\ell m$. No union over the layer radii is needed.

⟨2⟩3. Use the same free jumps through those components and the selected sets as in A ⟨1⟩6. The distance $d_A$ from a finite set $A$ in that construction obeys
$$
 \operatorname{dist}_\infty(x,A)
       \le(1+14\ell)(d_A(x)+R)+112\ell^2m .
$$
Take $\psi_r=(1-d_{B_{r+7h/16}}/M)_+$. The proof of A (I) applies since $m\le R=2^{-30}\ell^{-2} L$ and $h=2^{12}\ell^2 L$. In detail $(1+14\ell)(M+R)+112\ell^2m+1\le h/8$ and $(1+14\ell)(L+R)+112\ell^2m+1\le16\ell L$. The second inequality controls the auxiliary cutoffs of T ⟨1⟩7 used in A. Both endpoints of each changing edge are at distance at least $8\ell m$ from bad origins and from both tiles of any selected pair on scales at least $m$.

⟨2⟩4. In the first assertion of T (13), start the iteration with the tiles meeting $W_r^{+3m}$ instead of $W_r$. All added neighbours through $4\ell$ steps are still at distance at most $(4\ell+4)m<8\ell m$ from $W_r$ and $(4\ell+4)m<h/16$. They are therefore good, inside the first central annulus of T (13), and avoid the selected tiles of scales at least $m$. Leave every auxiliary endpoint test unchanged. The contraction on those tiles costs $3/512$ with a far-row cost $2\varepsilon$ by ⟨2⟩1. The projected errors $t_i$ of A ⟨1⟩7 still obey
$$
 t_i\le2^{1-8\ell}
    +64\alpha_*(17t_{i+1}+64k/L+36\varepsilon)
     \le t_{i+1}/4+\varepsilon .
$$
This uses (3), including $\alpha_* k/L=2^{-20}\zeta$. As $t_{4\ell}\le2$, it gives $t_0\le2\varepsilon$. The enlarged first assertion gives (7) by $4\varepsilon+2t_0\le8\varepsilon$. Thus all uses of A through its boundary estimate have the stated hypotheses. We replace its final pairing.

⟨1⟩4. **Six cutoffs.** Fix $N\le r\le2N-6h$ integral and write $\psi_i=\psi_{r+(i-1)h}$, $1\le i\le6$. For an arbitrary $f$ of norm at most one homogeneous in the open annulus $r<|x|_\infty<r+6h$, extend by zero if necessary and set
$$
 F=(\psi_6-\psi_1)f,\qquad
 a=\psi_4-\psi_2,\qquad b=\psi_5-\psi_3,\qquad
 W_*=\bigcup_{i=1}^6 W_{r+(i-1)h}.
$$
Then $\|F\|\le1$, $F=f$ on the supports of $a,b$ and all their changing endpoints. The supports of $a,b$ are more than $R$ from $\operatorname{supp}DF$ since $DF$ is supported entirely on the first and sixth changing layers and $h/4>R$. Each of $a,b$ is a real contraction, constant on all selected sets and of Lipschitz constant at most $2/M$. For $c=a,b$, (7) gives
$$
 \begin{split}
 \|\chi_{W_*^{+3m}}F\|&\le48\varepsilon,\\
 \|DF\|,\ \|[D,c]F\|&\le384\varepsilon/M,\qquad
 \|[c,[D,c]]F\|\le768\varepsilon/M^2 .
 \end{split}                                                       \tag{8}
$$
Indeed $DF=[D,\psi_6-\psi_1]f$. Each commutator has both active endpoints in $W_*$. Use four bonds per row and column, with squared differences for the double commutator, and (7) also on $f$. All these cutoffs are supported inside $B_{4N}$.

⟨1⟩5. **The sharper commutator with the unshifted sign.** For $c=a,b$,
$$
               \|[S,c]F\|\le2^{13}\varepsilon m/M+4\zeta.           \tag{9}
$$

⟨2⟩1. For the unshifted $P$, between neighbouring $k$-tiles use T (5) with Lipschitz constant $2/M$, costing $54 k/M$ on the relevant inputs. All the remaining nonzero entries have distance greater than $k$. For dyadic scales $k\le r'<m$ each unselected block costs at most $4k/(128\ell M)$ in Hilbert–Schmidt norm after taking the commutator. This follows by the first threshold in (4), also after discarding entries already counted. Selected blocks cost zero. At each scale summing blocks as operators costs a factor at most $25$ by row and column Cauchy–Schwarz. The total including the neighbouring blocks costs at most $56k/M$ on the relevant inputs.

⟨2⟩2. Every nonzero entry counted so far has distance at most $2m$ and distinct values of $c$ at its ends. There exists a nearest-neighbour path between its sites staying in their coordinate rectangle. Somewhere on the path is a changing edge of $c$. Thus the input lies in $W_*^{+3m}$. The cost in ⟨2⟩1 is multiplied by at most $48\varepsilon$ by (8). This argument does not require the projection to be short range on the entire sample.

⟨2⟩3. For $r'\ge m$ through the last dyadic scale below $R$ use the second threshold in (4). The sum costs at most $25\ell\cdot4\varepsilon m/(128\ell M)\le\varepsilon m/M$ on the entire unit ball. The distance $>R$ part costs at most $2\zeta$ by (6) since each term has the compactly supported multiplier on one side. Doubling for $S=1-2P$ proves (9) by $k\le m$.

⟨1⟩6. **Estimate of the absolute form.** For $c=a,b$,
$$
     \langle cf, |D|cf\rangle
       \le 2^{23}M^{-2}
           \left(\varepsilon+\varepsilon^2 m+\zeta\varepsilon M\right)
       =:U .                                                        \tag{10}
$$
Here no spectral shift is made.

⟨2⟩1. Since $cf=cF$ and $cDF=0$, the left side equals
$$
 \Re\langle S cF,[D,c]F\rangle
 =\Re\langle S F,c[D,c]F\rangle
   +\Re\langle[S,c]F,[D,c]F\rangle .
$$
Use $2c[D,c]=[D,c^2]+[c,[D,c]]$. The first commutator paired with $SF$ gives $\langle S DF,c^2 F\rangle$, since $c^2DF=0$ and $S$ commutes with $D$. Its absolute value is at most $2\zeta\|DF\|$ by (6) for the unshifted projection and the separation in step 4. Every identity here holds on the domain by step 2.

⟨2⟩2. By (8) and (9) the total cost is at most
$$
 384\zeta\varepsilon/M+384\varepsilon/M^2
       +(2^{13}\varepsilon m/M+4\zeta)384\varepsilon/M .
$$
This proves (10).

⟨1⟩7. **Recover the flux.** Suppose $w,f$ both satisfy the conditions of step 4. Since $a$ equals one on the third layer of changing edges and zero on the fifth,
$$
 \left|\langle w,[D,\psi_3]f\rangle\right|
   =|\langle aw,D b f\rangle|
   \le \langle aw,|D|aw\rangle^{1/2}
        \langle bf,|D|bf\rangle^{1/2}\le U .                       \tag{11}
$$
Indeed $D b f=[D,\psi_5-\psi_3]f$ there because $bDf=0$. The inequality is spectral Cauchy–Schwarz with $D=S|D|$. It makes no entrywise reciprocity assumption. By homogeneity, multiply the bound by the two actual norms if the vectors are unnormalised. Only their restrictions to $B_{r+6h}$ are needed.

⟨2⟩1. For any unit vector $v$ supported on $B_r$ take $w=(K^{B_{3N}}-E)^{-1}v$, extended by zero, of norm at most $2^{40}N^2$. For a trial solution $f$ for $p_N(E)$, $\psi_3 v=v$ and $\psi_3 D f=0$. Self-adjointness, the support of $\psi_3$ and (11) give
$$
 |\langle v,f\rangle|
 \le 2^{40}N^2 U\,\|\chi_{B_{r+6h}}f\|
 \le \tfrac14\|\chi_{B_{r+6h}}f\| .
$$
For the last inequality, $N/M=2^{12}\ell^2$, $\varepsilon^2 m=2^{-220}\ell^{-18}$ and $\zeta\varepsilon M=2^{-236}\ell^{-18}$. The parenthesis in (10) is at most $2^{-108}\ell^{-9}$, so $2^{40}N^2 U\le2^{40+24+23-108}\ell^{-5}$.

⟨2⟩2. Take the supremum over $v$ and repeat for $r=N+6ih$, $0\le i<2\ell$. The final radius $N+12\ell h$ is less than $2N$. Thus the core norm is at most $4^{-2\ell}\le1/(1024N)$ by (3). The event and the estimates are simultaneous over all trial solutions. Step 3 bounds the failure probability by $2^{-44}+2^{-32}+2^{-60}<10^{-8}$.

⟨1⟩8. **QED** by ⟨1⟩1–7. If the moment in (2) were finite its weighted tails would tend to zero and would dominate $2^{\alpha s}s^{32}\mathcal B_{2^s}$ at integer $s$. This would imply (1) at every sufficiently large $\ell$. A strict improvement in the power gives the same implication by domination of the logarithm.

**Limit.** At the stated benchmark the missing estimate is still an actual upper bound on the unshifted Fermi column satisfying (1), even at $E=0$. No count of transitions or power law for plateau escape follows from the test alone.
