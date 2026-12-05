# Rename table for prefix u (REPORT16, referee REVIEW16)

All nodes of this prefix concern the Gaussian nearest-neighbour chain on the integers, not the square lattice. Energies are
in `\sigma`-units (operator `\widetilde H=\operatorname{diag}(v)-hA`, `A` the adjacency of an interval of `\Z`), `S=\sigma T`,
`JT=hS` (REPORT16 section 2). Letters used locally and not reserved keep the report's meaning inside each node; a node defines
them in its statement. The report's table of departures from the dictionary (section 2) says: lattice replaced by the line, the
half-plane by the sites `x>=d`, `Q_d(\infty)` and `f_d(T)` with the dictionary definitions, `\Gamma` the Bessel matrix of
`g-path`, and `b` the exact chain base versus the dictionary base `4Mh\ell`. These are kept; the other renamings below are
forced by reserved symbols (`A`, `b_j`, `C_d`, `U_d`, `D`, `G`, `H`, `P`, `p_i`, `R`, `t`, `\lambda`, `K_0`).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `b=2Mh\lambda_{\max}(\Gamma)` | `\mathsf b` | exact chain base, `r=-\log\mathsf b` | `b_j` is the mark of level `j`, `\base=b_*` is the dictionary base |
| `\lambda_{\max}(\Gamma)` | `\Lambda` | top eigenvalue of `\Gamma` | notation of `g-clt` (`\Lambda(u)`); `\lambda(\tau)` is the height-kernel eigenvalue |
| `\lambda_{\max}(\Gamma(t))` | `\Lambda(\vartheta)` | top eigenvalue of the tilted Bessel matrix | same |
| `\lambda_E(t)`, `\lambda_0` | `\mu_E(\vartheta)`, `\mu_0` | top eigenvalue of the tilted angular operator | `\lambda(\tau)` is reserved |
| `Z=K_0(h^2)` (section 4.5, 6.1) | `Z_h=K_0(h^2)` | soft step width | dictionary |
| `Z`, `Z_i` (coefficient products, section 5 step 1) | `\mathsf Z`, `\mathsf Z_i` | sum of coefficient products of the one-sided substitution | avoids `Z_h` |
| `Z_{m,H}` | `Z_{m,\mathcal H}` | integral of site and edge factors on `[-\mathcal H,\mathcal H]^m` | `H` is the Hamiltonian |
| `K_0=4h+3` (section 5) | `\mathsf K_0=4h+3` | width of the energy band | `K_0` is the Bessel function |
| `l=\lceil(2/r)\log[16D_h/(1-e^{-r/2})]\rceil` | `l_0` | half-width of the landing interval | not a symbol change; avoids confusion with `\ell` |
| `A_v` (transfer matrix) | `\mathsf A_v` | `\begin{psmallmatrix}(v-E)/h&-1\\1&0\end{psmallmatrix}` | `A` is the adjacency matrix |
| `A=4/t_0^2` (curvature constant) | `\mathcal A=4/\vartheta_0^2` | constant of (10) | `A` is the adjacency matrix |
| `A_0=32h^2` | `\mathsf a_0=32h^2` | bound on the exterior shifts | `A` |
| `a` (rate in `e^{-an}`, `e^{an}`) | `\mathsf a` | radial-drop rate `K_h\sqrt{\log(d+1)/d}` | `a_l,a_r` are the exterior shifts in the same nodes |
| `t`, `t_0`, `t_1` (tilt parameter, its radii) | `\vartheta`, `\vartheta_0`, `\vartheta_1` | tilt of the transfer operator and the radii of analyticity | `t` is time, `t_i` the pivot exponent |
| `u` (real part of imaginary tilt `iu`) | `\varsigma` | `\vartheta=\mathrm i\varsigma` | `u_j` are eigenvector entries |
| `C` (convolution with `h\rho(hx)`) | `\mathcal C` | `\mathcal C=\mathcal N^2` | `C_d(\tau)` is reserved |
| `D=C^{1/2}` (Gaussian convolution, variance `1/(2h^2)`) | `\mathcal N` | Gaussian convolution | `D_h`, `D_i(z)`, `D_E` are kept in the same node family |
| `D_E` (reflection `f(x)\mapsto f(-E/h-x)`) | `\mathcal R_E` | reflection | `D` |
| `U` (inversion `Uf(x)=f(1/x)/\lvert x\rvert`) | `\mathcal I` | inversion | `U_d` is reserved |
| `B=DUD` | `B=\mathcal N\mathcal I\mathcal N` | the compact operator of the all-energy envelope | kept; `B` is local |
| `K_E=UD_EC` | `K_E=\mathcal I\mathcal R_E\mathcal C` | transfer kernel operator | follows the three renamings |
| `\mathcal K_E(t)` | `\mathcal K_E(\vartheta)` | angular transfer operator at tilt `\vartheta` | `t` |
| `L=\lVert A_ve_\theta\rVert` | `\mathsf L` | radial stretch | `L` is the box half-width |
| `P=1_{\lvert x\rvert\le1}`, `P_0=1_{[-R_0,R_0]}` | `\mathcal P`, `\mathcal P_0` | projections | `P_R` is the escape probability |
| `P^{[L]}_*(O)`, `P_*(O)` | `\Pi^{[L]}(O)`, `\Pi(O)` | box plateau and full-line plateau of a site set `O` | `\Pi` is the plateau |
| `P=P^{[L]}_*([d,L])`, `P_{\rm low}` | `\Pi_{\rm box}`, `\Pi_{\rm low}` | box plateau of `[d,L]` and its lower bound | same |
| `P_n` (norm bound of frame products) | `\Psi_n` | `4e^{4\mathsf an}(1+nV_ne^{4\mathsf an})` | `P` |
| `H_n` | `\Xi_n` | `\Psi_n[(n+1)/h+e^{\mathsf an}]` | `H` is the Hamiltonian |
| `H` (confinement height) | `\mathcal H` | `\lvert\log\lvert x_i\rvert\rvert\le\mathcal H`; `\lvert\log R_i\rvert\le\mathcal H` | `H` |
| `G(N,S)` | `\mathcal E(N,S)` | finite-box gap error | `G` is the resolvent |
| `U=2Mb^{-2}K'+2`, `U_0=40\log x` | `\mathsf U_1`, `\mathsf U_0` | constants of section 6.1, 6.2 | `U_d` is reserved |
| `p_i`, `p_0=1` (real determinants, section 6.2) | `\check D_i`, `\check D_0=1` | normalized real determinants | `p_i` is a pivot |
| `\mathcal D=\sum_{i=0}^n\lvert D_i(z)\rvert^2` | `\mathfrak D` | sum of squared normalized determinants | `\mathcal D` is used in `a-` nodes |
| `D(\xi)` (profile in (22)) | `\mathcal D(\xi)` | proposed profile | `\mathcal D` is not an operator in `u-riccati` |
| `R'` | `R_\flat` | `4(1+1/\Delta)/b` | unsubscripted `R` is reserved |
| `R_i=(p_i^2+p_{i-1}^2)^{1/2}` | `R_i=(\check D_i^2+\check D_{i-1}^2)^{1/2}` | radial size | follows `p_i` |
| `b'_j=\sum_{\lvert i\rvert\le l}\lvert u_j(i)\rvert^2` | `c_j` | mass of level `j` in `[-l_0,l_0]` | `b_j` is the mark |
| `x=h^2`, `a=x/2` (section 4.5) | `\zeta=h^2`, `a=\zeta/2` | local | `x` is a site/ratio; `\zeta` as in `g-path` |
| `x=d+1` (sections 6.1, 6.2) | `\mathsf x=d+1` | `d+1` | `x` is a site |
| `\gamma_h(E)` | `\gamma_h(E)` | top Lyapunov exponent | kept; the dictionary's `\gamma` (a Fermi energy) does not occur in this prefix |
| `k_h`, `v_h`, `K_h`, `K'`, `K_n`, `L_h`, `V'`, `V''`, `V_n`, `V_v`, `J_n`, `J'`, `B_0`, `B_\ast`, `C_0`, `C_{\rm end}`, `C_m`, `C_*`, `C'_h`, `D_h`, `D'`, `D_0'`, `D_{\rm bad}`, `D_{n,L}`, `E_*`, `N_0`, `R_0` | same | explicit constants | kept; subscripted or primed, defined in the statements |
| `\upsilon`, `K`, `L`, `N` of section 8 | same | local to `u-strong` | kept |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (1) section 1 and 4 | u-transfer; u-rate | u-transfer (1) (Gamma, base, rate); u-rate (1) (the three rates) |
| (2) | u-rate | u-rate (2) |
| (3) | u-transfer | u-transfer (4) |
| (4) | u-transfer | u-transfer (2) (the weight `W`) |
| (5) | u-transfer | u-transfer (3) |
| (6) | u-transfer | u-transfer (5) |
| `G(N,S)` of section 4 step 1 | u-rate | u-rate statement, `\mathcal E(N,S)`, and (3) |
| (7) | u-rate | u-rate (4) |
| (8) | u-rate | u-rate (5) (step 1.5.3) |
| (9) | u-late | u-late (4) |
| (10) | u-late | u-late (1) |
| section 6 step 2, text after (10) (the bound for $\lvert E\rvert>\alpha$, referee $\langle1\rangle2$) | u-late | u-late (2) |
| (11) | u-late | u-late (5) |
| (12) | u-late | u-late (6) |
| (13), (14) | u-late | u-late (7), (8) |
| (15) | u-late | u-late (9) |
| (16) | u-late | u-late (3) |
| (17), (18) | u-early | u-early (1), (2) |
| imaginary tilt bound (section 6.2 step 4) | u-early | u-early (3) |
| (19) | u-early | u-early (4) |
| (20), (21) | u-riccati | u-riccati (1), (2) |
| (22) | u-riccati, u-profile | u-riccati (3); u-profile (1) |
| (23) | u-strong | u-strong (1) |
| section 8 step 1 discarded mass | u-strong | u-strong (2) |
| section 9 item 2 | u-separation | u-separation (1) |
| section 9, table and checks | u-numerics | table and remarks |
| section 10 items 3, 4 | u-obstruction | statement parts (a), (b), (c) |
| section 11 | u-profile | remark `Open questions recorded with the conjecture` |
