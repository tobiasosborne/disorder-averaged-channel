# Rename table for prefix g (REPORT7 / REVIEW7)

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `a = JT` | `JT` written out | dimensionless window length times hopping | dictionary asks for the dimensionless times to be written out; `a` also clashes with `a_i = B_i^T w_i`, `a_s`, and `a(h)` |
| `S = \sigma T` (also `S = JT/h`) | `\sigma T` written out | dimensionless window length in sigma-units | `S_i` are the dictionary heights; `S` is therefore not used for a time |
| `M_d = h^d \ell^{d-1}` | `\Theta_d` | unit of the leading population at distance d | `M` is reserved (`M = 1/sqrt(2 pi)`); note `U_d = \Theta_d C_d(\infty)` |
| `M(r)` | `\Mend(r)` | endpoint matrix `((r,-1),(-1,1/r))` | dictionary name |
| `M = \|\rho\|_\infty` (section 5) | `M` | sup norm of the Gaussian density, `1/sqrt(2 pi)` | kept: same as the reserved meaning |
| `W` (strip width, 3 or 5) | `m_\perp` | transverse width of the open strip | `W` is also the pair `(w_o,w_x)` and the benchmark files use `W` for a uniform width |
| `W = (w_o,w_x)`, `W_{sea}` | `W`, `W_{\rm sea}` | the two cavity columns; the two-column sea response matrix | kept, as in node `c-endpoint` |
| `A(y) = e^{s_d}/\sum e^{2 s_i}` | `\omega(y)` | endpoint weight of the isolated path | `A` is reserved (adjacency) |
| `A_0, A_m, A_d, A` (envelope, section 3.5) | `\Omega_0,\Omega_m,\Omega_d,\Omega` | coefficient envelope of the elimination | `A` reserved |
| `H_d = (4(d+1)A_d)^{10(d+1)^2}` | `\Upsilon_d` | loss factor of the elimination | `H` reserved (Hamiltonian) |
| `F_{ik}` (axis factorization of `G_axis`) | `\Psi_{ik}` | forward-chain factor | `F` reserved (bridge-range law) |
| `T_{nm}`, `T(u)_{nm}`, `T_+`, `T` (transfer matrix) | `\Gamma_{nm}`, `\Gamma(u)_{nm}`, `\Gamma_+`, `\Gamma` | Bessel transfer matrix | `T` reserved (window) |
| `\lambda(u)`, `\lambda_{\max}(T)`, `\lambda` (eigenvalue of the transfer matrix) | `\Lambda(u)`, `\Lambda_{\max}(\Gamma)`, `\Lambda` | leading eigenvalue of the transfer matrix | `\lambda(\tau)` is reserved |
| `x = h^2` (Bessel argument) | `\zeta = h^2` | argument of the Bessel functions | `x` is a site |
| `v_h` | `\vartheta_h` | variance of the reference step density | `v` is reserved (disorder) |
| `v = (T_{k0})_{k\ge1}` (coupling vector, step 2.6) | `\mathbf z` | first column of the transfer matrix below the corner entry | `v` reserved |
| `f_h(y)` | `\psi_h(y)` | reference step density | `f_d` is the dictionary plateau fraction |
| `q = (r_1, 1/r_1+r_2,\dots,1/r_d)` (section 2.2) | `\Xi` | vector of local fields of the path | `q = S_n` is the dictionary last height |
| `\kappa = \|g\|/\sqrt{\det(I+W^*W)}` | `\varkappa` | endpoint resolution factor | `\kappa(\tau)` is reserved |
| `P^K_T(x)` | `p^K_T(x)` | population at `x` averaged over the window with kernel `K` | `P_R` is the reserved escape probability; `p_t` is the dictionary population |
| `b = 3+(K_0+\sqrt{2/\pi})/h` (section 5) | `\mathfrak b` | spatial constant of the lower plateau bound | `b_j` are marks and `\base = b_\ast` is the strong-disorder base |
| `K_0 = 4h+3` (section 5) | `K_{\rm c}` | energy cutoff of the lower plateau bound | clashes with the Bessel function `K_0` |
| `S_i = i-\sum_{j\le i} t_j`, `q = S_n`, `B_{ki}` | same | dictionary heights | kept |
| `E,\Delta` | same | energies and gaps | kept, in sigma-units; the node says so |
| `g`, `G`, `r`, `r_i`, `w_i`, `B_i`, `a_i`, `D(r)`, `D_L`, `D_j`, `D_\ell` | same | cavity quantities and walk tails | kept; local to the node |
| `e^{\cdot}` (Euler's number) | `\ee^{\cdot}` | exponential | typing aid; `e_j` (companion defect) keeps plain `e` |
| `d` as path length (section 2) | `d` | number of edges of the axial segment | same quantity as the axial distance; kept |
| `d = \abs{x}_1` (section 4) | `d = \abs{x}_1` | Manhattan distance of a landing | the node `g-additivity` says so in its statement |
| `q = \mu a(h)` (REPORT4, in the referee's repair) | `q = \mu\,a(h)` | REPORT4's contraction number | quoted only inside a remark, in REPORT4's notation; `a(h)` is REPORT4's function |
| `A_h` (REPORT4 first-hop overhead) | `\mathfrak a_h` | REPORT4's bare first-hop overhead | `A` reserved |

All other symbols of the report are kept (`h, \ell, \tau, \xi, R, \rho, \nu, \mu, \Pi, C_d, k_d, F(z), \bar p_T, \bar P_R, P_R(\infty), T_f(d), Y, Q, e_j, b_j, u_j, N, L, K_1, \delta`).

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (2), section 1.1 | g-marked | (1) |
| (3), section 1.2 | g-marked | (2) |
| section 1.3 (no number) | g-companion | (1) for `e_j` bound |
| section 1.4 pencil (no number) | g-companion | (2) |
| (4), section 2.1 | g-path | (1) |
| section 2.2 sign sum (no number) | g-path | (2) |
| (5), section 2.3 | g-path | (3) |
| section 2.4 `T_{nm}` (no number) | g-path | (4) |
| (5a), section 2.4 | g-path | (5) |
| section 2.7 `T(u)_{nm}` | g-clt | (1) |
| (6), section 3 theorem | g-window | (1) |
| section 3.5 envelope display | g-window | (2) |
| (1) of the answer paragraph | g-joint | (1) |
| (6) | g-joint (quoted) | via `g-window` (1) |
| section 4.1 ratio of fixed-distance terms | g-additivity | remark only, no number |
| (7), section 5.1 | g-bounds | (1) |
| section 5.2 lower bound | g-bounds | (2) |
| section 5.3 radius | g-bounds | (3) |
| table of the answer paragraph, section 6 | g-strip | table in the statement |
| sections 7 and the answer paragraph odds | g-open | no numbered display |
