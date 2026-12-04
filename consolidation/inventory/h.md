# Inventory h: REPORT4 (theory/large_t/REPORT4.md, 228 lines) with REVIEW4 (129 lines)

Line numbers below are lines of REPORT4.md unless marked "REVIEW4 Lx". REVIEW4 lines 1-20 are a verdict table (all 17 rows "Correct as written"); the referee's section headings quote REPORT4 line ranges (e.g. "lines 18-94").
Conventions of the report (line 14): energies in units of sigma, times in units of 1/sigma, h = J/sigma. Exceptions: §5.6 (lines 153-164) and §6.3 (line 176) switch to "J units" locally (z = Jt, w = sigma/J). Results concern the infinite lattice. No samples enter any certificate. Labels: D derived here, P previously proved input, N numerical check (line 14).

## 1. Nodes

#### h-signed-fm-criterion
- Title: Signed fractional-moment criterion, path bound
- Kind: criterion
- Statement: Let $0<s<1$, $c=\mathbb E|v|^{-s}$, $d(b)=\mathbb E|v-b|^{-s}/c$ for $v$ standard normal, $M(r)=\mathbf 1_{r>0}\min(r^s,r^{s-1})$ ($M=0$ for $r\le 0$). Fix $h_0$. Suppose $d\le f\le 1$ and for all real $a,b,k,B$
  $\int_{\mathbb R}\frac{\rho(b+u)}{c|u|^s} f(a+k^2h_0^2/u)M(k+Bu)\,du\le\lambda f(b)$ (eq. 1).
  If $\mu c h_0^s\lambda<1$, with $\mu=2.693851$ "from the refereed walk bound", then both S1 conclusions (spatial decay of fractional moment, hence localization/pure point) follow. Proof content: (i) for real energy, finite induced graph with arbitrary deletions, $G_{xy}=S_x/(v_x-\xi_x)$, $S_x=\sum_{j\sim x}hG^{(x)}_{jy}$ ($S_y=1$), integrating $v_x$ gives $c\,d(\xi_x)|S_x|^s$; (ii) signed allocation $|S|^s\le\sum_j|A_j|^sM(S/A_j)$ (allocate to same-sign summands proportionally to $|A_j|$); (iii) two-site Schur complement: $\xi_x=a+K^2/u$, $S_x=C+(K/h)A_j$, $S_x/A_j=k+Bu$ with $k=K/h$, $B=C/(hS_j)$, $u=v_j-b$, all four parameters independent of $v_j$; (iv) iteration gives $\mathbb E f(\xi_x)|S_x|^s\le a_*\sum_{j\sim x}\mathbb E f(b)|S_j|^s$ with $a_*=ch^s\lambda$ at $h=h_0$, hence $\mathbb E|G_{xy}|^s\le c\sum_{\gamma:x\to y}a_*^{|\gamma|}$ (eq. 2), sum over vertex-self-avoiding paths; (v) same bound in the upper half plane via the Poisson majorant of the subharmonic function $|G_{xy}(z)|^s$ (apply above height $\delta$, let $\delta\downarrow0$, Tonelli), the continuation being done after the real signed allocation. The report remarks (line 27) that a form of (1) with a quantitative loss on an interval would give the whole half-line in disorder (not proved).
- Source: REPORT4 §1, eq. (1)-(2), lines 16-41
- Label in the report: Derived here (D); line 41 a rational 5x5 Schur-identity check (N)
- Depends on: literature: fractional-moment method (Aizenman-Molchanov, Schur-complement/resolvent identities); "refereed walk bound" $\mu=2.693851$ from REPORT2 §3.8 (via REPORT4 §3, line 84): walk-growth constant for the transfer matrix.
- Referee: Correct as written (REVIEW4 L3-L5, §1 L26-L41). Referee verified the allocation inequality, the two-site Schur identities including the sign of $K$, the case $S_j=0$ ($B$ unnecessary), null sets of poles, and the Poisson continuation.
- Checks: exact rational full 5x5 lattice check at three energies, each root neighbour and all 24 sources: scratch4/pivot_identity.py, pivot_identity.out (report); reran by referee (review4_scratch/pivot_identity.out), agrees.
- Proof length: about 25 lines (lines 29-39)

