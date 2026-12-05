# Rename table for prefix v (REPORT20, referee REVIEW20)

All nodes of this prefix concern the Gaussian nearest-neighbour chain on the integers (the "chain" of the dictionary),
not the square lattice. `\widetilde H=\operatorname{diag}(v)-hA` on `\ell^2(\mathbb Z)` or on an interval of it, `h=J/\sigma`,
energies and widths in `\sigma`-units, times `T` in physical units (`JT=h\sigma T`). The chain notation of prefix `u` is kept:
`\Gamma(\vartheta)` the tilted Bessel matrix of `g-clt` (the report's `\Gamma(t)`), `\Lambda`, `\mathsf b=2Mh\Lambda`,
`\zeta=h^2`, `Z_h=K_0(h^2)`, `v_h=(\log\Lambda)''(0)`, `s_h=2\sqrt{v_h}`. The Euler `\Gamma` of `c_s` is written
`\operatorname{Gam}` (the Euler gamma function) and never `\Gamma`; Euler's constant is `\gamma_{\mathrm E}`.
The report's section 2 ("Notation") says: graph = integer line, `Q_d` on the right half-line `n\ge d`; `S=\sigma T`
(not used: the node files write `\sigma T`, since `S_j` is the radial log amplitude); `\lambda_E` is the angular
eigenvalue at the critical tilt (renamed `\mu_E`, as in prefix `u`, since `\lambda(\tau)` is reserved); `n` a landing, `m=n-1`.
The letters below that the referee's list of accepted statements prints (`b,\gamma,C_*,u_*,R_*,K,G,a_*,U,B,D,s,c_s,a_s,u_h,b_0,V,V_1,k_0`,
and `\epsilon,A_0,J_0,c,L_0,C,X_0,d_0`) are treated one by one; the value of every constant is unchanged.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `b=2\sqrt{2h/\sqrt{2\pi}}` (section 4 step 1) | `\mathsf b_\flat` | explicit bound `\lVert B\rVert\le\mathsf b_\flat<1` for `h\le1/16` | `\mathsf b` is the chain base `2Mh\Lambda` of `u-transfer`; `b_j` is a mark |
| `\beta=\lVert B_g\rVert=2Mh\Lambda(0)` (section 6 step 6) | `\mathsf b` | the chain base | it is the base of `u-transfer` (c) |
| `\gamma=\min(1/4,h\rho(1+h)/2)` | `\gamma_\flat` | lower constant for `\mu_E` at `\lvert E\rvert\le1`; geometric rate | `\gamma` is the dictionary's Fermi energy; also Euler's constant `\gamma_{\mathrm E}` and the path `\gamma` of `s-remainder` |
| `\gamma_{\rm E}` | `\gamma_{\mathrm E}` | Euler's constant | kept |
| `\Gamma` in `c_s=2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi` | `\operatorname{Gam}` | Euler gamma function | `\Gamma` is the Bessel matrix of the chain |
| `\Gamma(t)`, `\Gamma_*,\Gamma_1,\Gamma_2` | `\Gamma(\vartheta)`, `\Gamma_\ast,\Gamma_1,\Gamma_2` | tilted Bessel matrix of `g-clt` and its value, first, second derivative at 0 | `t` is time; `\vartheta` as in prefix `u` |
| `t` (tilt) | `\vartheta` | tilt | `t` is time |
| `u` (real part of imaginary tilt, section 6.5) | `\varsigma` | `\vartheta=\mathrm i\varsigma` | as in prefix `u`; `u_h,u_*` are constants |
| `\Lambda(0)=\lambda` (section 6.3) | `\Lambda_0` | `\Lambda(0)` | `\lambda(\tau)` is reserved |
| `\lambda_E`, `\lambda_0` | `\mu_E`, `\mu_0` | spectral radius of the angular operator `K_E` at the critical tilt, at energy `E`, at energy `0` | `\lambda(\tau)` reserved; as in prefix `u` |
| `\mu` (angular probability measure `d\theta/\pi`) | `\mathfrak m` | `\dd\mathfrak m=\dd\theta/\pi`, `\mathfrak m(\mathfrak I)=1/6` | `\mu_E` is the eigenvalue |
| `A(a)(p,q)=(ap-q,p)` | `\mathsf A(a)` | angular step matrix | `A` is the adjacency matrix |
| `L=\lVert A(a)e_\theta\rVert`, `L_{12}`, `L_{\rm prod}` | `\mathsf L`, `\mathsf L_{12}`, `\mathsf L_{\rm prod}` | radial stretch | `L` is a box half-width (and the lead length in `v-marks`) |
| `K` (energy cutoff) | `\mathsf K` | `\mathsf K\ge1` in `v-bridge`; `\mathsf K=1+2hR_*` in `v-marks` | `K_E`, `K_\nu`, `K_0` are an operator and Bessel functions |
| `K_E` | `K_E` | angular transfer operator at critical tilt, `K_Ef(\theta)=\E_vf(\theta')/\mathsf L` | kept (local) |
| `G=6\log 202` | `\mathfrak g` | height bound of the restricted six-step kernel | `G` is the resolvent |
| `U=1+100(1+h)^6\sum\dots` | `\mathsf U` | upper density bound | `U_d` reserved; `U_i` is the inversion |
| `B=10^6(1+e^{6G}+U+1/a_*)^{20}`, `\delta=1/B` | `\mathsf B`, `\delta=1/\mathsf B` | constant of (1) | `B` is the compact operator of `u-transfer` |
| `D=\exp(B^{100})` | `\mathsf D` | constant of (1) | `D_i(z)` determinants, `D_m` range, `D_g` convolution |
| `D_m=\max_jS_j-\min_jS_j` | `\operatorname{rg}_m` | range of `S_0,\dots,S_m` | `D` |
| `D_g` (convolution with `he^{-h^2x^2}/\sqrt\pi`) | `\mathcal N` | Gaussian convolution of variance `1/(2h^2)` | as in `u-transfer` |
| `U_i`, `V_E` | `\mathcal I`, `\mathcal R_E` | inversion `f(x)\mapsto f(1/x)/\lvert x\rvert`, reflection `f(x)\mapsto f(-E/h-x)` | as in `u-transfer` |
| `B_g=D_gU_iD_g` | `\mathcal B=\mathcal N\mathcal I\mathcal N` | the operator `B` of `u-transfer` | `B` is a constant here |
| `B'=B_g/\beta` | `\mathcal B'=\mathcal B/\mathsf b` | normalised | follows |
| `\varphi`, `m_*` | `\varphi`, `m_\ast` | top eigenfunction of `\mathcal B`, `\lVert\mathcal B(I-\lvert\varphi\rangle\langle\varphi\rvert)\rVert/\mathsf b` | kept |
| `Q=I-\lvert\varphi\rangle\langle\varphi\rvert`, `s=\lVert QV_E\varphi\rVert` | `\mathcal Q`, `\mathsf s_E` | projection, the norm | `Q_d` reserved; `s=1/2` is the fractional-moment exponent |
| `P` (stochastic angular step), `P_t` | `\mathcal S`, `\mathcal S_\vartheta` | stochastic step, tilted by `e^{\vartheta\log\mathsf L}` | `P_R` reserved, `\mathcal P` is a projection |
| `P_{iu}` | `\mathcal S_{\mathrm i\varsigma}` | imaginary tilt | |
| `\Pi` (stationary mean map) | `\mathcal M` | `\mathcal Mf=\int f\,\dd\pi_{\rm st}` | `\Pi` is the plateau |
| `P_1=1_{\lvert x\rvert\le1}` | `\mathcal P_1` | projection | `P_R` reserved |
| `P_*`, `P_*(A)` | `\Pi_\ast`, `\Pi(\mathcal E)` | finite-box plateau mass, at energies in the set `\mathcal E` and landings `\ge d` | `P` |
| `p_*=V^{-1}\gamma^dd^{-3/2}` | `\mathsf p_\ast=V^{-1}\gamma_\flat^dd^{-3/2}` | lower bound for `\Pi_\ast` | |
| `p_i`, `p_0=1` (real determinants, section 4.2) | `\check D_i`, `\check D_0=1` | normalised real determinants | as in prefix `u` (`p_i` is a pivot; `p_t` reserved) |
| `p_n^*(E;X)`, `p_n^A(E,\eta)` | `p^\ast_n(E;X)`, `p^{\mathrm A}_n(E,\eta)` | static and Abel energy densities of squared marks | kept (subscript `n` is a landing) |
| `p_i=e^{2S_i}/\sum e^{2S_k}`, `A_i=\sum_{k<i}p_k` (section 3.4) | `\varpi_i`, `\Sigma_i` | normalised squared radii, partial sums | `p`, `A` |
| `R_i=(p_i^2+p_{i-1}^2)^{1/2}`, `S_j=\log(R_{j+1}/R_1)` | `R_i=(\check D_i^2+\check D_{i-1}^2)^{1/2}`, `S_j` | radial size, relative log amplitude | follows `p_i`; `S_j` kept (`S=\sigma T` is not used) |
| `\mathcal D=\sum_{i=0}^n\lvert D_i\rvert^2` | `\mathfrak D` | | as in prefix `u` |
| `H` (range threshold), `H_0` | `\mathcal H`, `\mathcal H_0` | range thresholds | `H` is the Hamiltonian; as in prefix `u` |
| `I=[\pi/6,\pi/3]` | `\mathfrak I` | angular interval of mass `1/6` | `I` is the identity; `\Theta_h` is asymptotic notation |
| `I_m(X)`, `I_m^{II}(X)` (open integrals) | `\mathcal O_m(X)`, `\mathcal O_m^{\rm II}(X)` | open angular integrals | `I_d(\eta)` is the Riccati integral |
| `J_l` (loop integral) | `\mathcal J_l` | | `J` is the hopping |
| `w(q)=(1-\lvert q\rvert)_+` | `\Omega(q)` | triangular terminal weight | `w` is the Riccati variable and the lead vector |
| `w` (corrector, section 3 step 3 and 6.5) | `\mathsf k` | corrector `\sum_{k\ge0}\mathcal S^{6k}m_1` | `w` |
| `\vartheta` (variance of the density `\propto e^{-\zeta\cosh2y}`, section 6.4) | `\mathsf w_h` | | `\vartheta` is the tilt here |
| `m_j` (moments of the signed difference, section 6.4) | `\mathsf m_j` | | `m=n-1` |
| `Z=K_0(\zeta)` | `Z_h` | soft step width | dictionary |
| `Z_n=k_0^{10}(n+1)^{60}e^{10H}` | `\mathsf Z_n` | width constant of 4.5 | `Z_h` |
| `T_z(a,w)` | `\mathsf T_z(a,w)` | terminal transfer | `\treepoly=\mathcal T` is reserved |
| `A_0=100(1+VV_1+V^2)(1+u_h)/(1-b)` | `\mathcal A_0` | | `A` is the adjacency matrix |
| `J_0=10^4V(1+\gamma^{-4})(1+h+1/h)` | `\mathcal J_0` | | `J` is the hopping |
| `a` (`=(v-E)/h`, section 3) | `a` | step coefficient | kept (local) |
| `b` as a boundary site (section 4 step 2) | not used | the node says "a boundary site" | `b` |
| `c`, `C`, `L_0`, `X_0`, `d_0`, `\epsilon`, `V`, `V_1`, `k_0`, `u_*`, `R_*`, `C_*`, `a_*`, `a_s`, `c_s`, `u_h` | same | explicit constants of the accepted statements | kept: the dictionary reserves `C_d`, `V_d`, `d`, `\xi` etc. only in the forms listed; each node defines them in its statement. `d_0` is a threshold in the distance `d`; `C_*`, `R_*`, `u_*`, `a_*` carry a subscript |
| `b_0=(1+4u_h)^4` | `\beta_0` | bound on the lead norms `\beta_l,\beta_r` | `b_j` is a mark |
| `s=1/2` (fractional-moment exponent) | `s` | | kept; in `v-marks` the report's `s=\lVert QV_E\varphi\rVert` is renamed `\mathsf s_E`; `s_h` is the profile scale |
| `K_\nu(\zeta)` Bessel, `K_E` operator, `\mathsf K` cutoff | | | three different objects, three notations |
| `\varepsilon` (tightness, section 6.5) | `\varepsilon` | | kept; `\epsilon` (crossing) is another letter |
| `L` (lead length, section 4 step 6) | `L` | | kept local to `v-marks` |
| `c_k=2^{k-1}(k-1)!/\sqrt{(2k)!}` | `c_k` | | as in `u-transfer` (b) |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3, the constants `G,a_*,U`, and (1) | v-bridge | v-bridge (1) |
| (2), (3), (4), (5) | v-bridge | v-bridge (2), (3), (4), (5) |
| (6), (7), (8) | v-marks | v-marks (1), (2), (3) |
| (9) | v-marks | v-marks (4) |
| (10), (11) | v-marks | v-marks (5), (6) |
| section 4 step 5 (the recovery factor `1-8\epsilon`) | v-marks | v-marks statement (e) |
| (12) | v-marks | v-marks (7) |
| (22), (23) | v-marks | v-marks (8), (9) |
| (13), (14), (15) | v-crossing | v-crossing (1), (2), (3) |
| (16) | v-crossing | v-crossing (4) |
| (17) | v-profile | v-profile (1); also named in v-riccati (3) |
| (17) (the sufficiency of) | v-riccati | v-riccati (3) |
| section 6 step 1, `T_z`, `I_d(\eta)` | v-riccati | v-riccati (1), (2) |
| (18) | v-curvature | v-curvature (1) |
| (19) | v-curvature | v-curvature (2) |
| (20) | v-curvature | v-curvature (3) |
| (21) | v-pinned | v-pinned (2) |
| section 6 step 3 first paragraph (the identification of the angular pressure) | v-pinned | v-pinned step `<1>1` |
| section 7, the tables | v-curvature | remark `Check` (the three values of `s_h` only) |
| section 8 item 3 | v-profile | remark `Why two-sided comparison with a bridge does not determine the range law` |
| section 9 | v-profile | remark `The author's subjective odds` |
