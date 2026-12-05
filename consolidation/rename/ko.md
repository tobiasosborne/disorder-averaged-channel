# Rename table for prefix ko (REPORT40, referee REVIEW40)

REPORT40 continues the setting, notation and numbering of `x-pl-ko` (physical units, `H=-JA+\sigma\operatorname{diag}(v)`, `h=J/\sigma`, `a=Jt`, `b=\sigma^2t^2`, `L=Da`, `\kappa`, `\nu=\kappa t=(1-\mu)\sigma^2t^2`). Its own table of departures (REPORT40 §2) is decided below: `\Pi_V` is kept (its mean is the dictionary entry `\Pi_{xy}`; the node says so); `\kappa,\nu` are kept as in `x-pl-ko` and are independent of the dictionary function `\kappa(\tau)`; `a,b,L` are as in `x-pl-ko`; `\mathsf q,w,z` are those of `o-walk` (`z>0` the Laplace frequency in walk units); `m_c,A_c,B_c` are kept; the report's `q(s)` (site-vector occupation difference) is kept and is unrelated to `\mathsf q` (the two occur in different nodes). Letters used locally and not reserved keep the report's meaning inside a node, and each node defines them in its statement. The dictionary reserves `F` (bridge-range law), `\Pi`, `\Sp`, `d`, `R` (with `R=d-1`), `U_d`, `C_d`, `Q_d`, `P_R`, `\Sp`, `\base`, `\kappa(\tau)`, `\lambda(\tau)`; renamings below are made where the report's letter is one of these or where two meanings occur in one node. `D` alone is the degree bound, as in the report.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `F(\mu,t)`, `F_N` | `\mathcal F(\mu,t)`, `\mathcal F_N` | interpolation family; whole-mode compensation of the first `N` modes | `F` is reserved; `x-pl-ko` writes `\mathcal F` |
| `P_E=\mathbf 1_{\{E\}}(H)` | `\Sp_E` | spectral projection onto the eigenvalue `E` | dictionary (`\Sp`) |
| `U(s)` | `\mathcal U(s)` | conjugation by `\ee^{-\ii sH}` on Hilbert--Schmidt kernels | as in `o` |
| `S=-i\operatorname{ad}H`, `\mathcal S_K` | `\mathcal S_H`, `\mathcal S_K` | generator of `\mathcal U`; Liouvillian of a self-adjoint `K` | `S_N` is a sum in ko-bridge |
| `\mathcal D_V`, `\Pi_V`, `\mathcal P`, `\mathcal Q`, `\mathsf m_{xy}` | same | as in `x-pl-ko` and `o` | none |
| `\mu_x` (spectral probability of the site `x`) | `\theta_x` | spectral probability of `H` at `\delta_x` in units of `\sigma` | `\mu` is the variance parameter of the family in the same node |
| `R_{xy}` | `\Xi_{xy}` | gap pushforward of `\mathbb E[\theta_x\otimes\theta_y]` | `R` is reserved |
| `P_{jk}`, `Q_{jk}` (products of eigenvector masses) | `\varpi_{jk}`, `\varpi'_{jk}` | `m_j(x)m_k(y)` and `m_j(y)m_k(x)` | `P`, `Q` are the pinching and a finite-rank projection in the same node |
| `B_*=1+D^2` | `\mathsf B_\ast` | bound on the size of the radius-two ball | the referee (REVIEW40 section 2) writes `B_*` for the averaged generator, the report `B_\infty` |
| `C_*` (constant of (4)), `m_*`, `z_j`, `k_*` | `C_\ast`, `m_\ast`, `z_j`, `k_\ast` | constants of the return estimate | none |
| `D_0` (invariant projection of a unitary group, section 3.3) | `\mathcal D_0` | abstract invariant projection | `D` alone is the degree bound |
| `P` (bounded insertion operator, section 3.3 step 1) | `\mathcal Y` | bounded insertion | `P` is the pinching |
| `P` (finite-rank projection, section 3.2 step 6) | `\mathsf P` | finite-rank projection in the trace-norm argument | `\mathcal P` is the pinching |
| `Y` (positive output, section 3.2 step 6; also the referee's) | `\mathsf R` | positive output of trace one | `Y` is the detector of the setting of `ko-inner` |
| `C_T`, `C` (rotating pinching mean and its strong limit) | `\mathfrak C_T`, `\mathfrak C_\infty` | `T^{-1}\int_0^T\mathcal U(-s)\mathcal P\mathcal U(s)\,\dd s` and its limit | as in `o`; `C_c`, `C_d` are other constants |
| `B_t(u)`, `B_\infty` (section 3.2 step 5) | `\mathcal G_t(u)`, `\mathcal G_\infty` | the generator `-\nu[I-\mathcal U(-tu)\mathcal P\mathcal U(tu)]` and `-\nu(I-\mathfrak C_\infty)` | `B_\ast` and `B_c` are other objects |
| `W_t`, `A_t(u)` | `\mathcal W_t`, `\mathcal J_t(u)` | propagator; integrated difference | `A` is the adjacency |
| `\mathcal L_\nu` (referee's accepted statement A) | `\mathcal L_\nu` | the limit map (1) | none |
| `\mathscr H` | `\mathcal H` | `L^2(\Omega;\mathfrak S_2)` | script letters |
| `\Gamma` (vertex set), `\mathsf E` (edge set) | `\Gamma`, `\mathsf E` | in the edge-test bound of REVIEW40 | none |
| `Y`, `G`, `d_c` (section 4 step 1) | `\mathsf Y`, `\mathsf G`, `\Delta_c` | shift differences, `z+m_c\mathsf Y^\ast\mathsf Y`, multiplication by `c-m_c` | `d` is reserved |
| `e=(1,0)` | `e_1` | axis-1 direction | none |
| `K` (section 5) | `\mathcal K_V` | `(\Pi_V\vert_{\mathsf S_V})^{-1}-I` on `\mathsf S_V` | as in `o-inverse` |
| `K_{a_0}`, `T_{a_0}` | `\mathcal K_{a_0}`, `\mathcal T_{a_0}` | Abel flight and its memory | as in `x-pl-ko` |
| `U_r`, `U_d`, `Y=U_r-U_d` (section 6 step 5) | `\mathsf U^{\mathrm{full}}`, `\mathsf U^{\mathrm{free}}`, `\mathsf Z` | endpoint unitaries with and without hopping and their difference | `U_d` is reserved |
| `H_N(u)` | `\mathsf G_N(u)` | `\sum_{n>N}\cos(n\pi u)/n^2` | `H` is the Hamiltonian |
| `d_N` (REVIEW40 §5) | `\mathsf g_N` | `1/N-\mathsf G_N(0)` | `d` is reserved |
| `K_N=(1+\log N)/N^2` | `\mathsf k_N` | integrated kernel bound | `K_c` is another constant |
| `K_c`, `m_c`, `A_c`, `B_c`, `C_c`, `I_c`, `F_c`, `a_c`, `p_*`, `c_*` | `K_c`, `m_c`, `A_c`, `B_c`, `C_c`, `I_c`, `F_c`, `a_c`, `p_\ast`, `c_\ast` | contrast coefficients of the two-hop walk | none; local to `ko-walk` |
| `W_N`, `S_N`, `\mathsf c_n`, `\zeta_j`, `q(s)` | same | residual factor, tail sum, modal coefficients, jumps, occupation difference | none; local to `ko-bridge` |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3.1, (2), (3), (4) | `ko-inner` | (3) [=(3)] and (4) [=(4)] are statement displays in part (a); (2) [=(2)] is in step ⟨1⟩1 |
| section 3.2, (5), (6), (7) | `ko-inner` | same numbers (5), (6), (7); report (1) is node (1) |
| section 3.3, (7a) | `ko-inner` | (8) |
| section 4, (8)–(13) | `ko-walk` | (8) [=(8)], (9) [=(9) and (11) of the report, in one display], (10) [=(10)], (11) [=(12) with the definition of K_c], (12) [=(13)] |
| section 5, (14), (15) | `ko-plateau` | (14), (15) |
| section 6, (16) | `ko-bridge` | (16) |
| section 6, (17), (18) | `ko-bridge` | (21) [=(17)], (22) [=(18)]; the combined estimate of step ⟨1⟩2 is node (17) |
| section 6, (19) | `ko-bridge` | (18) |
| section 6, (20) | `ko-bridge` | (20); node (19) is the referee's lower bound (REVIEW40 §5) |
| section 8 | `ko-open` | none numbered |
