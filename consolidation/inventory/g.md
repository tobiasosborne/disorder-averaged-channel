# Inventory g: REPORT7 (theory/large_t/REPORT7.md, 183 lines) and REVIEW7 (85 lines)

Title of report: "How far can a fixed fraction of the Anderson plateau be seen?"
Report labels: P = proved in a cited source, D = derivation here, N = numerical check, C = conjecture/judgment. The report says the uniform argument of §3 "is new and has not been separately refereed" (line 15); REVIEW7 nevertheless reviews it and marks it correct. Both statements are recorded.
Conventions of REPORT7: energies E and gaps Delta are in units of sigma; S = sigma T = a/h (a = JT); rho(E) = e^{-E^2/2}/sqrt(2 pi). REVIEW7 did not rerun the strip experiment or bootstraps (REVIEW7 line 19).

## 1. Nodes

#### g-marked-law-identity
- Title: Exact marked-state identity and endpoint measure
- Kind: formula
- Statement: On a finite patch with real orthonormal eigenvectors $u_j$ and $b_j=u_j(o)u_j(x)$, $x\ne o$, let $\Pi=\mathbb E\sum_j b_j^2$ and $d\nu=\Pi^{-1}d\mathbb P(v)\sum_j b_j^2\delta_j$ (marked eigenpair). With $K_C(s)=\sin s/s$ (ordinary window $[0,T]$) or $K_A(s)=1/(1+s^2)$ (window $T^{-1}e^{-t/T}dt$), at every $h,d$: $P^K_T(x)/\Pi=\mathbb E_\nu[1+\sum_{k\ne j}(b_k/b_j)K(S(E_k-E_j))]$ (eq. 2), $S=\sigma T$. Site sets: mixture over landings proportional to their plateaux. The same holds on the pure-point infinite lattice with full eigenspace projectors (absolute summability from $\sum_j|b_j|\le1$ per landing). Eq. (3): delete the two endpoints, $G=(H_D/\sigma-E)^{-1}$, $B_i=hA_{Di}$, $w_i=GB_i$, $a_i=B_i^Tw_i$, $g=hA_{ox}+B_o^Tw_x$, $D(r)=1+r^2+\|w_o+rw_x\|^2$; the unnormalized measure of (2) is $d\mu=d\mathbb P_D\,dE\,dr\,|g|\rho(E+a_o+gr)\rho(E+a_x+g/r)/D(r)$; marked state $(1,r,w_o+rw_x)/\sqrt{D(r)}$. Positive-width alternative in infinite volume: $\eta\int\mathbb E|G^{\rm full}_{xo}(E+i\eta)|^2dE/\pi$, $\eta=1/(2S)$ for the Abel window.
- Source: REPORT7 §1 items 1-2, eqs (2)-(3), lines 31-44.
- Label in the report: Proved input / Derived here ("P/D" for item 1, "P" for item 2).
- Depends on: REPORT5 §1 (marked-state identity; "Referee check REVIEW5"); REPORT2 (10) (endpoint substitution/cavity); REPORT6 (4)-(7a) (resolvent form, "Referee check REVIEW6"). Literature: spectral averaging (not named).
- Referee: Correct as written (REVIEW7 table line 9; §2 lines 45). Referee adds: formula (2) understood where $\Pi>0$; Jacobians $dv_o/dE=D(r)$, $|dv_x/dr|=|g|/r^2$, $b_j^2=r^2/D(r)^2$ in the first substitution; $\eta=1/(2S)$ because squared damping is $e^{-2\eta s}$.
- Checks: Review's auxiliary run (review7_scratch/check.py, check.out) did not test this directly. Report: independent ordinary-disorder diagonalization of 64,000 strips at h=1/21, d=2 (scratch7/direct.py, direct.out) agrees with the marked-sampler plateau (see g-strip-numerics).
- Proof length: about 12 lines (sketch: expand squared amplitude; spectral averaging at root; change of endpoint potentials to $r$).

#### g-companion-reduction
- Title: One-gap (companion) reduction criterion
- Kind: criterion
- Statement: Pick $k_*$ minimizing $b_k/b_j$ over $k\ne j$ (an opposite sign exists since $\sum b_k=0$). Put $Y=\log(h/|E_{k_*}-E_j|)$, $e_j=|1+b_{k_*}/b_j|+\sum_{k\ne j,k_*}|b_k/b_j|$. (2) differs from $\mathbb E_\nu[1-K(e^{\log a-Y})]$ by at most $\mathbb E_\nu e_j$, uniformly in $T$ (triangle inequality, $|K|\le1$). Replacing the smooth test by $\mathbf 1_{Y\le\log a}$ costs at most $\nu\{|Y-\log a|\le m\}+e^{-m}$ ($m>0$), with a factor two on the band for the sinc window (uses $1-K_C(s)\le s^2/6$, $1-K_A(s)\le s^2$, $|K(s)|\le1/s$ for $s\ge1$). On a patch with $N$ vertices a bad set of $\nu$-mass $\beta$ costs at most $\sqrt{N\beta P^K_T/\Pi}$; the discarded smooth test costs at most $2\beta$. A uniform reduction follows e.g. from a vanishing good-set defect and $N\beta\to0$ (solve the quadratic inequality for $\sqrt{P^K_T/\Pi}$). These are sufficient conditions. Small $dh^2\ell^2$ alone supplies neither estimate. Item 4: on good marks the shifted endpoint pencil at $E+gz$ is $M(r)-zI-zW^T(I-gzG)^{-1}W$, $W=(w_o,w_x)$, $M=\begin{pmatrix}r&-1\\-1&1/r\end{pmatrix}$; small $\|W\|$ and $|g|\|G\|$ give a second level with gap near $|g(r+1/r)|$ and $b_{k_*}/b_j$ near $-1$; farther levels can contribute with either sign. The bound on $\kappa=|g|/\sqrt{\det(I+W^*W)}$ bounds an energy integrand, it does not identify a gap distribution under (3). $\nu$ reweights each realization by its sample plateau and then picks a state with probability $\propto b_j^2$; the log-density statistic of a wave packet in the original ensemble (published 1/3) samples a different distribution and gives neither center nor width of $Y$ under $\nu$.
- Source: REPORT7 §1 items 3-4, lines 46-52.
- Label in the report: mixed: item 3 "D", item 4 "P/D".
- Depends on: g-marked-law-identity; REPORT5 (4) (pencil/companion); literature: Mu, Gong and Lemarie, PRL 132, 046301 (the "1/3" for log-density fluctuations).
- Referee: Correct as written (REVIEW7 table line 9; §2 lines 47). Referee derives $X\le2+o(1)+\sqrt{N\beta X}$ with $X=P_T^K/\Pi$ and confirms the distinction between $\nu$-draws and the original ensemble.
- Checks: none specific (analytic).
- Proof length: about 8 lines.

