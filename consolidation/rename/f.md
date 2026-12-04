# Rename table for prefix f (REPORT3, referee REVIEW3)

REPORT3 works in physical units. It never uses the dictionary's `h = J/sigma` or `ell = log(sigma/J)` in
their reserved meaning. Hopping time is `a = Jt`, small parameter is `epsilon = 1/(sigma t)`, and `b = sigma^2 t^2`
(deduced by the inventory from "a = (J/sigma) sqrt b"; it is not the dictionary's base `b_*`). These are kept.
Letters used locally and not reserved (for example `D`, `W`, `K`, `N`, `S`, `a`, `b`, `l_i`, `q`, `u`, `s`) keep the
report's meaning inside each node; a node defines them in its statement.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\tau(u)` (spanning-tree sum, with the factor J per edge) | `\treepoly_J(u)=J^{N-1}\treepoly(u)` | sum over spanning trees of the product of `J u_i u_j` | dictionary `\treepoly` has no J; `tau` is reserved |
| `\tau_i`, `\tau_i^\pm` (boson plus fermion occupation) | `\varsigma_i`, `\varsigma_i^\pm` | `|phi_i|^2 + bar chi_i chi_i` | `tau` is reserved |
| `h_i = J(Au)_i/u_i` (local field) | `\omega_i` | local field of a ray | `h` is reserved |
| `\bar h = N^{-1} sum h_i` | `\bar\omega` | mean local field | `h` is reserved |
| `\operatorname{diag}h` in `K_s` | `\operatorname{diag}\omega` | same | `h` is reserved |
| `h = (1-s)y` in (5) | `\zeta=(1-s)y` | rescaled shared occupations | `h` is reserved |
| `h(l,\theta)=\psi^*H_0\psi` | `\mathcal H(l,\theta)` | hopping energy of a normalized vector | `h` is reserved |
| `h` (summation index of the hop count in (9)) | `n` | number of hops | `h` is reserved |
| `h` in `(h/|c|)^{1/D_*}` (sublevel value) | `\upsilon` | sublevel value | `h` is reserved |
| `d` (graph distance of a landing, section 3) | `\mathfrak d` | graph distance | `d` is reserved (`d = |x|_inf`) |
| `d = d(i,j)` (graph distance, section 6.3) | `\mathfrak d` | graph distance | same |
| `d` (normal coordinate in (20)) and `d_\pm` | `\varpi`, `\varpi_\pm` | normal coordinate | `d` is reserved |
| `d` (unit diagonal direction, section 6, entries `d_i`) | `\mathbf n`, entries `n_i` | fixed direction in potential space | `d` is reserved |
| `\ell^1` (spatial norm) | "1-norm over sites" | spatial total-variation norm | `ell` is reserved |
| `C_{ox}` (cofactor) | `\cof_{ox}` | cofactor deleting row o, column x | `C` with subscripts is reserved (`C_d`); macro exists |
| `C = S\cap S'` and `c=|C|` | `\mathcal C`, `c` | common support of two faces | avoid clash with `\cof` |
| `T` (spanning tree in `tau(u)`) | `\mathfrak t` | spanning tree | `T` is reserved; dictionary uses `\mathfrak t` |
| `T` (connection from retained pair to complement, section 6.2) | `Y` | coupling block in the Schur complement | `T` is reserved |
| `M = iJA` (superfield hopping matrix) | `\Omega=\ii JA` | hopping matrix at unit time | `M` is reserved |
| `S_M` | `S_\Omega` | action `\bar\phi\Omega\phi+\bar\chi\Omega\chi` | follows `M` |
| `M` (truncation level `M=C_0\sqrt{\log(1/\eta)}`) | `\Theta` | bound on `max_i |V_i|` | `M` is reserved |
| `v_i` (visit counts of a word) | `n_i` | number of occurrences of `i` in a word | `v_x` is reserved (disorder) |
| `v` (number of selected occupations in (9)) | `\nu` | count of selected occupations | same reason |
| `v = 1+j/8` (shell parameter in the shell estimate) | `w_j = 1+j/8` | shell value | `v` collides with `v_x` |
| `L = 2v-3/4` (enlarged simplex) | `L_j = 2w_j-3/4` | side of the enlarged simplex | collides with `L(a)` in the same node |
| `v` (diagonal tilt `e^{v\cdot l}` in section 1 item 2) | `\upsilon` | diagonal tilt vector | `v_x` is reserved |
| `\kappa = 2b/N-16a` | `\varkappa=2b/N-16a` | margin in the shell estimate | `kappa(tau)` is reserved |
| `\lambda`, `P_\lambda(C)` etc. (eigenvalue of the cut adjacency, Laplace parameter, eigenvalue of `K_s`, spectral variable) | `\mu`, `\Sp_\mu(C)`, `\Sp_{\{\mu\}}(H)` | spectral parameters | `lambda(tau)` is reserved |
| `\mu_i = |\psi_i|^2`, `\mu(v)-\mu(u)` (moment map) | `\mathfrak m_i`, `\mathfrak m(w)-\mathfrak m(u)` | occupations of a vector | `mu` now stands for an eigenvalue |
| `\mu_v` (spectral measure of the source in section 7.4) | `\mu^{\circ}_{V_o}` | scalar spectral measure of the source site at source potential `V_o` | `mu` now stands for an eigenvalue |
| `A_d(a,x)`, `B_d(a,x)` (coefficients in (8)) | `\mathcal A_d(a,x)`, `\mathcal B_d(a,x)` | coefficients of the large-b expansion | `A` is the adjacency matrix; `B` is the matrix of (1) |
| `A(q,u,\theta,\theta')`, `A_0` (amplitude in the tilted Gaussian) | `\mathcal A(q,u,\theta,\theta')`, `\mathcal A_0` | smooth amplitude | `A` is the adjacency matrix |
| `H_k = (2\pi)^{r/2}/\sqrt k` | `\Gamma_k` | Gaussian constant | `H` is the Hamiltonian |
| `J_n` (Bessel functions) | `\mathcal J_n` | Bessel function of order `n` | `J` is the hopping |
| `F_B(l)`, `F`, `F_{ij}`, `F(v)` | `\mathcal F_B(l)`, `\mathcal F`, `\mathcal F_{ij}`, `\mathcal F(v)` | torus integral, test coefficients, concave sum of levels | `F(z)` is the bridge-range law |
| `\rho(V)` (joint Gaussian density of the potentials in the stationary-phase integral) | `\varrho(V)=\prod_i\rho_\sigma(V_i)` | joint density of `V` | `rho` is the standard Gaussian density |
| `u`, `v` (matched pair of vectors in section 4, `v_i=\sqrt{l_i}e^{i\theta'_i}`) | `u`, `w` | the two vectors | `v_x` is reserved |
| `v` (common mean potential on the site set `D`, section 8) | `\bar V` | common mean of the potentials on `D`; `H(\bar V)=H(0)+\bar V\one_D` | `v_x` is the disorder vector and appears in the same node |
| `v` (variable source potential in section 7.4) | `V_o` | potential at the launch site | `v_x` is reserved |
| `w=(H_{io})_{i\ne o}` (hopping column in section 7) | `\varphi` | hopping column of the launch site | `w` is the weight `w_s(l)` in the same node |
| `P_D`, `P_B` (site projections) | `\one_D`, `\one_B` | multiplication by the indicator of the set | `P_R` is the escape probability and `\Sp` the spectral projections |
| `P_\pm` (spectral projections on `H\lessgtr0`, referee) | `\Sp_{\pm}` | spectral projections | dictionary |
| `P(V)` (product of slope-gap factors, section 6) | `\Xi(V)` | degree-`D_*` polynomial | avoid clash with numerator `P(z)` |
| `p(E,V)=\det(E-H)`, `p_r`, `p_E` | `\mathfrak p(E,V)`, `\mathfrak p_r`, `\mathfrak p_E` | characteristic polynomial | `p_t` is the population |
| `P(\eta)=\sum_m P_m e^{im\cdot\eta}` | `\mathcal P(\eta)=\sum_m\mathcal P_me^{\ii m\cdot\eta}` | cofactor amplitude | avoid clash with `P` projections |
| `U(t)_{xo}`, `U(s)_{xo}` (amplitude) | `\mathcal U(t)_{xo}` | `(e^{-itH})_{xo}` | `U_d` is reserved |
| `U_x(E)`, `U_o`, `U` in (16) | `\mathcal U_x(E)`, `\mathcal U_o`, `\mathcal U` | vector of the infinite-volume formula | `U_d` is reserved |
| `U=S\cup S'` (union of two faces) | `\Sigma=S\cup S'` | union of the supports | `U_d` is reserved |
| `L`, `U` (levels below and above the cut) | `\mathcal I_-`, `\mathcal I_+` | index sets of the lower and upper levels | avoid `L`, `U` clashes |
| `L` (edge-weighted Laplacian, section 7) | `\mathcal L` | weighted Laplacian | `L` is the box size and `L(a)` |
| `\Phi^\pm`, `D\Phi` (superfield) | `\Xi^\pm`, `D\Xi` | pair of commuting and odd fields at each site | `\Phi_t` is the channel |
| `H_F(d)`, `H_{ij}` (traces in the cone-tip calculation) | `\Psi_F(\varpi)`, `\Psi_{ij}` | half-line integrals of the test | `H` is the Hamiltonian |
| `\operatorname{sinc}` | `\sinc` | `sin z/z` | macro |
| `\tau`-polynomial `|\tau(u)|` | `\abs{\treepoly_J(u)}` | absolute tree sum | see first row |
| `\rho_\sigma` | `\rho_\sigma` | density of `N(0,sigma^2)` | agrees with dictionary; `\norm{\rho_\sigma}_\infty=1/(\sqrt{2\pi}\sigma)=M/\sigma` |
| `\mathbb E`, `\mathbb P`, `G(z)` | `\E`, `\Prob`, `G(z)` | expectation, probability, `(H-z)^{-1}` | agrees |

Kept without change (local to the nodes that define them, not reserved): `D` (several meanings, each defined in the
node), `B` (matrix of (1), observation box in `f-cut`), `W`, `K`, `N`, `S`, `a`, `b`, `l_i`, `q`, `Z`, `Q` (Ward
operator), `k`, `r`, `s`, `v` in `f-cut`, `\epsilon`, `\gamma`, `\beta_N`, `D_*`, `\delta_{\min}`, `T_L`.

Note: in the node `f-intensity` the scalar spectral measure of the source at source potential `V_o` is
written `\mu^{\circ}_{V_o}` (report: `\mu_v`).

## Displays

The node displays are numbered by hand, restarting in each node.

| report display or section | node id | node display number |
|---|---|---|
| (1), section 1 items 1-4 | f-measure | (1) |
| word-weight display, section 1 item 2 | f-measure | (2) |
| torus representation, section 2 item 2 (statement of the face density) | f-measure | (3) |
| (2), section 2 item 1 | f-measure | (4) |
| smooth sphere formula, section 2 (the unnumbered display for `\mathcal I` and the formula after it) | f-measure | (5) |
| (5), (6), (7), (8), section 3 items 1-3 | f-expansion | (5), (6), (7), (8) |
| (3), one page and section 3 item 3 | f-expansion | (3) |
| (9), section 3 item 4 | f-expansion | (9) |
| section 3 item 6 (shell bound, in words) | f-expansion | (10) |
| (10), section 4 item 1 | f-stationary | (1) |
| (11), section 4 item 3 | f-stationary | (2) |
| section 4 item 5 stationary-phase display | f-stationary | (3) |
| matched phase `t\Phi=\sum_ek_e\sin(\Delta_e\eta)` | f-stationary | (4) |
| common-angle average `\sum_m P_m\sum_{\partial n=-m}\prod_eJ_{n_e}(k_e)` | f-stationary | (5) |
| tilted normal Gaussian display, section 3 item 2 | f-stationary | (6) |
| (12), section 5 item 2 | f-density | (1) |
| (13), section 6 | f-gap | (1) |
| (14), section 6 item 5 | f-gap | (2) |
| unnumbered remainder display of section 6 together with (4) of the one-page summary | f-gap | (3) |
| population formula of section 7 item 1 | f-intensity | (1) |
| (15), section 7 item 2 | f-intensity | (2) |
| (16), section 7 item 3 | f-intensity | (3) |
| (17), "A limit involving only finite simplices" | f-intensity | (4) |
| (18), section 8 item 1 | f-superfield | (1) |
| (19), "Retarded and advanced fields" item 1 | f-superfield | (2) |
| (22), "An actual fermionic cancellation" item 1 | f-superfield | (3) |
| (20), "Why a hard superconstraint is insufficient" item 1 | f-obstructions | (1) |
| (21), "Horospherical coordinates" item 3 | f-obstructions | (2) |
| (24), "A positive source response" item 2 | f-cut | (1) |
| (25), item 3 | f-cut | (2) |
| benchmark display, "A benchmark application" | f-cut | (3) |
| (26), item 4 | f-cut | (4) |
| (23), "An actual fermionic cancellation" item 3 | f-target | (1) |
