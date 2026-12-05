# Rename table for prefix rp (REPORT49, referee REVIEW49)

The nodes concern the diamond cut and radial PEPS contraction of the dilated wave of the particle on the square lattice, the Chebyshev propagation, a scalar error identity for environment trees and exact batching of shifted columns. Notation of the referee (REVIEW49 section 1): `B_R` is the square detector, `S_j` is a Manhattan shell, `z = J|t|` in time bounds and `\zeta = E + ib` in resolvents. The node `rp-tree` and `rp-residual` are abstract (laws and measurable maps); `rp-numerics` and `rp-open` use the report's letters for procedures (`C`, `F`, `C*`) and dimensions (`D`, `\chi`) as local names.

## Symbols

| report symbol | node symbol | node | meaning | why |
|---|---|---|---|---|
| `Q_out` | `\mathcal Q_{\mathrm{out}}` | `rp-diamond` | projection onto the exterior vacuum | `Q_d`, `Q^A_d` are reserved; as `\mathcal Q` in `tt-certificate` |
| `B` (unsigned incidence from shell `r` to `r+1`) | `\mathsf I_r` | `rp-diamond` | incidence map | `B_R` is the square; as in `tt-diamond` |
| `d(y)` (number of parents) | `\mathsf d(y)` | `rp-diamond` | parents of `y` in the inner shell | `d` is reserved |
| the dilation Hamiltonian | `\mathcal H` | `rp-diamond` | as in `tn-dilation` | `H` is the one-particle Hamiltonian |
| `C_r` (incidence hopping from shell `r+1` to `r`) | `\mathsf C_r` | `rp-contraction` | block of `H` with rows `S_r`, columns `S_{r+1}` | `C_d` is reserved |
| `G_{r+1}` | `G_{r+1}` | `rp-contraction` | resolvent of the whole decoupled exterior compressed to `S_{r+1}` | kept |
| `\zeta = E + ib` | `\zeta` | `rp-contraction`, `rp-columns` | complex energy | REVIEW49's notation; the report writes `z` (also `J|t|`) |
| `R_x`-free: `L`, `m` (not named in the source) | `L`, `m` | `rp-contraction` | half-side of the open square, active radius | supplied; local (see "Reading") |
| `\mathcal A` (not named in the source) | `\mathcal A` | `rp-contraction` | active region (diamond clipped by the square) | supplied; local |
| `\mathsf N`, `\mathsf V`, `\mathsf D_x` | same | `rp-contraction` | identity and vacancy contractions; double tensor | local names |
| `J_k(s)` (Laurent coefficient, Bessel function) | `\mathrm J_k(s)` | `rp-propagation` | Laurent coefficient of `\exp[(s/2)(u-u^{-1})]` | `J` is the hopping; as `\mathrm J_n` in `z-finite-time` |
| `T_k` (Chebyshev) | `\mathrm T_k` | `rp-propagation`, `rp-columns` | Chebyshev polynomial of degree `k` | `T` is the window or horizon; `T` without subscript stays the horizon in `rp-propagation` (units line) |
| `m` (degree of the series) | `m` | `rp-propagation` | Chebyshev degree of the propagation series | local (`m` is an active radius in `rp-contraction`) |
| `\Theta_m(t)` | `\Theta_m(t)` | `rp-propagation` | truncated Chebyshev/Bessel propagator | supplied name for the report's sum |
| `\mathcal T`-free tree | `\mathfrak T`, `\mathfrak V` | `rp-tree`, `rp-residual` | finite binary tree, vertex set | `\mathcal T` is the spanning-tree polynomial |
| `F_v` (merge) | `\mathsf m_v` | `rp-tree`, `rp-residual` | deterministic measurable merge | `F` is reserved |
| `h_v`, `\widehat h_v` (mixed test, fitted test) | `\mathsf t_v`, `\widehat{\mathsf t}_v` | `rp-tree`, `rp-residual` | mixed test, fitted test | `h = J/\sigma` is reserved |
| true leaf variables (unnamed) | `Z_\ell`, `Z_v` | `rp-tree`, `rp-residual` | true leaf variable, true descriptor | `\xi` is reserved; supplied name |
| `\mathsf t^{\mathrm{cur}}_v` (all-current-sibling test, unnamed) | `\mathsf t^{\mathrm{cur}}_v` | `rp-residual` | test with every sibling drawn from its numerical law | supplied name; see "Reading" |
| `\pi_v`, `\nu_v` | `\pi_v`, `\nu_v` | `rp-tree`, `rp-residual` | true or pushed-forward law; numerical rule | kept (`\Pi` reserved, `\pi_v` is a measure) |
| `\operatorname{osc}` | `\operatorname{osc}_v` | `rp-tree` | joint essential oscillation under `\pi_v + \nu_v` | referee's form |
| `K = H - z` | `\mathsf Z = H - \zeta` | `rp-columns` | shifted matrix | `K` is the Chebyshev degree here |
| `A, B, C` (regions) | `\mathfrak A, \mathfrak B, \mathfrak C` | `rp-columns` | the two child witnesses and the complement | `A` is the adjacency |
| `k` (retained sites) | `\mathcal K` | `rp-columns` | retained set | `k` is the Chebyshev index |
| `w = z/a` | `\omega = \zeta/a` | `rp-columns` | normalised energy | `w = \sigma/J` elsewhere |
| `u = \operatorname{arsinh}(b/a)` | `\upsilon` | `rp-columns` | decay rate | `u` also names bin nodes and the Laurent variable |
| `w_l` (cosine weights) | `c_l` | `rp-columns` | quadrature weights | `w` as above; `c_k` is a norm in `rp-diamond` (separate node) |
| `u_k` (grid observable) | `\mathsf u(E)` | `rp-columns` | `(32/\pi)(\operatorname{Im}G_{oo} - b\sum_{B_1}|G_{yo}|^2)` | `u_j` are the bin nodes |
| `e_K` | `e_K` | `rp-columns` | entry error of the degree-`K` series | kept |
| one field SE | one estimated standard error of the 4,096-field mean | `rp-numerics` | wording | REVIEW49 section 5.2 |
| `D(r)`, `\chi(r)`, `K`, `\delta` | same | `rp-numerics` | bond dimensions, Hermite levels, gate step | kept; local (see "Reserved letters") |
| `C`, `F`, `C^*` (procedures) | `C`, `F`, `C^\ast` | `rp-numerics` | names of the three angular schemes | kept as names (`C_d`, `F` are reserved); stated in the units line |