#### g-path-plateau-rate
- Title: Isolated-path plateau bound and transfer rate
- Kind: bound
- Statement: (i) Eq. (4): on the isolated path graph of length $d$ with signed ratios $r_i=\epsilon_ie^{y_i}$, $s_i=\sum_{m\le i}y_m$, density of the marked path measure (before normalization, at fixed marked $E$) is $h^dA(y)\rho(E+hr_1)\prod_{i=1}^{d-1}\rho(E+h/r_i+hr_{i+1})\rho(E+h/r_d)$, $A(y)=e^{s_d}/\sum_{i=0}^de^{2s_i}$; the chain signed resistance formula is $g=h/[u_0u_d\sum_{i=1}^d(u_{i-1}u_i)^{-1}]$. There is no common independent exact step density. (ii) At marked energy 0 the sign sum is exactly $2^d\prod_ie^{-h^2\cosh2y_i}\prod_{i<d}\cosh(h^2e^{y_{i+1}-y_i})$; independent reference step density $f_h(y)=e^{-h^2\cosh2y}/K_0(h^2)$ with variance $v_h=\partial_\alpha^2K_\alpha(h^2)|_{\alpha=0}/[4K_0(h^2)]$, $v_h/\ell^2\to1/3$. (iii) Eq. (5): $\Pi_{\rm path}\ge\frac{3e^{-6\sqrt{dv_h}}}{4(d+1)^{3/2}}\big[\frac{2hK_0(h^2)}{\sqrt{2\pi}}\big]^d$; log of the lower base $=\log(\sqrt{8/\pi}\,h\ell)+(\log2-\gamma)/(2\ell)+O(\ell^{-2})$ using $K_0(h^2)=2\ell+\log2-\gamma+O(h^4(1+\ell))$. (iv) Eq. (5a): with $x=h^2$, $T_{nm}=x^{n+m}K_{|n-m|}(x)/\sqrt{(2n)!(2m)!}$ ($n,m\ge0$), $\lim_{d\to\infty}I_{d,\rm path}(0)^{1/d}=\frac{2h}{\sqrt{2\pi}}\lambda_{\max}(T)$, $\lambda_{\max}(T)=K_0(x)+\frac{\pi^2/8+o(1)}{K_0(x)}$ as $x\downarrow0$ ($I_{d,\rm path}(0)$ = plateau density per unit marked $E$ before the common-energy integral). Also $\Pi_{\rm path}\ge\sqrt{2\pi/(d+1)}\,I_{d,\rm path}(0)$. Adjacent-ratio cancellations raise the log rate relative to the independent reference by $(\pi^2/8+o(1))/K_0(x)^2$. Stated limits: (5) neither evaluates the pressure of (4) nor bounds the full lattice below by the isolated path (lattice amplitudes can cancel); equality of the rates of $I_{d,\rm path}(0)$ and of the energy-integrated path, and a finite-disorder rate formula for the lattice, are not established. Quoted lattice per-step result in the joint window: $-d^{-1}\log\Pi_{\rm axial}=\ell-\log\ell-\log\sqrt{8/\pi}+[\log\ell+2\log d-\log\sqrt{3\pi/8}]/d+O(d^{-2})$ (from g-axial-uniform-window and REPORT2 (13)-(14)).
- Source: REPORT7 §2 items 1-6, eqs (4), (5), (5a), lines 56-93.
- Label in the report: mixed: "P/D" (item 1), "D" (items 2-6).
- Depends on: REPORT2 (3) (path/pivot chart), REPORT5 (5); REPORT2 (13)-(14) (static coefficient); literature: Kolmogorov maximal inequality, modified Bessel function $K_\alpha$ integral representation, Hilbert-Schmidt compactness, Perron-Frobenius type positivity, arcsine series $2\arcsin^2u=\sum(2u)^{2k}/[k^2\binom{2k}{k}]$.
- Referee: Correct as written (REVIEW7 table line 10; §2 lines 49-55). Referee notes: (5) applies to the isolated path only; the lattice per-step expansion follows separately from (6) and REPORT2 (14); equality of the two exponential rates would need an upper bound uniform in energy; $K_0$-dependence and $\gamma$ correction confirmed.
- Checks: Review's run evaluated series and static coefficient (review7_scratch/check.out); no check of (5a) numerically is recorded.
- Proof length: about 25 lines (steps 2-6).