#### h-pivot-certificate
- Title: Certified scalar loss: sigma/J >= 11.85
- Kind: theorem (computer-assisted, integer-arithmetic certificate)
- Statement: With $s=6/7$, $U>0$, $D=U(1-s)/(2-s)=U/8$, $e(b)=\exp(-b^2/2-D|b|)$, $f(b)=\min\{1,[d(b)-(1-\lambda)e(b)]/\lambda\}$, $g$ any nondecreasing lower bound on $\inf_{|v|\ge t}(1-f(v))$, $H(k)=2[1-\max(1/2,\min(1,|k|)^s)]$, $W(u)=\max\{H(k),g(t+A)+g((t-A)_+)\}$, $t=k^2h_0^2/u$, $A=|a|$: condition (1) holds provided (eq. 3) $\inf_{k,A\ge0}\int_0^U\rho(u)u^{-s}W(u)du/c\ge L$ with $L\ge\max\{1-\lambda,\sup_b(d(b)-\lambda)/e(b)\}$. For $h=rh_0$, $0<r\le1$, the loss is at least $r^{2(1-s)}Le(b)$ and the edge weight is $a(h)=ch^s[1-(1-\lambda)r^{2(1-s)}]$, $A_h=ch^s/a(h)$ (eq. 4); $a(h)$ increases up to $h_0$ since $1-\lambda<s/(2-s)$. Certificates (all with $s=6/7$):
  | $1/h_0$ | $\lambda$ | U | N | required L upper | verified lower sum | $\mu a(h_0)$ upper |
  | 12 | .5522 | .70 | 1024 | .44975313 | .44982402 | .999664 |
  | 11.90 | .5483 | .70 | 1536 | .45370547 | .45379217 | .999749 |
  | 11.85 | .5464 | .65 | 3072 | .45535786 | .45535811 | .999887 |
  Hence (via h-signed-fm-criterion) the S1 conclusion holds for every $\sigma/J\ge11.85$ (report's scoreboard: S1 sufficient disorder 17.40 -> 12.00 -> 11.90 -> 11.85; "the 12 rung is reached"). Ingredients: $d(b)\ge e^{-b^2/2}$, $d\le1$ (layer cake), series $d(b)=e^{-w}\sum_n\frac{((1-s)/2)_n}{(1/2)_n}\frac{w^n}{n!}$ with $w=b^2/2$, tail remainder $2w^{181}/181!$ for $|b|\le12$, and for larger $|b|$ the split bound $d(b)\le[(1-j)|b|]^{-s}/c+2^{(1-s)/2}e^{-j^2b^2/4}$; quadrature $u=U(i/N)^7$ right endpoints; integer rectangle covering of $(|k|,A)$.
- Source: REPORT4 §2, eq. (3)-(4), lines 43-80; table lines 74-78
- Label in the report: Derived here (D), with the table an exact finite-sum certificate (code scratch4/pivot.py); not sampling.
- Depends on: h-signed-fm-criterion (conditions $d\le f\le1$ and (1)); REPORT2 §3.8 (via line 84) for $\mu=2.693851$.
- Referee: Correct as written (REVIEW4 L6-L8, §2 L43-L63). Referee independently reran all three certificates, also with explicit endpoint hulls and a replacement elementary enclosure of $\Gamma(1/m)$. Margins: 12.00: .000070903; 11.90: .000086710; 11.85: .000000260 (very thin but positive). Walk contractions .999664, .999749, .999887 (strictly below 1).
- Checks: scratch4/pivot.py with arguments `12000 5522 1024 70`, `11900 5483 1536 70`, `11850 5464 3072 65`; outputs scratch4/pivot12.out, pivot119.out, pivot1185.out (report); referee reruns review4_scratch/pivot_12000.out, pivot_11900.out, pivot_11850.out, audit code review4_scratch/certificate_audit.py.
- Proof length: about 35 lines (lines 45-72) plus table

#### h-spatial-decay-pure-point
- Title: Explicit spatial constants, uniform-in-time confinement
- Kind: bound
- Statement: For $\sigma/J\ge11.85$ (i.e. whenever $q=\mu a(h)<1$), put $q=\mu a(h)<1$, $t=-\log q$, $S=4\cdot3^{51}/(1-q)$. Unrestricted susceptibility $\le S$; endpoint sum at distance $\ge d$ is $\le Se^{-td}$ (using the REPORT2 suffix supersolution: entries between 1 and $3^{36}$, transfer norm $\le\mu$; at most $4\cdot3^{51}\mu^n$ walks of length n). With $C_h=3\|\rho\|_\infty+2h\|\rho'\|_\infty$, $K>4h$, the finite-square plateau error for any site projection or its complement is at most
  $4e^{-(K-4h)^2/2}+2KC_hh^{s/2}S\sqrt{2A_hc(8L+4)}\,e^{-tL/2}$ (eq. 5);
  with $K=4h+\sqrt{tL}$ this is exponentially convergent. With $d=R+1$, $K=4h+\sqrt{2td}$:
  $\sup_tP_R(t)\le U_0e^{-td/2}$, $U_0=4\rho(0)A_hS(4h+1)+4$ (eq. 6), where "t" on the right means the spatial rate $-\log q$. Same on every finite patch; the infinite-volume root measure is pure point throughout this range. At 21 the simple count $4\cdot3^{n-1}$ permits $q=3a$, $S=4/[3(1-q)]$ (line 218).
- Source: REPORT4 §3, eq. (5)-(6), lines 82-94
- Label in the report: P/D: walk bound is P (REPORT2 §3, REVIEW2), substitution into REPORT2 (5)-(7) is D.
- Depends on: h-pivot-certificate (via $a(h)$, $A_h$, $q<1$); REPORT2 §3 (walk bound, suffix supersolution) and REPORT2 (5)-(7) (finite-square plateau error, time-uniform escape via Cauchy-Schwarz with two fractional-moment estimates); REVIEW2 §§3-4.
- Referee: Correct as written (REVIEW4 L9, §1 L39-L41). Referee notes the prefactor $4\cdot3^{51}$ is deliberately large and covers $n<15$ and $n=0$; shell sums converge absolutely; uniform escape tightness plus Cesaro identity gives expected then a.s. pure point root mass one, then full pure point type by countable basis and translation invariance.
- Checks: none numerical beyond the certificate.
- Proof length: about 12 lines

#### h-tail-band-criterion
- Title: Tail-band localization criterion and certified edges
- Kind: criterion (with computer-assisted table)
- Statement: For $0<s<1$, $E\ge e>0$ define $k_s(e)=\inf_{a\in\mathbb R}\frac{\int(e-v)_+^s|v-a|^{-s}\rho(v)dv}{\int|v-a|^{-s}\rho(v)dv}$. If $k\le k_s(e)$ and $Q=4h^s/k<1$ then every bounded interval in $|E|\ge e$ satisfies REPORT2 (17) with these $k,Q,s$, including pure point type in the interval (negative energies by reflection). Complex shifts: $((v-a)^2+b^2)^{-s/2}$ is a positive mixture of translates of $|v-y|^{-s}$ with mixing density proportional to $b^{1-s}((y-a)^2+b^2)^{-1+s/2}$, so the same $k$ works. Exterior population: with $Q<1$, $r=(1-Q/2+\sqrt{1-Q})/(Q/2)>1$, $g_s=(s/2)^{s/2}(1-s/2)^{1-s/2}$, the exterior band contribution on an interval of length H to plateau populations is at most $H\rho(0)g_s\,4r^{-d}/[\sqrt{1-Q}(1-1/r)]$ (eq. 7). Certified half-widths (units of sigma), table lines 116-122:
  | sigma/J | prior edge | first edge here | further edge | second band $(e,s,k)$ |
  | 21 | 5.572 | 1.25 | full spectrum | 1.8, 3/4, .78 |
  | 12 | 6 | 1.65 | full spectrum | 2.1, 3/4, 1.02 |
  | 6 | 7 | 2.18 | 2.10 | 2.5, 4/5, 1.26 |
  | 4 | 8 | 2.64 | 2.54 | 3, 5/6, 1.50 |
  | 2.309 | 10.1971 | 3.60 | 3.46 | 4, 7/8, 2.25 |
  At the benchmark the population-bound band beyond 4 has $Q<.854834$; the edge 3.46 has $Q<.999157$ (line 124). The report states (line 228) that at 2.309 the spatial series for the central interval $|E|<3.46\sigma$ "still lacks a small remainder"; the central band at the benchmark is undetermined (line 14).
- Source: REPORT4 §4, eq. (7), lines 96-124
- Label in the report: Derived here (D); scalar verification by integer lower sums (scratch4/bands.py, band_edges.py)
- Depends on: REPORT2 (17) and §7 (finite-volume comparison, positive-height limit, band purity) via REVIEW2 §6; REPORT2 §3 for transfer; "full spectrum" rows rely on h-pivot-certificate only through the statement that the second band reaches full spectrum.
- Referee: Correct as written (REVIEW4 L10-L11, §3 L67-L71). Referee confirmed the beta-integral mixture, the one-coordinate walk sum (root of modulus below one is $r^{-1}$, coefficient $1/\sqrt{1-Q}$), and the interval audit of the band code; notes the coefficient 4 in $|v|^s\rho_{\sqrt2}\le4\rho_2$ is conservative; 3.46 edge residual lower bounds .0413191 and .6623316, $Q\le.9991561$; population band at 4 has $Q\le.8548335$.
- Checks: scratch4/bands.py, bands.out, band_edges.py, band_edges.out (mesh 1/80, $|a|\le16$, $|y|\le24$); referee reruns review4_scratch/bands.out, band_edges.out, audit_bands.out.
- Proof length: about 20 lines for criterion plus 7 lines for the scalar verification

#### h-return-lower-bounds
- Title: Positive lower bounds on return plateau
- Kind: bound
- Statement: (a) Spectral mass: with $p(x)=\Pr(v>x)$, the expected root spectral mass in $I=[e,K]$ is at least $m=p(e)(1-p(e))^4-p(K-4h)$ (min-max on the independent set of high sites with all neighbours $\le e$; Weyl with hopping norm $4h$; Mills inequalities $x\rho(x)/(1+x^2)\le p(x)\le\rho(x)/x$). (b) Retention: $F(i,j)=\sum_{E\in I}|P_E(i,j)|^2$; $\mathbb EF(0,x)\le\mathbb EF(0,0)$ (Schur product theorem plus translation invariance); two-band return at least $2(m-b_l)/(2l+1)^2$; for $l\le10$ two-band retention in $B_{10}$ at least $2(m-b_l)$; for larger $l$ divide by $(2\lceil l/11\rceil+1)^2$ via the discrete tent $w(x)=\prod_j(1-|x_j|/11)_+$; $b_l$ is the single-band exterior allowance from (7). (c) Sparse high sites: $D_v=\{i:v_i>v_*\}$, $v_*<e-4h$, $c_0=1-(4h/(e-v_*))^2$; each positive-band eigenvector has squared norm on $D_v$ at least $c_0$ of the total; expected joint mass (origin, landing) both in $D_v$ at least $c_0^2m$; after discarding sites with more than $n$ high sites in their box at cost $2p(v_*)\Pr(\mathrm{Bin}((2l+1)^2-1,p(v_*))\ge n)$, using $F(i,j)\le(F(i,i)+F(j,j))/2$, return lower bound is (subtracted costs)/$n$, doubled for the reflected band. Resulting certified return lower endpoints (scoreboard, lines 5-10 and REVIEW4 L103-L109): 21: .00897 (via direct spatial estimate, see h-direct-spatial-21), 12: .0006720, 6: .00007190, 4: .000006780, 2.309: 7.27e-8 (independent fixed-parameter value $7.2725272334\ldots\times10^{-8}$).
- Source: REPORT4 §5.1-5.3, lines 128-136
- Label in the report: Derived here (D); "model distribution, no sampling" (line 136)
- Depends on: h-tail-band-criterion (band purity and exterior allowance $b_l$ from (7); "Band purity from §4 is used here"); literature: Weyl eigenvalue inequality, Schur product theorem, Mills ratio, binomial Chernoff bound.
- Referee: Correct as written (REVIEW4 L12, §4 L75-L79). Referee notes the Chernoff bound with an upper mean is valid as it increases in the mean up to $n$, and that at 2.309 the selected $l=22$ gives divisor 25.
- Checks: scratch4/probabilities.py/.out; scratch4/rare.py/.out (sparse-site parameters); referee reruns review4_scratch/rare.out, independent.out.
- Proof length: about 9 lines (three steps, lines 128-136, dense)

#### h-escape-lower-floor
- Title: Positive lower bounds on escape plateau
- Kind: bound
- Statement: For every disorder, with no assumption on the central spectral type, $P_R(\infty)$ has a positive explicit lower endpoint, obtained in three successively sharper ways. (a) Directed escape floor: $\mathbb E$ root mass of $[-K,K]$ is at least $m_0=2a\rho(a)(1-4h^2/b^2)$ for $K=a+b$, $b>2h$; with $a_0=2+(K+\sqrt{2/\pi})/h$, $b_0=(a_0+\sqrt{a_0^2+4})/2$, the mean coefficient sum obeys $Z_d\le(1+1/b_0)b_0^d$, $\mathbb EZ\le z=(1+1/b_0)b_0^{R+1}(1+8b_0/(b_0-1)^2)$; on $Z\le3z/(2m_0)$ every band atom has exterior fraction at least $1/[1+(3z/(2m_0))^2]$; Markov leaves at least $m_0/3$ expected band mass. (b) Polynomial test: with $d=R+1$, $N=(2R+1)^2$, $M=\mathbb E\|P(H)\delta_0\|^2$ for monic degree-$d$ polynomial $P$ ($P=\mathrm{He}_d$): $P_R(\infty)\ge4h^{2d}/[(N^{1/3}+4^{1/3})^3M]$, with $M$ bounded by the displayed double sum $\sum_{n\le2d,\,n\text{ even}}\binom n{n/2}^2\frac{h^n}{n!}\sum_{j=\max(0,n-d)}^{\min(n,d)}\binom nj\frac{(d!)^2}{\sqrt{(d-j)!(d-n+j)!}}$; improves the (a) endpoints at 4 and 2.309 from $1.94\cdot10^{-26}$, $1.99\cdot10^{-24}$ to $2.58\cdot10^{-25}$, $1.45\cdot10^{-21}$. (c) Whole-column bounds: localization-free $P_R(t)\le(N^{1/3}+1)^3P_R(\infty)$ (so finite-time lower bounds transfer); horizontal-hopping expansion with straight itinerary of d steps; $\mathbb E\cos(zY)\ge1-w^2z^2/(d+2)$ ($z=Jt$, $w=\sigma/J$, $Y=\sum_{j=0}^dl_jX_j$, $\mathrm{Var}X_j=w^2$); norm of longer itineraries $\le\frac{z^d}{d!}[\exp(z^2/(d+1))-1]$; refined finite sum for even $n\le14$: $\mathbb EY^n/n!=\frac{d!}{(d+n)!}[u^n]\int_{-\pi}^\pi(\sum_{j=0}^nu^j\mathbb E[X_0^j|p])^{d+1}\frac{dp}{2\pi}$; Taylor cosine polynomial of degree $4j+2$ as global lower bound. At the benchmark with $Jt=1.62$: $P_{10}(\infty)>1.10\cdot10^{-15}$. Scoreboard escape lower endpoints (all from the column degree-14 calculation): 21: 6.32e-34; 12: 1.14e-28; 6: 1.78e-22; 4: 2.97e-19; 2.309: 1.10e-15.
- Source: REPORT4 §5.4-5.7, lines 138-164
- Label in the report: Derived here (D)
- Depends on: h-return-lower-bounds (spectral-mass method and reuse); h-tail-band-criterion (band purity only in (a)); REPORT2 (8) (directed substitution, line 138); literature: Bessel inequality, Hermite polynomials/Mehler formula, Dirichlet simplex integral.
- Referee: Correct as written (REVIEW4 L13-L14, §4 L81-L89). Referee verified the recurrence $Z_d\le a_0Z_{d-1}+Z_{d-2}$ with termination at 0 and -1, the Mehler coefficient comparison, the bracket $\sqrt{N/\beta}+2/\sqrt{1-\beta}$ and its minimum $(N^{1/3}+4^{1/3})^3$, and gave the interval value $1.108414202578\ldots\times10^{-15}$ at $Jt=1.62$.
- Checks: scratch4/probabilities.out; polynomial_escape.py/.out; column.py/.out; column_moments.py/.out; referee reruns review4_scratch/probabilities.out, polynomial_escape.out, column.out, column_moments.out, independent.out. Escape upper at 2.309 independently $0.9999974922757\ldots$ (see h-return-upper-bounds).
- Proof length: about 25 lines (lines 138-164)

#### h-return-upper-bounds
- Title: Variational upper bounds on return plateau
- Kind: bound
- Statement: For the root density matrix $R_0=|0\rangle\langle0|$, the sample return plateau $\Pi_0$ equals the squared HS norm of its projection onto operators fixed by conjugation with $e^{-itH}$; every $[H,B]$, $B$ finitely supported real antisymmetric (possibly depending on the potentials, continuous spectrum allowed), is orthogonal to that subspace, hence $\Pi_0\le\mathbb E\|R_0-[H,B]\|_{HS}^2$ (eq. 8). Scalar trial $b_j=[(v_j-v_0)^2+10h^2]^{-1}$ on the four neighbours, with $d=\sqrt{10}h$, $L=\sqrt\pi\,\mathrm{erfcx}(d/2)/(2d)$, $L_0=\sqrt{\pi/2}\,\mathrm{erfcx}(d/\sqrt2)/d$ gives $\Pi_0\le1-8h^2L/(1+11h^2L_0)$. Polynomial trials (Hermite, within Manhattan distance two of root, total degree at most 2, 4, 8, systems of 38, 96, 290 columns; coefficients rounded to multiples of $10^{-14}$ and evaluated in exact integers): benchmark upper endpoints .6023290, .5684839, .5480843. Frozen 355-term rational witness: exact upper endpoint .49032736 (reported table endpoint .490328). Scoreboard return upper endpoints: 21: .91707 (scalar trial .91706538295...); 12: .87519 (.87518602637...); 6: .79333; 4: .68201; 2.309: .490328. Also scoreboard escape upper endpoints at 12, 6, 4, 2.309 (.96868, .98835, .99867, .99999750) come from the band retention estimate (REVIEW4 L101; value $0.9999974922757\ldots$ at the benchmark, independent).
- Source: REPORT4 §6.1-6.3, eq. (8), lines 168-178
- Label in the report: Derived here (D); the least-squares search is a discovery aid, the certificate is the exact integer evaluation
- Depends on: h-return-lower-bounds (retention bounds give the escape upper endpoints at 12, 6, 4, 2.309); literature: mean ergodic theorem on Hilbert-Schmidt space.
- Referee: Correct as written (REVIEW4 L15, §5 L93-L97 and L101-L111). Referee: frozen witness exact squared norm in [.49032735, .49032736], approximately .490327351001577; independent witness evaluator review4_scratch/independent.py.
- Checks: scratch4/commutator.py/.out; scratch4/return_witness.json; adaptive_return.py (`--check` verifies the saved coefficients without fitting), adaptive_return.out (intermediate bounds .74733887 down to .49032736), witness_check.out; probabilities.py/.out; referee reruns review4_scratch/commutator.out, adaptive_return.out, independent.out.
- Proof length: about 12 lines

#### h-direct-spatial-21
- Title: Direct spatial bound: escape and return at 21
- Kind: bound
- Statement: At $\sigma/J=21$, using the 11.90 certificate at $h=1/21$ ($a<.256225$, $A_h<1.623473$) and a 20-state relaxation of self-avoiding walks (heading plus signed run of at most two equal nonzero quarter-turns; reversal forbidden), displacement counts for lengths 1-110 exactly, whole exterior beyond cost at most $(4/3)(3a)^{111}/(1-3a)$; on $|E|\le1.8$ use $D_d\cdot2(1.8)\rho(0)g_sA_h$, on $1.8\le|E|\le8$ use (7) for each side, above 8 add at most $2e^{-(8-4h)^2/2}$; static spectral populations add without cross term. Result $P_{10}<.001949$ (value .00194855968 rounded up) and $P_4<.2727$ (.272656391), hence $\Pi_0\ge(1-.2727)/81>.00897$ by the positive-kernel inequality.
- Source: REPORT4 §6.4, lines 180
- Label in the report: Derived here (D)
- Depends on: h-pivot-certificate (11.90 certificate, scaled to $h=1/21$ via (4)); h-tail-band-criterion (eq. 7, second band at 21 with $(e,s,k)=(1.8,3/4,.78)$); h-return-lower-bounds (positive kernel $\mathbb EF(0,x)\le\mathbb EF(0,0)$, i.e. $\Pi_{xo}\le\Pi_{oo}$).
- Referee: Correct as written (REVIEW4 L16, §5 L99). Referee: reversal and three consecutive same-sign quarter-turns forbidden gives a valid upper count; the exterior sum is used only once.
- Checks: scratch4/side.py and side.out (every distance and tilt); referee rerun review4_scratch/side.out.
- Proof length: about 8 lines

#### h-inverse-rate-bracket
- Title: Bracket on spatial escape rate at 21
- Kind: bound
- Statement: At $\sigma/J=21$: (lower rate) weighting each transition of the 20-state matrix by $az^{\Delta x_1}$ with $z=2.26$, 35 iterations of $v\gets1+Mv$ from one give $\max(Mv)_i/v_i<.999797$ (rational arithmetic), so the unweighted exterior has rate at least $\log2.26=.8153648\ldots$ (liminf of $-\log P_R(\infty)/(R+1)$; polynomial factor from the cutoff in REPORT2 (7) does not affect it); tilts 2.20, 2.25 admissible, 2.27 and 2.30 fail. (upper rate) every interval $(-K,K)$ has positive expected root mass (cutoff zero-energy clean plane wave with hopping residual below $K/3$ on a large square, potentials all below $K/3$ in modulus with positive probability); apply h-escape-lower-floor (a), send $K\downarrow0$ after taking limsup in R:
  $\limsup_R\frac{-\log P_R(\infty)}{R+1}\le2\log\frac{u+\sqrt{u^2+4}}2$, $u=2+\sqrt{2/\pi}/h$,
  at 21 at most 5.868644 (5.86864358116...; report's scoreboard 5.86865; ratio of endpoints below 7.20). The report explicitly says: neither a limiting rate nor the ratio-two target follows.
- Source: REPORT4 §7, lines 182-191; scoreboard line 11
- Label in the report: Derived here (D)
- Depends on: h-direct-spatial-21 (20-state matrix); h-escape-lower-floor (a) (positive lower endpoint for escape); REPORT2 (7) (cutoff $4h+\sqrt{2d\log z}$).
- Referee: Correct as written (REVIEW4 L18, §6 L115-L117).
- Checks: scratch4/side.out (tilts), scratch4/summary.py/.out; referee reruns review4_scratch/side.out, independent.out ($\max(Mv)_i/v_i\le.9997961$).
- Proof length: about 8 lines

#### h-time-to-plateau
- Title: Explicit time to plateau (square observation)
- Kind: bound
- Statement: For a finite observation set of size $m$ on an $N$-site patch the mean-window deviation from plateau is at most $(N-1)m^{3/4}\rho(0)/x$ at dimensionless time $x=\sigma T$ (REPORT3 §8 (24)-(26), proved input). With $t=-\log(\mu a)>0$ and $S,A_h,U_0,C_h$ as in h-spatial-decay-pure-point: for $L\ge R$ the Duhamel finite-time comparison costs at most $8hx\sqrt{U_0}e^{-tL/4}$, the static error (5) costs at most $We^{-tL/4}$, $W=4+2(4h+2)C_hh^{s/2}S\sqrt{2A_hc}(2+\sqrt{32/t})$. For $x\ge1$ with $L=R+\lceil(8/t)\log(2x)\rceil$, $m=(2R+1)^2$, the combined deviation is at most $C(1+\log x)^2/x$, $C=W+8h\sqrt{U_0}+\rho(0)m^{3/4}(2R+3+16/t)^2$. For all $T\ge T_\epsilon$ the error is at most $\epsilon$, with $B=\max(1,C/\epsilon)$, $T_\epsilon=4B[1+\log(4B)]^2/\sigma$ (eq. 9), valid for $\sigma/J\ge11.85$ (log power 2). Smaller sufficient time: $0<\epsilon\le1$, $D_0=1+W+8h\sqrt{U_0}$, $F=\sqrt{2\rho(0)m^{3/4}/\epsilon}$, $C'=F[2R+3+(8/t)\log(2D_0/\epsilon)]$, $D'=8F/t$, $K'=\max(2,C'+2D')$, $X=\max(1,2[C'+2D'\log(2K')])^2$ is sufficient for $\sigma T$. Examples at $R=10$, $\epsilon=.01$: $\sigma T=3.365\cdot10^{10}$ at 21, $3.573\cdot10^{14}$ at 12, $2.249\cdot10^{18}$ at 11.85. Scope caveat (line 220): at the benchmark the one-cut bound applies but summing over fixed-index cuts costs the number of levels; the curvature estimate does not bound the weight of close levels on the same side; the report obtains neither (23) of REPORT3 nor a benchmark version of (9); negative curvature of the positive spanning-tree sheet rules out a direct convex-density estimate.
- Source: REPORT4 §8, eq. (9), lines 193-220
- Label in the report: P (step 1, REPORT3 (24)-(26)) and D (steps 2-4); step 5 is a negative scope statement
- Depends on: h-spatial-decay-pure-point ((5), (6), $S$, $A_h$, $U_0$, $t$); REPORT3 §8 (24)-(26) (one-cut curvature estimate, all-disorder version) and REVIEW3.
- Referee: Correct as written (REVIEW4 L19, §7 L121-L125). Referee confirmed the step $1+\log x=u+2\log u\le2u$, the monotone envelope for $x\ge e$, and the logarithmic variant; examples round upward from $3.36499094809\ldots\times10^{10}$, $3.57211471004\ldots\times10^{14}$, $2.24859010289\ldots\times10^{18}$; benchmark scope statement agrees with REVIEW3.
- Checks: scratch4/times.py, times.out; referee rerun review4_scratch/times.out.
- Proof length: about 20 lines

