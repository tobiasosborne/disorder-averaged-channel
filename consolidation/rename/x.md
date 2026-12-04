# Rename table for prefix `x` (register theory/REGISTER.md sections 2-6a rows PL-1..PL-13 and the session manuscripts)

Sources translated: the session manuscripts `S/disorder_work/channel/Anderson_Channel_2D_3D_full.md` (CH rows),
`S/disorder_work/typeset/Anderson_Model_full.md` (AM rows), `S/disorder_work/typeset/Interacting_Chain_full.md` (IC rows),
`S/chat/04_continuum.md` (CT rows), the register rows themselves (TD, PL rows) and the plans `theory/plans/PLAN_A_claude.md`,
`PLAN_B_astra.md` (PL rows). `S/` = `sessions/2026-12-04_chat_session/raw/Anderson_Disorder_Session/`.

The register (section 2, "Notation clashes inside the register") records that the session used `W` for the Gaussian standard
deviation, `D` for two different things, `h` for four different things, and `eps` for `J/W`. The dictionary fixes `sigma`,
`h = J/sigma`, `v_x`, `o`. All translations below are applied in every node of prefix `x`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `W` (CH, AM, IC, TD, PL: standard deviation of the Gaussian site field) | `\sigma` | disorder strength: `H=-JA+\sigma\,\diag(v)` | dictionary; `W` is the benchmark's full width of the uniform law (register section 1). The register itself writes `sigma` for the same quantity in section 6a and never states `sigma = W` |
| `g_x`, `g_z`, `g_v`, `g` (standard Gaussian site variables) | `v_x`, `v_z`, `v` | independent standard Gaussians | dictionary: "the reports also write `g_x` for `v_x`" |
| walk vertices `v_0,\dots,v_m`, `v_j` (AM, CH Theorem K, CH Theorem R) | `y_0,\dots,y_m` (AM), `w_0,\dots,w_n` (CH-8) | vertices of a nearest-neighbour walk | `v_x` is the reserved name of the potential |
| site label `v` in `\sum_v`, `B_v`, `f_v`, `e_v` (AM, CH Theorem K) | `y` or `z` as stated in the node | a site | same |
| matrix-unit labels `(u,v)` in `K_{xy;uv}`, `\lvert u\rangle\langle v\rvert` (CH) | `(u,w)`, `K_{xy;uw}` | ket input site `u`, bra input site `w` | `v` is reserved |
| `\varepsilon = J/W` (AM, IC), `\epsilon` (IC dressing section), `eps = J/sigma` (PL) | `h` (macro `\hop`) | `h=J/\sigma` | dictionary names `J/\sigma` as `h`. In IC the manuscript writes `\epsilon=\lvert J\rvert/W` in units of `\lvert J\rvert`; the node writes `h=\lvert J\rvert/\sigma` |
| `h` as hafnian `h(C)` (CH-1) | `\operatorname{haf}(C)` | hafnian of the Gram matrix, diagonal ignored | `h` reserved |
| `h` as degree index in `\sum_{h>N}` (CH-6) | `q` | total hopping order `m+n` | `h` reserved |
| `h_j` as potential values `(z-h_j)^{-1}` (CH-6 proof) | `\vartheta_j` | real site energies | `h` reserved |
| `h(E)=(D-E)^{-1}b` (PL-2) | `\phi(E)` | cavity vector | `h` reserved |
| `h` as threshold in `P(L_x>h)` (AM-5) | `\vartheta` | threshold in `(0,1)` | `h` reserved |
| `h\in\mathbb R^r` detuning vector `K_I(h)` (AM-8) | `\mathbf c=(c_1,\dots,c_r)` | scaled detunings `c_j=\sigma(v_j-v_0)/J` | `h` reserved |
| `h_i` site fields `N(0,W^2)` (AM-11 appendix) | `\sigma v_i` | site field | `h`, `g` |
| `d_x` site field in hopping units (IC, AM-12): `d_x\sim N(0,\epsilon^{-2})` | `\phi_x=v_x/h` | site energy in units of `\lvert J\rvert` | `d` reserved (distance) |
| `d_x=\deg x` (AM) | `\deg x` | degree of the start vertex | `d` reserved |
| `d_e`, `\delta_b` (detuning of an edge) | `\delta_e` | `\delta_e=(\sigma/\lvert J\rvert)(v_i-v_j)`, in IC `\delta_b=\phi_x-\phi_{x+1}` | `d` reserved |
| `d=2,3` (lattice dimension in CH) | `\mathsf d` | dimension of `\mathbb Z^{\mathsf d}` | `d` reserved (distance `d=R+1`) |
| `D=W^2t^2` (CH-1, CH-2) | `\Lambda=\sigma^2t^2` | Gaussian dephasing exponent | register section 2: `D` clashes with the degree bound `D=2d` of CH-6, CH-7, CH-9, AM. The degree bound keeps `D`. |
| `\lambda=W^2t^2` (CH-8) | `\Lambda=\sigma^2t^2` | same | `\lambda(\tau)` is reserved |
| `\lambda_j` (CH-4, divided-difference nodes) | `\lambda_j` | nodes (frequencies) of a diagram | kept: the reserved symbol is `\lambda(\tau)` with an argument, the nodes are indexed |
| `P` (monomial in CH-4) | `\Omega` | Laurent monomial | `P` reserved (escape) |
| `H_m(\lambda_0,\dots,\lambda_r)` (CH-4) | `\mathcal S_m(\lambda_0,\dots,\lambda_r)` | complete homogeneous symmetric polynomial | `H` reserved |
| `\ell_j=s_{j+1}-s_j` (CH-2, CH-3, CH-4 interval lengths) | `l_j` | interval lengths | `\ell` reserved |
| `\ell_\pi` (AM residence-time vector) | `l_\pi` | residence-time vector | dictionary writes `l_x` (reports write `\ell_x`) |
| `\ell_\epsilon=1+\log(1/\epsilon)` (AM-12) | `\mathcal L_h=1+\log(1/h)` | log factor | `\ell` reserved, here it is `\ell+1`, kept as a separate symbol |
| `\tau=\lvert J\rvert\lvert t\rvert` (AM, IC: hopping time) | `a=\lvert J\rvert\lvert t\rvert` | hopping time | `\tau` reserved (`\tau=\log(JT)/\ell`). `a=Jt` is the report's own symbol in AM |
| `T=1+\tau`, `M=1+\tau` (AM-11, AM-12) | `\bar a=1+a` | `1+a` | `T`, `M` reserved |
| `M` as cutoff integer (`X_{[M]}`, AM-2; `\Phi^{[N,M]}`, CH-7; `M\ge r` in AM-9) | `n_0` (AM-2), `m_0` (CH-7, AM-9) | truncation order | `M=1/\sqrt{2\pi}` reserved |
| `M_{a,b}(z,w)` (CH-6) | `\mu_{a,b}(z,w)` | site factors of the two-frequency formula | `M` reserved |
| `F_{\alpha,\beta}` (CH-6), `F_{r,s}` (CH-9), `F_{r,k}(a,h)` (AM-8) | `\Psi_{\alpha,\beta}`, `\Upsilon_{r,s}`, `\Psi_{r,k}` | product of site factors (CH-6); two-resolvent site factor (CH-9); endpoint probability power (AM-8) | `F` reserved (bridge-range law); CH-9 uses `\Upsilon` so that it does not clash with `\Psi_{\alpha,\beta}` of the node `x-ch-anylaw` |
| `G(z)` scalar Gaussian transform (CH-9) | `\mathcal G(z)` | `\mathcal G(z)=\sqrt{\pi/2}\,\sigma^{-1}\operatorname{erfcx}(z/(\sqrt2\sigma))` | `G(z)` is the resolvent in the dictionary |
| `g(z)` one-site Stieltjes transform (CH-6) | `g(z)` | `g(z)=\int(z-\vartheta)^{-1}\dd\mu(\vartheta)` | kept (lower case, no clash) |
| `w_F(\xi)` Faddeeva function (CH-6) | `w_{\mathrm F}(s)` | Faddeeva function | `\xi` reserved |
| `\xi` integration variable in `\int\mathcal R(p/2+\ii\xi,\dots)\dd\xi` (CH-9) | `\omega` | frequency variable | `\xi` reserved |
| `\rho` density operator (CH) | `\varrho` | density operator | `\rho` reserved (Gaussian density); dictionary writes `\varrho` |
| `h_\nu(g)` normalised Hermite functions (CH-8) | `\mathcal H_\nu(v)=\prod_x\mathrm{He}_{\nu_x}(v_x)/\sqrt{\nu_x!}` | Hermite chaos basis | `h` reserved |
| `B_m^{\pm}(z)`, `\mathcal B_{\pi,b}` (CH-3) | `\beta_m^{\pm}(z)`, `\mathcal B_{\pi,c}` | Bessel factor; one-dimensional diagram amplitude | `B=4\mathsf d\lvert Jt\rvert` is used in CH-1 of the same node; the branch list `b` clashes with the bra-move count `b(p)` |
| branch indicators `b_j\in\{L,R\}` (CH-2, CH-3, CH-4) | `c_j` | branch of the `j`-th insertion | clash with `b(p)` in the same node |
| positions of stays `(a_i,b_i)` (CH-1) | `(q_i,q_i')` | positions of the stays | `a(p),b(p)` are the move counts |
| `z_\nu,w_\nu,h_{j,b,\nu}` (CH-4 Laurent variables) | `\alpha_\nu,\gamma_\nu,\varkappa_{j,c,\nu}` | Laurent variables | `h`, `v`, `w` |
| `R_n^{[N]}`, `B_n`, `D_n`, `L`, `L_0`, `\mathcal F_n` (CH-10) | same | blocks of the continued fraction | `R` bare is reserved, but `R_n` is indexed and denotes an operator; the node says so. `L` is the generator, not the loss `L_x` of AM |
| `\mathcal R_{xy;ab}(z,w)` (CH-9) | `\mathcal R_{xy;ab}(z,w)` | two-resolvent average | kept (calligraphic, indexed) |
| `\sigma_i=\pm1` signs (AM-1) | `\epsilon_i=\pm1` | sign `+1` for `U`, `-1` for `\bar U` | `\sigma` reserved |
| `Q=D\varepsilon e^{(\eta+\beta)^2/2}/\beta` (AM-9) | `\mathcal Q` | convergence ratio | `Q_d` reserved |
| `\rho_x` scaled density of states (AM-9) | `\varrho_x` | scaled density of states | `\rho` reserved |
| `g_q(E)` Gaussian density of variance `q` (AM-9) | `\mathsf g_q(E)` | Gaussian density | `g` was a field letter in the report |
| `A_{r,k}(a)`, `c_r` (AM-8) | `\mathcal A_{r,k}(a)`, `\gamma_r` | coefficient, normalising constant | `A` reserved (adjacency) |
| `A(S)` (IC-2, IC-5) | `\mathcal A(S)` | inclusion-exclusion coefficient of a bond set | `A` reserved |
| `A_e`, `K_e`, `S_e`, `R` (AM-11 appendix) | `\mathsf a_e`, `K_e`, `S_e`, `\mathcal R_e` | oriented partial isometry, hopping term, generator of the rotation, remainder | `A`, `R` reserved |
| `A_i`, `B_{ij}`, `C_{ij}`, `Q`, `R_b`, `T_b`, `L_i`, `I`, `T` (AM-12 dressing) | `\mathsf p_i`, `\mathsf q_{ij}`, `\mathsf c_{ij}`, `\mathsf Q_\ast`, `\Gamma_b`, `\mathfrak T_b`, `\Omega_i`, `\mathsf V`, `\mathfrak T` | first-order dressing term, second-order term, commutator, dressed projector, hop `c_x^\dagger c_{x+1}`, hopping term, frequency operator, interaction `2v\sum n_xn_{x+1}`, total hopping | `A,B,Q,R,L,T,I` reserved or used with other meaning in the node |
| `D` as threshold in AM-12 (`D\ge 1+4\lvert v\rvert`, event `G_D`) | `\Delta`, `G_\Delta` | threshold on the gaps | `D` is the degree bound in the same node |
| `I` (set of edges meeting `x`, AM-11) | `\mathcal I` | edges meeting `x` | `I` is the interaction in AM-12 |
| `R>4D` (constant in AM-7 proof) | `\Xi>4D` | cutoff constant | `R` reserved |
| `\Sigma_r`, `\mathbf 1\mathbf 1^T` | same | `\Sigma_r=I_r+\mathbf 1\mathbf 1^T` | kept |
| `v=V/(2\lvert J\rvert)` (IC, AM-11, AM-12) | `v` | interaction strength in units of `\lvert J\rvert` | kept: the reserved symbol is `v_x` with a site index; the node states that bare `v` is this parameter and that no potential appears unindexed |
| `h=1+2\lvert v\rvert` (IC Lemma 2) | `\beta_v=1+2\lvert v\rvert` | bound on a boundary bond | `h` reserved |
| `D_0`, `I`, `T` (IC, AM-12: diagonal, interaction, hopping parts) | `\mathsf D_0`, `\mathsf V`, `\mathfrak T` | diagonal part, interaction, hopping | `I`, `T` |
| `Y`, `Y_e`, `Y_i` (loss/memory loss) | `Y`, `Y_e`, `Y_i` | random loss | not reserved, kept |
| `I_k(\tau,v)=\int g^k` (IC-1) | `I_k(a,v)` | integral of the `k`-th power of the dimer transfer | kept, argument `\tau\to a` |
| `p_\tau(u)`, `p_a(z)` (AM, IC) | `p_a(u)`, `p_a(z)` | `\sin^2(a\sqrt{1+u^2})/(1+u^2)` | `p` with a time subscript is reserved for the population `p_t(x)`; the report's `p_a` takes a real-line argument and is a different function, so the node writes `p_a(\cdot)` with an argument and says so |
| `B_{b,r}(a,\varepsilon)` | `B_{b,r}(a,h)` | Gaussian rank bound | `\varepsilon\to h` |
| `\mathrm J_m` Bessel function of the first kind vs. hopping `J` | `\mathrm J_m` (roman) | Bessel function | disambiguation only |
| `\nu` (Kraus index CH-8), `\nu_x` (AM-9 spectral measure) | `\nu` (CH-8, array), `\nu_x` (AM-9) | different nodes | kept |
| `\ell` (Gaussian covariance range, CT-2, CT-3) | `\varpi` | range of the regularised white-noise covariance | `\ell` reserved |
| `\kappa` (kinetic coefficient `\hbar^2/2m`, CT) | `\varkappa` | kinetic coefficient | `\kappa(\tau)` reserved |
| `\sigma` (white-noise strength in CT) | `\sigma_{\mathrm{wn}}` | strength of the continuum white noise | `\sigma` is the lattice disorder strength of the dictionary; CT is a different model |
| `a` (lattice spacing in CT) | `a_{\mathrm{lat}}` | lattice spacing | `a=Jt` elsewhere |
| `\rho` trace-class input (CT-1) | `\varrho` | density operator | reserved |
| `b=2\kappa/\ell^2` (CT-3) | `b_0=2\varkappa/\varpi^2` | inverse time scale | local |
| `B_d(t)`, `C_d(t)` (TD-1) | `B_{\mathsf d}(t)`, `C_{\mathsf d}(t)` | coefficients of `\sigma^2`, `\sigma^4` in the return probability | `C_d`, `d` are reserved (strong-disorder coefficient `C_d`, distance `d`); the register's `d=2,3` is the lattice dimension |
| `R_d(t)` (TD, register section 1) | `R_{\mathsf d}(t)` | return probability `\E\lvert\langle0\vert\ee^{-\ii tH}\vert0\rangle\rvert^2` | `R` reserved with `R=d-1` |
| `\epsilon^2\log(1/\epsilon)` (PL-4) | `h^2\log(1/h)` | possible correction term | translation `\epsilon\to h` |
| `\mu` (PL-7 to PL-13, interpolation parameter in `[0,1]`) | `\mu` | interpolation parameter | kept; not reserved; `\mu_{a,b}` of CH-6 is in another node |
| `\kappa` (PL-9 to PL-12, dephasing rate; `\kappa=(1-\mu)\sigma^2t`) | `\kappa` | dephasing rate | kept in these nodes; `\kappa(\tau)` is not used in them |
| `\Pi_V`, `\Pi_V(x,y)` (PL-9, PL-12) | `\Pi_V`, `\Pi_V(x,y)` | plateau operator of the sample `V`, `\sum_n\lvert\psi_n(x)\rvert^2\lvert\psi_n(y)\rvert^2` | `\Pi_{xo}` of the dictionary is the disorder average `\E\sum_E\lvert\langle x\vert\Sp_{\{E\}}o\rangle\rvert^2` of the amplitude; here `\Pi_V(x,y)` is the squared-modulus matrix of the sample `V`. The node says so. |
| `P` (site pinching superoperator, PL-10), `Q=1-P`, `S=-\ii\,\mathrm{ad}H`, `T_a`, `G=P(p-S+\kappa Q)^{-1}P` | `\mathcal P`, `\mathcal Q`, `S`, `T_a`, `G` | site pinching, its complement, Liouvillian, population resolvent | `P`, `Q`, `G` reserved. `G` here is the population resolvent of the dephased channel, not the dictionary's resolvent; the node says so |
| `A_B` plateau, `w_B(E)`, `a(E)`, `D` matrix (PL-2) | `A_B`, `w_B(E)`, `a(E)`, `D` | launch-site conditioned plateau | local to `x-pl-planb`; `A` here is a plateau value, the node says so |
| `\Gamma=(1-D_B)HD_B` (PL-5) | `\Gamma` | flux operator | `D_B` is the detector projection onto the box |
| `S_B(t)` (PL-5) | `S_B(t)` | survival (retained) probability in the box `B` | local |