#### g-path-clt-diffusivity
- Title: CLT for zero-energy transfer ensemble
- Kind: theorem
- Statement: In the zero-energy transfer ensemble of g-path-plateau-rate *before* weighting by $A$, at fixed $h>0$, $s_d/\sqrt d$ has a centered Gaussian limit with exact variance $(\log\lambda(u))''|_{u=0}$, where $T(u)_{nm}=x^{n+m}K_{n-m+u/2}(x)/\sqrt{(2n)!(2m)!}$ and $\lambda(u)$ is the continued simple leading eigenvalue; the mgf is $(T(u)^d)_{00}/(T(0)^d)_{00}$. Valid for $|\Re u|\le u_0<1/2$; $\lambda(u)=\lambda(-u)$; variance strictly positive; the mean frequency of zero-to-zero transfers tends to $T_{00}\phi_0^2/\lambda(0)>0$. It includes nearest-step correlations exactly. Not claimed: reinstating $A$ (pins ends, penalizes intermediate maxima) and measuring a splitting; "a CLT before either operation cannot supply their scaling function".
- Source: REPORT7 §2 item 7, lines 95.
- Label in the report: Derived here ("D", "candidate diffusivity").
- Depends on: g-path-plateau-rate (transfer matrix $T$, bounds of step 6 on off-diagonal entries, $c_k^2=O(k^{-3/2})$); standard analytic perturbation theory (Kato, simple isolated eigenvalue).
- Referee: Correct as written (REVIEW7 table line 10; §2 line 57). Referee remarks that the result is for the unweighted zero-energy transfer ensemble, with $A$ and the spectral gap test still to be imposed.
- Checks: none recorded.
- Proof length: about 1 dense paragraph (about 12 lines).

#### g-axial-uniform-window
- Title: Uniform control of axial marked mass
- Kind: theorem
- Statement: Let $D_\ell=\lfloor10^{-3}\log\ell\rfloor$, $M_d=h^d\ell^{d-1}$, $2\le d\le D_\ell$, $0\le\tau=\log(JT)/\ell\le d$. For all sufficiently large $\ell$ the absolute errors of the formulas $\overline p_T(d,0)/M_d=C_d(\tau)$ and $\Pi_{(d,0),o}/M_d=C_d(\infty)$ (eq. 6) are each at most $\ell^{-1/10}$. $C_d(\tau)=k_d\times$ (volume in $d-1$ nonnegative heights with pinned zero ends, steps bounded by one, every adjacent sum at most $\tau$), $k_d=2^{d-1}\pi/[(2\pi)^{d/2}\sqrt{d+1}]$. For square escape divide by $4M_d$. Asymptotic with explicit distance window and error power; gives no practical onset value of $\ell$. Intermediate constants: $L=32(d+1)$, $N=(2L+1)^2$, $100^d\le\ell^{0.004606}$, energy cutoff $K_1=4h+\sqrt{4N+40\log\ell}$, margin $\delta=\ell^{-1/4}$ (strip total at most $M_d\ell^{-6/25}$), $\Pi/M_d\le\ell^{1/500}$, $C_d(\infty)\le k_d2^{d-1}\le4^d$, bad mass at most $2\ell^{-6/25}M_d$, bad-row contribution $M_d\ell^{-0.119+o(1)}$, $\log H_d=o(\ell^{1/2})$ with $A_{m+1}=2A_m^2$. For each integer $d$ the pivot volume equals the excursion volume exactly (REPORT5 §2.1). Uncut coefficient asymptotics: $C_d(\infty)\sim\sqrt{3\pi/8}(\sqrt{8/\pi})^dd^{-2}(1-13/(20d)+O(d^{-2}))$. The infinite-volume conclusion transfers via g-marked-law-identity; no operator-norm pole gap in an infinite cavity is asserted.
- Source: REPORT7 §3 (Theorem and steps 1-8), eq. (6), lines 97-130.
- Label in the report: Derived here ("D. Theorem"); item 8 "P/D". The report states (line 15) the uniform argument is new and not separately refereed.
- Depends on: g-marked-law-identity, g-companion-reduction; REPORT2 (5)-(7) (finite-patch comparison, walk tail $D_L$, fractional-moment bound), REPORT2 §5 and §5.1 (pivots), (10)-(11), (13)-(14) (static coefficient, energy tails by widening); REPORT5 §2.1 (identity of pivot volume and excursion volume), REPORT5 §4 (bridge convergence and CDF); REVIEW5 (square summation repair). Literature: Duhamel formula, Cauchy-Schwarz, Weyl inequality.
- Referee: Correct as written for each part (REVIEW7 table lines 3-8; §1 lines 23-41). Referee added details only: $\log H_d=O((d+1)^32^d(1+\ell^{1/4}))$; strips cost at most $\ell^{-1/4}(2e)^d\ell^{o(1)}$; $0.001\log100<0.01$ so $\ell^{-6/25}$ holds; Weyl bracketing and pencil derivative $\preceq-I$ for uniqueness of the crossing.
- Checks: Review run (review7_scratch/check.py, check.out): numerical evaluation of the bridge series and static coefficient, enumeration of path counts to d=8. No numerical test of (6) itself.
- Proof length: about 30 dense lines (steps 1-8).

