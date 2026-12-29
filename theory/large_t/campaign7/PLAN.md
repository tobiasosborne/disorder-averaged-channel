# Campaign 7 · Can the magnetic plateau be bounded from above?

Started 29 December 2026 on the record at `515c7c5`. The [restart plan](../../../docs/attack-plan.md) gives the motivation. The [conjecture](../campaign6/PLAN.md) and [magnetic benchmark](../../../NORTH_STAR.md) are unchanged. This is exploratory work. No new result has referee status.

See the [working results](RETURNS.md) for returned proofs, follow-up arguments, checks and open questions.

## Three independent attempts

The [proof contract](briefs/COMMON.md) applies to all three. Each target below is a challenge. The fractions are neither measured nor assumed.

| Brief | Full objective | Quantitative challenge |
|---|---|---|
| [Plateau](briefs/MASS.md) | Pure point spectrum and $D(R)\sim A_*R^{-a}$ with an effective remainder and bounds on $a$ | First force $D(R)\le C R^{-1/10}$, ten times a $1/100$ exponent saving. Aim for $1/3\le a\le1/2$ if justified. |
| [Hall transitions](briefs/HALL.md) | Exactly four isolated critical energies with unit jumps and localisation elsewhere | Reach $p_n(0)\le10^{-8}$ at one size and cover the surviving set by four intervals of width $O(n^{-1/3})$. |
| [Coherent response](briefs/CHANNEL.md) | Rank four at the plateau and at time $u=sR^2$, ordinary local functionals, common profile and Euclidean second-moment law | Seek absolute errors $O(R^{-a-1/10})$ for each fixed probe pair, uniformly on compact positive ranges of $s$. |

## How to combine the returns

1. Test the plateau ceiling on $D_R$ **including** continuous mass. An estimate on atomic tails alone would leave the spectral question open. A positive upper exponent brackets logarithmic decay using [REVIEW58 A10](../REVIEW58.md). It does not give a single asymptotic power.
2. Compare the energy sets and exponents before combining proofs. A cover of widths $O(n^{-1/3})$ may give the upper power $1/3$ by the [finite tests](../../../docs/finite-window-tests.md). If the actual exponent is larger, that cover alone leaves the required narrower concentration unresolved. Either sharpen the cover or bound the mass outside narrower bands directly.
3. Check how a regular interval around zero is used. It can split the central change, subject to the Hall argument. Excluding additional exceptional points requires independent upper control. Even exact counting would leave sector weights and linear independence open.
4. Require the local test at the actual centres. A positive lower bound in a shifted time window does not give an instantaneous limit. The site probe must recover the same leading coefficient from the channel at the plateau as from the spatial law once full mass holds.
5. Separate the strongest fixed-model statement from conditional deductions and method-specific obstructions. Reconcile dependencies against [the referee list](../REVIEW58.md) and [audit notice](../../../consolidation/audit/PENDING5.md) before any formal review.

## What the central margin would buy

**Conditional calculation, unrefereed.** Here $B=1024$, $A=10^6$, $\tau=10^{-7}$, $\lambda=1/5$, $W=5/\sqrt{2\pi}$ and $p_n(E)$ is precisely the finite-square probability in [§1 of the finite tests](../../../docs/finite-window-tests.md). Suppose $n\ge4$ and $p_n(0)\le10^{-8}$. Put
$$
 I_n=\left[-\frac{21\lambda}{40(8n-1)},\frac{21\lambda}{40(8n-1)}\right].
$$
Then $p_n(s)<\tau$ everywhere on $I_n$. Subject to (1), (4) and the sharper loss estimate inside §3 of those tests, let
$$
 M=Bn,\qquad d=400B^2 M^{-6},\qquad
 C_n=\frac{10^{-16}+2d+16000\cdot5^{16}M^{-8}}{1-B^{-6}} .
$$
For every Borel $I\subset I_n$ and every integer $R\ge4Bn+1$ one would obtain
$$
 D_R(I)\le W |I| C_n(4B^2 n/R)^6.
