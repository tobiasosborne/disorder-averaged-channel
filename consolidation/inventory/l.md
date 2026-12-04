# Inventory of REPORT5 (prefix `l`): "The time needed to see the axial resonances"

Source files: `theory/large_t/REPORT5.md` (183 lines), referee report `theory/large_t/REVIEW5.md` (129 lines).
Line numbers below refer to these files. REVIEW5 sections: summary table lines 3-24; "1. Fixed-distance law" 26-54; "2. Cut polytope and exact knot data" 56-70; "3. Distance two" 72-96; "4. Bridge scales" 98-108; "5. Fixed-disorder inequalities" 110-129.

General remark on the report's labels: the report tags its own paragraphs D (derived here), P (proved in the cited report), D/P, C (conjecture), N (owner's numerical check). The whole report is about the infinite square lattice, Gaussian disorder, strong-disorder limit h -> 0 (iterated limits where stated). The referee table (REVIEW5 lines 3-24) marks every claim "Correct as written" except one "Correct with a repairable gap" (escape from the square, line 6).

## 1. Nodes

#### l-axial-landing-law
- Title: Axial-landing law with time cut (1)
- Kind: theorem
- Statement: Write $a=JT$, $h=J/\sigma$, $\ell=\log(1/h)$, $\tau=\log a/\ell$, $d=R+1$; $\bar{\ }$ = ordinary average over $[0,T]$; $\rho(E)=e^{-E^2/2}/\sqrt{2\pi}$ (energy in units of $\sigma$). For fixed $d\ge2$ and fixed finite $\tau$, on the infinite square lattice,
  $\bar P_{d-1}(T)/(4h^d\ell^{d-1}) = C_d(\tau)+O_{d,\tau}(\ell^{-1/8})$ (eq. (1)), with $C_d=k_dV_d$ (see l-cut-volume-identification, l-cut-spline-finite-sum). The same formula holds instantaneously ($P_{d-1}(t)$ at $t=T$), and for one axial landing with the factor four removed. The error is additive, also at a zero of the coefficient (so also when $C_d(\tau)=0$, e.g. $\tau\le0$). At distance two ($d=2$) the equivalent holds "throughout the intermediate range for either observable, even when $\tau\to0$" (made precise in l-distance-two-intermediate-range). For $d=1$ (neighbour): $g/h\to1$, $q=0$; same proof for $\tau>0$ with the separate good-set estimate of REPORT2 §5.1 step 8; at fixed $a$ the instantaneous coefficient of $h$ is $L(a)/a=\sqrt\pi\,a\int_0^1J_0(2a\sqrt{v(1-v)})^2dv$ (REPORT3 (3)); the Cesàro coefficient is $a^{-1}\int_0^aL(v)/v\,dv$; both tend to $\sqrt\pi/2$ as $a\to\infty$ (Bessel asymptotics, REVIEW3); at $\tau=0$ ($a=1$) the neighbour keeps its crossover value; for fixed $\tau<0$, $p_T(e_1)=o(h)$ and $\bar p_T(e_1)=o(h)$. The proof ingredients inside this node: (i) fixed-square replacement, error $O_L(a h^{L/2}\ell^{O(L)})$, $L>2(A+d+3)$ for $a\le h^{-A}$ (§1.1); (ii) marked-eigenpair measure and bad-row bound $(NBp_T)^{1/2}$, $(NB\bar p_T)^{1/2}$ (eq. (2)); (iii) cutoffs, strip width $\ell^{-1/3}$ about $q=\tau$, polytope (3); (iv) cavity inverse has no pole on the splitting scale; (v) companion eigenpair, Schur pencil (4), Rouché; (vi) $1-\cos(Sgz(r))$ or $1-\mathrm{sinc}$ rows; time cut $q<\tau$; instantaneous case by second-derivative oscillation bound $O(\ell^3(S|g|)^{-1/2})$ with true gap $z(r)$; (vii) integrating the rest of REPORT2 (10) gives $2^n\pi\int\rho^{d+1}dE=k_d$ times the volume of (3) with $q\le\tau$, with $n=d-1$, $k_d=2^{d-1}\pi/[(2\pi)^{d/2}\sqrt{d+1}]$.
- Source: REPORT5 "Results in one page" first paragraph (eq. (1)) lines 5-11; §1 steps 1-6 and eqs. (2)-(4), lines 26-59.
- Label in the report: Derived here (steps 2-3 marked P/D because they use REPORT2 §5.1 step 8 and (10)-(11)).
- Depends on: (i) l-cut-volume-identification (identifies $C_d$), l-cut-spline-finite-sum; (ii) REPORT2 (10) two-endpoint measure, (11) finite-graph diagonal population bound $O_U(h^m\ell^{m-1})$, (13) plateau cube-slice volume, §5.1 steps 1-8 (cutoffs, discarded weight, envelope), REPORT3 (3), (8)-(9) (fixed-$a$ support estimates, one-edge term, unions of $\ge3$ sites), REVIEW3 (Bessel asymptotics for $L(a)/a\to\sqrt\pi/2$); (iii) Duhamel formula, Rouché theorem, Cauchy estimates, interlacing.
- Referee: REVIEW5 table line 5: one axial landing, instantaneous and Cesàro: Correct as written. Table line 6: "(1), escape from the square": Correct with a repairable gap (REVIEW5 §1 line 28). Repair: in the last sentence of §1.1 replace "nonaxial exterior sites" by "exterior sites other than the four at distance $d$" (the four sites at $\ell^1$-distance $d$ are the only exceptions to $|x|_1\ge d+1$); the same sitewise estimate then gives $O_L(h^{d+1}\ell^d)$ for the finite exterior sum (the original text omitted the farther axial sites). Also: table lines 7-12 (finite-volume replacement; marked measure, (2), cutoffs; cavity inverse; (4) companion; sinc and instantaneous oscillation; neighbour crossovers) all Correct as written; details REVIEW5 lines 28-54. Referee remarks (not corrections): boundary norm is $O_L(h^{L/2}\ell^{(L-1)/2})$ (report writes $\ell^{O(L)}$); strip costs normalized $O_{d,L}(\sqrt{\log\ell}\,\ell^{-1/3})$; $|m|\ge2$ on the real axis (report: $|m|\ge1$ on the complex disks); (2) is $O(M_h\ell^{-1/8})$ for bad diagonal weight $O(M_h\ell^{-1/4})$, $M_h=h^d\ell^{d-1}$.
- Checks: no new disorder samples (report line 24). Referee ran no patch simulation (REVIEW5 line 88). Owner's check in l-owner-check-7x7.
- Proof length: about 34 dense lines (REPORT5 lines 26-59).

