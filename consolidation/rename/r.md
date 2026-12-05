# Rename table for prefix r (REPORT22, referee REVIEW22)

REPORT22 works in `sigma`-units (`\widetilde H=\operatorname{diag}(v)-hA`, energies and widths divided by `sigma`, `u=\sigma t` the
dimensionless time of the Abel average), as REPORT19 (prefix `y`). Its notation continues that of `y-upper`, `y-abel-lower`,
`y-comparison`, `y-certified`, `y-quadrature` (rename table `consolidation/rename/y.md`) and of the third-campaign notions of
`dictionary-body.tex` (Abel average `Q^{\mathrm A}_d(\eta)`, Abel rates `r^{\mathrm A}(h,\eta)`, `r^{\mathrm A}_0(h)`, the comparison at
tolerance `\varepsilon`, `r_\pm`, `b_\ast=4Mh\ell`). REPORT22's own table of departures (its section 2) is decided below. The letters
`a`, `k`, `m`, `p`, `q`, `s`, `u`, `K`, `N`, `W`, `g`, `j`, `n`, `z`, `\delta`, `\zeta`, `\theta` that are not reserved keep the report's
meaning inside each node; each node defines them in its statement.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `x=\log\ell` | `\varsigma=\log\ell` | logarithm of `\ell` | `x` is a site in the dictionary; the same letter as in `y-upper`, `y-abel-lower`, `y-comparison` (rename table `y.md`) |
| `P_d` (section 2, "in this report only") | `Q_d(\infty)` | half-plane plateau | the dictionary's notation; `P` is the escape probability `P_R`; REVIEW22 line 3 writes `P_d=Q_d(\infty)` |
| `A_d`, `A_d(\eta)`, `A_d(\zeta/2)` | `Q^{\mathrm A}_d(\eta)`, `Q^{\mathrm A}_d(\zeta/2)` | Abel mass of the half-plane at width `\eta` | the dictionary's notation (`A` is the adjacency matrix); REVIEW22 line 3 |
| `P_d^L`, `A_d^L(\eta)` (REVIEW22 section 5 step 3) | `Q^L_d(\infty)`, `Q^{\mathrm A,L}_d(\eta)` | plateau and Abel mass in the open square of radius `L` | notation of `a-width` (1) and `y-quadrature` |
| `r_{\rm A}`, `r^{\rm A}_0`, `r_A` | `r^{\mathrm A}(h,\eta)`, `r^{\mathrm A}_0(h)` | fixed-width Abel rate and its infimum | dictionary |
| `t=1-\ell^{-1}` (sections 3, 4, 5; "exponent `t`") | `\tilde s=1-\ell^{-1}` | the second moment exponent | `t` is time (reserved); `s=1-\ell^{-2}` is kept. The report's `C_t`, `h^t`, `\mathbb E|G|^t` become `C_{\tilde s}`, `h^{\tilde s}`, `\mathbb E|G|^{\tilde s}`. In the section 5 step 4 the report writes the same exponent as `t=1-1/\ell`; it is `\tilde s` there too |
| `F`, `F^+` (section 3: event of the diagonals and its enlargement) | `\mathcal F`, `\mathcal F^+` | measurable sets of diagonal vectors | `F` is reserved (bridge-range law) |
| `F` in `\mathcal I_d(\lambda,F)` (section 7) | `\mathcal F` | the observable of the entropy minimisation | `F` is reserved |
| `U_d`, `V_{d,\eta}` (section 7) | `\mathcal U_d`, `\mathcal V_{d,\eta}` | `-d^{-1}\log p_\omega`, `-d^{-1}\log(a_\omega/p_\omega)` | `U_d`, `V_d` are reserved; REVIEW22 line 3 writes `\mathcal U_d,\mathcal V_{d,\eta}` for the same reason. The constant `\mathcal U` of `h-spatial` is not used in `r-variational` |
| `p_\omega`, `a_\omega(\eta)` (section 7: realised box masses) | `\mathfrak p_\omega`, `\mathfrak a_\omega(\eta)` | plateau mass and Abel mass of one disorder realisation in the box of radius `d^2` | `p_t` and `p` (the exponent `p=\sqrt\ell`), and `a` (the local rate of `r-gap`) would clash |
| `H(\pi\mid\lambda)` (relative entropy) | `\mathcal H(\pi\mid\lambda)` | `\int\log(d\pi/d\lambda)\,d\pi` | `H` is the Hamiltonian |
| `H_*=4C(2m+3)^2\mathrm e^{\theta(m+1)}` | `\Upsilon_\ast` | bound of the weighted susceptibility | `H` is the Hamiltonian; as `y-upper` |
| `E_{22}(h)` | `E_{22}(h)` | `20\varsigma/(m+2)+12\varsigma/\ell` | kept (it is the report's name; `E(h)` of `y-comparison` is the same expression at the older `m`) |
| `a=v_*=\ell^{-2}` (section 5 step 1) | `\alpha_0=\varphi_\ast=\ell^{-2}` | strip detuning and row-sum error of the endpoint minor | `a` is the Abel decay rate `\log(1+\eta/(8h))` in `a-slab`, and a rate in `r-gap`; the names are those of `y-abel-lower` (rename table `y.md`) |
| `k_0=\lceil100p\rceil` | `R_0=\lceil100p\rceil` | strip half-width | as `y-abel-lower` |
| `t_*=\zeta+16h^2/a` | `\beta_\ast=\zeta+16h^2/\alpha_0` | bound of the Schur shift | `t` is time; as `y-abel-lower` |
| `g_*=32\mathrm e^{-6W+\ell}` | `g_\ast` | `32\zeta\mathrm e^{4W}/h` (the two expressions are equal since `\zeta=\mathrm e^{-10W}` and `h=\mathrm e^{-\ell}`) | `y-abel-lower` writes it `g`; here `g` is the gap `r^{\mathrm A}_0-r_+` of `r-gap`, so the star of the report is kept |
| `W=\ell p`, `p=\sqrt\ell`, `\Delta=\ell-8x`, `\zeta=\mathrm e^{-10W}`, `l_0,l_1,b_1,c_-` | same, with `x\to\varsigma` | constants of the Abel floor | kept; `c_-` is the constant of `y-abel-lower` (1) with the report's lower threshold `\ell\ge128` |
| `W_0`, `W` (section 7 step 2: `W_0=4+2(4h+2)C_hh^{s_0/2}S_0\sqrt{2\Gamma_hc}(2+\sqrt{32/\theta_0})`) | `W_0` | static error constant of `y-quadrature` (b) | kept; the symbol `W=\ell p` of the floor is used only in `r-floor`, `r-enclosure` |
| `b`, `f`, `w`, `\beta` (section 7 step 2: `f=\min(c_1/128,c_{2\eta})`, `b=2+2\max(\log K_1,\log K_{2\eta})`, `w=W_0+32h/\eta`, `\beta=\min(\theta_0/4,\log(1+\eta/(8h)))`) | `f`, `b_0`, `w`, `\beta` | transfer constants | `b` is renamed `b_0` because `b` is the level of the marked-probability test in `r-gap` and `b_*` the base |
| `c_1`, `K_1`, `c_{2\eta}`, `K_{2\eta}` | `\hat c`, `K_\upsilon\vert_{\upsilon=1}`, `c_\upsilon\vert_{\upsilon=2\eta}`, `K_\upsilon\vert_{\upsilon=2\eta}` | constants of the floors of `y-certified` (a) | as `y.md` (`c_1\to\hat c`); `v` of the report is `\upsilon` |
| `v` (section 5 step 4: `q_v,K_v,c_v`, `v=\zeta`) | `\upsilon` (`q_\upsilon,K_\upsilon,c_\upsilon`, `\upsilon=\zeta`) | height of the Abel resolvent | `v` is the disorder `v_x`; as `y.md` |
| `u'` (section 7 step 4: dimensionless time of a pair term) | `u` | dimensionless time `u=\sigma t` of the Abel average | the report adds a prime because `u=K^4` is used in section 3; in `r-gap` the letter `u` is only the time |
| `u=K^4` (section 3) | `u=K^4` | the isolation scale of `r-switch` | kept (local to `r-switch`; there is no time in that node) |
| `e_i` (section 7: eigenvalues) | `e_i` | distinct eigenvalues of the box operator | kept; `e_i` is also the normalised error of the shear in `r-upper` (section 4 step 3): there it is written `e_i` as in the report, and the two nodes do not meet |
| `B_i`, `B_j` (section 7, spectral vectors `\mathbf 1_{y_1\ge d}\mathsf P_{\{e_j\}}\delta_o`) | `B_j` | projected spectral vectors | kept; `B_j(\eta)` of `y-quadrature` is a different object (the log statistic) and is not used in `r-gap` |
| `(a,k,d_*)` in (11) | `(a,k,d_\ast)` | exponents and threshold of the paired-residue hypothesis | kept; local to `r-gap`; `a` is not the slab rate there |
| `s`, `m`, `k_1`, `C`, `\theta`, `C_+`, `D`, `g(n)`, `L_n`, `p_n`, `n`, `N`, `z`, `K`, `u` | same | local constants | kept; each is defined in its statement. `g(n)` of `r-joining` (a) is the report's, and the gap `g=r^{\mathrm A}_0-r_+` appears only in `r-gap` |
| (unnamed in the report) the threshold of §7 step 2 | `d_1` | `\lceil\max\{1,2b_0/\beta,\sqrt{2\log^+(2w/f)/\beta}\}\rceil` | the report writes the integer without a name; named by the transcriber in `r-variational` (c) |
| `\mathbf 1` | `\one` | all-ones vector | macro |
| `\mathbb E`, `\mathrm{sinc}` | `\E`, `\sinc` | | macros |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3, (2), steps 1 to 5 (REVIEW22 section 1, statement 1) | `r-switch` | (1) [=(2)] |
| section 4, (3), (4), (5), steps 1 to 8 | `r-upper` | (1) [=(3), the plateau bound], (2) [=(4), the events], (3) [=(5)], (4) [the display of step 4], (5) [=(5) of step 6, the good integral] |
| section 5 step 1 (display (6)) and step 2, the floor | `r-floor` | (1) [constants, `c_-`], (2) [=(6)] |
| summary item 1, (1), (7); section 5 steps 3, 4 | `r-enclosure` | (1) [the ratio], (2) [=(7)], (3) [=(1), the enclosure] |
| summary item 2, section 6 steps 1 to 3 | `r-seam` | (1) [the joined bound], (2) [the inverse bound] |
| summary item 3, section 6 steps 4, 5 | `r-joining` | (1) [the sequence], (2) [the annealed joining estimate] |
| section 6 step 6 | remark `Observation.` of `r-joining` | none |
| summary item 4, section 7 (8), (9), (10), steps 1 to 3 | `r-variational` | (1) [=(8)], (2) [step 2 constants, W_0], (3) [=(9)], (4) [=(10)] |
| section 7 (11), steps 4, 5, the marked-probability implications | `r-gap` | (1) [=(11)] |
| section 8 items 1 to 3 (checks) | remarks `Check.` of `r-switch`, `r-gap`, `r-upper` | |
| section 9 | remarks `Scope.` of `r-switch`, `r-seam` | |
| section 10 items 1, 2 | `r-conjecture` | none numbered |

## Readings of the transcriber

See the remarks `Reading.` in the node files. They are: `r-switch` (the form `f(q)=\sum_\alpha b_\alpha/(q-q_\alpha)` of the entry, the sign of
`b_\alpha`; the graph is a finite induced subgraph of `\mathbb Z^2` as in the referee's statement 1); `r-upper` (the earlier nodes
`b-upper`, `y-upper`, `b-inputs` are used through their proofs at the present parameters, not through their statements; the boundary
landing); `r-floor` (the nodes `b-shell`, `b-walk`, `y-abel-lower` are used through their proofs with the inequalities checked
at `\ell\ge128`); `r-enclosure` (the ranges; the width `\eta=\zeta/2` is the same at all three); `r-seam` (the plateau of the finite matrix; the statement asserts only the accepted lower bound `(n+1)^{-12}`, the referee's `7^4(n+1)^{-12}` is in the proof);
`r-joining` (the small pairs `i+j\le3`; `b-criteria` (c) used as a sequence argument; the observation of eliminations); `r-variational`
(the identification of `\nu_d`; the box and its conventions); `r-gap` (the pair groups and the number of groups).