#### h-obstruction-disorder-8
- Title: Obstruction to the certificate at disorder 8
- Kind: obstruction
- Statement: The route (h-signed-fm-criterion with verification (3)) cannot reach $\sigma/J=8$. With $h_0=1/8$, $s=6/7$, the strict walk contraction needs $\lambda<8^s/(2.693851\,c_s)=.390218$ (referee: $.3902179538198\ldots$), hence required loss $L>.609782$ (referee: $.6097820461801\ldots$) at the central shift $b=0$. In the lower-sum proof take $k=A=0$: $g(0)=0$, $W(u)=H(0)=1$, so the certified loss is at most $\int_0^\infty\rho(u)u^{-s}du/c=1/2$ for any quadrature and any $U$. The cause: the discarded slope $B$ determines which detunings can make one signed numerator large; estimating both signs separately loses that information. Explicit report caveat: this is an obstruction to the verification (3), "not a necessity theorem for the physical Hamiltonian or even for (1) with different weights". A stronger analytic inequality is needed; no finite CPU estimate exists.
- Source: REPORT4 §9, last paragraph, line 228
- Label in the report: Derived here (D)
- Depends on: h-pivot-certificate (the verification (3) and $f$, $g$, $W$); h-signed-fm-criterion.
- Referee: Correct as written (REVIEW4 L20, §8 L129). Referee notes: for $k=A=0$ the pole displacement vanishes, $f(0)=1$ forces $g(0)\le0$; the actual paired loss contains $M(|Bu|)$; no necessary condition on (1) itself or on localization at disorder 8.
- Checks: scratch4/summary.out (required contractions); referee review4_scratch/independent.out.
- Proof length: about 6 lines

