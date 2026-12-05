# Rename table for prefix cr (REPORT34, referee REVIEW34)

All nodes of this prefix concern the Gaussian nearest-neighbour chain on the integers (the full line), not the square lattice.
`\widetilde H=\operatorname{diag}(v)-hA`, `h=J/\sigma>0` fixed, energies and widths in `\sigma`-units, times in physical units
(`JT=h\sigma T`). The chain notation of prefixes `u`, `v` and `ch` is kept for every object they name (see `rename/ch.md`,
`rename/v.md`): `\mathsf b`, `\mathsf B`, `\mathsf D`, `\delta=1/\mathsf B`, `\mathsf K`, `\gamma_\flat`, `\mu_E`, `\mathfrak m`,
`\mathcal S_E`, `\mathcal Q_E`, `\Upsilon_E`, `\mathfrak Z_E`, `\mathfrak t`, `\varkappa`, `\mathcal C_{\rm s}`, `\mathfrak H`,
`\mathfrak P_h`, `\operatorname{rg}_m`, `W_m`, `\mathcal O_m`, `\mathcal H_\ast`, `v_h`, `s_h`, `\kappa_h`, `c_E`, `c_\infty`, `c_a`.
The report's section 2 table (departures from the dictionary) is decided below. Letters not listed are the report's and local
to the node that uses them.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `b,G,B,D,\delta` | `\mathsf b,\mathfrak G_{\rm r},\mathsf B,\mathsf D,\delta=1/\mathsf B` | as in the report's table | the nodes `u-transfer`, `ch-local`, `v-bridge` |
| `t,k` (killing and test) | `\mathfrak t,\varkappa` | `\mathfrak t=e^y\varkappa`, `\varkappa=e^{-e^{2y}/2}` | `t` is time, `k` a step number; as `ch-local` |
| `\pi_E` (angular probability in `\Upsilon_E=\pi_E\,dy`) | `\mathfrak p_E` | angular marginal of the stationary measure | `\pi` is the number |
| `P_E`, `Q_E` (stochastic and soft-killed step) | `\mathcal S_E`, `\mathcal Q_E` | as in `ch-local` | `P_R` reserved |
| `P(t)` (twist of the angular marginal by `e^{t\log\mathsf L}`) | `\mathcal S_E(\vartheta)` | real tilt `\vartheta` | `t` is time; tilt is `\vartheta` as in `v` |
| `\Pi f=\pi_E(f)\mathbf 1` | `\mathcal M_Ef=\mathfrak p_E(f)\mathbf 1` | stationary mean map (as `\mathcal M` of `v-bridge`) | `\Pi` is the plateau |
| `t` (Fourier variable), `T=t\sqrt r` | `\varsigma`, `\omega=\varsigma\sqrt r` | Fourier variable and scaled variable | `t,T` reserved; as `ch-local` |
| `l(E,t)` (joint log eigenvalue) | `\mathsf l(E,\vartheta)` | | `l` is a loop length in `v` |
| `e_E` | `\mathsf e_E` | `\lVert\mathsf e_E\rVert_\infty\le\mathbb H^{10}\abs E` | `e` is Euler's number |
| `v` (= `v_h`), `v_E` | `v_h`, `v_h(E)` | critical and same-energy curvature | `v_x` is the potential; the dictionary writes `v_h` with its subscript always |
| `g_w(x)` (Gaussian density of variance `w`) | `\mathrm n_w(x)` | | `g_E` is the angular eigenfunction |
| `H` (aggregate onset constant) | `\mathbb H` | the number of (A) | `H` is the Hamiltonian |
| `A`, `U` (barrier-depth range `[A,U]`) | `\underline a`, `\overline a` | `\underline a=\min(1,p\sqrt{v_h}/8)`, `\overline a=8(1+P)(1+\sqrt{v_h})` | `A` is the adjacency matrix, `\mathsf U` the shell sum |
| `L=m^{1/10000}` (in site estimates) | `\mathcal L` | | `L_d=(d-1)^{1/10000}` of the statement is kept; `\mathsf L` is the stretch, `\mathfrak L` a lead constant |
| `R` (contour radius `H^{-10}`) | `R_{\rm c}` | | `R=d-1` is reserved |
| `t_m=j/m` | `\varpi_m` | time variable of the killed Brownian kernel | `t` is time; as `ch` (`\varpi_\alpha`) |
| `K_v` (Brownian heat kernel) | `\mathfrak K_{v_h}` | | `K_E`, `K_\nu`, `\mathsf K` |
| `D_m^\bullet`, `D_*`, `D_{\rm op}` | `\mathfrak d_m^\bullet`, `\mathfrak d_\ast`, `\mathfrak d_{\rm op}` | scaled landing densities and their limits | `D` is a constant (`\mathsf D`), `D_m` the range |
| `H_\pm` (depth thresholds) | `\mathcal H_\pm` | `2\mathcal H_\pm=\log(1/\eta)\pm300\log(n+2)` | `H`; as `\mathcal H_\ast` of `ch-shear` |
| `N` (lead length, section 3.3) | `N_{\rm ld}=\lceil\mathcal L^{50}\rceil` | | `N` is also the number of moments of section 3.6; that one keeps the letter |
| `w` (maximum-height cutoff `10\log m`) | `\mathsf w_\ast` | | `w` is a lead norm |
| `\Delta_d` (shear displacement) | `\Delta_d` | kept | different from the `\Delta` of `ch-shear` by its subscript; each node says so |
| `d_{\rm cross},c_{\rm cross},C_{\rm cross}` | same | `d_0`, `c`, `C` of `ch-crossing` (1), (2) at `\epsilon=\min(f_0,1-f_1)/(100e)` | kept |
| `c` (Gaussian energy constant, `c_E` of `ch-crossing`) | `c_E` | not the `c=\epsilon/\mathcal A_0` of `ch-crossing` (1) | two meanings of `c` in `ch-crossing` |
| `t'` (time in (O)) | `t'` | | kept |
| `t` (complex tilt, section 3.8) | `\vartheta` | | `t` is time; as `v` |
| `q'=t/2` | `\mathsf q_\vartheta` | half tilt | `q=\sqrt{\mathsf b_\sharp}` is a constant of `ch-leads` |
| `z=h^2`, `a=z/2` (section 3.8) | `\zeta=h^2`, `\mathsf a=\zeta/2` | Bessel arguments | `z` is the complex energy; `\zeta` as the dictionary |
| `R_\ast(\lambda,t)` | `\mathcal R_\ast(\lambda,\vartheta)` | scalar Schur function | `R` is reserved |
| `\Gamma_{\rm Eu}` | `\operatorname{Gam}` | Euler gamma function | `\Gamma` is the Bessel matrix |
| `c_k`, `b_i'`, `d_i'` | `\mathsf c_k`, `\mathsf w_i`, `\mathsf d_i` | `\mathsf c_k=2^{k-1}\operatorname{Gam}(k)/\sqrt{(2k)!}`, `\mathsf w_i=\zeta^{2i}/(2i)!`, `\mathsf d_i=(\zeta^2/2)^i/\sqrt{(2i)!}` | `c_E`, `\mathsf b` |
| `U_x`, `V_k`, `A_k^\pm`, `T_K` | `\mathcal U_x`, `\mathcal V_k`, `\mathcal A_k^\pm`, `\mathcal T_K` | Bessel integral ratio, gamma product, normalised Bessel values, weight tail | `U_d`, `V` constant, `A` adjacency, `T` time |
| `G_{ij}` (Gram matrix) | `\mathbf G_{ij}` | `\sum_{k\ge9}\Gamma_{ik}\Gamma_{kj}` | `G` is the resolvent; `\mathfrak G_{\rm r}` |
| `B_9`, `I`, `J` (index sets) | `\mathbf B_9`, `\mathsf I_9`, `\mathsf J_9` | | `B`, `I`, `J` reserved or used |
| `K=262144`, `K'=4096`, `K=16384` (truncation indices) | `\mathcal K`, `\mathcal K'` | | `\mathsf K` is the energy cutoff |
| `s=1/200`, `e_0=1/50000`, `r=1/5` (stencil meshes and radius) | `\varepsilon_{\rm s}`, `\varepsilon_\lambda`, `r_{\rm c}` | | `s` an exponent, `r` a number of steps |
| `J=10(0.19)^{12}/12!` (referee) | `\mathsf j_\ast` | | `J` is the hopping |
| `B_{\rm op}` (referee) | `B_{\mathrm{op}}` | `\langle\mathfrak t/(g_0\circ\mathcal C_{\rm s}),\mathfrak H\rangle_{\Upsilon_0}` | kept |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3.1 step 1, section 3.4 step 1 (last two sentences), summary item 1 | cr-discard | (2), (3); steps ⟨1⟩1 to ⟨1⟩5 |
| (A) of section 2 | cr-abel | (A) |
| (1), (2), (3) of section 3.1 (steps 2 to 4) | cr-abel | (1), (2), (3); step ⟨1⟩1, ⟨2⟩1 to ⟨2⟩5 |
| section 3.2 | cr-abel | step ⟨1⟩2 |
| (4), (5) of section 3.3 | cr-abel | (4), (5); step ⟨1⟩3 |
| (6) of section 3.4 | cr-abel | (6); step ⟨1⟩4 |
| (7) of section 3.5 | cr-abel | (7); step ⟨1⟩5 |
| multiplier `u` (summary item 2, section 3.4 derivative bound) | cr-abel | part (d); step ⟨1⟩6 |
| section 3.6 steps 1 to 3, (Q) | cr-ordinary | steps ⟨1⟩1 to ⟨1⟩3, (Q) |
| (8) of section 3.7; steps 1 to 3 | cr-uniform | (8); steps ⟨1⟩1 to ⟨1⟩3 |
| (9), (10), (11) of section 3.8; steps 1 to 6; section 4 output | cr-scale | (9), (10), (11); steps ⟨1⟩1 to ⟨1⟩6; remark Check |
| (O) of section 3.9; steps 1, 2 | cr-conditional | (O); steps ⟨1⟩1 to ⟨1⟩3 |
| summary item 7, sections 5, 6 | cr-open | statement (a) to (e) |
