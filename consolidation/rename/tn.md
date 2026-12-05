# Rename table for prefix tn (REPORT43, refereed by REVIEW43)

Convention of the report and of every tn node: `\eta` is the physical rate of the exponential clock of the Abel
average and `b` the resolvent height, `\eta=2b` (REPORT43 section 1; REVIEW43 first paragraph). Energies, times and
heights are in physical units unless a node says `J`-units (`tn-endpoints`, `tn-open`). The dictionary's width
`\eta` (Abel average `Q^A_d(\eta)`, mean time `1/(2\sigma\eta)`, `\sigma`-units) is a different number: it equals
`b/\sigma`. The tn nodes do not use the dictionary's `\eta`; each node that contains `\eta` or `b` states the
convention in its statement. Because the letter is declared at each use, it is kept, not renamed.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\eta`, `b` | `\eta`, `b` | physical clock rate, resolvent height, `\eta=2b` | kept; differs from the dictionary's `\eta` (`=b/\sigma`), stated in every node that uses either letter |
| `A_R(\eta)`, `A_{10}(\eta)` | `\mathcal A_R(\eta)`, `\mathcal A_{10}(\eta)` | Abel average at clock rate `\eta` of the escape probability, `\eta\int_0^\infty\ee^{-\eta t}P_R(t)\,\dd t` | `A` is the adjacency matrix (reserved); the dictionary's `Q^A_d(\eta)` is a half-plane population with a different width convention |
| `B` (radial cutoff of (4)), `C_B` | `\mathsf B`, `C_{\mathsf B}` | cutoff of the radii `r=\lvert\phi\rvert^2` in `[0,\mathsf B]`; the constant of (6) | `B_R`, `B_L` are boxes and `B_m` a beta integral |
| `\ell` in `\prod_{\ell>j}c_\ell` | `j'` | row index | `\ell=\log(\sigma/J)` is reserved |
| `S_h` | `S_{\mathrm z}` in `tn-bases`; written out in `tn-schmidt` | `4\cdot 3^{54}/(1-\nu)` | `S` is `\sigma t` in `tn-bases`; `S` is the symbol of `z-threshold` (1) |
| `b_L`, `a_R` (vectors of (17)) | `\beta_L`, `a_R` | `\Xi_LG_Lo`, `\Xi_RG_Rx` | `b` is the height; `a_R` kept (no clash in `tn-cut`) |
| `P_L`, `P_R^\partial` | `\Xi_L`, `\Xi_R` | coordinate restrictions to the facing sites | `P_R` is the escape; the report itself writes `P_R^\partial` to avoid the clash |
| `Q` (escape projector in `f(v)`) | `\mathcal Q_R` | projection onto the sites of the patch outside `B_R` | `Q_d` is the half-plane population; `\mathsf Q` is used by the `ft` nodes for another object |
| `H_m(t)` (display (20)) | `\Upsilon_m(t)` | the real-width inversion sum | `H` is reserved |
| `V(t)` (display (19)) | `\Psi(t)` | the reconstructed vector | `V_d` is reserved (with a subscript), `V` is the cutoff of the conserved grid in `tn-bases`; one letter per object |
| `a` in `a=2\ee^{-(F-S)^2/2}/(1-\ee^{-(F-S)^2/2})` (section 4 step 5, section 7) | `a_{\mathrm{al}}` | alias error of the periodised grid | `a_y` is the annihilation operator in the same node |
| `u` in section 4 step 5 | `\upsilon` | uniform one-site grid error `2[a_{\mathrm{al}}+2\ee^{-(m_g\Delta_v)^2/2}]` | the report uses `u` again in section 7 for `\varepsilon/(16N)`; in `tn-grid` that `u` is kept |
| `A` (norm bound in (15)) | `\Theta` | upper bound for `\lVert(D_y(t)-c)\Omega\rVert` | `A` is the adjacency matrix |
| `A`, `B` (bounded self-adjoint operators in section 4 step 2) | `\mathsf X`, `\mathsf Y` | operators of the one-step commutator estimate | `A`, `B` reserved or used elsewhere |
| `\mathcal H` (dilation Hamiltonian) | `\mathcal H` | the joint Hamiltonian on site and field | kept (calligraphic, distinct from `H`) |
| `D` (edge dimension of (5)) | `D` | `16\binom{m+2}{2}^2` | kept; local to `tn-certificate`, `tn-open`; the operator `D_y(t)` of `tn-bases` carries its subscript and is a different object |
| `d_{\rm loc}`, `\chi`, `\xi_{\rm loc}`, `N`, `M_e`, `W` | same | local dimension, boundary bond dimension, localisation length, numbers of sites, edges, row width | kept; each is defined in the node that uses it; `M` alone stays the Gaussian maximum `1/\sqrt{2\pi}` |
| `l`, `l'` | `l`, `l'` | dwell times (the dictionary's residence times `l_x`) | kept |
| `d_0`, `d_y`, `d_g`, `d_{\rm eff}` | same | numbers of levels or nodes | kept; they carry a subscript and are never a distance |
| `s=\pm1` (branch), `s` (dimensionless dwell `\sigma l_y`) | `s` | branch index in `tn-graded`; dwell in `tn-bases` | kept; the two never occur in one node |
| `s_j(\cdot)`, exponent `s=12/13` | `s_j`; numbers written out | singular values; in `tn-schmidt` the exponent is not named | the referee writes `c_s=2^{-6/13}\Gamma(1/26)/\sqrt\pi` and `12/13` explicitly |
| `\mathcal U`, `\nu`, `c_s`, `\alpha_h` | same | constants of `z-threshold` | kept as in the referee's statement 6; `\alpha_h=\alpha(h)` of `z-threshold` (1) |
| `U_i` (upper endpoints, section 8) | `U_i` | monotone upper endpoints of `tn-endpoints` | kept; `U_d` of the dictionary always has the index `d` |
| `t_i` (horizons of section 8, `t_i=Jt_i`) | `s_i` | dimensionless horizons `J t_i` | `t_i` is a pivot exponent (reserved); the report writes `Jt` as `t` |
| `a=\eta/J` (section 8) | `a` | clock rate in `J`-units | kept; local to `tn-endpoints` and `tn-open` |
| `p`, `C`, `\gamma`, `\beta` of section 3 steps 1 to 4 | same | `p=\max(1,2M_e)`, `C`, `\gamma=\ee^{2\ee J\mathsf B-(m+1)}`, `\beta=\ee^{eY-(k+1)}` | kept; local |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 2 steps 1 to 3, display (1) | tn-dilation | (1) |
| section 2 steps 4 to 8, display (2) | tn-graded | (1) |
| display (3) | tn-graded | (2) |
| section 3 display (4) | tn-certificate | (1) |
| (5) | tn-certificate | (2) |
| (6) | tn-certificate | (3) |
| (7) | tn-certificate | (4) |
| (8) | tn-certificate | inside (c), not numbered |
| (9) | tn-certificate | (5) |
| section 4 display (10) | tn-certificate | (6) |
| (11) | tn-certificate | (7) |
| (12) | tn-bases | (1) |
| (13) | tn-bases | (2) |
| (14) | tn-bases | (3) |
| (15) | tn-bases | (4) |
| (16) | tn-bases | (5) |
| section 4 step 5 (`a`, `u` and the bound `N\ee^{8JT}u`) | tn-bases | part (d), not numbered |
| section 7 (grid theorem, levels) | tn-grid | (1) |
| section 8 tables of levels | tn-grid | table in (b); the Hermite column in the remark Table |
| (17) | tn-cut | (1) |
| (18) | tn-schmidt | (1) |
| (19) | tn-time | (1) |
| the error `u_*` (REVIEW43 statement 7) | tn-time | (2) |
| (20) | tn-time | the definition is (3); the bias bound is not numbered |
| section 8 step 1 envelope, table of four intervals | tn-endpoints | (1) |
| section 8 cost table, section 9 | tn-open | table |
| section 9, conjecture | tn-rank | (1) |
