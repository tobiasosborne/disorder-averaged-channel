# Rename table for prefix q (REPORT21, referee REVIEW21)

All nodes of this prefix concern the open strip of integer width `W` (rows `1..W`, open transverse edges), the Hamiltonian
`\widetilde H=\operatorname{diag}(v)-hA` with `A` the adjacency of the strip, `h=J/\sigma`, energies, widths and gaps in
`\sigma`-units, `S=\sigma T`, `JT=hS` (REPORT21 section 2; REVIEW21 line 15: "energies and gaps are divided by sigma,
S=sigma T, and P_d=Q_{W,d}(infinity)"). Unless a node says otherwise the launch site is `o=(0,a)` with launch row `a`.
A letter not listed here keeps the report's meaning and is defined in the statement of the node that uses it.

## Decisions on the departures named in the task

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `P_d` (plateau of the half-strip) | `Q_{W,d}(\infty)` | `\sum_{x_1\ge d}\Pi_{xo}` on the strip | `P` is the escape probability `P_R` (and `P_{d-1}` is the square escape in the dictionary); REVIEW21 line 15 says `P_d=Q_{W,d}(\infty)` |
| `Q_{W,d}` (instantaneous), `\bar Q_{W,d}(T)`, `f_{W,d}(T)` | same | population in columns `\ge d`, its ordinary average, `\bar Q_{W,d}(T)/Q_{W,d}(\infty)` | dictionary `Q_d`, `f_d` with the width as index |
| `Q_{\rm lat,d}` ("lat") | `Q_{\mathrm{lat},d}` | the dictionary's `Q_d` on the lattice | only used in `q-lattice` |
| `r_W(h)` | `r_W(h)` | strip plateau rate `\lim-d^{-1}\log Q_{W,d}(\infty)`; new notion | name kept |
| `r_{W,\mp}` | `r_{W,-},r_{W,+}` | liminf, limsup of `-d^{-1}\log Q_{W,d}(\infty)` at the stated launch row | dictionary `r_\pm` with the width as index |
| `r^{\rm A}_W(h,\eta)`, `r^{\rm A}_{W,0}` | same | strip Abel rate at width `\eta`, and its limit `\eta\downarrow0` (new notions); `r^{\mathrm A}_{W,0}=\inf_{\eta>0}r^{\mathrm A}_W$ in `q-abel` | dictionary `r^{\mathrm A},r^{\mathrm A}_0` with the width as index |
| `S_W` (the strip) | `\mathcal S_W` | `\Z\times[1,W]` | `S` is the horizon `\sigma T` |
| launch row `a` | `a` | row of `o=(0,a)` | kept; the Abel exponent `a_\eta` always carries its subscript, and the constants `a_p,a_*,a_0,a` of REPORT21 sections 9, 11 and 13 are renamed below |
| `U` (confinement constant of (9), (10)) | `U` | constant in `Q_{W,d}(\infty)\le Ue^{-\beta d}` | kept (only `U_d` is reserved); defined in the statement of `q-confinement` |
| `K_0=6+12h+[\dots]^{4/3}` (section 9.6) | `K_0` | half-width of the energy band | kept as in the task; it is not the Bessel function `K_0` of the dictionary (`Z_h=K_0(h^2)` does not occur in this prefix); each node that uses it says so |
| `A=8h\sqrt U+2\cdot8^4D_*+2C` (7) | `\mathsf A` | error constant of (16) | `A` is the adjacency |
| `A` (Riccati state matrix of (4), (1)), `A_j,A_n` | `\mathcal A`, `\mathcal A_j`, `\mathcal A_n` | state of the half-strip recursion; one-column Riccati maps | `A` is the adjacency |
| `F` (Gramian state, section 4; `\mathcal F`) | `\mathcal F` | `F\succ0` of the recursion (4) | `F` is reserved |
| `F` (isotropic `(W-1)`-plane), `G` (second plane), `\mathscr F_W` | `\mathsf F`, `\mathsf G`, `\mathrm{Fl}_W` | passive planes and the flag space of sections 8 to 13 | `F`, `G` reserved |
| `G=\mathrm{Sp}(2W,\mathbb R)`, `K=G\cap O(2W)`, `D_g` | `\mathcal G_W`, `\mathcal K_W`, `D_{\mathrm g}=W(2W+1)` | symplectic group, its maximal compact subgroup, its dimension | `G` is the resolvent |
| `F_d=c_hB_h^{-2d}` (floor), `F_*`, `F_{\rm poly}`, `F_{\max}` | `\mathsf F_d`, `\mathsf F_\ast`, `\mathsf F_{\mathrm{poly}}`, `\mathsf F_{\max}` | floors and the bound `M(1+1/h)` | `F` reserved |
| `T_E(v)`, `T_n`, `T_*` | `\mathsf T_E(v)`, `\mathsf T_n`, `\mathsf T_\ast` | one-column symplectic transfer matrix `\begin{psmallmatrix}D_E(v)&-I\\I&0\end{psmallmatrix}` and products | `T` is the window |
| `D(v)`, `D_z(v)=(D(v)-zI)/h`, `D_E(v)` | same | `\operatorname{diag}(v)-hA_\perp`, its shifted and scaled forms | kept; `D(v)` and `D_E(v)` carry an argument |
| `D=5+(E_0+W)/h` of (7) | `D_\circ` | norm bound of one column | `D` is the joining constant of `a-slab` |
| `H_t`, `H` (fields on the state space, test functions of (20), (29)) | `\mathsf H_t`, `\mathsf H` | positive fields | `H` is the Hamiltonian |
| `H=d^{s_1}` etc. (bare confinement height of sections 10 to 13) | `\mathcal H` | height used in (32) to (35) | `H` reserved |
| `H_0,H_+,H_-,H_*,H_u,H_b` | same | scales with subscripts | kept; subscripted |
| `t` (tilt) | `\vartheta` | tilt of (20) with weight `-1+\vartheta` | `t` is time; as in `u-late` |
| `t>\lambda_W` (spectral parameter of section 3); `t\in(\Lambda,1)` (section 9.6, `k_t`) | `\mathsf t`; `\Lambda'`, `k'` | resolvent-series parameter; root parameter | `t` |
| `r,r',t,t'` of section 12 (scattering blocks), `t_m(\eta)`, `\mathcal T_m(\eta)` | `\mathsf r,\mathsf r',\mathsf t,\mathsf t'`, `\mathsf t_m(\eta)`, `\mathcal T_m(\eta)` | scattering blocks, forward transmission of an `m`-column segment, `\mathbb E\lVert\mathsf t_m\rVert_F^2` | `t`, `r` reserved |
| `b_n(E)=\mathbb E\lVert P_n(0)\rVert_F^2`, `b` (row bound, section 3), `b_1` | `\mathsf b_n(E)`, `\mathsf b_{\mathrm{row}}`, `\mathsf b_1` | `b_j` is the mark |
| `P_n(X)=hG^X_{n,1}` | `\mathsf P_n(X)` | slab transmission with load `X` | `P` |
| `b=m+2k` (block length), `L_b,l_b`, `b(t)`, `z_b=b(0)` | `\mathsf w=m+2k`, `L_{\mathsf w},l_{\mathsf w}`, `\mathsf Z(\vartheta)`, `\mathsf Z_0` | block length, its norm bound and the tilted weight | `b_*`, `b_j` |
| `b_m=\int\mathcal V_E^m1\,\dd\omega`, `b_0=\log2/(2N_0)`, `b_{\rm abs},b_{\rm cut}` | `\mathsf b_m,\mathsf b_0,\mathsf b_{\mathrm{abs}},\mathsf b_{\mathrm{cut}}` | local constants | `b_j` |
| `a_p,a_*,a_0` (sections 9, 13), `a=s/R_s` (section 11) | `\mathsf a_p,\mathsf a_\ast,\mathsf a_0`, `\mathsf p_{\mathrm S}` | local constants; probability of retaining the seam submeasure | `a` is the launch row |
| `s=c\,l_\nu` (section 11), `s(F,G)` | `\mathsf s_\nu`, `\varsigma(\mathsf F,\mathsf G)` | seam mass; transversality of two planes `m(G^{t}\mathbb JF)` | the report uses `s` for both; `s` is the fractional exponent of `s-energy` |
| `S`, `R` (seam and remainder measures of section 11) | `\mu_{\mathrm S}`, `\mu_{\mathrm R}` | `c\nu_0` and `\mu^{*k}-\mu_{\mathrm S}` | `S` horizon, `R` reserved |
| `S(x,y)=(y,x)` (swap) | `\mathsf S` | orthogonal antisymplectic swap | `S` horizon |
| `P_L,P_R` (left and right passive maps, section 8) | `\mathsf P_L,\mathsf P_R` | `P` |
| `A_L,A_R,g,B,\theta` (port data of section 8) | `\mathsf A_L,\mathsf A_R,g,\mathsf B,\theta` | two-port coordinates; `B` the area map | `A`; `g` also denotes a group element in sections 9 and 12, said where it occurs |
| `B_t(g)`, `B_0(g)` (section 12.2); `B_0=k\log(4+R_{\rm cap})` (section 11) | `\mathsf B_t(g)`, `\mathsf B_0(g)`; `B_0` | two different objects of the report | disambiguation |
| `A_1,A_2` (sections 10.3, 11.1), `A_d` (13.5) | `\mathsf A_1,\mathsf A_2,\mathsf A_d` | local constants | `A` |
| `\Delta=\Lambda^k` (section 11) | `\Delta_{\mathrm{blk}}` | per-block critical weight | `\Delta_j` is the gap |
| `\Delta_j` | `\Delta_j` | nearest-level gap in `\sigma`-units | kept (section 13) |
| `\mathbb P_{\rm mark}`, `P_{\rm box}` | `\Prob_{\mathrm{mark}}`, `P_{\mathrm{box}}` | annealed squared-mark law; boxed plateau | `P_{\mathrm{box}}` is a local name for `\E\sum_{x_1\ge d}\sum_jb_j^2` in the box |
| `u` (dimensionless time `\sigma t`) | `u` | time in `q-abel`, `q-confinement`, `q-crossing` | kept; in `q-rate` `u` is the number of blocks and `u_j` eigenvector entries; said there |
| `\mathcal E`, `\mathcal K_E` (section 4 operators), `\mathcal L_E`, `\mathcal V_E` | same | transfer operators | kept; calligraphic |
| `\pi_E` | `\pi_E` | stationary lead law | kept |
| `\lambda_W(E,\eta)`, `\lambda(E)`, `\Lambda` | same | top eigenvalues | `\lambda(\tau)` of the dictionary does not occur in this prefix |
| `\epsilon,\varepsilon` | same | `\varepsilon` the ladder detuning; `\epsilon` tolerances | kept |
| `C_{\mathrm{LD}},c_{\mathrm{LD}}` | same | constants of Proposition 3.3 of Macera and Sodin in the proof of `q-confinement` step 1 (never evaluated) | |
| `\gamma_j(E)` | `\gamma_j(E)` | Lyapunov exponents of `in-strip` | kept; the dictionary's `\gamma` (a Fermi energy) does not occur here |
| `m_0`, `N(L)`, `V_L` | same | box factor (`W` or `1`), site count, `[-L,L]\times[1,W]` | kept |
| `\mathcal D`, `\mathbb J=\begin{psmallmatrix}0&-I\\I&0\end{psmallmatrix}`, `\omega` (symplectic form; invariant flag probability) | `\mathbb J`; `\omega` for the invariant probability and `\Omega_{\mathrm{sp}}` for the form where both occur | kept |
| all other subscripted explicit constants (`k_h`-type: `c_h,B_h,D_*,C,C_0,C_1,\dots,C_4,C_J,C_W,D_{\mathrm g},D_p,D_p',D_{\mathrm{ext}},D_{\mathrm c},D_{\mathrm y},D_{\mathrm{bad}},D_W,R_s,B_s,L_s,k_s,l_\nu,v_\nu,a_*\dots`) | same | explicit constants | kept; each is defined in the statement or the first step that uses it |

## Displays

Node displays are numbered from 1 in each node (hand-numbered `\tag`); displays inside a proof continue the numbering of the
statement. Cross-references between q nodes use these numbers.

| report display or section | node id | node display number |
|---|---|---|
| (1), (2), (3), section 3 | q-abel | (1), (2), (3) |
| the quantity `p(E)` of section 3 step 4 | q-abel | (4) |
| (4), (5), (6), section 4 | q-stationary | (1), (2), (3) |
| (7) | q-confinement | (1) |
| (9), (10) | q-confinement | (2), (3) |
| (11) with the constants of section 5 step 6 | q-confinement | (4) |
| (12), (13) | q-confinement | (5), (6) |
| (14), (15) | q-confinement | (7), (8) |
| the Abel display of section 6 step 3 | q-confinement | (9) |
| (8) (inside the proof of section 5) | q-confinement | (10) |
| (16), section 7 | q-lattice | (1) |
| (17), section 7 | q-lattice | (2) |
| the `W=2` matrix `A'` of section 8 step 3 | q-ladder | (1) |
| (18), (19), (20) | q-rate | (1), (2), (3) |
| (21) | q-rate | (4) |
| (22) | q-rate | (5) |
| (30), (29), (31) | q-rate | (6), (7), (8) (moved here from section 10 steps 2 and 3, to avoid a cycle with `q-crossing`) |
| (40), (41), (39) | q-rate | (9), (10), (11) |
| (23), (24), (25), (26) | q-rate | (12), (13), (14), (15) (inside the proof) |
| (38), (36), (44) first half, and the `H_+` of (44) | q-crossing | (1), (2), (4), (3) |
| (37), (32), (33), (34), (35) | q-crossing | (5), (6), (7), (8), (9) (inside the proof) |
| (27), (28) of section 10 step 1 (intermediate floor and exponent `5/6`) | not stated | `q-crossing` replaces them by (1) and (2) (Reading (v) there) |
| (42) | q-gap | (2) |
| (44), second half | q-gap | (3) |
| the constants `v_\nu`, `a_0`, `j_H`, `B_\nu`, `H_-` of sections 13.1 and 13.5 | q-gap | (1) |
| the range bound of section 13 step 1 | q-gap | (4) (inside the proof) |
| (43) | q-reduction | (1) |
| sections 15, 16 | q-open | text |
| `t=\tan\theta`, `p_L=t` (tangent of the angle, local to REPORT21 \S8 step 1) | `\vartheta'` | the tangent coordinate of the angle in the two-port chart of `q-rate` | `t` is time and `\vartheta` is the tilt; the primed letter keeps the tangent apart from both |

Departures from NODEMAP, for the owner: the smoothing and tilting displays (29) to (31) are proved in `q-rate` (part (c)) and cited by
`q-crossing` (as `q-rate` (7), (8)); the overlap of NODEMAP rows `q-ladder` and `q-rate` on the displays (18) to (20) is resolved by proving them
in `q-rate` and restating them in `q-ladder` (d) by reference.

## For the dictionary

The width `W` of the strip; the launch row `a` and `b_{\mathrm{edge}}=\min(a-1,W-a)`; the strip `\mathcal S_W=\Z\times[1,W]`; the strip
plateau `Q_{W,d}(\infty)`, its ordinary window average `\bar Q_{W,d}(T)` and the fraction `f_{W,d}(T)`; the strip plateau rate `r_W(h)` and
`r_{W,\pm}`; the strip Abel rate `r^{\mathrm A}_W(h,\eta)` and its infimum `r^{\mathrm A}_{W,0}(h)`; the lattice versions `Q_{\mathrm{lat},d}`;
the top eigenvalue `\lambda(E)` of the angular transfer `\mathcal V_E` and `\Lambda=\max_{\abs E\le K_0}\lambda(E)`; the annealed squared-mark law
`\Prob_{\mathrm{mark}}` and the boxed plateau `P_{\mathrm{box}}`. Suggested warnings for the reserved-symbol list: `K_0` here is a band half-width,
not the Bessel function `K_0`; `W` is the strip width, not an amplitude height; `P` stays the escape probability.