#### g-joint-limit-ratio
- Title: Escape-to-plateau ratio equals bridge-range CDF
- Kind: theorem
- Statement: Joint limit on the infinite square lattice: $h=J/\sigma\downarrow0$, $\ell=\log(1/h)$, $d\to\infty$ with $d\le10^{-3}\log\ell$, $a=JT\to\infty$; for fixed $\xi>0$ the radius is $R=d-1$, $d=\lfloor[\log a/(\xi\ell)]^2\rfloor$ (centered square, held fixed during the ordinary average on $[0,T]$). Then (eq. 1) $\overline P_R(T)/P_R(\infty)\to F(\sqrt3\xi/2)$, $F(z)=\sum_{j\in\mathbb Z}(1-4j^2z^2)e^{-2j^2z^2}$, and $P_R(\infty)\sim\frac{4\sqrt{3\pi/8}}{\ell d^2}(\sqrt{8/\pi}\,h\ell)^d$. Half plateau at $\xi\simeq1.41276$ (REVIEW7: $z=1.2234880197247818\ldots$, $\xi=1.4127622750767698\ldots$, numerical square prefactor $4.341607527349606\ldots$ as the constant $4\sqrt{3\pi/8}$). Equivalent form: for good marks $Y/\ell=q+O(\log\ell/\ell)$ uniformly, giving the same limiting CDF for $Y/(\ell\sqrt d)$ under the finite-patch mark (3) with argument scaled by $\sqrt3/2$. Caveats stated by the report: the window restriction grows extremely slowly, is a sufficient condition from error estimates, and "no physical crossover is implied at its endpoint".
- Source: REPORT7 Answer paragraph lines 3-15, §3 step 8 lines 130.
- Label in the report: Derived here (D; "P/D" for step 8, using REPORT5 bridge CDF).
- Depends on: g-axial-uniform-window (uniform error (6)); REPORT5 §4 (Brownian bridge range CDF, invariance principle, bridge local limit); REPORT2 (13)-(14) (static coefficient). Literature: Brownian-bridge range distribution (Kuiper/Kolmogorov-Smirnov-type series).
- Referee: Correct as written (REVIEW7 table lines 3-4; §1 lines 41). Referee notes the floor constraint gives $\tau/\sqrt d\to\xi$ with $\tau\le d$ eventually.
- Checks: REVIEW7 run solved $F(z)=1/2$ and the prefactor numerically (review7_scratch/check.out).
- Proof length: about 4 lines in the report (reduction to g-axial-uniform-window and the bridge invariance principle).

#### g-shortest-path-additivity
- Title: Additivity over shortest paths; detour and shell counts
- Kind: theorem
- Statement: For fixed $d=|x|_1\ge2$ and $m_x=\binom d{|x_1|}$: leading plateau at a single landing is $m_xC_dM_d$; for the ordinary window and fixed finite $\tau\ge0$ the population is $M_d[m_xC_d(\tau)+o(1)]$ ($h\to0$). Proof uses a limsup per path via maximal-path sectors and a liminf per path via disjoint physical-potential tubes (internal onsite within $1/\ell$ of $E$, off-path farther than $1/\ell$). Paths add in the leading logarithm through disjoint marks; amplitudes are correlated and have cross terms before the limit; no sign-average rule extends the leading coefficient to fixed $h$, $d\to\infty$. Shells: half-plane exterior $x_1\ge d$ has one nearest landing $(d,0)$, strip two, square four, so (6) holds after dividing by $M_d,2M_d,4M_d$; diamond $|x|_1<d$: $4\cdot2^d-4=4(2^d-1)$ landings weighted by $m_x$, escape $(4\,2^d-4)M_d[C_d(\tau)+o_d(1)]$. All times at fixed $h$: $2P_{\rm half}\le P_{\rm square}\le4P_{\rm half}$ (no identification of normalized crossover functions). Detour counts (heuristic, flagged "geometric warning"): exactly $d(d+1)$ vertex-self-avoiding paths of length $d+2$ from $0$ to $(d,0)$; $2d$ plaquette substitutions of a single bond; if every longer route had an independent per-bond weight $w\asymp h\ell$ the first relative correction would be $d(d+1)w^2$ (the signed cavity sum does not justify this weighting); each of $(d,\pm1)$ has $d+1$ shortest paths and the ratio of fixed-distance leading terms to the axial term is $2(d+1)(C_{d+1}/C_d)h\ell$ ("not a transition theorem" at $dh\ell\asymp1$).
- Source: REPORT7 §4 items 1-5, lines 132-142; abstract "Shape" paragraph lines 17.
- Label in the report: Derived here (D, all five items); detour estimate is a stated heuristic weighting.
- Depends on: g-axial-uniform-window (static and time estimates, §3.2, 3.3, 3.5, 3.6 reused); g-marked-law-identity; REPORT2 §5 (leading coefficient). Literature: Fatou lemma, Duhamel.
- Referee: Correct as written for §4.1 (REVIEW7 table line 11; §3 lines 61) and for §4.2-4.4 (table line 12; lines 63-65), §4.5 (table line 13; line 67). Referee remark: its own inequality chain is written "$P_{\rm square}\le4P_{\rm half}\le2P_{\rm square}$", equivalent to the report's. Referee adds that the distance-one plateau uses a separate nearest-neighbour coefficient.
- Checks: Review run enumerated small path counts through d=8, including shortest-path landing multiplicities (review7_scratch/check.out).
- Proof length: about 25 lines (§4.2-4.4) plus about 5 (4.1, 4.5).

