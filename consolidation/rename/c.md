# Rename table for prefix c (REPORT6)

REPORT6 works in sigma-units: energies are divided by sigma, `H_1 = H/sigma = diag(v) - hA`, `v = V/sigma`, `s = sigma t` is the dimensionless time. All node files `c-*` keep this convention and say so in `\units`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `H_1`, `H_{1,D}`, `H_{1,S}`, `H_{1,C}` | `\widetilde H`, `\widetilde H_D`, `\widetilde H_S`, `\widetilde H_C` | scaled Hamiltonian `diag(v)-hA` and its restrictions | the dictionary names it `\widetilde H` |
| `\kappa = |g|/\sqrt{d_0}` | `\varkappa` | normalised endpoint hopping | `\kappa(\tau)` is reserved (height-kernel exponent) |
| `\mathcal T = \sigma T` | `T_\sigma = \sigma T` | dimensionless window length | `\mathcal T` is the macro `\treepoly`; `T` is reserved, so the subscript is used |
| `d` in "endpoint of distance d >= 3" (graph distance of a landing) | `\delta_x = \dist(o,x)` | graph distance from `o` to the landing `x` | `d` is reserved for the sup distance; the node `c-log` uses both kinds of distance, so the graph distance gets its own letter |
| `d = \lambda_+ - \lambda_-` in (10) | `\Delta_\omega = \omega_+ - \omega_-` | difference of the two proper times | `d` reserved |
| `R = (\lambda_++\lambda_-)/2` | `\bar\omega = (\omega_++\omega_-)/2` | mean proper time | `R` reserved (radius, `R=d-1`) |
| `\lambda_\pm` (proper times in (10)) | `\omega_\pm` | the two proper-time variables | `\lambda(\tau)` reserved |
| `\lambda = s l` (bosonic body of `q`, section 1) | `\omega = s l` | blown-up residence variable | `\lambda(\tau)` reserved |
| `R = (H_{1,S}-z)^{-1}` (section 4.2) | `\mathcal R = (\widetilde H_S - z)^{-1}` | resolvent on the set `S` | `R` reserved |
| `W = (w_o, w_x)` | `\mathcal W = (w_o, w_x)` | matrix of the two induced sea waves | `W` is used in the bench files for a width and in the project for other objects; flagged by the owner |
| `A_0, B_0, C_0` (`A_0 = 1+\|w_o\|^2`, `C_0 = 1+\|w_x\|^2`, `B_0 = w_o^*w_x`) | `\alpha_0, \beta_0, \gamma_0` | entries of the Gram matrix `I+\mathcal W^*\mathcal W` | `A` is reserved (adjacency); the three are renamed together |
| `t_{ij}, t_{mm}, t_{ox}` (`= b_{iS}^T R b_{jS}`) | `\vartheta_{ij}, \vartheta_{mm}, \vartheta_{ox}` | matrix elements of the resolvent on `S` | `t_i` is the pivot exponent, a subscripted `t` is never a time or a matrix element |
| `\xi_i^\nu`, `\bar\xi_i^\nu` (fermionic fields) | `\psi_i^\nu`, `\bar\psi_i^\nu` | odd fields | `\xi` is reserved (`\tau/\sqrt d`); `\chi` is kept for the cutoff function of section 1.4 |
| `F` (coordinate multiplier in (7a); test function in the dilation identity) | `\mathcal F` | coordinate multiplication operator; regulated test | `F(z)` is reserved (bridge-range law) |
| `P_b(u)` (Poisson kernel) | `\mathrm{Poi}_b(u)` | `b/[\pi(u^2+b^2)]` | `P_R` is reserved for the escape probability |
| `P_{\{e\}}` (eigenprojection at an atom) | `\Sp_{\{e\}}` | spectral projection | dictionary macro `\Sp` |
| `J_0` (Bessel function) | `\operatorname{Bes}_0` | Bessel function of order zero | `J` is reserved (hopping) |
| `\pi_{xo}(V)` (referee's sample plateau) | `\Pi^{\mathrm{sample}}_{xo}(v)` | plateau of one realisation `v` | `\pi` is the number; `V` is the physical potential, potentials here are `v` |
| `\mathcal P_\eta(x)`, `\mathcal P_\eta(B_1^c)` | unchanged | exponential-window population, and its sum over `x` outside `B_1` | already a calligraphic letter in the report |
| `\overline P_1(T)` | `\bar P_1(T)` | ordinary average of the escape from the `3x3` square | dictionary notation |
| `v` (variable in the Poisson rescaling `y = e+\eta v`, section 6.4) | `\upsilon` | rescaled energy variable | `v` is the disorder |
| `\mathbf 1` | `\one` | indicator | macro |
| `\Pr` | `\Prob` | probability | macro |
| `h, \ell (=\log(1/h)), \rho, M, g, o, x, E, \eta, z, \sigma, v_x, \Pi_{xo}, p_t, B_1, d (sup distance), \Delta, U, L, K, p, q, k_i, k_{dir}, D, D(r), C, G, w_i, a_i, b_i, s, a=Jt, l, \Lambda, m, S, \beta, \gamma, \Sigma_\nu, B, K_\nu, m_\nu, q_i^\nu, Y, Q` | unchanged | | agree with the dictionary, or local to the node and not reserved. `g` is the endpoint coupling of the dictionary. `\ell` in section 6.4 is the dictionary's `\ell`. `D` is the depleted set, `D(r)` a function and `D_n` a constant of `c-log`: all local. |
| `H1`, `H2`, `H3`, `H4` (hypotheses of the prompt) | not used as names | | not defined in REPORT6; see the remarks of `c-blowup` and the final message |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (2) matrix of the endpoint block, section 3.1 | `c-endpoint` | (1) |
| (3) `D(r)`, `\zeta` | `c-endpoint` | (2) |
| (4) window identity and `I_\eta` | `c-endpoint` | (3) |
| (5) positive formula | `c-endpoint` | (4) |
| (6) zero-width formula | `c-endpoint` | (5) |
| (7) resolution bound, with the rational function of section 3.4 | `c-resolution` | (1), (2) |
| (7a) | `c-resolution` | (3) |
| (7b) | `c-plateau` | (1) |
| (8) exact elimination | `c-log` | (1) |
| (9) energy limit | `c-log` | (2) |
| (A) ordinary-window law | `c-log` | (3) |
| (10) proper-time representation | `c-mellin` | (1) |
| (11) weak residence-fraction limit | `c-intensity` | (1) |
| (12) uniform log-intensity law | `c-intensity` | (2) |
| (1) blow-up measure, section 1.1 | `c-blowup` | (1) |
| dilation identity, section 2.3 (unnumbered) | `c-blowup` | (3) |
| induced face weight, section 2.2 (unnumbered) | `c-blowup` | (2) |
| sections 1.1 to 1.5, 2.1 to 2.4 | `c-blowup` | steps of the proof |
| sections 3.1 to 3.3 | `c-endpoint` | steps 1 to 6 |
| section 3.4 | `c-resolution` | steps 1 to 3 |
| section 3.5 | `c-resolution` | steps 4 to 8 |
| section 3.6, referee section 1 | `c-plateau` | steps 1 to 5 |
| sections 4.1 to 4.6, 5.1 | `c-log` | steps 1 to 7 |
| section 5.2 | `c-log` | step 8 |
| sections 5.3, 5.4 | `c-mellin` | steps |
| sections 6.1, 6.2 | `c-intensity` | parts (a), (b) |
| sections 6.3, 6.4 | `c-intensity` | parts (c), (d) |
| sections 7.1 to 7.4 and the odds of the opening page | `c-open` | items (i) to (iv) |
