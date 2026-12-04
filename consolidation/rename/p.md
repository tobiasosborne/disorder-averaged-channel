# Rename table for prefix p (REPORT15, referee REVIEW15)

REPORT15 works in `sigma`-units: the operator is `\widetilde H=H/\sigma=\operatorname{diag}(v)-hA`, all gaps and energies
are divided by `\sigma`, and `s=\sigma t` or `s=\sigma T` is the scaled time or window (REPORT15 section 2). Letters used
locally and not reserved (for example `a`, `b`, `c`, `e`, `i`, `j`, `k`, `n`, `r`, `u`, `w`, `x`, `y`, `z`, `A_*`, `C_*`, `K`, `L`,
`N`, `S`, `\beta`, `\theta`, `\nu`) keep the report's meaning inside each node; each node defines them in its statement.
`U_h` (constant of `h-spatial` (c)) and `\Gamma_h`-type constants follow `h-spatial` and `h-certificate`, which use the same letters.
The report's `e_j,u_j` (eigenvalues and real unit eigenvectors of `\widetilde H`, not of `H`) are kept: the dictionary's `(E_j,u_j)` are
for `H`, and the node says which operator is meant.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `f`, `f_x`, `f_{xa}` (density of the averaged signed gap measure off zero) | `\psi_{xa}`, `\psi_x`, `\psi` | `L^1` density of `\mathcal D_{xa}` off zero (in `p-open`, `p-moments`: of the escape measure, `\psi_{h,R}`) | the dictionary's `f_d`, `f_d(T)` is the plateau fraction |
| `f_{h,R}` | `\psi_{h,R}` | off-zero density of the escape gap measure | same |
| `\lambda_{xa}` (REVIEW15 section 3) | `\omega_{xa}` | signed measure `\langle\delta_x,\Sp_{(\cdot)}\delta_a\rangle` | `\lambda(\tau)` is reserved |
| `b(s)=1+\log(2s)` | `\mathfrak b(s)` | logarithmic factor of the window estimate | the dictionary writes `b_j` for the mark and `\base=b_\ast` |
| `H_m` | `W_m` | window constant `12[8h\sqrt{U_h}+2Mm^{3/4}D_h]` | `H` is the Hamiltonian |
| `V(s)` | `\mathcal V(s)` | spacing-exception cost in display (7) | `V_d(\tau)` is reserved |
| `Z(s)` | `\mathcal Z(s)` | total error of display (8) | `Z_h` is the soft step width |
| `\eta=k(n)/(8(nN)^2)` | `\varepsilon` | gradient threshold | the dictionary uses `\eta` for the Abel width |
| `G=\lVert\nabla_vg\rVert_2` | `\mathcal G` | gradient norm of a gap | `G(z)` is the resolvent |
| `B` (block `B` with `\lVert B\rVert\le4h`, section 3 step 4 and step 5) | `\Xi` | hopping block between the retained set `S` and the exterior | `B_R` is the square of radius `R` |
| `B_0` (section 4 step 5) | `\mathcal B_0` | constant `\sqrt{n_0}+16D_0+2C_*+1872M^2/h^2` | same |
| `B_k` (section 6 step 3) | `\mathcal B_k` | finite-sum approximation of the escape | same |
| `D=4h^d\ell^{d-1}` (section 6) | `\Lambda_d` | normalization of the escape | `D_a`, `D_h`, `D_0` are other constants of the report |
| `p(r_b)` (the monic quadratic of section 3 step 3) | `\wp(r_b)` | the monic polynomial in `r_b` | `p` is the exponent of the `L^p` bound and `p_t` is the population |
| `\mathsf P_I` (section 5 step 1) | `\Sp_I` | spectral projection | dictionary macro |
| `\gamma_{\rm E}` | `\gamma_{\mathrm E}` | Euler's constant | notation only |
| `J_S=S\setminus\{a\}` (section 3 step 4, REVIEW15 section 2) | `S^\circ` | the retained set without the launch site | `J` is the hopping (added at audit) |
| `A_l(x),B_l(x)` (section 3 step 7) | `\alpha_l(x),\beta_l(x)` | affine coefficients of the characteristic equations in the site variable | `A` is the adjacency matrix (added at audit) |
| `F(E)=\sum_lc_l/(a_l-E)` (section 3 step 5); the vector field `F=\nabla g/G^2` (section 5 step 3); the set of `m` sites `F` (introduced by the node in `p-window` for the report's unnamed `m`-site projection) | `\mathcal F` | each a local object | `F` is the bridge-range law (added at audit) |
| `A_*`, `z_j`, `k(n)`, `C_*`, `D_a` | same | constants and the two-neighbourhood `D_a=\{i:\abs{i-a}_1\le2\}\cap\Lambda` of (1) | kept; `k(n)` is a function of `n`, not the dictionary's `k_d` |
| `s_0`, `a_h`, `c`, `\nu`, `\theta`, `S_h`, `U_h`, `D_h`, `D_0`, `L`, `N`, `n_0`, `\beta`, `q`, `p` | same | constants of sections 4 and 5 | kept; defined in each statement |
| `\mathcal R_a`, `\mathcal D_{xa}`, `\mu_a` | same | gap pushforward of `\E[\mu_a\otimes\mu_a]`, signed gap measure of a landing, spectral probability of `\delta_a` | kept; `R` in the dictionary is a roman letter, `\mathcal R` is another symbol |
| `\mathcal E_R` (REVIEW15 section 7) | `\mathcal E_R` | `\delta_0-\sum_{x\in B_R}\mathcal D_{xo}`, the escape measure | kept |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| REPORT15 section 3 statement, (1) | p-gap-measure | (1) |
| REPORT15 (2) | p-gap-measure | (2) |
| REPORT15 (3) | p-gap-measure | (3) |
| REPORT15 section 3 steps 1 to 8 | p-gap-measure | steps `\langle1\rangle1` to `\langle1\rangle8` (steps 7 and 8 of the node include the referee's repair of REVIEW15 sections 2 and 3) |
| REPORT15 section 3 step 8, last paragraph (signed landing, atom, Riemann--Lebesgue, escape) | p-pointwise | (1), steps `\langle1\rangle1` to `\langle1\rangle5` |
| REPORT15 section 4 statement, (4), (5) | p-window | (1), (2) |
| REPORT15 section 4 steps 1 to 5 | p-window | steps `\langle1\rangle1` to `\langle1\rangle5` |
| REPORT15 section 5 statement, (6) to (8) | p-rate | (1) to (3) |
| REPORT15 (9), (10) | p-rate | (4), (5) |
| REPORT15 section 5 steps 1 to 5 | p-rate | steps `\langle1\rangle1` to `\langle1\rangle5` |
| REPORT15 section 6, (11), (12) | p-single-time | (1), (2) |
| REPORT15 section 6 steps 1 to 3 | p-single-time | steps `\langle1\rangle1` to `\langle1\rangle3` |
| REPORT15 section 7 statement, (13), (14) | p-moments | (2), (3) (hypothesis (2), conclusion (3)) |
| REPORT15 (15) | p-moments | (1) |
| REPORT15 section 7 steps 1 to 3 | p-moments | steps `\langle1\rangle1` to `\langle1\rangle3` |
| REPORT15 section 7 step 4, section 9, section 10 | p-open | remarks and the two conjectures (a), (b) |
| REPORT15 section 8 checks 1 to 5 | the remark `Check.` of p-gap-measure (checks 1, 2, 5), p-window (check 4), p-single-time and p-moments (check 3) | not numbered |