#### g-fixed-disorder-bounds
- Title: Fixed-h plateau bounds and crossing times
- Kind: bound
- Statement: Assume the fractional-moment walk sum contracts, in particular $h\le1/17.40$. $K_0=4h+3$ (this $K_0$ is not a Bessel function), $b=3+(K_0+\sqrt{2/\pi})/h$, $M=\|\rho\|_\infty$; choose $l$ with $2K_0MD_{l+1}<1/4$ ($D_j$ the simple-walk tail of REPORT2 §3), $w=1/[4(2l+1)^2]$, $c=w^3/8$. Eq. (7): $cb^{-2d}\le P_{d-1}(\infty)\le[\sqrt{2KMD_d}+\sqrt2e^{-(K-4h)^2/4}]^2$ for any $K>4h$; the upper bound holds at every time. Asymptotic value with relative error $O_{h,C,\delta}(e^{-\delta d})$, $0<\delta<C\theta/2-2\log b$, from the finite-square diagonal-ensemble integral at $L=\lceil Cd\rceil$, $C>4\log b/\theta$. No closed exponential base at fixed $h$; liminf/limsup of $-$log plateau per step lie between $\ell-\log\ell-\log(e\sqrt{2/\pi})+O(1/\ell)$ and $2\ell+2\log(3+\sqrt{2/\pi})+O(h)$ as $h\downarrow0$ after the spatial rates. Times: $T_f(d)$ = first ordinary-window crossing of $fP_{d-1}(\infty)$, $0<f<1$; $\bar P_{d-1}(T)\le4a^{2d}/[(2d+1)(d!)^2]$ for all $a$; $JT_f(d)\ge(d!)^{1/d}b^{-1}[fc(2d+1)/4]^{1/(2d)}$; uniform Cesaro error $O_h((1+\log S)^{13/2}/S)$ so for every $\epsilon>0$, $JT_f(d)\le hb^{2d}d^{13/2+\epsilon}$ for large $d$; hence $\liminf JT_f(d)/d\ge1/(eb)$, $\limsup d^{-1}\log JT_f(d)\le2\log b$. Growing radius: with $S=JT/h$, $d=\lfloor[\log S-(13/2+\epsilon)\log\log S]/(2\log b)\rfloor$, $R=d-1$, then $\overline P_R/P_R(\infty)=1+O_{h,\epsilon}((\log S)^{-\epsilon})$; if $d\to\infty$ and $\limsup JT/d<1/(eb)$ the ratio tends to 0. Not obtained: a radius for a prescribed intermediate fraction $0<f<1$ ("interpolating their radii lacks a justification"). Inter-band interference: REPORT3 energy-cut estimate $(2R+1)^{3/2}/(\sqrt{2\pi}S)$ for one cut; unresolved pairs in the same band remain in (2).
- Source: REPORT7 §5 items 1-3, eq. (7), lines 144-163; abstract lines 15.
- Label in the report: mixed: item 1 "P/D" (spatial bounds proved in REPORT2), items 2-3 "D".
- Depends on: REPORT2 (7)-(9), §3 (walk tail $D_j$), §4.5 (small-$h$ rates), (15) (Cesaro/finite-square time error with $(1+\log S)^{13/2}/S$); REPORT5 (12); REPORT3 (24)-(26) (energy-cut interference bound); REVIEW2 ("referee check"). Literature: Duhamel, Stirling.
- Referee: Correct as written for threshold $h\le1/17.40$ (REVIEW7 table line 14; §4 lines 71-73). Wrong only for the "proposed literal extension to 11.85 with the original REPORT2 walk tail" (table line 15; §4 line 75): the unweighted contraction does not reach 11.85 (directed walks with monotone vertical stretches, REPORT2 §3.8); repair: replace $D_j$ by $D'_j=A_h[4\cdot3^{51}/(1-q)]e^{-\theta j}$ (REPORT4 §3, $q=\mu a(h)<1$, $\theta=-\log q$, $A_h=ch^s/a(h)$ bare first-hop overhead) in (7) and in the choice of $l$, use REPORT4 (5) for plateau truncation, which then yields the first-crossing and growing-radius statements throughout $h\le1/11.85$. NOTE: the extension to 11.85 does not appear in the REPORT7 file read (only 17.40 occurs, lines 15 and 146); the referee seems to review a version or statement not in this file. Flagged as an inconsistency.
- Checks: none numerical. Referee re-derived the Duhamel and Stirling steps.
- Proof length: about 20 lines.

#### g-strip-numerics
- Title: Marked-strip experiment and exponent ambiguity
- Kind: numerics
- Statement: Importance-sampled marked-state experiment on open $(d+3)\times W$ patches ($W=3,5$), energy $E\sim N(0,0.8^2)$, proposals 15% original Gaussian, 20% uniform in $[-h,h]$, 65% symmetric log-uniform absolute detuning between $h$ and 1; ratio proposal $\propto1/D(r)$ with integral $\pi/\sqrt{\det(I+W_{\rm sea}^TW_{\rm sea})}$; full Abel row via $-\sum_{k\ne j}(b_k/b_j)[1-K_A(S\Delta_k)]$. Draws: 4,096 per (h,d), $W=3$, $d=2,\dots,10$; 24,576 each at $h=1/21$, $d=12,14,16,18$; 12,288 for each of three width-five checks. 600 block bootstrap resamplings (blocks of 64). Table of $\log(JT)$ at half Abel-averaged plateau: d=4: 4.65(8) [h=1/100], 2.87(5) [1/21], 2.41(7) [1/12], 2.94(4) [1/21, W=5]; d=8: 10.56(29), 6.70(34), 4.64(52), 6.52(27); d=12: —, 10.35(68), —, 10.42(46). Effective sample size 561 (h=1/21, d=4, W=3), 51 (d=14), 13 (d=16), 1.85 (d=18); 29 and 36 at h=1/12, d=8,10. Max sum-rule residual times $|b_j|$ below $3\times10^{-15}$. Independent ordinary-disorder diagonalization (64,000 strips, h=1/21, d=2): plateau 0.003826(103), Abel fraction 0.502(8) at $\log a=0.448$ versus marked plateau 0.003807(31), half time 0.448(27). Gap medians of $Y$ at h=1/21, W=3, d=4,8,12,14: 2.731(56), 6.78(41), 10.42(80), 10.69(76); finite-d uniform-bridge medians of $Q$: 1.339, 2.488, 3.366, 3.758, so $\ell\cdot$median$(Q)$ = 4.08, 7.58, 10.25, 11.44; mean companion defects at d=4,8: about 0.59, 0.24. Log-log slopes of median $Y$ over d=4,6,8,10: 1.11(5), 1.24(5), 1.06(11) for h=1/100, 1/21, 1/12. Fits $A+Bd^\alpha$ to six medians at h=1/21, d=4,...,14: residual sums 1.14, 1.00, 8.32 for $\alpha=1/3,1/2,1$ (4 dof): the exponent is not determined. Plateau estimates at h=1/21, W=3: $8.42(31)\times10^{-5}$, $1.077(91)\times10^{-7}$, $2.50(35)\times10^{-10}$ at d=4,8,12; log-plateau slopes about 1.67 and 1.52 per site still drift. Neither thermodynamic limit nor arbitrarily fine gap resolution is certified; the d=18 cell is unreliable (one draw dominates).
- Source: REPORT7 abstract table lines 19-27; §6 items 1-4 and figure, lines 165-177.
- Label in the report: Numerics (N).
- Depends on: g-marked-law-identity, g-companion-reduction (sampler uses measure (3) and the Abel row); g-axial-uniform-window and REPORT5 (bridge sampler for comparison medians); literature: none.
- Referee: Correct as written (REVIEW7 table line 16; §5 lines 79-83). Referee did NOT rerun the experiment or bootstraps; read the archived arrays only. Confirmed: draw counts match run.sh; ESS values; last-cell ESS 1.8468079 with 73.49% of weight from one draw; largest weighted sum-rule residual $2.421\times10^{-15}$; residual sums 1.1422 and 1.0030 for $\alpha=1/3,1/2$ (difference about 0.14 over 4 dof); strip data cannot select square-root or cube-root scale; the fit concerns marked gap medians while half times come from the full Abel response.
- Checks: files scratch7/strip.py, scratch7/diagnostics.py, scratch7/diagnostics.out, scratch7/direct.py, scratch7/direct.out, scratch7/bridge_check.py, scratch7/bridge_check.out, scratch7/figure.py, scratch7/run.sh, scratch7/strip_response.png (under theory/large_t/); review in review7_scratch/check.py, check.out.
- Proof length: not applicable (numerical).

