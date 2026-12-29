# Campaign 7 working results

29 December 2026. Read this alongside the [briefs and targets](PLAN.md) and [restart plan](../../../docs/attack-plan.md). These are research drafts. The comparisons below are working checks by the session author. They do not confer referee status or change the [paper graph](../../../dag.md).

All three GPT-6.3-Astra provers have returned at extra-high reasoning effort. Their reports are [MASS](proofs/MASS.md), [HALL](proofs/HALL.md) and [CHANNEL](proofs/CHANNEL.md). The arguments in [notes](notes) combine or extend the returns. All new claims below are **unrefereed**.

The [reading copy](reading-copy.pdf) collects nine arguments with a guide, internal references and a source list. Its front page gives the upper-bound target. Use [the build script](reader/build.py) with `python3 reader/build.py` from this directory to regenerate it with LuaLaTeX. The Markdown notes remain the mathematical sources.

**Main new implications.** The session extensions of the returns give the following working conclusions.

1. [Current and transport](notes/current-transport.md) gives a positive logarithmic average of the longitudinal current correlation at **each** persistent failure. If even some continuous mass survives, the disorder mean of the squared displacement must reach at least linear size along a sequence of time scales. Conversely, sublinear growth of its time average would imply full pure point spectrum. A bound by $C T^{5/6}$ would give the requested $D(R)=O(R^{-1/10})$. These upper estimates remain open.
2. [One Fermi cut](notes/nested-cut.md) now reaches the ordinary second moment. Its finiteness at a single energy gives the finite-square pass. At each persistent failure, [the moment truncated at radius $R$](notes/fermi-growth.md) grows at least as fast as $\log R$. The [plateau criterion](notes/second-moment.md) gives the same implication from a different second moment, answering the reverse-inclusion question in [Campaign 6 HALL §3](../campaign6/synthesis/HALL.md) within these drafts. HALL Theorem 6 turns either pass into exponential dynamical localisation nearby.
3. [Quadratic windows](notes/quadratic-clock.md) removes the logarithm from the inverse-square lower bound in [K2 Theorem 8](../campaign6/proofs/K2.md). This works at **each** persistent failure, including a shrinking energy packet, without choosing a resolvent boundary branch.

**Still open.** There is no proof of full pure point spectrum, a positive upper power on the plateau, regularity at zero, exactly four transitions or the rank-four time law. A lower bound on means over quadratic windows leaves the instantaneous scaling conjecture open.

| Question at the benchmark | Strongest working result | First input still needed |
|---|---|---|
| Where can transitions occur? | Three smaller windows, using exterior threshold $3.24$ and inner half-width $.032$ | A pass at zero and control of the number of surviving intervals |
| Does $D(R)\to0$? | Sublinear time-averaged squared displacement, an integrated Fermi tail $o(d^{-2})$, or vanishing length of the surviving sets would each suffice. | Prove at least one of these estimates, including the continuous part |
| Does the predicted plateau force a local singularity? | A matching narrow annulus forces almost-sure divergence of the inverse moment of order $1+2/a$ for every fixed local source | Divergence at order two and reality at the actual centres |
| Does the channel have a common shape at $u=sR^2$? | A countable set of sector resolvent limits would determine continuous profiles under the hypotheses below | Convergence, early-time control, positive independent sectors and the dilation identity |

## The two local obstructions

Take the infinite plane $K=-A_\phi+\lambda V$ at $\phi=2\pi/3$, iid standard Gaussian sites and $\lambda=1/5$. All radii are integer sup radii. Let $p_n(E)$ be the probability that a unit vector on $B_{4n}$ solves $(K-E)f=0$ on $B_{4n-1}$ with core norm on $B_n$ exceeding $1/(1024n)$. Call $E$ a persistent failure if $p_n(E)\ge10^{-8}$ for every $n\ge10^6$. The [smaller-window argument](notes/windows.md) gives at least **one fixed such energy in each of three disjoint windows**. This existence argument uses the marker and MASS. Neither of the next two finite implications needs a Hall change at the energy.

