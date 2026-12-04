# Rename table for prefix t (REPORT11, referee REVIEW11)

REPORT11 works in `sigma`-units (energies divided by `sigma`, hopping `-h`) except in section 7.2, which uses
ordinary units for the fixed-horizon bound. Letters used locally and not reserved (for example `a`, `D`, `K`, `L`,
`N`, `S`, `U`, `c`, `k`, `m`, `n`, `q`, `s`, `w`, `x`, `y`, `\epsilon`, `\gamma`, `\theta`) keep the report's meaning
inside each node; a node defines them in its statement. Local letters that coincide inside one node (the chain
variables `w_i` and the test function `w` of section 4.4, the site `x` and the log-coordinate `x` of sections 4 and 5)
are kept as in the report and are distinguished by their indices.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `b = 4Mh\ell` | `\base` | strong-disorder base per lattice step | dictionary `\base` (the dictionary records "REPORT10 and REPORT11 write b") |
| `\rho(\tau)` | `\lambda(\tau)` | top eigenvalue of the height kernel | `\rho` is the Gaussian density; dictionary `\lambda(\tau)` |
| `\rho=\rho(\tau)` in 4.4, `\lambda-\rho` | `\lambda=\lambda(\tau)`, `\Lambda-\lambda` | same | as above |
| `Q_d(T_d)`, `Q_d(T)` (ordinary average from zero) | `\bar Q_d(T_d)`, `\bar Q_d(T)` | ordinary average of the half-plane population | dictionary: a bar always means the ordinary average; `Q_d(t)` is the instantaneous value |
| `q_d(t)`, `q_d(T_d)` (instantaneous half-plane population) | `Q_d(t)`, `Q_d(T_d)` | `\sum_{x_1\ge d}p_t(x)` | dictionary `Q_d(t)` |
| `Q^A_d` | `Q^{\mathrm A}_d` | Abel average at width `\eta`, mean time `1/(2\sigma\eta)` | dictionary notation |
| `[u,v]`, `B=20+2v+2/u` | `[\tau_-,\tau_+]`, `B=20+2\tau_++2/\tau_-` | compact interval of `\tau` in `(0,\infty)` and its constant | `v` is the disorder `v_x` (it also occurs as `v_i` in section 3 and 5), and `u_i` is an amplitude in section 3 |
| `A=\ell^{1/32}` | `\alpha=\ell^{1/32}` | exponent parameter, `s=1+\alpha/\ell` | `A` is the adjacency matrix |
| `\lambda=\rho+1000B^4/A` (section 4.4 and later: `\lambda`, `b\lambda`, `\lambda-\rho`) | `\Lambda=\lambda+1000B^4/\alpha` | enlarged eigenvalue used in the induction | `\lambda(\tau)` is the top eigenvalue |
| `\lambda=\sin k/k` (section 2.3) | `\mu=\sin k/k` | full-line convolution multiplier of the sine | `\lambda(\tau)` is the top eigenvalue |
| `t_i=h/\lvert g_i\rvert` (section 4, 5) | `\omega_i` | ratio of hopping to the modulus of the `i`-th pivot | `t_i` is the pivot exponent |
| `t=\gamma+16h^2/a` (section 3, 7.3) | `\beta=\gamma+16h^2/a` | bound on the Schur shift | `t` without subscript is time |
| `t` as a site in `G^{D_1}_{ty}`, edge `w't` (section 6.1) | `z` | site of the larger square's outer layer | `t` without subscript is time |
| `H=\min(\tau,(\tau+1)/2)` (sections 1, 3) | `\Xi` | length of the interval `I=[0,\Xi]` | `H` is the Hamiltonian |
| `H_k=(32h^2/a)(4h/a)^k` (section 3.3) | `\chi_k` | sea correction at axial displacement `k` | `H` is the Hamiltonian |
| `H_B`, `G^B`, `N_B` (box Hamiltonian, Dirichlet resolvent, number of sites; sections 5, 6) | `H_{\mathrm{box}}`, `G^{\mathrm{box}}`, `N_{\mathrm{box}}` | objects of the square | the superscript `B` would clash with the constant `B` |
| `R=\lceil10(B+1)\rceil` (section 3.2) | `R_0` | buffer radius | `R` is reserved, with `R=d-1` |
| `F(x)` (section 2.3, trial function) | `\Psi(x)` | quasimode on `[0,L+1/2]` | `F` is the bridge-range law |
| `F(z)` (section 3.3, Schur matrix of the island) | `\Sigma(z)` | island segment Schur matrix after eliminating the rest | `F` is the bridge-range law |
| `f_d` (sum density of `d` uniforms on `[-1,1]`) | `f^{\mathrm{step}}_d` | density of the sum | `f_d` is the plateau fraction; dictionary `f^{\mathrm{step}}_d` |
| `f=K(0,\cdot)` (section 1) | `\psi=K(0,\cdot)` | first row of the kernel | avoid `f_d`, `f_n` |
| `f_n` (section 2.4, `n`-fold convolution of the uniform density) | `\zeta_n` | density of a sum of `n` uniform steps | avoid `f_d` |
| `e=20/A` in (4) | `\varsigma=20/\alpha` | error constant of the regular transition | avoid Euler's `e` |
| `r_\pm` (inverse rates of `Q^A_d(\eta)`, section 7.3) | `r^{\mathrm A}_\pm(\eta)` | `\liminf`, `\limsup` of `-d^{-1}\log Q^{\mathrm A}_d(\eta)` | `r_\pm` is reserved for the plateau |
| `r_\pm^{\rm ord}` (REVIEW11) | `r^{\mathrm{ord}}_\pm` | same for `\bar Q_d(T_d)` | same |
| `P` (undershoot transition, section 2.2) | `\mathcal P` | transition of the undershoot over descending levels | `P_R` is the escape probability |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| one page, (1) threshold | t-rate | (1) |
| one page, (2) | t-rate | (2) |
| one page, (3) | t-wall | (2) |
| one page, line 12 (Abel convention), line 20 (`\tau\le0`), and the bridge sentence of line 18 | t-rate | the two `Repair.` remarks |
| one page, remarks on orders of limits (REVIEW11 section 7) | t-rate | `Scope.` remark |
| REVIEW11 section 8 (size of the threshold) | t-rate | last `Scope.` remark |
| section 1, items 1, 3, 4 | t-kernel | steps 1, 3, 4; unnumbered display of item 4 is (2) |
| section 1, item 2 | t-kernel | step 2; formulas of the item are (1) |
| section 2, items 1, 2 | t-wall | steps 1, 2; display (1) |
| section 2, items 3, 4 | t-wall | steps 3, 4 |
| one-page (3) = expansion of `-\log\rho(\tau)` | t-wall | (2) |
| section 3, items 1 to 5; unnumbered display of item 5 | t-floor | steps 1 to 5; (1) |
| section 4, items 1 to 4 | t-chain | steps 1 to 4 |
| section 4, (4) | t-chain | (3) |
| section 4, (5) | t-chain | (1) |
| section 5, items 1 to 4 | t-chain | steps 5 to 8 |
| section 5, (6) | t-chain | (2) |
| section 6, items 1, 2, 3; coefficient display | t-summation | steps 1, 2, 3; (1) |
| section 7, item 1, unnumbered display | t-windows | step 1; (1) |
| section 7, item 2 | t-windows | step 2 |
| section 7, item 3, display | t-windows | step 3; (2) |
| REVIEW11 section 4, tail bound after (161) and ordinary comparisons for `\tau\le0` | t-windows | step 4; (3) |
| last section, items 1 and 2 | t-next | (1), (2) |
| section 7.2, citation `[REPORT5 §5]` | l-propagation | (1) (REPORT5 section 5.1, (12), by `rename/l.md`) |
| section 7.2, citation `[REVIEW7 §5]` | g-bounds | step 4 (the referee's Duhamel bound `(Jt)^d/d!` on REPORT7 section 5; `rename/g.md` maps REPORT7 section 5 to g-bounds) |
| section 6.3, citation `[REPORT10 (1)]` | b-bracket | (1) |
| last section, `[REPORT10 §7.5]` | b-criteria | (3) (REPORT10 section 7.5, (14)) |
| section 5.2, "the usual depleted-path identity" | none | the report derives it in place ("follows by successive one-site Schur expansions") and bounds its terms by its own `C(Ch^s)^k`; no other node is used |