#### l-cut-volume-identification
- Title: Cut volume equals bridge-excursion volume
- Kind: lemma
- Statement: The limiting cut integral appearing in l-axial-landing-law (volume of the pivot polytope (3) with $q\le t$, times $k_d$) equals $k_dV_d(t)$, where for heights $y_0=y_d=0$, $y_1,\dots,y_n\ge0$, $n=d-1$, $V_d(t)$ is the ordinary $n$-volume of $\{|y_i-y_{i-1}|\le1,\ y_i+y_{i-1}\le t\ \text{on every edge}\}$ (also "the proposed cut of the pivot polytope"). Route: on the bare axial path with eigenvector variables $u_0=1,u_d=r$, $y_i=-\ell^{-1}\log|u_i|$, one has the exact identity (5) $g=h/\big(u_0u_d\sum_{i=1}^d(u_{i-1}u_i)^{-1}\big)$, so the exponent is $q=\max_i(y_i+y_{i-1})$ off null sets (for $d=2$ the two sums coincide and their coefficients add to a factor $1+1/r$, nonzero except at $r=-1$; for $d>2$ the linear forms are distinct). Equality holds including at knots by continuity. The cut has positive volume for all $t>0$; essential maximum of $q$ is $d-1$ (tent $y_i=\min(i,d-i)$), so $C_d(t)=C_d(\infty)$ for $t\ge d-1$ and the missing coefficient is strictly positive for $0<t<d-1$, zero for $t\le0$.
- Source: REPORT5 "Results in one page" second paragraph lines 14-20; §2 step 1 eq. (5), lines 63-67.
- Label in the report: Derived here (uses REPORT2 §5.1 steps 1-7 as proved input).
- Depends on: (i) l-axial-landing-law (marked-measure setup); (ii) REPORT2 (3) eigenvector variables, §5.1 steps 2-3, 5-7 (envelope, forced-pair estimate, pivot chart), REPORT2 (13) (plateau cube slice, $C_d(\infty)$); (iii) series resistance of a signed path Laplacian.
- Referee: Correct as written (REVIEW5 table line 13; details lines 58, in particular sign of (5) confirmed, $d=2$ factor $1+1/r$, tent maximum).
- Checks: none numerical beyond the polytope table (see l-cut-spline-finite-sum).
- Proof length: about 5 lines (lines 63-67).

#### l-cut-spline-finite-sum
- Title: Cut volume is an exact integer-knot spline
- Kind: formula
- Statement: $V_d(t)$ vanishes for $t\le0$, is constant for $t\ge n=d-1$ (equal to the REPORT2 (13) plateau value), is continuous, and is a polynomial of degree $\le n$ on each $[j,j+1]$, $j=0,\dots,n-1$; the only possible knots are the integers $0,\dots,n$. $C_d(t)=k_dV_d(t)$ with $k_2,k_3,k_4=1/\sqrt3,\ 1/\sqrt{2\pi},\ 2/(\pi\sqrt5)$. For $0\le t\le1$: $C_d(t)=k_dE_nt^n/n!$, $E_n$ = number of alternating permutations (Euler zigzag number; exactly $E_n$ of the $n!$ order simplices obey the alternating inequalities after complementing even coordinates). Finite-sum evaluation: $D(v)$ in (6) (barycentric flag triangulation sum $\frac1{n!}\sum_{F_0\subsetneq\cdots\subsetneq F_n}|\det(c_{F_1}-c_{F_0},\dots,c_{F_n}-c_{F_0})|$ over faces of the polytope, $c_F$ = mean vertex) and the Lagrange-differentiated formula (7) with nodes $v_{jk}=j+(k+1)/(n+2)$, $k=0..n$, giving values and one-sided derivatives of any order $r\le n$ (higher open-piece derivatives zero; outside the intervals constant: 0 on the left, REPORT2 (13) on the right). Tables (multiply each row by $k_d$):
  $d=2$: $t$ on $[0,1]$; $1$ on $[1,\infty)$.
  $d=3$: $t^2/2$ on $[0,1]$; $1-(2-t)^2/2$ on $[1,2]$; $1$ on $[2,\infty)$.
  $d=4$: $t^3/3$ on $[0,1]$; $t-2/3-(t-1)^3/6$ on $[1,2]$; $4/3-(3-t)^3/6$ on $[2,3]$; $4/3$ on $[3,\infty)$.
  Knot data for $V_d$ (value; slope; second; third; "a / b" = left / right): $d=2$: knot 0: 0; 0/1; 0; 0. knot 1: 1; 1/0; 0; 0. $d=3$: knot 0: 0; 0; 0/1; 0. knot 1: 1/2; 1; 1/-1; 0. knot 2: 1; 0; -1/0; 0. $d=4$: knot 0: 0; 0; 0; 0/2. knot 1: 1/3; 1; 2/0; 2/-1. knot 2: 7/6; 1/2; -1; -1/1. knot 3: 4/3; 0; 0; 1/0.
- Source: REPORT5 page-one paragraph and table lines 14-20; §2 steps 2-5 and eqs. (6)-(7), lines 69-100.
- Label in the report: Derived here.
- Depends on: (i) l-cut-volume-identification; (ii) REPORT2 (13) (plateau volumes, agreement checked by referee); (iii) elementary polytope geometry (vertex/face enumeration).
- Referee: Correct as written (REVIEW5 table lines 14-15; details lines 60-70). The referee re-derived the small-$d$ pieces independently and all one-sided derivative entries, including third-derivative jumps 2 to -1 at $d=4,t=1$ and -1 to 1 at $d=4,t=2$.
- Checks: referee exact polynomial and derivative recomputation, `review5_scratch/check.out` (REVIEW5 line 70); plateau coefficients $1/\sqrt3$, $1/\sqrt{2\pi}$, $8/(3\pi\sqrt5)=0.3796066898224944\ldots$ (REVIEW5 line 70). Note: $2/(\pi\sqrt5)\times4/3=8/(3\pi\sqrt5)$.
- Proof length: about 15 lines for the integer-knot proof and formulas (lines 69-86), plus 3 lines for small degrees.

