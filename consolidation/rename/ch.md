# Rename table for prefix ch (REPORT27, referee REVIEW27)

All nodes of this prefix concern the Gaussian nearest-neighbour chain on the integers (the "chain" of the dictionary), not the
square lattice. `\widetilde H=\operatorname{diag}(v)-hA` on `\ell^2(\mathbb Z)` or on an interval, `h=J/\sigma>0` fixed,
energies and widths in `\sigma`-units, times `T` in physical units (`JT=hS`, `S=\sigma T`). The chain notation of prefixes `u`
and `v` is kept for every object they name: `\Gamma(\vartheta)`, `\Lambda`, `\Lambda_0=\Lambda(0)`, the chain base
`\mathsf b=2Mh\Lambda(0)` (the report writes `\beta`), `\zeta=h^2`, `Z_h=K_0(h^2)`, `v_h=(\log\Lambda)''(0)`, `s_h=2\sqrt{v_h}`,
`\mathsf b_\flat`, `\gamma_\flat`, `\mathsf K`, `\mathsf U`, `\mathsf B`, `\mathsf D`, `\delta=1/\mathsf B`, `\mathfrak g`, `a_\ast`,
`\mu_E` (report: `\lambda_E`), `K_E`, `\mathcal S` (stochastic step; report: `P`), `\mathfrak m` (`\mathrm d\theta/\pi`; report:
`\mu`), `\mathsf A(a)`, `\operatorname{rg}_m` (report: `D_m`), `W_m`, `\mathcal O_m` (report: `I_m`), `\check D_i` (report: real
`p_i`), `D_i(z)`, `\mathfrak D=\sum_i\lvert D_i(z)\rvert^2` (report: `\mathcal D`), `\beta_l,\beta_r` (report, section 2: `w_l,w_r`,
the squared norms of the exterior columns), `\mathsf L` (radial stretch), `\operatorname{Gam}` (Euler gamma function), `\gamma_{\mathrm E}`,
`\mathcal A_0,\mathcal J_0` (report: `A_0,J_0`), `\beta_0` (report: `b_0`), `\mathsf p_\ast`, `\mathfrak I=[\pi/6,\pi/3]`.
The report's section 2 table says: integer line, landings `n\ge d`, `S=\sigma T`; "chain base written `\beta` as in the brief";
`b` is a larger elementary bound; `\lambda_E` the spectral radius of the angular transfer; `m=n-1`, `R_i`, `S_j`, `D_m`; `a_l,a_r`
endpoint self-energies and `w_l,w_r` squared norms (denoted `\beta_l,\beta_r` in REPORT20); `e_\theta`, `d\mu=d\theta/\pi`, `C_s`,
`y` a translated log radius. Each of these is decided below. Letters not listed here are the report's and are local to the node
that defines them; every node says which letters are local to it. The reserved symbols of the dictionary are never used for a
different object except where this table says so (the "kept" rows).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\beta=2Mh\Lambda(0)` | `\mathsf b` | chain base, `\mathsf b=\lVert\mathcal B\rVert` of `u-transfer` | `\mathsf b` of `u-transfer`, `v-marks` (g) |
| `b` of (1) | `\mathsf b_\sharp` | elementary bound `1-(1-e^{-k_\ast^2/(2h^2)})/16\ge\mathsf b`; `q=\sqrt{\mathsf b_\sharp}` | `\mathsf b_\flat` of `v-marks` is a different bound (`h\le1/16`) |
| `k_\ast=\pi/128` | `k_\ast` | frequency cut-off of ch-leads | kept; `k` is the Fourier variable (as in `v-marks` (g)) |
| `U` of (2) | `\mathsf U` | shell sum of `v-bridge` (1) at `\mathsf K\ge1` | `U_d` reserved; same as `v-bridge` |
| `L`, `L_c` of (3) | `\mathfrak L`, `\mathfrak L_{\mathrm c}` | fractional-moment constant and column constant | `L` is a box half-width (`u-rate`), `\mathsf L` the radial stretch |
| `u_h=h^{1/2}L_c` | `\upsilon_h=h^{1/2}\mathfrak L_{\mathrm c}` | bound on `\E\beta^{1/4}` of an exterior lead | `u_h=a_s/(1-a_s)` is a different constant in `v-marks`; `u` is the width multiplier and the displacement |
| `s=1/2`, `c_s`, `\Gamma` in `c_s` | `s`, `c_s`, `\operatorname{Gam}` | as in `v-marks` | `\Gamma` is the Bessel matrix |
| `w_l,w_r,w` (squared norms of exterior columns) | `\beta_l,\beta_r,\beta_\bullet` | `\beta_l=h^2\lVert G_{\rm ext}\delta_{\rm near}\rVert^2`, `\beta_\bullet` either; `\beta_l(z),\beta_r(z)` at width | `v-marks` (b); `w` is the Riccati variable in `v-riccati` |
| `b_0=(1+4u_h)^4` | `\beta_0=(1+4\upsilon_h)^4` | bound on lead norms | as `v-marks` (`b_j` is a mark) |
| `\gamma=\min(1/4,h\rho(1+h)/2)` | `\gamma_\flat` | geometric rate, lower constant for `\mu_E`, `\lvert E\rvert\le1` | as `v-marks`; `\gamma` is Euler's constant and a path |
| `G=6\log202` | `\mathfrak g` | height bound | as `v-bridge`; `G` is the resolvent |
| `K=1+2hR_\ast` | `\mathsf K` | energy cut-off (at every `h`) | as `v-marks` |
| `B,D,\delta=1/B` of (4) | `\mathsf B,\mathsf D,\delta` | constants of `v-bridge` (1) | as `v-bridge` |
| `A_0,J_0` | `\mathcal A_0,\mathcal J_0` | constants of (4) | as `v-crossing` |
| `C_\ast=3\sqrt2\max(1,h)` | `C_\ast` | | kept |
| `\epsilon,V,V_1,k_0,c,C,d_0,R_\ast,u_\ast,a_\ast` | same | constants of (4),(5) | kept, as `v-crossing`, `v-marks`; defined in the statement |
| `\lambda_E`, `\lambda_0` | `\mu_E`, `\mu_0` | spectral radius of `K_E`; `\mu_0=\mathsf b` | `\lambda(\tau)` is reserved; as `u`, `v` |
| `\mu`, `d\mu=d\theta/\pi` | `\mathfrak m`, `\mathrm d\mathfrak m` | angular probability measure on `\mathbb R/\pi\mathbb Z` | `\mu_E` is the eigenvalue |
| `P`, `P_E`, `P_E^\dagger` | `\mathcal S`, `\mathcal S_E`, `\mathcal S_E^\dagger` | stochastic angular step `K_Eg_E(\theta')/[\mu_Eg_E(\theta)]`, retaining `u=\log\mathsf L`, lifted to the cylinder `y'=y+u` | `P_R` reserved; as `v-bridge` (b) |
| `u=\log\lVert Ae_\theta\rVert` (displacement) | `\mathsf u` | log stretch of a step | `u` is the width multiplier in ch-profile; the sans-serif letter is used for the displacement in all other nodes |
| `l` (stretch, section 6 step 1) and `l=(g\circ C_s)/Z_0` (left eigenfunction) | `\mathsf L`; `\check g=(g\circ\mathcal C_{\mathrm s})/\mathfrak Z_0` | stretch of the first output column; left eigenfunction | `\ell` reserved; `l` is the loop length in `v-bridge`/`v-pinned` |
| `L` in `L_3,L_9` | `\mathfrak L_3,\mathfrak L_9` | norms/density constants of ch-local | `L` |
| `L_\ast=2+2W_c` | `\mathfrak L_\ast` | | `L` |
| `A(a)` | `\mathsf A(a)` | `(p,q)\mapsto(ap-q,p)` | `A` is the adjacency matrix |
| `A_k` (real transfer matrix `\begin{psmallmatrix}(v_k-E)/h&-1\\1&0\end{psmallmatrix}`) | `\mathsf A_k` | | as `\mathsf A_v` in `u-transfer` |
| `A` of (9) (scalar `\sum_je^{2S_j}+\dots`) | `\mathfrak A` | the scalar in (9) | `A` |
| `p_i` (real determinants, section 5, 7) | `\check D_i`, `\check D_0=1` | normalised real determinants | `p_i` is a pivot, `p_t` reserved; as `v-marks` |
| `D_m=\max S_j-\min S_j` | `\operatorname{rg}_m` | range | as `v-marks` |
| `D` in the truncation bound `C_dG_r^2D/\sqrt N` and `d_0` list | `\mathsf D` | `\exp(\mathsf B^{100})` | as `v-bridge` |
| `D_K(a)=h\rho((h\lvert a\rvert-K)_+)` | `\varrho_{\mathsf K}(a)` | Gaussian envelope of the step coefficient | `D` |
| `\mathcal D=\sum\lvert D_i(z)\rvert^2` | `\mathfrak D` | | as `v-marks` |
| `N_z,N_0` | `\mathfrak N_z,\mathfrak N_0` | `\sum_{i=0}^n\lvert D_i(z)\rvert^2+\beta_l(z)+\beta_r(z)\lvert D_n(z)\rvert^2` and its real counterpart | `N` is a number of sites |
| `B_z,B_0` (multipliers) | `\mathfrak B_z,\mathfrak B_0` | | `B` is a constant |
| `I_m(X)` | `\mathcal O_m(X)` | open angular integral | `I_d(\eta)` is the Riccati integral |
| `H` (boundary function, (11)) | `\mathfrak H` | `\mathfrak F_0+\sum_{j\ge0}\mathcal Q^j\mathfrak e_1` | `H` is the Hamiltonian |
| `H_\ast` (depth threshold, section 7) | `\mathcal H_\ast` | | `H`; as the thresholds `\mathcal H` of `v-marks` |
| `F_0`, `d_1` | `\mathfrak F_0`, `\mathfrak e_1` | `(-y-\mathsf k(\theta))_+`, `\mathcal QF_0-F_0` | `F` (the range CDF) and `d` (distance) are reserved |
| `w_{\rm corr}`, `M_1` | `\mathsf k`, `\mathsf m_1` | corrector `\sum_{i\ge0}\mathcal S^i\mathsf m_1` and the mean displacement `\E_{\mathcal S}[\mathsf u\mid\theta]` | `w` is a lead norm; `M` is reserved; as `\mathsf k` of `v-bridge`'s rename |
| `C_d` (truncation constant) | `\mathsf C_{\mathrm{tr}}` | `100(1+C_p+W_c+\mathfrak L_\ast)\exp(4\mathfrak L_\ast+e^{2\mathfrak L_\ast})` | `C_d` is reserved (the dictionary's) |
| `C_p`, `W_c`, `G_r`, `C_5`, `C_b`, `C_F`, `C_A`, `C_2,C_3,C_4` | `C_p`, `\mathsf W_{\mathrm c}`, `\mathsf G_{\mathrm r}`, `C_5`, `C_b`, `C_F`, `C_A`, `C_2,C_3,C_4` | explicit constants | kept; `W_c` sans-serif to differ from `W_m`; `G_r` for `G` the resolvent |
| `a_s'`, `c_A`, `k_1` | `a_{\mathrm{sv}}`, `c_A`, `k_1` | survival scale; the Gaussian density at the compact level `A`; threshold | `a_s=h^sc_s` is the constant of `v-marks` |
| `b'`, `A'` (thresholds, section 6 step 3) | `\mathsf w_-`, `\mathsf w_+` | `0<\mathsf w_-<1<\mathsf w_+` | `b`, `A` |
| `a,b',c` (three coefficients, section 6 step 1) | `a_1,a_2,a_3` | step coefficients of three consecutive steps | `b'` is the threshold; `a` is the barrier |
| `a` (barrier, section 6, 7) | `a` | lower barrier `-a\sqrt m`, `c_a`, `K_a` | kept (local); `a_E` is renamed |
| `a_E`, `a_0`, `a_{E,\chi}` | `\mathfrak a_E`, `\mathfrak a_0`, `\mathfrak a_{E,\chi}` | boundary test of (8) | `a_l,a_r` are shifts; `a` the coefficient |
| `a_l,a_r` (exterior shifts) | `a_l,a_r` | | kept |
| `k(y)=e^{-e^{2y}/2}`, `t(y)=e^yk(y)` | `\varkappa(y)`, `\mathfrak t(y)` | killing factor; bare test | `t` is time, `k` a Fourier variable and step count |
| `\mathcal Q_E=kP_Ek` | `\mathcal Q_E=\varkappa\mathcal S_E\varkappa` | killed cylinder step | kept `\mathcal Q`; local (it is the projection in `v-marks` (g) there) |
| `\Pi_E`, `\Pi_0` (stationary measure on the cylinder) | `\Upsilon_E`, `\Upsilon_0` | `\mathrm d\Upsilon_E=g_E(\theta)g_E(\mathcal C_{\mathrm s}\theta)\mathrm d\mathfrak m\,\mathrm dy/\mathfrak Z_E` | `\Pi` is the plateau |
| `Z_E`, `Z_0` | `\mathfrak Z_E`, `\mathfrak Z_0` | `\int g_E(g_E\circ\mathcal C_{\mathrm s})\mathrm d\mathfrak m` | `Z_h=K_0(h^2)` is the soft step width |
| `C_s` | `\mathcal C_{\mathrm s}` | projective coordinate swap `(\sin\theta,\cos\theta)\mapsto(\cos\theta,\sin\theta)`, `y` fixed | `C_d` reserved |
| `B_h=\langle C_sa_0,H\rangle_{\Pi_0}` | `\mathfrak P_h` | boundary pairing | `B` |
| `c_\infty,c_a` | `c_\infty,c_a` | heat-kernel coefficients | kept |
| `K(t;x,z)`, `K_\infty,K_a`, `t_\alpha` | `\mathfrak K(\varpi;x,z)`, `\mathfrak K_\infty,\mathfrak K_a`, `\varpi_\alpha=1-2\alpha` | killed Brownian transition densities, variance `v_h`; time variable `\varpi` | `K_\nu`, `K_E`, `\mathsf K`; `t` is time |
| `t` (Fourier variable, section 6 step 2, 3), `T=t\sqrt j` | `\varsigma`, `\omega=\varsigma\sqrt j` | tilt `\vartheta=\mathrm i\varsigma` as in `v-pinned`; scaled variable | `t,T` reserved |
| `p_{j,E}(\theta,\phi,z)` | `p_{j,E}` | free density of `\mathcal S_E` relative to `\Upsilon_E` | kept (the subscript `j` is a number of steps, not a time) |
| `\varphi` (final angle in (12a)) | `\phi` | final angle | `\varphi` is the top eigenfunction of `\mathcal B` in `c_E` |
| `z` (shear coordinate of the three-step chart, section 6 step 1) | `\mathsf z` | | `z` is the complex energy |
| `T=A_{n-1}\cdots A_1`, `T_{ji}`, `T_R,X,T_L` | `\mathsf Y`, `\mathsf Y_{ji}`, `\mathsf Y_R,\mathsf X,\mathsf Y_L` | real transfer products | `T` is time; `\mathsf T_z` is the terminal transfer of `v-riccati` |
| `J` (quarter turn) | `\mathsf O` | `\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}` | `J` is the hopping |
| `P_\ast=(2+h+1/h+K)(n+2)^{20}`, `e_\ast`, `\Delta` | `\mathsf P_\ast`, `\mathsf e_\ast`, `\Delta` | | `P` is reserved (`P_R`) |
| `\kappa_h`, `c_E` | `\kappa_h`, `c_E` | energy curvature; Gaussian lower constant | kept (`\kappa(\tau)` with an argument is reserved; `\kappa_h` is a number); `c_E` as `v-marks` (g) with `\mathsf K` for `K` |
| `Z_0,C_sa_0,H,\Pi_0` in `\mathfrak c_h` | `\mathfrak Z_0,\mathcal C_{\mathrm s}\mathfrak a_0,\mathfrak H,\Upsilon_0` | | as above |
| `\nu_k`, `\nu_h` | `\nu_k`, `\nu_h` | boundary measure `(f\,\mathrm d\Upsilon_E)\mathcal Q_E^k`; limiting end law | `\nu` is the law of `(a,w)` in `v-riccati` (local) |
| `\chi,\omega,\psi` (tests) | `\chi,\omega,\psi` | test of angle and lead environment; lead environment; test of the scaled energy | `\omega` is the scaled Fourier variable in ch-local only; `\psi` is a test direction in ch-leads |
| `\alpha`, `k_m=\lfloor\alpha m\rfloor`, `k_b`, `j` | same | local to ch-local | kept |
| `r` (number of steps, section 6) | `r` | | `r=-\log\mathsf b` is the rate in `u`, not used in `ch` |
| `m` | `m` | `m=n-1`; also the constant `m_\ast` | kept |
| `\mathcal H` (tilt-free range threshold in `v-marks`) | `\mathcal H` | range threshold | kept |
| `F`, `F^{-1}` | `F`, `F^{-1}` | Brownian-bridge range CDF `\sum_{j\in\mathbb Z}(1-4j^2z^2)e^{-2j^2z^2}` | kept (the dictionary's `F` is not used in `ch`) |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (1), (2), (3) of section 3 | ch-leads | (1), (2), (3) |
| section 3 steps `\langle1\rangle1`–`\langle1\rangle5` | ch-leads | steps `\langle1\rangle1`–`\langle1\rangle5` |
| (4), (5) of section 4 | ch-crossing | (1), (2) |
| (6) | ch-crossing | (3) |
| section 4 steps `\langle1\rangle1`–`\langle1\rangle3` | ch-crossing | steps `\langle1\rangle1`–`\langle1\rangle4` (the comparisons, the quantifiers, the constant `c_E`, the bound (3)) |
| (12a), (12b), (12) | ch-local | (5), (6), (7) |
| section 6 steps `\langle1\rangle1`–`\langle1\rangle6` | ch-local | steps `\langle1\rangle2`–`\langle1\rangle7` |
| section 5 step `\langle1\rangle1` (analytic family, `g_E`) | ch-local (statement (a)), ch-plateau (curvature) | step `\langle1\rangle1` of ch-local; ch-plateau step `\langle1\rangle1` |
| (11) and the construction of the boundary function (section 5 step `\langle1\rangle3`) | ch-local | (1)–(4), step `\langle1\rangle1`; restated in ch-plateau (c) |
| (7) | ch-plateau | (1) |
| (8), (9), (10) | ch-plateau | (2), (3), (4) |
| (11) (truncation bound) | ch-plateau | (5) (restated from ch-local (2)) |
| (13) | ch-plateau | (6) |
| section 5 step `\langle1\rangle5` (limits and landing sum) | ch-plateau | step `\langle1\rangle5` |
| section 5 step `\langle1\rangle5` last sentence, section 6 step `\langle1\rangle6`, REVIEW27 section 3 | ch-marks | statement, steps |
| (14), (15) | ch-shear | (2), (5) (with (1) the two denominators, (3) the constant C_5, (4) the relative shear bound) |
| section 7 steps `\langle1\rangle1`–`\langle1\rangle3` | ch-shear | steps `\langle1\rangle1`–`\langle1\rangle3` |
| the polynomial prefactor of section 7 step `\langle1\rangle3` | ch-shear | (6) |
| (16) | ch-profile | (1) |
| section 7 steps `\langle1\rangle4`, `\langle1\rangle5` | ch-profile | steps `\langle1\rangle1`–`\langle1\rangle4` (limit (1), Abel fraction (2), ordinary fraction, quantiles (3)) |
| sections 9, 10 | ch-open | statement |
| section 8 (checks) | ch-plateau | remark `Check` |
| section 8 item 4 (order of limits) | ch-profile | remark `Comparison with the strong-disorder window; the scale` |
| REVIEW27b section (f) (finite-distance computation) | ch-profile | remark `Finite distances` |
