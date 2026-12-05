# Rename table for prefix tp (REPORT33, referee REVIEW33)

All nodes of this prefix concern the open Gaussian strip `\Z\times\{1,\dots,W\}` of integer width `W\ge2` (open ends, open
transverse edges), `\widetilde H=\operatorname{diag}(v)-hA`, `h=J/\sigma>0`, energies and gaps in `\sigma`-units,
`S=\sigma T` (horizon), `JT=hS`, as in prefix `q` (REPORT33 section 2; `consolidation/rename/q.md`). The report continues
REPORT21: constants, flags, the real tilted transfer `\mathcal V_E`, the ground state `e_E`, the flag measure `\omega`,
`\lambda(E)`, `\Lambda`, `K_0`, `k`, `k_s`, `l`, `R_s`, `B_s`, `D_{\mathrm c}`, `D_{\mathrm g}`, `b_g`, `c_{\min}`, `\nu_0`,
`\mathsf F_{\mathrm{poly}}`, `\mathsf A_d`, `H_0`, `H_\pm`, `C_2`, `C_3`, `\mathsf a_\ast`, `\epsilon_W`, `D_W`, `B_\nu`, `v_\nu`,
`a_0`, `j_H`, are used with the meaning and the display numbers of the nodes `q-rate`, `q-crossing`, `q-gap` (the report's
"(44) of REPORT21" is split between `q-crossing` (3) and `q-gap` (1), (3)). A letter not listed keeps the report's meaning and is
defined in the statement of the node that uses it. A sans-serif or fraktur letter below is the transcriber's choice.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `S_j` (height: sum of the logs of the Euclidean quotient stretches through `j` columns, `S_0=0`) | `\Sigma_j` | heights of the marked quotient vector | `S` is the horizon `\sigma T` in prefix `q` and `S_i` is a pivot height in the dictionary |
| `S` (time `\sigma T`) | `S` | horizon | kept, as in `q-abel`, `q-crossing` |
| `U_m=S_{km}`, `U_j=S_{kj}` (walk of block endpoints) | `\Sigma_{km}`, `\Sigma_{kj}` | log stretch after `m` blocks | `U_d` is reserved; the walk is a subsequence of the heights |
| `N_z`, `N_E` (`2\times2` Gram matrix) | `\mathcal N_z`, `\mathcal N_E` | `I_2+\mathbf V^t[(\mathbf D-E)^2+\eta^2]^{-1}\mathbf V` | `N=(2d^2+1)W` is the box size (kept as `N`) |
| `N` (box size) | `N` | `(2d^2+1)W` | kept |
| `D` (matrix of the deleted graph), `D'` (landing-deleted) | `\mathbf D`, `\mathbf D'` | `\widetilde H` restricted to the sites other than the two ports | `D` is the joining constant of `a-slab`, `D_W`, `D_{\mathrm c}`, `D(\mathsf t)` are other objects |
| `V` (real `2`-column coupling matrix to the ports) | `\mathbf V` | couplings of the deleted sites to `o` and `x` | `V_1`, `V_j` (column caps `4+(K_0+\max\abs{v})/h`) keep the letter; `V_d` is the excursion volume |
| `R_z=(D-zI)^{-1}` | `\mathbf G_z` | resolvent of the deleted matrix | `R` is reserved (`R=d-1`) and `R_s` is a constant; the dictionary writes `G^{(S)}` for depleted resolvents |
| `A_z,B_z` | `\mathfrak A_z,\mathfrak B_z` | `z+(\mathbf V^t\mathbf G_z\mathbf V)_{11}`, `z+(\mathbf V^t\mathbf G_z\mathbf V)_{22}` | `A` is the adjacency, `B_s` a constant |
| `a,b,p,c` (section 4, local) | `\mathsf a_1,\mathsf a_2,\mathsf g_1,\mathsf g_2` | `\operatorname{Im}\mathfrak A_z`, `\operatorname{Im}\mathfrak B_z`, `\operatorname{Re}g_z`, `\operatorname{Im}g_z` | `a` is the launch row, `b_j` the mark, `p_t` the population, `c_z` the current |
| `q=\widetilde H_{ox}\in\{0,-h\}` | `\mathsf q_{ox}` | direct coupling of the ports | `q` is a pivot coordinate (dictionary) and `q_0,q_1,q_u` are other constants |
| `p=u_j(o)`, `r=u_j(x)`, `a=(p^2+r^2)^{1/2}` (section 3 step 2) | `u_o,u_x`, `\mathsf m=(u_o^2+u_x^2)^{1/2}`; the product is `b_j=u_o u_x` | marked amplitudes | `p`, `r`, `a` are used for other things; `b_j` is the dictionary's mark |
| `w` (unit vector `(r\delta_o-p\delta_x)/a`), `y=(\widetilde H-E_j)^\dagger w` | `\mathbf w`, `\mathbf y` | vectors of the lower bound | `w_z` is the weight of section 4, `y` a displacement |
| `t'` (section 4), `t=v_o` (section 7 step 5) | `\mathsf y` | shifted source potential, Cauchy variable | `t` is time |
| `v(E,t)=B_E+g_E^2/(t-A_E)`, `r(E,t)=g_E/(t-A_E)` | `\mathsf m(E,\mathsf y)`, `\mathsf r(E,\mathsf y)` | landing centre and source ratio | `v` is the potential, `r` the endpoint ratio and the contour radius |
| `p_x(z)` (numerator of (16)) | `\mathsf n_x(z)` | `-\mathsf q_{ox}\det(\mathbf D-z)+(\mathbf V^t\operatorname{adj}(\mathbf D-z)\mathbf V)_{12}` | `p_t(x)` is the population |
| `P_z f(x)=\mathbb E_x[e^{zY_1}f(X_1)]` (tilted block operator) | `\mathcal W_\vartheta f(\mathsf x)=\mathbb E_{\mathsf x}[\ee^{\vartheta Y_1}f(X_1)]` | tilt `\vartheta` (real or complex) | `P` is the escape probability and `\mathsf P` the spectral projection; `z` is the spectral parameter; `\vartheta` as in `q-rate` |
| `x,y` in `\mathbb E_x`, `p_m(x,y;f)` (starting flag, displacement), `f` (test function) | `\mathsf x`, `y`, `\mathsf f` | flag and test function | `x` is a landing site, `f` a plateau fraction |
| `\Pi` (rank-one projection `\Pi f=\varpi(f)1`), `\Pi_z` | `\Xi`, `\Xi_\vartheta` | projection onto the constants | `\Pi` is the plateau |
| `\varpi` (stationary law of the flag chain) | `\varpi_{\mathrm{st}}` | invariant probability of the block kernel | `\varpi_n` is a slab norm |
| `t` (Fourier frequency) | `\mathsf t` | frequency, `\mathsf t_0`, `\mathsf t_{\mathrm c}` | `t` is time |
| `j(t)=\operatorname{sinc}^2(t/2)`, `\psi(y)=(1-\abs y)_+` | `\jmath(\mathsf t)`, `\operatorname{tri}(y)` | triangle and its Fourier transform | `\psi` is a Gaussian-type density in the `cw` nodes; `j` is an index |
| `b=\frac13\log2`, `a=b/2` (section 6) | `\mathfrak b`, `\mathfrak a` | uniform-displacement half-width `\mathfrak a` | `b_j` mark, `b` also the cell width, `a` the launch row |
| `A_s` (symplectic scaling of the marked axis by `e^s`) | `\mathsf{Dil}_{\mathsf s}` | scaling map, parameter `\mathsf s` | `A` is the adjacency |
| `s` (parameter of `A_s` and of the uniform shift, section 6) | `\mathsf s` | uniform parameter | `s` without sans keeps the meaning of the scale in (14) |
| `U_t` (transvection, section 5), `t` its parameter | `\Upsilon_{\mathsf s}`, parameter `\mathsf s` | right shear `e_\perp\mapsto e_\perp+\mathsf s\,e` | `U` is a constant, `U_m` the walk |
| `e,e_\perp,e'` (vectors of the entrance quotient) | `\mathsf e,\mathsf e_\perp,\mathsf e'` | marked unit vector, perpendicular, `g^{[\mathsf F]}e/\norm{g^{[\mathsf F]}e}` | `e_E` is the ground state, `\ee` the exponential |
| `Y` (total `2\times2` quotient matrix), `Y_R,Y_L` | `\mathsf Y`, `\mathsf Y_R,\mathsf Y_L` | suffix and prefix quotient matrices | `Y_l` is the displacement of block `l` and keeps its letter |
| `L>0` (norm cap of section 5) | `L_{\mathrm{cap}}` | cap on `\norm{\mathsf Y}` | `L` is `s\sqrt d` in section 7 and the box radius in `q` |
| `L=s\sqrt d` (section 7) | `\mathcal L` | scale of the profile | as above |
| `H` (bare height in sections 5, 7, 8: `2H-B`, `e^{-H}`) | `\mathcal H` | height parameter | `H` is the Hamiltonian; as in `q-crossing`, `q-gap` |
| `b_0`, `v_0` of section 5 (bounds `\abs{S_m},\max S_l\le b_0`; one-step norm and inverse norm `\le v_0`) | `\Sigma_\sharp`, `V_\sharp` | height cap, step cap | `b_0` is `\mathsf b_0` of `q-confinement`; `v_0` is the variance bound of section 6 |
| `v(E)`, `v_b=kv(E)`, `v_0=\delta a^2/3` (section 6) | `\mathsf v(E)`, `\mathsf v_{\mathrm{blk}}=k\mathsf v(E)`, `\mathsf v_{\min}=\delta\mathfrak a^2/3` | variance per column, per block, lower bound | `v_x` is the potential, `v_h` the chain's variance (dictionary); `\mathsf v(E)` carries its argument always |
| `r=\delta/(100L_1)` (section 6) | `r_{\mathrm c}` | radius of analyticity | `r` is the endpoint ratio |
| `q` (section 6 step 4: `1-\delta+\delta\max\{\dots\}`) | `q_\sharp` | decay constant for `\abs{\mathsf t}\ge1` | `q` pivot coordinate |
| `K=384C_p/(r^4v_b^2)` | `K_4` | constant of the fourth moment | `K_0` is the band, `\mathcal K_W` the compact group |
| `K` (Haar compact element in `KgA_s`) | `\mathsf k` | element of `\mathcal K_W` | as above |
| `K(t)=1/(1+t^2)` (section 7) | `\mathsf K(t)` | kernel of the Abel average | `K_0` is the band |
| `M_d(b)`, `b>0` (cell statistic (11)) | `\mathcal C_d(\mathsf w)`, `\mathsf w>0` | `\frac1{\mathsf wP_{\mathrm{box}}}\int_0^{\mathsf w}\mathbb E\sum_{x_1\ge d}\sum_k\abs{\langle x\vert\one_{[u+k\mathsf w,u+(k+1)\mathsf w)}(\widetilde H)\vert o\rangle}^2\dd u` and its width | `M` is the Gaussian density maximum, `b_j` the mark |
| `p(u)`, `\bar p(S)` (boxed expected target population at dimensionless time `u`, its ordinary average) | `p_{\mathrm{box}}(u)`, `\bar p_{\mathrm{box}}(S)` | `\mathbb E\sum_{x\in\mathcal B_d,x_1\ge d}\abs{\langle x\vert\ee^{-\ii u\widetilde H}\vert o\rangle}^2` | `p_t(x)` is the population |
| `A_d(b)` (local, section 7 step 3) | `\mathcal Y_d(\mathsf w)` | boxed normalised Abel value at exponential rate `\mathsf w` | `\mathsf A_d` is the polynomial scale of `q-crossing` |
| `e_A` | `\mathsf e_{\mathrm A}` | error of the Abel-versus-profile comparison | |
| `\omega_F` | `\operatorname{osc}_F` | modulus of continuity of `F` | `\omega` is the flag measure |
| `a_1,a_2` (section 7: `a_1=8hS_u\sqrt U\ee^{-\beta d^2/2}/\mathsf F_{\mathrm{poly}}`, `a_2=C\ee^{-\beta d^2/8}/\mathsf F_{\mathrm{poly}}`) | `\mathsf f_1(S)`, `\mathsf f_2` | cut errors | `a_1` is a section-4 quantity; `a_0,\mathsf a_\ast` are constants of `q` |
| `D` (right-hand side of (15)) | `\mathsf D_{\mathrm{prof}}` | the bound (15) | `D` is the joining constant |
| `g(t)=t^{-1}\one_{[e^{-1},1]}(t)`, `g^\pm`, `t_c=e^{-1}`, `t\in(0,1)` | `\mathsf g(\mathsf z)`, `\mathsf g^\pm`, `\mathsf t_{\mathrm c}`, `\mathsf z\in(0,1)` | integrand of the ordinary fraction and its ramps | `g` is a Haar element or the coupling `g_z`; `\mathsf y` is the source potential in the same node `tp-criteria` (audit) |
| `\xi_i` (shifts of the frequency in section 6 step 4) | `\mathsf z_i` | shifts in the characteristic function of the increments | `\xi` is the scaled time of the dictionary (audit) |
| `V_d=4+(K_0+d)/h` (REVIEW33 section (a)) | `\mathsf V^{\mathrm{col}}_d` | column cap at distance `d` in the finite tests of `tp-current` | `V_d` is the excursion volume of the dictionary (audit) |
| `n` (degree of Bernstein polynomials, step 3 of section 7) | `n` | degree | kept; in that step only (`n` is a column index elsewhere) |
| `k_\epsilon(s)=(2\epsilon)^{-1}\one_{\abs s\le\epsilon}` | `\mathsf l_\epsilon(s)` | box kernel | `k` is the block length |
| `p` (`=l/(l-1)` exponent of `q-rate` (6)) | `p` | kept (only in the definition of `D_f`) | `q-rate` |
| `p` in `C_J`, `\int jD^p`, `\|P_y^l\|` (power of the kernel) | `\mathsf p` | integer power | |
| `D_\perp,C` (sign matrices) | `D_\perp`, `\mathsf C_\perp` | `\operatorname{diag}((-1)^a)_{a=1}^W` and `\operatorname{diag}(D_\perp,-D_\perp)` | `C` is a constant of `q-confinement` |
| `\mathsf T_{-E}(-v)=-C\mathsf T_E(v)C^{-1}` | `\mathsf T_{-E}(-v)=-\mathsf C_\perp\mathsf T_E(v)\mathsf C_\perp^{-1}` | | as above |