## 2. Notation

Report convention: energies in units of sigma, times in units of 1/sigma, $h=J/\sigma$ (line 14); local departures noted.

| symbol | meaning in this report | where defined | units | note / clash with provisional global notation |
|---|---|---|---|---|
| $h$ | $J/\sigma$ | line 14 | dimensionless | Global: $h=J/\sigma$ (agrees). Also "$h_0$" reference value; $r=h/h_0$ |
| $\sigma/J$ | disorder strength ratio, scoreboard variable | table | dimensionless | Global uses $h=J/\sigma$ and $\ell=\log(1/h)$; report never uses $\ell$ |
| $\rho$ | standard Gaussian density | §1 (1) | energies in sigma | agrees; $\rho_{\sqrt2}$, $\rho_2$ denote Gaussian densities with standard deviation $\sqrt2$, 2 (line 114) |
| $v$, $v_x$ | standard normal potential (V/sigma) | §1 | sigma | Global: $V_x=\sigma g_x$; report's $v$ equals $g$ |
| $G_{xy}$ | Green function entry on current depleted graph; $G^{(x)}$ with $x$ deleted | §1.1, 1.3 | energies in sigma | global $G(z)=(H-z)^{-1}$; report's $G$ is relative to hopping $h$ and $v$ in sigma units |
| $S_x$, $\xi_x$ | Schur numerator sum and Schur shift | §1.1 | sigma | local |
| $s$ | fractional-moment exponent in $(0,1)$; $s=6/7$ in §2; per-band $s$ in §4 table | §1, §2.1, §4.1 | none | |
| $c$, $d(b)$, $c_s$ | $c=\mathbb E|v|^{-s}$, normalized shifted moment | §1 | | $c_s$ appears at line 228 and line 114 without separate definition (apparently $c$ at the given $s$); unclear |
| $M(r)$ | $\mathbf1_{r>0}\min(r^s,r^{s-1})$ | §1 | | CLASH: global $M=1/\sqrt{2\pi}$ |
| $f,g,H,W,U,D,e(b),\lambda,L,N$ | scalar certificate objects | §2 | | CLASH: $H$ is a function $H(k)$ here (global: Hamiltonian; also $H$ = interval length in (7), line 109); $L$ is loss in §2 but a length/radius in §3, §5 and $L=\mathbb E b_1$ in §6.2; $N$ is quadrature count in §2 table but $(2R+1)^2$ in §5.5; $D$ is $U/8$ in §2, $D_d$ endpoint sum in §3, $D_v$ in §5.3 |
| $\mu$ | walk growth constant 2.693851 | line 27 | | local |
| $a(h),A_h,a_*$, $q$, $t$ | edge weight, first-hop factor $ch^s/a(h)$, $q=\mu a(h)$, spatial rate $t=-\log q$ | §2.3, §3 | | CLASH: $t$ is the spatial rate in §3-§8, but physical time in §5.6/§6/§8 ($z=Jt$, $x=\sigma T$); line 94 warns about this; also $t$ as pole displacement $k^2h_0^2/u$ in §2.2. $a$ is also the shift in (1) |
| $S$ | unrestricted susceptibility bound $4\cdot3^{51}/(1-q)$ | §3.1 | | CLASH with $S_x$ in §1 |
| $C_h$, $U_0$, $W$, $C$, $B$, $X$ | explicit time constants | §3, §8 | | $B$ is also the slope in §1 and the antisymmetric operator in §6.1 |
| $Q$, $k$, $e$, $k_s(e)$ | tail-band contraction and multiplier floor; $e$ = lower energy edge | §4.1 | sigma | $k$ is also the effective coupling in §1-2 |
| $r$, $g_s$ | geometric ratio $>1$; constant $(s/2)^{s/2}(1-s/2)^{1-s/2}$ | §4.3 | | $r=h$-ratio in §2.3 |
| $p(x)$ | $\Pr(v>x)$ | §5.1 | | local |
| $m$, $m_0$ | expected root spectral mass bounds; $m=(2R+1)^2$ observation size in §8 | §5.1, §5.4, §8.3 | | CLASH $m$ |
| $F(i,j)$ | $\sum_{E\in I}|P_E(i,j)|^2$ | §5.2 | | cf. $F(z)$ in global (Brownian bridge range), unrelated; $F$ is also a constant in §8.4 |
| $B_l$, $b_l$ | sup-norm box of radius $l$; single-band exterior allowance | §5.2 | | |
| $P_R(t)$, $P_R(\infty)$ | escape from $B_R$ (sup-norm square radius $R$) | §3, §5.4 | | agrees with global; $d=R+1$ here (global $R=d-1$) |
| $\Pi_0$ | sample return plateau (squared HS projection of $R_0$) | §6.1 | | global $\Pi_{xo}$ is averaged over disorder; here "sample" and $\Pi_0$ without expectation in (8) |
| $P_E$ | spectral projection | §5.2 | | agrees |
| $z=Jt$, $w=\sigma/J$ | local J-unit variables | §5.6 | J units | CLASH: $z$ also complex energy in global $G(z)$ and tilt $z=2.26$ in §7 |
| $T$, $x=\sigma T$ | $T$: averaging window; $x$ dimensionless | §8 | | agrees with global $T$ (not $\log(JT)/\ell$); no $\tau$ used |
| $T_\epsilon$ | explicit time in (9) | §8.3 | | |
| $\mathrm{He}_n$ | probabilists' Hermite polynomials | §5.5, §6.3 | | |
| $\epsilon$ | target error in time bound; $\eta$ not used | §8 | | global $\eta$ unused |

