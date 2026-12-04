# Inventory e: theory/large_t/REPORT.md ("Large-time saddles for the Gaussian square-lattice channel") and REVIEW.md

Source files (project root omitted): theory/large_t/REPORT.md (225 lines), theory/large_t/REVIEW.md (77 lines). Both read completely. "REPORT" = REPORT.md, "REVIEW" = REVIEW.md below (the brief calls them REPORTn/REVIEWn; this is report 1).

Important scope fact: REVIEW is titled "Referee report on the strong-disorder count". It reviews ONLY: claim (3) with §3 steps 1-5, §8.3 (step 3 of the plateau count), §2 steps 1,2,3,5,6, §4 steps 1,2,3, and a few low-order numerical checks. It does NOT review §1, §2 step 4 and step 7, §4 steps 4-5, §5, §6, §7, §8.1, §8.2, §8.4 (the review's "numerical checks" paragraph touches a few §2/§4 examples), §9. All such nodes are "not reviewed".

Labels in the report: P = established result with source, D = derivation here, N = numerical check, C = conjecture or judgment (REPORT line 5). The report writes the launch site as 0 (brief: o) and uses J, sigma explicitly (physical energies; numerics at J=1).

## 1. Nodes

#### e-ko-bridge-saddle
- Title: Exact shifted saddle of the bridge field
- Kind: formula (with one numerical check)
- Statement: After resolving hopping insertions on both branches, with site-indicator difference $h(s)=e_{X(s)}-e_{Y(s)}$ at fractional time $0<s<1$, temporal basis $1,\sqrt2\cos(n\pi s)$, $u=h_0$, $b=\sigma^2t^2$, the independent standard normal bridge amplitudes $\xi_n$ have action $\tfrac12\sum_{n\ge1}|\xi_n|^2-\sqrt b\sum_{n\ge1}\xi_n\cdot h_n+\tfrac b2\int|h|^2$. In a finite projection the unique minimum is $\xi_n^*=\sqrt b\,h_n$ with Hessian $I$; integration around it gives exactly $e^{-b|u|^2/2}$ in the limit (Cameron-Martin translation legitimate since $\sum|h_n|^2<\infty$). Shift of the bridge: $z^*(s)=\sqrt b\int_0^s(h(v)-u)dv$, pinned at both ends. Gaussian fluctuations have no higher correction; the normalized fluctuation determinant is one. Histories have different backgrounds; a synchronous pair can have zero shift; no small commutator parameter follows. (b) Truncation: keeping modes through $N$ multiplies the exact path factor by $\exp[-b\sum_{n>N}|h_n|^2/2]$; for fixed distinct interior jump times $s_j$ with jumps $d_j=h(s_j+)-h(s_j-)$: $h_n=-\sqrt2\sum_j d_j\sin(n\pi s_j)/(n\pi)$ and $\sum_{n>N}|h_n|^2=\sum_j|d_j|^2/(\pi^2N)+O_h(N^{-2})$; for separate unit hops $|d_j|^2=2$ (reproduces per-hop factor in PL-13). Remainder depends on inverse separations of jump times and on distances to endpoints; close encounters invalidate a uniform hopping renormalization. No uniform adiabatic gap for the gain/loss evolution. The population formula from this saddle alone is the signed series of §2.
- Source: REPORT §1 items 1-3, lines 15-24
- Label in the report: mixed: item 1 "P/D" (Kurecic-Osborne (20)-(31), supplement (44),(69)-(72), AM-1, PL-7-13 as inputs), item 2 "D", item 3 "N"
- Depends on: (ii) none from other reports; REGISTER entries AM-1, PL-7..PL-13 (project register, not a report); (iii) Kurecic-Osborne arXiv:1809.04341 (path-integral/stochastic-integral method; Cameron-Martin shift)
- Referee: not reviewed (REVIEW does not discuss §1)
- Checks: N (§1.3): two different nine-site routes on an open 13^2 lattice, $N\pi^2\sum_{n>N}|h_n|^2=31.992,\,32.014,\,31.9995$ for $N=1024,8192,131072$ against 32. File: theory/large_t/scratch/geometry.out. Checks a single conditional saddle only.
- Proof length: about 10 lines (items 1-2)

#### e-cone-disintegration
- Title: Exact residence-time disintegration and cone expansion
- Kind: formula (exact reduction) plus asymptotic expansion
- Statement: For nearest-neighbour words $P,Q$ from 0 to $x$ of lengths $m,n$ (dwell intervals $m+1$, $n+1$; $v_i,w_i$ numbers of intervals at site $i$; supports $S_P,S_Q$), the physical term is $(iJt)^m(-iJt)^n$ times $\int \prod\ell_i^{v_i-1}/(v_i-1)!\,\prod\ell'^{w_i-1}_i/(w_i-1)!\;e^{-b|\ell-\ell'|^2/2}$, sign $(-1)^{(m-n)/2}$ by bipartiteness; absolutely summed series bounded by $e^{8a}$ (including landing sites), $a=Jt$. With $S=S_P\cup S_Q$, $k=|S|=r+1$, $C=S_P\cap S_Q$, $c=|C|\ge1$, $E=S\setminus C$, $u=\ell-\ell'$ (zero sum), $u_i^\pm=\max(\pm u_i,0)$, $s=\sum u_i^+=\sum u_i^-$; cone $K$: $u_i\ge0$ on exclusive ket sites, $u_i\le0$ on exclusive bra sites; $\ell=z+u^+$, $\ell'=z+u^-$, $z\ge0$ on $C$, $\sum z=1-s$, Jacobian one on each orthant. Define $B(u;L)=(L-s)^{c-1}\int_{\sum y=1}\prod_{i\in S_P}\frac{[(L-s)y_i+u_i^+]^{v_i-1}}{(v_i-1)!}\prod_{i\in S_Q}\frac{[(L-s)y_i+u_i^-]^{w_i-1}}{(w_i-1)!}dy$ ($y_i=0$ outside $C$; polynomial extension to $s>L$). Then $I_{PQ}=\int_Ke^{-b|u|^2/2}\mathbf1_{s\le1}B(u;1)\,du$ (eq. (1)); the unweighted positive slice at $L$ integrates to $L^{m+n}/(m!n!)$. Saddle: $u=0$; Hessian in $r$ difference coordinates $I+\mathbf 1\mathbf 1^T$, determinant $k$; normal fluctuation standard Gaussian $Z$ on $\sum Z_i=0$. With $e=\sum_{i\in E}(\max(v_i,w_i)-1)$, $d=r+e$ (note $d=c-1+\sum_{i\in E}\max(v_i,w_i)$) the leading and first correction are $\frac{(2\pi)^{r/2}}{\sqrt k}(\sigma t)^{-d}\{\mathbb E[\mathbf1_KB_e(Z)]+\mathbb E[\mathbf1_KB_{e+1}(Z)]/(\sigma t)+O_{P,Q}((\sigma t)^{-2})\}$, $B_j$ the degree-$j$ homogeneous pieces. A physical pair starts at $J^{m+n}t^{m+n-d}\sigma^{-d}$ times its signed constant. For fixed words, integrating every $B_j$ gives exponentially small error ($s\ge1\Rightarrow|u|^2\ge4/k$). Leading homogeneous polynomial: $\prod_E|u_i|^{\max(v_i,w_i)-1}/(\max(v_i,w_i)-1)!$ times $\prod_{i\in C}\binom{v_i+w_i-2}{v_i-1}\big/(c-1+\sum_{i\in C}(v_i+w_i-2))!$. Examples (§2.4): same-support self-avoiding words visiting the same $k$ sites: $B=(1-s)^{k-1}/(k-1)!$, first relative correction $-(k-1)\sqrt{k(k-1)/(2\pi b)}$; shortest words to $(j,l)$, identical pair contributes $\binom{j+l}{j}a^{2(j+l)}I_{PP}$; at $(1,1)$ the two crossing pairs have $r=3,c=2$ and leading cone probability $1/4+\arcsin(1/3)/(2\pi)$, the two identical pairs $r=2,c=3$; ket $0,A,0,A,x$ ($A=(1,0)$) against $0,(0,1),x$ has $r=3,d=4$, negative sign. Disjoint supports would give exponential suppression; populations share both endpoints.
- Source: REPORT §2 items 1-4 and 7 (the N item), lines 26-47, 63
- Label in the report: mixed: items 1 "P/D" (AM-1, AM-3), items 2-4 "D", item 7 "N"
- Depends on: (iii) AM-1, AM-3 (REGISTER entries, interaction-picture word expansion); no other nodes
- Referee: Correct as written for steps 1 (word expansion), 2 (disintegration), 3 (power and first correction) (REVIEW lines 50-56); the examples of step 4 are not reviewed, except that REVIEW lines 72-74 re-check some of them numerically (see Checks)
- Checks: (REPORT §2.7) open 11^2 patch, $x=(1,1)$, enumeration at lengths 2,4,6,8: 2,24,300,3920 words in 2,24,256,2692 classes, max multiplicity discrepancy with (2) zero (theory/large_t/scratch/counts.out). At $t=1,b=9$ analytic Gaussian influence with Sobol integration gave $+0.29057J^4-0.50841J^6$, Gaussian block propagation (16,384 draws) $+0.28902(194),-0.50479(329)$ (0.8 and 1.1 SE). Crossing cone probability 0.30425 vs 0.30409. Removing the physical cutoff changed the normalized integral by 0.02022 at $b=3$, $3.4\cdot10^{-7}$ at $b=20$. Nine-site reordering: scaled first-correction slope 27.047 at $b=10^8$ vs 27.081 (scratch/geometry.out). (REVIEW lines 72-74) referee recomputed: plaquette words $O,A,O,A,X$ and $O,B,X$: $B(u;1)=-0.0116729736$, $B(u;5/4)=0.0536956787$, first-shell positive integral 0.01050194105 below $L^6/(4!2!)=0.07947285970$; 49,152 sampled shell points, four sign patterns; crossing cone probability 0.304086724; $B_1=-s$ moments $-3.325298834$ (Fourier) vs $-3.324607369$ (projected Gaussian); at $b=9$ cubature 0.047717371 and 0.047711337, uncut Fourier 0.047636693. Referee script: theory/large_t/review_scratch/check_review.py.
- Proof length: about 25 lines (items 1-3 of §2 plus REVIEW's step-by-step verification, 15 lines)

#### e-euler-trail-count
- Title: Edge-multiplicity word count and cone-moment quadrature
- Kind: formula
- Statement: (a) For connected finite support containing 0 and $x$, nonnegative integers $k_{ij}$ on oriented nearest-neighbour edges with connected used graph and outdegree-minus-indegree $=\delta_{i0}-\delta_{ix}$; $d_i=\sum_jk_{ij}$, visits $d_i+\delta_{ix}$. The number of words with these counts is $M(k)=\tau_x(k)\prod_i(d_i-1+\delta_{ix})!/\prod_{ij}k_{ij}!$ (eq. (2)), $\tau_x$ the sum over directed spanning trees into $x$ of products of edge multiplicities; zero-step word treated separately. Population count: ordered pairs of such matrices, product of $M$'s, hopping monomial and (1) or its cone expansion. Simplex integrals use $\int\prod y_i^{h_i}dy=\prod h_i!/(c-1+\sum h_i)!$. (b) Cone constants: on an orthant $u_i=s_ix_i$, $x_i>0$, $s_i=\pm1$, the normal mass of a monomial $\prod x_i^{h_i}$ in the dropped-coordinate measure is $\frac1\pi\int_0^\infty\mathrm{Re}\prod_iM_{h_i}(s_iq)\,dq$ with $M_n(q)=\int_0^\infty y^ne^{-y^2/2+iqy}dy$; $M_0=\sqrt{\pi/2}\,e^{-q^2/2}\mathrm{erfc}(-iq/\sqrt2)$, $M_1=1+iqM_0$, $M_n=(n-1)M_{n-2}+iqM_{n-1}$; multiply by $(\sigma t)^{-r-\sum h_i}$. Integrand absolutely integrable for $k\ge2$. High degrees require controlled arithmetic (cancellation).
- Source: REPORT §2 items 5-6, lines 48-62; numerical block lines 65-71
- Label in the report: D (items 5, 6); N for the table (lines 65-71)
- Depends on: e-cone-disintegration (for (1), $B$, $K$)
- Referee: Correct as written, step 5 (edge multiplicities, last-exit tree argument, exhaustion for $x=0$ and $x\ne0$) REVIEW lines 58; step 6 (cone quadrature) REVIEW line 60
- Checks: REPORT lines 65-71: cone-count script coefficients of $a^4,a^6$ for the diagonal displacement, cone vs clipped (tangent Gaussian cubature): $b=9$: 0.290302/0.290451 ($a^4$), $-0.506141/-0.507872$ ($a^6$); $b=144$: 0.0237527/0.0237538, $-0.0203225/-0.0203142$; $b=441$: 0.00796596/0.00796620, $-0.00515148/-0.00514978$. Files: scratch/cone_terms.py, scratch/cone_terms.out. Report says the larger differences at $b=9$ include a genuine clipping effect. REVIEW lines 73: open $5\times5$ square, all edge classes agree with (2) at lengths 2,4,6,8 for return and for landing at $(1,1)$ (4,644 return words and 3,456 open words at length 8).
- Proof length: about 12 lines

#### e-strong-disorder-l1-bound
- Title: Uniform bound for the signed Euler-trail count
- Kind: bound (theorem)
- Statement: Let $\mathcal C_t(x)$ be the edge-pair count (2) with the full integral of $B(u;1)$ over $K$ against the Gaussian, only the indicator $\mathbf 1_{s\le1}$ in (1) deleted (equivalently all homogeneous moments of §2.3 through degree $m+n-r$, polynomials summed as units by pair). For $a=Jt\ge2$ and $\sigma/J\ge21$ the sum is absolutely convergent by pairs and $\sum_x|p_t(x)-\mathcal C_t(x)|\le\frac{e^{-1.64a}}{1-e^{-1.64a/8}}+\frac32\frac{e^{-\beta a}}{1-e^{-\beta a/8}}$, $\beta=24\log(3/e)>2.36$ (eq. (3); referee: $\beta=24(\log3-1)=2.366694928035\ldots$). Consequence: the signed count is bounded in spatial $\ell^1$ ($\|\mathcal C_t\|_1\le1+E(a)$, $E(a)$ right side of (3)); the same absolute error applies to the count summed over any escape set, even $t$-dependent. Proof elements: shell partition $v\le s<v+1/8$, $v=1+j/8$, $L=2v-3/4$ gives $|B(u;1)|\le B(u;L)$ (positive slice mass $L^{m+n}/(m!n!)$); for $h=m+n\le24La$, $k\le25La$, $|u|^2\ge4v^2/k$ and shell sum $\le\exp[8La-2(\sigma/J)^2av^2/(25L)]\le e^{-1.64av}$ ($4^h$ path choices, $\sum1/(m!n!)=2^h/h!$); for $h>24La$ drop the Gaussian, tail $\le\frac32e^{-\beta La}$ (ratio test, $h!\ge(h/e)^h$). Also (§3.3) subtracting from $\mathcal C_t$ the signed polynomial integral on $1<s<9/8$ gives the same bound with numerators starting at $v=9/8$; further shells give a convergent correction prescription; sharp exponent and prefactor unknown. Caveats stated: approximating each pair by its leading moment alone lacks (3); no claim of uniform absolute convergence of the signed count as $t\to\infty$; termwise late-time limits are usually divergent; no complexity bound competitive with diagonalization; whether support-ordering gives a time-uniform tail in support size is open.
- Source: REPORT §3 claim and items 1-3, 5, lines 75-93; summary line 7
- Label in the report: D (a "D/C" for item 5, content and cost)
- Depends on: e-cone-disintegration, e-euler-trail-count
- Referee: Correct as written (REVIEW lines 3, 7-32 for (3), steps 1-2; lines 32 for the $\ell^1$ and escape-set consequences; step 3 REVIEW line 34; step 5 REVIEW line 42 "correct as written for the stated power counting"). Referee note: repeated plaquette walk pair, $h=6,d=4$, grows like $t^2$ at fixed $J,\sigma$. Exchanges justified by Tonelli on nonnegative integrals (REVIEW line 30).
- Checks: REPORT §8.4 (lines 190): positive-shell envelope summed in logs over first 64 shells and many hopping orders: at $Jt=8,\sigma=21J$ the computed part $10^{-111.97}$ vs rigorous ceiling $10^{-5.60}$; at $\sigma=12J$ the capped part $10^{-26.90}$, uncapped envelope exceeded $10^{38}$ (scratch/envelope.out). Referee checked the shell domination numerically (see e-cone-disintegration Checks).
- Proof length: about 12 lines in report; about 25 lines of referee verification

#### e-finite-degree-count
- Title: Finite-degree count with lower disorder threshold
- Kind: bound
- Statement: Keeping total degree $h\le\lceil24a\rceil$ in the cone calculation, for $a\ge2$ one has $k\le25a$ and the shell exponent divided by $a$ is at most $16v-6-2(\sigma/J)^2v^2/25$. At $\sigma/J=12$ this is $-1.52$ at $v=1$ with slope at most $-7.04$ for $v\ge1$. Hence the total error is bounded by $e^{-1.52a}/(1-e^{-7.04a/8})+\tfrac32e^{-\beta a}$, the last term being the physical-order tail (so valid for $\sigma/J\ge12$). Degree grows linearly with $Jt$; it does not truncate the KO bridge expansion. At arbitrary $\sigma>0$ the same growing-order count with the clipped (1) costs only the physical tail. At $\sigma=2.309$ the bound for replacing (1) by uncut cone moments fails. The thresholds are sufficient estimates only (REPORT line 7).
- Source: REPORT §3 item 4, lines 91; summary line 7
- Label in the report: D
- Depends on: e-strong-disorder-l1-bound
- Referee: Correct as written (REVIEW line 3 and step 4, lines 36-40: $k\le\lceil24a\rceil+1\le24a+2\le25a$; value $10-288/25=-1.52$; derivative $16-576v/25\le-7.04$)
- Checks: see e-strong-disorder-l1-bound (envelope check at $\sigma=12J$)
- Proof length: about 6 lines

#### e-tree-current-resummation
- Title: Directed-tree and Bessel-current resummation per support
- Kind: formula
- Statement: Fix a finite connected support $S$ ($k=|S|$) containing 0 and $x$, all sites visited. The exact ket density on the unit simplex of residence fractions $\ell$ is $D_S(\ell)=(ia)^{k-1}\sum_{T\to x}[z^{q_T}]\exp(ia\sum^{\rm oriented}_{i\sim j}\ell_iz_i/z_j)$, $q_T=\delta_0-\delta_x-\mathrm{div}\,T$ (eq. (4)); rewritten (orient each edge once, $z_i\to z_i/\sqrt{\ell_i}$) the coefficient equals $\prod_i\ell_i^{q_i/2}\sum_{\mathrm{div}f=q}\prod_{i\to j}i^{f_{ij}}J_{f_{ij}}(2a\sqrt{\ell_i\ell_j})$, $f$ integer signed edge current, $J_n$ Bessel. It sums all back-and-forth hops along each edge; cycles, repeats, orders and bra partners included; restricting to zero net currents or time-reversed pairs omits terms. Exact countable skeleton description of $p_t$ on the infinite lattice for every finite $t$: sum over ordered supports of $\int D_S(\ell)\overline{D_{S'}(\ell')}e^{-b|\ell-\ell'|^2/2}$. Single-support stability: exact-support amplitude $\sum_{B\subseteq S}(-1)^{|S\setminus B|}(e^{-itH_B})_{x0}$ (Dirichlet restriction, missing-endpoint terms zero) is bounded by $2^{|S|}$ at every time; no all-time absolute sum over lattice animals follows. Angular saddle (§4.4): saddle equations $-2a\sum_{j\sim i}w_{ij}\sin(\theta_i-\theta_j)=q_i$ with $w_{ij}=\sqrt{\ell_i\ell_j}$; aligned configuration a maximum, checkerboard a minimum, mixed ones possibly indefinite or degenerate; reduced Hessian minus twice the rooted weighted Laplacian with weights $w_{ij}\cos(\theta_i-\theta_j)$; normalized angular factor $(2\pi a)^{-(k-1)/2}\exp[ia\phi+i\pi\,\mathrm{sgn}(\phi'')/4]/\sqrt{|\det\phi''|}$; local expansion singular when an occupation vanishes (the faces needed in §2); full Bessel weights avoid this. §4.5: the KO series about the unshifted field is a Taylor expansion in a different interpolation parameter; resumming visits within a support is a different reorganization; existing low-order diagnostics give no verdict on the shifted expansion. Analytic continuation of a Bessel density through a face without correct sign and simplex factors is unjustified.
- Source: REPORT §4 items 1-5, lines 94-113; summary line 8
- Label in the report: D (item 5 "P/D")
- Depends on: e-euler-trail-count (for (2)); e-cone-disintegration (face corrections); (ii) M29 report bench/methods/M29_stochastic_integral/REPORT.md §§2-3 and theory/plans/PLAN_C_resummation_astra.md §2 (cited for item 5 context)
- Referee: Correct as written for steps 1-3 (tree resummation, currents, support sum and inclusion-exclusion), REVIEW lines 62-68. Steps 4 (angular saddle) and 5 (relation to KO series) not reviewed.
- Checks: REPORT §8.4 (line 190): nine-site support with an eight-edge loop and an exit on an 11^2 patch, (4) summed by cycle currents $-5,\ldots,5$ with simplex cubature: fixed-potential amplitude $-0.00009761-0.00104210i$ (randomized cubature SEs 0.00000027, 0.00000020); exact-support inclusion-exclusion $-0.00009733-0.00104223i$ (files scratch/currents.py, scratch/currents.out). REVIEW line 75: induced plaquette at a fixed potential, tree-current density vs exact-support inclusion-exclusion agree to $1.25\times10^{-15}$ (return), $8.67\times10^{-16}$ (opposite corner).
- Proof length: about 14 lines

#### e-growing-square-law
- Title: Rare escape law for growing square
- Kind: theorem (with numerics; derivation labeled D, not refereed)
- Statement: Let $m=R+1$, $A_m=(Jt)^m/m!$, $\delta_m=t^2/m$. At fixed disorder (Gaussian, $\sigma$ fixed) and $0<\delta_m\to\delta<\infty$: $\sum_yp_t(m,y)/A_m^2$ and $P_R(t)/(4A_m^2)\to F(\delta)=e^{-(2J^2+\sigma^2)\delta}\,\mathbb E\,e^{-\delta\,\mathrm{Var}_uh}$ (eq. (5)), with $N$ Poisson of mean $\sigma^2\delta$, times uniform on $[0,1]$, independent transverse momenta $k$ uniform on $[-\pi,\pi]$ in the $N+1$ intervals, $h(u)=-2J\cos k(u)$, $\mathrm{Var}_uh=\int h^2-(\int h)^2$. (Here $F$ is NOT the Brownian-bridge-range distribution of the brief.) Derivation: horizontal words with $l$ backward hops, $c_{m,l}=(Jt)^{2l}m!/[l!(m+l)!]$, comparison error giving $e^{-2J^2\delta}$ in probability; column-by-column pair averaging with transfer $I-\tfrac{\sigma^2}2(a_j^2+c_j^2)I+\sigma^2a_jcP$ ($P$ = site pinching), second Brownian bridge $D_j$ with limit $\sqrt{2\delta}\times$ standard bridge, no-jump factor $e^{-2\sigma^2\delta}$, jump measures $(\sigma^2\delta)^q$; complex saddle $\dot D^*=-2i\delta(h-\int h)$ gives $e^{-\delta\mathrm{Var}_uh}$; corner overlaps divided by $A_m^2$ vanish; four equal half-spaces; Stirling correction $-1/(12m)$ in $1/m!$. Small $\delta$: $\log F=-(2J^2+\sigma^2)\delta-\tfrac23J^2\sigma^2\delta^2+O(\delta^3)$; first relative correction $-(2J^2+\sigma^2)\delta_m+o(\delta_m)$ also holds in the joint limit $t\to\infty,\delta_m\to0$ (for $m\gg t^2$, relative correction $-(2J^2+\sigma^2)t^2/m$). Caveats: the coefficient of the first finite-$m$ correction at fixed nonzero $\delta$ was NOT derived; factorial domination and column expansion deteriorate as $\delta_m\to\infty$; the large parameter is the number of longitudinal visits; measures rare transport well outside the clean front; far beyond the ballistic front.
- Source: REPORT §5 result and items 1-7, lines 115-142; summary line 9; table line 197
- Label in the report: D (items 1-6) and N (item 7); summary "D/N"
- Depends on: (iii) Kurecic-Osborne bridge (the "second Brownian bridge" is said to arise after the KO field has been integrated out, item 4); no other nodes
- Referee: not reviewed
- Checks: (REPORT §5.7, lines 142; summary line 9) diagonal-similarity propagation $i^{-x}e^{\kappa x}$, $\sinh\kappa=m/(2Jt)$, relative test below underflow. $\delta=0.04,0.15,0.4$, $m=128$: $0.7443(19),0.3245(26),0.04505(86)$ vs limits $0.74194,0.31352,0.03941$. At $\sigma=2.309,\delta=0.4$, $F=0.03941(3)$ and one-sided ratios $0.05043(103),0.04505(86),0.04296(72),0.04076(38)$ at $m=64,128,256,512$. Formula omitting transverse variance gives 0.0533, above the $m=512$ result by over 30 SEs. Clean outputs at $m=16,64,128$ agree with exact Bessel tails to $10^{-13}$. Enlarged buffers at $m=64,\delta=0.4$: $0.05174(150)$ vs $0.05043(103)$. $m=256,\delta=0.008$: $0.94361(41)$ vs 0.94282 for (5), 0.94135 for linearization. Report: "finite-volume diagnostic, not a certified error estimate". Files: scratch/tail.py, scratch/tail.out, scratch/extended.out, scratch/buffer.out.
- Proof length: about 28 lines (items 1-6)

#### e-weak-disorder-front
- Title: Weak-disorder error bound and Airy front
- Kind: theorem (not refereed)
- Statement: Setting: $J=1$ in estimates, $t\to\infty$, $\sigma=t^{-\alpha}$, $\alpha<1$. Block error: $\mathbb E\|v_1(s)\|^2\le2\sigma^2\int_0^s(s-u)|K_0(u)|du\le C_J\sigma^2s\log(2+s)$ with $K_0(u)=J_0(2Ju)^2$; $e(s)\le C_J\sigma\sqrt{s\log(2+s)}(1+\sigma s)$; for $s\le1$: $e(s)\le\sigma s$, $\|\mathbb ED_s\|\le C\sigma^2s^2$. Coherent accumulation: $M(s)=\|\mathbb ED_s\|$, $M(2s)\le2M(s)+e(s)^2$, $M(L)\le C_J\sigma^2L\log^2(2+L)$ for $1\le L\le1/\sigma$; $n=\max(1,\lceil\sigma t\rceil)$ blocks give $M(t)\le C_J[\sigma^2t\log^2(2+t)+\sigma^3t^2\log(2+t)]$ (eq. (6)); $\mathbb E\|D_t\phi\|^2\le2M(t)$; absolute population error $\le4M(t)$. Constants $C_J$ not calibrated ("sufficient exponents, with no calibrated numerical constant"). Velocity law: for $R/t\to v\in(0,2J)$, $P_R\to1-[2\arcsin(v/(2J))/\pi]^2$ when $\alpha>2/3$. Airy front: at $m=R+1=2Jt+z(Jt)^{1/3}$, with $I(z)=\int_z^\infty\mathrm{Ai}(u)^2du$: one-sided clean 1D tail $a^{-1/3}I(z)+\tfrac12a^{-2/3}\mathrm{Ai}(z)^2+O(a^{-1})$ and $P_R=4a^{-1/3}I(z)+a^{-2/3}[2\mathrm{Ai}(z)^2-4I(z)^2]+o(a^{-2/3})$ (eq. (7)); (6) proves (7) for $8/9<\alpha<1$; the leading term alone for $\alpha>7/9$. Disorder changes with $t$; does not address kinetic time $t\sim\sigma^{-2}$ or fixed-disorder diffusion. Block error grows at fixed $\sigma$ (table, line 198).
- Source: REPORT §6 items 1-5, lines 144-165; summary line 10; table line 198
- Label in the report: D (items 1-4), N (item 5); summary "D/N"; context entries CH-2, CH-3 (REGISTER)
- Depends on: (iii) CH-2, CH-3 (REGISTER); Airy turning-point expansion of $J_m(2a)$ (standard Bessel asymptotics); no other nodes
- Referee: not reviewed
- Checks: (REPORT §6.5) clean scaled second coefficient at $m=2t$, $t=32,256,8192$: 0.23663, 0.23598, 0.23484 vs $2\mathrm{Ai}(0)^2-4I(0)^2=0.23414$. Open squares of side 69,109,185, $\sigma=t^{-0.97}$, 24 Gaussian draws each: escapes 0.18168(19), 0.13825(5), 0.10551(1) at $t=8,16,32$, differing from clean by $-0.01123,-0.00532,-0.00236$. Tests direction and size only, not sharpness of the exponent in (6). Files: scratch/front.py, scratch/front.out.
- Proof length: about 22 lines

#### e-gap-stationary-phase
- Title: Spectral stationary phase on finite patches
- Kind: theorem (finite-volume; with obstruction statement)
- Statement: On an open square of $M$ sites with ordered eigenvalues $E_i$, real normalized eigenvectors $\psi_i$, $g_{ij}=E_j-E_i$, $w_{ij}=\psi_i(x)\psi_i(0)\psi_j(x)\psi_j(0)$. (7.1) Almost surely simple spectrum; no gap $g_{ij}$ ($i\ne j$) constant; $\nabla g\ne0$ a.e.; coarea gives an $L^1$ signed gap density; Riemann-Lebesgue gives the pointwise ensemble limit $\Pi(x,0)=\mathbb E\sum_i|\psi_i(x)\psi_i(0)|^2$; time-averaging a single fixed finite sample gives the analogous diagonal expression; not uniform in $M$. (7.2) Regular critical points: stationarity iff $\psi_i(v)^2=\psi_j(v)^2$ for all $v$ (Hellmann-Feynman); if $u=\psi_i$ has no zero entries, $\psi_j=Su$ with diagonal sign matrix $S$; $A_c=(A-SAS)/2$ (edges between opposite signs); $A_cu=\lambda u$, $g=2J\lambda$, $V_v=E_i+J(Au)_v/u_v$ (eq. (8)); conversely sign pattern, nonzero $\lambda$, full-support unit vector in the eigenspace and common energy $E_i$ construct a stationary pair where the two eigenvalues are simple; each component of the cut graph must support $\lambda$; no one-to-one identification of spectral saddles with words. (7.3) With $q=\dim\ker(A_c-\lambda I)$, full-support simple stratum has dimension $q$ and codimension $c=M-q\ge M/2$; normal Hessian nonsingular (stationary phase may have both signs); single-energy Hessian $\partial_{vw}E_i=2\sum_{l\ne i}\psi_i(v)\psi_l(v)\psi_i(w)\psi_l(w)/(E_i-E_l)$; with smooth compact cutoff away from degeneracies and nodal points the leading term is $(2\pi/t)^{c/2}e^{2iJ\lambda t+i\pi\,\mathrm{sgn}(H_\perp)/4}\int w_{ij}\rho_\sigma\,dS/\sqrt{|\det H_\perp|}$; first local correction: replace $w'(s,0)$ by $w'(s,0)+i\,\mathrm{tr}(D\partial_y^2w'(s,0))/(2t)$, remainder relative $O(t^{-2})$ or absolute $O(t^{-c/2-2})$; diagonal $i=j$ has exactly constant phase; the first global correction (Fourier transform of the weighted off-diagonal gap density) cannot be read from one regular stratum. (7.5) Caveat/judgment (D/C): nodal eigenvectors or degeneracies are null events but can carry stationary-phase asymptotics; small gradients over extended regions; cutoff derivatives and inverse normal determinants can grow with system size; an infinite-volume plateau rate at benchmark disorder needs control of weights and order of limits; a finite-patch exponent cannot be inserted into a 2D thermodynamic answer.
- Source: REPORT §7 items 1-5, lines 167-183; summary line 10; table line 199
- Label in the report: D (items 1-3), N (item 4), D/C (item 5)
- Depends on: none (other nodes); (iii) Hellmann-Feynman, coarea formula, Riemann-Lebesgue, Morse-Bott stationary phase
- Referee: not reviewed
- Checks: (REPORT §7.4) $10^2$ open square, signs by columns $+,-,-,+,+,-,\ldots$, positive $u$ equal within each of 50 horizontal cut dimers: predicted gap 2 realized as 2.000000, density-gradient residual $7.3\cdot10^{-15}$; Hessian 50 null, 28 negative, 22 positive eigenvalues, smallest nonzero magnitude $1.46\cdot10^{-4}$; normal-direction second difference 1.57660054 vs 1.57660074; random perturbation directional gap derivative 0.0416655543 vs 0.0416655540. "Geometry checks, not a fit to a time exponent." Files: scratch/geometry.py, scratch/geometry.out.
- Proof length: about 20 lines

#### e-cesaro-plateau-count
- Title: Cesaro plateau from finite counts
- Kind: theorem
- Statement: At $\sigma\ge12J$, for a fixed box, take $T\to\infty$ in the average over $T<t<2T$ of the finite count of §3.4 (degree $h\le\lceil24Jt\rceil$). A term of homogeneous degree $j$ in a degree-$h$ pair carries time power $p=h-r-j\ge0$, $j\le h-r$; at total degree $h$ integrate the monomial from $\max(T,(h-1)/(24J))$ to $2T$ (if nonempty) and divide by $T$ (difference of powers divided by $T(p+1)$). The integrated error is exponentially small in $JT$ (for $JT\ge2$ bounded by the §3.4 bound at $a=JT$). For any infinite-volume realization, the spectral measure $\mu_x(E)=\langle x|P_H(E)|0\rangle$ has total variation $\le1$; the window average of $e^{it(E-E')}$ tends to the diagonal indicator and is bounded by one; dominated convergence gives $\sum_E|\langle x|P_{\{E\}}(H)|0\rangle|^2$, which can be averaged over disorder and summed over a fixed finite box. The construction counts the actual infinite-volume Cesaro plateau without exchanging finite-box and infinite-time limits and without assuming pure point spectrum; also valid with continuous spectrum. The same phase argument for $0<t<T$ gives the identical Cesaro plateau. Caveat: a rate for the remaining $T\to\infty$ limit depends on close-gap mass; no instantaneous plateau rate is supplied.
- Source: REPORT §8 item 3, lines 189; summary line 7 (finite version)
- Label in the report: D
- Depends on: e-finite-degree-count (and hence e-strong-disorder-l1-bound); (iii) spectral theorem, dominated convergence
- Referee: Correct as written (REVIEW lines 5, 44-48; "I found no error or missing estimate in the requested steps")
- Checks: none numerical. REVIEW line 77: referee did not approximate the infinite-volume plateau numerically.
- Proof length: about 10 lines

#### e-ko-variance-split-bound
- Title: Fixed-b bound on variance-split bridge series
- Kind: bound (not refereed)
- Statement: Keep $b$ fixed (e.g. $b=3$), $t\to\infty$, $\sigma=\sqrt b/t$. Then the error bound (6) is $O_b(t^{-1}\log^2t)$, small compared with the first correction in (7). The small-bridge series also admits a bound at fixed $b$ independent of hopping time: with the PL-7 parameter $\mu$, measurement sites of PL-10 at dimensionless rate $(1-\mu)b$, static potential of variance $\mu\sigma^2$ expanded by Wick inside ordered flights; $2n$ disorder vertices give time-simplex volume $1/(2n)!$ with $(2n-1)!!$ contractions, so the absolute static sum is at most $\exp(2|\mu|b)$; the measurement sum adds at most $\exp[(|1-\mu|-1+\mathrm{Re}\,\mu)b]$; the sums are entire in $\mu$; on $|\mu|=r>1$ the product is bounded by $e^{4rb}$; Cauchy's estimate bounds the Taylor tail after order $K$ at $\mu=1$ by $e^{4rb}r^{-K}/(r-1)$. Loose majorant for the KO variance-split family, not a series in $Jt$. Norm estimates "can first be made on periodic squares, with constants independent of size, then passed to fixed-time local observables" (stated as the route, not carried out in detail).
- Source: REPORT §8 item 1, lines 187; summary line 11
- Label in the report: D
- Depends on: e-weak-disorder-front (bound (6)); (ii) REGISTER entries CH-2, PL-7, PL-10; theory/plans/PLAN_C_resummation_astra.md
- Referee: not reviewed
- Checks: none specific
- Proof length: about 12 lines

#### e-fixed-box-reference
- Title: Fixed-box Gaussian reference numerics
- Kind: numerics
- Statement: Independent open-square Gaussian samples at $\sigma=2.309$ (J=1 implied), $R=10$, launch at the center. Escape, one sample standard error on the last digits, no finite-size or multiple-testing coverage; each time row for a given side uses the same eigenvectors; last column is the exact diagonal ensemble of each sample averaged over samples. Side 23 (96 draws): $t=4$: 0.0000564(24), $t=16$: 0.0237(13), $t=64$: 0.0636(28), $t=256$: 0.0723(30), $t=1024$: 0.0700(30), diagonal 0.0676(25). Side 33 (64 draws): 0.0000517(31), 0.0393(27), 0.1569(81), 0.224(11), 0.224(11), diag 0.222(10). Side 41 (32 draws): 0.0000546(48), 0.0373(42), 0.1811(131), 0.289(19), 0.306(20), diag 0.300(19). Statement of scope: at late times the size dependence is visible at the scale of the signal; the data do not verify an infinite-volume plateau or an approach exponent; at early times the two larger patches agree within sampling error; no external-boundary certificate. Uniform-disorder numbers of the north star not used as Gaussian data. (The table column header says "Escape" only implicitly: REPORT says "independent open-square Gaussian samples", the table is understood as square escape $P_R$; the report text does not label the column explicitly, so this identification is an inference.)
- Source: REPORT §9, lines 201-215
- Label in the report: N (and N/C for the closing assessment)
- Depends on: none
- Referee: not reviewed
- Checks: scratch/reference.py, scratch/reference.out, plot scratch/plot.py, figure theory/large_t/square_checks.png; single-threaded niced launcher scratch/run_one.sh.
- Proof length: not applicable (numerics)

#### e-benchmark-obstructions
- Title: No overlap at benchmark; stated obstructions
- Kind: obstruction (with conjecture/judgment components)
- Statement: (8.2) The strong-disorder cone theorem needs $Jt\ge2$ and its ratio of scales, where $b$ is already large. For the nine-site example the first relative correction is $27.08/\sqrt b$ and at $b=3$ the direct integral divided by the leading approximation is $2.99\cdot10^{-6}$; direct sampling of the tangent Gaussian there has poor rare-event resolution; so $b$ of a few cannot serve as a universal crossover even for one legal pair; an overlap for the full fixed-$\sigma$ fixed-box population would need independent remainder bounds or explicit signed cancellation; at $\delta>0$ the outer-tail result needs $m\to\infty$. Summary (REPORT lines 11): the weak-disorder front has its own demonstrable overlap (§8.1, e-ko-variance-split-bound). (Judgments, labeled C) roughly 85% odds that the strong-disorder result survives independent proof review as stated; below 20% odds that the present absolute-value estimate reaches $\sigma=2.309$ by constant improvements alone; roughly even odds of finding a substantially smaller sufficient threshold via the signed-shell computation; below 10% odds of extracting the benchmark plateau from a regular energy saddle alone. Table (lines 192-199) lists, per formulation, the obstruction at the benchmark. §3.5 / §4.3: no all-time absolute sum over lattice animals; no uniform absolute tail in animal size.
- Source: REPORT §8 item 2, lines 188; summary line 11; §9 next-calculation, lines 217; table lines 192-199
- Label in the report: D/N (8.2) and C (probabilities)
- Depends on: e-strong-disorder-l1-bound, e-cone-disintegration, e-gap-stationary-phase, e-ko-variance-split-bound
- Referee: not reviewed. (REVIEW line 3 confirms that (3) holds only for $\sigma/J\ge21$ and the finite version for $\ge12$, consistent with the stated non-reach of $\sigma=2.309$.)
- Checks: nine-site example, geometry output (scratch/geometry.out); direct integral/leading approximation $2.99\cdot10^{-6}$ at $b=3$.
- Proof length: about 6 lines

## 2. Notation

Report convention: Z^2 square lattice, launch site written 0 (brief: o), energies carry explicit J and sigma (physical energy; no sigma=1 units); numerical work at J=1 (REPORT line 5). $H=-JA+V$ agrees with brief. Report uses $\mathbb E$ for expectation.

| Symbol | Meaning in this report | Where defined | Units | Clash with brief / elsewhere in report |
|---|---|---|---|---|
| $H=-JA+V$, $V_x\sim N(0,\sigma^2)$ | Anderson Hamiltonian | line 5 | physical | agrees with brief ($V_x=\sigma g_x$) |
| $a=Jt$ | dimensionless time | line 5 | J t | brief: $a=Jt$ also; OK. Also $a_j$ = dwell schedule in §5 (clash, report notes it, line 129); $a=2$ threshold |
| $b=\sigma^2t^2$ | variance parameter of bridge | line 5 | $(\sigma t)^2$ | not in brief |
| $p_t(x)=\mathbb E|\langle x|e^{-itH}|0\rangle|^2$ | population | line 5 | | agrees |
| $P_R=1-\sum_{\|x\|_\infty\le R}p_t(x)$ | square escape | line 5 | | agrees (brief: sup-norm square radius $R$) |
| $R$, $m=R+1$ | radius; longitudinal distance in §5, §6 front | line 117 | | brief $R=d-1$ so $m=d$; also $m$ is the length of word $P$ in §2 (clash) |
| $\ell_i,\ell_i'$ | residence-time fractions at site $i$ (ket, bra) | line 28 | dimensionless | CLASH with brief $\ell=\log(\sigma/J)$; also spatial $\ell^1$ norm |
| $u=\ell-\ell'$; $u_i^\pm$; $s=\sum u^+$ | residence difference, positive/negative parts, cone sum | line 29 | | $u$ also $=h_0$ in §1, and time variable in §4/§5 (e.g. $\mathrm{Var}_uh$, $K_0(u)$); $s$ also fractional time in §1 and block duration in §6 |
| $h(s)$, $h_n$ | indicator difference $e_X-e_Y$ and its modes (§1) | line 17 | | CLASH with brief $h=J/\sigma$; also $h=m+n$ total degree (§3), $h(u)=-2J\cos k(u)$ in §5 |
| $k$ | $|S|=r+1$ number of sites in union support (§2-3); also transverse momentum (§5); $k_{ij}$ edge counts (§2.5) | lines 29, 48, 117 | | CLASH with brief $k_d$ (prefactor) |
| $r$ | $k-1$, number of independent difference coordinates | line 29 | | not in brief |
| $c$, $C$, $E$ | $|C|$, shared sites $S_P\cap S_Q$, exclusive sites | line 29 | | $C_t(x)$ is the count (script C), brief $C_d$ is a coefficient; $E$ also energy eigenvalues $E_i$ in §7, and $\mathbb E$ |
| $d$ | $r+e$, the exponent of $(\sigma t)^{-d}$ | line 40 | | CLASH with brief $d$ = distance |
| $e$ | $\sum_{E}(\max(v_i,w_i)-1)$ | line 40 | | $e_x$ unit vector (§1); $e(s)$ block error (§6) |
| $v_i,w_i$ | numbers of dwell intervals at site $i$ on ket/bra | line 28 | | |
| $B(u;L)$, $K$, $I_{PQ}$ | residence polynomial, cone, scalar integral | lines 31-37 | | |
| $M(k)$, $\tau_x(k)$ | word count; directed spanning-tree sum | line 50 | | CLASH: brief $M=1/\sqrt{2\pi}$; $M$ is also number of sites on a patch in §7, $M(s)=\|\mathbb ED_s\|$ in §6, $M_n(q)$ in §2.6; $\tau$ brief $=\log(JT)/\ell$ |
| $\mathcal C_t(x)$ | signed count (script C) | line 75 | | brief $C_d$ different |
| $\beta=24\log(3/e)$ | exponent constant in (3) | line 80 | | |
| $\rho=\sigma/J$ | used only in REVIEW | REVIEW line 20 | | CLASH with brief $\rho$ = Gaussian density; REPORT uses $\rho_\sigma$ for Gaussian density (line 181) |
| $\delta_m=t^2/m$, $\delta$ | growing-square scaling parameter | line 117 | $J^0$ (t^2/m has units $1/J$ if J restored; report sets J=1 in numerics) | $\delta_{ij}$ Kronecker; $\delta$ as function in §4; not brief's $\delta$ |
| $F(\delta)$ | limit of rescaled square escape/ $A_m^2$ (eq. (5)) | line 122 | | CLASH with brief $F(z)$ = range distribution of Brownian bridge |
| $A_m=(Jt)^m/m!$ | clean factorial scale | line 117 | | $A$ also adjacency; $A_c$ cut graph adjacency (§7); $A=(1,0)$ a site in §2.4 |
| $D_S(\ell)$, $D_j$, $D_s$ | ket density (4); cumulative dwell mismatch (§5); $D_s=U(s)-F(s)$ (§6) | lines 98, 134, 148 | | three different meanings of $D$; also $D$ diagonal matrix of signs in §7.3 |
| $T$ | tree (§4), transverse hopping (§5), averaging window (§8.3) | lines 96, 126, 189 | | brief $T$ = window length; consistent only in §8.3 |
| $P$, $Q$ | nearest-neighbour words (§2); $P$ also site-pinching map (§5) | lines 28, 131 | | brief $P_E$ eigenprojections; $P_R$ escape |
| $\Pi(x,0)=\mathbb E\sum_i|\psi_i(x)\psi_i(0)|^2$ | ensemble diagonal plateau at finite volume | line 169 | | brief $\Pi_{xo}$ similar; finite-volume vs infinite-volume Cesaro plateau (§8.3 gives $\sum_E|\langle x|P_{\{E\}}|0\rangle|^2$) |
| $g_{ij}=E_j-E_i$, $w_{ij}$ | eigenvalue gap, eigenvector weight (§7); $w_{ij}=\sqrt{\ell_i\ell_j}$ in §4.4 | lines 169, 111 | | CLASH with brief $g$ = standard Gaussian; $w_{ij}$ two meanings |
| $S$ | support (§2-4); sign matrix (§7) | lines 29, 170 | | |
| $z$ | simplex shared coordinates $z_i$ (§2); formal variables $z_i$ (§4); scaled Airy variable $z$ (§6) | | | three meanings; $z^*(s)$ bridge shift |
| $\sigma$, $J$ | physical energies | line 5 | physical | consistent |
| $G(z)$, $\eta$, $Q_d$, $V_d(\tau)$, $\tau$, $\bar p_T$, $W$ | not used in this report | | | brief symbols absent; $\tau_x$ means tree sum here |
| $\mu$ | KO variance-split parameter (PL-7) | line 187 | | also spectral measure $\mu_x$ in REVIEW |
| $\kappa$ | diagonal similarity growth, $\sinh\kappa=m/(2Jt)$ | line 142 | | |
| $\lambda$ | eigenvalue of $A_c$, $g=2J\lambda$ | line 171 | | |

Deviations to flag: (i) $\ell$ for residence fractions, $h$ for jump-history vector, $d$ for exponent, $k$ for support size, $F$ for the §5 limit, $M$ for counts, $\rho$ for Gaussian density only as $\rho_\sigma$; (ii) launch site is 0 not $o$; (iii) $m=R+1$ is both a word length (§2) and the longitudinal distance (§5-6).

## 3. Definitions

- Escape probability $P_R$: $1-\sum_{\|x\|_\infty\le R}p_t(x)$, $p_t(x)=\mathbb E|\langle x|e^{-itH}|0\rangle|^2$ (REPORT line 5).
- Residence-time pair / word pair: pair $(P,Q)$ of nearest-neighbour words from 0 to $x$, lengths $m,n$, with $m+1$ and $n+1$ dwell intervals (line 28).
- Support data: $S_P,S_Q$, $S=S_P\cup S_Q$, $k=|S|=r+1$, $C=S_P\cap S_Q$, $c=|C|$, $E=S\setminus C$ (line 29).
- Residence polynomial $B(u;L)$ and its polynomial extension beyond $s>L$ (lines 31-35); cone $K$ (line 29); integral $I_{PQ}$ (eq. (1)).
- Face / subface: boundary strata of the residence simplex on which shared masses vanish; "face polynomial" $B$ (line 8, 46).
- Edge-multiplicity matrix, $M(k)$, $\tau_x(k)$ (eq. (2), line 50-52).
- Signed count $\mathcal C_t(x)$ (line 75): edge-pair count with indicator in (1) deleted, polynomials summed by pair; "clipped" count: with indicator $\mathbf 1_{s\le1}$ retained.
- Shell and shell slice: $v\le s<v+1/8$, $v=1+j/8$, $L=2v-3/4$ (line 84).
- Exact-support amplitude: $\sum_{B\subseteq S}(-1)^{|S\setminus B|}(e^{-itH_B})_{x0}$, $H_B$ Dirichlet restriction (line 110).
- Current $f$: integer signed edge current with $\mathrm{div}f=q$ (line 106).
- Growing square: $m=R+1$, $\delta_m=t^2/m\to\delta$ (line 117); pinching $P$ (line 131).
- Sign-cut graph $A_c=(A-SAS)/2$ (line 171); stationary pair, regular stratum, codimension $c=M-q$ (lines 170-176).
- Block error $D_s=U(s)-F(s)$, $e(s)$, $M(s)=\|\mathbb ED_s\|$ (lines 148-154).
- Airy integral $I(z)=\int_z^\infty\mathrm{Ai}(u)^2du$ (line 160).
- KO bridge quantities: $\xi_n$, $h_n$, shift $z^*(s)$ (lines 17-22).
- Diagonal ensemble: exact diagonal (Cesaro) plateau of each sample averaged over samples (line 203).

## 4. Literature cited

| Reference as cited | What is used | Read or from notes |
|---|---|---|
| Kurecic-Osborne, arXiv:1809.04341 (file ../../refs/Kurecic_Osborne_1809.04341.pdf), (20)-(31), supplement (44), (69)-(72) | Fourier/stochastic-integral shift, bridge action, Cameron-Martin | Supplied paper, local PDF; report says scope was "the supplied paper and local project corpus" (line 225) |
| AM-1, AM-3, PL-7-13, PL-7, PL-10, PL-13, CH-2, CH-3 (../REGISTER.md) | project register entries (word expansion, KO variance split, per-hop factor, kinetic/Cooperon comparison) | project notes |
| Plan C (../plans/PLAN_C_resummation_astra.md) | context for KO series vs resummation | local project note |
| M29 report (../../bench/methods/M29_stochastic_integral/REPORT.md) §§2-3 | existing low-order convergence diagnostics | local project report |
| OWNER_CONTEXT_2026-12-04.md; ../../NORTH_STAR.md | owner's criterion; benchmark certificate | local project files |
| Litdb index/schema (../../litdb/INDEX.md, SCHEMA.md) | entries under kinetic limits, Cooperons, Mott hybridization | local database |
| Standard results: Bessel/Airy turning-point expansion of $J_m(2a)$, Euler-Maclaurin, Stirling, CLT, Hellmann-Feynman, coarea, Riemann-Lebesgue, Morse-Bott stationary phase, spectral theorem | as named in the text | no specific references; from memory |
| Literature gaps listed (line 225): joint local-time density of continuous-time walks, uniform cone extension for signed paired paths, Bessel/Poisson quenched far tail in growing dimension, quantitative 2D kinetic-limit comparison, nodal/near-degenerate gap measures; conductivity/Mott estimates | flagged as UNCHECKED priority checks before any novelty claim | explicitly not done |

## 5. Corrections and caveats

Referee (REVIEW): found NO errors. Every reviewed step is "correct as written" (lines 3, 5, 9, 16, 34, 36, 42, 46, 52, 54, 56, 58, 60, 64, 66, 68). The only content beyond confirmation: (a) the constant $\beta=24(\log3-1)=2.366694928035\ldots$ (REPORT only says $>2.36$); (b) the explicit statement $\|\mathcal C_t\|_1\le1+E(a)$ (REVIEW line 32; also asserted in the report as "bounded in spatial $\ell^1$"); (c) Step 5 remark: repeated plaquette pair has $h=6,d=4$, leading $\propto t^2$. Exact repair: none. The referee did not review §1, §5-§7, §8.1, §8.2, §8.4 beyond fragments, or §9; did not evaluate the high-degree signed count; did not approximate the infinite-volume plateau.

Report's own scope statements and caveats:
- The theorem (3) is for $a\ge2$ and $\sigma/J\ge21$; finite count for $\sigma/J\ge12$; thresholds are sufficient estimates; the bound does not reach $\sigma=2.309$ (below 20% odds by constants alone; line 11). The result is "an asymptotically exact bounded sum at fixed radius; limiting value and efficient evaluation remain open" (line 7).
- Not a uniform absolute convergence statement of the signed count as $t\to\infty$ (line 89); no complexity bound competitive with diagonalization (line 92); no time-uniform tail in support size (line 92, 196).
- No instantaneous plateau rate (line 189); the §8.3 plateau is the Cesaro plateau in a fixed box.
- KO bridge: no uniform adiabatic gap; close jump encounters invalidate a uniform hopping renormalization; the series about the unshifted field is a different expansion; no verdict on the shifted expansion from existing diagnostics (lines 23, 113).
- Face expansions: first correction at fixed order only; sharp exponent/prefactor for exponentially small remainder unknown (line 90). Hopping powers: termwise late-time limits are usually divergent (line 92).
- Growing square (§5): first finite-$m$ correction coefficient at fixed $\delta$ NOT derived; domination deteriorates for $\delta_m\to\infty$; numerical test a finite-volume diagnostic, not certified (lines 141-142). The result concerns rare transport far outside the clean front, with Gaussian disorder only.
- Weak-disorder (§6): constants uncalibrated; disorder varies with $t$ ($\sigma=t^{-\alpha}$); proves (7) only for $8/9<\alpha<1$ (leading term $\alpha>7/9$; velocity law $\alpha>2/3$); not the kinetic regime $t\sim\sigma^{-2}$ nor fixed-disorder diffusion; numerical check tests direction/size only (lines 164-165).
- Spectral (§7): finite patch only, not uniform in the volume $M$; small gaps, nodal strata, and increasing volume preclude a benchmark tail law; the first global correction not readable from one stratum (lines 181, 183).
- §8.2: $b$ of a few cannot be a universal crossover; at fixed disorder the matching overlap is not established; the weak-disorder front has its own overlap only in the scaling $\sigma=\sqrt b/t$.
- §9 numerics: SEs one standard error only, no finite-size or multiple-testing coverage; no infinite-volume plateau or exponent verified; uniform-disorder north-star numbers not used; Gaussian disorder only.
- Open questions to the owner (lines 219-223): preferred target (time-averaged plateau vs instantaneous), where to spend numerics, expected continuum simplification.
- Probabilities in the summary (85%, 20%, 10%, even odds) are judgments (label C), not results.
- Minor inconsistencies noticed: (i) §3.4 says threshold "$\sigma/J=12$" but the summary line 7 says "a finite version uses total degree at most $\lceil24Jt\rceil$ with exponentially small error" at $\sigma\ge12J$: consistent. (ii) §5.1 says the retained bound gives "$e^{-2J^2\delta}$" and §5.3 "$e^{-\sigma^2\delta}$" after combining the extracted exponential $e^{-2\sigma^2\delta}$ with Poisson normalization; the product in (5) is $e^{-(2J^2+\sigma^2)\delta}$: consistent as stated. (iii) The Markdown file links the report's data at "scratch/..." paths; the referee's own script is in review_scratch/. No contradiction between report and review found.

## 6. One paragraph

This report studies the disorder-averaged population of a particle on the square lattice with Gaussian site disorder by several complementary exact reorganizations. At strong disorder ($\sigma\ge21J$, $Jt\ge2$) it proves that the whole instantaneous population is, up to an explicit $O(e^{-1.64Jt})$ error, a signed count of pairs of Euler trails with universal Gaussian cone moments as coefficients; the referee confirmed this proof, together with a resulting Cesaro-plateau formula for fixed boxes. It also gives an exact tree and Bessel-current resummation, a rare-event law for a square growing as $t^2$ at fixed disorder, an Airy-front result for weak disorder, and a stationary-phase picture of the finite-patch plateau. None reaches the benchmark $\sigma=2.309J$.
