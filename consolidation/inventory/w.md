# Inventory of REPORT9 (prefix w)

Source: theory/large_t/REPORT9.md (281 lines) and referee report theory/large_t/REVIEW9.md (110 lines). Line numbers refer to these files. REVIEW9 is organised by claims A-E (table, lines 1-8) and then sections 1-8 (lines 12-110). All verdicts in the table are "Correct as written" except the gluing estimate (10) itself ("Unproved").

General conventions of REPORT9: energies in units of sigma (§1.1: "Use energy units sigma"); time appears as JT (J t = a in the global notation, T = averaging window) and sigma T in sinc arguments. The headline theorem works on the infinite lattice; Q_d is the HALF-PLANE population at distance d (global notation), with the square quoted as 4x. REPORT9 never defines f_d(T) explicitly; from context f_d(T) = Q_d(T)/Q_d(infinity) (ordinary/Cesaro time fraction of the plateau), and "T_f(d)" is the first crossing of fraction f.

## 1. Nodes

#### w-window-theorem
- Title: Uniform plateau and time law, window ell^{1/1000}
- Kind: theorem
- Statement: Let ell = log(1/h), h = J/sigma, h_* = exp[-exp(10000)] (so ell >= e^{10000}). On the infinite Gaussian square lattice, uniformly for 0 < h <= h_*, 2 <= d <= ell^{1/1000}, 0 <= tau = log(JT)/ell <= d, with
  $U_d = h^d \ell^{d-1} k_d V_d(\infty)$, $k_d = 2^{d-1}\pi/((2\pi)^{d/2}\sqrt{d+1})$,
  where V_d(t) is the volume, in the d-1 heights, of a nonnegative excursion pinned to zero at both ends with steps of modulus <= 1 and adjacent height sums <= t, one has
  $|Q_d(\infty)/U_d - 1| + |Q_d(T)/U_d - V_d(\tau)/V_d(\infty)| \le \ell^{-1/20}$   (1).
  Consequences (d -> infinity inside the window, log(JT)/(ell sqrt d) -> xi > 0): $f_d(T) \to F(\sqrt3\,\xi/2)$ and $Q_d(\infty) \sim \frac{\sqrt{3\pi/8}}{\ell d^2}(\sqrt{8/\pi}\,h\ell)^d$ (bulk factor $4Mh\ell = \sqrt{8/\pi}h\ell$; F is the Brownian-bridge range distribution, $F(z)=\sum_{j\in Z}(1-4j^2z^2)e^{-2j^2z^2}$, z>0). The square (sup-norm square of radius R=d-1, four axial landings) has four times this asymptotic plateau and the same limiting fraction; the square statement is proved separately from the half-plane comparison (§5.1). Also (w-first-crossing below).
- Source: REPORT9 page 1 (lines 3-20), §§1-5 (lines 40-159), esp. (1), (3)-(5), §5.1-5.2
- Label in the report: Derived here (with Proved input from REPORT2/5/7 for geometry, coefficient asymptotics, local limit, bridge range)
- Depends on: w-congruence-marked-energy, w-positive-path-upper, w-retained-mass-time-test, w-pivot-volume-identity; REPORT2 (5)-(7), (10)-(11), (13)-(14) (static/dynamic truncation, majorants, coefficient asymptotic); REPORT5 §1 (bare-path response), §§2,4 (volume identity, bridge range); REPORT7 §1 (marked spectral row, N sqrt(B Pi) bound), §2.2-3, §3.8, (4); REVIEW7 §§1-2; literature: spectral averaging (Simon-Wolff type, rank-one), Brownian-bridge range law (Kuiper/Kolmogorov-Smirnov type series, via REPORT5).
- Referee: Correct as written (REVIEW9 Claim A, lines 3, 12-65). Reviewer notes some constants are loose (e.g. the 12(d+1)^{7/2} delta strip bound, "a loose constant", line 51) and gives the total error budget 5 ell^{-1/6}+2N ell^{-1/12}+(N+1) ell^{-2}+2h^{d+1}/U_d (line 61), fitting under ell^{-1/20}.
- Checks: exact rational algebra check of congruence/slopes/endpoint rows on a 5x3 patch at h=1/16, E=0 (REPORT9 §2.6; scratch9/check_congruence.py, under theory/large_t/). Reviewer's independent 7x3 check, also of the observable ratio and the rank-one deletion identity: theory/large_t/review9_scratch/check_identities.py and .out. No sampling.
- Proof length: about 110 lines (§§1-5) plus inputs

