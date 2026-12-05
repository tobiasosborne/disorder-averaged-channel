# Rename table for prefix qa (REPORT29, referee REVIEW29)

REPORT29 continues REPORT26 (prefix `qc`) and REPORT23 (prefix `j`) on the plane. The conventions of the `qc` nodes
(`consolidation/rename/qc.md`) and of the `j` nodes are kept: rates in nats; `h=J/\sigma`, `\ell=\log(1/h)`;
`a=h s`, `s=\sigma\lvert t\rvert` (instant) or `s=\sigma T` (ordinary window); `\mathsf R` the qubit reference, `\mathsf B`,
`\mathsf B'` the receiver and its copy; Choi states reference first; `\mathcal N_s` the restriction of `\Phi_t` or `\bar\Phi_T`
to the bond `S=\{(0,0),(1,0)\}` (the report: "by reflection and rotation take `S=\{(0,0),(1,0)\}`"). Notation that the report
says it takes from `qc` is taken in the `qc` spelling. Every node says in a `Reading.` remark which of the replacements it uses.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `K_m` (rectangle `[-m,1+m]\times[-m,m]`) | `\Lambda_m` | set of sites of the rectangle | as `qc-reduction` (the report's `\Lambda_m(D)` is the support function, below) |
| `B_m`, `N=\#K_m+1` | `\mathsf B_m`, `N` | receiver `\ell^2(\Lambda_m)\oplus\C\lvert\star\rangle` of the compression; its dimension | as `qc-reduction`; `N=(2m+2)(2m+1)+1` |
| `K=K_m\cup\{(-m-1,0)\}` | `\Lambda_m^{+}` | the rectangle plus one adjacent site that represents the flag | `K` is a code size |
| `C` (exterior nearest-neighbour collar of `K`), `b=\lvert C\rvert` | `\mathrm{Col}`, `\mathsf n_\partial=\lvert\mathrm{Col}\rvert` | the collar and its size | `C` is a capacity, `b` is `b(s)`, `b_\ast` |
| `\mathcal C_m` (compact set of averaged marginals) | `\mathsf C_m` | as `qc-reduction` | `\mathcal C` is the Choi operator of `d-structure` |
| `\Lambda_m(D)` (support function; "`\mathsf s_m` in qc-reduction") | `\mathsf s_m(\mathsf O)` | `\lambda_{\max}` of the compression | as `qc-reduction`; `\Lambda` is a box or a rectangle |
| `D` (Hermitian test, `\lVert D\rVert\le1`) | `\mathsf O` | Hermitian contraction on `\mathsf R\otimes\mathsf B_m` (or `\mathsf R\otimes\mathsf B`) | as `qc` |
| `D^0=P_WDP_W-(\operatorname{Tr}_{W_m}D/\dim W_m)P_W` | `\mathsf O^{0}` | traceless part of the compression of `\mathsf O` to `\mathscr W_m` | |
| `\mathcal V_m`, `\mathcal V` | `\mathscr S_m`, `\mathscr S` | common kernel of the two antisymmetric projections (rectangle, whole plane) | as `qc-reduction` |
| `W_m=\nu_-^\perp`, `W`, `P_W`, `\nu_-` | `\mathscr W_m`, `\mathscr W`, `\one_{\mathscr W_m}`, `\lvert\mathsf{as}\rangle=(\lvert0,1\rangle-\lvert1,0\rangle)/\sqrt2` | orthogonal complement of the antisymmetric bond vector in `\mathsf R\otimes\mathsf B_m` (resp. `\mathsf R\otimes\mathsf B`), its projection | `W` is a stochastic matrix and the window map; `\nu` is the constant of `d-structure` (c) |
| `T_j` (restriction of the first index of a symmetric `j`-tensor to `S`) | `\mathsf T_j` | `\mathsf T_j=(\one_S\otimes I)\rvert_{\operatorname{Sym}^j}` | as `qc-reduction` (`\mathsf T_2`); `T` is the window |
| `T` in section 3 B (exterior mode space) | `\mathscr X` | a subspace of `\ell^2(\Z^2)` orthogonal to `\ell^2(S)` | the report notes `T` is also the terminal time; `I_T`: `\one_{\mathscr X}` |
| `I_S`, `I_T` (output projections with reference identity) | `\one_S`, `\one_{\mathscr X}` | `I_{\mathsf R}\otimes` the projection onto the sites of `S` (resp. of `\mathscr X`) | notation of `qc` |
| `\Gamma`, `\mathsf R`, `\Gamma_{s,m}`, `\Gamma_{\infty,m}` | same | as `qc-reduction`; `\Gamma_s` is the normalised plane Choi state, `\Gamma_\infty` that of the plane plateau | kept |
| `g=h/(16N^2)` | `\Upsilon_N` | spectral gap of the core at the grid field | as `j-box` (the report's `b_\ast`); `g` is a gap or a Choi entry |
| `\delta=g\gamma/128` | `\delta` | scale of the relative potential offsets | kept, local to `qa-rectangle` and `qa-tests`; the `\delta` of `j-box` is `\delta_J` here |
| `B=(32b)^2` | `B_\partial=(32\mathsf n_\partial)^2` | bound on the exterior column norms | `B_N`, `B_1` are constants of `j-box`; `\mathsf B` is the receiver |
| `w=4hbB` | `w=4h\mathsf n_\partial B_\partial` | bound of the exterior response | kept (`w` is a letter local to these two nodes) |
| `V`, `V'` (collar floor) | `\mathsf V_\partial`, `\mathsf V_\partial'` | lower bound of the collar potentials | `V_d` is reserved (with subscript `d`), `V` is the field dilation of `qc-vacuum` |
| `u_j` (real normalised eigenvectors of `\widetilde H`) | `u_j` | as `j-box` | kept |
| `X_K` | `\mathsf X_\ast` | `\E\sum_j\lvert(P_{\Lambda_m^+}u_j)^{\otimes3}\rangle\langle\cdot\rvert` | `K`, `X_\infty` of `j-box` |
| `Y` (extension of the compressed plateau, A; limit extension, G) | `\Theta_{\mathrm{pl}}` (A), `\Theta_\infty` (G) | broadcast extensions | `Y` is `Y_N`, `Y_\infty`; `\Theta` is the extension of `qc-reduction` |
| `\mathcal U` (constant of the plateau) | `\mathcal U` | as `d-structure` (c) (the report writes `\mathcal U=U_h`) | kept |
| `M_j=\max_{0\le l\le j}s_l`, `j(s)` | `\hat s_j`, `\mathsf j(s)` | `\hat s_j=\max_{0\le l\le j}s_l`; `\mathsf j(s)=\max\{j:\hat s_j\le s\}` (`-1` if empty) | `M` is the Gaussian constant `1/\sqrt{2\pi}`; `j` is an index |
| `\mathcal H` (closure of the first-index restrictions of the symmetric cube over the whole receiver) | `\mathscr H` | Hilbert space | `H` is the Hamiltonian, `\mathcal H=\C^N` renamed `\mathcal K` in `j` |
| `L(D)`, `\lambda(D)` (section G) | `\mathsf L(\mathsf O)`, `\mathsf s_\infty(\mathsf O)` | `(\mathsf O_{\mathsf R\mathsf B}+\mathsf O_{\mathsf R\mathsf B'})/2` and its supremum over normal states supported in `\mathscr S` | `L` is a radius; `\mathsf s_\infty` extends `\mathsf s_m` |
| `z` (unit vector of `\mathcal H`, section G) | `\mathsf g` | test vector | `z` is the time fraction |
| `b_D`, `\Delta_0`, `w_0`, `\zeta`, `\mathsf n`: G | `b_{\mathsf O}`, `\Delta_0`, `w_0`, `\zeta` | constants of G.5, G.2 | `b_D` renamed with `\mathsf O` |
| `v` (unit vector in the rank-one tests), `v_W=P_Wv`; `v_C`, `v_T` (B.3, B.4) | `\mathsf z`, `\mathsf z_{\mathscr W}`, `\mathsf z_{\mathrm c}`, `\mathsf z_{\mathrm t}` | vectors of `\mathsf R\otimes\mathsf B`; `\lvert\mathsf z_{\mathrm c}\rangle=(\lvert00\rangle+\lvert11\rangle)/\sqrt2` (core), `\lvert\mathsf z_{\mathrm t}\rangle=(\lvert0\phi_0\rangle+\lvert1\phi_1\rangle)/\sqrt2` (exterior) | `v` is the field |
| `b_0,b_1` (orthonormal exterior modes, B.3-B.5) | `\phi_0,\phi_1` | unit vectors of `\mathscr X` | `b_i` is also the collar size and the clean horizontal modes |
| `b_j=e^{\mathrm iaA_x}\lvert j\rangle`, `b=e^{\mathrm iaA_y}\lvert0\rangle` (annulus, C.2) | `\psi_j`, `\psi_\perp` | clean horizontal and vertical modes | as `qc-row`, `qc-conditioned` (`\psi_i`) |
| `\alpha,\beta` (coefficients of `v=\alpha v_C+\beta v_T`) | `\mathsf a_{\mathrm c},\mathsf a_{\mathrm t}` | real, `\mathsf a_{\mathrm c}^2+\mathsf a_{\mathrm t}^2=1` | `\alpha` is an exponent in `qc-upper`; `\beta` is used in D |
| `A,B` in the exact core-row support function | `\mathsf G_{\mathrm c},\mathsf G_{\mathrm t}` | diagonal entries `2\mathsf a_{\mathrm c}^2/3+3\mathsf a_{\mathrm t}^2/8` and `\mathsf a_{\mathrm c}^2/2+3\mathsf a_{\mathrm t}^2/4` | `A` is the adjacency, `B` constants |
| `U,V` (isometries `Ux=v_{\mathsf{RB}}x_{B'}`, `Vx=v_{\mathsf{RB}'}x_B`) | `\mathsf J,\mathsf J'` | isometries from `\mathscr X` | `U` is the propagator, `V` the field dilation |
| `b_c`, `t_c` (coefficients of the signed test), `x,y,z_c` | `b_{\mathrm c}`, `t_{\mathrm c}`, `x,y,z_{\mathrm c}` | kept | |
| `w_-=(\lvert0b_1\rangle-\lvert1b_0\rangle)/\sqrt2` | `\lvert\mathsf{sw}\rangle` | the swap vector of the partial-transpose test | `w` is a constant |
| `g_{ij,kl}=\langle i,b_j\rvert\Gamma_{s,m}\lvert k,b_l\rangle` | `g_{ij,kl}=\langle i,\phi_j\rvert\Gamma_{s,m}\lvert k,\phi_l\rangle` | pairing | kept |
| `A_0,B_0` (diagonal of the core extension), `C_S,C_T`, `R_S,R_T` | `\mathsf G_0,\mathsf G_1`, `C_S,C_T`, `R_S,R_T` | core extension diagonal `(\mathsf G_0,\mathsf G_1,\mathsf G_1,\mathsf G_0)`; `C_S=\mathrm{core}`, `C_T=\mathrm{tail}` Choi blocks; `R_S=\Tr_{\mathsf B}C_S`, `R_T=\Tr_{\mathsf B}C_T` | `A_0,B_0` clash with `A`, `B_0` of F.3 |
| `P_S,P_T,P_M` | `\one_S,\one_{\mathrm{tail}},\one_{\mathrm{nb}}` | projections onto the launch core, the tail (all sites outside the closed one-hop neighbourhood of `S`) and the six other sites | `P` |
| `F` (flag state `\lvert\star\rangle\langle\star\rvert`) | `\varpi` | fixed pure state orthogonal to the sites | `F` is reserved (as `qc-conditioned`) |
| `\eta` (time moment) | `\varkappa` | `1` instant, `1/(2L+1)` window | as `qc-row` |
| `q_L=a/(L+1)` | `\mathsf q_L` | | as `qc-conditioned` (`\mathsf q`) |
| `d_L=e_L+H_L+q_L(1+e_L)/\sqrt3` | `\mathfrak d_L` | error of the annulus columns | `d` is reserved |
| `v_L'=d_L^2/(1-d_L)^2` | `\varsigma_L` | conditional Bell infidelity bound | `v_L` is a moment in `qc-row` |
| `\mathcal E_L` (unnormalised success operation, annulus) | `\mathcal E_L` | `X\mapsto P_L\mathcal N_s(X)P_L` | kept (as `qc-conditioned`) |
| `K_L` (the rectangle of the shell `K_L\setminus K_{L-1}`), `P_L` (annulus projection) | `\Lambda_L`, `\one_{\mathrm{ann}}` | the rectangle `[-L,1+L]\times[-L,L]` (the `K_m` of the report with `m=L`) and the projection onto the shell `\Lambda_L\setminus\Lambda_{L-1}` | `K`, `P` |
| `y_\ast`, `L` in B.5: `L\ge\lceil65536(1+a^2+s^2+2a)+\log_2(8/h)\rceil` | `L` | row radius | kept |
| `\mathsf s_{\rm rk}` | `s_{\mathrm{rk}}` | (5) | kept as the report |
| `t_\ast` (positive physical time chosen, F) | `t_\ast` | as `qc-row` (`t_\ast=\lvert t\rvert` or `T`) | kept |
| `P_0` (finite induced path), `d_0`, `b_0` (exterior potential), `B_0` (large imaginary potential), `f_0(t)`, `v(t)` (F.2-F.3) | `P_0`, `\mathsf n_P`, `b_0`, `\mathsf b_{\mathrm{im}}`, `f_0(t)`, `\mathsf x(t)` | the path has sites `0,\dots,\mathsf n_P`; the other components of the launch-at-zero vector | `d` reserved; `B_0` is `B_0` of the report's F.5, `v` field |
| `y_i` (components of a Choi kernel vector) | `y_i` | kept | |
| `E_0,E_1` (states of the complementary system), `P`, `c`, `\alpha,\beta_1` (F) | `\mathfrak e_0,\mathfrak e_1`, `\mathsf c_0,\mathsf c_1` (orthonormal codewords), `c_\perp=\Tr[(I-\supp\mathfrak e_0)\mathfrak e_1]` | as `qc-upper` (`\mathfrak e_j` for Eve's states) | `E_{ij}`, `\alpha` |
| `B_0,B_1` (arbitrary states in F.5), `c_B`, `J_0`, `b_{\min}`, `q`, `d` | `\mathfrak s_0,\mathfrak s_1`, `c_\perp(\mathfrak s_0,\mathfrak s_1)`, `\one_J`, `b_{\min}`, `q`, `\zeta_q` | states of Bob (or Eve), their complementary mass, the finite spectral projection of `\mathfrak s_0`, its smallest eigenvalue, the missing mass, the half-distance bound | `d` reserved |
| `E_0,E_1,\ldots` Eve; `\chi(B),\chi(E)` | `\chi(\mathsf B)`, `\chi(\mathsf E)` | Holevo quantities | as `j-definitions` |
| `K_j` (Kraus operators of the rectangle approximation, D.1), `V_j`, `L_j`, `k` | `\mathsf Y_j`, `\mathsf Z_j`, `\mathsf L_j`, `k` | `1\le j\le k\le2N`; `\mathsf Z_j` isometries into new pairs; `\mathsf L_j=\sqrt{1-\beta}\,\mathsf Y_j+\sqrt{\beta/k}\,\mathsf Z_j` | `K` code size, `V` field, `L` radius |
| `P_{\le k}` (Hermite projection) | `\mathsf H_{\le k}` | projection onto the span of normalised Hermite products of total degree at most `k` | `P` projection, `\Pi` plateau kernel |
| `b_m` (plateau output probability outside `K_m`) | `\varrho_m` | mass | as `qc-reduction` |
| `d` (mixing weight, D.4) | `\lambda_{\mathrm{mix}}` | `\min\{\varepsilon/16,[u\log(k/\beta)/(2(2\log2+3))]^2\}` | `d` reserved |
| `f_2` (D.4, F.5) | `\mathsf f_2` | as `j-definitions` (a) | |
| `b_y` (dwell durations), `\lambda=\sum_yb_y^2`, `X\sim\mathrm{Poisson}(\lambda)` (E.1) | `\mathsf r_y`, `\lambda=\sum_y\mathsf r_y^2`, `\mathsf X` | scaled nonnegative dwell durations; Poisson variable | `b_y` collides with `b` |
| `n` in E.1 (number of hops) | `n` | kept | |
| `\mathsf H_L=\sum_{k\ge L}(2a)^k/k!` | `\mathsf H^{\mathrm{ser}}_L` | series tail of C.1 | `H` is the Hamiltonian; the report writes `H_L` |
| `\theta,\mathcal U,A_\ast,\delta_J,e_J,B_1,D_\ast,C_h,s_m,N_s,L_s` | same | constants of (4) | kept |
| `C_h` | `C_h` | constant of (4) | kept |
| `\rho(x)=Me^{-x^2/2}` | `\rho` | the standard Gaussian density of the dictionary | kept |


## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3 A, (1) | `qa-rectangle` | (1) |
| section 3 A, (4) | `qa-rectangle` | (2) |
| section 3 A, (2) | `qa-rectangle` | (3) (in the proof) |
| section 3 A, (3) | `qa-rectangle` | (4) (in the proof) |
| section 3 G | `qa-tests` | none (parts (a) to (e)) |
| section 3 B, (5) | `qa-rank-one` | (1) |
| section 3 B, B.3 exact core-row formula | `qa-rank-one` | (2) |
| section 3 B, (6) | `qa-rank-one` | (3) |
| section 3 B, (7) | `qa-rank-one` | (4) |
| section 3 C, (8) | `qa-annulus` | (1) |
| section 3 C, (9) | `qa-annulus` | (2) |
| section 3 C, definitions of `c_L,\eta,q_L,u_L,e_L,H_L,d_L` | `qa-annulus` | statement |
| section 3 D, (10) | `qa-neighbourhood` | (1) |
| section 3 E.1, E.2 | `qa-vacuum` | statement (a) to (c) |
| section 3 E.3, (11) | `qa-criterion` | (1) |
| section 3 F, (12) | `qa-rare` | (1) |
| section 3 F.1 to F.4 | `qa-kernel` | statement (a) to (c) |
| summary item 1, sections 5 and 6 | `qa-open` | none |
