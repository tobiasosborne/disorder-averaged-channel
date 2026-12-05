# Rename table for prefix o (REPORT24, referee REVIEW24)

REPORT24 continues the setting, notation and numbering of `x-pl-ko` (physical units, `H=-JA+\sigma\operatorname{diag}(v)`,
`h=J/\sigma`, `a=Jt`, `b=\sigma^2t^2`, `\kappa=(1-\mu)\sigma^2 t`, `\nu=\kappa t=(1-\mu)\sigma^2t^2`). The node files use the
notation of `x-pl-ko`; where REPORT24 writes a plain letter that `x-pl-ko` writes in calligraphic or sans-serif
type, the node follows `x-pl-ko`. Letters used locally and not reserved (for example `a`, `b`, `c`, `e`, `f`, `g`, `j`, `k`,
`l`, `m`, `n`, `p`, `r`, `u`, `w`, `x`, `y`, `z`, `\alpha`, `\delta`, `\epsilon`, `\zeta`, `\eta`, `\theta`, `\nu`, `\phi`) keep the report's
meaning inside a node; each node defines them in its statement. `\Pi_V` (the sample population compression
`\mathcal P\mathcal D_V\mathcal P`, in the report and in `x-pl-ko`) is kept: its mean has the entries `\Pi_{xy}` of the dictionary (the
squared-modulus matrix of a sample, as in `x-pl-ko-open` (a)); the node says so. `D` alone is the degree bound, as in the report.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `F(\mu,t)`, `F_N` | `\mathcal F(\mu,t)`, `\mathcal F_N` | the interpolation family; the whole-mode compensation of the first `N` modes | `F` is the bridge-range law (reserved); `x-pl-ko` writes `\mathcal F` |
| `P`, `Q=I-P` (site pinching, projection on coherences) | `\mathcal P`, `\mathcal Q` | as in `x-pl-ko` | `x-pl-ko`; `P_R` is the escape probability |
| `U(s)` | `\mathcal U(s)` | conjugation by `\ee^{-\ii sH}` on Hilbert--Schmidt kernels | notation of the calligraphic maps of `x-pl-ko` |
| `D_0=1_{\{0\}}(\operatorname{ad}H)` | `\mathcal D_V` | invariant projection of `\mathcal U` (the `D_V` of `x-pl-ko` (c)) | `x-pl-ko`; `D` alone is a degree bound |
| `E_H(B)`, `E_H(\{E\})` | `\Sp_B`, `\Sp_{\{E\}}` | spectral projections of `H` | dictionary |
| `d_x`, `d_y` (matrix units `\lvert x\rangle\langle x\rvert`) | `\mathsf m_x`, `\mathsf m_y` | matrix units (diagonal Hilbert--Schmidt kernels) | `d` is the distance (reserved) |
| `\mathscr H=L^2(\Omega;\ell^2((\mathbb Z^2)^2))` | `\mathcal H` | joint (direct-integral) Hilbert space | script letters are not in the macro file |
| `\lvert C\rvert_2` (anchored-column norm) | `\lVert C\rVert_\sharp` | `\lVert C\rVert_\sharp^2=\E\sum_\varsigma\lVert C\delta_{(0,\varsigma)}\rVert^2` | not to be confused with the Hilbert--Schmidt norm `\lVert\cdot\rVert_2` |
| `r\in\mathbb Z^2` (displacement in the anchored norm) | `\varsigma` | displacement | `r=\sqrt\mu` is used in the same step |
| `C_T`, `C` (rotating pinching mean and its limit) | `\mathfrak C_T`, `\mathfrak C_\infty` | `T^{-1}\int_0^T\mathcal U(-s)\mathcal P\mathcal U(s)\,\dd s` and its strong limit | `C_d` and `C_m` are other constants |
| `B=\mathcal S_H-(\nu/t)Q` (section 3 step 1) | `\mathcal L_\flat` | generator compared at `t` and `t'` | `B` is the bridge generator of `x-pl-ko` |
| `B_t(u)`, `B_*` (section 3 step 4) | `\mathcal L_t(u)`, `\mathcal L_\infty` | the generator `-\nu[I-\mathcal U(-tu)\mathcal P\mathcal U(tu)]` and `-\nu(I-\mathfrak C_\infty)` | `B_\ast` is the averaged state in the dictionary |
| `W_t`, `A_t(u)` | `\mathcal W_t`, `\mathcal J_t(u)` | propagator of `\mathcal L_t`; the integrated difference `\int_0^u(\mathcal L_t(v)-\mathcal L_\infty)\dd v` | `A` is the adjacency |
| `\mathscr C` (mean-zero scalar subspace of `L^2(\Omega)`) | `\mathcal C_0` | mean-zero subspace | script letters |
| `T_i` (translation of the environment) | `\mathsf T_i` | translation by one positive coordinate step | `\mathcal T_{a_0}` (below) is the compression; `T` is the window |
| `G` (restriction of `\nabla_{k,i}=\ee^{\ii k_i}T_i-I` to `\mathcal C_0`) | `\mathsf Y` | centred gradient; `\mathsf Y_{k=0}` at `k=0` | `G(z)` is the resolvent |
| `h_k=(\ee^{\ii k_i}-1)_i` | `\beta_k` | the external gradient vector | `h=J/\sigma` is reserved |
| `R=I-G(z+G^*G)^{-1}G^*`, `R_0` | `\Theta`, `\Theta_0` | the resistance (positive contraction) and its static limit | `R` is the radius (reserved) |
| `D(z,k;q)`, `d(q)` | `\mathfrak D(z,k;\mathsf q)`, `\mathfrak d(\mathsf q)` | the effective tensor and the scalar diffusivity of the bond walk | `D` is the degree bound, `d` the distance |
| `q` (variance ratio `\mu\sigma^2/\kappa^2`) | `\mathsf q` | as in `x-pl-ko` (e) | `x-pl-ko` |
| `S(z,k)` (Fourier--Laplace transform of the annealed landing probability) | `\mathsf S(z,k)` | as in the report | `\mathcal S_H` is the Liouvillian |
| `v_j` (test vectors, section 4), `v` in `\langle v,u\rangle` | `\phi_j`, `\phi` | `\phi_0=ge`, `\phi_{j+1}=g\Theta g\phi_j` | `v_x` is the disorder (reserved) |
| `j=c(e+Gf)`, `u=gj` (section 4 step 3) | `\mathsf j`, `\mathsf u` | current and its multiple by the gap | local, to distinguish from the indices `j` and `u` |
| `\mathcal E_m` (remainder in (7)) | `\mathfrak r_m` | the remainder | `\mathcal E` is not used elsewhere, kept distinct from `E` (energy) |
| `C_m=2\cdot8^m\sqrt{(2m+1)!}` | `\mathsf C_m` | constant of the walk bound | `C_d` is reserved |
| `s` (positive Laplace parameter in section 5) | `a_0` | the shifted frequency of `x-pl-ko` (d); the report says so in its table | `x-pl-ko` |
| `T_s`, `\mathcal M_V(s)/s` | `\mathcal T_{a_0}`, `\mathcal M_V(a_0)/a_0` | compression and memory kernel | `x-pl-ko` (d), (f) |
| `K` (operator of the limiting form) | `\mathcal K_V` | `(\Pi_V|_{\mathsf S_V})^{-1}-I` | `x-pl-ko` writes `\mathcal K_V` |
| `S=(\ker\Pi_V)^\perp` (section 5), `P_S` | `\mathsf S_V`, `\mathsf E_V` | orthogonal complement of the kernel and its projection | `S` is a Fourier--Laplace transform in the walk node |
| `g` in (8) (test vector) | `\varphi` | population vector | `g` is the gap multiplication |
| `T=s^{-1}\log(8/\eta)` (section 5 step 3) | `T_\ast` | auxiliary time | `T` is the window |
| `M_0` (section 5 step 3) | `m_0` | cylinder radius `\lceil\max(8\ee JT_\ast,\log_2(64/\eta),1)\rceil` | `M` is reserved |
| `H_x`, `H_y` (section 5 step 4) | `H_{\mathrm I}`, `H_{\mathrm{II}}` | the two one-dimensional Hamiltonians | `x`, `y` are sites |
| `\Delta` (diagonal difference of a coordinate, section 5 step 5) | `\delta` | `2J` and `4J` | `\Delta` is the site pinching |
| `U_r`, `U_0`, `Y` (section 6) | `\mathsf U_{\mathrm r}`, `\mathsf U_0`, `\mathsf Y` | residual and static propagators, their difference | `U_d` is reserved |
| `B(s)` (section 6) | `\mathsf B(s)` | residual hopping minus static interaction-picture hopping | `B` is the bridge generator |
| `v_*=4b/(\pi^2N)` and `v` (variance of `Z`) | `w_\ast`, `w` | variance bound; variance | `v_x` is the disorder |
| `\xi_{x,n}` | `\omega_{x,n}` | independent standard Gaussians of the residual modes | `\xi` is reserved |
| `d_N(s)` | `\delta_N(s)` | `(2b/\pi^2)\sum_{n>N}\sin^2(n\pi s)/n^2` | `d` is the distance; `\delta` is free in that node |
| `c_n` (cosine coefficients) | `\mathsf c_n` | as in `x-pl-ko` (g) | `x-pl-ko` |
| `\epsilon` | `\varepsilon` | tolerance | notation |
| `\chi(s)` (occupation difference of a doubled path, section 6) | `q(s)` | as in `x-pl-ko` (g) | `x-pl-ko`; this `q` (italic) is not the variance ratio `\mathsf q` of `o-walk` |
| `M'` (residual cutoff, section 6 step 1) | `N'` | number of residual modes retained | `M` is reserved |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3, (1), (2), (3), (4) | `o-inner` | report (3) is node (1), report (1) is node (2), report (2) is node (3), report (4) is node (4) |
| section 4, (5), (6), (7) | `o-walk` | (1) [=(5)], (2) [=(6)], (3) [=(7)]; display (4) (the static expansion of part (f)) is the transcriber's |
| section 5 steps 1 to 3, (8), (9) | `o-inverse` | (1) [=(9)], (2) [=(8)] |
| section 5 steps 4 and 5; section 6 step 7 | `o-counterexamples` | none numbered in the report; displays (1), (2) and (3) are the transcriber's |
| section 6 | `o-truncation` | (1) the bound, (2) the lower bound; the other displays are unnumbered in the report |
| section 8 and section 9 | `o-open` | none numbered |
