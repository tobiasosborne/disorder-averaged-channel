# Rename table for prefix a (REPORT12, referee REVIEW12)

REPORT12 works in `sigma`-units: the operator is `\widetilde H=\operatorname{diag}(v)-hA`, energies and widths are
divided by `\sigma`, and the time variable of the transforms is `u=\sigma t` (REPORT12 section 2). Letters used
locally and not reserved (for example `a`, `B`, `D`, `K`, `L`, `N`, `S`, `W`, `Z`, `c`, `e`, `j`, `k`, `n`, `q`, `s`,
`y`, `z`, `\gamma`, `\delta`, `\epsilon`, `\zeta`, `\eta`, `\theta`, `\nu`, `\phi`) keep the report's meaning inside each node;
a node defines them in its statement. `Z_n` (a mixed norm of a slab with `n` columns) is kept: the dictionary's soft step
width `Z_h=K_0(h^2)` carries the subscript `h`, and REPORT12 section 2 says the two are distinct. `\gamma_\eta(E)` is kept
(the dictionary's `\gamma` is a fixed Fermi energy, not used here). `E` without blackboard is an energy; `\E` is the expectation.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\mathcal T_n=G^{S_n}_{n,1}` | `\Theta_n` | boundary-to-boundary resolvent block of the slab `S_n` | the macro `\treepoly` is `\mathcal T` (spanning-tree polynomial) |
| `T_L`, `T_R` (blocks of the left and right slab) | `T_L`, `T_R` | same kind of block for the two sub-slabs | kept: subscripted, not the time `T` |
| `b_n(y)` | `\beta_n(y)` | `\max\{\lVert\phi_n(y,\cdot)\rVert_{L^\infty},\lVert\phi_n(y,\cdot)\rVert_{L^2(\nu)}\}` | the dictionary writes `b_j` for the mark of level `j`, and `\base` is `b_\ast` |
| `b_\ast` | `\base` | `4Mh\ell` | dictionary |
| `P_n^{\rm slab}` | `\varpi_n` | Abel mass of the slab on its last column, `\sum_y\lVert\phi_n(y,\cdot)\rVert_2^2` | `P_R` is the escape probability |
| `P` (orthogonal site projection in (5)) | `\mathcal P` | projection onto a set of sites | same |
| `Q_d^{\rm A}(\eta)` | `Q^{\mathrm A}_d(\eta)` | `2\eta\int_0^\infty\ee^{-2\eta u}Q_d(u/\sigma)\,\dd u` | dictionary notation |
| `u_0`, `v_0` (compact range of `\tau`, section 3 step 7) | `\tau_-`, `\tau_+` | `0<\tau_-\le\tau\le\tau_+` | `v` is the disorder `v_x`; matches `t-rate` |
| `B_0=20+2v_0+2/u_0` | `B_\tau=20+2\tau_++2/\tau_-` | constant of `t-rate` | `B` is the lead constant `1+(h/\eta)^2` in the same node |
| `u_j` (column vectors of the transfer recursion, section 3 step 4) | `u_j` | vectors in `\ell^2(\Z)`, `u_0=0`, `u_1=\delta_0` | kept (`u` is also the time variable `u=\sigma t`, not used in that step) |
| `V_j` (diagonal potential block of column `j`) | `V_j` | `\operatorname{diag}(v_{(j,y)})_y` | kept |
| `h^2g` (lead surface block `g`) | `g` | surface block of the detached lead | kept (`g` is not reserved) |
| `\|\cdot\|_2` (energy 2-norm) | `\lVert\cdot\rVert_2` in `L^2(\nu)` | norm of `L^2(\nu)`, `\dd\nu=\dd E/(\pi\eta)` | notation |
| `L_n^{\rm cmp}` | `L_n^{\mathrm{cmp}}` | comparison factor of section 3 step 5 | notation |
| `D` | `D` | interface constant (6) | kept (not reserved) |
| `\mathcal E_L`, `C_h`, `K_L`, `S`, `\Gamma_h`, `\alpha`, `\theta_0`, `c` (section 4 step 4) | same | constants of the lattice comparison | kept; they follow `h-spatial` and `h-certificate` |
| `r_{\rm A}(h,\eta)`, `r_{\rm A,0}(h)` | `r^{\mathrm A}(h,\eta)`, `r^{\mathrm A}_0(h)` | fixed-width Abel rate and its infimum over `\eta` | dictionary writes `r_\pm` for plateau envelopes; the Abel rate of `t-rate` is `r^{\mathrm A}_\pm(\eta)` |
| `x=\log\ell` (section 5) | `\varsigma=\log\ell` | logarithm of `\ell` | `x` is a site in the same section (`x_1` in step 2) |
| `v=\sqrt\ell` (section 5 step 4) | `w=\sqrt\ell` | square root of `\ell` | `v` is the disorder `v_x` |
| `t_\ast=\zeta+16h^2/\alpha_0` | `\beta_\ast=\zeta+16h^2/\alpha_0` | bound on the Schur shift | `t_i` is the pivot exponent, `t` is time; matches the `t` rename (`\beta`) |
| `H_\ast=4C(2m+3)^2\ee^{\theta(m+1)}` | `\Upsilon_\ast` | bound of the weighted susceptibility | `H` is the Hamiltonian |
| `\mathcal D=\ell+\log(4\ell)` | `\mathcal D` | log-interval half-length | kept |
| `R_0=\lceil100p\rceil` | `R_0` | strip half-width | kept (subscripted; `R` unsubscripted is reserved) |
| `p=\ell^{1/4}` (section 5 step 3) | `p=\ell^{1/4}` | height-band parameter | kept (not reserved; note it differs from `b-bracket`, where `p=\ell^{1/8}`) |
| `m`, `\delta`, `s`, `C`, `\alpha_0`, `N` (section 5 step 1) | same | parameters of the longer square | kept |
| `p_d` (section 7) | `\mathsf p_d` | the plateau tails `\exp[-\sum_{n\le d}s(n)]` | `p_t` is the population |
| the unnamed time population at distance `d` (section 7 step 2) | `q_d(u)` | zero for `u<d`, `\ee^{-2d}` on `[d,\ee^d)`, `\mathsf p_d` after | the report gives it no name; the name is the transcriber's |
| the unnamed Abel integral of the time population (section 7 step 2) | `\mathsf a_d(\eta)` | `2\eta\int_0^\infty\ee^{-2\eta u}q_d(u)\,\dd u` | `A` is the adjacency matrix; the name is the transcriber's |
| `N_0=0`, `N_j=2^{2^j}`, `s(n)` | same | block endpoints and slopes of the example | kept |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3 steps 1-3, (4), (5), (6), (7) | `a-slab` | (1) [=(4)], (2) [=(6)], (3) [=(5)], (4) [=(7)] |
| section 3 steps 4-8, (1), (8), (9), (9a) | `a-abel-rate` | (3) [=(1)], (1) [=(8)], (5) [=(9)], (4) [=(9a)] |
| section 6.3 (finite-distance bound on the Abel probabilities) | `a-abel-rate` | (2) |
| section 4, (10), (11), (12), (2) | `a-width` | (1) [=(10)], (2) [=(11)], (3) [=(12)], (4) [=(2)] |
| section 5, (3), (13), (14), (15) | `a-bracket` | (1) [=(3)], (2) [=(13)], (3) [=(14)], (4) [=(15)] |
| section 7 (abstract counterexample) | `a-obstruction` | none numbered |
| summary item 5 and section 8 | `a-conjecture` | none numbered |
