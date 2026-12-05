# Rename table for prefix sr (REPORT28, referee REVIEW28)

REPORT28 works in `sigma`-units (`\widetilde H=\operatorname{diag}(v)-hA`, energies and heights divided by `sigma`; REVIEW28 line 3
states it). Its notation continues that of `r` (REPORT22: `\ell`, `\varsigma`, `b_\ast`, `m`, `\theta`, `c_-`, `C_+`), `q` (REPORT21: strips,
`r_W`, `r^{\mathrm A}_W`) and `a`, `b`, `h` (Abel rates, fractional moments, spatial confinement). The table of departures of REPORT28
section 2 (`Q_n,P_n,q_n`; `q_{A\to S}`; `p,z`; `F_n`; `b`, `W`) is decided below. Letters that are not reserved and are not listed keep
the report's meaning inside each node; each node defines them in its statement.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `u`, `v` (the two ports of section 3: adjacent sites across a cut) | `u_1`, `u_2` | the two port sites; left, right | `v_x` is the potential at `x` (reserved); the report writes both `v` (a site) and `v_c`, `v_{d'}` (potentials) in the same step |
| `t_u`, `t_v` (section 3) | `\varpi_1`, `\varpi_2` | `E+B_i^{T}w_i`, the Schur shift of port `i` (equal to `E+a_i` of `g-marked` (b), with `a_i=B_i^Tw_i`) | `t_i` is the pivot exponent (reserved) |
| `B_u`, `B_v`, `w_u`, `w_v` | `B_1`, `B_2`, `w_1`, `w_2` (`B_i=hA_{D,u_i}`, `w_i=G_DB_i`) | coupling vectors to the deleted graph `D` and the response of `D` | follow the port renaming |
| `c`, `d'` (section 3 step 4: the sites just above the two lower ports) | `c_1`, `c_2` | top neighbours of `u_1`, `u_2` in the two-row rectangle | follow the port renaming (no primes; `d'` clashes with `d`) |
| `v_c`, `v_{d'}` | `v_{c_1}`, `v_{c_2}` | the potentials at the top sites | follow the site renaming |
| `s_L`, `s_R`, `t_L`, `t_R` (section 3 step 4) | `s_L`, `s_R`, `t_L`, `t_R` | diagonal and vertical-bond corrections of the outside Schur complement | kept; local to `sr-coupling`. The letter `t` carries a subscript `L`, `R` and is not the pivot exponent `t_i` of the dictionary; `s` is a local correction (the fractional exponent `s` appears only in `sr-window`) |
| `H` (section 4: `H=4C_0(2j+3)^2e^{t(j+1)}`) | `\Upsilon` | bound of the weighted susceptibility | `H` is the Hamiltonian; as `r-upper` (`\Upsilon_\ast`) and `y-upper` |
| `t`, `t_0` (section 4: `t=-\log b_*+20\varsigma/\ell`, `t_0=-\log b_*+12\varsigma/\ell`) | `\vartheta`, `\vartheta_0` | the exponential rate of the exterior bound and the strip upper endpoint | `t` is time (reserved); `\theta` of `r-upper` is the lower-endpoint exponent `-\log b_*-20\varsigma/(m+2)` and is kept for it in `sr-strips` |
| `P_n` (section 2: total plateau in the open square of radius `n^2`, "no square escape is denoted `P_n` here") | `Q^{\square}_n` | plateau of the half-plane `x_1\ge n` in `\square_n=[-n^2,n^2]^2\cap\Z^2` (open boundary) | `P_R` is the escape probability (reserved); notation of `r-variational` (`Q^L_d(\infty)`, `L=d^2`) |
| `Q_n` (section 2: `Q_n(\infty)`) | `Q_n` | the lattice half-plane plateau `Q_n(\infty)` | kept (dictionary) |
| `q_n(E)`, `q_n^\infty(E)` | `q_n(E)`, `q^\infty_n(E)` | continuous annealed squared-mark density in `\square_n`, resp. on the lattice | kept; `q` is not reserved |
| `q_{A\to S}` (section 2) | `q^\Lambda_{a\to S}`, `q_{o\to S}` | density of `\E\sum_j\|1_A\psi_j\|^2\|1_S\psi_j\|^2\delta_{E_j}` on a graph `\Lambda`, singleton `A` written as a site | the superscript names the graph |
| `q^L_{u\to a}`, `q^R_{v\to S}` (display (1)) | `q^{R_L}_{u_1\to a}`, `q^{R_R}_{u_2\to S}` | detached densities of the left and right rectangles | follow the port renaming; the rectangles are `R_L`, `R_R` |
| `q^{\rm bond}_{a\to S}` | `q^{\Gamma^{\rm bond}}_{a\to S}` | density on the graph with the single cross-bond | |
| `m_n=\int_Iq_n(E)dE` (section 4 step 3) | `m_n` | exterior-excluded mass of `q_n` | kept |
| `N=(2n^2+1)^2` | `N` | number of sites of `\square_n` | kept |
| `p`, `z` (section 3) | `p`, `z` | unnormalised real solutions with port values `(1,0)`, `(0,1)` | kept (`p_t`, `\bar p_T` are the reserved populations) |
| `U`, `V`, `X`, `Y` (section 3 step 2) | `U`, `V`, `X`, `Y` | `\|p\|^2`, `\|z\|^2`, `|p_a|^2`, `\|1_Sz\|^2` | kept; local to `sr-bond` |
| `b` (section 2: copy count, 2 or 3) | `b` | the multiplicity of copies | kept; `\base=b_\ast` is the strong-disorder base and is always written with the star |
| exponent of `3` in `v=k2^a3^b` (section 5 step 1) | `c` | `v=k2^a3^c` | `b` is the multiplicity; `c` is local to `sr-criterion` |
| `H_1`, `j_1`, `\epsilon`, `i`, `\alpha=\log_23` (section 5 step 2) | same | the pigeonhole and circular-gap argument | kept; `H_1` is local (the Hamiltonian is `\widetilde H`) |
| `D=C+\log2048` (section 5 step 1) | `D` | constant of the doubling inequality | kept; local to `sr-criterion`. The deleted graph `D` of section 3 is a different local `D` in `sr-bond`, `sr-resampling`, `sr-coupling` (the two do not meet) |
| `L_n=-\log Q_n` | `L_n` | | kept |
| `R_b(n)` (section 5 step 6) | `R_b(f)` (for `f=q` or `q^\infty`) | ratio in (8) | the referee's notation (REVIEW28 section 3) |
| `v_n=1+2M(2n^2+1)` | `v_n` | bound of `\max f_n/Q_n` | kept; a subscript, not a potential |
| `n_0`, `n_1`, `d_1`, `e_L`, `z_h`, `C_h`, `a_h`, `D_h` (section 4) | same | thresholds and constants of the lattice identification | kept; `d_1` is the threshold of `r-variational` (c) (the report writes it `d_1`) |
| `F_n(E)` (section 6) | `F_n(E)` | supremum over finite deterministic induced graphs of the quarter moment | kept; `F` is reserved (bridge-range law) but the report declares it a local functional "not a plateau or an infinite-volume resolvent"; the node says so in its statement and in a Reading remark. Used only inside `sr-quarter` |
| `A_v=\log F_{v-2}` (section 6 step 4) | `\mathcal A_v` | log of the quarter moment at shifted distance | `A` is the adjacency matrix |
| `c_k(E)`, `D_0`, `K_1`, `C_1`, `z_0`, `z_1`, `a_0`, `b_0`, `A_0`, `B_0`, `p_*`, `K` | same | band constants of `sr-quarter` | kept; local to `sr-quarter`; `a_0`, `b_0` are unrelated to the Abel rate and to `r-variational` |
| `K` (a band half-width, section 6; also the number of bins, section 4 step 4) | `K` (band), `K=4n^2` (bins) | | kept; they do not meet (different nodes) |
| `a_n(E)`, `m(J',n)`, `l_{\mathcal N}(E)` (section 6) | same | local minimisation functions of the marked envelopes | kept; local to `sr-quarter` |
| `W` (section 7: strip width) and `W_b` | `W` and `W_b=\ell^{3/2}` | width of the strip; the amplitude-walk bound of `r-floor` (`W=p\ell` there) | as REVIEW28 section 5 line 169; `W` is the width everywhere in `sr-strips` and `sr-width` |
| `p=\sqrt\ell`, `R_0`, `\alpha_0`, `\varphi_\ast`, `\zeta`, `\Delta`, `g_\ast`, `l_0`, `l_1`, `b_1`, `\beta_\ast`, `\chi_k`, `c_-` (section 7) | same | constants of `r-floor` | kept (rename table `r.md`); `\mathcal B_-` names the base `l_0^{4R_0}l_1^4b_1(1-\varphi_\ast)^3e^{-2(\varphi_\ast+\pi\sqrt{g_\ast})}` of `r-floor` (2) (unnamed in the report; named by the transcriber) |
| `C_s`, `\beta`, `c_h`, `B_h` (section 7 step 4: "from REPORT21 (10)-(12), `C_s` its `C` at `m_0=1`") | `C_s` (the constant `C` of `q-confinement` with `m_0=1`), `\beta`, `c_h`, `B_h` | constants of the certified strip confinement | as the report; `C` of `q-confinement` is renamed `C_s` in `sr-width` to avoid the constants `C` of the hypotheses |
| `L(n)` (section 7 step 4) | `L(n)` | the half-width required for the strip-lattice comparison | kept; `L_n` and `L(n)` are different objects (in different nodes) |
| `s_i`, `N_j`, `p_n`, `p_{W,n}` (section 7 step 5) | same | the abstract slope sequence and the strip surrogate | kept |
| `a`, `\Delta` (section 7 step 5: slopes) | `a`, `\Delta` | the two slopes `a`, `a+\Delta`, `a>0`, `\Delta>0` | kept; local to `sr-width`; the launch row is `a_W` there |
| `r_{\rm A}`, `r^{\rm A}_0`, `\gamma_\eta`, `Q^{\rm A}_n(\eta)` (written `A_n(\eta)` in section 6 step 8) | `r^{\mathrm A}`, `r^{\mathrm A}_0`, `Q^{\mathrm A}_n(\eta)` | Abel rate and mass | dictionary (`A` is the adjacency matrix) |
| `\mathbb E`, `\mathbf 1`, `\sinc` | `\E`, `\one`, `\sinc` | | macros |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3, (1), steps 1 and 2 (summary item 1, first three sentences) | `sr-bond` | (1) [=(1)], (2) [=(2), step 1], (3) [=(3), step 3] |
| section 3, (4), step 3 (summary item 1, last two sentences) | `sr-resampling` | (1) [=(4)] |
| section 3, step 4, "REFUTED" paragraph (summary item 2) | `sr-coupling` | (1) [the bound `\pi M^2|g|`, from `g-marked` (b)] |
| section 4, (5), (6), (7), (7a), (7b), steps 1 to 7 (summary item 3) | `sr-window` | (1) [=(6), `n_0`], (2) [=(5)], (3) [=(7)], (4) [=(7a)], (5) [=(7b)], (6) [the bin probability] |
| section 5, (8), steps 1 to 5; step 6 first paragraph (the transfer) (summary item 4, first four sentences) | `sr-criterion` | (1) [=(8)], (2) [the bound for `r_+`] |
| section 5, steps 6 (second paragraph) and 7 (summary item 4, last sentence) | `sr-pointwise` | (1) [the pointwise hypothesis], (2) [the infimum formula] |
| section 6, (9), (10), (11), (12), (13), (14), steps 1 to 8 (summary item 5) | `sr-quarter` | (1) [=(9)], (2) [=(10)], (3) [=(12)], (4) [=(13)], (5) [=(14)], (6) [=(11)], (7) [the inequality of step 4] |
| section 7 first part, (15), steps 1 to 3 (summary item 6, first sentence) | `sr-strips` | (1) [=(15)] |
| section 7 second part, (16), steps 4 and 5 (summary item 6, from "REFUTED") | `sr-width` | (16) [=(16)] |
| section 5 step 5 (a way to attack (8)) | remark `Not refereed as a result` of `sr-criterion` | none |
| section 6 step 8 (the Abel comparison) | remark `Scope` of `sr-quarter` and item (3) of `sr-open` | none |
| section 8 (checks) | remarks `Check.` of `sr-coupling` (item 2); item 1 in the `Check` field of `sr-bond` and `sr-resampling` | |
| section 9 | remark of `sr-open` ("What failed ...") | none |
| section 10, items 1 to 3 | `sr-open` | (1) to (4) |
