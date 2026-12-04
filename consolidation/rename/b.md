# Rename table for prefix `b` (REPORT10 / REVIEW10)

All nodes of prefix `b` are in sigma-units (REPORT10 section 1.1: "Use energy units sigma"): hopping entries are `-h`, potentials are standard Gaussians. The launch site `o` is written `0` in the report (`G_{0d}`, `u_j(0)`, the axial segment `0,1,...,d`); each node says that index `0` denotes the site `o`, as in the rename table of prefix `s`. Replacements are chosen once and used in every node.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `b=4Mh\ell` | `\base` | strong-disorder base per lattice step | dictionary macro (the dictionary notes that REPORT10 writes `b`) |
| `b_k=u_k(0)u_k(x)` (section 7.4) | `b_k` | mark of level `k` | agrees with the dictionary (`b_j=u_j(o)u_j(x)`); no clash inside the node, since the base is `\base` |
| `p=\ell^{1/8}`, `m=\lfloor p\rfloor` | kept | box scale | no `p_t` and no pivot `p_i` occurs in any node of prefix `b` |
| `R=\lceil100p\rceil` | `\varkappa` | shell radius of the buffered strip | `R` is reserved (`R=d-1`) |
| `W=p\ell` | `\omega` | half-width of the band of log-amplitudes | `W` is the width of the uniform law in `bench/`; the brief names it as colliding |
| `a=e^{-\sqrt\ell}` | `\alpha` | detuning threshold | `a` clashes with other uses; chosen once for all nodes |
| `D=\log(2B)` (section 2.5) | `\mathcal D` | `=\ell+\log(4\ell)` (REVIEW10 section 1), the logarithm of twice the cut bound | the report uses `D` for two different quantities |
| `D=\ell-4\sqrt\ell` (section 3.1 and later) | `\Delta_\ast` | largest log-step of the signed walk | same reason |
| `D_0=1,D_i,D_m` (rescaling factors, section 2.3) | `\Delta_0,\Delta_i,\Delta_m` | positive rescaling of the path coordinates | `D` clash; the subscripted `\Delta_i` occurs only in `b-upper`, where the width is `\mathcal D` |
| sites `v,w` (intermediate layer) and `t` (section 2.6, two-cut identity: `u\to v` leaving `B_0`, `w\to t` leaving `B_1`) | `u'`, `w`, `w'` (edges `u\to u'`, `w\to w'`) | endpoints of the two cut edges | `v_x` is the potential and `t` is time |
| `D_1=\Omega\setminus B_1` (section 2.6) | `\Omega'` | outer part of the graph in the two-cut identity | `D` clash |
| `D_L` (section 1.3) | `D_L` | `\sum_{k\ge L}(8\sqrt h)^k`-type walk tail | kept: no other `D` occurs in `b-inputs` |
| `B=2\ell/h` (section 2.4) | `\beta` | bound on `\abs{r_i+1/r_{i-1}}` | the same node uses the squares `B_0,B_1,B_m(x)` |
| `B_0,B_1,B_m(x)`, `B_j` (hopping vector), `B_d` (section 7.3) | kept | squares; hopping vector; target scale | `B_R` is the dictionary's square; no clash within a node |
| `F(z)` (segment Schur matrix, section 4 and 6) | `\Psi(z)` | Schur complement onto the axial segment | `F` is reserved (bridge-range law). In `b-criteria` the report's `F` is the bridge-range law and is kept |
| `H_{ij}(z)`, `H_k`, `H_0` | `\chi_{ij}(z)`, `\chi_k`, `\chi_0` | sea correction to a segment-matrix entry; its bound | `H` is the Hamiltonian |
| `H` (a fixed constant `H>0`, section 7.4) | `c_\ast` | constant in the time range `JT\le e^{c_\ast s\sqrt d}` | `H` is the Hamiltonian |
| `G(z)=(H-z)^{-1}`, `H^{(0)}` | `G(z)=(\widetilde H-z)^{-1}`, `\widetilde H^{(0)}` | resolvent in sigma-units; scaled Hamiltonian with the source removed | dictionary names the scaled Hamiltonian `\widetilde H` |
| `P` (axial segment with vertices `0,...,d`) | `\mathcal P` | the segment | `P` is the escape letter |
| `t=\eta+16h^2/a` (section 3.2) | `\zeta_\ast` | bound of the Schur shift `\abs\zeta` | `t` is time |
| `t=1/\abs{r_i}`, `v=\abs{r_{i+1}}` (section 2.5) | `\varphi`, `\psi` | paired magnitudes | `t` is time, `v` is the potential letter |
| `t` in `\Lambda_h(t)` (section 7.2) | `\vartheta` | tilt parameter of the transfer matrix | `t` is time |
| `s_i` (log-amplitudes `u_i=\pm e^{s_i}`, partial sums of the soft increments `Y_i`, `v=s_d`) | `\varsigma_i` | partial sums | `S_i` is the dictionary's height; the lower-case `s_i` collides with `s` (exponent), `s_j(\cdot)` (singular values) and `s_{\rm path}`; the choice follows prefix `s` |
| `s_j(\cdot)` (singular values, section 4.7) | `\operatorname{sv}_j(\cdot)` | `j`-th decreasing singular value | collision with `s_i` |
| `s=1-\delta` (section 2) | `s` | fractional-moment exponent | kept (only in `b-inputs`, `b-upper`) |
| `s=s_{\rm path}(h)` (section 7.4) | `s`, `s_{\rm path}(h)` | candidate log-time scale per `\sqrt d` | kept (only in `b-chain`, `b-criteria`) |
| `L` (difference matrix, steps 4.6--4.7) | `\Theta` | `(\Theta v)_i=v_i-v_{i+1}`, `(\Theta v)_d=v_d` | the report itself uses `L` also for the square radius |
| `L` (square radius `100(d+R+1)`, `100(d+1)`) | `L` | radius | kept |
| `\phi_j=(2j-1)\pi/(2n+1)` (referee's `\alpha`, REVIEW10 section 2) | `\phi_j` | angle in the eigenvectors of `\Theta^t\Theta` | `\alpha` is the detuning threshold; used only in the `Not refereed` remark of `b-walk` |
| `U=\operatorname{diag}(u_0,\dots,u_d)` | `\Upsilon` | diagonal amplitude matrix | `U_d` is reserved |
| `C_0=\operatorname{diag}(h\abs{u_iu_{i+1}})` | `\Gamma_0` | diagonal conductance matrix | `C_d` is reserved |
| `S=UL^{-1}C_0^{-1/2}` | `\mathsf S=\Upsilon\Theta^{-1}\Gamma_0^{-1/2}` | gradient-coordinate matrix | `S_i` is the dictionary's height; sets of sites `S` in `b-inputs` are unaffected |
| `q=e^{\ell-2\sqrt\ell}` (section 4.3) | `\mathsf q` | conjugation scale | `q` is the dictionary's `q=S_n` |
| `q_i=(w_i-E)/h` (section 6.6) | `q_i` | scaled bare potentials | kept (subscripted, no clash in the node) |
| `Z=K_0(h^2)` | `Z_h` | soft step width | dictionary name |
| `A=e^{s_d}/\sum_{j=0}^de^{2s_j}` | `\mathcal W` | height weight | `A` is the adjacency matrix |
| `A(h)` in "`A(h)d^{-2}\lambda(h)^d`" and `A(y)` in (12) | `\mathcal A(h)`, `\mathcal W(y)` | candidate prefactor; the height weight as function of `y` | `A` is the adjacency |
| `\lambda(h)` | `\lambda_{\rm c}(h)` | candidate base | `\lambda(\tau)` is reserved |
| `\mathcal T` (good set, section 7.3) | `\mathcal S` | set on which the marks are typical | `\treepoly` is the macro `\mathcal T` |
| `R_B` (range of the Brownian bridge, section 7.4) | `\Xi` | the range | `R` is reserved |
| `l_d=-\log Q_d(\infty)` (section 7.5) | `\mathcal L_d` | negative log of the plateau | `l_x` is a residence time and `\ell` is reserved |
| `d/\ell\to\alpha` (section 6.8) | `d/\ell\to\varpi` | limit of `d/\ell` | `\alpha` is the detuning threshold in this prefix |
| density of `s_d` at `v` (section 6.7, "`p_{s_d}(v)`") | `\phi_d(v)` | density of `\varsigma_d` | `p` is the population letter and `p=\ell^{1/8}` |
| `\Pr` | `\Prob` | probability | macro |
| `u_j(0)u_j(d)` (eigenvectors) and `u_i=\pm e^{s_i}` (amplitudes) | kept | eigenvector components and segment amplitudes | distinguished by index and by node |
| `\mathcal G` (good event), `G` (resolvent) | kept | | calligraphic versus roman |
| `\sigma T(E_k-E_j)` (section 7.4) | kept | argument of `\sinc` | `E_k,E_j` in sigma-units and `T` physical time, as in the report |
| `\gamma` | `\gamma` | Euler's constant | kept |
| `K` (energy cutoff), `K_0` (Bessel), `K_{ij}` (path matrix) | kept | | no clash inside a node |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| one page, display (1) | `b-bracket` | (1) |
| one page, rate constant (REVIEW10 repair) | `b-bracket` | (2) |
| section 1.3, static error display | `b-inputs` | (1) |
| section 2.1, display (2) | `b-upper` | (1) |
| section 2.6, display of `h^2G^{B_0}G^\Omega G^{D_1}` | `b-upper` | (2) |
| section 2.7, display of the coefficient bound | `b-upper` | (3) |
| section 3.2, display of `G_{0d}=G'_{0d}+c/(v_j-\zeta)` | `b-shell` | (1) |
| section 3.3, display of `\E_j\abs{G_{0d}}^2\ge\dots` | `b-shell` | (2) |
| section 4.1, display (3) (typo `qquad` in the report) | `b-walk` | (1) |
| section 4.2, display (4) | `b-walk` | (2) |
| section 4.3, display of the row and column sums | `b-walk` | (5) |
| section 4.5, display (5) | `b-walk` | (3) |
| section 4.6, display of `\abs{v_i-v_j}^2\le k\sum\dots` | `b-walk` | (6) |
| section 4.7, display (6) | `b-walk` | (4) |
| section 5.2, display (7) | `b-lower` | (1) |
| section 6.1, display (8) | `b-soft` | (1) |
| section 6.6, display (10) | `b-soft` | (2) |
| section 6.8, display (11) | `b-soft` | (3) |
| section 6.2, display (9) | `b-soft` | (4) |
| section 6.3, definition of `\mathcal G` | `b-soft` | (5) |
| section 6.4, display of the form-error sum | `b-soft` | (6) |
| section 7.1, display of the limit `1024/(243\sqrt{15})` | `b-no-uniform` | (1) |
| section 7.3, display (12) | `b-criteria` | (1) |
| section 7.4, display (13) | `b-criteria` | (2) |
| section 7.5, display (14) | `b-criteria` | (3) |
| section 7.2 | `b-chain` | (1) (the matrix `T_{ij}`) |
