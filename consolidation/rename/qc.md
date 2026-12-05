# Rename table for prefix qc (REPORT26, referee REVIEW26)

REPORT26 continues REPORT23 (prefix `j`) on the plane. The conventions of the `j` nodes are kept: rates in nats per
independent use with a fresh field (and a fresh uniform time for an ordinary window); `h=J/\sigma`, `\ell=\log(1/h)`;
`a=J t_\ast`, `s=\sigma t_\ast` with `t_\ast=\lvert t\rvert` for an instant and `t_\ast=T` for an ordinary window
(the report writes `a=J|t|`, `s=\sigma|t|` "use `T` for windows"; the referee writes `\tau`, which is a reserved
letter, so the node files write `t_\ast`); capacities, coherent information and the private rate on the infinite
output as in `j-definitions`. The report has no table of departures from the dictionary other than the rows quoted
in its section 2; each is decided below. Every node says in a `Reading.` remark which of the replacements it uses.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `N_s` (restricted instantaneous or window channel) | `\mathcal N_s` | the channel `\Phi_t\rvert_S` or `\bar\Phi_T\rvert_S` | `N` is the box dimension (section 7 of the report); `j-definitions` writes `\mathcal N` |
| `\Gamma_s` (normalized, reference-first Choi state) | `\Gamma_s` | `(\id\otimes\mathcal N_s)(\lvert\mathrm{Bell}_S\rangle\langle\mathrm{Bell}_S\rvert)`, block `ij` equal to `\mathcal N_s(E_{ij})/n` | kept; the report notes that it reverses the order of `d-structure` (output first) |
| `B`, `B'`, `\mathsf R` (whole receiver, its copy, finite reference) | `\mathsf B`, `\mathsf B'`, `\mathsf R` | systems | as `j-definitions`; `B_N`, `B_\ast` are constants |
| `P` (projection onto a row, or half-plane), `P_S` | `\one_{\mathrm{row}}`, `\one_{\mathrm{half}}`, `\one_S` | orthogonal projections on `\ell^2(\Z^2)` | `P_R` is the reserved square escape; `\Sp` is a spectral projection |
| `b_i` (clean horizontal output mode `e^{\mathrm iaA_x}\lvert x_i\rangle`) | `\psi_i` | unit vectors in `\ell^2(\Z)` | `b=s^2` and `b(s)`, `b_S` are used in `j-late` and in section 7 |
| `b(s)=1+\log(2s)` | `\mathfrak b(s)` | logarithmic factor | as `p-window` (2); `b=s^2` is the report's local name in `j` |
| `\eta` (time-averaged `z^{2L}`: `1` for an instant, `1/(2L+1)` for a window) | `\varkappa` | normalisation of the tilted time law | `\eta=\delta/2` is an exponent in `j-box`; `\kappa(\tau)` is reserved with its argument |
| `d_L^\ast=e^{a^2/(L+1)}-1` | `\beta_L` | cost of discarding the paths with down steps | `d` is the reserved distance |
| `k_L=2m_L+e_L^2` | `\mathsf k_L` | block error | `k_d` is reserved with the subscript `d`; `k_i` is a degree in `j-plateau` |
| `f` (Bell overlap of the filtered two-qubit state) | `\vartheta` | overlap with the Bell vector | `\mathsf f_m` is the modulus of `j-definitions` (a) |
| `p_\ast=2\eta/(\lvert c_1\rvert^{-2}+\lvert c_2\rvert^{-2})` | `\mathsf p_\ast` | success scale of the row | `p=\sqrt\pi h/2` in `d-plateau`, `j-plateau` and in `qc-mixed` |
| `p_F` (not named in the report; the referee's reference-success probability) | `p_F` | `(\min_i\lvert c_i\rvert^2)(\lvert c_1\rvert^{-2}+\lvert c_2\rvert^{-2})/n` | kept (referee) |
| `F` (reference filter, referee) | `\mathscr F_{\mathsf R}` | `\min_i\lvert c_i\rvert\sum_i c_i^{-1}\lvert i\rangle\langle i\rvert` | `F` is reserved |
| `F_b` (erasure flag state) | `\varpi` | fixed pure state orthogonal to the range of the operation | `F` is reserved; `\mathsf f_b` would clash with `\mathsf f_m` |
| `Z` (checkerboard sign) | `\mathsf Z_{\mathrm{cb}}` | `\diag((-1)^{x_1+x_2})` | `Z_e` is an edge operator in `d-hopping`; `Z`, `Z_t` are partial traces in sections 7 and 8 |
| `K=\E[e^{-\mathrm itH}]\rvert_S` (mean amplitude) | `\mathsf K_t` | contraction from `\ell^2(S)` to `\ell^2(\Z^2)` | `K` is a code size in section 7; the node `qc-upper` writes `\mathsf K` for the code size and `K_s` for the constant |
| `1` (constant vector of the field space) | `\Omega` | the vacuum of `d-memory` (a) | `d-memory` uses `\Omega` |
| `W`, `W_k` (Stinespring isometry of the antidegrader, slices) | `\mathcal A`, `\mathcal A_k` | isometry from the field space into `\mathsf B'\otimes\mathcal K` and its slices | `W` is the stochastic matrix of `j-plateau` and `W_a` the window map of `d-hopping` |
| `\mathcal K` (environment of the antidegrader) | `\mathcal K_{\mathrm{env}}` | the environment space | `\mathcal K=\C^N` is the box space of `j-box` |
| `D` (Hermitian observable in (9)) | `\mathsf O` | Hermitian contraction on `\mathsf R\otimes\mathsf B_m` | `D_i` are distances, `D(h)` the remainder |
| `B_m` (receiver of the compressed Choi state) | `\mathsf B_m` | sites of the rectangle enlarged by `m` layers, with one flag | system, as `\mathsf B` |
| `\mathcal V_m` (common kernel of antisymmetric projectors) | `\mathscr S_m` | subspace of `\mathsf R\otimes\mathsf B_m\otimes\mathsf B_m` | `\mathcal V_a` is the polar isometry of `j-small`; `V_d` is reserved |
| `\Lambda_m(D)` (support function) | `\mathsf s_m(\mathsf O)` | `\lambda_{\max}` of the compression | `\Lambda` is a finite box in `j-late`, `j-box` and in section 8 |
| `P_{\mathcal V_m}` | `\one_{\mathscr S_m}` | projection onto `\mathscr S_m` | `P` as above |
| `q_m` (output mass outside the rectangle) | `\varrho_m` | mass | `q=e^{-b}` in the `j` nodes and `q=a/(L+1)` below |
| `q=a/(L+1)` | `\mathsf q` | ratio of consecutive vertical coefficients | as above |
| `B_0` (finite connected open square, section 8) | `\Lambda_0` | the core box, `N_0` sites | `B_0`-type letters are constants or receivers |
| `b` (blank site of `B_0\setminus S`), `\lvert b\rangle` | `x_\flat`, `\lvert x_\flat\rangle` | the blank site | `b` is used for `b(s)`, `b_i` |
| `C=\begin{pmatrix}U&V\\V^\ast&W_0\end{pmatrix}` (unnormalised plane Choi matrix, section 8) | `\mathcal C=\begin{pmatrix}\mathsf X_{11}&\mathsf X_{12}\\\mathsf X_{12}^\ast&\mathsf X_{22}\end{pmatrix}` | blocks by output inside or outside `\Lambda_0` | `C` is the capacity, `\mathcal C_s` the Choi matrix of `j-box`, `U` the propagator, `V` the field, `W` as above |
| `D_0`, `D_t` (tail Choi operator, section 8), `D_+`, `Z` (section 7) | `\mathcal D_0`, `\mathcal D_t`, `\mathcal D_+`, `Z_+` | `\mathcal D_0=\lim_{\varepsilon\downarrow0}\mathsf X_{12}(\mathsf X_{22}+\varepsilon I)^{-1}\mathsf X_{12}^\ast`; `\mathcal D_+=(\Gamma-\Gamma_{\mathcal M})_+`, `Z_+=\Tr_{\mathsf R}\mathcal D_+` | `D` as above |
| `Z_t=\Tr_BD_t` | `Z_t` | partial trace over the receiver | kept |
| `L_2` (right inverse of the restriction `T_2`), `T_2` | `\mathsf B_2` (right inverse), `\mathsf T_2` | `\mathsf T_2=(\one_S\otimes I)\rvert_{\mathrm{Sym}^2\Lambda_0}` | `L_a` is the edge map of `d-hopping`; `L_2(q)` below |
| `L_2(q)` (relative entropy of `((1+q)/2,(1-q)/2)` to uniform) | `\mathscr L_2(q)` | as in `j-plateau` | `L` is a radius |
| `H_2(x)` | `H_2(x)` | binary entropy `H_{\mathrm{cl}}(x,1-x)` | kept (as `in-coding` (a)) |
| `f_n(z)` in (14) | `\mathsf f_n(z)` | `2z\log n+(1+z)\log(1+z)-z\log z` | identical to `j-definitions` (a) |
| `d_s` (Choi distance bound in (12)) | `\zeta_s` | bound on the full trace distance | `d` is reserved |
| `c=2^{-3/7}\Gamma(1/14)/\sqrt\pi` (10) | `c_0` | constant | as `j-late`; `c_i` are the row coefficients |
| `v=s^\alpha`, `v_0=\max(4,4h,1/h)` | `\upsilon=s^\alpha`, `\upsilon_0` | threshold | as `j-late`; `v_x` is the field |
| `\alpha=1/(4A_\ast+10)` | `\alpha` | exponent | kept (`\delta` of `j-late` is not used) |
| `K` (rank of a private or entanglement test), `K_s`, `K'` | `\mathsf K`, `K_s`, `K'` | code size; constants | `K_s=4h+\sqrt{6\log(2s)}` as `j-late` |
| `\xi_j`, `\xi`, `\beta_j` (Eve's states, section 7 step 3) | `\mathfrak e_j`, `\mathfrak e`, `\mathfrak b_j` | unconditioned, common and conditioned states of Eve | `\xi` is reserved; `\beta_L` is used above |
| `B=h\sqrt{nU_h}`, `D=[w+2+16/\theta]^2`, `C`, `C'` (section 8 step 4) | `\mathfrak B`, `\mathfrak D`, `\mathfrak C`, `\mathfrak C'` | constants of the threshold | `B_N`, `D_i`, `C_\ast`, `C_{\mathrm{row}}` |
| `u_L`, `v_L`, `e_L`, `m_L`, `c_i`, `D_i`, `L`, `l_0`, `A_x`, `A_{\mathrm{row}}`, `C_{\mathrm{row}}` | same | row quantities | kept; `u_L,v_L` are moments of `1-z` and are not the threshold `\upsilon` |
| `a_h`, `\nu`, `\theta`, `U_h`, `L_s`, `N`, `b_S`, `K_s`, `G_N`, `Y`, `\epsilon`, `A_\ast`, `C_\ast`, `w` | same | constants of section 7 | kept, as `j-late` and `p-window` (1) |
| `\mu_{N_0}`, `c_{N_0}`, `\gamma`, `r_0` (section 8) | `\mu_{N_0}`, `c_{N_0}`, `\gamma`, `r_0` | constants of `j-box` (a) for the core box | kept |
| `y_\ast`, `y_{16}` | `y_\ast`, `y_{16}` | hashing yields | kept |
| `E_{ij}` (matrix unit of `S`) | `E_{ij}` | `\lvert o_i\rangle\langle o_j\rvert` or `\lvert i\rangle\langle j\rvert` | kept |
| `I_c`, `Q`, `P_{\rm priv}`, `Q_\leftrightarrow` | `I_c`, `Q`, `P_{\mathrm{priv}}`, `Q_\leftrightarrow` | as `j-definitions`; `Q_\leftrightarrow` is defined in each node that uses it | kept |
| `s_0` (integer threshold in (9)) | `s_0` | kept; `s_0=6/7` of `j-late` is not used here | the node says so |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3, (1) (definitions) | `qc-row` | (1) |
| section 3, (2) | `qc-row` | (2) |
| section 3, (3) | `qc-row` | (3) |
| section 3 step 4 (rms and mean bounds on the normalised column) | `qc-row` | statement part (b), no number |
| REVIEW26 audit of item 1 step 5 (uniform constant `C_{\mathrm{row}}`) | `qc-row` | (4) |
| section 4, L and the two-qubit test | `qc-distillable` | (1) |
| section 4, (4) (`p_*`, `y_*`) | `qc-distillable` | (2) |
| section 4, (5) (partial transpose) | `qc-distillable` | (3) |
| section 4, (6) (rate) | `qc-distillable` | (4) |
| section 4 steps 4 to 6 (conditioned bond channels, erasure completions) | `qc-conditioned` | (1) bounds, (2) broadcast |
| section 5, (8) | `qc-vacuum` | (1) |
| section 5, (7) | `qc-vacuum` | (2) |
| section 6, (9) | `qc-reduction` | (1) |
| section 8, (13) | `qc-reduction` | (2) |
| section 7, (10) | `qc-upper` | (1) |
| section 7, (11) | `qc-upper` | (2) |
| section 7, (12) | `qc-upper` | (3) |
| section 7, capacity bound | `qc-upper` | (4) |
| section 8, one-use obstruction, (14) | `qc-mixed` | (1) |
| section 8, plateau model `I_c` | `qc-mixed` | (2) |
| sections 10, 11, summary first paragraph | `qc-open` | none |

Two further symbols: `\mathcal G` (antidegrading channel, used in `qc-reduction` and `qc-vacuum`) is kept as in the report; `\mathcal E` in `qc-vacuum` is the field space of `d-memory`, whereas in `qc-conditioned` it is the unnormalised operation `X\mapsto PN_s(X)P` of REVIEW26; the two never occur in one proof.

## Symbols local to the nodes that the report does not name (added in the audit)

| report | node symbol | node | meaning |
|---|---|---|---|
| "the projected column from launch `i`" (§3 step 4) | `\mathsf C_i(z)`, `\mu` in `\E_\mu` | `qc-row` | projected sample column; expectation over the field and the tilted time law (the transcriber's names) |
| "the normalised column" `b_i+g_i` | `\psi_i+g_i` | `qc-row` | `g_i` kept |
| `F_i` (report/referee, integration by parts) | `\Xi_i` | `qc-upper` | `\partial_ig/\lVert\nabla g\rVert^2`, as `j-late` |
| layer-cake mesh `b` | `\mathsf m` | `qc-upper` | `b` is taken by `\mathfrak b(s)` |
| decoder to a qubit | `\mathsf D_{\mathrm{dec}}` | `qc-conditioned` | transcriber's name for "deterministic qubit decoding" |
| output compression (§6) | `\mathcal Z_m` (`\mathcal Z_d` in `qc-conditioned`, as `j-definitions`) | `qc-reduction` | keeps the sites of the rectangle `\Lambda_m`, sends the rest to the flag `\lvert\star\rangle` |
| antisymmetric projectors (§6) | `\Pi^-_{\mathsf R\mathsf B}`, `\Pi^-_{\mathsf R\mathsf B'}` | `qc-reduction` | transcriber's spelling out of "antisymmetric projectors ... zero outside `S`" |
| set of averaged marginals | `\mathsf C_m` | `qc-reduction` | compact convex set whose support function is `\mathsf s_m` |
| broadcast channel | `\mathcal B` | `qc-reduction`, `qc-conditioned` | as in the report's "broadcast" |

Convention. The normalised Choi state is reference first in every `qc` node (block `ij` equal to `\mathcal N_s(E_{ij})/n`); the node `d-structure` writes the output first (`\langle i,k\rvert\mathcal C\lvert j,l\rangle=\langle i\rvert\Lambda(E_{kl})\lvert j\rangle`). The four-point moments `\E\sum_\lambda\psi_\lambda(x)\psi_\lambda(i)\psi_\lambda(y)\psi_\lambda(j)` of `d-structure` (c) are fully symmetric, so the entries of `\Gamma_{\infty,m}` do not depend on the order. Each of `qc-distillable`, `qc-vacuum`, `qc-reduction`, `qc-upper` and `qc-mixed` says this where it first uses a Choi state.