#### l-distance-two-resummed-log
- Title: Distance two: fixed-a coefficient and log growth
- Kind: theorem
- Statement: At fixed $a=JT$, then $h\to0$, for the axial landing only the shared three-site geodesic face contributes at order $h^2$, and the instantaneous coefficient is (8): $H(a)=\lim_{h\to0}p_T(2,0)/h^2=\frac{2\pi a^2}{\sqrt3}\int_\triangle J_0(2a\sqrt{l_0l_1})^2J_0(2a\sqrt{l_1l_2})^2\,dl_0dl_1$, with $l_0+l_1+l_2=1$, endpoint cofactor $(ia)^2$, exact signed face density $-a^2J_0(2a\sqrt{l_0l_1})J_0(2a\sqrt{l_1l_2})$, Gaussian normal integral $2\pi/(\sqrt3(\sigma T)^2)$. $H(a)\sim\pi a^2/\sqrt3$ at $a\to0$. A ket/bra of lengths $m,n'$ carries $h^2a^{m+n'-2}$. With $K(b)=\int_0^1J_0(b\sqrt v)^2J_0(b\sqrt{1-v})^2dv$ ($s=l_1$, $l_0=(1-s)v$, $b=2a\sqrt{s(1-s)}$): $b^2K(b)\to1/\pi$, $K(b)\le C/(1+b^2)$, and (8) $=\frac{\pi}{2\sqrt3}\int_0^1b^2K(b)\,ds/s$, giving $H(a)\sim\log(a)/\sqrt3$ as $a\to\infty$ in the iterated limit (also for its Cesàro average). Summed over the four axial landings this is the $(4/\sqrt3)h^2\log a$ growth.
- Source: REPORT5 §3 steps 1-2, eq. (8), lines 104-112; one-page summary line 11.
- Label in the report: Derived here (uses REPORT, REPORT3 proved input for support estimate).
- Depends on: (i) l-axial-landing-law (framework only); (ii) REPORT3 (8)-(9) uniform support estimate, (1) cofactor, (7) Gaussian integral; REPORT §§2-3 (fixed-$a$ resummation); (iii) NIST DLMF §10.17(i) (large-argument Bessel asymptotics).
- Referee: Correct as written (REVIEW5 table line 16; details lines 74-76). Referee remark: Jacobian $1-s$ combines with $b^2=4a^2s(1-s)$ to give $ds/s$.
- Checks: referee direct tensor Gauss-Legendre quadrature of (8), two orders agree within $3.1\times10^{-7}$ (REVIEW5 lines 78-88): $H(16)=2.892289$, $H(64)=3.744058$, $H(256)=4.536690$, $H(512)=4.934264$, $H(1024)=5.335126$; $H(a)-\log a/\sqrt3$ = 1.291534, 1.342926, 1.335181, 1.332566, 1.333239; slope $[H(a)-H(a/2)]/\log2$ = 0.397176, 0.606496, 0.577593, 0.573578, 0.578321 vs target $0.5773502692\ldots$. Files `review5_scratch/check.py`, `review5_scratch/check.out`. Only a coefficient convergence check, no patch simulation.
- Proof length: about 9 lines (lines 104-112).

#### l-distance-two-intermediate-range
- Title: Distance-two equivalent for slowly growing time
- Kind: theorem
- Statement: For $d=2$, $h\downarrow0$, $a\to\infty$ with $a\le h^{-A}$, $A$ fixed ("polynomially bounded $a$"; in particular $\log a=o(\ell)$), with $B=\min(a,1/h)$: $\bar P_1(T)\sim(4/\sqrt3)h^2\log\min(a,1/h)$. For one landing the Cesàro error is additive $O_L(h^2\sqrt{1+\log B})$ (from $|p-h^2\log B/\sqrt3|\le C_L(h^2+h\sqrt p)$, bad rows costing $O_L(h\sqrt{\bar p_T})$ by (2)); good rows give $h^2[\log B/\sqrt3+O_L(1)]$ as $a\to\infty$ with true gap. The same equivalent holds for the instantaneous observable (relative little-o, limits taken in the order $h\to0$ / $B\to\infty$, then $K\to\infty$, step 6). Coefficient $2\pi\int\rho(E)^3dE=1/\sqrt3$. Mechanism: single middle pivot $p$, $u=|p|/h$, $g=(h^2/p)(1+O_L(h^{1/2}))$, $\|W\|=O_L(u^{-9/10})$, divided-row error $O_L(u^{-1/2})$, integrated against $du/u$; slow side $u>a$ costs $O_L(a/u)$, fast side $u\le a$ the sinc costs $O_L(u/a)$; discarded sets cost $O_L(h^2)$ diagonal weight. It is claimed independent of interchanging the limits in (8).
- Source: REPORT5 §3 steps 3-6, lines 114-122; one-page summary line 11 ("Section 3 gives the extra estimate needed for that assertion").
- Label in the report: Derived here.
- Depends on: (i) l-axial-landing-law (marked measure, (2), companion pencil (4), Rouché disks), l-distance-two-resummed-log; (ii) REPORT2 §5 step 3 (Gaussian widening), §5.1 step 1 (longer-path expansion), (10), (11); REPORT3 (8)-(9); (iii) Neumann series.
- Referee: Correct as written (REVIEW5 table line 17; details lines 90-96). Referee notes the escape sum uses the §1.1 repair; covers $\log a=o(\ell)$ and either observable; "the four-landings sum and the remainder from §1" give the equivalent. The instantaneous statement is described by the report as "claims a relative little-o in this wider range".
- Checks: none (quadrature check of (8) in l-distance-two-resummed-log covers only the coefficient).
- Proof length: about 9 long lines (lines 114-122).

#### l-bridge-probability-rate
- Title: Relative coefficient is a bridge probability; rate (9)
- Kind: theorem
- Statement: Let $d$ iid uniforms on $[-1,1]$ be conditioned on sum zero, $Z_i$ partial sums, $H=\max Z_i-\min Z_i$. Rotating cyclically just after the minimum gives the normalized flat excursion law of l-cut-spline-finite-sum, with maximal height $H$ and largest adjacent sum $Q$ satisfying $2H-1\le Q\le2H$. Hence $C_d(t)/C_d(\infty)=\Pr(Q\le t)$. For $t_d/d\to\alpha\in(0,1)$: $\lim_{d\to\infty}-d^{-1}\log\{1-C_d(t_d)/C_d(\infty)\}=I(\alpha)$, $I(\alpha)=\alpha s-\log(\sinh(s)/s)$ with $\coth s-1/s=\alpha$ (eq. (9); optimizer $s>0$ unique by strict convexity). In the one-page summary: $I(\alpha)=\sup_{s>0}\{s\alpha-\log(\sinh s/s)\}$; $I(\alpha)\uparrow\infty$ as $\alpha\uparrow1$ (used in (10)). Proof by exponential tilts $\pm s$ of block and complement, factor $d^2$ blocks, $f_d(0)\sim\sqrt{3/(2\pi d)}$ (REPORT2), local limit theorem for tilted one-step uniforms.
- Source: REPORT5 §4 steps 1-2, eq. (9), lines 126-135; one-page summary line 22.
- Label in the report: Derived here.
- Depends on: (i) l-cut-volume-identification, l-cut-spline-finite-sum; (ii) REPORT2 §5.1 step 7 / $f_d(0)\sim\sqrt{3/(2\pi d)}$; (iii) standard tilting/local limit (Fourier) arguments.
- Referee: Correct as written (REVIEW5 table line 18; details lines 100-102). Referee: the Fourier estimate in the report supplies the Gaussian expansion, strict non-lattice bound and integrable convolution tails.
- Checks: none numerical.
- Proof length: about 10 lines (lines 126-135).

