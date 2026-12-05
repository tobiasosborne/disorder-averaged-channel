# Rename table for prefix cu (REPORT25, referee REVIEW25)

REPORT25 extends the setting of the earlier reports from the square lattice to finite and countable locally finite graphs and to
the hypercubic lattice `\mathbb Z^D`. It uses `h=J/\sigma`, `\ell=\log(1/h)`, `M=(2\pi)^{-1/2}`, `d=R+1`, energies and widths in
`\sigma`-units, and the dictionary's atomic plateau (REVIEW25, first paragraph). The node files use the dictionary. Every statement of
a node says which graph it concerns. Letters used locally and not reserved (`q`, `m`, `B`, `\mathsf F`, `C`, `k`, `n`, `z_j` in `cu-gap`;
`\alpha`, `\Gamma`, `z`, `\theta`, `S`, `U` in `cu-confinement`; `L`, `N`, `K`, `Y`, `Z`, `W` in `cu-rate`; `p_0`, `m` in `cu-rates`)
keep the report's meaning inside the node that defines them; each node says so in its statement or its remark *Reading*.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `a` (launch vertex or site) | `o` | the launch | `o` is the dictionary's letter; `a` is the report's, and in `cu-diamond` and `cu-window` there is no clash; the build replaced `a` by `o` in all math of the proofs transcribed from the report |
| `\mathbb E`, `\Pr` | `\E`, `\Prob` | expectation, probability | macros |
| `\mathbf 1`, `\mathbf{1}` | `\one` | indicator | macro |
| `P_\lambda`, `E_H(\{E\})`, `P_{\mathrm{pp}}` | `\Sp_{\{\lambda\}}`, `\Sp_{\{E\}}`, `\Sp_{\mathrm{pp}}` | spectral projections of `\widetilde H` or `H` | dictionary |
| `B_*` (the bulk factor `4Mh\ell`) | `\base` | the bulk base `4Mh\ell=\sqrt{8/\pi}\,h\ell` | dictionary macro |
| `T^*_m` | `\Theta_m=h^m\ell^{m-1}` | the leading monomial | `T` is the window |
| `m_x` (number of shortest paths to the landing `x`) | `\mathsf n_x` | number of shortest nearest-neighbour paths from `o` to `x` | `m` is the order, the integer of `cu-gap` and the mass `m_j` |
| `D_b(h)` | `\mathcal E_b(h)` | the remainder (6.1) | `D` is the dimension here, and `D(h)` is the remainder of `d-plateau` |
| `D_0=\log(4\ell/h)` (`cu-rates`, step 2) | `Y_0` | the logarithmic scale | `D` is the dimension |
| `D_\theta` (referee's single-power prefactor) | `\mathsf w_\theta=(3+16/\theta)^D` | the transverse constant of REVIEW25 \S2 | `D` is the dimension |
| `C_{\mathrm{time}}`, `A_Y`, `A_Z` | `C_{\mathrm{time}}`, `A_Y`, `A_Z` | explicit single-power prefactors of REVIEW25 \S2 | kept; defined in the statement of `cu-rate` |
| `C_d(\infty)`, `C_a(\infty)` | `C_d(\infty)=k_dV_d(\infty)`, `C_a(\infty)` | fixed-distance coefficient | dictionary; `C_a` with `a` the Manhattan distance of a landing in `cu-fixed-distance` (the report's `a`) |
| `N_L` (`cu-window`) | `N=(80d+1)^D` | number of sites of the cube of radius `40d` | the referee's `N`; the report's `N_L` is the same count |
| `K`, `\mu`, `\mu_{\mathrm{SAW}}`, `\Lambda`, `s` (cubic certificate) | `\mu=4.7114`, `\Lambda=.5420`, `s=8/9` | the certificate parameters | `\mu` is the numerical value of the published bound on the connective constant of `in-saw3`; `K` in `cu-diamond` is the energy cutoff and in `cu-rate` the cutoff `2Dh+\sqrt{6\log(2u)}`, local |
| `\Lambda_h` | `\Lambda_h=1-(1-\Lambda)(h/h_0)^{2(1-s)}` | the factor of `\alpha` | transcriber's name for the factor in the report's formula for `\alpha`; see `cu-confinement`, remark *Reading* (ii) |
| `b` (maximal degree) | `b=\max(2,\Delta_{\max})`, `b=6` on `\mathbb Z^3`, `b=2D` on `\mathbb Z^D` | degree bound | kept; in `cu-confinement` `\mathsf b_n` is the number of bridges of length `n` (the report's `b_n`) |
| `J` as a coupling matrix (`cu-gap`: unweighted adjacency) | `A` | adjacency matrix | dictionary; `\widetilde H=\diag(v)-hA` in `\sigma`-units |
| `Q_d(T)` (ordinary average of the half-space population) | `\bar Q_d(T)` | ordinary average | dictionary (as in `w-window`) |
| `F(\cdot)` (bridge-range law) | `F` | distribution function of the range of a standard Brownian bridge | dictionary (used in `cu-window` only) |
| `F=q\,m\,4^m` (`cu-gap`, used in `cu-rate`) | `\mathsf F` | the choice count of `cu-gap` | `F` is reserved for the bridge-range law (changed in the audit) |
| `F_a`, `F` (`cu-fixed-distance`: `\cos(aw)` or `\mathrm{sinc}(aw)`, the time kernel) | `\mathsf Y_a`, `\mathsf Y` | the instantaneous or ordinary-window kernel | `F` is reserved (changed in the audit) |
| `T`, `V` (`cu-gap` step 8: exterior block and its coupling) | `\mathcal T`, `\mathsf W` | the exterior operator and its coupling to the kept block | `T` is the window and `V` the vertex set (changed in the audit) |
| `\kappa` (`cu-rates`: the integer `\lceil100p_0\rceil`) | `\varkappa` | shell index | `\kappa(\tau)` is reserved; `\varkappa` is the dictionary's letter for such an integer (changed in the audit) |
| `\mathcal D_{xa}`, `\mathcal R_a` (gap measures) | `\mathcal D_{xo}`, `\mathcal R_o` | signed and return gap measures | as in `p-gap-measure` |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3, (3.1), steps 1 to 8 | `cu-gap` | (1) is the display of the constant `C` (unnumbered in the report); (2) is the report's (3.1), the local bound |
| section 3, summary item 1 (limits) | `cu-pointwise` | none numbered |
| section 4, (4.1), (4.2); section 9 steps 1 and 2 | `cu-confinement` | (1) the scalar constants, (2) the confinement bound, (3) the scalar loss inequality (the report's (4.2)), the bridge sum displayed in step 6 |
| section 5, (5.1) | `cu-rate` | (1) is the report's majorant `Z(u)` |
| section 6, (6.1), (6.2), (6.3) | `cu-diamond` | (1) is (6.1), (5) in the proof is (6.2), (4) is (6.3); (2) and (3) are the transcriber's numbering of the expansion and the matching identity |
| section 6 steps 1 and 7 | `cu-structure` | none numbered |
| section 7, (7.1); section 8.2 | `cu-fixed-distance` | (1) is (7.1) |
| section 7, (7.2); section 9 step 3 | `cu-layer` | (1) is (7.2) |
| section 8.1 steps 1 to 6; (8.1); section 8.3 | `cu-rates` | (1) is (8.1), (2) is the report's (8.2) (the elementary inequalities of step 1) |
| section 8.4 | `cu-cutoff` | none numbered |
| review section 6, proof of the far-landing premise | `cu-far` | (1) is the referee's displayed bound |
| section 10 (PROVED MODULO), section 11 item 1 | `cu-window` | none numbered |
| review section 7 ``Outside acceptance''; sections 10, 11 | `cu-open` | none numbered |