## Reserved letters that could not be avoided

* `T` without subscript is the time horizon in `rp-propagation` (as in the `tt`, `ft` and `fc` nodes), not the window; the units line says so. `\mathrm T_k` is a Chebyshev polynomial.
* `R` is the detector radius of the dictionary (`B_R`), as in the dictionary; `L` is a half-side or a patch radius, local.
* `E` is an energy in `rp-contraction` (b), `rp-columns` and `rp-numerics`, not the expectation; the expectation is `\E`.
* `a` is a norm bound (`rp-propagation`, `rp-columns`), `b` a resolvent height, `s` a time-scaled variable or a square root `s = (q^{-1}-q)/2`; local.
* `C`, `F` are names of procedures in `rp-numerics` and `rp-open` (not the reserved `C_d`, `F`).
* `\pi_v` is a probability measure in `rp-tree` and `rp-residual`, not the number `\pi` (the number `\pi` occurs in `rp-columns`, where no measure `\pi_v` is used).
* `K` is a number of oscillator (Hermite) levels in `rp-contraction` and `rp-numerics` and a Chebyshev degree in `rp-columns`; local in each.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3 statement and (1) | `rp-diamond` | statement (a) to (f), (1) |
| section 3 steps 1 to 5 | `rp-diamond` | proof steps <1>1 to <1>7 (steps 1 and 2 of the report are <1>1 to <1>3; step 3 is <1>4, <1>5; step 5 is <1>6 and the Scope remark) |
| section 3 step 4 (the cubic counterexample) | `tt-vacuum` | not restated; remark Comparison of `rp-diamond` |
| section 3, final paragraph (radii 30, 39, 52; 31, 40, 53) | `rp-diamond` | statement (f), step <1>7 |
| section 4 statement, steps <1>1 to <1>4 | `rp-contraction` | statement (a), (c); steps <1>1 to <1>4, <1>7; remark Scope |
| section 4.4 step <1>1 | `rp-contraction` | statement (b), (1); steps <1>5, <1>6 |
| section 4.1, 4.2, 4.3 step <1>2, section 4.4 steps <1>2, <1>3, particle-sector audit | `rp-numerics` | items 1 to 8 |
| section 4.3 step <1>1 | `rp-propagation` | statement (a), (1); steps <1>1 to <1>4 |
| section 4.3 step <1>3 (the proved part) | `rp-propagation` | statement (b); steps <1>5 to <1>8 |
| section 4.3 step <1>3 (the sampled part), section 7 | `rp-numerics` | items 6, 11 |
| section 5 statement and (2), steps <1>1, <1>2 | `rp-tree` | statement (a), (b), (1), (2); steps <1>1 to <1>5 |
| section 5 step <1>3 | `rp-residual` | statement (a) to (c); steps <1>1 to <1>4 |
| section 6 steps <1>1 to <1>5 and the tables, section 6.2 | `rp-numerics` | items 9, 10 |
| section 6.1 steps <1>1, <1>2, <1>3 | `rp-columns` | statement (a), (b), (c), (d); (1) to (3); steps <1>1 to <1>6 |
| section 6.1 floating-point checks | `rp-numerics` | item 11 |
| section 8 and summary item 5 | `rp-open` | statement (a) to (e) |