Not used in this report: $W=M/\sigma$ (global density bound; $W$ here is a time constant, clash), $\tau$, $\ell$, $\bar p_T$, $p_t(x)$, $Q_d$, $C_d$, $k_d$, $V_d$. Benchmark cell: $\sigma=2.309J$, $R=10$ (agrees with global).

## 3. Definitions

- Signed allocation function $M(r)=\mathbf1_{r>0}\min(r^s,r^{s-1})$ (line 22), used in $|S|^s\le\sum_j|A_j|^sM(S/A_j)$.
- Normalized shifted fractional moment $d(b)=\mathbb E|v-b|^{-s}/c$, $c=\mathbb E|v|^{-s}$ (line 20).
- Edge weight $a_*=ch^s\lambda$ (at $h_0$); general $a(h)=ch^s[1-(1-\lambda)r^{2(1-s)}]$, $r=h/h_0$; first-hop factor $A_h=ch^s/a(h)$ (eq. 4).
- Walk contraction $q=\mu a(h)$, spatial rate $t=-\log q$, susceptibility bound $S=4\cdot3^{51}/(1-q)$ (§3.1).
- Tail-band multiplier floor $k_s(e)$ (§4.1) and band contraction $Q=4h^s/k$.
- Scalar certificate objects: $e(b)=\exp(-b^2/2-D|b|)$, $f$, $g$, $H(k)$, $W(u)$, loss $L$ (§2).
- 20-state SAW relaxation: heading plus signed run of at most two equal nonzero quarter-turns, reversal forbidden (line 180).
- Directed substitution coefficient sum $Z_i$ and $Z=\sum_iZ_i$ (§5.4); good atom: $\|1_{B_R}\psi_E\|^2\ge\beta$ (§5.5).
- Discrete tent $w(x)=\prod_j(1-|x_j|/11)_+$ (§5.2).
- HS-projection definition of the sample return plateau $\Pi_0$ (§6.1).
- Frozen benchmark witness: 355-term rational trial stored in scratch4/return_witness.json (§6.3).
- Escape-versus-return scoreboard intervals: for each of $\sigma/J\in\{21,12,6,4,2.309\}$ a pair [return interval], [escape interval for $R=10$] (lines 5-10).