#### l-requested-rate-iterated-limit
- Title: Rate $-\log\sqrt{8/\pi}$ in iterated limit
- Kind: theorem
- Statement: With $d=R+1$ (integer rounding of $R$ permitted), $t_d/d\to1/\rho$, $0<\rho<\infty$ (the report also writes $\alpha=1/\rho$): $\lim_{d\to\infty}\lim_{h\downarrow0}-\frac1d\log\frac{\bar P_{d-1}(h^{-t_d}/J)}{h^d\ell^{d-1}}=-\log\sqrt{8/\pi}$ (eq. (10)). Relative to the plateau the rate is zero at every finite positive slope (at every fixed linear slope the missing coefficient is negligible relative to the plateau); the factor four does not affect the rate. For $t_d\ge d-1$ the missing coefficient is identically zero; for $0<t_d<d-1$ it is strictly positive; at slope one, offsets decide exact equality; (9) with comparison at every $\alpha<1$ gives superexponential fractional smallness when there is a deficit. The full coefficient is first reached at $\tau=d-1$. For $0<\alpha<1$ the missing fraction has positive rate $I(\alpha)$ (l-bridge-probability-rate). Both limits concern the infinite lattice; $h\to0$ first at each fixed $d$ (iterated limit, not a joint limit).
- Source: REPORT5 §4 step 3, eq. (10), lines 137-144; one-page summary line 22.
- Label in the report: Derived here (uses REPORT2 (14)).
- Depends on: (i) l-axial-landing-law, l-bridge-probability-rate, l-cut-spline-finite-sum (monotonicity of the coefficient); (ii) REPORT2 (14) (exponential growth factor of the plateau coefficient, rate $-\log\sqrt{8/\pi}$).
- Referee: Correct as written (REVIEW5 table line 19; details line 104). Referee stresses this is an iterated fixed-$d$ use of (1), that the growing-distance joint limit is conjectural, and that no fixed-disorder time-asymptotic claim is made.
- Checks: none.
- Proof length: about 6 lines (lines 137-144).

#### l-sqrt-d-scaling
- Title: Plateau fraction scale $t_d\asymp\sqrt d$ and series (11)
- Kind: theorem
- Statement: If $t_d/\sqrt d\to\xi>0$ and $z=\sqrt3\,\xi/2$, then $C_d(t_d)/C_d(\infty)\to\sum_{j\in\mathbb Z}(1-4j^2z^2)e^{-2j^2z^2}$ (eq. (11)). Derivation: the linearly interpolated centered walk divided by $\sqrt{d/3}$, conditional on return, converges to the unit Brownian bridge; the range $D$ is continuous under uniform convergence; $Q$ differs from twice the range by at most one; $\int_0^z\Pr(\text{stays in }[-b,z-b])db=\mathbb E(z-D)_+$ computed via the Dirichlet heat kernel on the interval divided by the free return density, $\sum_j[e^{-2j^2z^2}-e^{-2(b+jz)^2}]$; the $b$-integral equals $z\sum_je^{-2j^2z^2}-\sqrt{\pi/2}$; differentiation for $z>0$ gives the distribution function (11). Tightness via bounded conditioning density ratio on the first half, reversal for the second half, fourth-moment bound $C|t-s|^2$.
- Source: REPORT5 §4 step 4, eq. (11), lines 146-153; interpretation lines 183.
- Label in the report: Derived here ("Here is a derivation").
- Depends on: (i) l-bridge-probability-rate; (ii) REPORT2 (13)/$f_d(0)$ as above; (iii) Brownian bridge convergence, reflection principle/image sum (no named reference).
- Referee: Correct as written (REVIEW5 table line 20; details lines 106-108). Referee notes finite-dimensional total-variation convergence from pointwise density convergence, threshold $z=\sqrt3\xi/2$, and that differentiating is justified locally uniformly for $z>0$.
- Checks: none numerical.
- Proof length: about 8 lines (lines 146-153).

#### l-joint-limit-conjecture
- Title: Joint growing-distance prediction (conjecture)
- Kind: conjecture
- Statement: Along $d=\lfloor\sqrt\ell\rfloor$, $t_d=d/\rho$ at fixed $0<\rho<\infty$: $\bar P_{d-1}/(4h^d\ell^{d-1}C_d(t_d))\to1$ (relative assertion); weaker: the rate (10) along that sequence. The author assigns subjective probabilities about 60% (relative assertion) and 80% (rate). Scope caveats: the fixed-square size in §1 grows with $d,t_d$, fractional-moment estimates have volume-dependent constants, number/separations of elimination comparisons and excluded pivot strips change; an absolute error at fixed $d$ cannot certify the exponentially small deficit even where a relative plateau estimate would suffice; no assertion sends time to infinity at fixed disorder by substituting $d$ into (1).
- Source: REPORT5 §4 step 5, lines 155; one-page lines 24.
- Label in the report: Conjecture (marked C).
- Depends on: (i) l-axial-landing-law, l-requested-rate-iterated-limit; (ii) none else.
- Referee: not reviewed as a claim, but REVIEW5 line 104 confirms it is "expressly a conjecture" and that the discussion makes no fixed-disorder time-asymptotic claim.
- Checks: none.
- Proof length: 0 (no proof, 1 paragraph of rationale and caveats).

