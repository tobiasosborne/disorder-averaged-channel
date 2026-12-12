# Rename table for prefix oc (REPORT56 sections 1 to 7, referee reports REVIEW56 and REVIEW56b)

All nodes of this prefix concern the planar lattice without magnetic field: `A` is the real symmetric adjacency, `v_j` independent
standard Gaussians, `w=\sigma/J\in[2,3]`, energies `E` in units of `J` (`q_j=wv_j-E`, the matrix to invert is `\operatorname{diag}q-A`),
`\abs E\le4096` from section 3 of the report on. The report's Notation table (lines 25 to 34) has no departure from the dictionary
that is not decided below. Letters not listed are the report's and local to the node that uses them. The prefix `el` (sections 8 to
13 of the same report) is written by another agent; the letters shared with it are marked "shared with el" and kept.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `i` (imaginary unit, in `-iYY^t`, `2iY^tGY`, `(u+i)/(u-i)`, `(b-1)/(2i)`, `e^{i\alpha}`, `-i\epsilon`, `D-iP`, ...) | `\ii` | imaginary unit | `i` is also a site index (`f_i`, `\abs{i-j}`); `\ii` is the macro of `macros.tex` |
| `e^{\cdots}` (Euler number) | `\ee^{\cdots}` | exponential | macro; `e_*`, `e_j`, `e(\theta)`, `e_0`, `e_r` are energies/scalars and stay `e` |
| `\mathbb E,\mathbb R,\mathbb Z` | `\E,\R,\Z` | expectation, reals, integers | macros |
| `{\cal X}`, `{\bf1}`, `{\rm id}` | `\mathcal X`, `\one`, `\mathrm{id}` | typography only | obsolete font commands |
| `\operatorname{tr}` | `\operatorname{tr}` (the macro `\tr`) | trace | kept; the dictionary's `\tps` is the trace per site and is not used here |
| `d_0(\alpha)` (Lemma 1, step 4) | `\mathsf d_0(\alpha)` | deleted fraction `1-\chi(a_0\cot(\alpha/2))` of the cutoff | `d` is reserved (`d=R+1`) |
| `d'` (Lemma 6, steps 2, 3) | `\mathsf d'` | support count in radius `r-l_0` | `d` is reserved |
| `d_*` (Lemma 7, step 1) | `\mathsf d_*` | cost distance from the sources | `d` is reserved |
| `d_n^\circ` | `d_n^\circ` (kept; shared with el) | density of squared jumps, display (11) | the circle marks it as a different object from the distance `d`; declared local in the statement (remark Notation of `oc-jumps`); **listed in the final message** |
| `b_*=\eta^{1/8}` (Lemma 3, step 4) | `\varsigma=\eta^{1/8}` | threshold of the set `\{\lVert u\rVert\le\varsigma\}` | `b_*` is the reserved base `\base=4Mh\ell` |
| `b_n=L_n^{-10}` | `b_n` | the number of Lemma 5; shared with el | subscript `n`, not `b_*`; kept |
| `J_0`, `J_g`, `J_c`, `J_c'` | `\mathsf J_0`, `\mathsf J_g`, `\mathsf J_c`, `\mathsf J_c'` | the set `I\cup O`; inclusion of core coordinates; the internal jump sum of (20); the root ports outside `I_c` | `J` is reserved (hopping) |
| `H_c^0`, `H_{c,D}^0`, `H_c(z)` (Proposition 10) | `\mathfrak H_c^0`, `\mathfrak H_{c,D}^0`, `\mathfrak H_c(z)` | real first variations | `H` is reserved (Hamiltonian) |
| `h_c(z)` (Proposition 10, step 7) | `\mathfrak h_c(z)` | analytic function `\sum_\nu\operatorname{tr}\mathsf F_{I,\nu}[\cdots]` | `h` is reserved (`h=J/\sigma`) |
| `H_*=M_0^2r` | `\mathsf H_*` | side of the large squares | `H` is reserved |
| `t'` (Proposition 10, step 2) | `\mathsf t'` | number in `(0,1)`, finally `a_*^2` | `t` is reserved (time) |
| `\mathsf F_\nu`, `\mathsf F_{I,\nu}`, `\mathsf F(a)` | same | affine data on ports | the report's own sans-serif; `F` is reserved (bridge-range law), so declared local in the remark Notation of `oc-planar` |
| `M_0=2^{D_*^{20}}` | `M_0` (kept; shared with el) | a number | subscripted, not the reserved `M`; declared local |
| `M_b` | `M_b` | adjacency across the cut | subscripted, not `M`; the endpoint matrix of the dictionary is `\Mend(r)` and is not used |
| `B_*=10^{10^{10}}` | `B_*` | a constant (Lemma 4) | `B_R` is the square, `\base` is the base; `B_*` is local |
| `B` (exterior sites of a tile), `B_c` (block of `S`), `B'=\mathscr B_n` | same | sets and blocks | local; `B_R` is the square of the dictionary, not used |
| `Q=2^{100L^3}` (section 5) | `Q` | a length | the report notes it is distinct from `Q_d`; kept |
| `P` (orthogonal projection onto the row space of `M_b`) | `P` | projection | `P_R` is the escape probability; `P` without index is local |
| `S` (scattering matrix), `S_n^\circ`, `S'` | same | scattering matrix; a scale (9); in section 6 `S'=S_n^\circ` (a length), in section 7 `S'` the intermediate scattering matrix | the report uses `S'` in both ways; the two nodes say which (remark Notation of `oc-jumps` and `oc-planar`) |
| `D`, `D'`, `D''`, `D_f`, `D_0`, `D_1`, `D_2`, `D_*` | same | blocks and constants | local |
| `T_c` | `T_c` | off-diagonal block of `S` | `T` is reserved only without subscript |
| `K=\lVert T_c\rVert_2^2` | `K` | local number (Proposition 10) | kept |
| `\mathcal L`, `G`, `Y`, `\Xi`, `q`, `q^\#` | same | matrix with absorption, its inverse, port columns, observation matrix, diagonals | local, from section 1 |
| `\mathcal E_S(f)`, `m_a(f)` | same | scattering energy of `f`, outgoing second moment | local; `\mathcal E` is not an expectation |
| `A_0` | `A_0` | undamped nonroot matrix (section 3) | the report's convention; `A` is reserved only without subscript |
| `\mathscr B_n`, `\mathscr E(\theta)` | same | scalar auxiliary length; interpolated energy | local |
| `\lambda` (artificial strength), `\mu` (cutoff-Cauchy mean), `\kappa` | `\lambda`, `\mu` | the report says its rate and port strengths without argument differ from the dictionary functions of `\tau` | `\kappa` does not occur in sections 1 to 7; `\lambda` is a port strength |
| `\tau`, `\xi` | not used | | |
| `L`, `L_j=2^jL_0`, `p(L)=2^{-L^3}` | same (shared with el) | barrier height, its levels, tile probability | `p(L)` is a function of the height and not `p_t`; `L` is not `\log\ell` of the `m` nodes |
| `w`, `E`, `q_j` | same (shared with el) | `w=\sigma/J`, energy in units of `J`, `q_j=wv_j-E` | not reserved; `E` plain italic is energy, `\E` is expectation |
| `\theta`, `\theta_1,\theta_2`, `s` | same | uniform variables of section 2; retention probability of Lemma 5 | local |
| `§N` | `section N of REPORT56` (with `\nref` of the node that holds it, when that node is a dependency) | cross-references | text |
| `\Vert` | `\lVert\rVert` written `\|` | norm | typography |