## 4. Literature cited

| reference as cited | what is used | read or cited from memory |
|---|---|---|
| REPORT2 §3, §3.8 and (5)-(7), (8), (17), §7; REVIEW2 §§3-4, §6 | walk growth bound $\mu=2.693851$, suffix supersolution, finite-square plateau error, uniform escape bound, directed substitution, tail-band comparison | internal reports, read (referee also used them) |
| REPORT3 §8 (23)-(26); REVIEW3 | one-cut curvature estimate for time to plateau; failed benchmark version (23); spanning-tree sheet curvature | internal, read |
| Aizenman-Molchanov fractional moment, Poisson/subharmonic continuation | background; not cited by name in the report | not cited explicitly |
| Weyl eigenvalue bound, min-max, Schur product theorem, Mills inequalities, Bessel, Chernoff, mean ergodic theorem, Mehler formula, Taylor cosine bound | standard tools | cited from memory (standard) |

No external papers are cited by name in this report.

## 5. Corrections and caveats

Referee corrections: none. All 17 rows of REVIEW4 are "Correct as written". Referee remarks that are not corrections: (i) the 11.85 certificate has margin only $2.6\times10^{-7}$ (REVIEW4 L61); (ii) coefficient 4 in $|v|^s\rho_{\sqrt2}\le4\rho_2$ is conservative (L71); (iii) report's original script integer conversions used an extra unit outward; referee reran with explicit endpoint hulls and an elementary $\Gamma(1/m)$ enclosure, loss bounds identical (L55); (iv) line 213's "envelope decreases thereafter" is verified for $x\ge e$ (L123).

