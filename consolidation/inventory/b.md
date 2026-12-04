# Inventory b: REPORT10 (theory/large_t/REPORT10.md, 238 lines) with REVIEW10 (169 lines)

Status of the referee report: REVIEW10.md is COMPLETE (verdict table at lines 1-10, sections 1-7, ends with the exact-check paragraph at lines 167-169). Every claim in the table is "Correct as written" except D (one-page scope), "Correct with a stated repair". "Referee report incomplete" does not apply to any node.

Conventions of REPORT10 to keep in mind throughout: energies are in units of sigma (REPORT10 §1.1: "Use energy units sigma"), hopping entries are -h, h = J/sigma, ell = log(1/h). "G1-G5" are the owner's open-problem labels (G1 = large-d plateau equivalent with corrections, G2 = a companion statement on the same windows, G3 = existence of the spatial rate, G4 = fixed-disorder bracket, G5 = obstructions); REPORT10 never defines them in the file, so their exact wording is unknown here. Q_d(infinity) in REPORT10 = half-plane plateau at distance d (global Q_d, infinite-time/plateau value).

## 1. Nodes

#### b-fixed-disorder-bracket
- Title: Two-sided bracket on fixed-disorder spatial rate
- Kind: theorem
- Statement: Put $\ell=\log(1/h)$, $p=\ell^{1/8}$, $m=\lfloor p\rfloor$, $M=1/\sqrt{2\pi}$, $b=4Mh\ell$. For every $0<h\le\exp[-\exp(10000)]$ (i.e. $\ell\ge e^{10000}$), let $r_-,r_+$ be the lower and upper limits of $-d^{-1}\log Q_d(\infty)$ as $d\to\infty$ at that fixed disorder. Then (1): $-\log b-\dfrac{20\log\ell}{m+2}\le r_-\le r_+\le-\log b+\dfrac{10}{p^2}$. Consequently the explicit upper and lower plateau bases have ratio at most $\exp[20\log\ell/(m+2)+10/p^2]$. (Report text: "both inverse rates have the constant $-\log(4M)$ after subtracting $\ell-\log\ell$"; see referee repair.) Existence of $\lim_d -d^{-1}\log Q_d(\infty)$ at fixed $h$ is NOT proved.
- Source: REPORT10 one-page §"Derived here (§§1-5)", eq. (1), lines 3-9; proved in §§2-5 (lines 35-147). Eq (1) is stated again as the two-limit estimate in lines 18, 230.
- Label in the report: Derived here
- Depends on: b-box-contraction-upper (left inequality), b-lower-assembly (right inequality), b-input-lattice-to-patch; REPORT2 §3.1, §§3.3, 3.6, 4.1, (5)-(6) (fractional-moment path bound, root spectral averaging, static patch comparison; via b-input-lattice-to-patch); REPORT9 §6 (predecessor lower bound, base ~ M h ell) and REPORT8 F3 (predecessor upper base 2eM h ell), for comparison only.
- Referee: Correct as written (REVIEW10 table row A, line 3; §1 lines 14-49 and §2 lines 51-79). Row D (line 9), "Correct with a stated repair": state the rate constant as an $h\downarrow0$ limit, namely $\lim_{h\downarrow0}[r_\pm(h)-(\ell-\log\ell)]=-\log(4M)$ (REVIEW10 §5, lines 135-139); the enclosure width $20\log\ell/(m+2)+10/p^2$ is strictly positive at every fixed $h$ and tends to 0 only as $h\downarrow0$. "The ratio of the two exponential bases refers to rate envelopes, with subexponential distance factors permitted."
- Checks: Explicit error sizes (REVIEW10 §6, lines 143-165, row E): at $\ell=e^{10000}$, $p=e^{1250}$: $20\log\ell/(m+2)=2.709739964765739\ldots\times10^{-538}$, $10/p^2=1.835672669162157\ldots\times10^{-1085}$. Threshold: the gap $F(p)=160\log p/(\lfloor p\rfloor+2)+10/p^2$ first drops below 1 at $\ell=1122^8\approx2.51156\times10^{24}$ and below 0.1 at $\ell=15429^8\approx3.21146\times10^{33}$ (exact table in REVIEW10 lines 160-163); theorem is only proved for $\ell\ge e^{10000}$. These are evaluations of the error formula, not extensions of the proved range.
- Proof length: about 110 lines of §§2-5 combined (see the two sub-nodes).

