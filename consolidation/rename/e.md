# Rename table for prefix e (REPORT.md and REVIEW.md of `theory/large_t/`)

Report conventions that are kept: `H=-JA+V` with `V_x` independent `N(0,sigma^2)` (so `V_x = sigma v_x`), physical energies, `a=Jt`.
Two systematic changes: the launch site `0` is written `o`; the imaginary unit and Euler's number are written `\ii` and `\ee`; the expectation `\mathbb E` is `\E`; `dy` is `\dd y`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `0` (launch site; `\delta_{i0}`, `\psi_i(0)`, words "from 0 to x") | `o` | launch site | dictionary names it `o` |
| `\ell_i`, `\ell'_i`, `\ell` | `l_i`, `l'_i`, `l` | residence-time fractions (ket, bra), `sum l_i = 1` | `\ell = log(sigma/J)` is reserved; the dictionary writes `l_x` for residence times (here normalised to total one) |
| `b = sigma^2 t^2` | `\mathsf b` | variance parameter of the bridge | dictionary uses `b` (with `b_\ast`) for the strong-disorder base and says other reports write `b` for it |
| `h(s)`, `h_n`, `h_0=u` (e-saddle); `h(u)=-2J cos k(u)` (e-square) | `\chi(s)`, `\chi_n`, `\chi_0=u`; `\chi(u)=-2J\cos\theta(u)` | site-indicator difference and its temporal modes; transverse dispersion | `h = J/sigma` is reserved |
| `h = m+n` (total degree, e-count, e-cesaro) | `\nu` | total hopping degree of a word pair | `h` reserved |
| `\xi_n` (bridge amplitudes) | `\varphi_n` | independent standard normal amplitudes | `\xi` reserved (`\xi=\tau/\sqrt d`) |
| `d_j` (jump of `h` at `s_j`) | `\zeta_j` | jump `\chi(s_j+)-\chi(s_j-)` | `d` reserved |
| `d = r+e` (exponent of `(sigma t)^{-d}`) | `\varpi` | power exponent `r+e` | `d` reserved (distance) |
| `d_i = \sum_j k_{ij}` | `\omega_i` | outdegree of site `i` in the edge-multiplicity matrix | `d` reserved |
| dummy index `d` in `\sum_{d\ge m}` (e-square) | `j` | summation index | `d` reserved |
| `m = R+1` (e-square, e-front) | `d` | longitudinal distance = `R+1` | the dictionary names `R+1` as `d` |
| `A_m=(Jt)^m/m!` | `\Lambda_d` | clean factorial scale | `A` reserved (adjacency) |
| `\delta_m = t^2/m` | `\delta_d = t^2/d` | scaling parameter | follows `m -> d` |
| `c_{m,l}` | `c_{d,l}` | word count coefficient | follows `m -> d` |
| `M(k)` (word count) | `\Omega(k)` | number of words with edge counts `k` | `M = 1/sqrt(2 pi)` reserved |
| `M_n(q)` (cone quadrature) | `\mu_n(q)` | half-line Fourier moments | letter `M` reserved |
| `M(s)=\|E D_s\|` (e-front) | `\Theta(s)` | norm of the mean block error | letter `M` reserved |
| `M` (number of sites of a patch, e-gap) | `N` | number of sites | letter `M` reserved |
| `\tau_x(k)` | `\treepoly_x(k)` | sum over directed spanning trees into `x` of products of edge multiplicities | dictionary: spanning-tree polynomial is `\treepoly`; `\tau` reserved |
| `P`, `Q` (words, e-cone) | `\mathfrak p`, `\mathfrak q` | ket and bra nearest-neighbour words | `P_R`, `Q_d` reserved; `\Sp` is spectral projection |
| `P` (site pinching, e-square) | `\mathcal P` | site pinching map | letter `P` reserved |
| `S_P`, `S_Q`, `I_{PQ}` | `S_{\mathfrak p}`, `S_{\mathfrak q}`, `I_{\mathfrak p\mathfrak q}` | supports, scalar integral | follows `P,Q` |
| `E = S\setminus C` | `\mathcal X` | exclusive sites | `E` is the energy and `\E` the expectation |
| `v_i`, `w_i` (numbers of dwell intervals at `i`, ket, bra) | `\alpha_i`, `\alpha'_i` | visit numbers | `v_x` reserved (disorder) |
| `v` (shell lower edge, e-count) | `\varsigma` | `\varsigma = 1+j/8` | `v_x` reserved |
| `v` (velocity, e-front) | `\mathfrak v` | `R/t \to \mathfrak v` | `v_x` reserved |
| `T` (spanning tree, e-tree) | `\mathfrak t` | directed spanning tree into `x`; `q_T -> q_{\mathfrak t}` | `T` reserved (window); dictionary writes `\mathfrak t` |
| `T` (transverse hopping, e-square) | `L_\perp` | transverse hopping operator | `T` reserved |
| `F(\delta)` (e-square limit) | `\Psi(\delta)` | limit function of eq. (5) | `F` reserved (bridge-range law) |
| `F(s)=e^{isJA}`, `U(s)=e^{-isH}` (e-front) | `\mathcal U_0(s)`, `\mathcal U(s)` | clean and disordered propagators | `F` reserved; `U` kept distinct from `U_d` |
| `J_n` (Bessel function) | `\mathcal J_n` | Bessel function of the first kind | `J` reserved (hopping) |
| `K_0(u)=J_0(2Ju)^2` | `\mathcal K(u)` | return-amplitude kernel | `K_0(h^2)` is the dictionary's soft step width |
| `e(s)` (block error) | `\epsilon(s)` | sup of the root-mean-square block error | avoids clash with Euler's `\ee` |
| `C_J` (constants, e-front) | `c_J` | constants depending on `J` | `C_d` reserved |
| `v_1(s)` (first Born vector) | `\upsilon_1(s)` | first Born vector | `v_x` reserved |
| `\lambda` (eigenvalue of `A_c`) | `\mu` | `A_c u=\mu u` | `\lambda(\tau)` reserved |
| `g_{ij}=E_j-E_i`, `g=2J\lambda` | `\Delta_{ij}`, `\Delta=2J\mu` | eigenvalue gaps | `g` is the dictionary's endpoint coupling / Gaussian |
| `v, w` as site indices (e-gap) | `y, y'` | sites | `v_x` reserved |
| `\kappa` (similarity growth, `\sinh\kappa=m/(2Jt)`) | `\vartheta` | growth rate of the diagonal similarity | `\kappa(\tau)` reserved |
| `k` (transverse momentum, e-square; two-dimensional momentum `k`, e-front) | `\theta` | momentum | avoids `k_d`; `k` kept for `\lvert S\rvert` and edge counts `k_{ij}` |
| `s_i = \pm1` (signs of an orthant, e-cone) | `\eta_i` | orthant signs `u_i=\eta_i x_i` | `s` is the cone sum in the same node |
| (no report symbol) window start (e-cesaro) | `\bar t_\nu` | start of the window integral at degree `\nu` | local symbol, introduced here (the report has no name for it) |
| `\Pi(x,0)` | `\Pi_{xo}` | pointwise finite-volume plateau | dictionary writes `\Pi_{xo}` |
| `\rho=\sigma/J` (REVIEW only) | `\sigma/J` written out | ratio of scales | `\rho` reserved (Gaussian density) |
| spatial `\ell^1` norm | `\norm{\cdot}_1` ("one-norm") | `\sum_x\lvert f(x)\rvert` | `\ell` reserved |
| sites named `A`, `B`, `O`, `X` in examples | explicit coordinates | plaquette corners | `A` reserved (adjacency); `X` also used otherwise |
| `\beta = 24\log(3/e)` | `\beta = 24\log(3/\ee)` | constant | unchanged apart from `\ee` |