Caveats stated by the report itself:
- Results concern the infinite lattice; "the central-band benchmark plateau is undetermined" (line 14). The benchmark width .01 for the scoreboard interval at 2.309 is "open" (line 10); at 2.309 the spatial series for $|E|<3.46\sigma$ "still lacks a small remainder"; finite-torus values near .4 do not narrow the proved intervals (line 228).
- S2 at 21: "The earlier sampling interval for return remains more informative" (line 6) (earlier sampling result, not used in any certificate).
- No benchmark time bound: neither (23) of REPORT3 nor a benchmark version of (9) is obtained (line 220); (9) holds only for $\sigma/J\ge11.85$ and sacrifices usable time scales near the threshold (line 212).
- S1 threshold 11.85, not 8; disorder 8 is blocked for the verification route only, not a necessity theorem (line 228).
- Rate bracket at 21: neither a limiting rate nor the ratio-two target follows (line 191).
- Escape upper endpoints at 12, 6, 4, 2.309 are close to 1 ([...,.96868], [...,.98835], [...,.99867], [...,.99999750]) and are probability bounds only.
- Numerical component: the least-squares fits and parameter searches choose parameters only; every certificate is an exact integer/interval evaluation (lines 176, 224); no production disorder fields or walk enumerations were generated (line 224). Failed approaches and a diamond-minorant pilot check (scratch4/diamond_pilot.py/.out, numerics only, no scoreboard endpoint) are in line 226.
- The statement in line 27 that a quantitative-loss form of (1) "gives the whole half-line in disorder" is an unproved remark.
- Notation hazards: $t$ is a spatial rate in §3-§8 and physical time in §5.6/§8 (line 94 flags it); $\sigma$ vs $J$ units switch in §5.6 and §6.3 (line 153 and line 176).
- Ambiguity: the table at line 116 column "Further edge here" for 21 and 12 says "full spectrum" (relies on §3 covering the center, line 103); the symbol $c_s$ at line 114 and 228 is not separately defined.

## 6. One paragraph

REPORT4 replaces earlier sampling-based or probabilistic estimates by deterministic, explicit bounds for the Gaussian square lattice. It proves exponential localization with explicit constants for $\sigma/J\ge11.85$ using a signed two-site fractional-moment recursion checked by an exact integer certificate, extends band localization into the tails at lower disorder, and from these derives certified two-sided intervals for return and escape plateaus at $\sigma/J=21,12,6,4,2.309$. It also gives an explicit time to reach the plateau (for $\sigma/J\ge11.85$, log-power 2), a bracket on the spatial escape rate at 21, and an obstruction showing the method cannot reach disorder 8. The benchmark cell remains only bracketed, with no time bound.
