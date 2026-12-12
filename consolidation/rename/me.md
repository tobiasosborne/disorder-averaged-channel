# Rename table for prefix me (REPORT58 sections 1 to 3, referee REVIEW58)

Nodes: `me-spectral` (A1, section 1A), `me-gap` (A2, section 2A), `me-moments` (A3, section 2B), `me-certificate`
(A4, sections 3A to 3C). All nodes concern the lattice in a magnetic field of the dictionary section "The lattice in a
magnetic field": `K_\phi=H_\phi/J=K_{\phi,0}+\lambda V`, `K_{\phi,0}=-A_\phi`, `V=\operatorname{diag}(v)`, `\lambda=\sigma/J`
(no argument), `u=Jt`, `v_x` independent standard Gaussians, `M=(2\pi)^{-1/2}`, in **units of `J`** (energies in units
of `J`, `G=(K-z)^{-1}`). Each node says in its statement that it drops the index `\phi` on `K` and writes `K_0` for
`K_{\phi,0}`. Report letters not listed are the report's and local to the node that uses them. REPORT58 section 1 has a
table of departures from the dictionary; each of its rows is decided here.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `H, A, \widetilde H` with Peierls phases; `K=H/J=K_0+\lambda V`, `K_0=-A_\phi` | `K=K_\phi` (index dropped, said in the statements), `K_0=K_{\phi,0}=-A_\phi` | the Hamiltonian in units of `J` and the clean operator | the dictionary reserves `A,H` for the lattice without field and names `K_\phi,K_{\phi,0}` |
| `\mathsf P_I`, `P_\gamma`, `P_{\rm pp}`, `\mathsf P_{\{E\}}` | `\Sp_I`, `\Sp_\gamma`, `\Sp_{\rm pp}`, `\Sp_{\{E\}}` | spectral projections of `K` | report writes `P_\gamma`, `P_I` for projections in 2B; `P` is the escape probability `P_R`; `\Sp` is the macro for spectral projections. `\Sp_\gamma` is `\Sp_{(-\infty,\gamma)}` (REVIEW58 section 3 remark 4, said in `me-moments`) |
| `\mathcal T(B)=\E B_{oo}` | `\mathcal T(B)=\E B_{oo}` | trace per site | kept: it is the dictionary's own notation for the magnetic nodes (`me-spectral`); typeset `\mathcal T`, not the macro `\treepoly` |
| `M=(2\pi)^{-1/2}`, `\rho(v)=Me^{-v^2/2}` | same | Gaussian density | same as the dictionary |
| `h=1/\lambda` (section 8 only) | not used in `me` | | |
| `b_*` in (2.4) | `\beta_*` | the constant of hypothesis (2.4): `\E\abs{D_xG_{xy}}^s\le\beta_*\E\abs{G_{xy}}^s` | `b_*=4Mh\ell` is reserved (`\base`) |
| `A_0=23/8`, `A'\ge A_0` | `\Gamma_0=23/8`, `\Gamma'\ge\Gamma_0` | the clipping level in units of `\lambda`, and a general level | `A_0=A` is the adjacency at zero flux (dictionary, "Hopping with field"); `A` is reserved |
| `A'` in the definition `A'=\cdots/\lambda` of 3A step 3 | `\Gamma'` | same | same |
| `D_0\ge\lVert K_0\rVert` | `\mathsf D_0` | norm bound of the clean operator (`4` in 2A, `2.733` in 3A) | `D_R(I)` of the dictionary; `D_x=\lambda v_x-V_c(x)` is kept for the residual diagonal (subscript a site) |
| `D_x`, `D_{z_0}`, `D_{a'}` | same | residual diagonal `\lambda v_x-V_c(x)` | kept (local; subscripts are sites) |
| `\mathsf B_r(x,x')=(r(x)-r(x'))K_0(x,x')` (the report writes `B_r`) | `\mathsf B_r` | the matrix of 2A step 2 | `B_R` is the square, `B` the constant of (2.1) |
| `B` (constant of (2.1), `16000/\delta^2`) | `B` | the bound of the fractional moment | kept (REVIEW58 A2 to A4 use it); `B_R` stays the square |
| `K_c`, `K_{\rm av}`, `V_c`, `G_c` | same | upper bound of (2.3), its averaged version, clipped potential, clipped resolvent | kept (local; subscripts `c`, `av` are labels) |
| `U_x` (3A step 2) | `\mathsf U_x` | the budget `u_x+\sum L_4(u_y)` at a low site | `U_d` is reserved (dictionary) |
| `u_x=b^2-(.2v_x)^2`, `L_m(u)` (3A step 2) | `\nu_x=b^2-(.2v_x)^2`, `L_m(\nu)` | the site budget at a low site, and the argument of `L_m` | `u=Jt` is the time in `J` units |
| `u_E(x)`, `u_j(x)` (eigenvector components, 2B step 4) | `\psi_E(x)` | components of the normalised eigenvector | `u` is time |
| `R'_{z_0}` (3A step 2, used in 3A steps 3 and 4 and in 3C) | `\varrho_{z_0}` | the sum of transfers at a high site `z_0` | `R` is reserved (`R=d-1`) |
| `F'=\abs{D_{a'}G_{a'y'}}^s` (3C step 3) | `\mathcal F'` | the weight whose tilt is used | `F` is reserved |
| `V'=8N` (3B step 3) | `N'=8N` | the grid bound in `v` | `V=\operatorname{diag}(v)` and `V_d` are reserved |
| `T_{3e_j}` (ordinary translations, 3A step 1) | `\mathsf T_{3e_j}` | translation by `\pm3e_j` | `T` is reserved (window) |
| `a'+ib'` for the pole `z'` in 3B step 1 and the `a'` of 3B steps 2 to 3 | `\mathsf a'+\ii\mathsf b'` | real and imaginary part of the pole `z'` in the tail estimates | the same letter `a'` is the site of the residual in 3C step 3; the node `me-certificate` holds both, so the pole is written `\mathsf a'` |
| `p(E)=E^3-6E` | `p(E)` | the band polynomial of the clean operator at `\alpha=\pm1/3` | kept; it has an argument and no subscript `t`, so it is not `p_t`; local to `me-certificate` |
| `r_*=\lambda_*/.2`, `a=.149`, `b=.575`, `q_0`, `N_0`, `g`, `k`, `s`, `w`, `\epsilon` | same | constants of the proofs | kept (local to `me-gap`, `me-certificate`); in `me-certificate` `r_*` is a number, not a radius |
| `L_0`, `S_0`, `b_0`, `\Delta`, `\gamma` | same | clean data at `\alpha=\pm1/3` | kept; `\gamma` is the lower cut `-(1+\sqrt3)/2` |
| `w_y(z)`, `\zeta(z)`, `b_y` (2B step 2) | same | Schur data of site `y` | kept (local to `me-moments`); `w_y` is a vector, `w` the decay rate |
| `\omega_{xy}`, `\mu_y` | same | dictionary symbols | |
| `\mathbf1`, `|\cdot|_1,|\cdot|_\infty` | same | | |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 1 notation table, section 1 text, 1A | me-spectral | statement (1) (the definition of `D_R(I)`); the display of 1A step 2 with the formulas for `\Pi_{xo}`, `P_R(\infty)`, `\sum_x\Pi_{xo}` is not numbered |
| 2A displays `\lambda_g`, (2.1), (2.2), (2.3), (2.4) | me-gap | (1), (2), (3), (4), (5) (in the order of appearance) |
| 2A step 4 and the first step of REPORT58 6B (outer cuts at distance one) | me-gap | step `\langle1\rangle4` and step `\langle1\rangle5` |
| 2B displays (2.5), (2.6) | me-moments | (2), (3); the fractional-moment bound used as hypothesis is (1) |
| 2B step 2 sub-steps `\langle2\rangle1`-`\langle2\rangle3` | me-moments | `\langle2\rangle1`-`\langle2\rangle3` under `\langle1\rangle2` |
| 3A statement, table of `\lambda_*` | me-certificate | remark *Superseded rows* (the statement is A4 of REVIEW58, whose rows are those of 3C) |
| 3A steps 1 to 4 (with sub-steps) | me-certificate | steps `\langle1\rangle1` to `\langle1\rangle4` |
| 3B steps 1 to 4 (with sub-step `\langle2\rangle1`) | me-certificate | steps `\langle1\rangle5` to `\langle1\rangle8` |
| 3C steps 1 to 4 (with sub-steps) | me-certificate | steps `\langle1\rangle9` to `\langle1\rangle12` |
| the tail list of 3B | me-certificate | (1) (in the statement) |
| displays (3.1), (3.2), (3.3), (3.4), (3.5) | me-certificate | (2), (3), (4), (5), (6) |
| the table of 3C | me-certificate | the table of the statement (not numbered) |
| (2.1)-(2.4) as cited in section 3 | me-certificate | cited as `\nref{me-gap}` (2), (3), (4), (5) |

In `me-certificate` every cross-reference of the report to a step of 3A, 3B, 3C is rewritten as the step number of this
table; the report's label is kept in the claim of the step as `[3A.k]`, `[3B.k]`, `[3C.k]`.
