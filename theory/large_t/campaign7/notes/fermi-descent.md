# Descent from a single cut to the inverse-square exponent

29 December 2026. Working proof, unrefereed. This strengthens the sufficient exponent in [the positive-form argument](positive-energy.md). Inputs are [the logarithm of the cut](cut-log.md), [the deterministic current estimate, step 4](local-plateau.md#proof-of-theorem-1) and the finite annular event and spectral averaging in [the second-moment proof, steps 1 and 4](second-moment.md#proof-of-theorem-1). The recorded background is [REVIEW58 A1, me-spectral](../../REVIEW58.md). The implication from a pass to an interval also uses [HALL Theorem 6](../proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates), a draft. See the [audit notice](../../../../consolidation/audit/PENDING5.md).

## Statements

Use the infinite plane $K=-A_\phi+\operatorname{diag}q$, $\phi=2\pi/3$, independent real $q_x\sim N(0,1/25)$ and $B_r=\{x:|x|_\infty\le r\}$. For a fixed real $E$ put
$$
 H=K-E,\qquad P_E=\mathbf1_{(-\infty,0]}(H),\qquad
 \mathcal B_j(E)=\mathbb E\|\chi_{B_j^c}P_E\delta_o\|^2.
$$
Write $p_n(E)$ for the probability of a unit vector on $B_{4n}$ solving $H f=0$ on $B_{4n-1}$ with core norm on $B_n$ greater than $1/(1024n)$.

**Theorem 1 (derived here, two sufficient tests).** Fix an integer $r$ with $\ell=\lceil\log_2 r\rceil\ge2^{40}$. Use either row of
$$
 \begin{array}{c|c|c}
       & h & r_i\quad(i\ge0)\\ \hline
 \text{one radius} &\lceil64\sqrt{\ell\log_2\ell}\rceil & r \\
 \text{several radii} & \lceil512\log_2\ell\rceil & G^i r
 \end{array}
$$
where
$$
 \begin{gathered}
  G=2^{4+\lceil\log_2\ell\rceil},\qquad m=2^h,\qquad
  J=\lceil24\ell/h\rceil,\qquad
  L_j=16 r m^2 G^j,\qquad N=L_J .
 \end{gathered}                                                     \tag{1}
$$
Then
$$
 \boxed{\quad
   \big[r_i^2\mathcal B_{r_i}(E)\le m^{-2^{40}}
                     \quad(0\le i<J)\big]\quad\Longrightarrow
                   \quad p_N(E)<10^{-8} .\quad}                     \tag{2}
$$
All the Fermi columns refer to the **same prescribed energy**. In the first row only one expectation occurs. In the second the radii grow by the dyadic factor $G$.

**Corollary 2.** Any upper bound $\mathcal B_r(E)=O(r^{-2-\epsilon})$, $\epsilon>0$, even along an unbounded sequence, implies a pass. An upper bound $\mathcal B_r(E)=O(r^{-2}(\log r)^{-b})$ for all large radii suffices if $b>2^{49}$. At any fixed $E$ failing $p_n(E)<10^{-8}$ for every $n\ge10^6$,
$$
 \begin{split}
 \limsup_{r\to\infty}r^2(\log_2 r)^{2^{49}}\mathcal B_r(E)&>0,\\
 \mathbb E\sum_{|x|_\infty\ge2}
 |x|_\infty^2(\log_2|x|_\infty)^{2^{49}}|P_E(x,o)|^2&=\infty .
 \end{split}                                                       \tag{3}
$$
The power of the logarithm is very large. For divergence of the ordinary Fermi second moment see the subsequent [nested cutoffs proof](nested-cut.md). A pass at zero remains open. Under HALL Theorem 6 the strict power criterion gives exponential dynamical localisation on a neighbourhood. The plateau second moment in [the second-moment equivalence](second-moment.md) is a different observable.

## Proof of Theorem 1

⟨1⟩1. **Room for the iteration.** Write $x=\log_2\ell$ and $g=\log_2 G$. Then $x\ge40$, $g\le x+5$ and $16\ell\le G\le32\ell$. For both rows
$$
 100+4\log_2(2\ell)\le h\le(\ell-1)/128,\quad
 1\le J\le\ell,\quad N\le r^{6/5}.
                                                                    \tag{4}
$$
In the first row $N\le r m^3$. For the second row $\log_2 r_i\le 2\ell-1$ through $i=J$.

⟨2⟩1. Indeed $512x\le64\sqrt{\ell x}$ since $\ell\ge64x$. For $x\ge40$ the ratios $x/2^x$ and $(x+5)/2^x$ decrease. Thus $64\sqrt{x/\ell}+2/\ell<1/128$ by the endpoint, proving the upper bound. The lower bound gives $J\le\ell$ directly. In the first row
$$
         \frac{Jg+4}{h}
         \le \frac{24(x+5)}{4096x}+\frac{x+9}{h}<1 .
$$
This gives $N\le r m^3$ and (4). In the second row
$$
 Jg\le\frac{24\ell(x+5)}{512x}+x+5\le\ell/16 .
$$
The last comparison follows from $24\cdot45/(512\cdot40)+45/2^{40}<1/16$. Hence $\log_2(N/r)\le4+2h+\ell/16\le(\ell-1)/5$ as needed, and the bound on $r_i$ follows.

⟨2⟩2. At every tested radius $r_i$ the parameters $h,m$ satisfy (1) of [the logarithm theorem](cut-log.md), since $\ell\le\lceil\log_2 r_i\rceil\le2\ell$. In particular at the initial stage its uniform block bound applies on $B_{7L_0}$. For $1\le j\le J$ apply it at radius $r_{j-1}$, in the region $B_{8L_j}$ with separation greater than $r_{j-1}m^2$. The region fits inside $B_{8r_{j-1}m^4}$ by step 1.1 in the first row and $16G\le m^2$ in the second. In either case
$$
                  L_{j-1}/8\ge 2r_{j-1}m^2.                       \tag{5}
$$
The failure probability for the simultaneous block bound at any one of these radii is at most $m^{-8}$ by (2). The events at different radii may be dependent.

⟨1⟩2. **Heights and current events.** Put
$$
            b_j=m^{-(j+1)/8},\qquad t_j=b_j/L_j .
$$
Then $b_J\le 2^{-3\ell}\le r^{-3}$, $b_J\ge2^{-3\ell-h/4}\ge 2^{-4\ell}$ and $t_J\ge r^{-8}$. For the last inequality use $N\le r^{6/5}$ and $\ell\le1+\log_2 r$. All heights $t_j$ are therefore in the range of the logarithm theorem.

⟨2⟩1. For $L=L_j$, any centre $z$ and $k=1,4$ take the annulus $A$ where the distance $\rho$ to $z+B_{kL}$ ranges from $L/8$ to $23L/8$. Use $\psi=1$ through $11L/8$, zero from $13L/8$ on, and linear between in $\rho$. The local event requires, simultaneously for all $f,w$ on $A$ solving the equations for $H+i\omega$ and $H+i\omega'$ on $L/8<\rho<23L/8$ at any $|\omega|,|\omega'|\le t_j$,
$$
  |\langle w,[K,\psi] f\rangle|
       \le 2^{11}(b_j/L)\|\chi_A w\|\,\|\chi_A f\| .                \tag{6}
$$
This is exactly the event of [the second-moment argument, step 1](second-moment.md#proof-of-theorem-1), with the two present choices of $k$. The same compactness argument proves measurability. The two closed annuli are disjoint, so the events are independent at fixed $z$. Their probabilities for each $k$ are independent of $z$ by magnetic covariance. The deterministic implication of [Descent in height, step 4](local-plateau.md#proof-of-theorem-1) gives both from the sufficient condition
$$
 \|\chi_X(H\pm it_j)^{-1}\chi_Y\|\le b_j L_j
  \quad(X,Y\subset z+B_{7L_j},\ \operatorname{dist}_\infty(X,Y)>L_j).
                                                                    \tag{7}
$$
The auxiliary cutoff there vanishes at the two boundary radii, which allows the equations on the strict interior in (6). Only (6) is treated as local.

⟨2⟩2. At the initial stage the normalised inverse bound of the logarithm theorem gives (7) about zero since $m^{-1/2}\le b_0^2$ and $L_0>rm^2$. The probability of failure of each event (6) is thus at most $m^{-8}$ at every centre. We prove that it stays at most $m^{-4}$ through stage $J$.

⟨1⟩3. **Propagation to the next height.** Assume the claim at $j-1$. Write $L=L_{j-1}$, $b=b_{j-1}$, $L'=L_j=GL$, $b'=b_j=b m^{-1/8}$. On the grid $z\in L\mathbb Z^2\cap B_{9L'}$ require at least one successful event (6) at the preceding stage at each centre. By the two independent trials and a union bound, intersecting with the block bound of step 1.2 at $r_{j-1}$ costs at most
$$
                     ((18G+1)^2+1)m^{-8}\le m^{-4}.               \tag{8}
$$
This uses $G\le32\ell$ and $m\ge2^{100}\ell^4$. No independence between the block estimate and a current event is used.

⟨2⟩1. Fix $X,Y\subset B_{7L'}$ separated by more than $L'$, $\sigma=\pm t_j$ and $f=(H+i\sigma)^{-1}v$ for a unit source $v$ supported on $Y$. Put $X_i=X^{+8iL}$ for $0\le i\le\ell$. These closed sup neighbourhoods lie in $B_{8L'}$ and are at distance greater than $L'/2$ from $Y$ since $G\ge16\ell$. For $i<\ell$, take the grid centres within $L$ of $X_i$. Their $z+B_L$ cover $X_i$ and their $z+B_{7L}$ lie in $X_{i+1}$. These centres belong to the tested grid.

⟨2⟩2. For any unit $v'$ on $z+B_L$, let $w=(H-i\sigma)^{-1}v'$. The two sources are off the successful annulus, $\psi v'=v'$, $\psi v=0$ and $|\sigma|<t_{j-1}$. Thus adjunction and (6) give
$$
       |\langle v',f\rangle|
       =|\langle w,[K,\psi]f\rangle|
       \le 2^{11}(b/L)\|\chi_Aw\|\,\|\chi_A f\|.
$$
By (5) the annulus is far enough from $z+B_L$ for the logarithm theorem to give $\|\chi_Aw\|\le m^{-1/2}/t_j$. Take the supremum over $v'$, square and sum over the chosen grid centres, and take the square root. The larger squares have multiplicity at most $15^2$. It follows that
$$
 \begin{split}
 \|\chi_{X_i} f\|
    &\le 15\cdot2^{11}G m^{-3/8}\|\chi_{X_{i+1}} f\|\\
    &\le 2^{-16}\|\chi_{X_{i+1}} f\| .
 \end{split}
$$
Indeed $b/b'=m^{1/8}$ and $15\cdot2^{11}G\le2^{20}\ell$, whereas $m^{3/8}\ge2^{37}\ell^{3/2}$.

⟨2⟩3. Iterate $\ell$ times and use the full inverse norm at the end. Thus
$$
        \|\chi_X f\|\le2^{-16\ell}/t_j\le b_j L_j
$$
by $b_j\ge2^{-4\ell}$. This proves (7) for the next stage about zero. The probability bound (8) and covariance prove the current claim for every centre, closing the induction. In the first row the same global event can be used repeatedly. The unconditional bound on each annular probability suffices.

⟨1⟩4. **Real pass.** At stage $J$ take the event (6) about zero at $k=1$ and the open inverse bound $\|(K^{B_{4N}}-E)^{-1}\|\le2^{42}N^2$. The latter fails with probability at most $324\cdot2^{-42}$ by [finite spectral averaging](second-moment.md#proof-of-theorem-1). As in step 4 of that proof, take a unit real-energy trial $f$ for $p_N(E)$ and apply (6) with $w$ the open inverse on a unit vector in $B_N$. The annulus ends at radius $31N/8<4N-1$. Since the cutoff is one on the source and supported inside the homogeneous region, the current identity and a supremum give
$$
 \|\chi_{B_N} f\|\le 2^{53} b_J N\le1/(1024N).
$$
Indeed $2^{63}b_J N^2\le2^{63} r^{-3+12/5}<1$. Thus $p_N(E)\le m^{-4}+324\cdot2^{-42}<10^{-8}$.

⟨1⟩5. **QED** by ⟨1⟩1–4. The logarithm comparison supplied only a small factor on a normalised inverse. It was never used as if it already gave smallness of an unnormalised real inverse.

## Proof of Corollary 2

⟨1⟩1. In the first row $h/\ell\to0$, so $O(r^{-\epsilon})$ is eventually below $2^{-2^{40}h}$ along the stated sequence. In the second row $m^{2^{40}}\le 2^{2^{40}}\ell^{2^{49}}$. Thus a bound $r^2\mathcal B_r(E)=o((\log_2 r)^{-2^{49}})$ at all large radii gives the premise at every tested radius of that row for sufficiently large starting $r$, since $\log_2 r_i\ge\ell-1$. This proves both sufficient rates and, by contraposition, the first line of (3).

⟨1⟩2. Finiteness of the weighted moment in (3) would give $r^2(\log_2 r)^{2^{49}}\mathcal B_r(E)\to0$ by bounding it by the tail of the summable series. This contradicts the first line. HALL Theorem 6 applies to the probability in (2) with the required slack. **QED** by ⟨1⟩1–2.


## A finite sufficient condition for the global upper power

**Corollary 3 (conditional on the named drafts).** Use $\mathcal J^\sharp$ and the first passing size $T(E)$ of [the three-window note](windows.md). In addition to Theorem 1 use [the open-square comparison (3)](energy-length.md#proof) and [the integration by first passing size](windows.md#a-length-estimate-with-no-loss-in-the-power). For integers $j\ge j_0=2^{40}$ define
$$
 \begin{gathered}
  r_j=2^j,\quad h_j=\lceil64\sqrt{j\log_2 j}\rceil,\quad m_j=2^{h_j},
  \quad b_j=r_j^{-2}m_j^{-2^{40}},\quad d_j=2^{14}/b_j,\quad
  U_j=r_j m_j^3,\\
  F_j(E)=\mathbb E\|\chi_{B_{r_j}^c}
     \mathbf1_{(-\infty,E]}(K^{B_{d_j}})\delta_o\|^2,\qquad
  \Omega_j=\{E\in\mathcal J^\sharp:F_j(E)>b_j/4\},\qquad
  A_j=\bigcap_{i=j_0}^j\Omega_i .
 \end{gathered}                                                     \tag{9}
$$
This is a new choice of sizes and thresholds for this corollary. One Fermi column expectation is used per size. Vanishing $|A_j|$ suffices for full mass. For $\beta>0$ the condition $|A_j|=O(U_j^{-\beta})$ suffices for $D(R)=O(R^{-\beta})$, including the continuous part. In particular either of the bounds
$$
 \int_{\mathcal J^\sharp} F_j(E)^{1/100}\,dE=O(r_j^{-c}),\qquad
 \int_{\mathcal J^\sharp}\mathcal B_{r_j}(E)^{1/100}\,dE=O(r_j^{-c})
                                                                    \tag{10}
$$
for any $c>3/25$ would give $D(R)=O(R^{-1/10})$. With $c>1/50$, either gives every positive exponent $\beta<c-1/50$ for the upper estimate. No such input is established here.

⟨1⟩1. By the open-square comparison,
$$
 |\sqrt{\mathcal B_{r_j}(E)}-\sqrt{F_j(E)}|
            \le 17/\sqrt{d_j}=(17/128)\sqrt{b_j}.
$$
Thus outside $\Omega_j$ we have $\mathcal B_{r_j}(E)\le b_j$ on the tested windows. Theorem 1 in the first row and $N\le U_j$ then give $T(E)\le U_j$. On $\Omega_j$ one has both $F_j(E)>b_j/4$ and $\mathcal B_{r_j}(E)>b_j/16$. The finite Borel expectations in (9) are real analytic in the energy and tend to zero at both infinities as in [the open-square argument](energy-length.md#proof), by shifting the common finite Gaussian mean. Each new set in (9) is a finite union of intervals relative to the windows.

⟨1⟩2. The function $64\sqrt{x\log_2 x}$ has derivative below one for $x\ge2^{40}$ by $32(\log_2 x+1/\log 2)/\sqrt{x\log_2 x}\le 64\sqrt{(\log_2 x)/x}$. Hence $2\le U_{j+1}/U_j\le16$. For $U_j\le t<U_{j+1}$, the set still waiting for its first pass at $t$ is contained in $A_j$. The claimed length conditions therefore transfer to $T$ at all real sizes, with a factor at most $16^\beta$ in the power estimate above $U_{j_0}$. Below this first size bound by $|\mathcal J^\sharp|$. Use [Proposition 2](windows.md#a-length-estimate-with-no-loss-in-the-power) with $q>\beta$. This proves both conclusions about $D(R)$.

⟨1⟩3. If either estimate in (10) holds, Markov using step 1 gives
$$
       |A_j|\le|\Omega_j|
         =O\big(r_j^{-c+1/50}m_j^{2^{40}/100}\big)=O(U_j^{-\beta})
             \qquad(0<\beta<c-1/50)
$$
since $h_j/j\to0$. Take $\beta=1/10$ when $c>3/25$. **QED** by ⟨1⟩1–3. The length bound can also hold from different sizes removing different energies, even when the corresponding single-size Markov bound is too large.