#### l-spatial-propagation-bound
- Title: Fixed-disorder bound $a^d/d!$ and (12)
- Kind: bound
- Statement: For the half-space $\{x_1\ge k\}$ the restricted-wave norm satisfies $v_k(T)\le J\int_0^Tv_{k-1}(s)ds$ ($k\ge1$), $v_0\le1$, so $v_d(T)\le a^d/d!$. Applying to all four sides and clipping at one before integrating, with $b_d=(d!/2)^{1/d}$, for every realization of the disorder (sample by sample, hence at every Gaussian disorder): $\bar P_{d-1}(T)\le U_d(a)$, with $U_d(a)=(a/b_d)^{2d}/(2d+1)$ for $a\le b_d$ and $U_d(a)=1-2d\,b_d/((2d+1)a)$ for $a\ge b_d$ (eq. (12)). For $a\ge a_0>0$: $\bar P(T)\le U_d(a_0)+[1-U_d(a_0)]\log(a/a_0)$ (affine in $\log a$; (12) is sharper if continued directly). Benchmark ($\sigma=2.309J$, $R=10$, $d=11$): $b_{11}=4.609436\ldots$; upper bounds for $\bar P_{10}$ at $JT=2,4,8$: $4.579\times10^{-10}$, $0.001921$, $0.44888$; at $JT=16,64,1024$: $0.72444$, $0.93111$, $0.99570$ (rounded upward).
- Source: REPORT5 §5 step 1, eq. (12), lines 159-167; one-page lines 24.
- Label in the report: Derived here.
- Depends on: (i) none (elementary Duhamel); (ii) none; (iii) Duhamel formula, partial isometry hopping.
- Referee: Correct as written (REVIEW5 table line 21; details lines 112-121). Referee notes the average is in fact at most $1-(1-U_d(a_0))a_0/a$ for $a\ge a_0$, implying the logarithmic affine bound.
- Checks: referee recomputed $U_{11}$ (REVIEW5 lines 114-121): $b_{11}=4.60943603797094\ldots$; $U_{11}(2)=4.57805097252249\times10^{-10}$, $U_{11}(4)=0.00192017375062550$, $U_{11}(8)=0.448871778068692$, $U_{11}(16)=0.724435889034346$, $U_{11}(64)=0.931108972258586$, $U_{11}(1024)=0.995694310766162$; all quoted decimals are upper roundings.
- Proof length: about 5 lines.

#### l-alltime-atomic-bound
- Title: All-time plateau bound from static certificate
- Kind: bound
- Statement: Let $\mu_o$ be the spectral measure of the launch site. $\bar P_R(T)\le1-\Pi_o/2$ for every box containing the launch site, every $T$ (before disorder averaging with the realization's atomic weight; after averaging $\Pi_o$ is the expected atomic return weight). Mechanism: the triangular time weight $2(1-t/T)/T$ turns $|\hat\mu_o|^2$ into $\iint\mathrm{sinc}^2(T(E-E')/2)d\mu_o d\mu_o\ge\sum$ (atom mass)$^2$; the ordinary Cesàro integral is at least half the triangular one. Benchmark ($2.309J$): the extreme-band estimate $\Pi_o>1.8\times10^{-71}$ gives the preliminary bound $1-9\times10^{-72}$. At any $h>0$ a constant $1-m^2/(8(2l+1)^2)$ with $m=(3/4)\int_{5+16h}^{6+16h}\rho(v)dv$ and any integer $l$ with $(1+8h)\|\rho\|_\infty Q^{l+1}/(1-Q)<m/2$, $Q=4/(.96\cdot12^{3/4})$.
- Source: REPORT5 §5 step 2, lines 169; one-page lines 24.
- Label in the report: P/D (uses the static certificate of REPORT2 §7 steps 1-4).
- Depends on: (i) none; (ii) REPORT2 §7 steps 1-4 (band mass, exterior bound, $\Pi_o$); (iii) positivity of $\mathrm{sinc}^2$ kernel.
- Referee: Correct as written (REVIEW5 table line 22; details line 123). The preliminary benchmark constant and general-$h$ formula use exactly the expected band mass and exterior bound in REPORT2 §7 steps 1-4.
- Checks: none independent (the number $\Pi_o>1.8\times10^{-71}$ is inherited from REPORT2 §7).
- Proof length: about 4 lines.

#### l-benchmark-band-certificate
- Title: Benchmark all-time bound $1-2.8\times10^{-27}$
- Kind: bound
- Statement: At $\sigma=2.309J$, $R=10$ (benchmark), $\bar P_{10}(T)<1-2.8\times10^{-27}$ for every $T$. Route: $E_0=5+7.2h$, band $I=[E_0,E_0+10]$, $Q=4/(.96\cdot7.2^{3/4})<.948$ (row denominator $\ge.96(|E|-5)^{3/4}$, REPORT2 §7); exterior diagonal-ensemble mass of the band outside $B_l$ at most $10\|\rho\|_\infty Q^{l+1}/(1-Q)$; on event $D_0=\{E_0+.32\le v_0\le E_0+.42\}$ with probability $p\ge.1\rho(E_0+.42)>5.89\times10^{-18}$ the root measure has mean $v_0$, variance $4h^2$, band mass $b=\frac{.32^2}{4h^2+.32^2}-\frac{4h^2}{9.58^2}>.1119$; $l=900$ makes the exterior allowance less than $pb/2$; $\mathbb E[\mathbf1_{D_0}\sum m_j\beta_j]\ge pb/2$, $\sum\beta_j^2\le(2l+1)^2$, Cauchy-Schwarz with the same event on both factors gives $\Pi_o\ge pb^2/[4(2l+1)^2]$, then l-alltime-atomic-bound gives the result. The improvement over l-alltime-atomic-bound comes from paying the probability of the high launch energy only once.
- Source: REPORT5 §5 step 3, lines 171-175; one-page lines 24.
- Label in the report: Derived here.
- Depends on: (i) l-alltime-atomic-bound; (ii) REPORT2 §7 steps 2-3 (row denominator bound, tilted-moment proof, $Q<1$), real-energy spectral averaging; (iii) Chebyshev / one-sided variance (Cantelli) bounds.
- Referee: Correct as written (REVIEW5 table line 23; details lines 125-127). Referee recomputed constants: $Q=0.94795863288509\ldots<.948$; $b=0.11191980655517\ldots$; $p$ lower bound $5.89613266484823\times10^{-18}$; exterior allowance below $9.755\times10^{-20}$ vs $pb/2>3.2954\times10^{-19}$; $pb^2/[8(1801)^2]>2.8422\times10^{-27}$. (Referee wording: $\sum\beta_j^2\le\sum\beta_j\le|B_l|$.)
- Checks: referee recomputation of the constants above (no file path given in REVIEW5 for these).
- Proof length: about 6 lines.