$$
This implication uses no assumption on the number of transitions. The required probability bound at zero is open.

⟨1⟩1. Only the diagonal on $B_{4n-1}$ enters the homogeneous equations. On these sites the event at $s$ is the zero-energy event $\mathcal A$ applied to $q_x-s$. Multiplication by $(-1)^{x_1+x_2}$ reverses the sign of every hop and preserves both test norms. Thus at zero the event is unchanged under $q\mapsto-q$. Put $Y=\sum_{B_{4n-1}}q_x/[\lambda(8n-1)]$, a standard Gaussian, and $v=(8n-1)|s|/\lambda$. Changing variables in the Gaussian density and averaging over reversal gives
$$
 p_n(s)=e^{-v^2/2}\mathbb E[\mathbf1_{\mathcal A}\cosh(vY)] .
$$
⟨2⟩1. Take $a=23/4$. Bound the integrand by $\cosh(av)\mathbf1_{\mathcal A}$ plus the positive part of $\cosh(vY)-\cosh(av)$. With $\varphi$ the standard Gaussian density, $\varphi(a+t)\le\varphi(a)e^{-at}$ and $\cosh(v(a+t))-\cosh(va)\le e^{va}(e^{vt}-1)/2$ for $t\ge0$. Integrating both tails costs at most $e^{va}\varphi(a)v/[a(a-v)]$. Thus
$$
 p_n(s)\le10^{-8}e^{-v^2/2}\cosh(av)
       +e^{av-v^2/2}\varphi(a)\frac{v}{a(a-v)}.
$$
No independence between the event and $Y$ is needed.

⟨2⟩2. Both terms increase for $0\le v\le21/40$. For the first, $a\tanh(av)\ge a^2v/(1+av)\ge v$ by $e^{2x}\ge1+2x$ for $x\ge0$. At the right endpoint they are less than $9\cdot10^{-8}$ and $.85\cdot10^{-8}$ respectively. For the [rational comparisons](checks/thresholds.py) use $1/\sqrt{2\pi}<41/100$ and bound $e^x$ between $\sum_{i=0}^{59}x^i/i!$ and that sum plus $(x^{60}/60!)/(1-x/61)$ for each nonnegative argument $x<61$, by the ratios of successive terms. This proves $p_n(s)<\tau$ on $I_n$.

⟨1⟩2. Fix $s\in I_n$. Write $p_j'=p_{B^jn}(s)$ and $c=10^{-16}+2d$. The first inequality of (4) gives
$$
 p_{j+1}'\le (A p_j')^{16}+d B^{-6j}\le c B^{-6j}\qquad(j\ge0).
$$
Indeed $(A\tau)^{16}=10^{-16}$ gives the base case. Since $M\ge4096$, $c<10^{-12}$. For $0\le p\le10^{-12}$, $(A p)^{16}\le10^{-84}p\le B^{-7}p$. Using the preceding step of the induction now costs at most $(c/B+d)B^{-6j}\le c B^{-6j}$.

⟨1⟩3. In the proof of (4), the loss on a good enlargement at size $B^jn$ costs at most $16000\cdot5^{16}(B^jM)^{-8}$. The excluded probability is at most the middle expression in ⟨1⟩2. Sum the losses at all sizes starting at $j$, using the telescoping product for $F_{4B^jM}$ from §3. Since $B^{-8}\le B^{-6}$ this gives
$$
 \widehat{\mathbb E} F_{4B^jM}(s)\le C_n B^{-6j}.
$$
This step retains the error before the simplification to $M^{-3}$ in (4).

⟨1⟩4. For $R\ge4M+1$ take the largest $j\ge0$ with $4B^jM+1\le R$. Then $R\le4B^{j+1}M$. Monotonicity and the first inequality in (1), integrated over $I$, give the asserted bound. QED by ⟨1⟩1–4.
