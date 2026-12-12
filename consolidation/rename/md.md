# Rename table for prefix md (REPORT57 sections 5A to 5E and 5G, referee REVIEW57)

All three nodes (`md-law`, `md-axis`, `md-instant`) have status `draft`: the referee did not accept the population law
on the logarithmic scale (REVIEW57 sections 1, 3, 8, 9). They concern the plane with flux, `H_\phi=-JA_\phi+\sigma\operatorname{diag}(v)`,
`v_x` independent standard Gaussians, `h=J/\sigma`, `\ell=\log(1/h)`, `\tau=\log(JT)/\ell`, `d=R+1`. The field index `\phi` is written
on `A`, `H`, `\widetilde H` as NODE_BRIEF5 item 6 requires; the report writes `\widetilde H` without index. The report's step references
of the form "step k" / "5B step k" are kept; see the remark Numbering of each node.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `F_x(\tau)`, `F_x(\infty)`, `F_{\rm out}` | `\mathcal F_x(\tau)`, `\mathcal F_x(\infty)`, `\mathcal F_{\mathrm{out}}` | plateau/ordinary-average population of the landing `x`, and escape; `\Delta\mathcal F` is the value at `\phi` minus the value at zero | `F` is reserved (bridge-range law, marked functions) |
| instantaneous population `p_T(x)` | `\mathcal F^{\mathrm{inst}}_x(\tau)` | the instantaneous counterpart, used only in `md-instant` | the report writes `p_T(x)`; a name is needed to state the display |
| `\mathcal T_x` | `\mathcal L_x` | collection of shortened ordered lists of landing `x` | `\mathcal T` is reserved (`\treepoly`, spanning-tree polynomial) |
| `H(z)` (crossover kernel at `n=2,\tau=1`) | `\mathcal H(z)` | `\frac z\pi\int\frac{1-\operatorname{sinc}(z(r+1/r))}{1+r^2}\,dr` | `H` is reserved (Hamiltonian) |
| `H_{\cos}(z)` | `\mathcal H_{\cos}(z)` | the same with `\cos` in place of `\operatorname{sinc}` (the report does not write it out; the transcriber's reading, marked in `md-instant`) | same |
| `H_\delta=3+2\log(2/\delta)` | `\Upsilon_\delta` | cost of a high visit | `H` is reserved |
| `H_{\rm path}(w)` | `\mathsf H_{\mathrm{path}}(w)` | tridiagonal path matrix, in `\sigma` units | `H` is reserved; sans-serif as the dictionary's path matrix |
| `\widetilde H` | `\widetilde H_\phi` | `H_\phi/\sigma` at the field under consideration | NODE_BRIEF5 item 6 |
| `A=B^2` (5A item 4) | `\mathfrak A` | the constant of the convention, `\ell\ge\exp[(10\mathfrak A)^{10}]`, `\delta=\ell^{-\mathfrak A}` | `A` is reserved (adjacency); `B`, `N`, `L`, `j`, `a_0` are kept (local) |
| `A_1,A_2` in (5.7) | `\mathsf A_1,\mathsf A_2` | self-adjoint matrices with `X^*\mathsf A_1X=\mathsf A_2` | `A` is reserved |
| `T` (product of path transformations, 5D) | `\Theta` | `X=\begin{psmallmatrix}\Theta&0\\Z\Theta&I\end{psmallmatrix}`; also `\Theta_\phi,\Theta_0` in `md-axis` | `T` without subscript is time or window |
| `R` (sea congruence in 5E, `R^*D_\phi R=D_0`) | `\Gamma` | the congruence with `\lVert\Gamma-I\rVert\le B^3(h\sqrt P+h^2P)` | `R` is reserved (`R=d-1`) |
| `R_*=h^{-1}e^{-m_0}` (5G) | `\Lambda_*` | time scale independent of the last coordinate | `R` is reserved |
| `M_0=10^9` (5G) | `\mathsf M_0` | local constant | `M` is reserved |
| `A_1=\lVert u_L\rVert^2`, `B_1=\lVert u_R\rVert^2=F_1+r^2`, `F_1` (5G) | `\mathsf a_1`, `\mathsf b_1`, `Y_1` | norms of the two parts of the truncated bare nullvector, `Y_1\ge0` | `A` and `F` are reserved; `B` is the constant of 5A item 4 |
| `F(r,x)`, `F_r`, `F_x` (5G exceptional shape) | `\Omega(r,x)`, `\Omega_r`, `\Omega_x` | the polynomial `rx^2-[pr+(r+r^2)/p+p]x+1+p^2+r^2` and its partial derivatives | `F` is reserved |
| `\mathcal R(r)=r^2F_r(r,x_1)F_r(r,x_2)` (5G) | `\mathcal Z(r)=r^2\Omega_r(r,x_1)\Omega_r(r,x_2)` | resultant polynomial | `\mathcal R` is used for the return gap measure in other nodes |
| `k_n`, `V_n` with `n=\lvert x\rvert_1` | `k_n`, `V_n` | the dictionary's `k_d`, `V_d` with `d=n`; same functions | kept as written; stated in the Reading remark of `md-law` |
| `\Delta` (value at `\phi` minus value at 0) | `\Delta` | difference in the field; declared local in the statement of `md-law` and used in `md-axis`, `md-instant` | the dictionary uses `\Delta` for the site pinching; no clash inside these nodes |
| `D_x(\tau,\phi)`, `D_i`, `D'_i`, `D`, `D_\phi`, `D_0`, `D_{\rm sea}` | same | coefficient of (3); partial sums of link lengths in (2); scalings and blocks of the congruence | local; `D` with other indices is the high block in 5B and the sea block in 5E and 5G |
| `P` (5E: `\prod_{\rm sea}\max(1,\lvert v_y-E\rvert^{-1})`; 5G: projection off the bare nullvector) | `P`, `P^0`, `P'`, `P_i` | local products and projections | `P` without index is not reserved (`P_R` is) |
| `K` (cutoff `4h+\sqrt{2L\ell}`; path part in 5D) | `K` | local | `K_\phi` of the dictionary has an index |
| `u,v` (integration variables of `I_n`); `u_j,v` (bare vectors in 5G) | `u,v`, `u_j` | local | `v_x` is the disorder only with a site index |
| `\lambda,\mu` (eigenvalues in (5.7)); `f` | `\lambda,\mu`, `f` | local | `\lambda(\tau)` is reserved only with its argument |
| `b_j` (marks), `b_d` (`b_1=4,b_{d>1}=8`), `b_T`, `b` (5C, 5E) | `b_j`, `b_d`, `b_T`, `b` | marks, multiplicity, time ratio, exponent | local; `\base` is the reserved `b_\ast` |
| `s`, `s'`, `c_s`, `c_i`, `c`, `C`, `G`, `S_i`, `q`, `m`, `N`, `L`, `L_0`, `I`, `J_0`, `m_0`, `p`, `p_i`, `r`, `e`, `g`, `w`, `x`, `X`, `Y`, `Z`, `z` | same | local to the steps that introduce them | no clash used with another meaning in these nodes (`I` the index set of 5G is not `I_n`; `p` is not `p_t`) |
| `t_i` | `t_i` | pivot exponent | the dictionary's meaning (a subscripted `t_i` is a pivot exponent, never a time); `T` and `JT=h^{-\tau}` are the window |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (5.1) | md-law | (1) |
| (5.2) | md-law | (2) |
| (5.3) | md-law | (3) |
| (5.5) | md-law | (4) |
| (5.6) | md-law | (5) |
| (5.7) | md-law | (6) |
| (5.8) | md-law | (7) |
| (5.4) | md-axis | (1) |
| (5.9) | md-axis | (2) |
| (5.12) | md-instant | (1) |
| (5.13) | md-instant | (2) |
| (5.14) | md-instant | (3) |
| 5A item 1 | md-law | statement (a) (the instantaneous sentence is in md-instant (a)) |
| 5A item 2 up to the example `\Delta\Pi_{(1,1),o}` | md-law | statement (b) |
| 5A item 2, last paragraph (axial bound) | md-axis | statement (a) |
| 5A item 3 | md-axis | statement (b), (c); its last sentences on instantaneous populations are in md-instant (b) and in the Scope remark |
| 5A item 4 | md-law | statement (c) (restated in md-axis and md-instant by reference to md-law (c)) |
| 5B steps 1 to 4 | md-law | steps 1.1 with sub-steps 2.1 to 2.4 |
| 5C steps 1 to 6 (sub-steps `\langle2\rangle1..3` under steps 4 and 5) | md-law | step 1.2 with sub-steps 2.1 to 2.6 and 3.1 to 3.3, 3.1 |
| 5D steps 1 to 5 (sub-steps under step 2) | md-law | step 1.3 with sub-steps 2.1 to 2.5 and 3.1, 3.2 |
| 5E steps 1 to 6 | md-axis | steps 1.1 to 1.6 with sub-step 2.1 under 1.5 |
| 5G steps 1 to 6 | md-instant | steps 1.1 to 1.6 with sub-steps 2.k |