For $r\ge1$ put $I_r=[E-1/r,E+1/r]$, $P_I=\mathbf1_I(K)$ and
$$
 \begin{aligned}
 D_r(I)&=\mathbb E\langle\delta_o,P_I\delta_o\rangle
         -\mathbb E\sum_{x\in B_r}\sum_{a\in I}|P_{\{a\}}(x,o)|^2,\\
 p^I(r,v)&=\mathbb E\|\chi_{B_r^c}e^{-ivK}P_I\delta_o\|^2 .
 \end{aligned}
$$
The first expression includes the entire continuous mass. The second uses hopping time $v$ and a packet with its original spectral weight.

**Plateau.** At every persistent failure and every $r\ge1$ the [one-interval test](notes/second-moment.md) gives
$$
                       D_r(I_r)>2^{-1200}/r^2.
$$
One violation at one radius implies a pass $p_N(E)<10^{-8}$ at an explicit size. Together with [HALL Theorem 6](proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates) this identifies the two closed sets $S=S_{\exp}$ of Campaign 6. Finiteness of $\sum_{d\ge0}(2d+1)D_d(I)$ on some open interval $I$ about $E$ is equivalent to exponential decay of expected spectral total variation on some neighbourhood. The proof pairs two homogeneous solutions in a current crossing an annulus. Only annular events on disjoint site sets are treated as independent. The [first descent](notes/local-plateau.md) contains the weighted filter and the deterministic current bound.

**Time.** For the same points and all $r\ge1$, the [compact-time argument](notes/quadratic-clock.md) gives, for any Borel $I\supset I_r$ including the whole line,
$$
      \frac1H\int_h^{h+H}p^I(r,v)\,dv>\frac{2^{-65543}}{r^2}
         \qquad(h\in\mathbb R,\ H\ge2^{16385}r^2).