#### b-input-lattice-to-patch
- Title: Fractional moments, root averaging, patch comparison
- Kind: lemma
- Statement: (i) On a finite induced graph, at real deterministic energy every principal resolvent block exists a.s. For $0<s<1$ a depleted self-avoiding expansion bounds each length-$k$ term in $\mathbb E|G_{xy}|^s$ by $c_s^{k+1}h^{sk}$, $c_s\le1+2M/(1-s)$, also for variance-two Gaussians; for a specified path, conditional on all potentials off that path. (ii) After removing the source, $w=(H^{(0)}-E)^{-1}h\mathbf 1_{j\sim0}$, $u=(1,w)$; the real-energy plateau integrand for projection onto $S$ is $\mathbb E[\rho(E+h\sum_{j\sim0}w_j)\|1_Su\|^2/\|u\|^2]$, hence for $S\not\ni0$ at most $M\sum_{y\in S}\mathbb E|w_y|^s$; expected root spectral mass outside $[-K,K]$ is at most $2\exp[-(K-4h)^2/2]$. (iii) Static error replacing the lattice by the centered open square of radius $L$ (site or site projection) is at most $4e^{-(K-4h)^2/2}+2KC_hh^{1/4}\sqrt{2D_L(8L+4)c_{1/2}X}$, $C_h=3M+2h\|\rho'\|_\infty$, $X\le1+\sum_{k\ge1}(8\sqrt h)^k$, $D_L\le\sum_{k\ge L}(8\sqrt h)^k$, $c_{1/2}<2$; same for finite subsets exhausting a half-plane by positivity.
- Source: REPORT10 §1.1-1.3, lines 22-31 (item 4, line 33, only records REVIEW9's verdict on predecessors).
- Label in the report: Proved input
- Depends on: REPORT2 §3.1, §§3.3, 3.6, 4.1 and (5)-(6): fractional-moment bound, plateau integrand/spectral averaging, tail and patch comparison. REVIEW7 §1 for the comparison. Literature: Aizenman-Molchanov fractional-moment method (implicit).
- Referee: not reviewed here (taken from REVIEW2 §§2-4 and REVIEW7 §1, as cited by the report; REVIEW10 uses it without comment, e.g. lines 49, 79).
- Checks: none in REPORT10.
- Proof length: 0 (cited); statement about 10 lines.

#### b-box-contraction-upper
- Title: Box fractional-moment contraction, upper bound
- Kind: bound
- Statement: Range as in (1) ($\ell\ge e^{10000}$). Put $\delta=\ell^{-2}$, $s=1-\delta$, $C=4\ell^2$ ($c_s\le C$, $h^s=he^{1/\ell}$). In the square of radius $m$ about $x$, intersected with any deterministic induced subgraph, the real resolvent satisfies, for every inner boundary site $u$ of the geometric square and all real $E$, (2): $\mathbb E|G_{xu}(E)|^s\le\ell^6b^m$ (missing sites give 0). Two-cut criterion: for $\Omega$ finite induced, $B_0=\Omega\cap B_m(x)$, $B_1=\Omega\cap B_{m+1}(x)$, $D_1=\Omega\setminus B_1$, $G^\Omega_{xy}$ is a sum of $h^2G^{B_0}_{xu}G^\Omega_{vw}G^{D_1}_{ty}$ over edges leaving $B_0$ and $B_1$, with $\mathbb E_{v,w}|G^\Omega_{vw}|^s\le2C$. With weight $e^{\theta|y_1-x_1|}$, $\theta=-\log b-20\log\ell/(m+2)>0$, the weighted-susceptibility coefficient is at most $[8(m+2)+4]^2\,2Ch^{2s}\ell^6b^me^{\theta(m+2)}\le\ell^{15}b^{m+2}e^{\theta(m+2)}\le\ell^{-5}$; induction on volume bounds the susceptibility by twice the local constant ($(2m+3)^2\,2Ce^{\theta(m+1)}$). With $K=4h+\sqrt{2\theta d}$ the half-plane plateau is at most a fixed $h$-dependent constant times $(1+K)e^{-\theta d}$, uniformly in finite squares, hence on the lattice. Conclusion: $r_-\ge\theta$, the left inequality of (1). Inner ingredients: straight axial segment is the unique shortest path (length $m$); all longer terms cost at most $2C(4Ch^s)^{m+1}\le b^me^{-\ell/2}$; large-potential part costs $\le 2^{N/2}e^{-\ell^2/16}2C(4Ch^s)^m$, $N\le(2m+1)^2$; $|E|>\ell$ by Neumann series; sea potential within $a=e^{-\sqrt\ell}$ of $E$ excluded; sea elimination (error $e_0=2h^2(8/a)^{m+3}$, $e_i\le e_0[40(\ell+1)]^m\le h^{3/2}$, triangular congruence, rescaling $D_i$, $|\log D_i|\le2mh^{3/2}$, physical element $=D_mG^{\rm chain}_{0m}$); chain integral in log-ratio coordinates $r_i=\pm e^{y_i}$ with $B=2\ell/h$, $D=\log(2B)$, $g=2De^{\delta D}$, disjoint flagged pairs each with weighted log area $\le16$, total $(1+1/\delta)g^m(1+16/g^2)^m$, and the key point that the joint constraint on successive ratios gives the factor $4M$ (per site $2Mh\cdot 2\ell$).
- Source: REPORT10 §2.1-2.7, eq. (2), lines 35-62.
- Label in the report: Derived here (the finite-volume fractional-moment criterion is "proved directly; of the Aizenman-Schenker-Friedrich-Hundertmark type", line 55)
- Depends on: b-input-lattice-to-patch (fractional-moment path bound, $\S$1.1; plateau integrand $\S$1.2; patch comparison $\S$1.3); REPORT9 §2 (small-block congruence, rederived here for a real resolvent); REPORT8 F3 (scalar-pivot envelope $2eM$, the weaker predecessor; the paired-ratio estimate replaces it); literature: Aizenman-Schenker-Friedrich-Hundertmark finite-volume criterion.
- Referee: Correct as written (REVIEW10 table rows A and A-upper, lines 3-4; §1 lines 14-49). Referee adds that the coefficient in the weight step is "at most $7200\ell^{6+1/4}\le\ell^{15}$" (line 47) and that the inequalities "have slack at $\log\ell\ge10000$" (line 16); the $4M$ vs $2eM$ difference of REPORT8 F3 is confirmed (line 43).
- Checks: Exact rational-arithmetic checks (REPORT10 §4.8 line 133; REVIEW10 §7 lines 169): two-cut identity with distinct and coincident middle sites, path congruence with triangular slopes and inverse endpoint factor, verified on an open 7x5 patch by the referee and a 6x3 patch by the author. Files: /home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/theory/large_t/scratch10/cofactor_check.py and .../theory/large_t/review10_scratch/check_exact.py. All other estimates are analytic.
- Proof length: about 28 lines (report lines 37-62; densest steps 3-5).

#### b-shell-deletion-lower
- Title: Buffered strip and lower comparison at width eta
- Kind: lemma
- Statement: With $a=e^{-\sqrt\ell}$, $D=\ell-4\sqrt\ell$, $W=p\ell$, $R=\lceil100p\rceil$, $\eta=e^{-10W}$, $\epsilon=e^{-\sqrt\ell/2}$, $L=100(d+R+1)$, $P$ the horizontal segment with vertices $0,\dots,d$. Require $|v_j|>a$ at every site at graph distance $1\le k\le2R$ from $P$; probability at least $(1-2Ma)^{4Rd+8R^2+4R}$ (shell $k$ has $2d+4k$ sites); sites beyond the strip are free. Delete every site of the shell at distance $R$ one at a time at $z=i\eta$: $G_{0d}=G'_{0d}+c/(v_j-\zeta)$, $\zeta=i\eta+B_j^tG'B_j$, $\|B_j\|\le2h$, and $|\zeta|\le t=\eta+16h^2/a$ uniformly through all deletions (local ball of radius $R-2$, Dirichlet inverse norm $\le2/a$, compression $\le(2/a)(4h/a)^{R-3}$, neighbour compression $\le4/a$). Squared Schur formula with denominator $(|v_j|+t)^2$ and even conditional density gives $\mathbb E_j|G_{0d}|^2\ge(1+t/a)^{-2}|G'_{0d}|^2$; total deletion factor $(1+t/a)^{-2(2d+4R)}$; the remaining endpoint element is that of the finite island at distances $<R$.
- Source: REPORT10 §3.1-3.3, lines 64-84.
- Label in the report: Derived here
- Depends on: REPORT9 §6.2 (reverse deletion algebra; REPORT10 changes the estimate of the Schur shift because REPORT9's global bound $4h^2/\eta$ is too expensive at this width); b-input-lattice-to-patch not needed.
- Referee: Correct as written (REVIEW10 table row A-lower, line 5; §2 lines 53-57). Referee confirms shell counts, $|\zeta|\le t$, and that iteration over $2d+4R$ shell sites is legitimate because earlier constants are uniform in later potentials.
- Checks: deletion identity at nonzero imaginary energy verified exactly (REVIEW10 §7 line 169) on 7x5 patch; paths as in b-box-contraction-upper.
- Proof length: about 20 lines.

#### b-signed-walk-determinant
- Title: Confined signed walk, cofactor and determinant bounds
- Kind: lemma
- Statement: Eliminating detuned island sites onto $P$ gives segment Schur matrix $F(z)$; entries $=$ bare path minus $zI$ plus $H_{ij}(z)$, with (3): $|H_{ij}(z)|\le H_k:=\frac{32h^2}{a}(4h/a)^k$, $k=|i-j|$, $z=0,i\eta$, and $\|F(i\eta)-F(0)\|\le2\eta$. Real signed amplitudes $u_0=1$, $u_i=\pm e^{s_i}$, $1\le i\le n=d+1$, $|s_i|\le W$, $|s_i-s_{i-1}|\le D$ solve (4): $F(0)u=hu_ne_d$ for the $d+1$ segment potentials, all $|v_i|\le3e^{-4\sqrt\ell}$. Endpoint cofactor of $F(z)$ at both energies has modulus at least $h^d(1-\epsilon)^d$. Parametrization injective on all sign sheets; absolute Jacobian $h|{\rm cof}_{0d}F(0)||u_n|\ge h^n(1-\epsilon)^de^{-W}$; Gaussian density $\ge[M\exp(-5e^{-8\sqrt\ell})]^n$. Confined walk: $\Pr(\text{stay in }[-W,W])\ge{\rm sinc}(\pi D/(2W))^n\ge(1-p^{-2})^n$. Probability of the constructed segment set (5): $\ge e^{-W}(1-\epsilon)^d[4MhD\,e^{-5e^{-8\sqrt\ell}}(1-p^{-2})]^n$. Determinant upper bound at positive imaginary energy: with $S=UL^{-1}C_0^{-1/2}$, singular values $s_j(S)\le2ne^{2W}/(j\sqrt h)$, $s_{2j-1}(AB)\le s_j(A)s_j(B)$, $g=32\eta e^{4W}/h$, $|\det S|^{-2}=h^n|u_n|$: (6) $|\det F(i\eta)|\le h^ne^W\exp[n(\epsilon+\pi\sqrt g)]$ and $|G^{\rm island}_{0d}(i\eta)|\ge h^{-1}e^{-W}(1-\epsilon)^de^{-n(\epsilon+\pi\sqrt g)}$.
- Source: REPORT10 §4.1-4.8, eqs. (3)-(6), lines 86-133. (Note: the typeset (3) at line 91 contains a typo "qquad" in the source.)
- Label in the report: Derived here (4.8 is an algebra check)
- Depends on: b-shell-deletion-lower (detuned shell and island); REPORT9 §6.3 (predecessor Jacobian, independent bands of length $(1/2-1/\sqrt\ell)\ell$); b-box-contraction-upper (same bypass-length counting $4^lh^la^{1-l}$).
- Referee: Correct as written (REVIEW10 table row A-lower, line 5; §2 lines 59-73). Referee checks the cofactor row/column-sum bound $3H_0/(hq)$, the singular values of $L^{-1}$ (eigenvectors $\cos((i+1/2)\alpha)$, $\alpha=(2j-1)\pi/(2n+1)$), and the product inequality.
- Checks: Exact rational arithmetic, 6x3 patch (author, REPORT10 line 133) and 7x5 patch (referee, REVIEW10 line 169): both Jacobian determinant identities, common Laplacian cofactor, anchored gradient form, reconstructed marked vector, Schur reconstruction. Files as in b-box-contraction-upper.
- Proof length: about 45 lines.

#### b-lower-assembly
- Title: Lattice plateau lower bound at fixed disorder
- Kind: bound
- Statement: For an $N$-site patch, sample by sample $\sum_j|u_j(0)u_j(d)|^2\ge(\eta^2/N)|G_{0d}(i\eta)|^2$. Multiplying the strip probability, deletion factor, probability (5), the square of (6), and $\eta^2/N$ ($N=(2L+1)^2$) gives (7): the liminf of the $d$-th root of the patch plateau is at least $b(1-2Ma)^{4R}(1+t/a)^{-4}(D/\ell)(1-p^{-2})e^{-5e^{-8\sqrt\ell}}(1-\epsilon)^3e^{-2(\epsilon+\pi\sqrt g)}\ge be^{-10/p^2}$, with each of $8R(2Ma),4t/a,8/\sqrt\ell,5e^{-8\sqrt\ell},8\epsilon,2\pi\sqrt g$ at most $p^{-2}$ and confinement at most $2p^{-2}$. With $K=4h+\sqrt{2L\ell}$, the patch-to-lattice error has inverse exponential rate at least $50(\ell/2-\log8)>2\ell$ per unit $d$, so the bound passes to the infinite-lattice axial plateau, giving $r_+\le-\log b+10/p^2$. Remark (§5.3): the factor-four loss of REPORT9's lower bound came from independent heights in a band of length $(1/2-1/\sqrt\ell)\ell$ per site (log volume $\ell/2$ per step) versus $2\ell$ here; a smaller $\eta$ is affordable because of the shell.
- Source: REPORT10 §5.1-5.3, eq. (7), lines 135-147.
- Label in the report: Derived here
- Depends on: b-shell-deletion-lower; b-signed-walk-determinant; b-input-lattice-to-patch (§1.3 patch comparison); REPORT9 §6.3 (comparison remark).
- Referee: Correct as written (REVIEW10 table row A-lower, line 5; §2 lines 75-79). The referee gives explicit bounds: the six quantities are at most $1616\ell^{1/8}e^{-\sqrt\ell}$, $4e^{-9\ell}+64e^{-\ell}$, $8\ell^{-1/2}$, $5e^{-8\sqrt\ell}$, $8e^{-\sqrt\ell/2}$, $2\pi\sqrt{32}e^{-5\ell/2}$, each $\le\ell^{-1/4}=p^{-2}$ for $\log\ell\ge10000$; "even $8p^{-2}$ suffices in the printed $10p^{-2}$". Also confirms the description of the old factor-of-four loss (line 79).
- Checks: none beyond the exact-algebra ones above; all estimates analytic.
- Proof length: about 12 lines.

#### b-soft-width-lower-bound
- Title: One-sided plateau lower bound, soft width
- Kind: theorem
- Statement: Let $Z=K_0(h^2)=\int_{\mathbb R}\exp[-h^2\cosh(2y)]dy$. (8): along every sequence $h\downarrow0$, $d\to\infty$, $d\le h^{-1/1000}$, $\liminf Q_d(\infty)\big/\big\{\frac{\sqrt{3\pi/8}}{\ell d^2}[2MhK_0(h^2)]^d\big\}\ge1$. Explicit version (10), for $2\le d\le h^{-1/1000}$: $Q_d(\infty)\ge(1-10^8(d+1)^2h^{1/4})\frac{(2MhZ)^d}{\sqrt{d+1}}[\mathbb EA-2dh^{1/8}]-h^{2d}$, where $A=e^{s_d}/\sum_{j=0}^de^{2s_j}\le1$ and the expectation is over independent increments $Y_i$ of density $e^{-h^2\cosh(2y)}/Z$. Ingredients: square of radius $100(d+1)$; with probability $\ge1-10^6(d+1)^2h^{1/4}$ the sea block has inverse norm $\le2h^{-1/4}$ and (9) $|H_{ij}(E)|\le h^{3/2}(256h)^{|i-j|}$; event $\mathcal G=\{|s_j-s_i|\le(j-i)(\ell-\log512)+\ell/8\ \forall i<j\}$ has $\Pr(\mathcal G^c)\le2dh^{1/8}$ ($Z\ge\ell$, $h\mathbb Ee^{\pm Y}\le\sqrt{\pi/2}/Z$); physical potentials via $F(E)u=0$, $|v_i-w_i|\le4h^{11/8}$, cofactor modulus $\ge h^d(1-h)^d$ (signed Laplacian argument); marked observable $\ge(1+64h^{3/2})^{-1}/\sum u_i^2$; energy cut $|E|\le h^{-1/6}$ with density ratio $\ge\exp[-16(d+1)h^{11/8-1/6}]$; completing the square gives $M^d/\sqrt{d+1}$; sign sum gives $2^d\prod e^{-h^2\cosh2Y_i}\prod\cosh(\cdot)$ and the coshes are dropped; cyclic exchangeability gives $\mathbb EA\ge d^{-1}\mathbb E[1/(2\cosh s_d)]$; Fourier local limit $\ell\sqrt d\,p_{s_d}(v)\to\sqrt{3/(2\pi)}$ uniformly on bounded $v$ and $\int(2\cosh v)^{-1}dv=\pi/2$ give $\liminf\ell d^{3/2}\mathbb EA\ge\sqrt{3\pi/8}$. Volume error uses $L=100(d+1)$, $8\sqrt h\le h^{.49}$, bound $<h^{2d}$.
- Source: REPORT10 §6.1-6.7, eqs. (8)-(10), (9), lines 149-189; summarized on one-page lines 11-16.
- Label in the report: Derived here
- Depends on: b-input-lattice-to-patch (§1.1 at exponent 1/2, §1.3 with $K=4h+\sqrt{2L\ell}$); REPORT9 §7 (sea estimate, "independently checks"), REPORT9 §§5-7 (cyclic inequality, Gaussian sign integration, Fourier local-limit scheme, earlier fixed truncation of the step width); literature: standard local limit/Fourier inversion, Bessel $K_0$.
- Referee: Correct as written (REVIEW10 table row B, line 6; §3 lines 83-105). Referee wording clarification (row D, REVIEW10 §5 lines 135-141): the proof retains the full normalizer $Z=K_0(h^2)$ and pays for exceptional increments under the product law; by (167) with $j=i+1$ the retained log steps satisfy $|Y|\le9\ell/8-\log512$, whereas the old cutoff $|Y|\le\ell+\log4$ would have discarded a nonzero constant of the step-width expansion. The referee also records that the fourth-moment tail control and $L^1$ convergence are fine.
- Checks: the Fourier/limit steps are analytic; algebra identities (Schur reconstruction, signed cofactors, anchored form) checked exactly on 6x3 (author) and 7x5 (referee) patches. Files as above.
- Proof length: about 40 lines (§6.2-6.7).

#### b-c0-necessary-condition
- Title: Lower bound on lattice step-width correction
- Kind: criterion
- Statement: By the Bessel expansion $Z=2\ell+\log2-\gamma+O(h^4(1+\ell))$ (REPORT7 §2.3), (8) implies the necessary condition (11): any candidate G1 law with the stated width expansion (base $4Mh\ell(1+c_0/\ell+o(1/\ell))$) and a window containing every $d\to\infty$ up to $\ell^c$, $c>1$, must have $c_0\ge(\log2-\gamma)/2$. The prefactor is forced to be $A(h)\sim\sqrt{3\pi/8}/\ell$ by the refereed slow joint limit of REPORT7 (1) at $d=\lfloor\sqrt{\log\ell}\rfloor$; use (8) at $d=\lfloor\ell\rfloor$. More generally for $d/\ell\to\alpha\in(0,\infty)$ the liminf relative to the uncorrected large-$d$ equivalent is at least $\exp[\alpha(\log2-\gamma)/2]$. It is one-sided and does not identify $c_0$; the isolated path has $c_0=(\log2-\gamma)/2$ for its zero-marked-energy rate, but neither that value nor the bridge diffusivity is identified for the lattice.
- Source: REPORT10 §6.8, eq. (11), lines 191-195; lines 16, 18.
- Label in the report: Derived here
- Depends on: b-soft-width-lower-bound (8); REPORT7 §2.3 (Bessel expansion of $K_0(h^2)$), REPORT7 (1) (refereed slow joint limit), REVIEW7 §2; REPORT9 (11) (earlier proportional-log correction, truncated-tail loss removed here).
- Referee: Correct as written (REVIEW10 table row B, line 6; §3 lines 107, and §5 lines 139-141). Referee adds: "Equality of the lattice coefficient with the isolated-chain value would require an upper estimate" (line 107).
- Checks: none numerical.
- Proof length: about 6 lines.

#### b-fixed-distance-obstruction
- Title: No uniform $d^{-2}\lambda^d$ law down to $d=2$
- Kind: obstruction
- Statement: Fixed-distance half-plane asymptotic $Q_d\sim U_d=h^d\ell^{d-1}C_d$, $C_d=2^{d-1}\pi M^dV_d/\sqrt{d+1}$ (refereed lattice theorem, inherited), with excursion volumes $V_2=1$, $V_3=1$, $V_4=4/3$. Then $\lim_{h\downarrow0}\frac{(2^2Q_2)(4^2Q_4)}{(3^2Q_3)^2}=\frac{1024}{243\sqrt{15}}\ne1$. Any common $A(h)d^{-2}\lambda(h)^d(1+o(1))$ at the three distances gives exactly 1 for this limit. Hence G1 "literally uniform down to $d=2$" is false regardless of the choice of $A(h),\lambda(h)$; the bounded-distance prefactors are $C_d$ and the $d^{-2}$ law needs a lower endpoint tending to infinity.
- Source: REPORT10 §7.1, lines 199-204; also lines 18.
- Label in the report: Derived here (fixed distances), the input $Q_d\sim U_d$ is stated as the refereed lattice theorem
- Depends on: REPORT2 (13)-(14) and §5 (fixed-distance asymptotics $Q_d\sim U_d$ and excursion volumes); REVIEW7 §§1, 3.
- Referee: Correct as written (REVIEW10 table row C, line 7; §4 lines 111-117). Referee recomputes: $\frac{64}{81}\frac{C_2C_4}{C_3^2}=\frac{64}{81}\frac4{\sqrt{15}}\frac43=1.0880479963\ldots$; $V_4=1+\int_0^1(1-t)^2dt=4/3$.
- Checks: Arithmetic recomputed by the referee (line 115). I also checked $1024/(243\sqrt{15})\approx1.0880$ by hand.
- Proof length: about 6 lines.

#### b-isolated-chain-input
- Title: Isolated chain rate at marked energy zero
- Kind: formula
- Statement: At marked energy zero the isolated-chain rate is $2Mh\Lambda_h$, $\Lambda_h$ the top eigenvalue of $T_{ij}=(h^2)^{i+j}K_{i-j}(h^2)/\sqrt{(2i)!(2j)!}$ on nonnegative integers; $Z(\Lambda_h-Z)\to\pi^2/8$; the coshes change the log rate by $(\pi^2/8+o(1))/Z^2$ leaving the additive constant of the width unchanged (matters at $d\asymp\ell^2$ even on the chain). Candidate range scale for the unpinned zero-energy transfer ensemble: $s_{\rm path}(h)=2\sqrt{(\log\Lambda_h(t))''|_{t=0}}$ with Bessel order $i-j+t/2$ in the tilted matrix. These establish a CLT before imposing endpoint weight or gap test. Isolated chain only; no statement about the lattice.
- Source: REPORT10 §7.2, line 206.
- Label in the report: Proved input (isolated chain only)
- Depends on: REPORT7 §§2.4-2.7 and REVIEW7 §2.
- Referee: Correct as written (REVIEW10 table row C implied; §4 line 119). Referee: $\log(\Lambda_h/Z)=(\pi^2/8+o(1))/Z^2$; the range scale $s_{\rm path}$ "is a candidate used as a parameter in (13)"; the transfer variance is for the endpoint-unweighted ensemble; a CLT of transfer displacement alone gives no bridge law or gap law for the actual marked lattice process.
- Checks: none in REPORT10.
- Proof length: 0 (cited).

#### b-static-criterion
- Title: Sufficient estimates for static equivalent
- Kind: criterion
- Statement: For target $d\to\infty$, $d\le\ell^{3/2}$, $B_d=\sqrt{3\pi/8}(2MhZ)^d/(\ell d^2)$. In the patch of §6 let $\mu$ be the unnormalized half-plane mark measure ($|u_j(0)u_j(x)|^2$ per eigenpair $j$ and landing $x$, disorder averaged); $\mathcal T$ requires the axial landing, energy cut of §6.5, sea norm bound and (9), and own segment log ratios in $\mathcal G$. Two sufficient missing inequalities (12): $\mu(\mathcal T^c)=o(B_d)$ and $h^d\sum_\pm\int_{\mathcal G,|E|\le h^{-1/6}}A(y)\prod_{i=0}^d\rho(E+hq_i)\,d^dy\,dE\le(1+o(1))B_d$. Then (8), (12) and §1.3 would give the equivalent $Q_d(\infty)\sim B_d$ on this window. Neither inequality is proved; §6 only controls the complement under a reference product measure. The first off-axis landings with one extra transverse hop have $d+1$ shortest routes; axial two-extra-edge detours number $d(d+1)$ (referee: $2\binom{d+1}2$ counted with the first vertical sign); these counts give no bound on marked weight. (1) and (8) do not identify orders in $h$ for a lattice detour or sea correction to the transfer eigenvalue.
- Source: REPORT10 §7.3, eq. (12), lines 208-215.
- Label in the report: Derived here (static criterion); hypotheses (12) are NOT verified
- Depends on: b-soft-width-lower-bound (8) and the objects of §6.4-6.5; b-input-lattice-to-patch (§1.3); b-box-contraction-upper only for the remark that the box criterion pays a polynomial in $\ell$ per crossing (REPORT10 line 215).
- Referee: Correct as written (REVIEW10 table row C, line 8; §4 line 121): the implication "(12) plus (8) and volume comparison imply the equivalent" is correct; (12) itself is open. Referee notes the retained positive energy exponent, adjacent coshes and exact endpoint weight would need an upper integral estimate.
- Checks: none.
- Proof length: about 8 lines (sufficiency argument in the node statement).

#### b-time-criterion
- Title: Sufficient coupling for Brownian-bridge time profile
- Kind: criterion
- Statement: Under the normalized half-plane mark law $\nu=\mu/\mu(1)$ on a patch put $b_k=u_k(0)u_k(x)$, $k_*\ne j$ minimizing $b_k/b_j$, $Y=\log(h/|E_j-E_{k_*}|)$, $e_j=|1+b_{k_*}/b_j|+\sum_{k\ne j,k_*}|b_k/b_j|$. With $s=s_{\rm path}(h)$, if there is a coupling of $\nu$ with a standard Brownian bridge of range $R_B$ such that (13): $\mathbb E_\nu e_j+\mathbb E\min\{1,|Y/(s\sqrt d)-R_B|\}=o(1)$, $s\sqrt d\to\infty$, then the time fraction follows the Brownian-bridge range law on log-time scale $s\sqrt d$ and the quantile $\log(JT_f)/(s\sqrt d)\to F^{-1}(f)$ (bridge-range distribution $F$) for fixed $0<f<1$, including first crossings, with lattice radius $L=\lceil100(d+1+Hs\sqrt d/\ell)\rceil$ for $JT\le e^{Hs\sqrt d}$, $H>0$ fixed. Spectral expansion: marked row $1+\sum_{k\ne j}(b_k/b_j){\rm sinc}(\sigma T(E_k-E_j))$; replacement error by $1-{\rm sinc}(e^{\log(JT)-Y})$ at most $e_j$; transition band half-width $w=(s\sqrt d)^{1/2}$ in log time costs $e^{-w}$ outside. Dynamical Duhamel loss at most $8JT$ times expected boundary norm (square root of REPORT2 (7), walk tail $(8\sqrt h)^L/(1-8\sqrt h)$, $K=4h+\sqrt{2L\ell}$). (13) is sufficient, not necessary (several companion levels may share the opposite-sign weight). Neither a real-energy cofactor comparison on a lower-mass subset nor a CLT for the unconstrained transfer process bounds the signed row under the actual normalization. (13) is NOT verified.
- Source: REPORT10 §7.4, eq. (13), lines 217-223.
- Label in the report: Derived here (time criterion); hypothesis (13) unverified
- Depends on: b-isolated-chain-input ($s_{\rm path}$); b-static-criterion (mark measure); REPORT2 (7) (boundary norm); REPORT7 §1 (marked-row test), REVIEW7 §2.
- Referee: Correct as written (REVIEW10 table row C, line 8; §4 lines 123-125). Referee adds: if a larger patch is used (13) is a hypothesis on that patch; the comparison does not show its scale and defect estimates persist under enlargement.
- Checks: none.
- Proof length: about 7 lines.

#### b-rate-existence-criterion
- Title: One-direction subadditivity criterion for the rate
- Kind: criterion
- Statement: At fixed $h$ put $l_d=-\log Q_d(\infty)$. If (14): $l_{i+j}\le l_i+l_j+C(h)\sqrt{i+j}$ for $i,j\ge1$, then $\lim_d l_d/d$ exists. Proof: iterated doubling from block length $k$ costs at most $3C(h)/\sqrt k$ per site; joining binary blocks smallest to largest costs at most $6C(h)\sqrt d$ for total length $d$; remainder of length $<k$ costs $o(d)$ at fixed $k$; so $\limsup l_d/d\le l_k/k+3C(h)/\sqrt k$; take $k\to\infty$ along the liminf. Finite logs follow from the positive lower construction for large $d$ and monotonicity in $d$. The opposite one-sided inequality suffices by changing signs. (14) is NOT proved: §2 gives submultiplication only for a fractional-resolvent susceptibility (upper bound on the plateau); §§3-5 lower bound a squared resolvent at positive width on selected strips; replacing actual $Q_iQ_j$ by those strip floors need not give an upper bound; (1) allows a log gap of order $(i+j)(20\log\ell/(m+2)+10/p^2)$, not summable per site along doublings.
- Source: REPORT10 §7.5, eq. (14), lines 225-230.
- Label in the report: Derived here (rate existence criterion); (14) unverified
- Depends on: b-fixed-disorder-bracket (finite logs, and the obstruction remark); REPORT9 §8 (two-sided gluing implication; this is the one-directional refinement).
- Referee: Correct as written (REVIEW10 table row C, line 8; §4 lines 127-131); "The weaker one-direction criterion is sufficient, refining REPORT9's two-sided formulation". Referee notes a remainder $r<k$ gives an additional $O_h(\sqrt d)$ if nonzero.
- Checks: none.
- Proof length: about 6 lines.

#### b-conj-static-equivalent
- Title: Conjecture: plateau asymptotic to $B_d$
- Kind: conjecture
- Statement: For $d\to\infty$, $d\le\ell^{3/2}$, the Gaussian half-plane plateau is asymptotic to $B_d=\sqrt{3\pi/8}(2MhZ)^d/(\ell d^2)$. Stated subjective odds 65%. Next estimates to prove are (12), particularly the actual marked mass of atypical segment ratios; the lower constant on this window is already proved by (8).
- Source: REPORT10 "Next theorem and odds" item 1, line 234.
- Label in the report: Conjecture (65% subjective odds)
- Depends on: b-static-criterion; b-soft-width-lower-bound.
- Referee: not reviewed as a claim; REVIEW10 §5 line 139: "The odds in the closing section are identified as conjectural."
- Checks: none.
- Proof length: 0.

#### b-conj-rate-exists
- Title: Conjecture: fixed-disorder rate exists
- Kind: conjecture
- Statement: The fixed-disorder rate $\lim_d-d^{-1}\log Q_d(\infty)$ exists throughout the range of (1) (odds 70%). Equation (14) would turn the two-limit estimate (1) into a single spatial inverse rate at each such $h$.
- Source: REPORT10 "Next theorem and odds" item 2, line 236.
- Label in the report: Conjecture (70% subjective odds)
- Depends on: b-rate-existence-criterion; b-fixed-disorder-bracket.
- Referee: not reviewed as a claim; REVIEW10 line 135: "Existence ... at a given $h$ remains unproved"; line 139 on odds.
- Checks: none.
- Proof length: 0.

#### b-conj-bridge-time-profile
- Title: Conjecture: bridge-range time fraction
- Kind: conjecture
- Statement: The actual time fraction has the Brownian-bridge range shape with leading scale $2\ell/\sqrt3$ for $d\to\infty$, $d\le\ell^{3/2}$ (odds 45%). The reference-step variance has the required order, while the actual marked spectral-row estimate (13) remains open.
- Source: REPORT10 "Next theorem and odds" item 3, line 238.
- Label in the report: Conjecture (45% subjective odds)
- Depends on: b-time-criterion; b-isolated-chain-input.
- Referee: not reviewed as a claim (REVIEW10 line 139 only notes odds are conjectural; line 139 also lists "the wide-window time profile" as open).
- Checks: none.
- Proof length: 0.

## 2. Notation

Units: energies are in units of sigma throughout REPORT10 (energy units $\sigma$, hopping $-h$, potentials $v_i\sim N(0,1)$); this is the "energies in units of sigma" convention, not physical energy.

| symbol | meaning in REPORT10 | where defined | units | clash / deviation |
|---|---|---|---|---|
| $h$ | $J/\sigma$ hopping in sigma units | §1.1, line 22 (implicit; "$-h$" hopping) | dimensionless | same as global |
| $\ell$ | $\log(1/h)$ | line 3 | dimensionless | same as global ($\log(\sigma/J)$) |
| $M$ | $1/\sqrt{2\pi}$ | line 3 | dimensionless | same as global M. Global $W=M/\sigma$ is NOT used; here $W=p\ell$ (see below) |
| $b$ | $4Mh\ell$ | line 3 | dimensionless | new symbol; also $b_k=u_k(0)u_k(x)$ in §7.4 (marks) |
| $p$ | $\ell^{1/8}$ | line 3 | dimensionless | NOT the global $p_t(x)$ |
| $m$ | $\lfloor p\rfloor$ box radius | line 3 | integer | new |
| $d$ | axial distance (segment $0..d$, $n=d+1$) | §3.1 | lattice units | global: $\|x-o\|_\infty$; here the source is at 0 and the landing at $d$ on the axis |
| $Q_d(\infty)$ | half-plane plateau population at distance $d$ | line 3 | dimensionless | global $Q_d$ is the half-plane population; "(infinity)" marks plateau |
| $r_\pm$ | limsup/liminf of $-d^{-1}\log Q_d(\infty)$ | line 3 | per lattice step | new |
| $G(z)$ | $(H-z)^{-1}$ in sigma units | §1.1 | 1/sigma-energy | same as global but sigma units |
| $\rho$ | standard Gaussian density | §1.2 | | same |
| $s$ | fractional-moment exponent $1-\delta$ | §2.1 | | clash: $s_i$ log amplitudes (§4, §6), $s_{\rm path}$, $s$ in §7.4; $s_j(\cdot)$ singular values (§4.7) |
| $\delta,C$ | $\ell^{-2}$, $4\ell^2$ | §2.1 | | $C$ also $C_d$, $C_h$, $C(h)$, $C_0$ (diag matrix §4.6) ; global $C_d$ means strong-disorder coefficient (here $C_d=2^{d-1}\pi M^dV_d/\sqrt{d+1}$ in §7.1, consistent in spirit) |
| $D$ | $\log(2B)$ in §2.5, $=\ell+\log(4\ell)$ per REVIEW10; but $D=\ell-4\sqrt\ell$ in §3.1 | §2.5, §3.1 | | CLASH inside the report (two values); also $D_L$, $D_1$ (sets), $D_i$ (rescaling), $D_m$ |
| $a$ | $e^{-\sqrt\ell}$ detuning threshold | §2.2, §3.1 | sigma units | global $a=Jt$; clash |
| $R$ | $\lceil100p\rceil$ shell radius | §3.1 | lattice | global $R=d-1$; clash |
| $W$ | $p\ell$ amplitude band | §3.1 | | global $W=M/\sigma$; clash |
| $\eta$ | $e^{-10W}$ imaginary part of energy | §3.1 | sigma units | consistent with global meaning but value tiny |
| $\epsilon$ | $e^{-\sqrt\ell/2}$ | §3.1 | | new |
| $L$ | square radius ($100(d+R+1)$ or $100(d+1)$); also difference matrix $L$ in §4.6-4.7 | §3.1, §4.6, §6.2 | lattice | internal clash |
| $K$ | energy cutoff, $4h+\sqrt{2\theta d}$ etc. | §1.2, §2.7 | sigma units | new |
| $t$ | $\eta+16h^2/a$ Schur shift bound | §3.2 | | global $t$ = time; clash (also $t$ in tilt $\Lambda_h(t)$ §7.2 and $t=1/|r_i|$ §2.5) |
| $\theta$ | $-\log b-20\log\ell/(m+2)$ weight exponent | §2.7 | per lattice step | new |
| $B$ | $2\ell/h$ bound on $|r_i+1/r_{i-1}|$; also $B_0,B_1$ squares, $B_j$ hopping vector, $B_d$ target scale, $R_B$ | §2.4, §2.6, §3.2, §7.3 | | many uses |
| $Z$ | $K_0(h^2)=\int e^{-h^2\cosh 2y}dy=2\ell+\log2-\gamma+O(h^4(1+\ell))$ | §6.1, §6.8 | | new; global $F(z)$ (bridge range) differs from $F(z)$ = Schur matrix here |
| $F$ | segment Schur matrix $F(z)$ (§4); distribution function of bridge range in §7.4 | §4.1, §7.4 | | clash |
| $u_i,r_i,y_i$ | signed amplitudes $u_i=\pm e^{s_i}$, ratios $r_i=u_i/u_{i-1}=\pm e^{y_i}$ | §2.4, §4.2 | | $u_j(0)$ in §5.1 = eigenvector components: clash |
| $v_i,w_i$ | physical segment potentials; bare potentials $E+h\sum u_j/u_i$ | §2.3, §4.2, §6.4 | sigma units | $v,w$ also sites in the two-cut identity |
| $Y_i,s_i$ | iid soft-step increments, partial sums | §6.3 | | |
| $\mathcal G$ | good event on log-ratio subintervals | §6.3 | | clash with $G$ resolvent |
| $A$ | $e^{s_d}/\sum e^{2s_j}$ weight | §6.6 | | $A$ also adjacency globally, and $A(h)$ prefactor in G1 |
| $U_d$, $C_d$, $V_d$ | fixed-distance leading term, coefficient, excursion volume | §7.1 | | $V_d$ global = excursion volume $V_d(\tau)$; $U$ also diag matrix §4.6 |
| $\Lambda_h$, $T_{ij}$ | chain transfer eigenvalue and matrix | §7.2 | | |
| $s_{\rm path}(h)$ | candidate range scale of the chain | §7.2 | | |
| $B_d$ | $\sqrt{3\pi/8}(2MhZ)^d/(\ell d^2)$ | §7.3 | | |
| $\mu,\nu,\mathcal T$ | mark measures and good set | §7.3-7.4 | | |
| $l_d$ | $-\log Q_d(\infty)$ | §7.5 | | |
| $\tau$ | not used | | | global $\tau=\log(JT)/\ell$ not used here; REPORT10 uses $\log(JT)$ and scale $s\sqrt d$ |
| $\sigma,J,T,\gamma$ | $\sigma$ appears in sinc argument $\sigma T(E_k-E_j)$ (§7.4, mixed units!); $\gamma$ Euler's constant | §7.4, §6.8 | | $\sigma T\Delta E$ presumably with $E$ in sigma units; unit convention is mixed within §7.4 |

## 3. Definitions

- Soft step width: $Z=K_0(h^2)=\int_{\mathbb R}\exp[-h^2\cosh(2y)]dy$ (§6.1, line 157).
- Buffered strip: the set of sites at graph distance $1\le k\le2R$ from the axial segment $P$ with $|v_j|>a$, $a=e^{-\sqrt\ell}$ (§3.1).
- Shell, island: shell = sites at distance exactly $R$ from $P$, deleted one at a time; island = finite set at distances $<R$ (§3.2-3.3).
- Segment Schur matrix $F(z)$: Schur complement onto $P$ after eliminating the detuned sites; diagonal contains the physical potentials with slope one (§4.1).
- Detuning: $|v_j|>a$ (potential at least $a$ away from energy 0; for sea exclusion in §2.2 and §6.2 also away from the energy $E$).
- Good event $\mathcal G=\{|s_j-s_i|\le(j-i)(\ell-\log512)+\ell/8,\ 0\le i<j\le d\}$ (§6.3, lines 167-168).
- Sign sheet: a choice of signs of the amplitudes $u_i=\pm e^{s_i}$.
- Mark measure $\mu$: unnormalized half-plane mark measure assigning $|u_j(0)u_j(x)|^2$ to eigenpair $j$ and landing $x$, disorder averaged (§7.3, line 208); $\nu=\mu/\mu(1)$.
- Fixed-disorder rate envelopes $r_-\le r_+$: liminf/limsup of $-d^{-1}\log Q_d(\infty)$ at fixed $h$.
- Two-cut criterion: expansion of $G^\Omega_{xy}$ across inner cut $\partial B_0$ and outer cut $\partial B_1$ (§2.6).
- Weighted susceptibility: $\sup\sum_y e^{\theta|y_1-x_1|}\mathbb E|G_{xy}|^s$ over depleted graphs (§2.7, implicit).
- Candidate range scale $s_{\rm path}(h)=2\sqrt{(\log\Lambda_h(t))''|_{t=0}}$ (§7.2).
- $B_d$ (the conjectured plateau scale) (§7.3).

## 4. Literature cited

| reference as cited | what is used | read or from memory/notes |
|---|---|---|
| REPORT2 §3.1, §§3.3, 3.6, 4.1, (5)-(6), (7), (13)-(14), §5; REVIEW2 §§2-4, §3; REVIEW7 §1 | fractional-moment path bound; spectral averaging; static patch comparison; boundary norm (7); fixed-distance asymptotics and excursion volumes | internal reports, cited with links; reproduced here |
| REPORT7 §1, §§2.3-2.7, (1); REVIEW7 §§1-3 | Bessel expansion of $K_0$; chain transfer matrix and CLT; slow joint limit; marked-row test | internal reports |
| REPORT8 F3 | scalar-pivot envelope $2eM$ (weaker upper base $2eMh\ell$) | internal report (link at REPORT8.md line 203 per REVIEW10) |
| REPORT9 §2, §5, §6.2, §6.3, §7, §8, (11); REVIEW9 §§2, 5-7 | small-block congruence; reverse deletion algebra; lower construction; sea estimate; gluing implication; proportional-log correction | internal reports; REVIEW9 "became available during this work" (line 33) |
| Aizenman-Schenker-Friedrich-Hundertmark finite-volume fractional-moment criterion | type of the criterion proved directly in §2.6 | named only, no theorem number; "proved directly" |
| Standard facts: Gaussian exponential moments, Bessel function $K_0$, local limit via Fourier inversion, singular-value product inequality $s_{2j-1}(AB)\le s_j(A)s_j(B)$ | proved or sketched inline | not cited to a source |
| Stottmeister layer-cake / hockey-stick commutator bounds | not cited in REPORT10 | n/a |

## 5. Corrections and caveats

Referee corrections and repairs:
- REVIEW10 table row D (line 9) and §5 (lines 135-139): the one-page statement that "both inverse rates have the constant $-\log(4M)$ after subtracting $\ell-\log\ell$" must be read as the $h\downarrow0$ limit $\lim_{h\downarrow0}[r_\pm(h)-(\ell-\log\ell)]=-\log(4M)$; at each fixed $h$ the enclosure has strictly positive width $20\log\ell/(m+2)+10/p^2$. The "ratio at most" of the two bases is about rate envelopes with subexponential distance factors allowed. Line 16 wording: the soft-width proof keeps the full normalizer $Z$ under the subinterval restriction ($|Y|\le9\ell/8-\log512$), not the old cutoff $|Y|\le\ell+\log4$. Line 11 already says the result is one-sided. Otherwise all claims in the verdict table are "Correct as written".
- No numerical error was found by the referee. Minor: report line 91 has a typesetting error (`qquad` without backslash) in (3). The report names $D$ for two different quantities ($\log(2B)=\ell+\log(4\ell)$ in §2.5, $\ell-4\sqrt\ell$ in §3.1) and also uses $L$, $s$, $t$, $B$, $C$ for several objects.
- The referee notes that the description of the old lower bound's factor-of-four loss is accurate; the REPORT9 lower base $\sim Mh\ell$ and upper base $\sim2eMh\ell$ are improved here to the common $4Mh\ell$ on a narrower disorder range (REVIEW10 line 141).

Caveats stated by the report itself:
- (1) is a bracket on two limits with error that vanishes only in a second, disorder limit ($h\downarrow0$); proved only for $0<h\le\exp[-\exp(10000)]$ (explicitly "proved onset"; thresholds $1122^8$, $15429^8$ are for the error formula only). Existence of the rate at fixed $h$ is open (G3).
- (8)/(10) is one-sided (liminf lower bound) on the window $d\le h^{-1/1000}$ (polynomial in $1/h$); no matching upper bound; two-sided wide-window equivalent (G1 with $d\to\infty$ and requested wider windows, including the additive correction $c_0$) is open; G2 on those windows is open.
- G1 as literally uniform down to $d=2$ is false for any choice of $A(h),\lambda(h)$ (b-fixed-distance-obstruction).
- (11) only gives $c_0\ge(\log2-\gamma)/2$; the isolated path has $c_0=(\log2-\gamma)/2$ for its zero-marked-energy rate (isolated chain only); neither that value nor the bridge diffusivity is identified for the lattice.
- (12), (13), (14) are sufficient missing estimates, NOT verified; the report notes the box estimate pays a polynomial in $\ell$ per crossing and the strip floors do not bound $Q_iQ_j$ from above.
- Exact algebra checks are only on small patches (6x3, 7x5) and verify identities, not inequalities; all non-algebraic estimates are analytic.
- Conjecture odds (65%, 70%, 45%) are subjective.
- The proofs rely on the explicit large range $\log\ell\ge10000$ for numerical slack; not a statement about the benchmark cell $\sigma=2.309J$ ($h\approx0.433$).

Inconsistencies between report and review (none substantive): REVIEW10 refers to "line 9", "line 16", "line 11" of the report in row D; they match REPORT10's one-page text. The review speaks of the formula "(60)", "(167)", "(175)" which are the file's line numbers of equations, not equation tags. The review's coefficient bound "$7200\ell^{6+1/4}$" does not appear in the report (report writes $\le\ell^{15}$); consistent.

## 6. One paragraph

REPORT10 pins down, at each small enough fixed disorder $h\le\exp[-e^{10000}]$, the exponential decay rate in distance of the infinite-time population in a half-plane for the 2D Gaussian Anderson model. Upper and lower rates share the leading term $-\log(4Mh\ell)$ and differ by an explicit gap that vanishes only as $h\to0$, so existence of the rate at fixed disorder is still open. It also gives a one-sided lower bound with the exact polynomial prefactor on windows polynomial in $1/h$, derives a necessary condition $c_0\ge(\log2-\gamma)/2$ on the lattice step-width correction, shows no uniform $d^{-2}\lambda^d$ law can hold down to $d=2$, and lists sufficient but unproved estimates for the full equivalent, the time profile and rate existence.