#### g-open-conjectures
- Title: Conjectured scaling and proposed benchmark calculation
- Kind: conjecture
- Statement: (a) Subjective odds stated in the abstract: about 45% for a square-root scale AND the bridge-range shape after a disorder-dependent rescaling, at sufficiently small fixed $h$ on the axial lattice; about 10% for a cube-root scale of the median; the rest includes other exponents or a square-root scale with a different shape. These "do not enter (1)". (b) Missing theorem: a limit law under (3) for the full marked spectral row as transverse width and distance grow (a proof via one gap would need a uniform bound on the other spectral weights and a scaling limit for the gap); half-plane is the preferred observable. Working hypothesis: a diffusive log-amplitude bridge on a wider range of distances than the window of g-axial-uniform-window, with renormalized variance and plateau rate; neither this nor a change of exponent at $d\asymp1/(h\ell)$ has been derived. (c) At $\sigma=2.309J$ the proposed first calculation: positive-width whole-lattice endpoint integral on increasing finite squares for the actual $R=10$ escape, both signs of energy, all symmetry classes of landing with multiplicities, whole Abel response and plateau separately, compare signed row (2) to companion prediction; odds stated: better than even for the finite-patch test to discriminate one-pair from multi-level behavior; below 10% that existing absolute walk bounds certify the intermediate-disorder plateau. Outstanding quantitative condition: spatial control of the central band at this disorder.
- Source: REPORT7 lines 27 and 179-183.
- Label in the report: Conjecture (C).
- Depends on: g-path-clt-diffusivity, g-strip-numerics, g-marked-law-identity; REPORT3 (energy-cut bound for deleting inter-band terms), REPORT6 (7)-(7a) (conditional positive-width resolution bound pointwise in the sea).
- Referee: Unproved (REVIEW7 table line 17; §5 line 85): marked-row limit at fixed disorder and controlled one-gap reduction are missing; zero-width spatial control at the benchmark is open; the report presents these as open. Referee adds that at positive fixed width the infinite-volume Abel response is already defined by the resolvent and can be approached by finite patches.
- Checks: none.
- Proof length: not applicable.

## 2. Notation

