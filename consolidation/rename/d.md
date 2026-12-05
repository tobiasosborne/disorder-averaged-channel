# Rename table for prefix d (REPORT17, referee REVIEW17)

REPORT17 works in physical units (times `t`, `T` as in `H`; `a=Jt` or `JT`, `u=\sigma t`, `x=\sigma T` are
time formulas of the report, section 2), with energies in the spectral estimates divided by `\sigma`.
The report's section 2 lists its departures from the dictionary: `a,u,x` in time formulas; `P_i, E_{ij}, P_\lambda`;
`I_e, X_e, Z_e`; `[V,W]_{\rm lr}`; `\mathrm{id}, \Delta`. Each is decided below. Letters used locally and not reserved keep
the report's meaning inside each node, and a node defines them in its statement. `\Phi_\infty` is the report's name for the
atomic plateau `\Psi` of section 3; the node `d-structure` introduces both (`\Phi_\infty:=\Psi`).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `P_i` (site projection), `P_o` | `\mathcal P_i`, `\mathcal P_o` | `\lvert i\rangle\langle i\rvert` | `P` is the escape probability `P_R` and the report also uses `P(a)` (a function) and `P_\lambda`; the calligraphic letter is used in prefix `a` for a projection on sites |
| `P_\lambda=\mathsf P_{\{\lambda\}}` | `\Sp_{\{\lambda\}}` (written `\Sp_\lambda` where the report abbreviates) | eigenprojection of the sample `H` at eigenvalue `\lambda` | dictionary `\Sp_{\{E\}}`; the report says this is its local abbreviation |
| `P_{\rm pp}` | `\Sp_{\mathrm{pp}}` | projection onto the pure point subspace of the sample `H` | dictionary spectral projection |
| `P_k(v)` (list of atomic projections, step 3.3, 3.7) | `\Sp_k(v)` | `k`-th term of a measurable enumeration of the atomic projections | same |
| `P(a)=\sqrt\pi\int_0^aJ_0(2z)\,dz` | `\mathfrak p(a)` | transfer coefficient | `P` is the escape probability and the site projection; `p` is `\sqrt\pi h/2`, the fraktur letter is not used elsewhere in the record |
| `C(a)=-\frac{\sqrt\pi}{2}J_1(2a)` | `\mathfrak c(a)` | loss coefficient | `C_d(\tau)` is reserved |
| `H_1(a)=\frac{\sqrt\pi}{2}J_0(2a)` | `\mathfrak g(a)` | coherent edge-rotation coefficient | `H` is the Hamiltonian |
| `J_0`, `J_1` (Bessel functions of the first kind) | `\mathcal J_0`, `\mathcal J_1` | Bessel functions | `J` is the hopping |
| `B` (input operator in section 2, 3, 6 and 7) | `\varrho` | trace-class input (system, or system with reference) | the report itself says it reserves `\rho` for the Gaussian density; the dictionary writes `\varrho` for a density operator |
| `B_{i,u}=\lvert i\rangle\langle i+u\rvert` (section 7) | `\mathsf E_{i,u}` | matrix unit with offset `u` | `B` is renamed for the input; `E_{ij}` is the matrix unit and `\E` the expectation |
| `E_{ij}` | `E_{ij}` | matrix unit `\lvert i\rangle\langle j\rvert` | kept (report section 2) |
| `C_{uv}(j)`, `C(k)`, `C(k)_{uv}` (section 7) | `\mathsf C_{uv}(j)`, `\mathsf C(k)`, `\mathsf C(k)_{uv}` | array of coefficients of the local map and its symbol | `C_d(\tau)` is reserved |
| `B_C=\sum_{uvj}\lvert C_{uv}(j)\rvert` | `\beta_{\mathsf C}` | total modulus of the array | `B` is the input in the report |
| `D=W_a` or `V_{b,c}` (section 7) | `\mathcal D` | the map whose norm is computed | `D(h)` is the remainder of section 4 (kept as `D(h)`); the two are distinct objects |
| `d_n` (finite torus maximum, section 7) | `\delta_n` | maximum of the finite torus expression | `d` is the distance, reserved |
| `d_L`, `d_y` (section 5) | `\delta_L`, `\delta_y` | Duhamel costs | same |
| `d_i=\lvert\psi_i/\psi_r\rvert` (step 4.3) | `\omega_i` | ratio of amplitudes | same; `\delta=h^{1/4}` of step 4.5 is kept as `\delta` |
| `b_\ast=10^8(1+K_\ast)h^{5/4}+4B_\ast h^4` | `\beta_\ast` | uniform bound on the four-site moments | `\base=b_\ast=4Mh\ell` is reserved |
| `G(\mu)` (Gram matrix of a probability on the torus, section 7) | `\mathsf G(\mu)` | `5\times5` Gram matrix | `G(z)` is the resolvent; `G_N(x)` of section 5 keeps the report's symbol (a function of `x`, with a subscript) |
| `H_G(k)=G^{1/2}C(k)G^{1/2}` | `\Omega_G(k)` | symbol sandwiched by the Gram root | `H` is the Hamiltonian |
| `w_G=G^{1/2}\delta_0` | `w_{\mathsf G}=\mathsf G^{1/2}\delta_0` | internal vector of the zero Fourier block | notation |
| `\mathcal U` (constant of `h-certificate`) | `\mathcal U` | `4M\Gamma_h[4\cdot3^{51}/(1-\nu)](4h+1)+4` | kept; `U_d` is reserved only with the subscript `d` |
| `\theta`, `\nu`, `\alpha`, `\Gamma_h`, `c_s` | same | constants of `h-spatial`, `h-certificate` | kept |
| `K_\infty` (display (2)) | `\mathbb E\sum_\lambda\lvert\psi_\lambda(i)\psi_\lambda(j)\psi_\lambda(k)\psi_\lambda(l)\rvert` | expected sum of the absolute four-products | the report does not name it; the referee states the bound for this expected sum (REVIEW17 section 2, "Step 3.4 and repair") |
| `\mathbb E\sum_\lambda\psi_i\psi_j\psi_k\psi_l` (four-index moment) | `m(i,j,k,l)` | the real four-index moment | the report writes the expression; the name `m` is the transcriber's |
| `m_2=\sum_z\lvert z\rvert_1^2\Pi_{zo}` | `m_2` | second moment of the plateau kernel | kept |
| `m=40`, `n_j=(2j+1)^2`, `L`, `N=n_{4L}` (section 5) | same | cut radius, site count of a box, auxiliary length, size of the common patch | kept; `m` is also a Kraus or step index in other nodes; each node says which |
| `\eta`, `z_L` (display (5)) | same | displacement-cut error and isometry error | kept (`\eta` is not a width here) |
| `x=\sigma T` (section 5, 6) | `x` | window length in `\sigma`-units | the report's departure (section 2); a site is also `x` in the dictionary, the node says which |
| `a=Jt` or `JT`, `u=\sigma t` | `a`, `u` | time variables | the report's departure (section 2), kept; each node says which |
| `\mathrm{id},\Delta` | `\id`, `\Delta` | identity superoperator, site pinching `\Delta(\varrho)=\sum_i\mathcal P_i\varrho\mathcal P_i` | kept |
| `I_e,X_e,Z_e` | same | `\mathcal P_i+\mathcal P_j`, `E_{ij}+E_{ji}`, `\mathcal P_i-\mathcal P_j` for `e=\{i,j\}` | kept (report section 2); `Y_e=\ii(E_{ji}-E_{ij})` of step 4.10 is kept |
| `[V,W]_{\rm lr}` | `[V,W]_{\mathrm{lr}}` | the superoperator `\varrho\mapsto V\varrho W^\ast` | kept |
| `S_e(B)=X_eBX_e-Z_eBZ_e` (REVIEW17 section 8) | `S_e=[X_e,X_e]_{\mathrm{lr}}-[Z_e,Z_e]_{\mathrm{lr}}` | edge map of the leading correction | kept; the report writes the two terms separately |
| `p=(\sqrt\pi/2)h` | `p` | leading plateau weight | kept; the dictionary's `p_t` carries a subscript |
| `r(a,h)` (display (12)) | `r(a,h)` | explicit error function | kept; `r_\pm` of the dictionary carry a sign subscript; `r` is also the ratio `u(x)/u(o)` of the dictionary, the node says which |
| `r` in (14a) | `r` | gap threshold | kept; report says it is independent of `r(a,h)` |
| `r=e^{-\theta/4}` (step 5.6, summability of `e_y`) and `r=e^{-\theta/2}` (step 3.9, the moment `m_2`) | `\varsigma` | geometric ratio | `r` is the gap threshold in `d-windows` and a site in `d-structure` step 1.2; added in the audit (`consolidation/audit/d.md`) |
| `r` (site of maximal modulus, `d-four-site` steps 1.2, 1.3; integration variable, the ratio `u_x/u_0` of `s-distance`, steps 1.5, 1.6) | `r` | centre site; ratio | kept as in the report; the two uses are in different steps and each is defined where it occurs (left, see the audit) |
| `w=\operatorname{erfc}(a/h)` | `w` | complementary error function | kept |
| `S_0=\{0,\pm e_1,\pm e_2\}` | `\mathcal S_0` | the five sites of the star | `S_e` is an edge map; calligraphic avoids clash |
| `L_1=\ii[A,\cdot]` (section 8) | `L_1` | generator of the free hopping | kept (report says it is not `L_a` at `a=1`) |
| `\mathscr I(F)` | `\mathscr I(F)` | inverse operation of the convolution `F+\sum(-1)^jF*B_0^{*j}` | kept; `B_0` there is a superoperator valued function |
| `P_0`, `Q` in section 3.4 (the sample pinching on Hilbert--Schmidt space) | `Q_v`, `Q=\E Q_v` | sample pinching and its average, REVIEW17 notation | `P` is reserved; `Q_d` is the half-plane population with the subscript `d` |
| `\Psi` | `\Psi` | atomic plateau operation (1) | kept |
| `A_0` (positive rank-one operator, step 3.9) | `A_0` | kept | `A` is the adjacency matrix; subscripted |
| `C` (Choi operator of REVIEW17) | `\mathcal C` | Choi operator of `\Psi` | `C_d` is reserved |
| `f_m` (cutoff functions, step 3.9) | `f_m` | `f_m(x)=[1-\log(1+\lvert x\rvert_\infty)/\log(m+1)]_+` | `f_d` is the plateau fraction; kept with subscript `m` as in the report |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 2 (norm and offset triples), REVIEW17 section 1 | `d-structure` | part (e), no display |
| section 3 steps 1-9, (1), (2) | `d-structure` | (1) [=(1)], (2) [=(2)] |
| section 3.3 (the cases `\sigma=0`, `J=0`, `J=\sigma=0`), section 10, summary items 5 and 7 | `d-obstructions` | none numbered |
| section 4 steps 1-6, (3) | `d-four-site` | (1) [=(3)] |
| section 4 steps 7-9, (4) | `d-plateau` | (1) [=(4)], (2) [=leading identity of step 4.9] |
| section 5, (5), (6), (9), (9a); section 6 steps 8, 9, (14a) | `d-windows` | (1) [=(5)], (2) [=(6)], (3) [=(9)], (4) [=(14a)], (5) [=definitions in (9a), `e_y`, `\delta_y`, `z_y`, `g_y`], (6) [=(9a)] |
| section 6, (10), (11), (12), (13) first half (`A_z`); steps 6.1-6.5, 6.6 (first half), 6.10 | `d-hopping` | (1) [=(10)], (2) [=(12)], (3) [=(13), `A_a`], (4) [=(11), first formula], (5) [=(11), second formula] |
| section 7, (15), (16), (17), (18) | `d-constants` | (1) [=(15)], (2) [finite expression of step 7.3], (3) [=(16), (17)], (4) [=(18)] |
| section 6 steps 6.6 (composition half), 6.7, (13) second half (`\epsilon_z`), (14); section 4 step 4.10 | `d-composition` | (1) [=(13) `\epsilon_z` and the definition of `V_{b,c}`], (2) [=(14)], (3) [=display of step 4.10] |
| section 8 steps 1-5 | `d-memory` | (1) [=`D_1`], (2) [=convolution equation of 8.4], (3) [=convolution equation of 8.5] |