## Reserved symbols kept

`F` (range CDF, extended by zero on `(-\infty,0]`), `M`, `H` (Hamiltonian), `\rho`, `h`, `\ell` and the reserved list of the dictionary are
used with their dictionary meaning. `H_\pm,H_0` keep their subscripts. `\mathsf F`, `\mathsf G` (planes), `\mathrm{Fl}_W`, `\mathcal G_W`, `\mathcal K_W` are the
notation of `consolidation/rename/q.md`. The transversality `\varsigma` and the constants of `q-crossing` are not redefined.
Where a node uses a letter twice it says so (for instance `n` in `tp-criteria`).

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3, (2) | tp-current | (1) |
| summary item 1 and section 3 steps 1, 2 (deterministic bounds) | tp-current | (2) |
| summary item 1 and REVIEW33 section (a) (annealed squared-mark law with `P_box` outside) | tp-current | (3) |
| section 3 step 3 and REVIEW33 section (a): the allowances `e_d^+`, `e_d^-` | tp-current | (4) |
| summary item 1, display (1) (the event `e^{-33H_+}<=c(E_j)<=h e^{-2H_-}`) | tp-current | (c), undisplayed |
| section 9 D, diagonal width schedule | tp-current | (d), undisplayed |
| section 4, (3) (`ab-c^2`, `ab+p^2`) | tp-abel | (a), undisplayed |
| section 4, (4) | tp-abel | (1) |
| section 4 step 1 prefactor, summary item 2 (Abel density) | tp-abel | (2) |
| section 8 step 1, (16) | tp-abel | (3) |
| section 4 step 4 and section 8 step 1 (frozen comparison) | tp-abel | (4) |
| section 4 step 3 (`g_z=2h^2z/(1-z^2)`) | tp-ladder | (1) |
| section 5 step 3 (`B_{s,2}`) | tp-shear | (1) |
| section 5, (5) | tp-shear | (2) |
| section 6, (6) | tp-bridge | (1) |
| section 6, (7), first half (`\|P_{it}^m\|<=D(t)^m`) | tp-bridge | (2) |
| section 6, (9) | tp-bridge | (3) |
| section 6, (7), second half (variance bounds) | tp-bridge | (4) |
| section 6, (10) | tp-bridge | (5) |
| section 6, (8) | tp-bridge | (6) |
| section 6 step 6 (`D_n`) | tp-bridge | (7) |
| section 6 step 6 (error bound with `C_{den}`) | tp-bridge | (8) |
| section 6 step 6 (`C_{den}`) | tp-bridge | in text of (d), no display |
| section 6 step 7 (bound for `\Prob_{mark}(E_j in I)`) | tp-energy | (1) |
| section 6 step 7 (`L_E`) | tp-energy | (2) |
| (26) of REPORT21 (cited in section 6 step 7) | q-rate | (15), in step <1>10 (rename/q.md) |
| (34) of REPORT21 (cited in sections 3 and 6) | q-crossing | (8), inside the proof (rename/q.md) |
| section 7, (11), (12) | tp-criteria | (1), (2) |
| section 7, (13), (14), Abel-excess hypothesis | tp-criteria | (3), (4), (5) (in the statement (5) stands in part (b) before (4) in part (c)) |
| section 7, (15) | tp-criteria | (6) |
| section 7 step 5, (15a), (15b) | tp-criteria | (7), (8) |
| section 9 and 10, summary item 5 | tp-open | none (no displays) |
