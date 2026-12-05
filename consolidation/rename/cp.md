# Rename table for prefix cp (REPORT51, referee REVIEW51)

All nodes of this prefix concern the Hamiltonian `H=-JA+\sigma\operatorname{diag}(v)` of the square lattice (or of a patch), `V_x=\sigma v_x`
the physical site energy, `v_x` independent standard Gaussians, `J,\sigma>0`, in **physical units**. REPORT51 and REVIEW51 write
`\lambda` for the physical Abel clock rate (an inverse time) and `b=\lambda/2` for the resolvent height (an energy), `z=E+\mathrm ib`.
This is the dictionary's convention (entry "Abel average of the escape at a clock rate"); the symbol `\eta` is not used in any node of
this prefix, and the warning of the dictionary about the groups `tn`, `sp`, `mm` does not apply. Every node states in its units line
that `\lambda` is the clock rate and `b=\lambda/2` the resolvent height. The referee's remark that his `\Pi_{xo}(V)` is the *quenched*
site limit while the dictionary's `\Pi_{xo}` is its disorder average is handled below (`\Pi_V(x,o)`, the dictionary's sample population
matrix of the prefix `o`). Letters not listed are the report's and local to the node that uses them (for example `a`, `c`, `n`, `p`, `q`,
`s`, `u`, `w`, `x`, `y`, `\gamma`, `\epsilon`, `\phi_\sigma`, `\mu_1`, `\nu` with the meaning stated in the node).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `A(v)`, `A_{10}^{V}(\lambda)` (quenched Abel escape of one field) | `\mathcal A^{V}_R(\lambda)` | `\lambda\int_0^\infty e^{-\lambda t}\lVert 1_{B_R^c}e^{-itH}e_o\rVert^2dt` for the fixed field `V`; its disorder average is the dictionary's `\mathcal A_R(\lambda)` | `A` is the adjacency; the dictionary writes `\mathcal A_R(\lambda)` |
| `\Pi_{xo}(V)`, `\Pi_{Do}(V)` (quenched site limit) | `\Pi_V(x,o)`, `\Pi_V(D,o)=\sum_{x\in D}\Pi_V(x,o)` | plateau of one field | the dictionary's `\Pi_{xo}` is the disorder average; `\Pi_V` is the sample population matrix of prefix `o`, whose mean is `\Pi_{xo}` |
| `P_{\rm pp}`, `P_{\{e\}}` | `\Sp_{\rm pp}`, `\Sp_{\{e\}}` | spectral projections | the dictionary's `\Sp`; `P` is the escape |
| `H_j`, `H_F`, `H_c`, `H_L(V)`, `H_*`, `H_{-y}` | `\mathcal H_j`, `\mathcal H_F`, `\mathcal H_{\rm c}`, `\mathcal H_L(V)`, `\mathcal H_*`, `\mathcal H_{-y}` | layer, block, core, open-square, periodic and site-deleted Hamiltonians | `H` is the Hamiltonian of the lattice (same pattern as `fm`) |
| `T_j`, `T` (coupling from layer `j+1` into layer `j`; terminal coupling), `\lVert T\rVert` | `\Gamma_j`, `\Gamma`, `\lVert\Gamma\rVert` | hopping block `-\Gamma_j` | `T` is a time (reserved) |
| `D=T/\sqrt{2b}` | `\Upsilon=\Gamma/\sqrt{2b}` | rescaled terminal coupling | `D` also denotes the diamond and the detector |
| `D=TT^*` (centre `iD/(2b)` of the load ball) | `\Gamma\Gamma^*` written out | | avoids a second meaning of `D` |
| `H_0=(H_F-z-iDD^*)^{-1}` | `\mathsf R_0=(\mathcal H_F-z-\mathrm i\Upsilon\Upsilon^*)^{-1}` | inverse with the centre load | `H` is the Hamiltonian |
| `B=D^*H_0D` | `\mathsf B=\Upsilon^*\mathsf R_0\Upsilon` | terminal-space operator, `\lVert\mathsf B\rVert<1` | `B_R` is the square; sans-serif marks the operator |
| `A=PH_0D`, `F=D^*H_0P^*` | `\mathsf A=\mathsf r\mathsf R_0\Upsilon`, `\mathsf F=\Upsilon^*\mathsf R_0\mathsf r^*` | port-to-terminal blocks | `A` is the adjacency, `F` is reserved |
| `P` (coordinate restriction to the inner port) | `\mathsf r` | restriction | `P` is the escape probability |
| `L`, `R'` (left and right radius factors of (2)) | `\Xi_{\rm l}=\mathsf A(I-\mathsf B^*\mathsf B)^{-1/2}`, `\Xi_{\rm r}=(I-\mathsf B\mathsf B^*)^{-1/2}\mathsf F` | radius factors | `L` is a radius, `R` is reserved |
| `K` with `\lVert K\rVert\le1` (contraction parameter), `K_0` | `\mathsf K`, `\mathsf K_0` | contraction | `K` is kept for the energy cutoff of the integral (below) |
| `K` (energy cutoff `[-K,K]`) | `K` | cutoff | kept (not reserved) |
| `\mathcal D_b(\mathcal K)` | `\mathcal D_b(\mathcal K)` | relaxed class `\{g:\lVert2bg-\mathrm iI\rVert\le1\}` | kept; `\mathcal K` is the shell space |
| `D_L`, `D_{2R}` (Manhattan diamond of radius `L`) | `\Diamond_L`, `\Diamond_{2R}` | `\{x:\lvert x\rvert_1\le L\}` | `D` is a detector, a coupling and a constant |
| `D` (finite detector set) | `D` | finite set of sites | kept, local to `cp-plateau` and `cp-tilt`; the diamond is `\Diamond` |
| `\kappa=\log(1+b/(8J))` | `\varkappa` | forgetting exponent | `\kappa` is reserved as `\kappa(\tau)`; `\varkappa` is a local symbol already used in other nodes |
| `M`, `B` in the width budget of REPORT51 section 1 step 6 (`M=2K\Delta/(\pi b^2)`, `B=4Kw/(\pi b^2)`) | `e_{\rm mid}`, `e_{\rm ld}` | midpoint error and load error | `M` is reserved; `B` clashes with the operator `\mathsf B` |
| `S_-`, `S_+` (bounds on the midpoint sum) | `\Sigma_-`, `\Sigma_+` | | `S` is the load |
| `m_2=\lVert He_o\rVert^2=V_o^2+4J^2` | `m_2` | root sample moment | kept (`m_2` is not reserved) |
| `Q` (site detector projection), `Q=1_{B_R^c}` | `\Theta` | `1_{B_R^c}` or any site projection | `Q_d` is reserved (half-plane population); `\Theta` is already used for site projections in `mm-spatial` |
| `d` (deviation: `4b^2d^2` = clock average of `\lVert C^*e^{-itH_D}e_o\rVert^2`) | `\varsigma` | `\varsigma^2=(4b^2)^{-1}\lambda\int_0^\infty e^{-\lambda t}\lVert C^*e^{-itH_D}e_o\rVert^2dt` | `d=R+1` is reserved |
| `d_Q` | `\varsigma_\Theta` | projected deviation | same |
| `r=C^*u_D` (residual source) | `\varphi=C^*u_D` | | `r` is used for residual bounds `r_j` in `cp-certificate` and for `r_\pm` (reserved) |
| `p_L(T)`, `p_L` | `p_{B_L}(T)` | open-square escape from `B_R` at age `T` (`L\ge R`) | disambiguates from the diamond radius |
| `M=4J+\max\lvert V_y\rvert`, `M_0` | `\mathfrak M`, `\mathfrak M_0` | bound on `\lVert\mathcal H_L\rVert` | `M` is reserved |
| `\Delta_V`, `\Delta_t`, `\Delta_J`, `T_+` | `\Delta_V`, `\Delta_t`, `\Delta_J`, `T_+` | input errors and time bound | kept; `\Delta` without index is the mesh width in `cp-balls` only |
| `\Delta_j=Y_j-Y_{j-1}` | `\Delta_j` | increments | kept (local to `cp-debias`) |
| `h=b+J^2\Im g`, `H_*=b+J^2/b` (REPORT51 section 6 step 2) | `\mathsf k=b+J^2\Im g`, `\mathsf k_*=b+J^2/b` | | `h`, `H` are reserved |
| `t=s_1-E-J^2\Re g` (section 6 step 2) | `\mathsf q` | real part of the inverse | `t` is a time |
| `\Phi` (standard normal distribution function, section 6 step 1) | `\Phi_{\mathcal N}` | | `\Phi_t` is the channel |
| `Y=\Im g`, `B=bI+TYT^*`, `W=-M^{-1}` (section 6 step 3) | `\mathsf Y`, `\mathsf B`, `\mathsf W`, `\mathsf M` | path objects | `B`, `M` reserved/clashing; `Y` is the estimator in `cp-debias`, `cp-certificate`, `cp-numerics` |
| `d=z+k^*G_-k` (section 5 step 3) | `\zeta=z+k^*G_-k` | the pole | `d` is reserved |
| `h=c-ad` (section 5 step 3) | `\beta=c-a\zeta` | numerator constant | `h` is reserved |
| `D_0=\lvert z\rvert+4J^2/b` | `\mathsf Z_0` | bound on `\lvert\zeta\rvert` | `D_0` clashes with `D` |
| `I_d` (the integral `\int\phi_\sigma(s)(s-d)^{-1}ds`) | `\mathcal I_\zeta` | | `I` is the identity and an interval |
| `s_0`, `t=\lvert s_0-z\rvert`, `g=J^m/(2t^{m+1})`, `\rho=\min(1,b^2g/2)`, `I=[s_0-\rho,s_0+\rho]` (section 5 step 4) | `s_0`, `\vartheta=\lvert s_0-z\rvert`, `\mathsf g=J^m/(2\vartheta^{m+1})`, `r_0=\min(1,b^2\mathsf g/2)`, `\mathsf I=[s_0-r_0,s_0+r_0]` | | `t`, `\rho` are reserved; `g` is the surface function |
| `A_I=\int_I(s,1)^{\mathsf T}(s,1)\,ds`, `\lambda_{\min}(A_I)` | `\mathsf G_{\mathsf I}`, `\operatorname{eig}_{\min}(\mathsf G_{\mathsf I})` | Gram matrix and its smallest eigenvalue | `A` is the adjacency, `\lambda` is the clock rate |
| `\mu(I)`, `\mu_1=N(0,\sigma^2)` | `\mu_1(\mathsf I)`, `\mu_1` | one-site law | `\mu` kept as in the referee (`\mu_1`) |
| `\mathcal K` (shell space) | `\mathcal K` | | kept |
| `\epsilon` in the width budget | `\epsilon` | requested full width, `0<\epsilon<1` | kept |
| `k` (Taylor order) | `k` | | kept (`k` is also the hopping column in `cp-tilt`; the node says so) |
| `D=a+b+iH_F`, `K=I-2aD^{-1}` (section 7) | `\Omega=a+b+\mathrm i\mathcal H_F`, `\mathsf K=I-2a\Omega^{-1}` | | `D`, `H`, `K` clash |
| `Q,C^*,QC^*` readouts, `c=1,4,4` | `\Theta,C^*,\Theta C^*`, `c=1,4,4` | readouts of the certificate | `Q_d` reserved |
| `A^{V}_{10}(0.1J)-p^{V}_{B_{11}}(0.1J)` | `\mathcal A^{V}_{10}(0.1J)-p^{V}_{B_{11}}(0.1J)` | paired patch difference | `A` is the adjacency |
| `Z=\mathbb E_\mu w`, `w(v)`, `f(v)=p^{\rm A}_{\rm ring}(v)` (tilted heat-bath experiment) | `\mathsf Z_{\rm tilt}=\E w`, `w`, `f` | | `Z_h` is reserved with an index; the sans-serif marks the normaliser |