#### w-pivot-volume-identity
- Title: Pivot polytope volume equals excursion volume
- Kind: formula
- Statement: With n = d-1, pivot coordinates $S_i = i - \sum_{j\le i} t_j$, $S_0=0$, $q=S_n$, $B_{ki} = q + S_i - S_k - S_{k-1}$, the polytope $0<t_i<2$, $S_i>0$, $B_{ki}>0$ ($1\le k\le i\le n$) intersected with $q<\tau$ has volume $V_d(\tau)$ (the two bare-path charts give the same deterministic volume); $V_d(\infty) = 2^d f^{step}_d(0)/d$ with f^step_d the density of the sum of d iid uniforms on [-1,1]. No restriction on h. Derived consequence: $V_d(\infty) \ge 2^d/(3 d^{3/2})$ (unimodality + Chebyshev on [-sqrt d, sqrt d]) and hence $U_d \ge h^d \ell^n/[100(d+1)^2]$.
- Source: REPORT9 §1.2-1.3 (lines 44-46)
- Label in the report: Proved input (identity); Derived here (lower bound on V_d(infinity))
- Depends on: REPORT2 (13)-(14), REPORT5 §§2,4, REPORT7 §3.8 (the identity, coefficient asymptotic, range limit)
- Referee: Correct as written (REVIEW9 §1 lines 14; Claim A). Reviewer: bound uses 2 sqrt d f_d^step(0) >= 2/3 and 4M>1.
- Checks: none specific.
- Proof length: about 6 lines (the bound); identity cited