| symbol | meaning in REPORT7 | where defined | units | note / clash |
|---|---|---|---|---|
| $h$ | $J/\sigma$ | line 3 | dimensionless | matches global |
| $\ell$ | $\log(1/h)$ | line 3 | dimensionless | matches global |
| $a$ | $JT$ | line 3 | dimensionless | clashes with $a_i=B_i^Tw_i$ (line 44), $a_s=h^s\mathbb E|v|^{-s}$ (line 107), and $a(h)$ in REVIEW7 (REPORT4); global: $a=Jt$ with t time, here T window length |
| $S$ | $\sigma T=a/h$ (§1-§4); also $S=JT/h$ (§5.3) | line 29, 159 | dimensionless | same formula; clashes with $S_i=i-\sum_{j\le i}t_j$ (§3.4 line 113) |
| $\tau$ | $\log(JT)/\ell$ | line 99 | dimensionless | matches global; $0\le\tau\le d$ |
| $\xi$ | $\log a/(\ell\sqrt d)$ scaling variable; $\tau/\sqrt d\to\xi$ | lines 3-5 | dimensionless | not in global |
| $d$ | radius parameter: $d=\lfloor[\log a/(\xi\ell)]^2\rfloor$, $R=d-1$; also length of path graph (§2), $|x|_1$ (§4) | lines 3-5, 56, 134 | lattice units | global: $d=\|x-o\|_\infty$ or axial distance; REPORT7 uses sup-norm square of radius $R=d-1$ (consistent), but also graph/Manhattan distance in §4 |
| $R$ | $d-1$, radius of centered square | line 3 | lattice units | matches global |
| $E,\Delta$ | energies/gaps | line 29 | **units of sigma** | global physical energy; explicit deviation. $G=(H_D/\sigma-E)^{-1}$ is in units of $\sigma$ |
| $\rho$ | $e^{-E^2/2}/\sqrt{2\pi}$ | line 29 | | matches global standard Gaussian density |
| $\|\rho\|_\infty$ | $M=1/\sqrt{2\pi}$ | line 146 | | $M$ here equals global $M$; but REPORT7 also uses $M_d=h^d\ell^{d-1}$ and matrix $M(r)$ (line 52) |
| $W$ | strip width (3 or 5, §6); also $W=(w_o,w_x)$ (line 52) | | | clashes with global $W=M/\sigma$ (density bound); not used in the global sense |
| $g$ | endpoint coupling $g=hA_{ox}+B_o^Tw_x$ | line 44 | units of sigma | clashes with global $g$ (iid N(0,1)) |
| $G$ | $(H_D/\sigma-E)^{-1}$ (cavity resolvent) | line 44 | | global $G(z)=(H-z)^{-1}$ physical units; different (deleted endpoints, scaled by $\sigma$) |
| $\nu,\mu$ | marked-eigenpair probability law; unnormalized measure (3) | lines 33, 44 | | not in global |
| $\Pi$ | $\mathbb E\sum_jb_j^2$ | line 33 | | global $\Pi_{xo}=\mathbb E\sum_E|\langle x|P_E|o\rangle|^2$: same object; here also $\Pi_{\rm path}$, $\Pi_{(d,0),o}$ |
| $P^K_T(x)$ | windowed population with kernel $K$; $K_C$ sinc, $K_A$ Abel | line 33 | | global $\bar p_T$ for the Cesaro window; the Abel window $T^{-1}e^{-t/T}dt$ is not in global notation |
| $\overline p_T(d,0)$, $\overline P_R(T)$, $P_R(\infty)$, $P_{d-1}(\infty)$ | Cesaro population at $(d,0)$; square escape and plateau | lines 9, 99, 149 | | match global ($P_R$) |
| $M_d$ | $h^d\ell^{d-1}$ | line 99 | | unit of leading population at distance $d$; clash with $M=\|\rho\|_\infty$ and $M(r)$ |
| $C_d(\tau)$, $C_d(\infty)$ | normalized leading coefficient (volume of pinned excursions with adjacent sums at most $\tau$) | line 105 | | global $C_d$ "strong-disorder coefficient": same; $k_d=2^{d-1}\pi/[(2\pi)^{d/2}\sqrt{d+1}]$ matches global prefactor |
| $F(z)$ | $\sum_{j\in\mathbb Z}(1-4j^2z^2)e^{-2j^2z^2}$, bridge-range CDF | line 11 | | matches global |
| $q$ | $S_n$, last height sum (in $q=\tau$ cut); also $q=(r_1,1/r_1+r_2,\dots)$ (line 64) and $q=\mu a(h)$ in review | lines 113, 64 | | triple clash |
| $Y$ | $\log(h/|E_{k_*}-E_j|)$ | line 46 | | not in global; also $Q$ for bridge median |
| $K$ | kernel $K_C,K_A$; energy cutoff $K>4h$; $K_1$; Bessel $K_\alpha$; $K_0=4h+3$ in §5 | lines 33, 107, 146 | | multiple clashes: $K_0(x)$ Bessel vs $K_0=4h+3$ |
| $D$ | $D(r)=1+r^2+\|w_o+rw_x\|^2$; $D_L$, $D_j$ (walk tails); $D_\ell=\lfloor10^{-3}\log\ell\rfloor$ | lines 44, 99, 107, 146 | | $D$ also subscript for deleted set ($H_D$) |
| $T$ | window length; also transfer matrix $T_{nm}$ (§2) | lines 3, 78 | | clash |
| $A$ | adjacency (global); $A(y)=e^{s_d}/\sum e^{2s_i}$ path weight; $A_0,A_m,A_d$ coefficient envelopes | lines 60, 115 | | clashes |
| $b$ | $b_j=u_j(o)u_j(x)$ (§1); $b=3+(K_0+\sqrt{2/\pi})/h$ (§5) | lines 33, 146 | | clash |
| $c,w,l$ | constants of (7) | line 146 | | $c_s$, $c_k$ also used |
| $x$ | site; also $x=h^2$ in the Bessel matrix | lines 33, 78 | | clash |
| $r$ | endpoint amplitude ratio; $r_i$ path signed ratios | lines 44, 56 | | |
| $v_h$ | variance of reference step $f_h$; $v_h/\ell^2\to1/3$ | line 69 | | |
| $T_f(d)$ | first crossing time of $fP_{d-1}(\infty)$ | line 153 | | |
| $\eta$ | positive imaginary part, $\eta=1/(2S)$ | line 44 | units of sigma | matches global "imaginary part of energy" up to units |
| $\gamma$ | Euler constant; also a path $\gamma$ in §3.3, §4.2 | lines 76, 111 | | clash |

Deviations from global: energies in units of sigma; Abel window; $g$, $W$, $G$, $M$, $a$, $T$, $q$, $K$, $b$, $A$ clash internally or with global; sup-norm radius $R=d-1$ agrees with global but $d$ also denotes path length and Manhattan distance.

## 3. Definitions

- Marked eigenpair law $\nu$: $d\nu=\Pi^{-1}d\mathbb P(v)\sum_jb_j^2\delta_j$ (line 33); reweights by sample plateau, then picks a state with probability $\propto b_j^2$.
- Ordinary (Cesaro) window: average over $[0,T]$, kernel $K_C(s)=\sin s/s$. Abel window: $T^{-1}e^{-t/T}dt$, kernel $K_A(s)=1/(1+s^2)$ (line 33).
- Companion index $k_*$: minimizer of $b_k/b_j$ over $k\ne j$; $Y=\log(h/|E_{k_*}-E_j|)$; defect $e_j$ (line 46).
- Marked measure (3) and cavity quantities $G,B_i,w_i,a_i,g,D(r)$ (line 44).
- Square escape $P_R(t)$ for sup-norm square of radius $R=d-1$ (centered, held fixed during the average); half-plane, strip, diamond ($|x|_1<d$) escape (lines 3-5, 142).
- Pivots: $g_*=h^d/\prod_{i=1}^np_i$, $n=d-1$, $p_i=\pm h^{t_i}$; heights $S_i=i-\sum_{j\le i}t_j$, $q=S_n$, $B_{ki}=q+S_i-S_k-S_{k-1}$ (lines 111-113; REPORT2 §5.1 for the chart).
- $C_d(\tau)$: $k_d\times$ volume of $d-1$ nonnegative heights with pinned zero ends, steps bounded by one and every adjacent sum at most $\tau$ (line 105).
- Reference step density $f_h(y)=e^{-h^2\cosh2y}/K_0(h^2)$ (line 69).
- Transfer matrix $T_{nm}$ and tilted $T(u)_{nm}$ (lines 80, 95).
- Good mark: marks off the discarded strips with pole-free pencil, source exponents positive, $g/g_*=1+O(H_dh^\delta)$ (§3.6).
- Marked-strip sampler: open $(d+3)\times W$ patch with spare column; weights divided by proposal (lines 167).
- $T_f(d)$: first ordinary-window crossing time of $fP_{d-1}(\infty)$ (line 153).
- Effective sample size $(\sum w_i)^2/\sum w_i^2$ (line 169).

