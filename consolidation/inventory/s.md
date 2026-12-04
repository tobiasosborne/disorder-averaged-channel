# Inventory of REPORT2 (prefix `s`)

Source: theory/large_t/REPORT2.md (325 lines) and referee report theory/large_t/REVIEW2.md (136 lines). Line numbers below refer to the files as read (REPORT2 = R2, REVIEW2 = V2).

Report conventions (R2 line 3): D = derived here, P = established with reference, N = numerical check, C = judgment/open question; a label covers its paragraph or numbered step. Energies in the proofs are in units of sigma (h = J/sigma, potential density = standard normal rho, dimensionless time = sigma t). Probabilities in tables are for a site launch. V2 table (lines 1-20) is a claim/verdict table; V2 sections 1-7 (lines 26-136) are the argument. V2 verdicts use h > 0 and dimensionless energy.

## 1. Nodes

#### s-plateau-identity
- Title: Plateau as atomic weight; signed site-set series
- Kind: theorem
- Statement: Let mu_{x0} be the complex spectral measure of H for the pair (x, 0). The Cesaro (and Abel, window density $2\eta e^{-2\eta t}$) time average of the population tends, by dominated convergence (kernel bounded by 1, tends to indicator of equal energies; finite total variation $|\mu_{x0}|(\mathbb R)\le1$), to the atomic part, at every disorder and also with continuous spectrum:
  $\Pi_x=\mathbb E\sum_E|\langle x|P_{\{E\}}|0\rangle|^2$, $P_R(\infty)=1-\sum_{x\in B_R}\Pi_x$ (eq. 1). The sum of exterior atomic weights equals the escape when the root spectral measure is pure point (proved in the range of the spatial certificate, see s-spatial-rate-bracket and s-energy-resolved-certificate). Static series: for finite U with induced Dirichlet graph, $F_U(x)=\mathbb E\sum_j|u_j(0)u_j(x)|^2$ (zero if an endpoint is missing or disconnected), $F_U(A)=\sum_{x\in U\cap A}F_U(x)$, $A=B_R^c$; signed weight $W_S(A)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F_U(A)$ and $F_{B_L}(A)=\sum_{S\subseteq B_L}W_S(A)$ (eq. 2). Components of S away from the root cancel (binomial theorem); only rooted, connected, embedded site sets contribute; orientations and translations relative to the root count separately. Also: distinct connected restrictions have almost surely disjoint spectra; eigenvalues are a.s. simple; generic eigenvectors are nonzero at every vertex (proof via irreducibility of the multi-affine polynomial $\det(\mathrm{diag}\,v+hA)$ and resultants in E). Disconnected restrictions can share their root component exactly. Counter-statement proved: the stronger conjecture that different exact-support amplitudes are orthogonal after time averaging is false; for a bond incident to 0 at return, the exact-support amplitude is bond propagator minus singleton propagator and its Cesaro inner product with the singleton is $-1$.
- Source: REPORT2 §1 steps 1-4, eqs (1)-(2), lines 29-45
- Label in the report: Derived here (step 1 labelled P/D; step 3 labelled D; finite-patch Moebius inversion described as standard in linked-cluster work)
- Depends on: (i) none (this node is the root). (ii) REPORT.md §8.3 ("Earlier discussion") for the spectral-measure form of Wiener's theorem; M14 and M25 (bench/methods) used finite rooted clusters; pure-point statement uses s-spatial-rate-bracket (7) and s-energy-resolved-certificate. (iii) Wiener's theorem (spectral-measure proof); Gauss's lemma; linked-cluster expansions.
- Referee: Correct as written (V2 table lines 9; V2 §2 lines 72-74). Referee adds: the complement of retention is always the escape; it equals the sum of exterior atomic weights when the root measure is pure point; V2 §4 line 94 shows total expected atomic mass is one (so pure point a.s.) from (7).
- Checks: none numerical for this node; the bond cross term $-1$ is an exact computation, re-derived by referee (V2 line 74).
- Proof length: about 15 lines (R2 lines 31-45, step 3 alone is about 6 lines)

#### s-graph-integral-formula
- Title: Gaussian-integrated weight on a connected graph
- Kind: formula
- Statement: Fix connected U with k sites, root 0. Normalize a real eigenvector by $u_0=1$, sum over signs of the other entries, $z_i=\log|u_i|$, $q_i=\sum_{j\sim i}u_j/u_i$, $D=\sum_iu_i^2$. Every eigenpair gives $v_i=E+hq_i$ (and conversely). With $\tau(u)=\sum_T\prod_{ij\in T}u_iu_j$ over undirected spanning trees, the absolute Jacobian from (E,z) to v is $h^{k-1}D|\tau(u)|/\prod_iu_i^2$ (matrix-tree theorem for weighted Laplacian with conductances $hu_iu_j$, including sign changes). Integrating the common energy (Gaussian), for every k (with unit empty tree):
  $F_U(x)=\frac{h^{k-1}}{(2\pi)^{(k-1)/2}\sqrt k}\sum_{\rm signs}\int_{\mathbb R^{k-1}}\exp[-\tfrac12h^2\sum_i(q_i-\bar q)^2]\frac{|\tau(u)|u_x^2}{D\prod_iu_i^2}dz$ (eq. 3). On a path of d edges: $y_i=\log|u_i/u_{i-1}|$, $S_i=\sum_{m\le i}y_m$, $S_0=0$, ratios $r_i=u_i/u_{i-1}$; for endpoint-to-endpoint transfer the rational factor is $e^{S_d}/\sum_{i=0}^de^{2S_i}$, the q vector is $(r_1,1/r_1+r_2,\dots,1/r_{d-1}+r_d,1/r_d)$, no cancellation between tree terms. First nonzero site-number term for square escape is four copies of this d-edge integral, $d=R+1$. Caveat: unbounded log-amplitude coordinates prevent a termwise Taylor expansion at h=0.
- Source: REPORT2 §2 steps 1-3, eq. (3), lines 47-60 (equivalent cofactor form in §1 step 2, lines 41)
- Label in the report: Derived here
- Depends on: (i) s-plateau-identity (a.s. simple spectrum, nonzero eigenvector components, degeneracies have probability zero). (ii) none. (iii) matrix-tree theorem; area formula.
- Referee: Correct as written (V2 table line 10; V2 §2 lines 76).
- Checks: Square plaquette at sigma/J=4, opposite endpoints: (3) gives 0.08186(6), independent exact diagonalization 0.08202(15) (R2 line 62; scratch2/cycle_check.py, scratch2/cycle_check.out). Checks the cyclic-graph Jacobian. Referee did not rerun this.
- Proof length: about 12 lines (R2 lines 49-60)

