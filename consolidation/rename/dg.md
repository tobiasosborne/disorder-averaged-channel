# Rename table for prefix dg (REPORT52, referee REVIEW52)

All nodes of this prefix concern `H=-JA+V` on the square lattice (or a patch, a diagonal half-plane, a cylinder), `V_x=\sigma v_x` the physical
site energy for the Gaussian field (every deterministic statement is for every real field), in **physical units** (the Abel sweep is stated in
`J` general except where the report fixes `J=1`). `z=E+\mathrm ib`, `b>0` the resolvent height, `\lambda=2b` the physical clock rate (an inverse time),
as in `cp`. The dictionary's `\mathcal A_R(\lambda)` is the disorder average; the escape of one frozen field is written `\mathcal A^{V}_R(\lambda)`
exactly as in the nodes of `cp` (see `consolidation/rename/cp.md`). Letters not listed are the report's and local to the node that uses them.
Completed after the audit (`consolidation/audit/dg.md`) from the finished node files, including `dg-numerics` and `dg-open`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `T_r`, `T` (hopping block from layer `r+1` to layer `r`, `T=-J(I+S)`), `\mathsf T`, `\lVert T\rVert`, `c` | `\Gamma_r`, `\Gamma`, `\lVert\Gamma\rVert`, `c` | the hopping block, with the sign of the report: `\Gamma=-J(I+S)` | `T` is reserved (time, window). The nodes of `cp` write the block as `-\Gamma_j` with `\Gamma_j` positive; here the sign is inside `\Gamma`. Nothing depends on it, since only `\Gamma g\Gamma^*` and `\lVert\Gamma\rVert` occur. |
| `t_*=\max_i\lVert T_i\rVert`, `\theta=t_*^2/(b^2+t_*^2)` | `c_*=\max_i\lVert\Gamma_i\rVert`, `\theta=c_*^2/(b^2+c_*^2)` | largest layer coupling | `t` is reserved |
| `\kappa=\log(1+b/(8J))` | `\varkappa` | forgetting exponent | `\kappa` is reserved as `\kappa(\tau)`; same letter as `cp-balls` |
| (no symbol in the report; the factor `\min\{4c^2b^{-2}e^{-2\kappa(n-1)},(c^2/b^2)\theta^{n-1}\}`) | `\varpi_n` (`\varpi_0=1`) | the storage-error charge after `n` exact layers, in `dg-sweep` (a) | named by the transcriber; `\kappa_n` would be a second use of the reserved `\kappa` |
| `M=V_r-z-TgT^*` (denominator), `W=M^{-1}`, `B=bI+T\Im(g)T^*` | `\mathsf N=V_r-z-\Gamma g\Gamma^*`, `\mathsf W=\mathsf N^{-1}=f_r(g)`, `\mathsf Z=bI+\Gamma(\Im g)\Gamma^*` | denominator, its inverse, the imaginary-part form | `M` is reserved; `B` is the operator `\mathsf B` of the exact image (step 4 of `dg-halfplane`) |
| `Y=\Im g` | `\mathsf Y` | | as in `cp-minorisation` |
| `P` (restriction to the first layer), `P_N`, `P_W`, `P_X` | `\mathsf r`, `\mathsf r_N`, `\mathsf r_W`, `\mathsf r_X` | coordinate restriction | `P` is the escape probability |
| `D=\mathsf T/\sqrt{2b}`, `W_0`, `B_0`, `U`, `V` (step 3, exact image) | `\Upsilon=\Gamma_{\mathcal F}/\sqrt{2b}`, `\mathsf R_0`, `\mathsf B`, `\mathsf A`, `\mathsf F` | as in `cp-balls` | `D` is a detector or a diagonal, `W`,`B`,`U`,`V`,`F` clash with other meanings |
| `K` (contraction parameter), `K_0` | `\mathsf K`, `\mathsf K_0` | | as in `cp-balls`; `K_E` (energy cutoff) is kept |
| `F` (the stack of the `n` retained layers), `H_F`, `\mathsf T` as a map into the stack | `\mathcal F`, `\mathcal H_{\mathcal F}`, `\Gamma_{\mathcal F}` | stack of layers `D_r,\dots,D_{r+n-1}`, its Hamiltonian and the coupling of the terminal layer | `F` is reserved; calligraphic `\mathcal F` is a different letter |
| `F(n)` (the whole-line column, step 7 of the report; the report writes the column as a function of `n`) | `\Phi(n)` | test function of the half-line equation | `F` is reserved |
| composition of the layer maps (the referee's "exact inner prefix") | `\mathcal F_i=f_1\circ\dots\circ f_i`, `\mathcal F_0=\mathrm{id}` (in `dg-sweep` step 2 only) | the prefix | `F` is reserved; local to that step |
| `D=\sqrt{z^2-4c^2}` (clean fibre), `t=(-z+D)/(2c)` | `\beta_q=\sqrt{z^2-4c_q^2}`, `\omega=(-z+\beta_q)/(2c_q)` | discriminant and decaying root | `t` is reserved; `D` is a diagonal |
| the half-line Jacobi matrix (written `h` in the report's fibre argument) | `\mathfrak j` | `(\mathfrak jf)(n)=-c(f(n+1)+f(n-1))` | `h` is reserved |
| distance on the lattice (`d(X,Y)`, `d(x,Y)`) | `\operatorname{dist}(X,Y)` | graph distance of the ambient nearest-neighbour graph | `d` is reserved |
| `\mathsf D_{\pm}`, `H_{\{x_1+x_2\ge r\}}`, `H_F`, `H_{\Lambda_N}`, `H_W` | `\mathcal H_{\ge r}`, `\mathcal H_{\mathcal F}`, `\mathcal H_{\Lambda_N}` | Hamiltonians of the half-plane, a stack and a patch | `H` is the Hamiltonian of the lattice; as in `cp` |
| `Q=\mathbf 1_{B_{10}^c}` | `\Theta` | detector projection | `Q_d` is reserved; as in `cp` |
| `p=\lVert Qu_N\rVert^2`, `d=\lVert r_N\rVert/(2b)`, `d_Q=\lVert Qr_N\rVert/(2b)` (section 3.4) | `p_N`, `\varsigma`, `\varsigma_\Theta` | | `d` is reserved; as in `cp-source` (`\varsigma`, `\varsigma_\Theta`) |
| `r_N=C^*u_N` | `\varphi_N=C^*u_N` | residual source | `r` is used with `\pm` (reserved); as in `cp` |
| `\rho=\Theta(G-\mathrm iI/(2b))\varphi_N` (the remainder in the referee's disc argument; the report does not name it) | `\mathsf e` | remainder of the disc, `\lVert\mathsf e\rVert_{L^2}\le\varsigma` | `\rho` is the Gaussian density |
| `d_0` (shift, `d_0=4J`) | `\mathsf d_0` | spectral shift | `d` is reserved |
| `\mathsf D=d_0I+iH_{\Lambda_N}`, `K_a=I-2a\mathsf D^{-1}` | `\Omega=\mathsf d_0I+\mathrm i\mathcal H_{\Lambda_N}`, `\mathsf K_a=I-2a\Omega^{-1}` | as in `cp-certificate` | `D`,`K`,`H` clash |
| `k` (number of Laguerre coefficients in `U_*`, `B_*`, `\hat h_k`) | `\nu` | | `k` is also the half-bandwidth of the band and the rank bound |
| `u(t)=\sqrt{2b}\,e^{-(b+iH_{\Lambda_N})t}e_o` | `\mathsf u(t)` | damped wave | `u` is the vector `u_N` |
| readout of the detector sums (the report's "detector `Q` and `C^*`") | `\mathsf R`, `c_{\mathsf R}`, `\alpha_{\mathsf R}`, `\mathcal N_{\mathsf R}`, `[s_-,s_+]` | linear readout, its norm bound, the application error, the exact norm and the bounds of the computed prefix norm | the transcriber's names for the general statement (d); `\mathsf R` is the sans-serif letter, not the reserved `R` |
| `B=U^{\mathsf t}D_{\rm piv}U` (band factorisation of a layer denominator) | `\mathsf Z_r=\mathsf U_r^{\mathsf t}\mathsf Y_r\mathsf U_r` (in the statement: `\mathsf Z=\mathsf U^{\mathsf t}\mathsf Y\mathsf U`) | | `B`, `U`, `D` clash |
| `M\ge\lVert K\rVert` (certified bound, repair of section 3) | `\mathfrak m` | | `M` is reserved |
| the divisor of the retraction | `\varrho=\min\{1+2bw,\max(1,\mathfrak m)\}` (in the proof of `dg-sweep` (a)(iv)) | | the transcriber's name |
| `s=\sqrt{4ab}` (scale) | written `\sqrt{4ab}` | | `s` is the Laplace variable in the same step |
| `D_*=\lvert V_*-z\rvert` (section 3.3) | `\vartheta_*` | | `D` is a diagonal |
| `u_s` (the four axis directions, section 3.2) | `\mathsf u_s` | | `u` is a vector |
| `\Gamma` (the `U`-endpoint set of the cut, section 3.2) | `\mathcal E_U`, and `\mathcal E_\Omega` for the opposite endpoints | | `\Gamma` is the hopping block |
| `T_0`, `T_1`, `T_r` (interface of the diamond, section 3.2) | `\Gamma_0`, `\Gamma_1`, `\Gamma_r` | rectangular interface from `S_{r+1}` to `S_r` | as above |
| `C` (bonds deleted between `U` and `\Omega_r\setminus U`) | `C` and `\mathsf C_2=\begin{pmatrix}0&C\\C^*&0\end{pmatrix}` (in `dg-corners`); `C_{\rm pl}`, `C_{\rm cyl}` (in `dg-cylinder`) | the deleted coupling, with entries `J` (the Hamiltonian entries are `-J`) | the sign is in `H_\Omega=H_{\rm dec}-\mathsf C_2`; `C` also denotes the (real, nonnegative) coupling between a patch and its exterior in `dg-sweep`, a local meaning in each node |
| `g^{(L)}` | `g^{(L)}` | surface operator of the half-cylinder | kept |
| `h_j`, `w_j` (Laguerre source and solve vectors) | `h_j`, `w_j`, `\hat h_j`, `\hat w_j` | kept | local to `dg-sweep`; `h=J/\sigma` is not used in that node (also stated in its units) |
| `V_r`, `V_x` | `V_r`, `V_x` | layer potential, site energy | kept; `V_d` of the dictionary is not used (stated in the units of `dg-halfplane`, `dg-obstruction`, `dg-sweep`) |
| `h_l` (normalised Fourier indicators of intervals about `\pi`), `h` (the referee's integer in `\lvert V_j-E\rvert<1/h`), `\xi` (constant unit vector of a block), `\mathsf M` (compression of `\Gamma\Gamma^*` to a block) | `\psi_l`, `N`, `\zeta`, `\mathsf X` | in `dg-obstruction` | `h`, `\xi` are reserved; `\mathsf M` is the dictionary's endpoint matrix |
| `\kappa` (index of the four bond classes, written `\kappa=1,\dots,4` and `A_\kappa` in the transcription), `\Pi_x` (oscillator projection), `d_x` (dimension of the oscillator space) | `\iota`, `\mathsf p_x`, `N_x` | in `dg-circuit` | `\kappa`, `\Pi`, `d` are reserved |
| `k_1(\epsilon)`, `k_2(\epsilon)` | `k_1(\epsilon)=[\lceil\log(2/(b\epsilon))/(2\varkappa)\rceil]_+`, `k_2(\epsilon)=[\lceil\log(2/(b\epsilon))/\varkappa\rceil]_+` | the rank bounds of `dg-ranks` (1) | the transcriber's names |
| `V_*`, `D_*`, `g_*`, `a`, `\delta_*`, `p` (section 3.3) | `V_*`, `\vartheta_*`, `g_*`, `a`, `\delta_*`, `p` | midpoint lower bound | `a` here is the radius of the balls, not the shift parameter `a=\mathsf d_0-b` of `dg-sweep`; `p` here is a probability (not `p_N`) |
| `S`, `S_r`, `D_r`, `\Lambda_N`, `\Omega_r`, `U_{s,r}`, `W_{s,m}` | kept | shift, shells, diagonals, patches, sets | `S` is not reserved; in `dg-corners` `S_r` is the Manhattan shell, in `dg-halfplane` `S` is the shift (stated in the units of `dg-corners`) |
| `L`, `k`, `\varepsilon` | `L`, `k`, `\epsilon` | circumference, integer, absolute tolerance | `\epsilon` is the report's own variant. `L` is not on the dictionary's list of reserved letters; it is local to `dg-cylinder` (declared in its units: "the letter `L` is local; it is not the radius of a patch"), reused with the same meaning in `dg-ranks` (c) and `dg-numerics`, and it is the exponent of the space `L^2` in `dg-sweep` (norm `\lVert\cdot\rVert_{L^2}`) |

Reserved letters that could not be avoided (declared in the node that uses them): `h_j` (a vector, `dg-sweep` units); `V_r` (a potential on a layer or shell, `dg-halfplane`, `dg-obstruction`, `dg-sweep` units; not the excursion volume `V_d`); `\tau` (length of a time slice, `dg-circuit` units; not the dictionary's `\tau`); `\epsilon` is a tolerance in `dg-ranks` and `dg-numerics` and a vector `\epsilon` in `dg-sweep` (c)(iii) and step 7 (local to those steps). `J` is used as in the dictionary. `\varsigma` is the report's `d` in `dg-sweep` (b).

Where the audit renamed a symbol after the first writing (all severity C): `\kappa_n\to\varpi_n`, `F\to\mathcal F`, `h\to\mathfrak j` (half-line Jacobi matrix), `d(\cdot,\cdot)\to\operatorname{dist}`, `\rho\to\mathsf e`, `\mathsf M\to\mathsf X`, `\xi\to\zeta`, `h_l\to\psi_l`, `h\to N`, in `dg-circuit` `\kappa\to\iota`, `\Pi_x\to\mathsf p_x`, `d_x\to N_x`.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| 3.1 step 1 and the statement, display (1) | dg-halfplane | (1) |
| 3.1 step 2, display (2) | dg-halfplane | (2) |
| 3.1 step 3, display (3) | dg-halfplane | (3) |
| 3.1 step 4, display (4) and the set estimate (5) | dg-halfplane | (4) and (5) |
| 3.1 step 5, display (6) (second bound) | dg-halfplane | the second entry of the minimum in (4) |
| 3.1 step 7, the surface entry | dg-halfplane | (6) (in the proof, step 10 of the node) and (7) (the symbol) |
| 3.1 steps 5 (second part), 7 | dg-obstruction | (1) |
| 3.2 | dg-corners | (1), (2) |
| 3.3 | dg-ranks | (1) to (3) |
| 3.4, display (7); the formulas of steps 3 to 6 | dg-sweep | (7) of the report is (3); (1), (2) (step 1), (4) (step 3), (5), (6) (step 5) and (7) (step 4) are the transcriber's numbering |
| 3.5, display (8) | dg-cylinder | (1) |
| 3.6 | dg-circuit | none |
| 4 (tables) | dg-numerics | tables 1 to 6 (table 1: seven boxes; table 2: REVIEW51 intervals; table 3: seconds; table 4: cylinder; table 5: the referee's reaggregation; table 6: annulus) |
| 5, 6 | dg-open | none |