| `T` (set of bonds, IC section 2), `F(T)=\E Y(H_T)^k` | `\mathcal T`, `\mathcal M(\mathcal T)` | bond set; moment with hops only on `\mathcal T` | `T` reserved, `F` reserved |
| `a_S`, `a_S^{(r)}` (IC Prop. 6) | `\omega_S`, `\omega_S^{(r)}` | scaled limit of the inclusion-exclusion coefficient | `a=Jt` is the hopping time |
| `\mathcal P` (the seven pair supports, IC Prop. 6) | `\mathcal S_2` | set of seven two-bond supports | `\mathcal P` is the site pinching in PL-10 |
| `x` (unchosen ordered times), `y` (chosen times), `z` (rescaled variable) in IC Prop. 6 | `\mathbf s`, `\mathbf y`, `\mathbf z` | time variables | `x` is a site |
| `\Delta_m=Z_m-Z_{m-1}` (IC Lemma 2) | `\Delta Z^{(m)}` | difference of truncated evolutions | `\Delta` is a threshold in AM-12 |
| `\Delta_i=G_x-G_{x+1}`, `G_x` (IC typical samples) | `\Delta_i=v_x-v_{x+1}`, `v_x` | gap of standard Gaussians | dictionary: `v_x` |
| `X` (limit law, IC-8), `\eta` (small parameter in the tail argument) | `\mathcal X`, `\eta'` | limit variable; small parameter | `X` is the loss in AM; `\eta` is the regulator |
| `F_{\mathrm O}(z)` (TD-6), `I_{20}(2t)`, `I_0(2t)` (TD-2) | `F_{\mathrm O}(z)`, `\mathrm I_{20}(2t)`, `\mathrm I_0(2t)` | scaled wire return; modified Bessel functions | roman `\mathrm I` for Bessel functions; `I` is the interaction in AM-12 |
| `A_1,\dots,A_4`, `B_g`, `P_g` (TD) | `\mathsf a_1,\dots,\mathsf a_4`, `\mathsf B`, `P` | order-`n` amplitude corrections, second-order term of the sample, sample return probability | `A` reserved (adjacency); `g` is the dictionary's Gaussian variable name in the reports |
| `W^2`, `W^4` (TD) | `\sigma^2`, `\sigma^4` | coefficients in the expansion in disorder strength | `W` |
| `h=\mu\sigma^2/\kappa^2` (PL-11) | `\mathsf q` | relative variance of the bond detuning | `h=J/\sigma` |
| `I(z)` (PL-11) | `\mathcal I(z)` | lattice integral | `I` reserved |
| `a=p+\kappa` (PL-10) | `a_0` | shifted frequency | `a=Jt` |
| `W_xy` (bond rate, PL-9, PL-11) | `W_{xy}` | bond conductance | `W` is the disorder strength in the reports; here it is a rate and the node says so |
| `\gamma` (PL-13) | `\gamma` | noise amplitude of the paper; read as `\sigma` since `b=\gamma^2t^2=\sigma^2t^2` | kept, with a note in the node |
| `S`, `B`, `Q`, `P` as superoperators (PL-7 to PL-12) | `\mathcal S_H`, `\mathcal B`, `\mathcal Q`, `\mathcal P` | Liouvillian, flight kernel, coherence projection, site pinching | `S`, `B`, `Q`, `P` reserved |
| `\Pi_V` (CH-9 / PL-9 / PL-12) | `\Pi_V` | squared-modulus matrix of the sample | see the earlier row |
| `\Delta` (graph Laplacian, PL-7) | `\Delta_{\mathrm{gr}}` | graph Laplacian `A-\operatorname{diag}\deg` | `\Delta` is a threshold in AM-12 |

