# Rename table for prefix jc (REPORT35, referee REVIEW35)

REPORT35 works in `sigma`-units (`\widetilde H=\operatorname{diag}(v)-hA`, energies divided by `sigma`; REVIEW35 line 1 states it), with
the notation of `r` (REPORT22: `\ell`, `\varsigma`, `b_\ast`, `m`, `\theta`, `c_-`, `C_+`, `\Upsilon_\ast`, `\tilde s`) and `sr` (REPORT28:
`I=[-2,2]`, `q_n`, `q^\infty_n`, `Q_n`, `L_n`, `v_n`, `n_0`, `n_1`, `R_b`, `b`), whose rename tables (`consolidation/rename/r.md`,
`sr.md`) are kept for every shared symbol. REPORT35's own table of departures (its section 2) is decided below. Letters that are not
reserved and are not listed keep the report's meaning inside each node; each node defines them in its statement.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `x=\log\ell` (REVIEW35 sections 1, 2, 4; the report writes `\log\ell` throughout) | `\varsigma=\log\ell` | logarithm of `\ell` | `x` is a site in the dictionary; as `r`, `sr` (`\varsigma`) |
| `H_*=4C_s(2m+3)^2e^{\theta(m+1)}` | `\Upsilon_\ast` | bound of the weighted susceptibility | `H` is the Hamiltonian; as `r-upper` (`\Upsilon_\ast`), `sr-window` (`\Upsilon`) |
| `s'=1-\ell^{-1}` (section 2) | `\tilde s=1-\ell^{-1}` | auxiliary exponent of the short path | as `r` (`\tilde s`); the report says `s'` is distinct from the quarter exponent of `sr-quarter` |
| `C_s=4\ell^2`, `s=1-\ell^{-2}`, `m=\lfloor\ell/40\rfloor`, `j_1=\lfloor\ell/(100\log\ell)\rfloor`, `\theta=-\log b_*-(11/2)\log\ell/(m+2)`, `\theta_0=-\log b_*+12\log\ell/\ell`, `C_*` | `C_s`, `s`, `m`, `j_1`, `\theta`, `\theta_0`, `C_\ast` | block parameters, endpoints and prefactor of the wider block | kept (`b_*` is written `\base`). `\theta` is the lower endpoint of `r-upper` with `20\varsigma/(m+2)` replaced by `(11/2)\varsigma/(m+2)`; `\theta_0` is the upper endpoint of `r-enclosure` (d) (`\vartheta_0` of `sr-window`). `m` here is `\lfloor\ell/40\rfloor`, not `\lfloor\ell/1024\rfloor` of `r-upper`; each node says so |
| `\Theta=-\log b_*+20\log\ell/\ell` | `\Theta` | exponent used outside `J_h` | kept (`\vartheta` of `sr-window` is the same number; the node keeps the report's capital) |
| `e_h`, `J_h`, `\delta_h`, `C^\dagger`, `D_{\rm tail}`, `n_J` (section 3.1) | same | the narrower energy window and its thresholds | kept; `\delta_h=\Theta-\theta_0=8\log\ell/\ell` (REVIEW35 line 100); `\delta_h` is not the `\delta` of `sr-window` |
| `\Delta_h` | `\Delta_h` | width `\theta_0-\theta` | kept; local |
| `g_{\rm f}`, `D=\ell+\log(4\ell)`, `L=\ell-\log\ell` (section 3.1 step 1) | `g_{\rm f}`, `D`, `L` | free coordinate bound, image cutoff and log range of the pair test | kept; local to `jc-window`. `D` is a deleted graph in `jc-coupling`; the two do not meet. `L` is a log range here, not a radius |
| `D_*=\ell(m+1)`, `K=e^{-4D_*}`, `u=K^4` (section 3 step 1) | same | scales of the exponent switch | kept; the isolation scale of `r-switch` (rename table `r.md`) |
| `e_0`, `e=h^{1/2}`, `\Delta_i` (section 3 step 3) | same | normalised Schur error, uniform error, restoring scales | kept; local to `jc-enclosure`; `\Delta_i` is not `\Delta_h` |
| `B_i=hA_{D,u_i}`, `g=h+B_1^TG_DB_2`, `D=\Gamma\setminus\{u_1,u_2\}` (section 4) | `B_i`, `g`, `D` | adjacent-port data of `sr-resampling` | kept (rename table `sr.md`) |
| `P=\det(X+b_0\mathbf1^T)`, `D_0=\det X` (section 4 step 1) | `\mathcal P`, `\mathfrak d_0` | numerator and denominator determinants of `g/h` | `P` is the escape probability (reserved, `P_R`); `D` is the deleted graph |
| `b_0` (section 4 step 1: right-hand side) | `\beta_0` | right-hand side vector `(B_2)_{N_1}-C^TG_{F_0}(B_2)_{F_0}` | `b_0` is a transfer constant in `r` and `b` the multiplicity; `\beta` carries no other meaning in `jc-coupling` |
| `C=-hA_{F_0,N_1}` (section 4 step 1: a matrix) | `\mathsf C=-hA_{F_0,N_1}` | coupling of the first layer to the rest of the deletion | `C` is a constant (`C`, `C_\ast`, `C_s`) in the neighbouring nodes |
| `X=\operatorname{diag}(v_{N_1})-K`, `K=EI+hA_{N_1}+C^TG_{F_0}C`, `N_1`, `F_0`, `k=\abs{N_1}` | `X`, `K`, `N_1`, `F_0`, `k` | local Schur data | kept; `K` is the Schur matrix here (the isolation scale `K=e^{-4D_*}` of `jc-enclosure` is another local `K`; the two do not meet); `k\le3` |
| `D_{\rm loc}` | `D_{\rm loc}` | mean conditional relative entropy of the three fresh sites | kept |
| `W_{\rm mark}`, `Z`, `\mu`, `\alpha`; `A`, `B` (display (4.3)) | `W_{\rm mark}`, `Z`, `\mu`, `\alpha`; `\mathsf A`, `\mathsf B` | weight, its integral, the normalised measure, the exponent; the constants of the open pair of inequalities | `A` is the adjacency matrix in the same node (`hA_{D,u_i}`, `hA_{N_1}`) and reserved (audit, class C); local to `jc-coupling` and `jc-open` |
| `F_0=D\setminus N_1` (section 4 step 1) | `\mathsf F_0` | the sites of the deleted graph that are not neighbours of the first port | `F` is reserved (audit, class C); as `q.md` |
| `t` (path length of a sea path, section 3 step 2; threshold of the small ball and moment exponent, section 4) | `t` | local; not renamed | `t` without subscript is reserved (time); the report and the referee use it for a number of sites, a threshold and an exponent. Left as in the sources; the node says so in a remark. For the owner (audit, Unresolved) |
| `A=24/25` (REVIEW35 section 1, sea allowance `e^{A\ell}`) | `\mathsf a` (only in the remark `Referee's audit` of `jc-enclosure`) | exponent `24/25` of the sea prefactor | `A` is the adjacency matrix (audit, class C); the statement and proof write `24/25` |
| `P_R` (REVIEW35 section 5 step 3: right parity matrix) | `\Sigma_R` (only in the remark of `jc-column`) | diagonal parity signs of the right piece | `P_R` is reserved (escape probability) (audit, class C) |
| `m'=n-1` (section 5 step 1) | `m'=n-1` | length of the outer blocks | kept; local |
| `\lambda=1+2\cos(\pi/n)` (REVIEW35 section 4, steps 1 to 2; the report writes the expression) | `\lambda` | detuning in units of `h` of the outer blocks | the referee's letter; `\lambda(\tau)` of the dictionary is a different object in other nodes, and it does not meet it here; the node says so |
| `\beta=\sin(\pi/n)/\sqrt n` (section 5 step 1) | `\varrho=\sin(\pi/n)/\sqrt n` | normalised absolute amplitude of the selected mode at an end corner | `\beta_\ast` of `r` is a Schur shift and `\beta_0` is used above for a vector; `\varrho` is a free letter |
| `d_{\det}`, `H_b`, `A_b` (section 5 step 3) | `d_{\det}`, `\Omega_b`, `\mathcal A_b` | determinant floor, row-sum norm bound, inverse-norm bound | `H` is the Hamiltonian and `A` the adjacency matrix |
| `u_*`, `p_0`, `\delta`, `\epsilon`, `b` (section 5 step 5) | `u_\ast`, `p_0`, `\delta`, `\epsilon`, `b` | the lower mean of the tilted weight, the target, the box radius, the threshold, the bound on the fresh variables | kept; local to `jc-rectangle` (`b` is the bound on the four fresh variables there, not a multiplicity; `u_\ast` is a number, not a site) |
| `v_c` (section 5 step 4), `c_L,c_R`, `s_c` | `v_c`, `c_L`, `c_R`, `s_c` | potential at a surviving seam site, the surviving sites, its amplitude | kept; in step 4 `s_c` is an amplitude; in `jc-column` `s_c` is the scalar mean of the column (as the report) |
| `t_j`, `K_{\rm col}u_j=t_ju_j` (section 6) | `\omega_j` | eigenvalues of `K_{\rm col}` | `t_i` is the pivot exponent (reserved, a subscripted `t_i` is never anything else) |
| `\xi_l=\rho(4h)6^{-4l}[h\rho(6h)]^{(l+1)^2-1}/5` (section 6 step 4) | `\Xi_l` | lower bound for `a_1` | `\xi` is reserved (`\xi=\tau/\sqrt d`) |
| `l` (side length of a square, section 6 step 4) | `l` | integer side length in bonds | kept (Latin `l`, not `\ell`; `l_x` of the dictionary is a residence time, which this node does not use) |
| `a_j`, `a`, `S`, `u` (section 6) | same | energy-zero density between extreme corners; source site; detector set; common vertex | kept; `a_j` has an integer subscript here and is not the Abel rate |
| `v` (section 7: `v\in\mathbb N`, `v\ge2^jk`) | `v` | a length | kept as in `sr-criterion`; the potential `v_x` always carries a site subscript |
| `H`, `j_0`, `\delta=\lVert j_0\log_23\rVert` (section 7 step 2) | `H_1`, `j_1`, `\epsilon` | pigeonhole parameters | as `sr-criterion` (`H` is the Hamiltonian; the report's exponent of `3` is `c`) |
| `\mathcal D(k)`, `U(n)`, `C`, `\alpha`, `n_*` (section 7) | same | cost, error function | kept; local to `jc-criterion` |
| `D_{\rm g}=W(2W+1)`, `k`, `l`, `k_s`, `c_J`, `D_0`, `K_0`, `D_{\rm c}`, `\mathsf A_1`, `C_2`, `R_s`, `V` (sections 9 and 10, strip remark) | same | constants of the printed proof of `q-rate` and `sr-width` | kept; the notation is that of `q-rate`, `sr-width`; `k` and `l` here are the numbers of columns of a word and of a block, not the `k` and `l` of `jc-column` |
| `\mathbb E`, `\mathbf 1`, `\mathbb P` | `\E`, `\one`, `\Prob` | | macros |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3 statement (`Q_d\le C_*(1+\sqrt d)e^{-\theta d}`), summary item 1 | `jc-enclosure` | (1); the enclosure is (2); the width (3.3) is (3) |
| (3.1), (3.2), section 3 steps 1 to 5 | `jc-enclosure` | (4) [=(3.1)], (5) [=(3.2)] |
| (3.3) | `jc-enclosure` | (3) |
| (3.4), section 3 step 6 | `jc-window` | (1) |
| section 3.1 statement and steps 1 to 3 | `jc-window` | (2) [the two retained fractions], (3) [the mass outside `J_h`, REVIEW35 section 2 step 2], (4) [the relative loss, section 3.1 step 3] |
| (4.1) | `jc-coupling` | (2) |
| (4.2) | `jc-coupling` | (3) |
| (4.3) | `jc-coupling` | (4) (the two inequalities, labelled hypotheses, not proved) |
| the small-ball bound `P(\abs g\le ht)\le100t^{1/16}` (summary item 2, section 4 step 2) | `jc-coupling` | (1) |
| section 5, steps 1 to 5 | `jc-rectangle` | (1) [`d_{\det}`, `\Omega_b`, `\mathcal A_b`], (2) [`u_\ast`], (3) [`b`, `\delta`] |
| (6.1) | `jc-column` | (1) |
| (6.2) | `jc-column` | (4) (inside the proof); (2) is the product bound at the shared vertex |
| section 6 step 4, the rate on the chain of squares | `jc-column` | (3) [`\Xi_l`] |
| (7.1) | `jc-criterion` | (2) (the hypothesis, not proved) and (1) (`\mathcal D(k)`) |
| (7.2) | `jc-criterion` | (3) |
| sections 9 and 10, summary item 6 | `jc-open` | items (1) to (4) |