Symbols kept although the letter occurs elsewhere: `a=Jt`; `r`, `k`, `c`, `C`, `S`, `K`, `B(u;L)`, `u`, `s`, `L`, `y`, `z`, `\mathcal C_t(x)` (signed count), `D_S(l)`, `D_s`, `A_c`, `\mu_x` (spectral measure, e-cesaro), `\mu` (variance-split parameter, e-split), `\rho_\sigma` (density of `N(0,sigma^2)`, as in the dictionary), `\delta_{ij}` (Kronecker), `E_i` (eigenvalues). Each is local to its node and defined in its statement.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| REPORT sec. 1, item 1 (action) | e-saddle | (1) |
| REPORT sec. 1, item 1 (shift `z^*`) | e-saddle | (2) |
| REPORT sec. 1, item 2 (truncation factor, tail sum) | e-saddle | (3), (4) |
| REPORT sec. 2.1 (pair term; no number in the report) | e-cone | (1) |
| REPORT sec. 2.2, definition of `B(u;L)` (no number) | e-cone | (2) |
| REPORT (1), sec. 2.2 | e-cone | (3) |
| REPORT sec. 2.3 (leading term and first correction; no number) | e-cone | (4) |
| REPORT sec. 2.6 (leading polynomial; no number) | e-cone | (5) |
| REPORT (2), sec. 2.5 | e-cone | (6) |
| REPORT sec. 2.6 (quadrature; no number) | e-cone | (7) |
| REPORT sec. 2.4 (examples) | e-cone | remark `Not refereed.` (no number) |
| REPORT (3), sec. 3 claim | e-count | (1) |
| REPORT sec. 3 step 3 (first exterior shell) | e-count | (2) |
| REPORT sec. 3 step 4 (finite-degree bound) | e-count | (3) |
| REPORT (4), sec. 4.1 | e-tree | (1) |
| REPORT sec. 4.2 (current form; no number) | e-tree | (2) |
| REPORT sec. 4.3 (skeleton sum; no number) | e-tree | (3) |
| REPORT sec. 4.3 (inclusion-exclusion) | e-tree | (4) |
| REPORT sec. 4.4, 4.5 | e-tree | remark `Not refereed.` (no number) |
| REPORT (5), sec. 5 | e-square | (1) |
| REPORT sec. 6.1 (block bounds; no number) | e-front | (1) |
| REPORT (6), sec. 6.2 | e-front | (2) |
| REPORT (7), sec. 6.4 | e-front | (3) |
| REPORT sec. 7.1 | e-gap | (1) |
| REPORT (8), sec. 7.2 | e-gap | (2) |
| REPORT sec. 7.3 (Hessian; leading term) | e-gap | (3), (4) |
| REPORT sec. 8.3 | e-cesaro | (1) evaluation, (2) error, (3) spectral plateau |
| REPORT sec. 8.1 | e-split | none (itemised list in the statement) |
| REPORT sec. 9 table | e-reference | table in the statement |
| REPORT sec. 8.2, table after sec. 8.4 | e-obstructions | table in the statement (no number) |
