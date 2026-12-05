# Rename table for prefix ts (REPORT41, referee REVIEW41)

All nodes of this prefix concern the open Gaussian strip `\Z\times\{1,\dots,W\}` of fixed integer width `W\ge2`
(open ends, open transverse edges), `\widetilde H=\operatorname{diag}(v)-hA`, `h=J/\sigma>0`, energies in
`\sigma`-units, `S=\sigma T`, `JT=hS`, as in prefixes `q` and `tp`. The report continues REPORT21 and REPORT33. The
constants `K_0`, `\Lambda`, `D_{\mathrm c}`, `B_s`, `R_s`, `k`, `k_s`, `C_2`, `C_3`, `\mathsf a_\ast`, `\mathsf F_{\mathrm{poly}}`,
`\mathsf A_d`, `H_0`, `H_\pm`, `a_0`, `v_\nu`, `B_\nu`, `j_H`, `\beta`, `U`, `C`, `\mathsf p_{\mathrm S}`, `\mathsf s_\nu`, `\mathsf a_p`,
`p_W`, `t_0`, `B_0`, `D_p`, `\epsilon_W`, `D_W`, `D_1`, `D_{\mathrm{ext}}` keep the meaning and the display numbers of the nodes
`q-rate`, `q-gap`, `q-crossing`, `q-confinement` (the report's "(44) of REPORT21" is `q-gap` (1) and `q-crossing` (c)); `P_{\mathrm{box}}`,
`p_{\mathrm{box}}`, `\bar p_{\mathrm{box}}`, `Q^{\mathrm A}_{\mathrm{box}}`, `\mathcal C_d`, `\varepsilon_d`, `\mathrm{Ex}_d`, `\mathsf f_1`, `\mathsf f_2`
are those of `tp-criteria`. The report's `n_{\rm floor}` is the `n` of `q-crossing` (a) (`n-1=(2m+2)k`). A letter not listed keeps the
report's meaning and is defined in the statement of the node that uses it. A sans-serif, script or bold letter below is the transcriber's
choice.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `H` (test height in sections 3.3 to 3.6: `H\ge H_c`, `H=2H_-`, `m_H`, `b_H`, `e^{H}`) | `\mathcal H` (`m_{\mathcal H}`, `b_{\mathcal H}`, `j_{\mathcal H}`) | height parameter of a tested block | `H` is the Hamiltonian; as in `q-crossing`, `q-gap`, `tp-*` and as the referee writes (`j_{\mathcal H}` is `q-gap` (1)) |
| `J(d,H)` (number of tested blocks) | `j(d,\mathcal H)` | `\lfloor(d-1-k_s)/b_{\mathcal H}\rfloor` | `J` is the coupling (`JT`); as the referee writes |
| `S_I` (log stretch of the real marked line across `I`) | `\Sigma_{\mathcal I}` | `\log\lVert be_\theta\rVert` for the tested word | `S` is the horizon `\sigma T`; `\Sigma_j` is the height of `tp-*` |
| `S` in section 3.3 (`S=\log\lVert be_\theta\rVert`) | `\Sigma` | log stretch of the area map `b` at `\theta` | as above |
| `S_{\max}=e^H/h` | `S_{\max}` | horizon of the finite test | kept, it is a horizon |
| `I=[a,b]` (interval of columns) | `\mathcal I=[a,b]` | interval of tested columns | `I` is the identity matrix, which keeps `I` (`I_W`) |
| `\mathcal I_d(c)` (section 6) | `\mathsf I_d(c)` | the test of the author's suggestion | `\mathcal I` is the interval |
| `t_I(z)` | `\mathsf t_{\mathcal I}(z)` | forward transmission matrix of an isolated interval with ideal contacts | `t` is time; as `\mathsf t_m(\eta)` in `q-rate` (d) |
| `L_I(E,\zeta)` (clipped multiplier) | `\varkappa_{\mathcal I}(E,\zeta)` | `\min(1,\frac{h}{2\zeta}(1+h/\zeta)^2\lVert\mathsf t_{\mathcal I}(E+i\zeta)\rVert)` | `L` is the box radius `L=d^2` of `q`; `L_0` is another constant of the report |
| `L=d^2` (section 3.5) | `d^2` | box radius | written out |
| `L_0` (display (13)) | `\mathsf L_0` | `\sqrt{2000kB_\nu(\log\mathsf a_\sharp+p_\sharp)}` | sans-serif, local constant |
| `R^I`, `R^L`, `R^{LR}`, `R^{\ge a}` (bare, left-loaded, doubly loaded inverses of an interval; inverse of the box to the right of a cut) | `\mathbf G^{\mathcal I}`, `\mathbf G^{\mathrm L}`, `\mathbf G^{\mathrm{LR}}`, `\mathbf G^{\ge a}` | resolvent blocks of a deleted or loaded matrix | `R` is reserved (`R=d-1`) and `R_s` is a constant; `\mathbf G_z` of `tp-*` |
| `G_{xo}`, `G_{y0}` | `G_{xo}`, `G_{yo}` | full resolvent entries | kept (dictionary); the report writes `0` for the port column of `o` |
| `F_i=\mathbb E\lvert R^{LR}_{ij}\rvert^s` (section 3.1 step 2) | `\Phi_i` | fractional moment of the loaded inverse at the source `j` | `F` is `\mathsf F_{\mathrm{poly}}` and the passive line `\mathsf F` |
| `F=\mathsf F_{\mathrm{poly}}` (section 3.5), `A=\mathsf A_d` | `\mathsf F_{\mathrm{poly}}`, `\mathsf A_d` | polynomial floor and scale of `q-crossing` | written out |
| `B_0(g)` (mean inverse quotient stretch of a real transfer product `g`) | `\mathsf B_{\mathrm{inv}}(g)` | `\int\lVert g^{[\mathsf F]}e\rVert^{-1}\mathrm d\omega`; the referee writes `\mathsf B_0(g)` | `B_0` is `k\log(4+R_{\mathrm{cap}})` of `q-crossing` |
| `K` (nonnegative block kernel of section 3.3) | `\mathsf K_{\mathrm{blk}}` | block kernel with the multiplier `\varkappa_{\mathcal I}` | `K_0` is the band, `K_t` a constant, `\mathsf K(t)` the Abel kernel of `tp-criteria` |
| `V=\mathcal V_E` (real positive kernel; the referee writes `P`) | `\mathcal V_E` | transfer of `q-rate` (3) | `V_d`, `V` are potentials and column caps in `q` |
| `e` (marked unit vector in `F^\omega\cap F^\perp`; section 3.7) | `\mathsf e` | minimal unit representative | `e_E` is the ground state, `\mathrm e` the exponential |
| `v` (unit generator of the passive line `\mathsf F`, section 3.7) | `\mathbf f` | `\mathsf F=\mathbb R\mathbf f`, `\lVert\mathbf f\rVert=1` | `v` is the potential |
| `v_0` (initial passive generator in the physical version) | `\mathbf f_0` | `((2I-A_\perp)e_2,e_2)` | as above |
| `A_\pm` (real column matrices of the symmetric and antisymmetric channel) | `\mathsf T_\pm` | `\begin{psmallmatrix}1&-1\\1&0\end{psmallmatrix}`, `\begin{psmallmatrix}3&-1\\1&0\end{psmallmatrix}` | `A` is the adjacency; `\mathsf T_E(v)` of `q-rate` |
| `r=(3+\sqrt5)/2` | `\varrho` | expanding eigenvalue of `\mathsf T_-` | `r` is the endpoint ratio and the contour radius |
| `a`, `p` (display (13) ff.: `\mathsf A_d\le aX^p`) | `\mathsf a_\sharp`, `p_\sharp` | coefficient and power of the monomial bound | `a` is the launch row; `\mathsf a_\ast,\mathsf a_p` and `p_m,p_W` are constants of `q` |
| `l(u)=\min(1,4/(wu)^2)` | `\varsigma(u)` | majorant of the squared sinc | `l` is the integer of `q-rate` (c); `\kappa(\tau)` is reserved (the height rate) |
| `B(u)=\int_0^up_{\mathrm{box}}(v)\mathrm dv/P_{\mathrm{box}}` | `\mathsf B_{\mathrm{cum}}(u)` | cumulative boxed population | `B_s`, `B_\nu`, `B_h` are constants |
| `w` (cell width) | `\mathsf w` | width of an energy cell | as in `tp-criteria` |
| `\mathcal C_d(w)` | `\mathcal C_d(\mathsf w)` | cell statistic | as in `tp-criteria` |
| `\zeta=2\eta` | `\zeta` | exponential time rate | kept |
| `y` (height of the resolvent in section 3.1, `z=E+iy`) | `y` | height | kept, local |
| `s=3/4` | `s` | exponent of the fractional moment | kept (`s-energy`) |
| `X=d+1`, `C_D`, `C_\ast`, `C_A`, `U_d^{\rm tail}`, `B_1`, `d_0` | `X`, `C_D`, `C_\ast`, `C_A`, `U_d^{\mathrm{tail}}`, `B_1`, `d_0` | constants of (8), (13), (14) | kept, defined in the statement that uses them |
| `D_d(H)` | `D_d(\mathcal H)` | the bound (9) | kept |
| `c_p,c_{\rm abs},c_{\rm cut},c_B,c_{\rm lift},c_{\rm den},c_F` (referee's audit of the onset) | same, `c_{\mathrm{abs}}` etc. | constants of the monomial prescription | kept, as the referee writes |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (1) of the report (the two-sided bound) | ts-crossing | (c) of the statement (no number) |
| section 3.1, statement `\mathbb E\lVert t_{[1,m]}\rVert\le C_T\Lambda^m` | ts-transmission | (a) of the statement, constants (1) |
| (2) (`s`, `K_t`, `q_0`, `C_T`) | ts-transmission | (1) |
| (3) (`j_H`, `m_H`, `b_H`, `H_c`) | ts-contraction | (1) |
| (4) (clipped product bound) | ts-transmission | (2), (b) of the statement |
| (5) (cut identities) | ts-transmission | (3), proof step `\langle1\rangle6` |
| (6) (block contraction `Ke_E\le\frac12\Lambda^{b_H}e_E`) | ts-contraction | (2) |
| (7) (angular symmetry, tail `2e^{-4H}`) | ts-contraction | (3) |
| (8) (`J(d,H)`, `C_A`, `U_d^{\rm tail}`) | ts-abel | (1) |
| (9) (`D_d(H)`) | ts-abel | (2) |
| (R1) (referee's undivided estimate) | ts-abel | (3) |
| (10) (signed row identity) | ts-abel | (7) |
| (11) (definitions of `f_1`, `f_2`) | ts-crossing | (1) |
| (12) (cell estimate) | ts-abel | (6) |
| (11), size conditions after the definitions of `f_1`, `f_2` (with `d\ge2` of the referee) | ts-abel | (4), named (S); the early hypotheses `\bar p_{\mathrm{box}}\le eD_d`, `\mathrm{Ex}_d\le D_d` are (5) |
| (13), (14) (`L_0`, `B_1`, `C_D`, `C_\ast`, `d_0`) | ts-crossing | (3), (4) |
| referee's closed form of `a,p` (section "Audit of the explicit onset") | ts-crossing | (2) |
| (15) (rate gain) | ts-gap | (1) |
| (16) (exterior-square identity) | ts-exterior | (1) |
| sections 5 and 6 (what failed, what to do next) | ts-open | items I to V |