$$
A short time integral replaces the inverse at small imaginary parts. If the replacement fails to control propagation, a recursive test forces many disjoint boxes to have large spectral mass at one common resolution. A determinant bound on their union handles correlations. The constants are extremely small in height and large in length. The quadratic length fits inside the previous $e^{12000}r^2$ clock. A [simpler proof](notes/finite-time.md) gives a better height but a power of a logarithm in the length. The [quantile form](notes/quadratic-clock.md#time-quantiles-at-the-same-power-of-the-radius) permits any fixed exceptional fraction of times at a cost in the constants.

**Counting.** Distinct energies separated by more than $2/r$ contribute additively to both lower bounds when the common launch set contains all their $I_r$. For the plateau sum the disjoint spectral intervals. For time sum disjoint integrals over frequency, since the spatially truncated packets need not be orthogonal. In particular an infinite exceptional set forces $r^2D_r(\mathbb R)\to\infty$ and the same divergence for $r^2$ times the **infimum** of the whole-line time means over the displayed windows. It would also force the [Euclidean second moment](notes/quadratic-clock.md#consequence-for-the-euclidean-second-moment) above every fixed multiple of $\log H$ for all but a vanishing fraction of such times. [A14, mt-times](../REVIEW58.md) already gives a logarithmic lower bound with explicit exceptional sets. No infinitude hypothesis is needed in A14.

**Finite alternative.** [Corollary 3](notes/quadratic-clock.md#a-finite-observable-with-a-gap-at-zero) constructs a nonnegative function $Z^{\rm box}(r,E)$ from short time integrals on one open square of radius $2^{16390}r^2$. If regular, $r^2 Z^{\rm box}(r,E)$ tends to zero. At a persistent failure it exceeds $2^{-65538}$ at every $r$. This tests a finite Gaussian expectation. The constant makes direct evaluation impractical.

## Current and mean-square displacement

For the coordinates $X_i$ write $V_i=\mathrm i[K,X_i]$, $Q_\eta=\eta((K-E)^2+\eta^2)^{-1}$ and $\mathcal T(F)=\mathbb E F_{oo}$. The [current test](notes/current-transport.md#statements) uses
$$
 \mathcal C(E,\eta)=\sum_{i=1}^2\mathcal T(V_iQ_\eta V_iQ_\eta)
              =\eta^2\sum_x |x|_2^2\mathbb E|(K-E+i\eta)^{-1}_{xo}|^2 .
$$
Each persistent failure has a strictly positive lower limit of the logarithmic average $\int_{1/z}^1\mathcal C(E,\eta)\,d\eta/\eta$ divided by $\log z$. At a regular point the correlation is $O(\sqrt\eta)$. The positive statement does not require the Hall index to change at this particular energy. It leaves the existence of the individual limit open.

The key count is in [Theorem 1, step 3](notes/current-transport.md#proof-of-theorem-1). A failure at a certain size forces a large inverse block on a distance shell at some height. Varying the initial size gives distinct pairs of spatial scale and height. When heights coincide the spatial shells are disjoint. Keeping the shells until after summation makes the average lower bound independent of the number of sizes.

Write $M_2(s)=\sum_x |x|_2^2\mathbb E|(e^{-isK})_{xo}|^2$ and $I(d)=\int_{\mathbb R}\mathcal B_d(E)\,dE$ for the integrated Fermi tail defined below. [Theorem 2](notes/current-transport.md#proof-of-theorem-2) converts the count into a bound on the length of the surviving energy sets by Plancherel. Either of the following estimates would imply almost sure pure point spectrum and trace-norm convergence of the averaged channel on every fixed trace-class input.
$$
          \frac1T\int_0^T M_2(s)\,ds=o(T),
                     \qquad I(d)=o(d^{-2}).
$$
A saving $\delta>0$ in either power yields $D(R)=O(R^{-\beta})$ for every $0<\beta<\delta$, including the continuous part. The sufficient time estimate $O(T^{5/6})$ for the $1/10$ milestone is an **upper bound still to prove**. If the surviving set has positive length, a sequence of growing $T$ instead forces $M_2(s)\ge c_\alpha T$ outside any prescribed fraction $\alpha>0$ of every interval of length at least $T$, with the constant depending on $\alpha$ and that length of the surviving set. No assertion here fixes an instantaneous scaling function.

## Plateau and spectrum

**Exterior and atomic mass.** The [new exterior estimate](notes/exterior.md) extends [MASS Theorem 7](proofs/MASS.md#theorem-7-a-smaller-uncertified-energy-region-and-an-atomic-sector). At $\phi=2\pi/3$, $\lambda=1/5$, the working bounds are
$$
 \sum_x e^{w|x-y|_1}\mathbb E |G_{xy}(E+i\eta)|^{2/3}\le B_0
 \quad(\eta\ne0)
$$
with $(w,B_0)=(.0002,8200)$ for $|E|\ge3.24$ and $(.001,12000)$ for $|E|\ge3.27$. The two outer tails contain more than $e^{-34.8}$ of the expected launch mass in atoms. This increases the MASS lower bound of $e^{-37.5}$ by a factor $e^{2.7}>10$. The bound remains tiny. The [inner strips](notes/inner.md) and exterior use the tilted Gaussian estimates of [REVIEW58 A4](../REVIEW58.md) within their existing computer-assisted scope.

**Where the mass is.** Put $g=(1+\sqrt3)/2$. The [three remaining closed windows](notes/windows.md#location-and-weight) are
$$
 [-3.24,-g-.032],\quad[-g+.032,g-.032],\quad[g+.032,3.24].
$$
The mean launch mass exceeds $.28$ in each outer interval and $.296$ in the middle, counting both spectral types. Each interval carries a plateau floor of $1/[35000\max(R,2800000)^2]$. Use the earlier, stronger onset of $55000$ in A10 for the total. The new result localises the floor and excludes the complement from the warning sets once $n\ge10^6$.

**Finite information about the plane.** For a Borel set $I$ write $D_R(I)$ for mean site mass in $I$ minus the atom-by-atom squared projection entries in $B_R$ launched at the origin. It counts continuous mass in full. [MASS Theorems 2 and 10](proofs/MASS.md#7-a-finite-lower-approximation-on-every-energy-interval) recover this quantity on the benchmark windows as the supremum of finite lower bounds, even using just an unbounded sequence of truncations. The one-sided errors use a uniform bound on the core of a free-boundary kernel. An upper bound **uniform in those sizes** would transfer with no exponent loss. One tested size cannot certify an upper bound by this argument.

**Where the inverse-square floor goes.** [MASS Proposition 15](proofs/MASS.md#proposition-15-what-the-actual-suspect-energies-must-carry) works in each original window $J_i$ from [REVIEW58 A10](../REVIEW58.md). Write $c_*=1/35000$, $W=5/\sqrt{2\pi}$,
$$
 n(R)=\left\lfloor\frac{R-1}{4\cdot1024^2(\log_8(256WR^2/c_*))^{10/3}}\right\rfloor,
 \qquad I_{i,R}=J_i\cap\{p_{n(R)}\ge10^{-7}\}.
$$
Whenever $n(R)\ge10^6$, $D_R(I_{i,R})\ge7c_*/(8R^2)$. Any continuous mass of that window is carried by the intersection of these sets. If there is none, infinitely many dyadic $R$ have $D_R(I_{i,R})-D_{2R}(I_{i,R})\ge c_*/(2R^2)$. The estimate leaves the widths of these sets uncontrolled. [Propositions 5, 6 and 14](proofs/MASS.md#4-gaussian-shifts-erased-components-and-broad-intervals) explain the difficulty with broad common intervals. The scalar recursion and Gaussian score permit that behaviour even in examples with independent trials. Those examples do not refute the actual contraction.

## Hall transitions

**Open.** At the stated Gaussian benchmark there is still no proof of regularity at zero or of four shrinking covers. A double central change, further exceptional points and extended exceptional components all remain possible. The Hall results supply no unconditional upper power for $D(R)$.

**Single-cut reduction.** Write $P(E)=\mathbf1_{(-\infty,E]}(K)$ for the projection on the entire lower half-line, and $\mathcal B_m(E)$ for the expected squared norm of its origin column outside the square of radius $m$. [HALL Theorems 4, 6 and 7](proofs/HALL.md#3-a-real-space-test-at-a-single-fermi-cut) propose that exponential mean decay at **one cut** is equivalent to exponential dynamical localisation on a **neighbourhood**. The implication from a cut to the finite-square test needs no prior regularity in energy. The return's sufficient tail size is $5\cdot10^{-11}m^{-124}$ at one $m\ge10^{16}$. Its Proposition 11 gives only $128/m$ as a general upper bound.

**The ordinary Fermi second moment.** The [new endpoint proof](notes/nested-cut.md) shows that the finite test passes if
$$
           \mathbb E\sum_x |x|_\infty^2 |P(E)_{xo}|^2<\infty .
$$
Even $\mathcal B_s(E)=o(s^{-2})$ suffices. For each dyadic $R=2^\ell$, $\ell\ge2^{62}$, and $\nu=2^{-2^{58}}$, it suffices to have $s^2\mathcal B_s(E)\le\nu$ throughout the dyadic range $R\le s\le R^5$. Thus at each persistent failure at least one such radius violates the bound in every range. [The sharper growth theorem](notes/fermi-growth.md) counts distinct inverse heights at a fixed spatial scale. It gives
$$
 \liminf_{z\to\infty}
  \frac{\mathbb E\sum_{|x|_\infty\le z}|x|_\infty^2|P(E)_{xo}|^2}
       {\log_2 z}\ \ge\ \nu/1024 .
$$
Thus the moment diverges even with a sitewise divisor $1+\log_2(1+|x|_\infty)$. The Fermi moment uses one half-line projection at one energy. The plateau criterion uses individual atomic projections on a neighbourhood and includes all continuous mass.

The [analytic argument](notes/cut-fourth.md) takes a Gaussian shift decreasing inversely with distance. On the real diameter of a complex shift disk the jump of two logarithms is a smoothed spectral sign. On the arcs the imaginary potential suppresses the distant blocks. A matrix Hilbert transform estimate in the shift coordinate and a fourth moment control the logarithm without a factor growing with the radius. The [geometric argument](notes/nested-cut.md#proof-of-theorem-1) then routes one cutoff around clusters of failed local tests at successive sizes. In the current pairing, the terms with a remainder still have two homogeneous solutions. This allows the previous bound to be applied on the same boundary. These two steps merit independent review.

**When only one radius is available.** [The earlier descent](notes/fermi-descent.md) uses just one expectation. At $r$ with $\ell=\lceil\log_2 r\rceil\ge2^{40}$ it suffices to have
$$
 r^2\mathcal B_r(E)\le 2^{-2^{40}\lceil64\sqrt{\ell\log_2\ell}\rceil}.
$$
Thus $\mathcal B_r(E)=O(r^{-2-\epsilon})$ for some $\epsilon>0$ along **any unbounded sequence** suffices. The endpoint test above requires a range of radii. Neither proof gives a constant inverse-square obstruction for the Fermi tail at every radius.

**Earlier finite-range test.** The [positive-form argument](notes/positive-energy.md) gives a sufficient exponent
$$
 \alpha=(9+\sqrt{17})/4\simeq3.281 .
$$
Fix $|E|\le4$, one integer $\ell\ge128$, $R=2^\ell$, $m=2^{\lfloor\ell/(\alpha-2)\rfloor}$ and $k=(R/m)^2$. If
$$
 \mathcal B_{2^s}(E)\le2^{-650}2^{-\alpha s}s^{-32}
 \quad(\log_2 k\le s\le\ell,\quad s\text{ integral}),
$$
then $p_N(E)<10^{-8}$ for $N=2^{46}\ell^5 R$. Thus decay with any power **strictly greater than $\alpha$** at zero would settle the central pass. At every cut failing the finite test at all sufficiently large sizes the expected squared Fermi column has divergent spatial moment with weight $r^\alpha\lceil\log_2 r\rceil^{32}$. The logarithmic weight matters. This says nothing by itself about the moment of a time-evolved site.

The gain over the [$7/2$ test](notes/adaptive-cutoffs.md) comes from writing the flux through one layer as a pairing of two overlapping pieces of solutions. Cauchy–Schwarz for $|K-E|$ bounds each by a positive quadratic form. Commuting the spectral sign through the cutoff supplies an extra gradient in that form. The older test uses different radii and has smaller fixed losses.

The [two-solution calculation](notes/two-solutions.md) also gives an alternative when information is available at only one radius. Here $\ell_j=\lceil\log_2 j\rceil$, $m\ge10^{16}$ and $N=2^{46}\ell_m^5m\lceil\sqrt k\rceil$.

| What would suffice | Choice of $k$ |
|---|---|
| $\mathcal B_m(E)\le2^{-370}m^{-9/2}\ell_m^{-21}$ at one radius | $k=m$ |
| $\mathcal B_j(E)\le2^{-372}j^{-4}\ell_j^{-21}$ for all integers $k\le j\le m$ | $k=\lceil m^{2/3}\rceil$ |

The proof estimates a solution and a finite inverse on the same boundary layer. The projection tests for distinct tiles share disorder, so it bounds their joint probability by a determinant integral. The adaptive version then makes the cutoff constant on tile pairs with unusually large long entries. The [sixth-power calculation](notes/single-cut.md) gives another proof with a weaker threshold using independent open squares and propagation on positive spectral subspaces.

**Lower bounds at small sizes.** [HALL Theorem 1](proofs/HALL.md#1-a-direct-zero-energy-obstruction-to-small-test-sizes) gives $p_n(0)>0.91$ through $20$ and $>0.16$ through $23$, starting at $4$. The [two-cone calculation](notes/two-cones.md) retains the random core mass and uses independent trials in the two orientations. It excludes even $p_n(E)\le10^{-7}$ throughout $|E|\le1/(7n)$ for $4\le n\le29$ and $|E|\le1/(16n)$ for $n=30$. Its moment margin turns negative at $31$. That sign gives no evidence about the true passing size.

**Width from a hypothetical pass.** If $p_n(0)\le10^{-8}$, [the Gaussian shift calculation](PLAN.md#what-the-central-margin-would-buy) uses checkerboard symmetry and only the active variables to give $p_n(s)<10^{-7}$ for $|s|\le21/[200(8n-1)]$. This interval is wider than the $1/(125n)$ radius obtained by Hölder in HALL. The uniform exponential bounds there then follow conditionally by applying HALL Theorem 6 separately at each such $s$.

**Energy windows.** [HALL Theorem 3](proofs/HALL.md#2-wider-regions-of-exponential-dynamical-localisation) enlarges the inner strip half-width from $.003$ in A4 to $.017$. The [unused terms in the clipping estimate](notes/inner.md) give $.032$ at a slower spatial rate $.00005$ with fractional-moment bound $1200000$. This is a more than tenfold increase in width over A4. [Proposition 1](notes/windows.md#location-and-weight) finds at least one deterministic cut in each smaller window with $p_n(E)>3.5\cdot10^{-7}$ at **every** $n\ge4$. Each such cut violates the upper tail test above. The proof of existence uses the marker and MASS. It does not require the full HALL equivalence.

**Count and scaling.** [HALL Theorems 8–9 and Corollary 10](proofs/HALL.md#6-signed-changes-quantitative-separation-and-the-contrary-case) recover the proposed net signs $+1,-2,+1$, control loss of surviving components and give conditional scalar tightness. A central pass would split the middle change and force **at least** four exceptions. Four shrinking interval covers in addition would exclude further exceptions. A cover rate is a separate hypothesis for the plateau power bound. Weights, linear independence and response rank still need their own arguments.

## Fixed energies and the coherent response

**Three cases.** Delete the origin and put $h=A_\phi(\cdot,o)$, $D=K^{(o)}-e$, $L_\eta=1+\|(D-i\eta)^{-1}h\|^2$. [CHANNEL Theorems 6–8](proofs/CHANNEL.md#2-boundary-values-both-zero-one-tests-and-local-fingerprints) obtain finite complex limits in probability for every fixed resolvent entry. The three possibilities at a deterministic $e$ are

1. $L_0<\infty$ almost surely,
2. $L_0=\infty$ almost surely and $\eta L_\eta\to0$ in probability,
3. $\eta L_\eta\to Y>0$ in probability.

The second case gives the local input for the proposed factorisation. It is equivalent to passing, for each $k\ge2$ at some $m>k^2$, the finite probability test $\widehat{\Pr}\{k<Z_m(e)<m/k\}\ge1-1/k$, with $Z_m$ defined in [Theorem 7](proofs/CHANNEL.md#theorem-7-a-single-finite-size-test-on-compact-energy-sets). At any of the three cases every ordinary local spectral functional exists and is strictly positive on nonzero positive probes. Linear independence at distinct prescribed energies remains open.

**Combining the plateau and boundary tests.** [Pointwise escape](notes/pointwise-escape.md) constructs a lower semicontinuous density with
$$
 \Gamma_R(e)=\lim_{\eta\downarrow0}\frac{\eta}{\pi}\mathbb E
   \|\chi_{B_R^c}G(e+i\eta)\delta_o\|^2,\qquad
 D_R(I)=\int_I\Gamma_R(e)\,de .
$$
At **every prescribed energy** this is a supremum of continuous finite-square lower bounds. In case 1 it decreases to zero as $R$ grows. In cases 2 and 3 it equals the full mean site density $n(e)$ at every fixed radius. A single such energy can still have zero total spectral mass. In case 3, for each $0<\xi<1$ there is $c>0$ such that at all large $R$, every Borel subset $I$ of the band $|E-e|\le c/(2R+1)^2$ has $D_R(I)\ge(1-\xi)n(e)|I|$. This lower bound can include continuous mass. The proof of the pointwise formula requires neither case selection nor the full complex-limit theorem.

**Converse constraint.** [What a plateau annulus forces at its centre](notes/centre-obstruction.md) starts from $D_R(I_R)-D_{mR}(I_R)\ge d b$ along an unbounded sequence, for fixed $m,d$, $b=B R^{-a}$, $0<a<2$, and an interval of length at most $b$ within $O(b)$ of $e$. This follows, in particular, from [CHANNEL (8)](proofs/CHANNEL.md#corollary-5-exponent-restrictions-including-the-equality-case) and positive subsequential scaled mass in that sector. For $p=1+2/a$ it forces
$$
 \limsup_{\delta\downarrow0}\delta^{-p}\mu_v([e-\delta,e+\delta])>0,\quad
 \int |x-e|^{-p}d\mu_v(x)=\infty\quad\text{almost surely}
$$
for each fixed nonzero finite-support deterministic $v$. With the signal at every sufficiently large dyadic radius the integral still diverges with a logarithm in the denominator near $e$. The proof uses a spectral annulus on the deletion and a zero-one argument for powers of the resolvent. For the proposed $a\in[1/3,1/2]$, $p$ runs from seven down to five, leaving the case-1 exclusion at $p=2$ open.

**Time and rank.** [CHANNEL Theorem 21](proofs/CHANNEL.md#8-a-compact-time-test-at-one-energy) gives a logarithm-free $c/R^2$ lower bound on the mean over every time interval of length at least $C R^2$ if even one deterministic energy is in case 3. A narrow annulus as above gives the stronger order $b$ at radius $\lfloor R/4\rfloor$ on that sequence, with no global upper assumed. Neither premise has been obtained from the inverse-square floor alone.

* [Theorems 10–11](proofs/CHANNEL.md#4-a-moving-square-rules-out-jumps-in-time) and [Corollary 22](proofs/CHANNEL.md#9-a-countable-resolvent-test-including-the-early-endpoint) reduce a continuous instantaneous site profile to countably many limits of resolvent integrals and early-time control. The latter corollary assumes tightness within $O_L(R^{-a})$ of finitely many centres in the precise iterated sense of (8). It requires sector limits at all positive integer rates and their decay as the rate grows. It supplies tests for positivity and common dilation.
* [Theorem 14](proofs/CHANNEL.md#theorem-14-sharp-transfer-and-what-replaces-it-in-a-failed-branch) gives a uniform transfer to all fixed probe pairs, including the plateau, under (8) and case 2 at every centre. It does not force four positive independent sectors. A leading Euclidean moment needs additional spatial information.
* [Proposition 15](proofs/CHANNEL.md#proposition-15-a-genuinely-skew-site-and-coherence-experiment) exhibits exact skew at finite radii. For $P=P_o$, $C=-i[K,P]$, the two mixed responses are $p_R'(u)$ and $-p_R'(u)$, nonzero at almost every scaled time simultaneously for all positive integer radii. The skew vanishes at leading order under continuous site scaling, so it leaves the conjectured limiting symmetry intact.

## Next estimates to attack

**First passing size.** At each energy take the first $n\ge10^6$ with $p_n(E)<10^{-7}$. By [Proposition 2](notes/windows.md#a-length-estimate-with-no-loss-in-the-power), it suffices to show that the length still waiting at $N$ tends to zero. A bound $O(N^{-\beta})$ gives $D(R)=O(R^{-\beta})$ without a logarithmic loss. Halving that length between $N$ and $1024N$ for all large sizes on a geometric sequence gives the requested $1/10$. Every intermediate size counts. This argument includes the entire continuous part.

**Finite Fermi columns.** The [new single-radius route](notes/fermi-descent.md#a-finite-sufficient-condition-for-the-global-upper-power) tests one open square at each dyadic radius $r=2^j$. With $F_j$ the expected squared Fermi tail and the explicit square in (9) there, it suffices for the $1/10$ milestone that
$$
      \int_{\mathcal J^\sharp}F_j(E)^{1/100}\,dE=O(r^{-c})
                               \qquad\text{for some }c>3/25 .
$$
The same condition for $\mathcal B_r$ would suffice, and any $c>1/50$ would give a positive plateau power. The proof uses the length of the running intersection of failures. No such input is established.

**Other thresholds.** A second route uses the finite-column thresholds in [equation (5)](notes/windows.md#a-length-estimate-with-no-loss-in-the-power). At size $n_\ell=2^{46}\ell^5 2^\ell$ retain energies that have failed at every tested size through $\ell$. A remaining length $O(2^{-\ell/10}\ell^{-1/2})$ suffices for $1/10$. The [older single-radius test](notes/energy-length.md) would use length $O(m^{-3/20}(\log m)^{-1/2})$ for $m=2^{2j}$ at its own thresholds. Both use the expectation of the squared Fermi tail on a specified open square. No required length upper bound is proved.

For a new attempt on the upper power, start with the two equivalent time averages in [the transport test (6)](notes/current-transport.md#statements). An upper bound with a power saving over linear growth suffices. One can instead control the energy-integrated squared Fermi tail. The current proof gives a direct criterion on the logarithmic average of either quantity in (4), without postulating a power law.

Three further estimates have priority after the returns.

1. For the upper bound, test [MASS Proposition 13](proofs/MASS.md#proposition-13-quantitative-composition-and-exact-missing-inputs) on the **intermediate** initial norms of the forced solution. The small and very large ranges are summable. In parallel one could try to prove a loss of half the surviving energy length per enlargement by $1024$ using (28). This would give $1/10$.
2. At zero, proving $r^2D_r([-1/r,1/r])\le 2^{-1200}$ once, or proving the finite sufficient bound in Corollary 3 above once, would already give the central pass. The exclusions through $30$ limit any direct finite witness. For the Fermi column, the general upper bound is of order $1/r$. An $o(r^{-2})$ bound at zero would now suffice. A sufficiently small column at one radius would also suffice.
3. For the response, try to prove the two inequalities on $Z_m$ at the actual surviving centres separately. The annulus obstruction constrains the lower side but does not settle it. A positive imaginary part would select a different branch. The new quadratic-window lower bound holds across the branches, so its existence alone cannot distinguish them.

## Suggested order for independent review

1. **Start with the argument shared by the two newest results.** Read [nested cutoffs, steps 2–6](notes/nested-cut.md#proof-of-theorem-1) taking its inverse block estimate (4) as a hypothesis. Check the distances in the moving boundary, disjoint supports in the probability induction and the four-term identity in step 4.3. Then [current and transport](notes/current-transport.md) supplies a consequence without needing (4) at all sizes. It uses the geometry by contraposition. Check the summation over distinct pairs before either index is discarded.
2. **Check the Fermi direction separately.** Read [the logarithm argument, steps 1 and 6](notes/cut-log.md#proof), [the fourth-moment estimate](notes/cut-fourth.md) and [the growth bound](notes/fermi-growth.md). The last proof needs control over a sum of inverse heights. A uniform bound on each individual height alone would lose the count. The passage from finite tests to exponential localisation additionally requires [HALL Lemma 5 and Theorem 6](proofs/HALL.md#4-from-one-pass-to-a-regular-interval-with-explicit-rates).
3. **Check the plateau and clock independently.** Start with [the weighted filter and current, steps 1 and 4](notes/local-plateau.md#proof-of-theorem-1). Follow the former into [the plateau criterion](notes/second-moment.md), and the latter through [the finite-time proof](notes/finite-time.md) to [the quadratic clock](notes/quadratic-clock.md). In the last proof the determinant bound applies at one common resolution to each fixed union of supports. No independence of the full-plane resonance tests is used.
4. **Separate existence and location from the local implications.** [The three-window argument](notes/windows.md) uses the strip estimates, the marker, the MASS proofs and the existing A4 enclosures. The direct implications from a persistent failure to the moment, current and time obstructions do not need those computer-assisted enclosures.

These are priorities for a future referee. No independent review of the new arguments has been recorded.

## Checks

Run the following in this directory. These are exact scalar and small matrix checks including a few rounding tests. The centre, positive-form and inner-strip checks use SymPy for the Schur columns, rank-one powers, magnetic-strip flux, spectral sign and clean polynomial identities. They use no disorder samples and cannot certify the operator proofs.

~~~sh
python3 checks/thresholds.py
python3 checks/HALL/verify.py
python3 checks/cone_moments.py
python3 checks/single_cut.py
python3 checks/two_solutions.py
python3 checks/adaptive_cutoffs.py
python3 checks/energy_length.py
python3 checks/MASS/constants.py
python3 checks/pointwise_escape.py
python3 checks/centre_obstruction.py
python3 checks/positive_energy.py
python3 checks/exterior.py
python3 checks/inner.py
python3 checks/windows.py
python3 checks/local_plateau.py
python3 checks/second_moment.py
python3 checks/finite_time.py
python3 checks/quadratic_clock.py
python3 checks/cut_log.py
python3 checks/fermi_endpoint.py
python3 checks/current_transport.py
python3 checks/fermi_growth.py
~~~

The four original [REPORT58 scripts](../scratch58/run.sh) were also rerun, with NumPy, in the parent session. Their output matched [the archive](../scratch58/checks.txt) byte for byte. This checks reproducibility. The qualifications in [REVIEW58 §0](../REVIEW58.md) still apply, including the absence of an independent integer implementation of two enclosures.

~~~sh
(set -eo pipefail && cd ../scratch58 && bash run.sh | diff -u checks.txt -)
~~~
