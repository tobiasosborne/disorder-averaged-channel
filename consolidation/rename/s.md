# Rename table for prefix `s` (REPORT2 / REVIEW2)

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `0` (as a lattice site: kets, `u_j(0)`, `G_{x0}`, `H^{(0)}`, `delta_0`, `\mu_{x0}`, `\Pi_0`) | `o` | launch site | dictionary names it `o` |
| index `0` in `v_0, a_0, w_0, b_0, u_0` and in the axial path `0,1,...,d` | kept | the label of the site `o` inside a finite graph or path | numeral label, not a symbol clash; each node that uses it says "index 0 denotes the site `o`" |
| `\tau(u)`, `\tau_b(k)` | `\treepoly(u)`, `\mathcal N_b(k)` | spanning-tree polynomial; weighted number of trees into `b` | `\tau` is reserved (`\tau=\log(JT)/\ell`); the tree polynomial is `\treepoly` in the dictionary; `\tau_b(k)` is renamed to avoid the reserved letter |
| `T` (undirected spanning tree, BHK paragraph) | `\mathfrak t` | a tree | `T` is reserved (window); the dictionary writes `\mathfrak t` for trees |
| `F_U(x)`, `F_U(A)`, `F_{B_L}(A)`, `F_{B_3}((2,0))` | `\Omega_U(x)`, `\Omega_U(\mathcal O)`, ... | diagonal-ensemble weight `\E\sum_j\abs{u_j(o)u_j(x)}^2` on the induced graph `U` | `F` is reserved (bridge-range law) |
| `A` (observable site set or site projection: `B_R^c`, `p_t(A)`, `\Pi(A)`, `W_S(A)`, `f_A`) | `\mathcal O` | set of sites (or the projection onto it) on which the observable is read | `A` is reserved (adjacency matrix). The adjacency `A` in `z(A-D)` (s-cofactor) is the real adjacency and keeps its letter |
| `\Pi_x` | `\Pi_{xo}` | plateau weight | dictionary index convention |
| `\Pi_{(d,0)}`, `\Pi_{e_1}`, `\Pi_0` | `\Pi_{(d,0)\,o}`, `\Pi_{e_1 o}`, `\Pi_{oo}` | plateau weights | dictionary index convention |
| `Q` (contraction constant `4h^s/[.96(12h)^s]`) | `\Lambda_{\mathrm c}` | contraction constant of the energy-resolved certificate | `Q` is reserved as `Q_d` |
| `Q_s(x)` (energy-restricted functional, section 4 step 1) | `Y_s(x)` | `\sum_{E_j\in I}\abs{u_j(o)}^{2-s}\abs{u_j(x)}^s` | `Q` is reserved as `Q_d` |
| `w` (scalar `1/(4\abs{B_l})`, section 4 step 2) | `\omega` | lower bound on `\E\sum m_E^2` | the report uses `w` also for the vector `w=(H^{(0)}-z)^{-1}h\mathbf 1_{j\sim0}`; the scalar is renamed, the vector keeps `w` |
| `M` (SAW transfer matrix `M`, `M_j(\theta)`) | `\mathsf N`, `\mathsf N_j(\theta)` | transfer matrix of the walk counts | `M` is reserved (`1/\sqrt{2\pi}`) |
| `M` (cofactor matrix, BHK paragraph) | `\Xi` | `-K+\diag(\sum_jC_{ij})` | `M` is reserved |
| `M` (cutoff in section 5.1 step 6, `B=M/h`) | `\Upsilon` | cutoff on the size of `\max\abs{q_i}` | `M` is reserved |
| `p_U(E)=\det(E-H_U)` | `\chi_U(E)` | characteristic polynomial | `p` is the population letter |
| `P_b` (normalised Poisson kernel) | `\operatorname{Pois}_b` | Poisson kernel with width `b` | `P` is the escape letter; `P_{\{E\}}` is written `\Sp_{\{E\}}` |
| `P_{\{E\}}` | `\Sp_{\{E\}}` | eigenprojection | dictionary macro |
| `S_i=\sum_{m\le i}y_m`, `S_d`, `v=S_d` (log-ratio partial sums, section 2 step 3 and section 5.1 steps 5-7) | `\varsigma_i`, `\varsigma_d`, `\nu=\varsigma_d` | partial sums of the log-ratios `y_m` | `S_i` is the dictionary's height `S_i=i-\sum_{j\le i}t_j`; `v` is the dictionary's potential letter |
| `h^v` as the size of the middle detuning `abs(u)` (section 5 step 6) | `h^\nu` | exponent, `0<\nu<1` | `v` is the potential letter; the same renaming as `v=S_d` in section 5.1 |
| `A_i=i-\sum_{j=1}^it_j` (section 5.1 step 4) | `S_i` | height of the pivot path | the dictionary names it `S_i`; `A` is reserved. `B_{ki}` agrees with the dictionary's `B_{ki}=q+S_i-S_k-S_{k-1}` (not used in the node; the report's explicit formula is kept) |
| `f_d(0)` (density of a sum of `d` uniform `[-1,1]` variables) | `f^{\mathrm{step}}_d(0)` | the density | the dictionary writes `f^{\mathrm{step}}_d` (`f_d` is the plateau fraction) |
| `C_d` of (13) | `C_d` | strong-disorder coefficient | the report's `C_d` equals `k_dV_d(\infty)` of the dictionary, with `k_d` written out; the symbol is kept and the explicit formula is given in the node |
| `\Pr` | `\Prob` | probability | macro |
| `Y`, `l`, `\ell` etc. | as in report | | `\ell=\log(1/h)` and residence times `l_i` agree with the dictionary |
| generic constants `C_d`, `c_d`, `c'_d` in section 5.1 step 8 (`e^{C_d\sqrt\ell}`, `M=C_d\sqrt{\log\ell}`) | `\bar C_d`, `c_d`, `c'_d` | unspecified `d`-dependent constants | `C_d` is the coefficient (13) |
| `W_S(A)` | `W_S(\mathcal O)` | signed weight of the site set `S` | `W` is not reserved; kept |
| `a`, `b`, `c`, `f` in section 8.1 (trimer transfers) | `f_{\mathrm{bond}}`, `b_{\mathrm{tr}}`, `c_{\mathrm{tr}}` | bond, endpoint-to-middle and endpoint-to-endpoint transfer | `f`, `b`, `c` clash with `f_d`, `b_\ast`, `c_s` used elsewhere in the report; renamed only inside `s-numerics` |
| `b=3+(K_0+\sqrt{2/\pi})/h` | `b` | constant of the substitution bound | kept: it is different from `\base=b_\ast`, which is written with the star; it is local to `s-rate` and `s-relative-rate` parts |
| `G`, `z`, `s`, `K`, `L`, `D`, `X`, `\theta`, `a_s`, `c_s`, `\mu_{\mathrm{SAW}}` | as in report | | not reserved; each is defined in the statement that uses it |