## Displays

The node display numbers are **the report's own numbers** (not restarted at (1) in each node), so that the cross-references of the
report, of the referee reports and of the `el` nodes ("(8)", "(15)", "(24)") keep their meaning; this is a deliberate departure from
the "restart" rule of NODE_BRIEF and is reported in the final message. A display that the report does not number is not tagged.

| report display or section | node id | node display number |
|---|---|---|
| section 1, display (1) (Lemma 1) | oc-ports | (1) |
| section 1, display (2) (Lemma 1) | oc-ports | (2) |
| section 1, Lemma 1 | oc-ports | part (a), steps 1 to 4 |
| section 1, Lemma 2 | oc-ports | part (b), steps 1 to 2 |
| section 1, Averaging convention (formula `\partial_u\arg\det\mathcal L=\operatorname{tr}(D'(u)\operatorname{Im}G)`, unnumbered in the report) | oc-ports | part (c), unnumbered display |
| section 2, display (3) (Lemma 3) | oc-interface | (3) |
| section 2, display (4) (step 5) | oc-interface | (4) |
| section 2, Lemma 3 steps 1 to 6 | oc-interface | steps 1 to 6 |
| section 3, display (5) (Lemma 4) | oc-cells | (5) |
| section 3, display (6) (step 1) | oc-cells | (6) |
| section 3, display (7) (step 4) | oc-cells | (7) |
| section 3, Lemma 4 steps 1 to 6 | oc-cells | steps 1 to 6 |
| section 4, display (8) (Lemma 5) | oc-tiles | (8) |
| section 4, Lemma 5 steps 1 to 4 | oc-tiles | steps 1 to 4 |
| section 5, display (9) (scales) | oc-screening | (9) |
| section 5, display (10) (Lemma 6) | oc-screening | (10) |
| section 5, Lemma 6 steps 1 to 5 | oc-screening | part (a), steps 1 to 5 |
| section 5, Lemma 7 steps 1 to 3 | oc-screening | part (b), steps 1 to 3 |
| section 6, display (11) (definition of `d_n^\circ`) | oc-jumps | (11) |
| section 6, displays (12), (13), (14) (Lemma 8) | oc-jumps | (12), (13), (14) |
| section 6, display (15) (Corollary 9) | oc-jumps | (15) |
| section 6, Lemma 8 steps 1 to 4; Corollary 9 step 1 | oc-jumps | steps 1 to 4; step 1 |
| section 7, display (16) (Proposition 10) | oc-planar | (16) |
| section 7, displays (17) to (23) | oc-planar | (17) to (23) |
| section 7, Proposition 10 steps 1 to 8 (step 7 with sub-steps 1, 2) | oc-planar | part (a), steps 1 to 8 |
| section 7, display (24) (Corollary 11) | oc-planar | (24) |
| section 7, Corollary 11 step 1 | oc-planar | part (b), step 1 |
| displays (21) (cutoff comparison) and (22) | oc-planar | (21), (22) (they occur in step 6) |
| section 7, Corollary 11 | oc-planar | part (b) |
| REPORT56 sections 8 to 13 | el (not written here) | |