#### l-energy-cut-and-spatial-certificate
- Title: Energy-cut cross-term bound; all-time spatial bound
- Kind: bound
- Statement: For $P_-=\mathbf1_{(-\infty,0)}(H)$ and $P_R^-(t)=\mathbb E\|\mathbf1_{B_R^c}e^{-itH}P_-\delta_o\|^2$: $|\bar P_R-2\bar P_R^-|\le(2R+1)^{3/2}/(\sqrt{2\pi}\,\sigma T)$; $m$ successive spectral cuts cost at most $m$ times this. At $R=10$, $\sigma/J=2.309$ this is at most $16.6271/a$ for one cut ("deleting cross interference between the two energy half-lines costs at most $16.6271/(JT)$"). Where the self-avoiding-walk sum contracts, an extra all-time upper bound $[\sqrt{2K\|\rho\|_\infty D_d}+\sqrt2\,e^{-(K-4h)^2/4}]^2$ for $K>4h$ (dimensionless Gaussian density), with $D_d$ from REPORT2 (7), e.g. $D_d\le4\cdot3^{d-1}a_s^d/(1-3a_s)$ if $3a_s<1$, $a_s=h^s2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi$, $0<s<1$. The energy-cut estimate applies even where the walk sum fails but leaves correlations within each retained band. The estimates give neither a benchmark logarithmic slope nor a monotonicity or concavity theorem.
- Source: REPORT5 §5 step 4, lines 177; one-page lines 24.
- Label in the report: P (proved in the cited reports; report only quotes).
- Depends on: (i) none; (ii) REPORT3 (24)-(26) (source-response estimate, energy cut), REPORT2 (4), (7), (10); (iii) none.
- Referee: Correct as written (REVIEW5 table line 24; details line 129). Referee: the estimate is REPORT3 (25) with $|B_R|=(2R+1)^2$, symmetry and orthogonality; benchmark coefficient is $16.6270451082785\ldots<16.6271$; REPORT2 (7) gives the other bound exactly in the stated contracting regime.
- Checks: referee numeric recomputation of the benchmark coefficient 16.6270451082785 (REVIEW5 line 129).
- Proof length: about 1 paragraph (quoted, not re-proved).

#### l-owner-check-7x7
- Title: Owner's 7x7 Cesàro log-time check
- Kind: numerics
- Statement: "The supplied open $7\times7$ Cesàro check at $h=0.01$ found the predicted near-unit slope in units of $4h^2/\sqrt3$ and a plateau above the leading value. This check is consistent with the law, with limited precision on subleading terms." Only the sentence of the report is available; no data are tabulated in REPORT5. The report's own wording: "No new disorder samples enter these results" (line 24); "At the benchmark disorder only bounds survive this analysis" (line 183).
- Source: REPORT5 §6 second paragraph, line 183.
- Label in the report: Numerics (marked N, "owner's check").
- Depends on: (i) l-distance-two-intermediate-range (the law tested: slope $4h^2/\sqrt3$ per unit $\log(JT)$ at distance two); (ii) none; (iii) none.
- Referee: not reviewed (no REVIEW5 entry).
- Checks: owner's script `owner_check3/logtime_check.py` (path as given in the report; not located by me). Size: $7\times7$ box, $h=0.01$. Outcome as quoted.
- Proof length: 0.

## 2. Notation

Units: unless stated, §1 and §3 use energies in units of $\sigma$ (e.g. $S=\sigma T=a/h$, $E,\rho$ in units of $\sigma$); results (1), (8), (12) are stated with $a=JT$ and $h=J/\sigma$; §5 constants use physical $J,\sigma$ via $\sigma/J=2.309$.