## Displays

The session manuscripts number their displays as follows; each is renumbered by hand in the node.

| report display or section | node id | node display number |
|---|---|---|
| CH manuscript section 2, Theorem 1, (1), (2) | `x-ch-series` | (1), (2) |
| CH section 4, (5), (6) (Theorem 3) | `x-ch-series` | (3), (4) |
| CH section 5, (7) (Theorem 4) | `x-ch-series` | (5) |
| CH section 6, (8) | `x-ch-series` | (6) |
| CH section 3, (3), (4) (Theorem 2) | `x-ch-dilation` | (1), (2) |
| CH Theorem K, (K1), (K2), (K3) | `x-ch-dilation` | (3), (4), (5) |
| CH Theorem C, (C1), (C2), (C3) | `x-ch-dilation` | (6), (7), (8) |
| CH Theorem E, (E1)-(E4) | `x-ch-laplace` | (1)-(4) |
| CH Theorem R, (R1), (R2), (R3) | `x-ch-laplace` | (5), (6), (7) |
| CH Theorem F, (F1), (F2) | `x-ch-anylaw` | (1), (2) |
| AM section 2, (1) | `x-am-strong` | (1) |
| AM section 3, (2), (3) | `x-am-strong` | (2), (3) |
| AM section 4, (4) | `x-am-strong` | (4) |
| AM section 5 (5)-(8), (8a), section 5.2 (8b), section 6 (9), (10), section 7 (11), (12), section 8 (13), appendix (P1), (P2), dressing (D1) | `x-am-strong` | displays (1)-(18) as numbered in the node: (1) walk formula, (2)-(3) bridge orders, (4) rank bound, (5)-(6) excursion moments, (7)-(8) rare events, (9) typical law, (10) infinite-time first, (11)-(12) minimal interval, (13)-(14) density of states, (15) form factor, (16)-(17) cutting, (18) dressing |
| IC section 2, (1); section 3, (2); section 4, (3); section 5, (4); section 6, (5); appendix (P3); typical samples | `x-ic-xxz` | (1) singleton, (2) bulk moments, (3) inclusion-exclusion bound, (4) locality tail, (5) rank truncation, (6) variance, (7) bound on `I_2`, (8) second coefficient, (9) dephased limits, (10) crossover `B(\lambda)`, (11) typical-sample law, (12) its tail |
| register CT-1..CT-4, TD-1..TD-6 | `x-ct-continuum`, `x-td-numerics` | no displays numbered in the register |
| register PL-1..PL-13 | `x-pl-small`, `x-pl-planb`, `x-pl-ko` | no displays numbered in the register |

(The numbers for the AM and IC rows are fixed in the node files, where every referred display carries a `\tag`.)