#### s-spatial-remainder
- Title: Volume-uniform remainder for grouped animal series
- Kind: bound
- Statement: Notation $c_s=\mathbb E|v|^{-s}=2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi$, $a_s=h^sc_s$, $0<s<1$. (a) Fractional-moment path bound: $\mathbb E|G_{ij}|^s\le c_s\sum_{\gamma:i\to j}a_s^{|\gamma|}$ over vertex-self-avoiding paths (including length zero), for $z=E+i\eta$ on any depleted graph. (b) With $X=\sum_{\gamma:0\to*}a_s^{|\gamma|}$ and $D_L=\sum_{\gamma:0\to*,\|\gamma_{\rm end}\|_\infty\ge L}a_s^{|\gamma|}$; if $a_s\mu_{\rm SAW}<1$ then $D_L\le4e^{-\theta L}X_\theta$ ($X_\theta$ with weight $e^{\theta x_1}$). (c) Root integrand for any site projection A: $f_A(E,\eta)=(P_{\eta n^2}*\rho)(\Re\zeta)\|Au\|^2/n^2$ (eq. 4), with $w=(H^{(0)}-z)^{-1}h\mathbf 1_{j\sim0}$, $u=(1,w)$, $n^2=1+\|w\|^2$, $\zeta=z+h\sum_{j\sim0}w_j$, $\Im\zeta=\eta n^2$. (d) $\mathbb E\|w_L-w_{\rm big}\|^{s/2}\le h^{s/2}\sqrt{2D_L(8L+4)c_sX}$ (eq. 5). (e) $|f_A(w)-f_A(w')|\le C_h\min(1,\|\Delta w\|)$ with $C_h=3\|\rho\|_\infty+2h\|\rho'\|_\infty$, uniformly in A and $\eta>0$. (f) Root spectral mass outside $[-K,K]$, $K>4h$, is at most $2e^{-(K-4h)^2/2}$, uniformly in volume. (g) Remainder: for $\Pi(A)$ a kernel element, finite retention, or complementary escape,
  $|\Pi(A)-\sum_{S\subseteq B_L}W_S(A)|\le4e^{-(K-4h)^2/2}+2KC_hh^{s/2}\sqrt{2D_L(8L+4)c_sX}$ (eq. 6). With $K=4h+\sqrt{\theta L}$ the bound is $O_h((1+L)e^{-\theta L/2})$; grouping animals by first containing square gives absolutely summable shell sums. Not proved: absolute summability over individual animals ordered by size. Hypothesis: an admissible $s$ and $\theta$ with $a_s\mu_{\rm SAW}<1$ (this is the "certified range", sigma/J >= 17.40 proved in s-saw-threshold). Independent of the earlier estimate (3) for uncut simplices of REPORT.md.
- Source: REPORT2 §3 steps 1-7, eqs (4)-(6), lines 64-93
- Label in the report: Derived here (step 1 "rederives the part of the fractional-moment method used here")
- Depends on: (i) s-plateau-identity (eq. 1 for the limit eta -> 0). (ii) none. (iii) Aizenman-Molchanov fractional-moment method; Schenker (link only); Schur complementation; Chernoff inequality.
- Referee: Correct as written (V2 table line 11; V2 §3 lines 80-84). Referee notes steps 4-5 need no cross-box independence (V2 line 82) and that (6) gives the escape directly even before pure point type is known (V2 line 84).
- Checks: none numerical here; certificate numbers are in s-saw-threshold.
- Proof length: about 28 lines (R2 lines 66-93)

#### s-saw-threshold
- Title: Certified contraction ratio 17.40, tail at 21
- Kind: bound
- Statement: Counting self-avoiding walks that keep the last 15 steps self-avoiding (first heading normalized east, relative turns by three symbols) bounds all true walks; exact integer iteration verifies $Mv\le2.693851v$ on 1,604,149 legal words with $v=\sum_{j=0}^{35}M^j\mathbf 1$, so $\mu_{\rm SAW}\le2.693851$. Minimizing $(2.693851c_s)^{1/s}$ gives 17.39754 near $s=0.67057$; hence a sufficient ratio $\sigma/J\ge17.40$ (certified at $s=2/3$ with the rational check). Using the true connective constant would be slightly better. Even perfect unweighted SAW counting cannot reach 12 with this absolute-value test: eastward walks with monotone vertical stretches per column have growth $1+\sqrt2$ (column generating function $z(1+z)/(1-z)$), which alone requires a ratio above 14. Constants at 21: block counting with blocks of 17 steps, 31,164,683 extensions of an east edge, $X_\theta\le1+a_s(e^\theta,1,e^{-\theta},1)(I-a_s^{17}M_{17})^{-1}\sum_{j=0}^{16}a_s^jM_j\mathbf 1$; at $s=2/3$, $e^\theta=1.43$, rational bound $a_s<0.3275$ gives $X<17$, $X_\theta<205$. With $K=9$, eq. (6) at $L=224$ is below $4\cdot10^{-13}$ for each requested probability. At $L=12$ the usable bound is only the probability range. Floating-point optimization gives a stronger admissible spatial exponent near 0.379 at 21. Statement of scope: this is a sufficient condition for the proof method, not a threshold of the model.
- Source: REPORT2 §3 steps 8-9, lines 95-102; summary lines 7, 13, 25
- Label in the report: mixed (D/N: derived criterion with computer-assisted integer/rational certificates)
- Depends on: (i) s-spatial-remainder (the criterion $a_s\mu_{\rm SAW}<1$ and eq. 6). (ii) none. (iii) submultiplicativity of SAW counts.
- Referee: Correct as written (V2 table lines 12-13; V2 §3 lines 86-90). Referee reran and reproduced 1,604,149 states and 2.693851; minimizer $s=0.6705704147$, $\sigma/J=17.3975350869$, value 17.3994187502 at $s=2/3$; monotone-column bound gives 14.7415307503; block histogram reproduced byte-for-byte; $K=9,L=224$ bound below $3.590\times10^{-13}$. One separate item judged Wrong (V2 table line 14): a comment in `scratch2/exact_cert.py` giving the two-box energy tail as $4\times10^{-17}$; the Chernoff expression at $K=9$ is $5.62031\times10^{-17}$; the code actually uses the valid allowance $6\times10^{-17}$ so there is no effect on results (V2 line 90). Referee also notes that the floating-point maximal tilt for the block test is 0.3789836, so a strictly smaller tilt must be used in an admissible bound.
- Checks: integer transfer (scratch2/memory.cpp, scratch2/memory.out); block enumerator (scratch2/block.cpp, scratch2/blocks.dat); exact-rational certificate (scratch2/exact_cert.py, scratch2/certificate.out); referee reruns in theory/large_t/review2_scratch/memory.out, scalar_checks.out/.py, exact_cert.out, certificate.out.
- Proof length: about 15 lines (R2 lines 95-102) plus computer certificates

#### s-spatial-rate-bracket
- Title: Exponential bracket for plateau escape
- Kind: bound
- Statement: Let $d=R+1$. (Upper, every time; eq. 7) For $K>4h$ and $D_d$ as in s-spatial-remainder,
  $\sup_tP_R(t)\le[\sqrt{2K\|\rho\|_\infty D_d}+\sqrt2e^{-(K-4h)^2/4}]^2$; also with the supremum inside the expectation. With $K=4h+\sqrt{2\theta d}$ this is $O_h((1+\sqrt d)e^{-\theta d})$. Consequences: total mean atomic weight is one; any growing $R(t)\to\infty$ has vanishing instantaneous escape. (Lower, plateau; eq. 8) With $K_0=4h+3$, $l$ chosen so that $2K_0\|\rho\|_\infty D_{l+1}<1/4$, $w:=1/(4|B_l|)$, $b=3+(K_0+\sqrt{2/\pi})/h$: $P_R(\infty)\ge(w^3/8)b^{-2d}$. Together (7) and (8) bracket the lower and upper inverse exponential rates between $\theta$ and $2\log b$; e.g. at 21 the certified tilt gives 0.3577 and the upper endpoint is below 9 (referee: $\theta=\log1.43=0.3576744$, $2\log b=8.92619$). These concern decay of probability only. Hypothesis: admissible $s,\theta$ as in s-spatial-remainder.
- Source: REPORT2 §4 steps 1-3, eqs (7)-(8), lines 106-121
- Label in the report: Derived here
- Depends on: (i) s-spatial-remainder (walk bound, eqs 4-6), s-plateau-identity (eq. 1). (ii) none. (iii) Holder, Markov, Cauchy-Schwarz, Minkowski.
- Referee: Correct as written (V2 table line 15; V2 §4 lines 94-96). Referee adds: the substitution path uses a random coefficient at most once per column, so expectations factor pathwise; bounding $|E|$ by $K_0$ before averaging is essential; first-step bound $[2+(K_0+\sqrt{2/\pi})/h]b^{n-1}+b^{n-2}\le b^n$.
- Checks: none numerical.
- Proof length: about 15 lines (R2 lines 106-121)

#### s-relative-rate-asymptotics
- Title: Relative-error counting and rate bounds
- Kind: theorem
- Statement: (Eq. 9) Fix any $c>4\log(b)/\theta$, $L=\lceil cd\rceil$, $0<\delta<c\theta/2-2\log b$. Then $P_R(\infty)=[\sum_{S\subseteq B_L}W_S(B_R^c)](1+O_{h,c,\delta}(e^{-\delta d}))$, obtained by dividing (6) by (8): a count with relative precision even for exponentially small escapes. Not established: a single limiting rate or a prefactor (needs asymptotics of the count as d grows); there is no proof that directed ket-bra pairs dominate at fixed h; the positive tilted walk transfer gives only one bound on the rate. (Small h, R large first; unnumbered display, step 5) With $\ell=\log(1/h)$, $s=1-1/\ell$ (so $a_s=e\sqrt{2/\pi}\,h\ell[1+O(1/\ell)]$), all $\theta$ with $a_s(2+2\cosh\theta)<1$ admissible:
  $\ell-\log\ell-\log(e\sqrt{2/\pi})+O(1/\ell)\le\liminf_{R\to\infty}\frac{-\log P_R(\infty)}{R+1}\le\limsup_{R\to\infty}\frac{-\log P_R(\infty)}{R+1}\le2\ell+2\log(3+\sqrt{2/\pi})+O(h)$. These take R large first; the coefficient asymptotic (s-axial-coefficient) takes the limits in the other order. Upper and lower exponent bounds do not coincide; the fixed-disorder inverse rate and prefactor are not evaluated.
- Source: REPORT2 §4 steps 4-5, eq. (9) and unnumbered display, lines 123-137; summary line 13
- Label in the report: Derived here
- Depends on: (i) s-spatial-remainder (eq. 6), s-spatial-rate-bracket (eq. 8). (ii) none. (iii) none beyond standard.
- Referee: Correct as written (V2 table line 15; V2 §4 line 98). Referee notes the finite-box probability is positive for all sufficiently large d so the logarithm is valid, and gives $b=7+(3+\sqrt{2/\pi})/h$.
- Checks: none numerical.
- Proof length: about 8 lines (R2 lines 123-137)

#### s-fixed-distance-scaling
- Title: Fixed-distance order $h^d\log^{d-1}$ (Theta bound)
- Kind: theorem
- Statement: Fix $d=R+1\ge1$ ($d=|x|_1$ for the endpoint). (Step 1) For fixed $0<s<1$, small h: $X=O(1)$, $D_L=O_L(h^{sL})$ (at most $4\cdot3^{n-1}$ paths of length n); with $K=4h+\sqrt{2m\log(1/h)}$ in (6), a sufficiently large fixed L gives lattice error $O(h^m)$ for any m; no expansion uniform in R. (Step 2) With $r=u_x/u_0$, $v_0=E+a_0+gr$, $v_x=E+a_x+g/r$, $D(r)=1+r^2+\|w_0+rw_x\|^2$, the energy integrand is $I(E)=\int_{\mathbb R}\frac{|g|\rho(E+a_0+gr)\rho(E+a_x+g/r)}{D(r)}dr$ (eq. 10), bounded by both $\pi\|\rho\|_\infty^2|g|$ and $\|\rho\|_\infty$. (Step 3, upper) $F_U(x)=O_U(h^d\log^{d-1}(1/h))$ (eq. 11), via $s=1-1/\log(1/h)$, so $h^s=eh$, $c_s=O(\log(1/h))$, and a widened-density (variance two) energy envelope $2^{k/2}\exp[-(|E|-4h)_+^2/4]$. (Step 4, lower) $F_U(d,0)\ge c_Uh^d\log^{d-1}(1/h)$, from detunings in $[h^\alpha,1]$, $0<\alpha<1/(d+1)$. (Step 5, lattice) $P_R(\infty)=4\Pi_{(d,0)}+O_R(h^{d+1}\log^d(1/h))=\Theta_R(h^d\log^{d-1}(1/h))$ (eq. 12). This identifies which endpoints dominate; it does not by itself identify the coefficient. Neighbour: $\Pi_{e_1}=(\sqrt\pi/2)h+o(h)$ and $\Pi_0=1-2\sqrt\pi h+o(h)$ (extends finite-graph first-order result AM-7 to the infinite-lattice time-averaged kernel).
- Source: REPORT2 §5 steps 1-5, eqs (10)-(12), lines 139-168
- Label in the report: Derived here
- Depends on: (i) s-spatial-remainder, s-plateau-identity, s-graph-integral-formula. (ii) REGISTER.md AM-3 and AM-5 to AM-8 (finite-graph first-order results; AM-7 extended). (iii) none beyond standard.
- Referee: Correct as written (V2 table lines 6-7; V2 §1 lines 28-40). Referee notes four exterior sites at Manhattan distance d because equality of $|x|_1$ and $|x|_\infty$ forces one coordinate to vanish; $D(r)\ge1+r^2$.
- Checks: none numerical in this node (see s-axial-coefficient for the d=2,4 lattice checks).
- Proof length: about 28 lines (R2 lines 141-168)

#### s-straight-trimer
- Title: Straight-trimer weight has extra logarithm
- Kind: obstruction
- Statement: For the three-site straight path with $u=v_{\rm mid}-E$: $g=a_0=a_x=h^2/u$, $D=1+r^2+(h/u)^2(1+r)^2$. Then $W_{\rm straight\ trimer}(x_{\rm end})\sim h^2\log(1/h)/\sqrt3$. Hence an individual embedded linked weight need not be $O(h^{|S|-1})$; the extra logarithm is invisible in a fixed-time power count. The leading behavior of arbitrary signed animal weights is left open.
- Source: REPORT2 §5 step 6, lines 170-174
- Label in the report: Derived here
- Depends on: (i) s-graph-integral-formula (common energy integral as in (3)). (ii) none. (iii) none.
- Referee: Correct as written (V2 table line 8; V2 §1 line 42). Referee gives intermediate form $a=h/u$, denominator $(1+a^2)(1+r^2)+2a^2r$, integrated inverse $\pi/\sqrt{1+2a^2}$; the $h<|u|<1$ region gives $2\pi/(2\pi\sqrt3)=1/\sqrt3$, other regions $O(h^2)$.
- Checks: none recorded specifically (trimer quadrature of s-numerics-finite-square-tables uses a related graph formula).
- Proof length: about 5 lines (R2 lines 170-174)

#### s-axial-coefficient
- Title: Leading coefficient from axial bridge volume
- Kind: theorem
- Statement: For every fixed integer $d\ge1$, with $\ell=\log(1/h)$, as $h\downarrow0$:
  $P_{d-1}(\infty)\sim4C_dh^d\ell^{d-1}$, $C_d=\frac{2^{d-1}\pi}{(2\pi)^{d/2}\sqrt{d+1}}\frac1{d!}\sum_{j=0}^{\lfloor d/2\rfloor}(-1)^j\binom dj(d-2j)^{d-1}$ (eq. 13). Each of the four axial minimal paths contributes the same coefficient after all internal returns are summed, and equals the bare path integral regardless of the fixed surrounding square. The combinatorial factor is $2^df_d(0)/d$, $f_d$ the density of the sum of d independent uniform $[-1,1]$ variables (central slice of the cube, divided by d via cyclic shifts; $2^d$ ratio signs, $\int dv/(2\cosh v)=\pi/2$). Error order: relative $O_d(\ell^{-1/4})$ at fixed d (stated in the one-page summary as $P_R(\infty)=4C_dh^d\log^{d-1}(1/h)[1+O_d(\log^{-1/4}(1/h))]$). Iterated limit (h to 0 first, then $d\to\infty$): $C_d=\sqrt{3\pi/8}\,(\sqrt{8/\pi})^d/d^2\,(1-\frac{13}{20d}+O(d^{-2}))$ (eq. 14), from $f_d(0)=\sqrt{3/(2\pi d)}(1-3/(20d)+O(d^{-2}))$. Values: $C_4=0.379607$, $C_{11}=1.447370$. Proof components: unique geodesic term $g_*=h^d/\prod_{i=1}^{d-1}p_i$ with inverse Schur pivots $p_i$ (unit Jacobian triangular change of variables); logarithmic variables $p_i=\pm h^{t_i}$; right-to-left elimination (valid while $t_j<2$); eigenvector exponents $A_i=i-\sum_{j\le i}t_j$ and $B_{ki}=d+i-2k-\sum_{j=k}^{d-1}t_j-\sum_{j=k+1}^it_j$; limit integrand $\pi\rho(E)^{d+1}$ on the polytope $0<t_i<2$, $A_i>0$, $B_{ki}>0$; forced-pair control of noncompact ratio coordinates. Scope caveat (report, line 223): none of the fixed-graph constants is uniform in d; the iterated-limit formula (14) suggests a per-step factor $\sqrt{8/\pi}\,h\log(1/h)$ at very strong disorder, but exchanging the limits could change it, and a joint-limit estimate is required before using this for an inverse localization length at a specified disorder.
- Source: REPORT2 §5.1 steps 1-8, eqs (13)-(14), lines 176-217; summary line 13; caveat line 223
- Label in the report: Derived here (the d to infinity remark and the localization-length suggestion are labelled C)
- Depends on: (i) s-fixed-distance-scaling (steps 1-5, eq. 10, eq. 12), s-spatial-remainder (widened-density bound, eq. 6), s-graph-integral-formula (path form of eq. 3). (ii) none. (iii) none beyond standard (Fourier inversion for $f_d(0)$).
- Referee: Correct as written (V2 table lines 3-5; V2 §1 lines 44-68). Referee: (13) check $C_1=\sqrt\pi/2$ consistent; quartic Fourier term gives $-27/(180d)=-3/(20d)$, combined with $(d+1)^{-1/2}$ gives $-13/(20d)$; error bound is $O_d(\sqrt{\log\ell}\,\ell^{-1/3})\subset O_d(\ell^{-1/4})$ at fixed d. A typo in V2 (line 59, "qquad") is cosmetic.
- Checks: (R2 line 219) integration of the pivot inequalities in step 4, central cube-slice volumes d=2..11 (scratch2/bridge.py, scratch2/bridge.out), sensitive to missing right-injection constraints. (R2 line 221) full escape divided by $4h^d\ell^{d-1}$, d=2 on 9x9 open patch at $\sigma/J=10^2,10^4,10^8$: 0.7701(87), 0.6043(94), 0.5830(98) vs $1/\sqrt3=0.57735$; d=4 on 13x13: 0.823(17), 0.452(14), 0.386(16) vs 0.379607; each 24,576 two-endpoint importance draws (scratch2/asym_2_100000000.out, scratch2/asym_4_100000000.out). Referee (V2 §7 lines 124-132): axial transfer $F_{B_3}((2,0))/(h^2\log(1/h))$ on 7x7 open patch from full eigenvectors, 12 scrambles of $2^{14}$ points: 0.6243(28), 0.61327(66), 0.60186(52) at $h=10^{-2},10^{-4},10^{-6}$, declining toward 0.5773503 (visible finite-h correction) (review2_scratch/patch_ed.py, patch_ed.out). Referee says no infinite-volume or high-precision claim relies on it.
- Proof length: about 45 lines (R2 lines 189-217)

#### s-cesaro-rate
- Title: Cesaro approach rate to the plateau
- Kind: bound
- Statement: In the range of (6), for dimensionless T and uniformly over site projections A (arbitrary site sets approximated by finite subsets using (7)):
  $|T^{-1}\int_0^Tp_t(A)dt-\Pi(A)|=O_h((1+\log T)^{13/2}/T)$, $T\ge2$ (eq. 15), also in total variation of the populations. Proof structure: cut at $L=\lceil(8/\theta)\log(T+2)\rceil$; Duhamel for deleted bonds; finite-patch eigenvalue counting $N=(2L+1)^2$, off-diagonal coefficient sum $\le\sqrt N$, minimum spacing handled by a Minami-type estimate $\Pr(g_{\min}<r,\|H\|\le K)\le C(K+1)N^2r$, $K=4h+\sqrt{8\log(T+2)}$. Corollary: for a square of radius $R(T)=o(\log T)$ held fixed in each averaging window, (8) and (15) give relative convergence of the Cesaro escape to $P_{R(T)}(\infty)$; for a moving square observed instantaneously, (7) gives only the upper bound. No pointwise convergence law at fixed R and no universal oscillation frequency is claimed.
- Source: REPORT2 §6 steps 1-4, eq. (15), lines 227-238
- Label in the report: Derived here (step 3 labelled P/D)
- Depends on: (i) s-spatial-remainder, s-spatial-rate-bracket (eqs 7, 8). (ii) none. (iii) Minami (CMP, doi 10.1007/bf02099544); Combes-Germinet-Klein-type generalized eigenvalue counting (doi 10.1007/s10955-009-9731-3).
- Referee: Correct as written (V2 table line 16; V2 §5 lines 102-104). Referee verifies the needed Minami-type bound directly by rank-one interlacing ($\mathbb E[N_I(N_I-1)]\le(\|\rho\|_\infty N|I|)^2$) without invoking a level-statistics theorem; exponent $13/2$ = 5 from $N^{5/2}$ + $1/2$ from $K+1$ + 1 from the reciprocal integral; bad-spectrum probability $O(N(T+2)^{-4})$.
- Checks: none numerical.
- Proof length: about 12 lines (R2 lines 227-238)

#### s-simplex-cone-bound
- Title: All-order cone-extension error on fixed box
- Kind: bound
- Statement: On a fixed patch of k sites, the all-order error from extending residence simplices to their cones is bounded by $\sum_{j\ge0}\exp(16Jtv_j-2(\sigma t)^2v_j^2/k)$, $v_j=1+j/8$ (eq. 16). Reason: on $v\le s<v+1/8$ the comparison simplex of side $2v-3/4$ dominates the absolute extension polynomial; total mass $(2v-3/4)^{m+n}/(m!n!)$; word multiplicities sum to at most $e^{16Jtv}$; $\|u\|^2\ge4v^2/k$ (referee's reading: $\|u\|^2\ge4s^2/k$). Consequence: all orders retained at any positive disorder on a fixed support box; with $L=O(\log t)$ in the strong-disorder range the error is superexponentially small in t. Scope: no signed full-lattice extension estimate at the benchmark follows. Unit mixing: the formula contains both Jt and sigma t in physical time.
- Source: REPORT2 §6 step 5, eq. (16), lines 240-245
- Label in the report: Derived here
- Depends on: (i) s-spatial-remainder (discarded exterior controlled by choice of L). (ii) REPORT.md (residence polynomial and comparison simplex) for the simplex construction. (iii) none.
- Referee: Correct as written (V2 table line 17; V2 §5 line 106).
- Checks: none numerical.
- Proof length: about 4 lines (R2 lines 240-245)

#### s-bhk-cofactor-and-parts
- Title: Cofactor tree identity; fixed-time integration by parts
- Kind: formula
- Statement: (a) Brydges-van der Hofstad-Konig (BHK) Theorem 2.1 gives the fixed-time, fixed-range torus integral with a differential cofactor for a conservative Markov generator; continuation to the imaginary hopping is done via a generator $z(A-D)$ for real $z>0$ with occupation weight $e^{z\sum_iD_il_i}$ cancelling holding factors; the hopping-word integral is entire in z by the factorial bound. (b) Last-exit trees to all orders (using BHK Prop. 2.5(iii) derivative-free form): with $s_i=\sqrt{l_i}e^{-i\theta_i}$, $C_{ij}=K_{ij}s_j/s_i$, $M=-K+\mathrm{diag}(\sum_jC_{ij})$, $\mathrm{adj}(M)_{ab}=(s_a/s_b)\sum_{T\to b}\prod_{ij\in T}C_{ij}$; the coefficient of the hopping monomial $\prod K_{ij}^{k_{ij}}$ against residence monomial $\prod_il_i^{d_i-1+\delta_{ib}}$ is $\sum_{T\to b}\prod_{ij}1/(k_{ij}-\mathbf1_{ij\in T})!=\tau_b(k)/\prod k_{ij}!$. (c) For smooth F, W without explicit T dependence: $I_T(W\partial_iF)=\partial_TI_T(WF)-I_T(F\partial_iW)-I_{T,i=0}(WF)$ with $I_T(f)=\int_{l\ge0}\delta(T-\sum l_i)f(l)dl$. Scope: the identity organizes faces but yields no bound on the full signed exterior at 2.309; the sum rule from normalization has not given a bound on a partial shell sum. Not used in the plateau theorems.
- Source: REPORT2 §6, paragraphs "Relation to local-time work", "The cofactor produces the last-exit trees", "The fixed-time constraint in integration by parts", lines 247-259
- Label in the report: P/D for (a) (literature plus continuation argument); D for (b), (c)
- Depends on: (i) none. (ii) REPORT.md (Euler-trail multiplicity and dwell density); LIT_local_times.md (local note). (iii) BHK Theorem 2.1 and Proposition 2.5(iii), doi 10.1214/009171906000001024.
- Referee: Correct as written (V2 table line 18; V2 §5 lines 106-110). Referee could not independently check the full texts or bibliographic details of BHK offline; relies on the supplied local note.
- Checks: independent exact-rational plaquette check through degree seven verifying the cofactor orientation (scratch_bhk/bhk_expand.py), run by the report author (R2 line 253). Referee did not rerun it.
- Proof length: about 12 lines (R2 lines 247-259)

#### s-cone-corollary
- Title: Window error for earlier signed cone count
- Kind: bound
- Statement: Let $r(T)$ be the applicable instantaneous error bound of REPORT.md at physical time T, and average the corresponding cone count on $[T,2T]$. In the range of (15), its absolute error as an estimate of the static plateau for any fixed box is $O_h((1+\log(\sigma T))^{13/2}/(\sigma T))+r(T)$ (window = twice the Cesaro average to $2T$ minus that to T; instantaneous bound decreasing on the window). Usable: finite-degree count for $\sigma/J\ge17.40$, all-order count for $\sigma/J\ge21$. For $12\le\sigma/J<17.40$ only the reviewed qualitative window limit holds. This is the only place using the prior cone-extension theorem.
- Source: REPORT2 §6, "Corollary for the original signed walk count", lines 261-265
- Label in the report: P/D (depends on results of REPORT.md as reviewed)
- Depends on: (i) s-cesaro-rate. (ii) REPORT.md (3), the finite-degree variant at 12, and §8.3 including constants, as confirmed by REVIEW.md. (iii) none.
- Referee: Correct as written (V2 table line 18; V2 §5 line 106, "The window corollary follows by writing the $[T,2T]$ average as twice the average to $2T$ minus the average to T").
- Checks: none.
- Proof length: about 3 lines (R2 lines 261-265)

#### s-energy-resolved-certificate
- Title: Fractional-moment certificate in energy tails
- Kind: theorem
- Statement: At arbitrary $h>0$, take $s=3/4$, $E_0=5+12h$, bounded interval I with $|E|\ge E_0$ throughout. (1) Restricted limit $\Pi_I(x)=\mathbb E\sum_{E\in I}|\langle x|P_{\{E\}}|0\rangle|^2$ is justified without any assertion about the central band. (2) Under the density tilted by $|v-\zeta|^{-s}$, $\Pr(|v|>a)\le20e^{-a^2/4}$ uniformly in complex $\zeta$ (prefactor below 19); multiplying a Green element by $v_i-z$ increases its conditional s-moment by a factor at least $k_E=.96(|E|-5)^s$ for $|E|>5$. (3) Contraction: $Q=4h^s/[.96(12h)^s]<.647$; cavity column spatial sum of s-moments $\le1/[k_{E_0}(1-Q)]$; boundary sum of $|w|^s$ at distance at least L is $Q^L/(1-Q)$; the radius-L error for any finite retention projection in the energy-resolved series is at most $|I|C_hh^{s/2}\frac{\sqrt{2(8L+4)/k_{E_0}}}{1-Q}Q^{L/2}$ (eq. 17). Missing spatial mass is bounded by $|I|\|\rho\|_\infty Q^L/(1-Q)$. Conclusion: the root spectral measure on I is pure point, and the exterior part has the same convergent shell expansion. Scope: certifies only remote (high-energy) tails at arbitrary disorder; the central band is not covered ("the central-band remainder at the benchmark is open").
- Source: REPORT2 §7 steps 1-3, eq. (17), lines 269-278; summary line 7; owner question line 323
- Label in the report: Derived here
- Depends on: (i) s-spatial-remainder (eqs 4-5), s-plateau-identity. (ii) none. (iii) Aizenman-Molchanov mechanism.
- Referee: Correct as written (V2 table line 19; V2 §6 lines 114-118). Referee notes ratio $(1+|v|)^{3/4}\rho_{\sqrt2}/\rho_2=\sqrt2(1+|v|)^{3/4}e^{-v^2/8}<4$, $1-20e^{-25/4}>.96$, and that the pure-point conclusion follows from nonnegativity of a mass difference.
- Checks: none numerical beyond the constants of the next node.
- Proof length: about 12 lines (R2 lines 269-278)

#### s-benchmark-atom-bound
- Title: Nonzero atomic return at sigma/J=2.309
- Kind: bound
- Statement: With $I=[5+12h,6+20h]$, expected band mass at least $m=(3/4)\int_{5+16h}^{6+16h}\rho$ (root spectral measure has mean $v_0$ and variance $4h^2$ per realization; Chebyshev gives at least 3/4 of its mass in I when $v_0\in[5+16h,6+16h]$). Choose $l$ with $|I|\|\rho\|_\infty Q^{l+1}/(1-Q)<m/2$ and apply the orthonormal-vector argument of §4 step 2: $\Pi_0\ge m^2/(4|B_l|)$. At $h=1/2.309$: $m>3.1\cdot10^{-33}$; $l=177$ suffices using $Q=4/(.96\cdot12^{3/4})$; hence $\Pi_0>1.8\cdot10^{-71}$ and $P_{10}(\infty)\le1-1.8\cdot10^{-71}$. Scope: a certificate of a surviving atomic contribution, with no numerical precision on the full benchmark escape; the numerical return is orders of magnitude larger.
- Source: REPORT2 §7 step 4, line 280
- Label in the report: D/N (derived bound with explicit constants)
- Depends on: (i) s-energy-resolved-certificate (eq. 17, Q), s-spatial-rate-bracket (orthonormal-atom Cauchy-Schwarz argument of eq. 8, step 2). (ii) none. (iii) none.
- Referee: Correct as written (V2 table line 19; V2 §6 line 120). Referee: $Q=0.6462533744$; $m=3.1186431\times10^{-33}$, bounded below by $3.11834\times10^{-33}$ by Mills inequalities; spatial allowance at $l=177$ is $8.98904\times10^{-34}<m/2$; $m^2/(4|B_l|)>1.8\times10^{-71}$ with $|B_l|=355^2$.
- Checks: referee scalar checks in theory/large_t/review2_scratch/scalar_checks.out.
- Proof length: about 6 lines (R2 line 280)

#### s-numerics-finite-square-tables
- Title: Numerical plateau values on finite squares
- Kind: numerics
- Statement: Entries are summed open-square series / independent periodic-square diagonal reference; parentheses are nominal sampling standard errors (never bounds on omitted clusters). Series side 449 at 21, side 91 elsewhere; reference side 47 at 21, 12, 6, side 61 at 4, side 75 at 2.309. Site launch. Columns: return, one neighbour, $P_3$, $P_{10}$.
  21: .8157(20)/.8193(20); .03215(32)/.03184(25); .00110(12)/.00120(11); $4.59(48)10^{-8}$/$5.2(5.1)10^{-7}$.
  12: .6777(42)/.6824(28); .04549(71)/.04471(26); .00882(67)/.00938(26); $7.74(68)10^{-6}$/$9.6(7.5)10^{-6}$.
  6: .4214(41)/.4268(30); .04924(74)/.04862(29); .0862(22)/.0891(26); .00192(55)/.00306(36).
  4: .2556(37)/.2463(18); .03763(74)/.03754(28); .2598(44)/.2744(40); .0403(26)/.0447(22).
  2.309: .0714(27)/.07204(58); .0153(10)/.01522(14); .699(12)/.6867(26); .406(11)/.3927(53).
  Embedded-term table (R2 lines 290-296; partial sums for return and one neighbour through 3 sites, first escape terms for $P_3$ at 5 sites and $P_{10}$ at 12 sites): 21: 0.812397, 0.032888, 0.0003916(7), $3.473(47)10^{-9}$; 12: 0.669668, 0.047001, 0.002204(5), $2.790(36)10^{-7}$; 6: 0.365297, 0.053779, 0.01589(6), $3.808(59)10^{-5}$; 4: 0.113394, 0.035162, 0.04462(26), 0.000465(9); 2.309: -0.26474, -0.051785, 0.1469(17), 0.00718(24). Bond transfer $f=(\sqrt\pi/2)h\,\mathrm{erfcx}(h)$; partial sums $1-4f+24(f-b)-12c$ (return) and $f+6(b-f)$ (neighbour). At 21 leading asymptotic (13) gives 0.0002203 and $1.131\cdot10^{-9}$, already below the full embedded minimal terms. At the benchmark even signed three-site sums are negative; the size-ordered truncation has no proved small remainder there. Volume behaviour: at 21 and 12 the direct far-tail references have order-one relative uncertainty; volume uncertified below 17.40; at 2.309 the last open-square correction side 65 to 91 for $P_{10}$ is +0.0231(86), last increment for return -0.00114(55); periodic $P_{10}$ at 2.309 across sides 25, 33, 47, 61, 75: .1371(14), .2635(33), .3397(35), .3761(69), .3927(53); finite-volume escape near 0.4, thermodynamic limit not verified to 0.01 (sample counts: 48, 16, 12 fields at sides 25, 33, 47; six at side 61 for 4 and 2.309; four at side 75 at 2.309). Two-site estimates of $P_{10}$ at 21 and 12: $4.95(56)10^{-8}$, $8.39(79)10^{-6}$ (25x25, 65,536 draws); $4.59(48)10^{-8}$, $7.73(68)10^{-6}$ (33x33, 32,768 draws); all-origin torus at 21 changes from $4.7(1.5)10^{-11}$ (side 33) to $5.2(5.1)10^{-7}$ (side 47): rare observable can be severely undersampled with a tiny empirical error. Radius dependence (R = 5, 7, 9, 13, open squares of radius R+4, 12,288 draws per cell): effective slopes $-\Delta\log P_R/\Delta R$: R=5 to 7: 1.47 at 21, 1.07 at 12; R=10 to 13: 1.24, 0.92; relative sample SE 54% at 21, R=13; finite slopes do not establish an asymptotic rate and buffers are too small for (6). Method checks: $7\times7$ patch at 6, R=1: 0.2459(23) by (10) vs 0.2466(15) by 12,000 diagonal ensembles; second paired-shell estimates $-1.44(1.49)10^{-11}$ (21) and $+1.11(98)10^{-8}$ (12); base alone gave $4.63(2.98)10^{-10}$ at 21 and missed rare pairs; trimer quadrature 1,536 to 3,072 nodes changes partial sums by less than $2\cdot10^{-5}$; $c=0.00327$ (768 nodes) vs 0.004671 by (10) at 21; projective $4c=0.018660(31)$ vs 0.0186835. Uniform-disorder M22 cannot be substituted for a Gaussian reference.
- Source: REPORT2 one-page summary table lines 15-23 and line 25; §8.1 lines 286-298; §8.2 lines 302-308, 312; §8.3 line 316 (figure decay.png line 318)
- Label in the report: Numerics (N); §8.1 first paragraph and the two-site sampler design (§8.2 step 2) are labelled D or D/N
- Depends on: (i) s-graph-integral-formula, s-spatial-remainder (eq. 4, eq. 6 spatial allowances), s-saw-threshold (the $4\cdot10^{-13}$ at radius 224 after the numerics). (ii) none. (iii) none.
- Referee: Mostly not separately rated by the table. V2 §7 lines 134-136: reproduced the aggregate table and bounded-IID interval endpoints from supplied raw draws; did not rerun the large production simulations; small-graph checks concern graph formulas only; referee found the report's §8.2 step 1 energy-proposal description Wrong (V2 table line 20; V2 line 134): the two-site base and paired levels use a full-line normal proposal $N(0,0.9^2)$ in `two_site.py`; the truncated Gaussian-uniform mixture is used by `cavity.py` (final one-site level). Referee: when combining at 21 or 12, the omitted high-energy part is the difference of two one-site shell integrals, bounded by the sum of the two tail allowances; this leaves the reported precision and the spatial certificate intact. Repair: replace "mixture for base and paired estimators" by "full-line N(0, 0.9^2) in two_site.py; mixture only in cavity.py".
- Checks: scratch2/trimer.py, trimer.out, path.py, path_4.out, path_11.out, cavity.py, tables.py, two_site.py, two_check.out, ed_check.out, two_12_21.out, two_16_21.out, two_12_12.out, two_16_12.out, paired_32_21.out, paired_32_12.out, tables.out, patch.py, patch_33_1.out, patch_47_1.out, patch_61_1.out, patch_75_1.out, profile_21_5.out, profile_21_13.out, profile_12_13.out. Referee rerun: review2_scratch/tables.out.
- Proof length: not applicable (numerical)

#### s-ci-at-21
- Title: Pointwise 95% intervals at sigma/J=21
- Kind: numerics
- Statement: Independent uniform E in $[-5,5]$, (4) solved on radius 96 for each of 2,048 independent fields; estimators lie in $[0,4]$ after multiplication by energy width (one neighbour average in $[0,1]$). Central-band spatial allowance below 0.001143 by (5); omitted infinite-volume spectral mass below 0.0000190 by §3 step 6; invert bounded-variable Chernoff inequalities $n\,\mathrm{KL}(u\|p)\le\log40$ and add 0.001162 on either side. Outward-rounded 95% intervals: return [0.7090, 0.9036], one neighbour [0.0211, 0.0446], $P_3$ [0, 0.0127], $P_{10}$ [0, 0.0084]. Assumptions: ideal IID variates and exact evaluation of (4); implementation uses pseudorandom floating-point variates and backward-residual checks, no validated interval-arithmetic eigensolver. Spatial certificate is deterministic. Pointwise 95% bound on $P_{10}(\infty)$ at 21 including spatial truncation is 0.0084; resolving the much smaller central estimate needs rare-event integration.
- Source: REPORT2 §8.2 step 5, line 310; summary line 25
- Label in the report: D/N (derived sampling inequality applied to numerics)
- Depends on: (i) s-spatial-remainder (eq. 5, step 6), s-numerics-finite-square-tables (same estimator). (ii) none. (iii) Chernoff/Bernoulli generating-function convexity bound.
- Referee: not reviewed as a numerical claim, except that the referee reproduced the bounded-IID interval endpoints from the supplied raw draws and checked that the radius-96 spatial allowance is below 0.001143 and the one-box energy allowance below 0.0000190 (V2 line 134). Large production simulations not rerun.
- Checks: scratch2/direct_81221.out, scratch2/direct_81222.out, scratch2/exact_cert.out; referee: review2_scratch/tables.out.
- Proof length: about 6 lines (R2 line 310)

## 2. Notation

Global notation is the "provisional global notation" of the brief. Report convention: proofs use energies in units of sigma; tables are physical probabilities; time is "dimensionless time sigma t" (the report also writes $J t$ and $\sigma T$, $\log(\sigma T)$ in (15) and its corollary, line 263).

| Symbol | Meaning in REPORT2 | Where defined | Units | Clash / deviation |
|---|---|---|---|---|
| h | J/sigma (hopping) | line 3 | energies in units of sigma | matches global h |
| ell | log(1/h) | R2 line 178, 130 | dimensionless | matches global ell |
| rho | standard normal density (potential density, sigma units) | line 3 | energy in units of sigma | matches global rho; $\rho_{\sqrt2}$, $\rho_2$ denote normal densities with std. dev. $\sqrt2$, 2 (lines 155, 271) |
| 0 | the launch/root site (site launch) | line 29 | n/a | global writes o |
| P_R(t), P_R(infty) | escape from the sup-norm box $B_R$ at time t, plateau | lines 29-34 | probability | matches global; $B_R$ = sup-norm square of radius R, $B_R^c=A$ |
| d | R+1 (also $|x|_1$ in §5 step 3 and 5) | lines 9, 106, 155 | lattice units | global: d = sup-norm or axial distance; here d=R+1 is the Manhattan/axial distance of the nearest exterior axial target. Consistent with global R = d-1 |
| Pi_x, Pi(A) | $\mathbb E\sum_E|\langle x|P_{\{E\}}|0\rangle|^2$ (and for site projection A) | line 31, 93 | probability | matches global Pi_{xo} |
| p_t(A) | averaged population on site set A | line 227 | probability | matches global p_t, extended to sets |
| T | Cesaro window length (dimensionless) | line 227 | sigma units | matches global T; but T also = spanning tree (lines 49, 253) and fixed time in IBP (line 255-257) |
| tau | $\tau(u)=\sum_T\prod u_iu_j$ spanning-tree polynomial; $\tau_b(k)$ in BHK | line 49, 253 | dimensionless | CLASH with global $\tau=\log(JT)/\ell$ (not used in this report) |
| C_d | strong-disorder coefficient, eq. (13); $P_{d-1}(\infty)\sim4C_dh^d\ell^{d-1}$ | line 180-183 | dimensionless | global C_d with prefactor k_d: here the factor 4 is written explicitly and no $k_d$ appears; $V_d(\tau)$ and $F(z)$ (Brownian-bridge range) are not used |
| F_U(x), F_U(A) | diagonal-ensemble weight on induced graph U | line 36 | probability | CLASH with global F(z) (distribution of the range of a Brownian bridge) |
| W_S(A) | signed weight of connected site set S | line 38 | probability | CLASH with global W = M/sigma (density bound); $W$ also test density in IBP (line 255) |
| Q | contraction constant $Q=4h^s/[.96(12h)^s]$ (§7) | line 273 | dimensionless | CLASH with global Q_d (half-plane population); $Q_s(x)$ also energy-restricted functional (line 106) |
| G | Green function; in §5 step 2 $G=(H^{(0,x)}-E)^{-1}$ | lines 66, 143 | energy | global G(z)=(H-z)^{-1}: consistent in form, but depleted graphs vary |
| z | $z=E+i\eta$ (energy); also $z_i=\log|u_i|$ (§2), $z_i=y_i/\ell$ (§5.1), real $z>0$ in BHK paragraph | lines 49, 66, 193, 247 | | CLASH within report: z used for energy and for log amplitudes; global G(z) uses z as complex energy |
| eta | imaginary part of energy; Poisson/Abel parameter | lines 34, 70 | energy | matches global eta |
| s | fractional-moment exponent in (0,1); also $s_i=\sqrt{l_i}e^{-i\theta_i}$ in BHK, $S_i$ partial sums, $S$ site set | lines 66, 253 | | s also in time/simplex (16) as $v\le s<v+1/8$ |
| K | energy cutoff ($K=4h+\sqrt{\theta L}$ etc.); also coupling K_{ij}, $K_0=4h+3$ | lines 85, 114, 193, 249 | sigma units | multiple uses |
| L | radius of retention square $B_L$; also $L=\lceil cd\rceil$, $L=\lceil(8/\theta)\log(T+2)\rceil$ | lines 76, 123, 234 | lattice units | |
| M | Moebius/transfer matrix $M$, block counts $M_j(\theta)$, cofactor matrix M, cutoff M in §5.1 step 6 | lines 95, 97, 249, 211 | | CLASH with global M = 1/sqrt(2 pi) |
| D | $D=\sum_iu_i^2$; $D(r)$; $D_L$ walk tail; degree matrix D (BHK); $D_d$ | lines 49, 68, 143, 247 | | multiple uses |
| a_s, c_s, X, X_theta | $a_s=h^sc_s$, $c_s=\mathbb E|v|^{-s}$, walk sums | line 66-68 | | note $a$ also global $a=Jt$; no $a=Jt$ used here |
| theta | exponential tilt/decay exponent of the spatial series (eq. 7-9); also angles $\theta_i$ in BHK paragraph | lines 68, 249 | per lattice unit | |
| mu_SAW | connective constant bound of lattice SAW: $\le2.693851$ | line 68, 95 | | |
| b | $b=3+(K_0+\sqrt{2/\pi})/h$ | line 117 | | also b = endpoint-to-middle transfer on a trimer (§8.1) and $b_i$ vectors in §5 step 2 |
| r, r_i | amplitude ratio $u_x/u_0$; path ratios $r_i=u_i/u_{i-1}$ | lines 60, 143 | | |
| t_i | exponents in $p_i=\pm h^{t_i}$ | line 195 | | CLASH with global time t |
| sigma, J | disorder strength, hopping | line 3 | physical in tables | benchmark cell $\sigma=2.309J$ named; $R=10$ used |
| v_i | onsite potential in sigma units ($v_i=g_i$ in sigma units) | lines 49, 143 | sigma units | global $V_x=\sigma g_x$ is physical; here $v_i$ is dimensionless |
| N | number of patch eigenvalues $(2L+1)^2$ | line 236 | | |
| w, w_i | $w=(H^{(0)}-z)^{-1}h\mathbf 1_{j\sim0}$; also $w=1/(4|B_l|)$ in §4 step 2 | lines 70, 114 | | CLASH: w denotes both a vector and a scalar |

## 3. Definitions

- Escape and plateau: $P_R(t)$ escape from $B_R$; $P_R(\infty)=1-\sum_{x\in B_R}\Pi_x$ (line 31).
- Atomic weight $\Pi_x$; $\Pi(A)$ a kernel element, finite retention, or complementary escape (lines 31, 93).
- Induced Dirichlet graph on a finite set U; $F_U(x)=\mathbb E\sum_j|u_j(0)u_j(x)|^2$, zero when an endpoint is missing or endpoints disconnected (line 36).
- Signed weight $W_S(A)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F_U(A)$ (line 38); connected embedded site sets ("animals"); shell sum = difference of consecutive finite-box values, grouping by first containing centered square (lines 41, 93).
- Exact-support amplitude (amplitude of paths whose union support is exactly a given set) (line 45; line 43).
- Root-averaged energy integrand $f_A(E,\eta)$ and cavity quantities $w$, $u$, $n$, $\zeta$ (line 70-72).
- Pointwise fractional-moment constants $c_s,a_s$, walk sums $X$, $D_L$, tilted $X_\theta$ (lines 66-68).
- Memory-15 walk count and block-17 walk count (lines 95-100).
- Depleted-graph effective couplings $g$, $a_i$, $w_i$ and ratio $r$ (line 143).
- Geodesic pivots $p_i$, exponents $t_i$, $A_i$, $B_{ki}$ and the affine polytope $0<t_i<2$, $A_i>0$, $B_{ki}>0$ (lines 193-207).
- Bridge volume: central slice of $[-1,1]^d$ divided by d, $2^df_d(0)/d$ (line 213).
- Embedded trimer weights $f$ (bond), $b$ (endpoint-to-middle), $c$ (endpoint-to-endpoint) (line 286).
- Benchmark cell: $\sigma=2.309J$, R=10 (main table).

## 4. Literature cited

| Reference as cited | What is used | Read or from memory/notes |
|---|---|---|
| Aizenman-Molchanov, doi 10.1007/BF02099760 | fractional-moment mechanism; used in rederived form (§3 step 1, §7) | Rederived in the report; referee verified the conditional-moment and iteration arguments directly (V2 line 110). Not stated whether the paper itself was read |
| Schenker, doi 10.1007/s11005-014-0729-7 | linked alongside Aizenman-Molchanov for the fractional-moment method | Link only; referee notes no Schenker finite-volume criterion is invoked (V2 line 110) |
| Minami, doi 10.1007/bf02099544 | level-spacing estimate for finite-volume Anderson model, used in (15) | Cited; referee reproduces the needed bound directly via rank-one interlacing (V2 line 104) |
| "Generalized eigenvalue counting", doi 10.1007/s10955-009-9731-3 (Combes-Germinet-Klein, J. Stat. Phys. 2009, not named in the report) | eigenvalue-counting estimates | Linked; the report names it only by title; not clear whether read |
| Brydges-van der Hofstad-Konig (BHK), doi 10.1214/009171906000001024, Theorem 2.1, Proposition 2.5(iii) | torus integral with differential cofactor; derivative-free form | From a local note LIT_local_times.md; referee also could not verify the texts offline (V2 line 110) |
| Wiener's theorem (spectral-measure proof) | identification of Cesaro mean with atomic weights | Cited from memory; refers to REPORT.md §8.3 |
| Matrix-tree theorem, Gauss's lemma, Chernoff inequality, area formula, Holder/Minkowski | standard | Standard tools, not cited by source |
| M14, M25 (bench/methods/M14_strong_disorder, M25_strong_disorder_rg) | earlier finite rooted-cluster and rectangular-regrouping work for uniform disorder | Project internal; report states they used finite rooted clusters |
| REGISTER.md AM-3, AM-5 to AM-8 | finite-graph first-order results (AM-7 extended here) | Project internal register |
| REPORT.md, REVIEW.md | earlier cone estimate, residence polynomial and comparison simplex, §8.3, referee confirmation | Project internal |
| Local note: ../../litdb/raw/S04_rigorous_localisation.json | catalog of rigorous localisation literature | Report says no uniform-in-distance bridge comparison or all-energy Gaussian certificate at 2.309 was located (line 325) |

## 5. Corrections and caveats

Referee corrections (V2):
1. V2 table line 14 (Wrong): a comment in `scratch2/exact_cert.py` states the two-box energy tail as $4\times10^{-17}$; the Chernoff expression at $K=9$ is $5.62031\times10^{-17}$. The code adds a valid $6\times10^{-17}$ allowance, so there is no effect on the result (V2 line 90). Node: s-saw-threshold.
2. V2 table line 20 and line 134 (Wrong): R2 §8.2 step 1 describes the energy proposal for the two-site base and paired levels as the truncated Gaussian-uniform mixture; the code `two_site.py` uses $N(0,0.9^2)$ on the full line. The mixture is used by `cavity.py` (final one-site level). Referee: the omitted high-energy part is the difference of two one-site shell integrals, bounded by the sum of the two tail allowances; precision and spatial certificate are unaffected. Node: s-numerics-finite-square-tables.
3. V2 line 90: the floating-point maximal tilt for the block test is 0.3789836, so an admissible bound must use a strictly smaller tilt (relates to the report's "stronger admissible spatial exponent near 0.379 at 21", R2 line 102).
4. V2 line 24: referee states that no infinite-volume or high-precision claim relies on the independent diagonalization check; V2 line 134: large production simulations not rerun.

Caveats stated by the report on scope:
- Absolutely summable only over shells (grouping by first containing square), not over individual animals ordered by size (line 93).
- The full-spectrum proof requires $\sigma/J\ge17.40$; the series bound is vacuous at $L=12$; the volume is uncertified below 17.40 (lines 7, 15, 102). Better SAW counting cannot bring this proof down to 12 (line 25, 95). At 2.309 only energy-tail series are certified (eq. 17) and the central-band remainder is open (lines 7, 323).
- (9) and the rate bounds: upper and lower exponents do not coincide; the fixed-disorder rate and prefactor are not evaluated; the bounds take R large first while the coefficient asymptotic takes the limits in the other order (lines 13, 128, 137).
- (12) identifies dominating endpoints only; coefficient (13) is a fixed-d, $h\downarrow0$ statement with d-dependent constants; (14) is an iterated limit; the suggested decay factor $\sqrt{8/\pi}h\log(1/h)$ per step is not a joint-limit statement and must not be used as an inverse localization length at specified disorder (line 223).
- Straight-trimer weight shows an individual embedded weight is not $O(h^{|S|-1})$; the leading behaviour of arbitrary signed animal weights is open (line 174).
- No signed full-lattice extension estimate at the benchmark (line 245). The integration by parts / sum rule gives no bound on the full signed exterior at 2.309 (line 259).
- Corollary (cone count) valid only for $\sigma/J\ge17.40$ (finite-degree) or $\ge21$ (all-order); for $12\le\sigma/J<17.40$ only the qualitative window limit (line 265).
- Numerics: standard errors are nominal sampling errors, not bounds on omitted clusters (line 288); at 21 and 12 the direct far-tail references have order-one relative uncertainty (line 15); rare observables can show tiny empirical error and still be undersampled (line 306); at 2.309 volume corrections are of order 0.02 (line 25) and thermodynamic escape is not verified to 0.01 (line 312); radius slopes do not establish an asymptotic rate (line 316); 95% intervals at 21 assume ideal IID sampling and exact evaluation (line 310); trimer quadrature is slowly convergent for narrow doublets at strong disorder (line 288). At the benchmark the size-ordered truncation has no proved small remainder (line 298). Uniform-disorder M22 cannot substitute for a Gaussian reference (line 308).
- Author's self-assessment (line 325): about 85% that the detailed fixed-d coefficient proof survives independent review; about 25% that an affordable correlated-block criterion certifies the central band at 12. Open questions in lines 322-323.
- The summary line 25 mentions "the next analytic step is a spatial contraction test on finite blocks of correlated resolvents"; not carried out.

Internal observations (possible inconsistencies, not referee findings):
- R2 line 63 says (3)'s check uses "scratch2/cycle_check.py" while the note on the §5.1 numerics refers to "scratch2/bridge.py"; these are different files and consistent.
- R2 line 102 says "a stronger admissible spatial exponent near 0.379 at 21", R2 line 121 says "at 21 the certified tilt gives 0.3577"; the first is a floating-point optimum, the second the certified tilt (log 1.43). Referee line 90 and line 98 confirm both numbers.
- The V2 table includes a row "§8.2 step 1" while the report has no step labelled that in an obviously numbered list beyond §8.2 step 1 (line 302); consistent.
- V2 section numbers (1-7) do not correspond to REPORT2 section numbers; the cross-reference used here follows V2's own "§" citations in its table.
- V2 §5 says "REPORT.md (16)" for the comparison simplex ("For (16) the comparison simplex in the earlier report..."), meaning REPORT2's eq. (16) uses the earlier report's simplex.
- R2 line 8: "At every positive disorder, including 2.309, (17) gives a convergent energy-resolved series in the spectral tails": consistent with node s-energy-resolved-certificate (only $|E|\ge5+12h$).

## 6. One paragraph

REPORT2 gives the plateau (long-time average) of a particle's population on the square lattice with Gaussian disorder as a convergent signed sum over finite connected site sets, with an explicit spatial error bound that is fully certified once sigma/J is at least 17.40, and in the far energy tails at any disorder. It brackets the exponential decay of the escape plateau from a box, shows that at strong disorder the dominant term at distance d is four times a coefficient C_d times h^d log^(d-1)(1/h), where C_d counts Brownian-bridge-like paths, and gives a Cesaro convergence rate. At the benchmark sigma = 2.309 J it only proves a surviving atomic part; the rest is sampling evidence of finite-size plateau values.