Notes. Time: the report mixes `\sigma t` and `Jt`; nodes keep the report's expressions and state which is meant. In `s-cesaro` the variable `T` is dimensionless (`\sigma` times the time) in (15) and physical in the corollary of `s-cone`; the nodes say so.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 1 steps 1-4, display (1) | s-series | (1) |
| section 1 step 2, display (2) | s-series | (2) |
| section 2 step 2, display (3) | s-series | (3) |
| section 3 step 3, display (4) | s-remainder | (4) |
| section 3 step 4, display (5) | s-remainder | (5) |
| section 3 step 7, display (6) | s-remainder | (6) |
| section 3 steps 8-9 (no display; displayed bound for `X_\theta`) | s-threshold | (1) |
| section 4 step 1, display (7) | s-rate | (1) |
| section 4 step 3, display (8) | s-rate | (2) |
| section 4 step 4, display (9) | s-rate | (3) |
| section 4 step 5, unnumbered display | s-rate | (4) |
| section 5 step 2, display (10) | s-distance | (1) |
| section 5 step 3, display (11) | s-distance | (2) |
| section 5 step 5, display (12) | s-distance | (3) |
| section 5 step 6, unnumbered display | s-distance | (4) |
| section 5.1, displays (13), (14) | s-coefficient | (1), (2) |
| section 6 step 1, display (15) | s-cesaro | (1) |
| section 6 step 5, display (16) | s-cone | (1) |
| section 6 corollary (unnumbered) | s-cone | (2) |
| section 6, BHK paragraphs, unnumbered displays | s-cofactor | (1), (2), (3) |
| section 7 step 3, display (17) | s-energy | (1) |
| section 8.1 to 8.3 and one-page table | s-numerics | tables only |
| section 8.2 step 5 | s-numerics | no display |
