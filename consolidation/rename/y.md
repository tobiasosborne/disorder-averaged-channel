# Rename table for prefix y (REPORT19, referee REVIEW19)

REPORT19 works in `sigma`-units: the operator is `\widetilde H=\operatorname{diag}(v)-hA`, energies and widths are divided by
`sigma`, and the time variable of the Abel transform is `u=\sigma t` (REPORT19 sections 2, 4). The notation follows the nodes
`a-slab`, `a-abel-rate`, `a-width`, `a-bracket` of REPORT12 (rename table `consolidation/rename/a.md`) wherever REPORT19
continues them. Letters used locally and not reserved (`a`, `B`, `D`, `K`, `L`, `N`, `S`, `W`, `c`, `e`, `f`, `g`, `j`, `k`, `n`, `p`,
`s`, `z`, `\gamma`, `\delta`, `\epsilon`, `\zeta`, `\eta`, `\theta`, `\nu`) keep the report's meaning inside each node; each node
defines them in its statement. `E` without blackboard is an energy; `\E` is the expectation. `E(h)` (the tolerance threshold of
REPORT19 (1)) is kept; it is a function of `h` and is defined in the statement of `y-comparison`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `x=\log\ell` (sections 3, 4, 1) | `\varsigma=\log\ell` | logarithm of `\ell`, `\varsigma\ge10000` | `x` is a site in the dictionary; matches `a-bracket`, where the report's `x` is also written `\varsigma` |
| `A_d(\eta)` | `Q^{\mathrm A}_d(\eta)` | `2\eta\int_0^\infty\ee^{-2\eta u}Q_d(u/\sigma)\,\dd u`, Abel mass of the half-plane | dictionary notation (`A` is the adjacency matrix); the report's own section 2 says it is a short form for this |
| `P_d^*` | `Q_d(\infty)` | half-plane plateau | the report's section 2 says it is a short form for `Q_d(\infty)`; `P_R` is the escape probability |
| `P_d^{*,L}` | `Q^L_d(\infty)` | plateau of the half-plane in the open square of radius `L` | same; the superscript `L` is that of `a-width` |
| `A^L_d(\eta)` | `Q^{\mathrm A,L}_d(\eta)` | Abel mass in the open square of radius `L` | notation of `a-width` (1) |
| `O_d(S)` | `\bar Q_d(S/\sigma)` | ordinary average of `Q_d` over the physical times `[0,S/\sigma]` (`S=\sigma T`) | the report's `O_d(S)` is a local abbreviation (REVIEW19 line 3); written out |
| `r_{\rm A}(h,\eta)`, `r_{\rm A,0}`, `r_{A,0}` | `r^{\mathrm A}(h,\eta)`, `r^{\mathrm A}_0(h)` | fixed-width Abel rate and its infimum over `\eta` | notation of `a-abel-rate`, `a-width`; the dictionary reserves `r_\pm` for the plateau envelopes |
| `H_*=4C(2m+3)^2\ee^{\theta(m+1)}` | `\Upsilon_\ast` | bound of the weighted susceptibility | `H` is the Hamiltonian; matches `a-bracket` |
| `t_*=\zeta+16h^2/a` | `\beta_\ast` | bound of the Schur shift | `t` is time, `t_i` the pivot exponent; matches `a-bracket` |
| `a=\ell^{-2}` (section 4, strip detuning) | `\alpha_0=\ell^{-2}` | the strip excludes `\abs{v_i}\le\alpha_0` | `a` is the slab decay rate `\log(1+\eta/(8h))` in `a-slab`; `\alpha_0` follows `a-bracket`, where it is `\ee^{-\sqrt\ell}` (a different value; defined in the statement of `y-abel-lower`) |
| `k_0=\lceil100p\rceil` | `R_0=\lceil100p\rceil` | strip half-width | `a-bracket` writes `R_0`; the dictionary's `\varkappa` is local to other nodes |
| `v_*=\ell^{-2}` | `\varphi_\ast=\ell^{-2}` | row-sum error of the endpoint minor | `v` is the disorder `v_x` |
| `v` (section 5, spectral height `v>0` in `G(\ii v)`, `A_d(v/2)`, `q_v`, `K_v`, `c_v`) | `\upsilon` | height of the Abel resolvent; the Abel width is `\upsilon/2` | `v` is the disorder `v_x` |
| `q_v`, `K_v`, `c_v` | `q_\upsilon`, `K_\upsilon`, `c_\upsilon` | constants of the floor | `v\to\upsilon` |
| `K_0` ("the same formula at `v=0`") | `K_0=K_\upsilon\vert_{\upsilon=0}` | `K_0=(q_0+\sqrt{q_0^2+4})/2`, `q_0=h^{-1}\sqrt{1+4h^2}` | the report writes `K_0` for it in section 5 step 1; kept |
| `c_1` (section 7 step 3, "take `v=1` in (11) and set `f=c_1/128`") | `\hat c`, value of `c_\upsilon` at `\upsilon=1` | constant of the plateau floor | avoids a subscript that reads as the pivot index; the value is `c_\upsilon` at `\upsilon=1` |
| `K_1` (section 7 step 3) | `K_\upsilon\vert_{\upsilon=1}` | `K_\upsilon` at `\upsilon=1` | same |
| `S_0=4\cdot3^{51}/(1-\ee^{-\theta_0})` | `S_0` | the susceptibility constant of `h-spatial` (written `S` there and in `a-width`) | kept: in `y-certified` `S=\sigma T` is a horizon, so the report uses `S_0` |
| `\mathcal U`, `\Gamma_h`, `\alpha`, `c`, `\theta_0`, `s_0=6/7` | same | constants of `h-spatial`, `h-certificate` | kept; `\alpha` here is the edge weight `\alpha(h)` of `h-certificate` (4) |
| `p(z)/q(z)` (section 7, reduced rational Green entry, `q` monic denominator) | `\mathsf p(z)/\mathsf q(z)` | numerator and denominator of the entry of `(z-\widetilde H)^{-1}` | `p` is a parameter (`p=\sqrt\ell`) elsewhere in the report, and `q` is the pivot coordinate `S_n` of the dictionary |
| `t` as the real variable of the quadrature (section 7) | `\omega` | real variable | `t` is time |
| `t_j` (real roots of `\Re q(t+\ii\eta)`) | `\omega_j` | quadrature nodes | `t_i` is the pivot exponent of the dictionary |
| `S(t)=\sum_k[(t-e_k)^2+\eta^2]^{-1}` | `S(\omega)` | weight | `t\to\omega` |
| `L_0(t)=\Re q(t+\ii\eta)` | `\Lambda_0(\omega)=\Re\mathsf q(\omega+\ii\eta)` | real polynomial of the quadrature | `L` is the radius of the square |
| `F_0(t)` | `F_0(\omega)` | rational function closed in the upper half-plane | `t\to\omega`; the dictionary's `F` is the bridge-range law and `F_0` has a subscript |
| `q(t_j+\ii\eta)=\ii v_j'` | `\mathsf q(\omega_j+\ii\eta)=\ii s_j` | purely imaginary value at a node | `v` is the disorder |
| `P_v(t)=v/[\pi(t^2+v^2)]` | `\mathcal K_c(\omega)=c/[\pi(\omega^2+c^2)]`, `c>0` | Poisson kernel | `P` is the escape probability, `v` the disorder; the parameter is written `c` (it is `\eta` or `w` where used) |
| `c'` (real centre in the log identity) | `z_0` | real centre | `c` is the Poisson parameter and the constant of `h-spatial` |
| `b_j` (residues of `\mathsf p/\mathsf q` at `e_j`) | `b_j` | the marks of the dictionary | kept: the residue of the Green entry at `e_j` is `u_j(o)u_j(x)=b_j` |
| `B_j(\eta)`, `D_j(\eta)` | `B_j(\eta)`, `D_j(\eta)` | log statistic and quadrature ratio of display (15) | kept; local to `y-quadrature` |
| `\nu_L` | `\nu_L` | marked probability measure on (disorder, landing, pole) | kept; `\nu` is `\dd E/(\pi\eta)` in the `a`-nodes, not used in `y-quadrature` |
| `u=\sigma t`, `S=\sigma T` | same | dimensionless time and horizon | kept (as in the `a`-nodes) |
| `D_d=4((2d-1)^{2/3}+1)^3` | `D_d` | all-time factor | kept; the interface constant `D` of `a-slab` is not used here |
| `E(h)=20x/(m+2)+12x/\ell` | `E(h)=20\varsigma/(m+2)+12\varsigma/\ell` | tolerance threshold | kept (`x\to\varsigma`) |
| `(*)` | the display "comparison at tolerance `\varepsilon`" of `y-comparison` | the comparison `Q_d(\infty)\le\ee^{\varepsilon d}Q^{\mathrm A}_d(\eta)` for `d\ge d_0` | the report states (*) for all `\varepsilon` at once and uses it for single `\varepsilon`; the node defines the single-tolerance property once and says "for every `\varepsilon>0`" for (*) |
| `a_\pm(c')` | `a_\pm(c)` | spatial lower and upper limits of `-d^{-1}\log\bar Q_d(cd/\sigma)` | the prime of the report is dropped; `c` is a time-per-step parameter (in `y-quadrature` and `y-certified` `c` also names constants of `h-spatial`, defined where used) |
| `s'=3/4`, `U`, `K`, `\delta`, `D`, `n`, `p_0`, `G_0`, `I^L_d(\eta)` (section 6) | same | constants and the isolated mass of `y-isolation` | kept; each is defined in the statement |
| `\mathrm{sinc}` | `\sinc` | `\sin z/z` | macro |
| `\mathbb E`, `\Pr` | `\E`, `\Prob` | | macros |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (2) (constants `s,C,\theta,H_*`), (4), (3) (section 3) | `y-upper` | (1), (2), (3) |
| (5), (6), (7), (8) (section 4) | `y-abel-lower` | (1), (2), (3), (4) |
| summary item 1, (1), (9), (10); (*) | `y-comparison` | (1) [definition of the comparison at tolerance `\varepsilon`], (2) [=(1)], (3) [=(9)], (4) [=(10)] |
| (11), (12) (section 5 statement), steps 1 to 4 | `y-certified` | (1) and (2) [=(11), first and second part], (3) [=(12)] |
| section 5 step 5, step 6 | `y-order` | (1) [=display of step 6], (2) [=display on lines 190-192] |
| (13), (14) (section 6) | `y-isolation` | (1) [=(13)], (2) [=(14)] |
| (15), (16), (17), (18) (section 7) | `y-quadrature` | (1) [=(15)], (2) [=(16)], (3) [=(18)], (4) [=(17), hypothesis only] |
| summary item 5, sections 10, 11, (*), (17) | `y-conjecture` | none numbered |
| section 8 (positive-width limit) | none | the report says it rederives part of REPORT12 and the referee identifies it with `a-slab`, `a-abel-rate`; the nodes cite `a-abel-rate` and `a-width` instead |
| section 9 items 1, 2, 4 (checks) | remarks `Check.` of `y-quadrature`, `y-upper`, `y-abel-lower`, `y-comparison` | |
| section 9 item 3 (two-pole check) | remark `Check.` of `y-isolation` | |

## Readings of the transcriber

See the remarks `Reading.` in the node files. They are: `y-comparison` (the definition of the single-tolerance comparison; the quantifier of "for any prescribed tolerance"); `y-certified` (the range `0<h\le20/237` for `h\le1/11.85`; the three-way equivalence is stated for the range of confinement only; `\log^+` convention); `y-order` (what "spatial envelopes first" means); `y-quadrature` (the hypothesis (4) is a hypothesis, not a fact; the measure `\nu_L`).