| symbol | meaning in REPORT5 | where defined | units | note / clash with global notation |
|---|---|---|---|---|
| $a$ | $JT$ | line 5 | dimensionless | Global: $a=Jt$ with $t$ a time; here fixed to the window length $T$ (in $H(a)$, $L(a)$ also an instantaneous time $t=T$). |
| $h$ | $J/\sigma$ | line 5 | dimensionless | matches |
| $\ell$ | $\log(1/h)$ | line 5 | dimensionless | matches |
| $\tau$ | $\log a/\ell$ | line 5 | dimensionless | Global: $\tau=\log(JT)/\ell$; matches. Negative $\tau$ means $a<1$. |
| $d$, $R$, $n$ | $d=R+1$ (distance of axial landing / square radius $R$); $n=d-1$ | lines 5, 14 | lattice units | Global $d=\|x-o\|_\infty$ or axial distance, $R=d-1$; matches. |
| $\bar P_{d-1}(T)$ | Cesàro escape probability from the sup-norm square of radius $R=d-1$ | lines 6, 160 | dimensionless | Global: $P_R(t)$, bar = Cesàro. Report mixes $P_R$, $\bar P_R$, $\bar P_{d-1}$. Its $P_R(\infty)$ plateau is not used. |
| $p_T$, $\bar p_T$ | averaged population (instantaneous / Cesàro) of one landing, e.g. $p_T(2,0)$, $p_T(e_1)$ | lines 30, 106, 59 | dimensionless | Global $p_t(x)$; here the subscript is the time $T$, argument is the site. |
| $\rho(E)$ | Gaussian density $e^{-E^2/2}/\sqrt{2\pi}$ in units of $\sigma$ | line 5 | $\sigma$ | matches global $\rho$ (standard Gaussian density). CLASH: in §4 and (10) $\rho$ also denotes the slope parameter, $t_d/d\to1/\rho$, $\alpha=1/\rho$ (lines 22, 141, 155). |
| $C_d(\tau)$ | strong-disorder coefficient $=k_dV_d(\tau)$ | lines 7, 14 | dimensionless | matches global $C_d$; here a function of $\tau$ (also written $C_d(t)$). |
| $k_d$ | $2^{d-1}\pi/[(2\pi)^{d/2}\sqrt{d+1}]=2^n\pi\int\rho^{d+1}dE$ | line 14 | dimensionless | matches global; $k_2,k_3,k_4=1/\sqrt3,1/\sqrt{2\pi},2/(\pi\sqrt5)$. |
| $V_d(t)$ | $n$-volume of the cut bridge polytope | line 14 | dimensionless | global "$V_d(\tau)$: excursion volume"; matches. CLASH: $V$ also potential $V_x$ in global; not used here. |
| $y_i$ | scaled log-heights $-\ell^{-1}\log|u_i|$ | line 63 | dimensionless | |
| $S_i$, $q$ | heights $S_i=i-\sum_{j\le i}t_j$, $q=S_n$ (line 37); $S=\sigma T=a/h$ (line 28) | lines 28, 37 | dimensionless | CLASH inside the report: $S$ = time in $\sigma$-units and $S_i$ = heights (the report notes this, line 37). |
| $t_i$ | $-\log|p_i|/\ell$ (pivot exponents) | line 37 | dimensionless | CLASH with time $t$; also $t$ is the cut parameter of $V_d(t)$ and $t_d$ the cut sequence in §4. |
| $p_i$, $g$, $G$, $W$, $r$, $D$ | pivots; endpoint splitting coupling; cavity resolvent $(H^{(o,x)}-E)^{-1}$; cavity-endpoint column pair; $r=u_j(x)/u_j(o)$; $D=1+r^2+\|w_o+rw_x\|^2$ | lines 30, 43 | $\sigma$ | CLASH: global $G(z)=(H-z)^{-1}$ is the full resolvent; here $G$ is the cavity resolvent with off-axis/endpoint sites deleted. $D$ also $D_d$ (REPORT2 (7)), $D(v)$ in (6), $D$ range of the bridge (line 153). $p$ also middle pivot and $p$ probability ($D_0$ event). |
| $z(r)$, $m=r+1/r$, $M(r)$ | companion root, unperturbed root, $2\times2$ matrix (4) | lines 51-57 | scaled by $g$ | CLASH: $M=1/\sqrt{2\pi}$ in global notation; here $M(r)$ matrix, $M(s)=\sinh s/s$ (REVIEW5 line 102), and $M$ a large constant (§3.4). $z$ also in $z=\sqrt3\xi/2$. |
| $B$, $B_L$, $B_l$, $B_{ki}$ | bad-set diagonal weight; square of side $L$; box of radius $l$; exponent $q+S_i-S_k-S_{k-1}$; also $B=\min(a,1/h)$ in §3.6 | lines 30, 28, 38, 120 | | multiple meanings. |
| $E$, $E_n$ | energy; Euler zigzag number | lines 14, 38 | | clash between energy $E$ and $E_n$. |
| $H$ | Hamiltonian; also $H(a)$ distance-two coefficient (8); also $H=\max Z_i-\min Z_i$ range (§4.1) | lines 106, 126 | | CLASH of three meanings. |
| $Q$ | largest adjacent sum in the excursion (§4.1); also $Q=4/(.96\,12^{3/4})$ etc. constants (§5) | lines 126, 169 | | CLASH with global $Q_d$ (half-plane population at distance $d$), which is not used here. |
| $I(\alpha)$ | rate of the missing fraction | line 22, (9) | | new symbol. |
| $\xi$, $z$ | $t_d/\sqrt d\to\xi$; $z=\sqrt3\xi/2$ | line 146 | | |
| $b_d$, $U_d(a)$, $v_k(T)$ | $(d!/2)^{1/d}$; the bound (12); restricted-wave norm | lines 159-165 | | new. |
| $\Pi_o$, $\mu_o$ | expected atomic return weight; root spectral measure | line 169 | | global $\Pi_{xo}$; here only $x=o$ (return plateau). |
| $N$ | $|B_L|$ in §1.1-2 | line 28 | | |
| $b_j$ | $u_j(o)u_j(x)$, endpoint product of eigenvector $j$ | line 28 | | not the benchmark constant $b$ of §5.3 (band mass). |
| $F$ | cumulative/triangular factor $F$ of reverse elimination ($F_{ik}$) | line 44 | | global $F(z)$ = range distribution function of the Brownian bridge; here $F$ is a matrix; the range distribution function appears only as the series (11) and is not named. |
| Benchmark | $\sigma=2.309J$, $R=10$ ($d=11$) | lines 24, 167 | | matches global. |

Deviations from global notation to flag: $\rho$ (density vs. slope $1/\alpha$), $G$ (cavity resolvent), $H$ (Hamiltonian / $H(a)$ / range), $M$ (matrix vs. $1/\sqrt{2\pi}$), $Q$, $F$, $S$ vs $S_i$, $t_i$ vs time $t$. REPORT5 does not use $W=M/\sigma$ or $\eta$; it uses $W$ for the cavity-column pair $(w_o,w_x)$ (clash with the global density bound $W$). The Gaussian density of the report is the dimensionless density in $\sigma$ units (global $W=M/\sigma$ is the physical-unit bound).

## 3. Definitions

- **Cesàro average / bar.** Ordinary average over $[0,T]$: $\bar f(T)=T^{-1}\int_0^Tf(t)dt$ (line 5). The "triangular" average uses the weight $2(1-t/T)/T$ (line 169).
- **Marked eigenpair measure.** $p_T=\mathbb E\sum_jb_j\sum_kb_k\cos(S(E_k-E_j))$ in a finite square; Cesàro replaces cosine by $\mathrm{sinc}$, $\mathrm{sinc}(0)=1$; the positive measure $\mathbb E\sum_jb_j^2$ on marked eigenpairs is the two-endpoint measure (10) of REPORT2 before integrating $r=u_j(x)/u_j(o)$ (lines 30).
- **Pivots, pivot exponents, polytope (3).** $p_i$ are pivots of the right-to-left symmetric elimination of the axial path; $t_i=-\log|p_i|/\ell$, $S_i=i-\sum_{j\le i}t_j$, $S_0=0$, $q=S_n$; contributing open polytope $0<t_i<2$, $S_i>0$, $B_{ki}=q+S_i-S_k-S_{k-1}>0$, $1\le k\le i\le n$ (lines 37-41).
- **Cavity and companion pair.** Cavity Green's function $G=(H^{(o,x)}-E)^{-1}$ (patch with endpoints/axis removed, $E$ the marked eigenvalue); companion eigenvalue $E'=E+gz$; endpoint Schur complement divided by $g$ is $M(r)-zI-zW^t(I-gzG)^{-1}W$, $M(r)=\begin{pmatrix}r&-1\\-1&1/r\end{pmatrix}$ (lines 51-54).
- **Time cut.** $q<\tau$ (splitting $|g|\sim h^{1+q}$ larger than $1/S$, resolved) vs $q>\tau$ (unresolved); strip width $\ell^{-1/3}$ about $q=\tau$ (lines 37, 59).
- **Bridge-coordinate cut polytope.** $\{y_0=y_d=0,\ y_i\ge0,\ |y_i-y_{i-1}|\le1,\ y_i+y_{i-1}\le t\}$; $V_d(t)$ its $n$-volume (line 14).
- **Excursion bridge law.** $d$ iid uniforms on $[-1,1]$ conditioned on zero sum, partial sums $Z_i$, rotated after the minimum to a nonnegative excursion; height $H$, largest adjacent sum $Q$ (line 126).
- **Strong-disorder limit variants.** "Iterated limit": $h\to0$ at fixed $d$ (and fixed $\tau$ or $t_d$), then $d\to\infty$ (line 22, (10)). "Joint limit" with $d$ growing with $\ell$ is not proved (§4.5).
- **Missing fraction.** $1-C_d(t_d)/C_d(\infty)$ (line 22).
- **Axial landing.** Population on one of the four axial sites at distance $d$ from $o$ (e.g. $(d,0)$); "four landings" gives factor $4$ (lines 7-11).
- **Face (distance two).** The shared three-site geodesic (straight path of two edges) with occupation fractions $l_0,l_1,l_2$, $l_0+l_1+l_2=1$ (line 104).
- **Fixed-square replacement.** Replace the infinite lattice by a square $B_L$ of fixed side $L$ (Dirichlet), error $O_L(ah^{L/2}\ell^{O(L)})$ (line 28).