| `Y` (randomised estimate of the escape of one field; stratified rounding of the first width-`10^{-3}` enclosure) | `\widehat Y` | `\widehat Y` of `cp-debias` (c) and `cp-numerics` | `\widehat{}` marks an estimator; `Y=\Im g` is `\mathsf Y` in `cp-minorisation`; `\hat h_j` of the certificate is the report's own |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 1 steps 1 to 2, display (1) (recursion) | cp-balls | (1) |
| section 1 step 3, display (2) (exact image) | cp-balls | (2) |
| section 1 step 4, display (3) (diameter) | cp-balls | (3) |
| section 1 step 6, display (4) (tail), replacement budget of REVIEW51 section 1 | cp-balls | (4) and the displays of (f) |
| section 2 step 1, display (5) | cp-source | (1) |
| section 3 steps 1 to 4, display (6) | cp-sampler | (1) |
| section 3 step 4, display (7) | cp-sampler | (2) |
| section 3 steps 5 to 6, display (8) | cp-debias | (1) |
| section 7 step 4, last bullet (rounding identity) | cp-debias | (2) |
| section 4 | cp-plateau | (none numbered) |
| section 5 step 1 | cp-cylinder | (1) |
| section 5 steps 2 to 6, displays (9), (10), (11) | cp-tilt | (1), (2), (3) |
| section 6 | cp-minorisation | (1), (2), (3) |
| section 7 steps 1 to 3 | cp-certificate | (1) to (4) |
| section 8 tables and REVIEW51 section 8 | cp-certificate (frozen inputs) and cp-numerics (sampled and floating point) | tables |
| section 9, summary item 7 | cp-open | (none) |