## 4. Literature cited

| reference as cited | what is used | read or from memory/notes |
|---|---|---|
| Mu, Gong and Lemarie, PRL 132, 046301 (doi 10.1103/PhysRevLett.132.046301) | the published value $1/3$ for fluctuations of the log density of a wave packet; used to say it does not determine $Y$ under $\nu$ | cited via link; REVIEW7 refers to a local literature review (LIT_logtime.md); unclear if read in full |
| REPORT2 (3), (5)-(15), §3, §3.8, §4.5, §5, §5.1, §6 | path/pivot chart, finite-patch comparison, fractional-moment walk bounds, static coefficient asymptotics, spatial plateau bounds, Cesaro error $(1+\log S)^{13/2}/S$ | internal report cross-references (REVIEW2 referee check) |
| REPORT3 (24)-(26) | energy-cut inter-band estimate $(2R+1)^{3/2}/(\sqrt{2\pi}S)$ | internal |
| REPORT4 §§1-3, (5) | replacement walk tail (only in REVIEW7's repair) | internal, via referee |
| REPORT5 §1, §2.1, §4, (2), (4), (5), (12) | marked identity, pivot-excursion volume identity, Brownian-bridge range CDF and invariance principle, companion pencil | internal (REVIEW5; "square summation repair") |
| REPORT6 (4)-(7a) | resolvent form, positive-width resolution bound | internal (REVIEW6) |
| Kolmogorov maximal inequality, Duhamel formula, Weyl inequality, Cauchy-Schwarz, Stirling, Hilbert-Schmidt compactness, analytic perturbation of simple eigenvalues, Brownian-bridge range law, modified Bessel $K_\alpha$ integral representation | standard tools | standard textbook results, no specific reference given |

## 5. Corrections and caveats

Referee (REVIEW7):
- Only one claim marked Wrong: the "proposed literal extension to 11.85 with the original REPORT2 walk tail" in §5 (table line 15; §4 line 75). Correction: the unweighted tail cannot certify 11.85 (directed walks with monotone vertical stretches, REPORT2 §3.8); replace $D_j$ by $D'_j=A_h[4\cdot3^{51}/(1-q)]e^{-\theta j}$ from REPORT4 §3, with REPORT4 (5) for plateau truncation; then first-crossing and growing-radius statements extend to $h\le1/11.85$, with the same $b$, possibly different $c$. The REPORT7 file itself uses $h\le1/17.40$ and contains no 11.85 statement; so the referee comment targets text absent from this version (flag).
- §7: Unproved (open, as the report says).
- All else: Correct as written; the referee supplied additional detail (constants $\xi=1.4127622750767698\ldots$, $z=1.2234880197247818\ldots$, prefactor $4.341607527349606\ldots$; ESS 1.8468079 with 73.49% from one draw; residual sums 1.1422/1.0030).
- The referee did not rerun the strip experiment or bootstraps (line 19). The sampler/diagnostic code and saved arrays were read.

Report's own caveats:
- (1) holds only in the joint limit $h\downarrow0$, $d\le10^{-3}\log\ell$; window grows extremely slowly; sufficient condition from error estimates, no crossover at its endpoint; the uniform argument is new and not separately refereed by the author.
- At fixed $h$ (here $h\le1/17.40$) no radius is given for a specified intermediate fraction; only fraction tending to one and two-sided time bounds.
- Large-distance exponent and scaling function of the averaged population at fixed disorder are open.
- Isolated chain only: (5), (5a), CLT do not bound the full lattice; amplitudes can cancel on the lattice; CLT is before weighting by $A$ and before the spectral gap test; the $1/3$ of the literature concerns a different distribution.
- Companion reduction is a set of sufficient checkable conditions, not proved for the lattice.
- Detour counts are geometric warnings, not a transition theorem; no sign-average rule extends the leading coefficient to fixed $h$, $d\to\infty$.
- $2P_{\rm half}\le P_{\rm square}\le4P_{\rm half}$ does not identify the crossover functions.
- No operator-norm pole gap in an infinite cavity asserted.
- Numerics are on finite strips, W=3,5, sampled support only; d=18 cell unreliable (ESS 1.85); the square-root versus cube-root question is undecided by the data; subjective probabilities (45% and 10%) are judgments and "do not enter (1)".
- Benchmark $\sigma=2.309J$, $R=10$: only a proposed computation; below 10% odds that existing walk bounds certify the plateau.

## 6. One paragraph

REPORT7 proves that, in a very slowly growing window of distances at strong disorder, the time-averaged population outside a centered square, divided by its plateau, converges to the distribution function of the range of a Brownian bridge, with explicit plateau prefactor. Half the plateau is reached at a log time of 1.41276 times the square root of the distance times log(sigma/J). It gives exact formulas for the marked eigenstate measure and a one-gap reduction criterion, a transfer-matrix rate and CLT for an isolated path, additivity over shortest paths, and rigorous fixed-disorder bounds with growing radii. Strip numerics cannot decide between square-root and cube-root scaling. The benchmark disorder remains open.