#### w-congruence-marked-energy
- Title: Triangular congruence reducing patch to bare path
- Kind: lemma
- Statement: On the patch with L=32(d+1), N=(2L+1)^2 <= 10^4 d^2, K=ell^{1/100}, u=exp(-ell^{1/4}), restrict to the set (3): |E|<=K, |v_i|<=K on the axial segment (both endpoints included), |v_j-E|>u off the segment. Then (i) the Schur matrix on the segment equals the bare tridiagonal matrix (diagonal v_i-E, links -h) up to entry errors e_0 h^{|i-j|}, e_0=2h^2(8/u)^{d+3} (sea inverse norm <= 2/u); (ii) the shear elimination with e_{i+1}=40(K+1)e_i keeps e_0[40(K+1)]^d <= h^{3/2}; (iii) diagonal scaling D_i' makes links exactly -h, |log D_i'| <= 2 d h^{3/2}; (iv) $L_E^t(H-E)L_E = (H_{path}(w)-E)\oplus D$, $\|L_E-I\|\le h^{1/2}$ (4); (v) w_i is affine in v_i with slope (D_i')^2 and other coefficients depending on earlier v_j only; on the cube |w_i-v_i| <= 20(d+1)(K+1)h^{3/2} <= h, any |w_i|<=K/2 has a unique preimage, pre-last Jacobian in exp(+-4 d^2 h^{3/2}); (vi) spectral averaging in the last potential v_d at fixed E (dv_d/dE = 1/|u_j(d)|^2) shows the full mark measure on (3) equals the bare-path mark measure times the sea density times a factor in [1-h^{1/3}, 1+h^{1/3}] (5), image in |w_i|<=2K containing the K/2 cube subject to the last-site eigenvalue equation; the surviving observable ratio is 1/||L_E v||^2. Needs ell >= e^{10000}, d <= ell^{.001}.
- Source: REPORT9 §2.1-2.6 (lines 61-90), (3), (4), (5), with §1.4-1.5 (lines 48-59) for truncation and the exclusion estimate (error below U_d ell^{-2}, bound $100^d N[10\cdot 2^{N/2}e^{-K^2/16}+2K(8eh\ell+2Nu)]$ divided by h^d ell^n)
- Label in the report: Derived here
- Depends on: REPORT2 (5)-(7), (10)-(11) (patch/static/dynamic truncation, fractional-moment majorants); REVIEW7 §1 (half-plane exhaustion); standard: Schur complement, spectral averaging (rank-one).
- Referee: Correct as written (REVIEW9 §1 lines 16-20 and §2 lines 24-39). Reviewer supplies the explicit envelope log <= -2 ell + 10 ell^{.251} <= -(3/2) ell and ||L_E - I|| <= (1+8h/u)exp[(2d^2+2d)h^{3/2}] - 1 <= h^{1/2}, and log norm factor <= 3h^{1/2}.
- Checks: as for w-window-theorem (5x3 exact check by the author, 7x3 independent exact check by the referee with output review9_scratch/check_identities.out).
- Proof length: about 50 lines (§1.4-1.5, §2)

#### w-positive-path-upper
- Title: Upper bound on axial path mass
- Kind: bound
- Statement: On the image |E|<=K, |w_i|<=2K, the path mass is at most (1+ell^{-1/2}) U_d throughout the window of (1) (hence axial patch plateau <= (1+2 ell^{-1/2}) U_d). Ingredients: exact bare-path density $h^d A \prod \rho(E+hq_i) dE d^d y$ with $A=e^{s_d}/\sum e^{2s_i}$ (REPORT7 (4)); Gaussian integration over E costs <= m_d=(2\pi)^{-d/2}/\sqrt{d+1}; forced extreme pairs contribute <= 16 d (2D_0)^{d-2} with D_0=log(2B), B=3K/h; remaining cube: heights b - s_i, b=8 log ell, volume <= (D_0+2b)^n V_d(infty), D_0+2b <= ell+18 log ell, integral of 1/(2 cosh v) = pi/2; relative error $\le 100 d^{5/2}(D_0/\ell)^d[\ell^{-1}+(1+b)e^{-b/2}]$; compact-path accumulation factor (1+18 log ell/ell)^{d-1}.
- Source: REPORT9 §3.1-3.4 (lines 92-114)
- Label in the report: Proved input (exact density, REPORT7 (4)); Derived here (rest)
- Depends on: w-pivot-volume-identity, w-congruence-marked-energy; REPORT7 (4) (exact density, verified REVIEW7 §2); REPORT7 §§1-3.
- Referee: Correct as written (REVIEW9 §3 lines 43-47). Reviewer's own bookkeeping: relative error <= 200 d^{5/2}[ell^{-1}+(1+b) ell^{-4}], total < ell^{-1/2}.
- Checks: none.
- Proof length: about 22 lines

#### w-retained-mass-time-test
- Title: Lower mass and time test on retained marks
- Kind: theorem
- Statement: Retaining in the bare-path polytope delta<t_i<2-delta, S_i>delta, B_{ki}>delta, |q-tau|>delta (delta=ell^{-1/4}), with pivots p_i = +-h^{t_i}, endpoint ratio r (ell^{-1}<=|r|<=ell), |E|<=K/4: (a) strip loss <= 12(d+1)^{7/2} delta relative to V_d(infty); response bounds |W| <= 2 d^2 h^delta, |g_0||G| <= d^2 h^{2 delta}; (b) density relative to the flat pivot density $h^d\ell^n\rho(E)^{d+1}dE\,d^nt\,dr/(1+r^2)$ is in 1 +- e^{-sqrt ell}; (c) the axial plateau on retained marks differs from U_d by <= U_d[12(d+1)^{7/2}ell^{-1/4}+10/ell+4 ell^{-2}] <= (1/4) U_d ell^{-1/6}, identical absolute error around U_d V_d(tau)/V_d(infty) with test q<tau; total omitted axial mass < U_d ell^{-1/6}; (d) two orthonormal bare states within e^{-sqrt ell} of theta=(1,r)/sqrt(1+r^2) (marked) and phi=(r,-1)/sqrt(1+r^2), splitting Delta with (1/2)|g_0(r+1/r)| <= |Delta| <= 2|g_0(r+1/r)|; (e) transferred to the full patch: $\|(H-E-\Delta)L_Ev'\| \le 4h^{1/2}|\Delta|$, spectral projection P on [Delta-|Delta|/2, Delta+|Delta|/2] with ||(1-P)L_E v'|| <= 8h^{1/2}, |b_j| >= 1/(3 ell); (f) on q<tau-delta every gap in P has sigma T |gap| >= e^{ell delta}/2, on q>tau+delta the upper bound is 6(ell+1)e^{-ell delta}; the normalized actual row differs from 1_{q<tau} by <= e^{-ell^{1/3}}, allowing several eigenvalues in the companion interval (no additive phase approximation).
- Source: REPORT9 §4.1-4.6 (lines 116-146)
- Label in the report: Derived here / Derived here using proved inputs (REPORT5 §1 bare-path response, REPORT5 (4) Schur pencil, REPORT2 (10))
- Depends on: w-pivot-volume-identity, w-congruence-marked-energy, w-positive-path-upper; REPORT5 §1, (4); REPORT2 (10)
- Referee: Correct as written (REVIEW9 §4 lines 51-57). Reviewer re-derives: sum over R of |b_k| <= 16 e^{-2 sqrt ell}; interval part on slow side <= [6(ell+1)e^{-ell delta}]^2/6.
- Checks: none beyond the congruence checks of w-congruence-marked-energy.
- Proof length: about 30 lines

#### w-first-crossing
- Title: First-crossing time in the window
- Kind: theorem
- Statement: In the same joint window (d -> infinity, d <= ell^{1/1000}, h<=h_*), for fixed 0<f<1 the first crossing T_f(d) of fraction f satisfies $\log(JT_f(d))/(\ell\sqrt d) \to (2/\sqrt3)F^{-1}(f)$. Proof uses (1) at two bracketing scaled times, continuity and strict increase of the bridge-range CDF on (0,infty), the slow-side bound at tau=0 for JT<=1, and existence by continuity of the ordinary population; no monotonicity of the actual time fraction is needed (it may oscillate). Bridge input: excursion maximum of adjacent sums within one of twice the bridge range; range/sqrt(d/3) -> Brownian-bridge range.
- Source: REPORT9 §5.2-5.3 (lines 152-159); page 1 (lines 14-18)
- Label in the report: Derived here / Derived here using proved inputs (REPORT5 §4, REVIEW7 §1 for the range limit)
- Depends on: w-window-theorem, w-pivot-volume-identity; REPORT5 §4, REVIEW7 §1 (bridge range); REPORT2 (13)-(14) (coefficient)
- Referee: Correct as written (REVIEW9 §4 lines 59-65, Claim A).
- Checks: none.
- Proof length: about 10 lines

#### w-strict-correction-log-distance
- Title: Plateau exceeds U_d at d = floor(ell/100)
- Kind: theorem (negative result for an extended window)
- Statement: For 0<h<=h_*, d=floor(ell/100) -> infinity, the infinite-lattice half-plane satisfies
  $\liminf_{h\downarrow 0} Q_d(\infty)/U_d \ge \exp[(\log 2-\gamma-E_1(8))/200] > 1.0004$, $E_1(8)=\int_8^\infty e^{-t}dt/t$  (11),
  and the square exceeds 4U_d likewise (four distinct axial landings). Consequently the plateau part of the REPORT7 (1) equivalence cannot be extended to d <= h^{-c} for any c>0 (these d lie below h^{-c_0} for small h; with JT=exp(xi ell sqrt(d+1/2)) the REPORT7 (1) floor convention is realized). The time fraction divided by the ACTUAL plateau could still have the same limit; a finite-disorder correction to the bulk normalization is necessary in any broader joint theorem. The excess is a lower bound from the axial landing alone; the true correction may be larger (truncated log density, one-sided sign sum). Proof ingredients: sea event of probability >= 1-10^5 N^2 h^{1/4} on which ||D^{-1}||<=2h^{-1/4} and |(K^{(0)}-K_bare)_{ij}| <= h^{|i-j|+3/2}256^{|i-j|} (12) (fractional-moment expansion, K=64, L=32(d+1)); coefficient envelope h^{3/2}256^d then h^{3/2}[256*40*65]^d <= h^{4/3}; restricted bare plateau >= (1-2e^{-32(d+1)}) m_d (2 h Z_h)^d E A with $Z_h=\int_{-D}^{D}e^{-h^2\cosh 2y}dy = 2\ell+\log2-\gamma-E_1(8)+o(1)$, D=ell+log 4; cyclic inequality $A_k \ge \pi_k/(2\cosh v)$ giving $E A \ge d^{-1}E[1/(2\cosh s_d)]$; triangular-array local limit $\ell\sqrt d\,p_{h,d}(v)\to\sqrt{3/(2\pi)}$ uniformly on bounded v, hence $\liminf \ell E[1/(2\cosh s_d)]/((\pi/2)f^{step}_d(0)) \ge 1$.
- Source: REPORT9 page 1 (lines 22-28), §7.1-7.6 (lines 221-262), (11), (12)
- Label in the report: Derived here (7.3 and 7.5 "using proved inputs": REPORT7 §2.2-3 Bessel integral/transfer operator, REPORT2 §5.1.7 uniform-step central density)
- Depends on: w-congruence-marked-energy (rerun with K=64), w-pivot-volume-identity, w-positive-path-upper (definition of U_d); REPORT7 §2.2-3 (cosh product, Bessel expansion), REPORT7 (1) (the proposed second window, refuted), REPORT2 §5.1.7 (central density), REPORT2 §4.1 (fractional moments); literature: small-argument expansion of K_0 (Bessel).
- Referee: Correct as written (REVIEW9 Claim B, lines 4, 67-82). Reviewer gets Markov bound $\frac{32}{1-8\sqrt h}h^{1/4}2^{-k}$ (below printed $128h^{1/4}(8/16)^k$), exponent log[256*40*65]<100/6, and log of the factor exceeding 0.000495 using log 2>.69, gamma<.59, E_1(8)<.001. Reviewer states the counterexample excludes the unmodified plateau equivalent of REPORT7 (1) for any window containing the sequence; the actual-plateau time fraction, precise correction, and changed-normalization larger windows remain open.
- Checks: none numerical; strict numerical inequality from log 2>.69, gamma<.59 (H_50 - log 50), E_1(8)<e^{-8}/8<.001.
- Proof length: about 40 lines

#### w-fixed-disorder-rate-brackets
- Title: Spatial inverse-rate brackets at fixed disorder
- Kind: bound
- Statement: For fixed 0<h<=e^{-6} and all large d (d>=2 in the section), with r_- = liminf, r_+ = limsup of -d^{-1} log Q_d(infinity): $-\log b_+(h) \le r_- \le r_+ \le -\log b_-(h)$ (2), with explicit bases:
  upper plateau bound: s=1-1/ell, a=eh(1+2M ell) (<0.04), $b_+ = 2a/(1-2a+\sqrt{1-4a})$ (6), b_+ <= 6 h ell, b_+/(h ell) -> 2eM (also b_+/a<1.09, so b_+/(h ell) < 2.87 per reviewer); from tilted walk sum $[a(2+2\cosh\theta)]^m$, tail $e^{-\theta d}/[1-a(2+2\cosh\theta)]$, energy cutoff 4h+sqrt(2 theta d).
  lower plateau bound: $\Pi^{patch}_{(d,0),0} \ge \eta^2 h^{2c-2}A_h(\eta)^2 N^{-1} b_-^{d+1}$, $b_- = A_h(\eta)^2\,2cMh\ell\,\exp[-2h^{2-2c}-4\epsilon]$ (9), with c=1/2-1/sqrt ell, eta=h^2 e^{sqrt ell}, epsilon=e^{-sqrt ell/2}, $A_h(\eta)=E g^2/(|g|+\eta+4h^2/\eta)^2$; b_- >= 10^{-5} h ell (report; reviewer gets >5x10^{-5}), b_-/(h ell)->M as h->0, and $A_h(\eta)\ge(1-2M\sqrt t)/(1+\sqrt t)^2$, t=eta+4h^2/eta. Ingredients: reverse squared-resolvent deletion inequality $E_j|G_{0x}|^2 \ge A_h(\eta)|G'_{0x}|^2$ (7) at z=i eta (deleting 2d+4 buffer sites); path-box probability $\ge[2cMh\ell e^{-2h^{2-2c}}]^{d+1}$ (8); positive-resolution recurrence giving $|G^{path}_{0d}(i\eta)|^2 \ge h^{2c-2}e^{-4\epsilon(d+1)}$ (deterministic, valid as d->infinity at fixed h); $\sum_j b_j^2 \ge (\eta^2/N)|G_{0x}(i\eta)|^2$. Lattice step: L=100(d+1), REPORT2 (6) with s=1/2, volume errors have inverse rates >= 100 ell and 50(ell/2-log 6) per unit d, both > ell - log ell + log 10^5 for ell>=6.
  Consequences: both inverse rates equal ell - log ell + O(1), additive error between -log 6 and log 10^5 throughout 0<h<=e^{-6}; $r_+/r_- \le 1+\log(6\cdot10^5)/(\ell-\log\ell-\log6)$; $\limsup_{h\downarrow0}(r_+-r_-)\le\log(2e)$. Time: $\limsup_d d^{-1}\log(JT_f(d)) \le -\log b_-$ for each 0<f<1 (via REPORT7 §5.2 absolute Cesaro error divided by (9); half-plane by finite-box truncation and the projection-uniform spacing estimate of REPORT2 §6/(15)). Neither inequality exchanges the order of spatial and disorder limits. Existence of the rate, sharp base and power prefactor at fixed disorder are NOT proved (partial progress on L3).
- Source: REPORT9 page 1 (lines 30-36), §6.1-6.6 (lines 161-219), (2), (6)-(9)
- Label in the report: Derived here
- Depends on: REPORT2 §4.1 (half-plane projection, fractional-moment walk tail), REPORT2 (6), (7), (15), §6 (static truncation, projection-uniform eigenvalue spacing); REPORT7 §5.2 (Cesaro absolute error), REVIEW7 §4; REPORT8 F3 / REVIEW8 F3 (explains constant loss e/2 relative to 4M in the scalar side; the report says it "explains its constant loss"); literature: Schur complementation, rank-one (Sherman-Morrison) resolvent update.
- Referee: Correct as written (REVIEW9 Claim C, lines 5, 84-96). Reviewer's remark (line 86): F3 explains the scalar moment loss, e/2 relative to the iterated-limit coefficient 4M, but does not evaluate the fixed-disorder base. Reviewer notes on (9) constants: t=e^{-2ell+sqrt ell}+4e^{-sqrt ell}<.35, c>.09, eps<.30, h^{2-2c}<=e^{-6}, b_-/(h ell)>5x10^{-5} ("more than needed"); rate and ratio claims from Q_d(infinity) >= C_h d^{-2} b_-^d; time bound via REPORT2 (15) at S=sigma T=b_-^{-d}d^{17/2+alpha}, relative error O_{h,alpha}(d^{-alpha}).
- Checks: the reviewer's independent exact check verifies the rank-one deletion identity and the buffer separation on an interior segment (review9_scratch/check_identities.py, .out). No sampling.
- Proof length: about 55 lines

#### w-gluing-implication
- Title: Subadditive-type gluing implies existence of rate
- Kind: criterion
- Statement: For fixed 0<h<=e^{-6}, if there is C(h)<infinity with $|\log\frac{Q_{m+n}(\infty)}{Q_m(\infty)Q_n(\infty)}| \le C(h)\sqrt{m+n}$ for all m,n>=1 (10), then with l_d=-log Q_d(infinity): |l_{2^j m}-2^j l_m| <= 3C(h)2^j sqrt m; for general k binary decomposition, joins cost at most 5C(h)sqrt(2km), remainder < m costs O_h(sqrt(km+m)); hence limsup and liminf of l_d/d are both within 3C(h)/sqrt m of l_m/m for each m, and coincide (the rate exists). Only the implication is proved; (10) is not proved. (9) pays a constant per buffer site, so joining independent copies cannot give the sublinear error of (10). Time-fraction existence would require further spectral control (companion interval).
- Source: REPORT9 §8.1 (lines 266-271), (10); §8.2-8.3 (lines 273-275); referee §7
- Label in the report: Derived here (implication); open estimate (10) (not claimed); §8.3 Proved input for citations
- Depends on: w-fixed-disorder-rate-brackets (context only; the implication itself is self-contained).
- Referee: implication Correct as written; estimate (10) itself Unproved (REVIEW9 Claim D, lines 6-7, §7 lines 98-102). Reviewer: sum over j of 2^{-i/2} gives <3C sqrt m; join sum <= C sqrt(2km)/(1-2^{-1/2}) < 5C sqrt(2km).
- Checks: none.
- Proof length: about 8 lines

#### w-fixed-h-obstructions
- Title: Why the window-method fails at fixed disorder
- Kind: obstruction
- Statement: (i) For 0<h<=h_*, the deterministic matrix bound of §2.2 uses a loss $(8/u)^{d+3}[40(K+1)]^d$ against a gain h^2, which eventually grows without bound at fixed h; the compact-path estimate of §3.4 accumulates $[1+18\log\ell/\ell]^{d-1}$. Hence simply applying (1) at fixed h cannot identify the exponentially tilted measure on long marks. (ii) (7)-(9) give a lower bound only; they compare a positive-width resolvent to the plateau in one direction and do not measure the weight of the companion spectral interval in the normalized plateau measure. (iii) Shortest paths at one landing contribute through disjoint marked tubes at fixed distance as h->0 (REPORT7 §4, REVIEW7 §3); first two-extra-edge detours have multiplicity d(d+1) and the half-plane also admits one-extra-edge landings; no uniform renewal weights through the scale d h ell ~ 1; the signed connected-set series of REPORT2 has absolute control of shell sums only in its certified range; a positive joint law on irreducible pieces is not constructed. (iv) For 0<h<=1/17.40 the marked spectral row and first-crossing estimates are in REPORT7 §§1,5, and REVIEW7 §4 gives the walk-tail repair through 1/11.85.
- Source: REPORT9 §8.2-8.3 (lines 273-275)
- Label in the report: Derived here (§8.2); Proved input (§8.3, citations of REPORT7/REVIEW7)
- Depends on: w-congruence-marked-energy, w-positive-path-upper, w-fixed-disorder-rate-brackets; REPORT7 §§1,4,5; REVIEW7 §§3,4; REPORT2 (series, shell sums)
- Referee: "The limitations are accurate for the estimates used" (REVIEW9 §7 lines 102; Claim D/E context). Reviewer confirms detour count 2*binom(d+1,2)=d(d+1).
- Checks: none.
- Proof length: about 8 lines

#### w-conjecture-rate-existence
- Title: Conjecture: spatial rate exists at fixed h
- Kind: conjecture
- Statement: At every fixed 0<h<=e^{-6} the spatial rate (limit of -d^{-1} log Q_d(infinity)) exists. Subjective odds stated by the author: 65%. Proposed route: prove (10) or a one-sided gluing estimate with summable errors along dyadic scales; a viable proof must control the shared boundary disorder after weighting both sides by their endpoint amplitudes. The rank-one integration of (7) gives a computable comparison for deleting a buffer but gives up the correlations needed for sublinear joining cost.
- Source: REPORT9 "Next theorem and odds" item 1 (line 279)
- Label in the report: Conjecture (65% subjective odds)
- Depends on: w-gluing-implication, w-fixed-disorder-rate-brackets
- Referee: not reviewed beyond the remark that the odds are explicitly conjectural (REVIEW9 §8 line 106).
- Checks: none.
- Proof length: 0 (no proof)

#### w-conjecture-fixed-h-time-law
- Title: Conjecture: bridge-range law at fixed h
- Kind: conjecture
- Statement: For every fixed 0<h<=h_* the ordinary time fraction tends to the bridge-range law after a disorder-dependent rescaling of sqrt d. Odds stated: 40%. Suggested approach: control the endpoint projection outside a relative interval of gaps wide enough to allow several levels (generalizing §4.5-4.6); the width, time law and joint weight of such intervals at fixed disorder are open. Also listed as open: L2, and the renormalized law beyond the first window.
- Source: REPORT9 "Next theorem and odds" item 2 (line 281); page 1 (lines 38-39)
- Label in the report: Conjecture (40% subjective odds)
- Depends on: w-retained-mass-time-test, w-conjecture-rate-existence
- Referee: not reviewed beyond "odds are explicitly conjectural" (REVIEW9 §8 line 106); referee lists fixed-disorder or renormalized larger-window time law as open.
- Checks: none.
- Proof length: 0

## 2. Notation

Units: REPORT9 §1.1 says "Use energy units sigma" (source at zero); page 1 and §§3-7 mix: h=J/sigma and the time variables JT and sigma T both appear (sinc(sigma T (E_k-E_j)) in §1.1 with E in units of sigma-absolute? the report writes sigma T times a gap, which is consistent with gaps in units of sigma). H in units of sigma is -h A + diag(g).

| symbol | meaning in REPORT9 | where defined | units | note / deviation from global notation |
|---|---|---|---|---|
| h | J/sigma | page 1 | dimensionless | as global |
| ell | log(1/h) | page 1 | dimensionless | global: ell = log(sigma/J), same |
| h_* | exp[-exp(10000)] (so ell >= e^{10000}) | page 1 | | new |
| M | (2 pi)^{-1/2} | §1.1, §6 | | global M = 1/sqrt(2pi): same. Clash: M(r) is also the 2x2 endpoint matrix in §4.4 |
| tau | log(JT)/ell | page 1 | | as global |
| T, JT | averaging window / J T | page 1, §4.6 | sigma T and JT both used | global a=Jt; REPORT9 uses JT and sigma T interchangeably in different places (sinc argument sigma T; S=sigma T in review) |
| d | axial distance (sup-norm), integer, 2<=d<=ell^{1/1000} | page 1 | lattice | as global; n=d-1 |
| R | in §4.5 only: projection R=I-uu^t-P | §4.5 | | CLASH with global R=d-1 (escape radius); REPORT9 does not use R as radius |
| Q_d(infinity), Q_d(T) | half-plane population at distance d, plateau and time-T value | page 1 | | as global (Q_d). f_d(T) = Q_d(T)/Q_d(infinity) is used but not defined |
| U_d | h^d ell^{d-1} k_d V_d(infinity) | page 1 | | new leading plateau; k_d as global (C_d, k_d) |
| k_d | 2^{d-1} pi/((2 pi)^{d/2} sqrt(d+1)) | page 1 | | |
| V_d(t) | pinned nonneg excursion volume, steps <=1, adjacent height sums <= t | page 1, §1.2 | | global V_d(tau): same, with polytope definition in pivot coordinates |
| F(z) | sum_{j in Z}(1-4j^2z^2)e^{-2j^2z^2} | §5.2 | | global F: range of Brownian bridge: consistent; argument scaled sqrt3 xi/2 |
| xi | lim log(JT)/(ell sqrt d) | page 1 | | |
| Pi_x | plateau Pi_{xo} (sum_j b_j^2 average) | §1.1 | | as global Pi_{xo} |
| b_j | u_j(0)u_j(x) | §1.1 | | CLASH: b=8 log ell (§3.3), b_+ , b_- (rate bases), b=|r_{i+1}| (§3.2), b_k in §4.5-4.6 |
| B | mass of marks (§1.1); B=3K/h bound on |q_i| (§3.2); B in [-B,B] (§7.5); B_{ki} pivot form (§1.2) | various | | four clashes |
| N | patch size (2L+1)^2 | §1.4 | | |
| L | patch radius 32(d+1) (§1.4, §7.1), 100(d+1) (§6.6) | | | CLASH: L_E (congruence matrix) |
| K | ell^{1/100} cutoff (§1.4); 64 in §7 | §1.4, §7.1 | | CLASH: K^{(0)}, K_{ij} Schur matrix entries (§2); K is also used as cutoff |
| u | exp(-ell^{1/4}) (off-segment exclusion) | §1.4 | | CLASH: u_j, u_i eigenvectors/solution (§1.1, §6.3), u=normalized mark in §4.5 |
| E | marked energy (units sigma) | §1.5 | sigma | |
| v_i, w_i | physical / bare-path potentials; w_i = reconstructed bare diagonal | §2 | sigma | global V_x = sigma g_x; here v_i = potential in units of sigma, i.e. v_i = g |
| D | sea block H_sea-E (§2.1); D_i' diagonal scaling (§2.3); D_0=log(2B) (§3.2); D=ell+log 4 (§7.3) | | | four meanings |
| e_0, e_i | coefficient of entry error | §2.1-2.2 | | |
| L_E | total change of basis | §2.3 | | |
| A | endpoint weight $e^{s_d}/\sum e^{2s_i}$ (§3.1); adjacency in global notation | §3.1 | | CLASH with global A (adjacency) and with block A in §2 proof of review |
| q | S_n (§1.2); vector q_i = h^{-1}(w_i-E) (§3.1) | | | two meanings |
| r | signed endpoint amplitude ratio (§4.2); r_i=eps_i e^{y_i} (§3.1) | | | two meanings; also r_+, r_- (rate limits) |
| s | exponent s=1/2 or 1-1/ell in REPORT2 fractional moment (§1.4, §1.5, §6.1); s_i partial sums (§3) | | | clash |
| s_i, y_i | log-amplitude increments and partial sums | §3.1 | | |
| delta | ell^{-1/4} strip margin | §4.1 | | |
| theta, phi | endpoint direction vectors (§4.4); tilt theta (§6.1) | | | clash |
| Delta | splitting of marked/companion pair | §4.4 | sigma | |
| g_0 | exact endpoint coupling modulus h^{1+q} | §4.2 | | |
| W, G | two-column response; interior cavity resolvent | §4.2 | | G also used for resolvent G(z)=(H-z)^{-1} globally, consistent in §6 |
| a, b_+, b_-, c, eta, epsilon | §6 constants | §6 | | eta here = positive imaginary resolution at z=i eta: matches global eta role but is fixed eta=h^2 e^{sqrt ell}; epsilon=e^{-sqrt ell/2} |
| A_h(eta) | E g^2/(|g|+eta+4h^2/eta)^2 | (7) | | |
| r_-, r_+ | liminf/limsup of -d^{-1}log Q_d(infinity) | page 1 | | new (inverse rates) |
| Z_h | integral_{-D}^{D} exp(-h^2 cosh 2y) dy | §7.3 | | |
| gamma, E_1 | Euler constant, exponential integral | (11) | | |
| C(h) | gluing constant | (10) | | |
| m_d | (2 pi)^{-d/2}/sqrt(d+1) | §3.1 | | |
| rho | standard Gaussian density | used | | as global |
| sigma | disorder strength | | | mixed: energy unit |

Global quantities not used or not matching: C_d (strong-disorder coefficient) is not named (replaced by U_d / k_d); R=d-1 square radius not used; G(z) used in §6 as global; benchmark cell sigma=2.309 J, R=10 not mentioned (h=0.433 is far outside h<=h_*; and also outside h<=e^{-6}); P_R, Q_d half-plane: Q_d as global.

## 3. Definitions

- Excursion volume V_d(t): d-1 heights of a nonnegative excursion pinned to zero at both ends, steps of modulus at most one, adjacent height sums at most t (page 1, line 8); equivalently the pivot polytope 0<t_i<2, S_i>0, B_{ki}>0, q<t (§1.2).
- Pivot coordinates: n=d-1, S_i=i-sum_{j<=i}t_j, S_0=0, q=S_n, B_{ki}=q+S_i-S_k-S_{k-1}; pivots p_i = +-h^{t_i} (§4.2).
- Marks: for real normalized eigenvectors u_j of a finite patch, b_j=u_j(0)u_j(x); the mark j carries unnormalized weight b_j^2 dP; its ordinary-average row is 1+sum_{k!=j}(b_k/b_j) sinc(sigma T(E_k-E_j)) (§1.1).
- Axial segment: sites 0..d on the straight horizontal line, both endpoints included (§1.5).
- Sea: all patch sites off the axial segment; D=H_sea-E (§2.1).
- Bare path H_path(w): tridiagonal matrix with diagonal w_i and links -h (§2.3).
- Sheets / log-amplitude parametrization u_i=+-e^{s_i} (§6.3).
- Plateau Pi^{patch}_{(d,0),0}: patch value of the diagonal-sum plateau (9).
- Inverse rates r_-, r_+ and bases b_-(h), b_+(h) (page 1, (2), (6), (9)).
- Joint window: 0<h<=h_*, 2<=d<=ell^{1/1000}, 0<=tau<=d; "first window" of L1. "L1, L2, L3": program labels (L1 first-window theorem, L2 fixed-disorder time law, L3 spatial rate existence/sharp base) not defined in REPORT9, defined in earlier reports/project documents.
- Bridge-range law F: distribution of the range of a Brownian bridge (formula in §5.2); first crossing T_f(d).

## 4. Literature cited

| reference as cited | what is used | read / memory |
|---|---|---|
| REPORT2 (5)-(7), (10)-(11), (13)-(14), (15), §§4.1, 5.1.7, 6 | static/dynamic truncation, fractional-moment majorants, coefficient asymptotic, central density, projection-uniform spacing | internal reports; reviewed in REVIEW2 |
| REPORT5 §1, (4), §§2, 4 | bare-path response, Schur pencil, volume identity, bridge range | internal; REVIEW5 |
| REPORT7 §§1-5, (1), (4), §2.2-3, §3.8; REVIEW7 §§1-4 | marked spectral row, exact path density, cosh product/Bessel expansion, Cesaro first-crossing, walk-tail repair to 1/11.85 | internal |
| REPORT8 F3, REVIEW8 F3 | scalar moment loss explaining the constant 2eM vs 4M | internal |
| Brownian-bridge range distribution | F(z) series | cited via REPORT5 §4 / REVIEW7 §1 (no external reference given) |
| Spectral averaging (not named by an author) | integrating a last-site potential | classical, no citation given |
| Bessel function expansion (K_0) | Z_h expansion | cited via REPORT7 §2.2-3; no external reference |
No external literature is cited by name in REPORT9; everything is internal chains of reports.

## 5. Corrections and caveats

Referee corrections: none. Every claim A, B, C, D (implication), E is "Correct as written"; the gluing estimate (10) is "Unproved" (it is posed as open). Reviewer's remarks that sharpen without correcting: loose constant 12(d+1)^{7/2} delta; Markov bound with better constant 32/(1-8 sqrt h) h^{1/4} 2^{-k}; b_-/(h ell)>5x10^{-5} instead of 10^{-5}; in the review the exponent printed "(113)" and "(259)" refer to file line numbers 113 and 259 of REPORT9 (not equation numbers).

Possible typesetting issues in REPORT9 not flagged by the referee: "qquad" typed as ",qquad"/"D,qquad" and "E A,qquad" at lines 78, 239; "i_im" for sqrt(-1) in §6.4; definition "bound D_L <= 4(6 sqrt h)^L" quoted without full source.

Scope caveats stated by the report:
- (1) is a joint-limit statement: h<=h_*=exp[-exp(10000)], d<=ell^{1/1000}, d>=2; "extremely conservative onset".
- The constant limiting statements need d -> infinity in the window (and log(JT)/(ell sqrt d) -> xi).
- The second window d<=h^{-c} for the SAME plateau is false (w-strict-correction-log-distance); (11) is a lower bound only; the time fraction divided by the actual plateau could have the same limit.
- Rate brackets are at fixed disorder 0<h<=e^{-6} and do not exchange spatial and disorder limits; existence of the rate, sharp base, power prefactor are open.
- (1) cannot be applied at fixed h (deterministic bounds grow); (10) is an unproved sufficient estimate; the time law at fixed disorder (L2) and the renormalized law beyond the first window are open.
- No fixed-disorder eigenvalue identification is implicit in the bulk factor (§5.2).
- Odds (65%, 40%) are subjective.
- The proof in 4.4/4.5 uses the retained marks only; "bad marks" are converted to a time error only after the estimate on total axial mass.
- Benchmark cell (sigma=2.309 J, R=10, h=0.433) is outside every range proved here (h<=h_* or h<=e^{-6}=0.0025).

## 6. One paragraph

REPORT9 proves, for astronomically strong disorder (h = J/sigma below exp[-exp(10000)]) and axial distance d up to a small power of log(1/h), that the plateau of the averaged half-plane population equals an explicit leading formula U_d with relative error ell^{-1/20}, and that the time dependence is given by the volume of a constrained excursion polytope, so first-crossing times follow the Brownian-bridge range law in the scaling log(JT) ~ ell sqrt d. It shows the same equivalence fails at d ~ ell/100 (the plateau is larger by a fixed factor), and at fixed moderate disorder (h<=e^{-6}) brackets the exponential decay rate of the plateau within a factor 2e of the base. Existence of the rate is reduced to an unproved gluing estimate.