## 4. Literature cited

| reference as cited | what is used | read, or cited from memory/notes? |
|---|---|---|
| NIST DLMF §10.17(i) (https://dlmf.nist.gov/10.17) | large-argument cosine expansion of $J_0$ for $b^2K(b)\to1/\pi$ (line 112) | link given; not stated whether read, cited as standard reference |
| REPORT (§§2-3) | fixed-$a$ resummation of signed lattice words (line 110) | internal project report, cited as proved input |
| REPORT2 §§5-7, (3), (4), (7), (10), (11), (13), (14) | marked measure (10), finite-graph bound (11), cutoffs §5.1 steps 1-8, plateau volume (13), plateau exponential factor (14), static certificate §7, $f_d(0)$ asymptotics | internal; used as proved input |
| REPORT3 (1), (3), (7), (8)-(9), (24)-(26), §§1-3 | cofactor, one-hop coefficient $L(a)$, support estimate at fixed $a$, energy cut | internal; proved input |
| REVIEW3 | Bessel asymptotics: both $L(a)/a$ coefficients tend to $\sqrt\pi/2$ (line 59) | internal referee report used as source for a computation |
| Owner's calculation `owner_check3/logtime_check.py` | $7\times7$ numerical check (line 183) | owner's file, outside the report |
| Standard tools (Duhamel, Rouché, Cauchy estimates, interlacing, Cantelli/Chebyshev, local limit theorem, Brownian bridge/reflection, Neumann series, Gauss-Legendre quadrature in REVIEW5) | no named theorem citation | not cited by author/theorem; used as standard |

No external papers are cited in REPORT5 by author name.

## 5. Corrections and caveats

Referee corrections (REVIEW5):
1. Escape from the square, §1.1 (REVIEW5 table line 6, text line 28): the last sentence of §1.1 sums only "nonaxial exterior sites"; the referee's repair: replace by "exterior sites other than the four at distance $d$" ($|x|_1\ge d+1$ for all remaining exterior sites; the same sitewise estimate yields $O_L(h^{d+1}\ell^d)$). Verdict "correct with a repairable gap"; §3.3-6 verdict (line 17) says the escape sum uses this repair.
2. Minor refinements (not corrections): boundary norm exponent $\ell^{(L-1)/2}$ (report $\ell^{O(L)}$); strip cost $\sqrt{\log\ell}\,\ell^{-1/3}$; $|m|\ge2$ on real axis; no other claim is marked wrong or unproved.
Report-stated caveats:
- Everything concerns the infinite lattice and iterated limits ($h\to0$ at fixed $d,\tau$; then $d\to\infty$ in (10)); the joint large-distance limit (e.g. $d=\lfloor\sqrt\ell\rfloor$) is conjectural (§4.5, subjective 60%/80%).
- "No assertion here sends time to infinity at fixed disorder by substituting $d$ into (1)"; a fixed-disorder logarithmic growth coefficient remains open (line 24).
- At the benchmark disorder ($\sigma=2.309J$, $R=10$) only bounds survive; the bounds (12), $1-2.8\times10^{-27}$, $16.6271/a$ give no benchmark logarithmic slope, monotonicity or concavity theorem (line 177, 183).
- The equivalent at distance two holds for polynomially bounded $a$ ($a\le h^{-A}$), for either observable; the instantaneous intermediate-range claim is a "relative little-o" in iterated limit order ($B\to\infty$, then $K\to\infty$) (line 122).
- The neighbour ($d=1$) has a separate crossover on the scale $JT=1$; for $\tau<0$ only $o(h)$ is claimed.
- Energy-cut estimate leaves correlations within each retained band; the walk-sum bound needs contraction ($3a_s<1$).
- Error in (1) is additive, so it cannot certify the exponentially small deficit when $C_d(\tau)$ is exponentially small or zero.
- Owner's numerical check has limited precision on subleading terms; no new disorder samples enter the results.
- Referee did not run patch simulations (REVIEW5 line 88); its numerics check only the coefficient (8), the polynomial pieces and the constants.
- Possible internal sensitivity (not flagged by the referee): the one-page statement says "$\bar P_1(T)\sim(4/\sqrt3)h^2\log\min(a,1/h)$ for polynomially bounded $a$", whereas §3.3-6 proves it for $a\le h^{-A}$ with a one-landing additive error $O_L(h^2\sqrt{1+\log B})$, which is relative-small as $B\to\infty$; consistent.

## 6. One paragraph

REPORT5 shows, in the strong-disorder limit $h=J/\sigma\to0$, how long one must average to see the leading population at the four axial neighbours of a square of radius $R=d-1$. At fixed distance and fixed $\tau=\log(JT)/\log(1/h)$ the escape equals $4h^d\ell^{d-1}C_d(\tau)$ with $C_d$ the volume of a bridge-excursion polytope, an exact spline with integer knots and finite-sum formulas. At distance two the coefficient grows like $(4/\sqrt3)h^2\log\min(JT,1/h)$. Relative to the plateau the fraction resolved is a bridge probability, with scales $\sqrt d$ and $d$ identified. It also adds fixed-disorder bounds, including an all-time bound $1-2.8\times10^{-27}$ at the benchmark. The joint large-distance limit stays a conjecture.
