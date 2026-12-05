# Rename table for prefix fm (REPORT47, referee REVIEW47)

All nodes of this prefix concern the disorder-averaged channel with `H=-JA+\sigma\operatorname{diag}(v)`, `v_x` independent standard
Gaussians, `J,\sigma>0`, in physical units unless a node says otherwise (`J=1` units in `fm-return` and `fm-positivity`;
`\sigma=2.309` in `fm-numerics`). Letters not listed are the report's and local to the node that uses them.

**Clock rate and height.** REPORT47 already writes `\lambda` for the physical Abel clock rate (an inverse time) and `b` for the
physical resolvent height, `\lambda=2b`, and `s=\lambda^2` for the squared clock rate (its section 2 notes that the height is
"called `\eta` in BRIEF47's height list"). The dictionary writes `\lambda` for the clock rate as well (entry "Abel average of the
escape at a clock rate"), so no change of symbol is needed: **the symbol `\eta` is not used in any node of this prefix**, and the
warning of the dictionary (the groups `tn`, `sp`, `mm` write `\eta` for the clock rate and `b` for the height) does not apply. Each node
states which of the two it uses: `fm-tree`, `fm-reflection`, `fm-leaf`, `fm-numerics` use the resolvent height `b` (and say that
`\lambda=2b`); `fm-return`, `fm-positivity`, `fm-ladder` use the clock rate `\lambda` (and say that the height is `b=\lambda/2`);
`fm-kernel` uses a Laplace variable `p` (an inverse time). In `fm-leaf` the dimensionless `a=b/\sigma` is the width of the
group `a`/`q`/`tn`, not the clock rate. The report's `\lambda_{\min},\lambda_{\max}` (`fm-ladder`) are clock rates.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `A_R(\lambda)`, `A_{10}(\lambda)` | `\mathcal A_R(\lambda)`, `\mathcal A_{10}(\lambda)` | Abel average of the escape at the clock rate `\lambda` | `A` is the adjacency; the dictionary writes `\mathcal A_R(\lambda)` |
| `F(s)` (Abel transform of a gap measure), `F_{\rm stay}`, `F_{\rm even}`, `F_{\rm odd}`, `F_\pm` | `\mathcal F(s)`, `\mathcal F_{\rm stay}`, `\mathcal F_{\rm e}`, `\mathcal F_{\rm o}`, `\mathcal F_\pm` | Abel transforms | `F` is reserved |
| `F_V(g)=(I+gV)^{-1}g` | `\mathcal F_V(g)` | merge map | `F` is reserved |
| `d_B` | `\mathsf d_B` | `\sum_{y\in B}\lvert yy,1\rangle` | `d` is reserved (`d=R+1`) |
| `d_m` (available degree in the squared gap) | `\mathsf d_m` | degree | `d` is reserved |
| `d_a=\lceil(k+1)/2\rceil` | `\mathsf d_{\rm a}` | visits per child | `d` is reserved |
| `d_*=\tanh(1/2)` | `\mathsf d_*` | constant of the ladder bound | `d` is reserved |
| `d(r)=\tanh(r/(2m))` | `\theta(r)` | local tanh function in `fm-ladder` | `d` is reserved; `\mathsf d_*` is used for the constant |
| `d=\pi/T` (frequency step) | `\mathsf g` | grid step of the frequencies `\omega_j` | `d` is reserved |
| `d` (degree of the trigonometric polynomial, section 7 step 4) | `\mathfrak d` | degree `\le3m` | `d` is reserved |
| `h(u)=P_{10}(-\log u)`, `h` (feedback right side), `h` (mesh in the forward differences), `h_v=1/c` | `\mathsf p(\mathsf u)`, `\mathsf h`, `\mathsf h`, (not used) | local objects | `h=J/\sigma` is reserved |
| `\ell_j(s)` (cardinal functions (11)) | `\Lambda_j(s)` | cardinal functions | `\ell` is reserved |
| `R_b`, `R_0` (absorbing inverses) | `\mathcal R_b`, `\mathcal R_0` | inverses with absorbers | `R` is reserved (`R=d-1`); `B_R` keeps its meaning |
| `C=US_{ii}`, `T=(I+C)/2` | `C_{\rm s}`, `T_{\rm s}` | relaxed iteration | `T` is a time; the referee's own subscript `s` is adopted; `C` stays the exterior coupling in `fm-tree` |
| `M_{ij}=s\nu_{i+j}+\nu_{i+j+1}` | `\mathsf N_{ij}` | Gram-type matrix of the Gauss value | `M` is reserved (`M=1/\sqrt{2\pi}`) |
| `M_b=\lceil64/b\rceil` | `\mathfrak m_b` | number of energy midpoints | `M` is reserved |
| `b_i=\nu_i` (vector in `b^{\mathsf T}M^{-1}b`) | `\mathfrak b_i` | moment vector | `b` is the resolvent height |
| `H_0`, `H_{\rm c}`, `H_d`, `H_{\rm joined}` | `\mathcal H_0`, `\mathcal H_{\rm c}`, `\mathcal H_{\rm del}`, `\mathcal H_{\rm joined}` | block, core, site-deleted, joined Hamiltonians | `H` is the Hamiltonian of the lattice (same pattern as `mm`) |
| `H_\alpha` (Hermite polynomials, multi-index `\alpha`) | `\mathrm{He}_\beta` (multi-index `\beta`) | probabilists' Hermite polynomials | `H` is the Hamiltonian; `\alpha` is the clock-rate ratio `\lambda/J` in `fm-return` (the referee's own letter) |
| `H_k=\sum_{i\le k}1/i` | `\mathfrak H_k` | harmonic number | `H` is the Hamiltonian |
| `P` (inclusion of the retained coordinates, section 3) | `\iota` | isometric inclusion | `P` is reserved (`P_R`, `\Sp`) |
| `P(v)` (polynomial, section 5) | `\mathcal P(v)` | polynomial | `P` is reserved |
| `P` (site-diagonal population projection, section 8), `Q=I-P` | `\Theta`, `\Theta^\perp` | population projection and its complement | `P` and `Q` are reserved (`P_R`, `Q_d`) |
| `Q` (orthogonal landing projection, section 4 step 6) | `\mathcal Q` | landing projection | `Q` is reserved (`Q_d`) |
| `U_i` (ceilings, section 6 step 6), `U_\pm`, `L_\pm` (quadrature enclosures) | `\mathsf U_i`, `\mathsf U_\pm`, `\mathsf L_\pm` | upper and lower endpoints | `U_d` is reserved; `L` is the pair generator |
| `\rho_*=(M/\sigma)\exp[-(\lvert E\rvert+\sigma)^2/(2\sigma^2)]` | `\varphi_*` | lower bound of the density of the detuning | `\rho` is the Gaussian density (it keeps that meaning in the contour rule of `fm-leaf`) |
| `\xi` (positive measure in the Stieltjes class, referee) | `\zeta` | measure `\dd\zeta(t)` | `\xi` is reserved |
| `a+b/y+\int(y+t)^{-1}\dd\xi(t)` | `a_0+b_0/y+\int(y+t)^{-1}\dd\zeta(t)` | ordinary Stieltjes class | `a`, `b` are used elsewhere in the node and `b` is the height |
| `\tau` (uniform probability on `[0,\pi/(8T)]`) | `\varpi` | uniform law | `\tau` is reserved |
| `\alpha_x` (Hermite index at the site `x`, section 6 step 7) | `\beta_x` | Hermite multi-index | the referee uses `\alpha` for `\lambda/J` |
| `v` (vector `\Omega_o` in the polarization), `u=d_B/\sqrt m` | `\Omega_o`, `u_B` | polarization vectors | `v_x` is the potential; `u` is also the clock variable |
| `u=e^{-t}` (clock variable, section 6 step 6) | `\mathsf u` | clock variable | `u` is the vector `u_B` and a detuning elsewhere |
| `s` (detuning of the one-site Green function, section 4 step 1; referee `s`) | `s` | detuning `\sigma v-E` | kept, local to `fm-reflection` (the squared clock rate `s` does not occur in that node) |
| `g` (one-site Green function) | `\mathsf g` | `(\sigma v-E-\ii b)^{-1}` | `g` is the port or boundary response in the same node |
| `w` (coupling vector of the deleted site, section 5) | `\mathsf w` | coupling vector | `w_\Sigma`, `w_i` are Wasserstein distances in `fm-tree`; `w=\sigma/J` in the `ft` nodes |
| `Y_j` (auxiliary states of the history algorithm, section 11) | `\mathsf Y_j` | auxiliary matrix states | the report also writes `Y=pI+\widehat K_v` in section 8 |
| `B(y)=\prod(y-s_j)/D(y)`, `D(y)=\prod(y+s_j)` (section 7) | `\mathsf B(\mathsf y)`, `\mathsf D(\mathsf y)` | Blaschke-type quotient and product | `B` is the detector ball; `D` is used for dimensions in `fm-reflection`; `y` is `\mathsf y` in `fm-ladder` (`y` is the squared time in `fm-positivity`) |
| `y=(s-c)/(s+c)` (panel variable), `y_0` | `\mathsf y`, `\mathsf y_0` | panel variable | `y` is a site in `fm-reflection` and the squared time in `fm-positivity` |
| `D(v)=\prod\lvert v-p_j\rvert^2` (section 5) | `\mathsf D(v)` | prescribed denominator | as above |
| `B_v(t)`, `K_v(t)`, `K_{\rm eff}`, `C`, `\mathcal S`, `Y`, `D_{ij}`, `c`, `p_*` (section 8) | same | as in the report | kept; `fm-kernel` has no detector ball, so `B_v` is not confused with `B_R`; `\Pi_v` is the dictionary's sample population matrix |
| `K_{32}`, `c_d`, `m_i`, `a_i`, `u_i`, `f`, `f_{\rm A}` (section 6) | same | as in the report | kept (`f_d` and `K` with other subscripts do not occur) |
| `\lambda`, `s=\lambda^2`, `b`, `W`, `X`, `U`, `S`, `V`, `\mu`, `\nu`, `m`, `n`, `k`, `L`, `\Omega_o`, `\Omega`, `T`, `\gamma`, `\epsilon`, `\delta` | same | as in the report | kept; `\Omega` is a frequency in `fm-ladder` and the vector `\Omega_o` is the launch vacuum in `fm-return`, `fm-positivity` (different nodes) |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3 (1) | `fm-tree` | (1) |
| section 3 (2) | `fm-tree` | (2) |
| section 3 (2a) | `fm-tree` | (3) |
| section 4 (3) | `fm-reflection` | (1) |
| section 4 (4) | `fm-reflection` | (2) |
| section 4 step 6 (unnumbered formula for `Gf`) | `fm-reflection` | (3) |
| section 11 second bullet (unnumbered derivative bound) and REVIEW47 section 2 step 6 | `fm-reflection` | (4) |
| section 5 (6) | `fm-leaf` | (1) |
| section 5 (5) | `fm-leaf` | (2) |
| section 5 step 4 (unnumbered contour rule, error `6e^{-2t}`) | `fm-leaf` | (3) |
| section 6 (7) | `fm-return` | (1) |
| section 6 (8) | `fm-return` | (2) |
| section 6 (9) | `fm-return` | (3) |
| section 6 (10) | `fm-return` | (4) |
| section 6 step 6 and REVIEW47 section 4 step 6 (envelope integral at the rate `0.3J`) | `fm-return` | (5) |
| section 6 table (squared-gap degree, three rates) | `fm-return` | statement (c) |
| section 6 step 7 (the five coefficients, the Laplace square, the variances) | `fm-positivity` | statement and parts (a) to (c); the clock-averaged variance is (1) |
| section 7 (11) | `fm-ladder` | (1) |
| section 7 (12) | `fm-ladder` | (2) |
| section 7 (13) | `fm-ladder` | (3) |
| section 7 (14) | `fm-ladder` | (4) |
| section 8 (15) | `fm-kernel` | (1) |
| section 9 (tables, steps 1 to 5) | `fm-numerics` | statement (tables) |
| sections 11 and 12 | `fm-open` | statement (a) to (d); numerical content of the F1 bullet in `fm-numerics` |

## Added by the audit (consolidation/audit/fm.md)

| report symbol | node symbol | node | meaning | why |
|---|---|---|---|---|
| `\xi` (certified optimization slack, referee) | `\varsigma` | `fm-ladder` (b) | slack of the sample objective | `\xi` is reserved |
| `y=\Vert R_bW_ia\Vert` (section 4 step 4) | `\mathsf n` | `fm-reflection` step <2>1 | norm of the port response | `y` is a site in part (g) of the same node |
| `\Pi` (orthogonal projection, referee) | `\mathcal Q` | `fm-reflection` (g), `fm-positivity` step <1>2 | projection | `\Pi` is reserved (population matrix); in `fm-reflection` it is the same kind of object as the landing projection `\mathcal Q` of (e) |
| `\tau` (rescaling variable of the Laplace integral) | `\mathsf u` | `fm-kernel` step <1>5 | `t=\mathsf u/p` | `\tau` is reserved |

Display numbers: the clock-averaged variance of `fm-positivity` is (1) (it was (2) in the first transcription; there is only one numbered display).
