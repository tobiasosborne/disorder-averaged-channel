# M04_time_series | Exact disorder-averaged short-time expansions

## 1. Method in one paragraph

For the centre-site initial state and iid uniform disorder, I compute the escape probability in two orders of expansion. The time Taylor series keeps all paths of total degree at most $N$. The interaction-picture series keeps up to $H$ total hops across both branches and averages the diagonal evolution through its local-time characteristic function. Closed-walk enumeration, symmetry and integer polynomial arithmetic give both expansions exact rational coefficients. Arb encloses the evaluated polynomials and the truncation bounds. I fit Padé approximants in $t^2$ and use the exact return moments in a certified Chebyshev re-expansion. The interaction-picture expansion and doubled-path averaging follow the Dyson and influence-functional formalisms. [F. J. Dyson, *The Radiation Theories of Tomonaga, Schwinger, and Feynman* (1949)](https://doi.org/10.1103/PhysRev.75.486), [R. P. Feynman and F. L. Vernon Jr., *The Theory of a General Quantum System Interacting with a Linear Dissipative System* (1963)](https://doi.org/10.1016/0003-4916(63)90068-X), [G. A. Baker Jr. and P. Graves-Morris, *Padé Approximants*, 2nd ed. (1996)](https://www.cambridge.org/core/books/pade-approximants/A98B8DD2AFC0AF094EB6BF96C5C77A06)

## 2. What is computed exactly and what is approximated

Write $H=V+\lambda K$, where $K$ is the negative nearest-neighbour hopping and the target has $\lambda=1$. Joining a $j$-hop forward branch to a reversed $(h-j)$-hop backward branch gives an $h$-step closed walk with a marked split. I sum over splits outside the box for $R>0$. For $R=0$ I compute the return probability and use its complement. Only even $h$ occur because the branches end on the same sublattice. The hopping phase of a pair is $(-1)^{h/2+j}$. Each branch in the interaction picture has a time-ordered simplex with site dwell totals $\tau_x^\pm$. At the integrand level the disorder average is exactly

$$
\prod_x \operatorname{sinc}\!\left(\tfrac W2(\tau_x^+-\tau_x^-)\right),
\qquad \operatorname{sinc}(u)=\frac{\sin u}{u}.
$$

Let $(c_x,d_x)$ count the time gaps spent at $x$ on the two branches. The marked site supplies a gap to each branch. If a site contributes $a,b$ powers of $V$ on the two branches, the number of placements is $g(c_x,a)g(d_x,b)$, where $g(c,a)=\binom{a+c-1}{c-1}$ and $g(0,a)=1_{a=0}$. Averaging $v_x^{a+b}$ gives zero for odd $a+b$ and $(W/2)^{a+b}/(a+b+1)$ otherwise. With $A=\sum_x a_x$, $B=\sum_x b_x$, and $A+B=2k$, the simplex integrals supply $1/[(j+A)!(h-j+B)!]$ after the gap factorials cancel. The residual diagonal phase is $(-1)^{k+A}$, and the monomial is $t^h(Wt/2)^{2k}$. This gives the same coefficients as the direct moments of powers of $H$.

The C++ enumerator uses square-lattice rotations and reflections and groups paths by the multiset of pairs $(c_x,d_x)$. Branch exchange reduces the range of splits to $j\le h/2$. Integer fields store the counts. Hashing only indexes keys and equality tests compare all fields. Free-walk convolution gives the coefficients with zero diagonal insertions. With two insertions, the marked visits must occur at the same site. I contract the closed subwalk between those visits and use free-walk convolution. For higher diagonal orders, FLINT multiplies the local bivariate polynomials over the integers after clearing the uniform-moment denominators. These path computations are in infinite volume.

Taylor keeps $h+2k\le N$. Hopping keeps $h\le H$ and evaluates each influence integral by a diagonal phase series through an even degree $D_h$. The hopping certificates account for both omissions. For Padé I factor the known leading $t^{2(R+1)}$, solve the rational approximation problem in $s=t^2$ exactly, and evaluate the rational function directly.

## 3. Error control

Let $Q$ be the outside projector and $a=4+W/2$. For $n\ge1$, the time derivative of the evolved density is a nested commutator and has trace norm at most $(2a)^n$. Its trace is zero, so shifting $Q$ by $-I/2$ bounds the observable derivative by $(2a)^n/2$. Time reversal makes the probability even in $t$. The absolute remainder after even $N$ is at most $(2at)^{N+2}/[2(N+2)!]$. At $R=0$, the return probability has the positive cosine representation $P_{\rm in}(t)=\int\cos(t\omega)\,d\mu(\omega)$. Here $\mu$ is the disorder average of the difference of two independent spectral draws at the origin for the **same** potential, and $|\omega|\le2a$. Consecutive even cosine Taylor polynomials alternate as upper and lower bounds on the real axis. To see the sign, the difference between the degree-$2m$ polynomial and cosine has second derivative equal to minus the degree-$(2m-2)$ difference and vanishes at zero with its first derivative. The first omitted term is bounded by $(2a)^2\mu_N t^{N+2}/(N+2)!$, where $\mu_N=\int\omega^N\,d\mu$ is an exact even moment. This gives a one-sided Taylor enclosure for escape.

For hopping, derivatives in real $\lambda$ can be expanded about each real $\lambda_0$ in the interaction picture of $V+\lambda_0K$. The iterated commutators are bounded by $8^n$ on trace class and the simplex gives $t^n/n!$. Centring the projector and using evenness in $\lambda$ by sublattice conjugation gives the total-hop remainder $(8t)^{H+2}/[2(H+2)!]$, uniformly in $W$. A second bound uses the absolute path weight $B_h(R)=\sum_j C_{h,j}(R)/[j!(h-j)!]$, with $C_{h,j}(R)$ the number of selected splits at total hops $h$. I sum $B_h(R)t^h$ for discarded even orders through 52, then bound the rest by the even part of the exponential series at $8t$ using a geometric tail when its ratio is below one. I use the tighter bound. For $R>0$, starting the tail at $2(R+1)$ bounds the full escape probability independently of disorder.

For a pair of paths at hop order $h$, set $z=\sum_x v_x(\tau_x^+-\tau_x^-)$, so symmetry leaves the disorder mean of $\cos z$. The real cosine remainder is bounded by $|z|^{D_h+2}/(D_h+2)!$. I integrate and average that even power exactly with a positive weight for every path pair. A cheaper bound follows from $\sum_x|\tau_x^+-\tau_x^-|\le2t$ and Jensen's inequality, which gives $\mathbb E|z|^p\le(Wt)^p/(p+1)$. The resulting error contribution is $B_h(R)t^h(Wt)^{D_h+2}/[(D_h+2)!(D_h+3)]$. I use it if the exact absolute moment is unavailable. The same two truncations apply to Taylor by setting $H=N$ and $D_h=N-h$. I take the tighter Taylor remainder. All retained coefficients are exact. Arb encloses their evaluation, the tail formulas, and the endpoints, which are rounded outwards in results.csv. The windows table brackets the crossing of each monotone analytic width budget to $10^{-6}$ in time and checks the outward width at the reported lower end. The grid intervals also use the range $[0,1]$ and the separate locality bound, which can extend the useful range beyond a width budget crossing.

The positive return measure also certifies a re-expansion. Write $z=\omega/(2a)$ and compute the exact averages of $T_{2j}(z)$ from the ordinary moments. Integrate the cosine Chebyshev series, with coefficients $(-1)^j2J_{2j}(2at)$ for $j\ge1$ and $J_0(2at)$ for the constant. Since $|T_j(z)|\le1$, the error after $N$ is at most $2\sum_{k=N+2,N+4,\ldots}(at)^k/k!$. Padé itself has no error guarantee. The positive measure gives a Stieltjes transform $\int(1+s\omega^2)^{-1}d\mu$, whereas the time series for $P_{\rm in}(\sqrt{s})$ has factorial denominators. The absolute coefficients of the latter have $k$-th root tending to zero, which would force a Stieltjes moment measure for these coefficients to be supported at zero. The first nonconstant coefficient rules that out. Optimizing polynomial minorants and majorants of $\cos(t\sqrt{y})$ on $y\in[0,(2a)^2]$ and integrating them against the exact moments would provide another route to a certified interval. The Chebyshev calculation supplies one explicit polynomial envelope.

The bounded generator gives an entire time series. The finite windows here reflect the available degree and the size of the remainders.

## 4. Results

### Independent checks

At $W=0$, the Taylor coefficients agree in exact rational arithmetic with the expansion of $1-[\sum_{|j|\le R}J_j(2t)^2]^2$ through the top degree for each $R$. At five times for each box, both expansions enclose the Arb Bessel result, and the moment Chebyshev expansion does so for $R=0$. The validation table records the approximation errors. Independently counted free paths verify the multiplicity at every enumerated split. The first two diagonal levels of every hop coefficient agree with the separate free-walk contractions, and the leading hop pair is cross-checked against the detuning integral below. For $W>0$ the local reference uses the shared Chebyshev propagation with independent seeds and direct summation of probabilities outside each box within $\Lambda_{24}$. At $t\le4$ the omitted mass beyond $\Lambda_{24}$ is at most $4\exp[-50\log 6+16\sinh(\log 6)]<10^{-18}$. This follows by exponentially weighting one coordinate, whose conjugated hopping has imaginary part of norm at most $2\sinh(\log 6)$, then summing the four one-sided tails. The Monte Carlo standard errors describe sampling precision.

The table gives the raw hopping point, the width of its certified interval, and the Monte Carlo mean with one standard error. The local runs use 1,024 samples per $W$. At $R=10$ and very short times the true escape is much smaller than the binary64 resolution of $1-P_{\rm in}$. The direct outside sum resolves this scale, so I use it for the tiny-probability rows. [Shared benchmark reference](../../reference/reference.csv) and [local reference](reference_check.csv)

| $W$ | $R$ | $t$ | Hop cap | Hopping point | Certified width | Reference mean ± standard error |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.5 | 16 | 0.6552438009 | $5.27\times10^{-8}$ | $0.65525835\pm8.24\times10^{-6}$ |
| 16 | 0 | 0.5 | 16 | 0.4123423529 | $5.27\times10^{-8}$ | $0.41414352\pm0.00266$ |
| 16 | 0 | 1 | 16 | 0.6369753 | 0.02354 | $0.6362322\pm0.00512$ |
| 16 | 3 | 0.5 | 16 | $1.2883474\times10^{-5}$ | $2.62\times10^{-8}$ | $(1.287840\pm0.005227)\times10^{-5}$ |
| 1 | 10 | 0.5 | 28 | $5.742412\times10^{-22}$ | $4.02\times10^{-24}$ | $(5.742418\pm0.000037)\times10^{-22}$, local |
| 16 | 10 | 0.5 | 28 | $3.960695\times10^{-22}$ | $4.022\times10^{-24}$ | $(3.961906\pm0.006815)\times10^{-22}$, local |
| 16 | 10 | 1 | 28 | $5.066179\times10^{-16}$ | $3.076\times10^{-15}$ | $(5.076224\pm0.030775)\times10^{-16}$, local |

For $W=1,R=0,t=2$, the degree-20 Taylor point is $-350.58$ and hopping through 16 gives $-1038.64$, with both certified intervals equal to $[0,1]$. At $W=16,R=10,t=1$, the interval is already wider than the reference probability by a factor of six, despite its small absolute width. Relative accuracy and absolute accuracy separate sharply at large $R$.

At $W=1,R=0,t=1$, the degree-22 moment Chebyshev estimate is $0.993053854$ with deterministic width $3.16\times10^{-8}$. The shared Monte Carlo mean is $0.993096385$ with standard error $2.72\times10^{-5}$. At $W=1,R=10,t=0.5$ the degree-34 Taylor point is $5.74241216\times10^{-22}$ and has interval width $7.21\times10^{-28}$. The order-28 hopping point in the table has a wider certificate at the same parameters.

### Padé beyond the short-time windows

These are raw fits of the remaining function after factoring $t^{2(R+1)}$. The matched coefficients can give a good estimate after the direct Taylor enclosure widens, but the useful range depends on both $W$ and $R$. At $R=10$ the known leading power helps at intermediate times. The available denominator degrees are too low to offset that power as $t\to\infty$.

| $W$ | $R$ | $t$ | Padé degrees | Padé point | Shared reference mean |
|---:|---:|---:|:---:|---:|---:|
| 1 | 0 | 1 | [4/5] | 0.9930601 | 0.9930964 |
| 1 | 0 | 2 | [4/5] | 1.22894 | 0.974268 |
| 16 | 0 | 1 | [4/5] | 0.685455 | 0.636232 |
| 4 | 3 | 1 | [3/3] | 0.00405852 | 0.00405727 |
| 4 | 3 | 2 | [3/3] | −2.06366 | 0.199839 |
| 1 | 10 | 2 | [2/3] | $5.385173\times10^{-9}$ | $5.385187\times10^{-9}$ |
| 1 | 10 | 4 | [2/3] | 0.00295620 | 0.00275105 |
| 1 | 10 | 8 | [2/3] | 16,002.6 | 0.658371 |
| 16 | 10 | 2 | [2/3] | $3.17660\times10^{-10}$ | $5.26573\times10^{-11}$ |

### Strong disorder and repeated hops

At $R=0$, the $h=2$ escape term is $4\mathbb E[2(1-\cos(t\Delta))/\Delta^2]$, with triangular detuning density $(W-|\Delta|)_+/W^2$. Setting $z=Wt$ gives

$$
\mathcal P_2(t,W)=\frac{16}{W^2}\left[z\operatorname{Si}(z)-(1-\cos z)-\gamma-\log z+\operatorname{Ci}(z)\right].
$$

For fixed $t>0$ it is asymptotic to $8\pi t/W$. The leading part at every finite hop order $h=2m+2$ comes from pairs of walks using only one bond. On that bond a branch with $2r+1$ hops contributes the Fourier transform in $\Delta$ of $[\tau(t-\tau)]^r/(r!)^2$ on $[0,t]$, up to a common phase and a factor $i(-1)^r$. Parseval's identity and dominated convergence with the triangular density give

$$
\lim_{W\to\infty}W\mathcal P_{2m+2}(t,W)
=(-1)^m\,\frac{8\pi t^{2m+1}}{(2m+1)(m!)^2}.
$$

For a fixed pair visiting $S\ge3$ sites, the map from the dwell gaps to the differences of site local times has rank $S-1$. Variations on each branch span the zero-sum subspace on its visited sites, and the two supports share the origin. Thus the pushforward of the bounded simplex domain has a bounded density on $S-1$ independent coordinates. Bounding the sinc factors by $\min(1,2/(W|u|))$ and dropping the dependent factor gives $O((1+\log W)^{S-1}/W^{S-1})=o(W^{-1})$ for fixed $t>0$ and fixed path pair. Each additional repeated-bond order is still $O(W^{-1})$ with a nonzero leading constant. The large-$W$ ratio $|\mathcal P_4/\mathcal P_2|$ tends to $t^2/3$, and $\mathcal P_2$ grows linearly for $Wt\gg1$. Taking $t\to\infty$ in a finite hopping truncation does not give a time-independent escape probability.

The table gives the coefficients at $t=0.25$, multiplied by $W$. At $W=128$ the diagonal truncation alone contributes less than $2\times10^{-25}$ absolute error to each term before multiplication by $W$. The single-bond terms approach their fixed-time limits sooner than the full coefficients. For example, nearly 44% of the magnitude at $h=4$ and $W=128$ still comes from paths with three or more sites.

| Total hops | $W\mathcal P_h$, $W=16$ | $W\mathcal P_h$, $W=64$ | $W\mathcal P_h$, $W=128$ | Single bond, $W=128$ | Limit as $W\to\infty$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 3.27468 | 5.19479 | 5.65292 | 5.65292 | 6.28319 |
| 4 | −0.331596 | −0.282288 | −0.219285 | −0.123092 | −0.130900 |
| 6 | 0.0206071 | 0.0110025 | 0.00603773 | 0.00114580 | 0.00122718 |
| 8 | −0.000856113 | −0.000327942 | −0.000126325 | −0.00000563511 | −0.00000608724 |

At $W=16$ and $t=2$, the individual terms of orders 2, 4, 6, 8 are $2.8265$, $-7.0171$, $12.3653$, and $-16.5576$. The exact leading term alone already exceeds one. The certified approximation to each individual term does not control the sum of omitted hop orders at this time.

## 5. Complexity

Before using reflection, the small-box enumerator has $\binom{h}{h/2}^2/4\sim 16^{h/2}/(2\pi h)$ complete walks after fixing the first step, with up to $h/2+1$ splits per walk. Return-to-origin pruning removes impossible prefixes. At $R=10$ a second pruning condition removes prefixes that cannot exit the box and return in the hops remaining. The zero- and two-stay contraction means that Taylor degree $N$ needs full enumeration only through $h=N-4$. For a diagonal degree cap $D$, the integer convolution stores $O(D^2)$ slots per polynomial, with coefficient bit lengths depending on the common denominator and on the number of sites. Each retained signature uses polynomial products, with a bounded prefix cache. Time and disorder enter evaluation through powers of $t$ and $Wt/2$, and increase the necessary orders for a fixed tolerance.

For $22\le h<44$ at $R=10$, a closed walk can exit through only one side. Reflecting the horizontal walk after its first hit of coordinate 11 counts walks crossing that side. After accounting for the four sides and fixing the first step by rotation, the number before the extra reflection symmetry is $\sum_{n\ge22,\,n\,\mathrm{even}}\binom{h}{n}\binom{n}{n/2+11}\binom{h-n}{(h-n)/2}$, where $n\le h$ counts horizontal steps relative to that side. This gives a direct extrapolation for the larger-box enumeration near its first nonzero orders.

For a symmetric norm-based width, the first omitted degree $n$ has scale $z=(8+W)t$ for Taylor or $z=8t$ for hopping. Stirling's formula gives $\log(z^n/n!)\simeq n\log(ez/n)-\tfrac12\log(2\pi n)$. Extending time at fixed accuracy calls for roughly linear growth in the maximum order once $z$ is large. At fixed time, decreasing the tolerance needs enough additional orders that $n\log(n/(ez))\gtrsim\log(1/\varepsilon)$ in this estimate. Raising a small-box hop cap by two multiplies the branching cost by about 14–16 at the observed orders. The required hop order for a nonzero escape term is at least $2(R+1)$, and a larger box enables substantial pruning close to that minimum. Even then the number of near-shortest closed walks grows quickly as detours become available.

For example, the hopping norm bound by itself requires an omitted degree near 100 to certify width $10^{-6}$ at $t=4$. For the diagonal truncation, $p!\ge(p/e)^p$ and $\sum_h B_h(R)t^h\le e^{8t}$ give a sufficient uniform omitted degree $p$ of order $(W+8)t+\log(1/\varepsilon)$. The exact absolute phase moments permit lower degrees in the computed windows.

Run [run.sh](run.sh) in this directory to reproduce the path counts, exact coefficient tables, certified results, windows and reference check. Each compute invocation is single-threaded, runs at nice level 19, and has a 585-second timeout and a virtual-memory cap below 2 GB. The timings are single-thread wall-clock measurements made while other workers were active. The wall time in results.csv is the evaluation cost per point after amortizing coefficient generation.

The exact hopping coefficients through $H=16$ used 95 signatures at $h=8$ and diagonal degree 120 for $R=0$, taking 68.4 s at this degree. The $R=0,h=16$ phase coefficients used 14,663 signatures and took 81.4 s at degree 22, including the first omitted even moment. The corresponding $R=3$ calculation took 34.3 s for 3,845 signatures. For $R=10,h=28$, 1,846 signatures and diagonal degree 24 cost 39.9 s. The local Monte Carlo cross-check took 161 s overall for 5,120 realizations across the five values of $W$. This validation cost is independent of the deterministic method.

The path enumeration reached $h=18$ at $R=0,3$ and $h=30$ at $R=10$. The free-walk contractions then extended the exact Taylor degrees to 22 and 34, respectively.

| Box | Enumerated hop order | Walk representatives | Enumeration wall time |
|---|---:|---:|---:|
| $R=0,3$ | 14 | 1,473,186 | 0.82 s |
| $R=0,3$ | 16 | 20,707,830 | 19.74 s |
| $R=0,3$ | 18 | 295,500,205 | 202.51 s |
| $R=10$ | 26 | 52,975 | 0.054 s |
| $R=10$ | 28 | 5,367,726 | 6.19 s |
| $R=10$ | 30 | 375,530,715 | 259.95 s |

At the throughput of the measured $h=18$ run, the small-box $h=20$ enumeration for Taylor degree 24 would take about 49 minutes alone. The projected $R=10,h=32$ enumeration for degree 36 is approximately four hours at the measured $h=30$ throughput. These extrapolations assume steady throughput per representative and exclude coefficient integration. The measured $R=10,h=30$ integer integration to diagonal degree 4 took 0.56 s, so Taylor at the tested maximum is limited by counting the walks.

## 6. Trustable regime

For $R=0$, the hopping width targets $10^{-3}$ and $10^{-6}$ hold through $t=0.091735$ and $0.016347$ at $H=2$, and through $0.429649$ and $0.216371$ at $H=8$, for every benchmark $W$. At $H=16$ the $10^{-6}$ window reaches $0.588375$ for every $W$. The $10^{-3}$ window reaches $0.860887$ at $W\le8$ and $0.859958$ at $W=16$. At $R=3$, $H=16$ reaches $0.611254$ for width $10^{-6}$ throughout the grid. At $R=10$, the locality-only bounds already reach $2.272058$ and $1.860666$, respectively. These last windows certify small **absolute** escape, and their width alone does not establish a small relative error.

Increasing the number of hops can make the certificate worse if the diagonal phase degrees stay fixed. For $R=10,W=16$, moving from $H=22$ to $H=28$ shrinks the phase-plus-hop $10^{-3}$ window from $2.233216$ to $2.061343$. The added terms at degree 24 cost more in phase remainder than they save in hop remainder near the window edge. The separately available locality certificate covers both cases.

For $R=0$, the table gives the largest time in the monotone width budgets, rounded down to six decimal places by the bisection. Each cell reports the times for width $10^{-3}$ and $10^{-6}$, in that order. The full windows file covers every even degree and hop cap evaluated for all three boxes.

| $W$ | Taylor $N=22$ | Hopping $H=16$ | Moment Chebyshev $N=22$ |
|---:|---:|---:|---:|
| 1 | 1.183898 / 0.887798 | 0.860887 / 0.588375 | 1.537025 / 1.154243 |
| 2 | 1.156256 / 0.867070 | 0.860887 / 0.588375 | 1.383322 / 1.038818 |
| 4 | 1.075816 / 0.806748 | 0.860887 / 0.588375 | 1.152768 / 0.865682 |
| 8 | 0.876574 / 0.657338 | 0.860887 / 0.588375 | 0.864576 / 0.649261 |
| 16 | 0.599869 / 0.449838 | 0.859958 / 0.588375 | 0.576384 / 0.432841 |

At $R=3$, $N=22$ certifies width $10^{-6}$ through $t=0.830836$ at $W=1$ and $0.493471$ at $W=16$. The relative performance crosses over from Taylor at weak disorder to hopping at strong disorder. At $R=10$, $N=34$ extends the best $10^{-6}$ window at $W=1$ to $1.918928$. At $W=16$ that Taylor width budget reaches $1.363742$ and the locality upper bound extends it to $1.860666$. On the core grid the useful deterministic enclosures are concentrated at $t\le1$ for the smaller boxes and up to $t=2$ for the larger box at width $10^{-3}$.

![Certified time windows versus disorder and approach to the hopping asymptotics](windows_and_scaling.png)

On the right, solid lines include all path pairs, dotted lines restrict them to a single bond, and the dashed line is the fixed-time strong-disorder limit.

## 7. Strengths / weaknesses / failure modes

- Exact static disorder averaging, no sampling variance, no spatial truncation, and deterministic outward error enclosures for short times.
- One coefficient table serves multiple $W$, times and truncation levels. The spectral moment Chebyshev expansion extends the certified return window using the same Taylor data.
- The enumeration cost grows exponentially with hop order. At large $W$, Taylor and return moment windows shrink as the generator's spectral range grows. Hopping has a $W$-uniform norm bound, but evaluation of the diagonal phase imposes an additional numerical degree requirement in $Wt$.
- Physical clipping can turn an uninformative raw point into $[0,1]$. The raw values in those rows expose the breakdown and should be read with their intervals.
- The repeated-bond terms explain why high disorder by itself provides no hierarchy of successive $1/W$ powers. Padé can give poles or values outside the probability range. The expansions here provide no infinite-time estimate.

## 8. Generalisation

The method extends to finite-range hopping on graphs and to other diagonal projectors. For general diagonal observables, a constant shift can tighten the Liouville norm bound. Off-diagonal observables and other initial states admit path sums, with endpoint and parity constraints determined by the observable. For independent on-site distributions, the path average still factorizes by site. The gap polynomial method needs moments and a quantitative tail bound for an unbounded potential. For local interacting many-body systems, bounded local interactions still permit commutator expansions on a growing neighborhood, but the path space and correlated energy increments are much larger. The practical enumeration range measured here is for the single-particle problem.

## 9. Open ideas

- A finite transfer calculation for four or six marked diagonal insertions might extend the exact highest Taylor orders without enumerating all hopping walks. The measured two-insertion contraction supports trying this. Its cost at higher insertion count is open.
- At $R=0$, optimizing one-sided polynomial envelopes for the measured positive gap moments may improve on the fixed Chebyshev truncation at particular times. The exact-moment Chebyshev result gives a baseline for testing it.
- An expansion that treats resonant bonds or clusters exactly before expanding in inter-cluster hops could absorb the repeated-bond $W^{-1}$ contributions. This would require new probabilistic control of overlapping resonant clusters and of the long-time limit.

