# Rename table for prefix qm (REPORT39, referee REVIEW39)

REPORT39 continues REPORT29 (prefix `qa`) and REPORT26 (prefix `qc`) on the plane. The conventions of the `qa`
nodes (`consolidation/rename/qa.md`) are kept: rates in nats; `h=J/\sigma`; `s=\sigma\lvert t\rvert` (instant) or
`s=\sigma T` (ordinary window); `\mathsf R=\mathbb C^S` the qubit-pair reference, `\mathsf B=\ell^2(\mathbb Z^2)` the
receiver, `\mathsf B'` its copy; `S=\{(0,0),(1,0)\}`; Choi states reference first; `\mathcal N_s` the restriction of
`\Phi_t` or `\bar\Phi_T` to the bond; `\lvert\mathsf{as}\rangle`, `\mathscr W`, `\mathscr S` as in `qa`. The report's section
letters A to G are its sections of Part 3; its summary has seven items (the `from` column of NODEMAP counts them
differently: item 4 for C, items 5 to 8 for D to G, item 9 for the open questions; this record uses the report's own
numbering, items 1 to 7). The report's displays are renumbered in each node (table Displays).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `a_-`, `\mathscr W` | `\lvert\mathsf{as}\rangle`, `\mathscr W` | unit bond antisymmetric vector and its orthogonal complement in `\mathsf R\otimes\mathsf B` | as `qa` |
| `P_{\mathscr W}` | `\one_{\mathscr W}` | projection onto `\mathscr W` | `P` is reserved (`P_R`) |
| `P_m` | `P_{\Lambda_m}` | projection of `\ell^2(\mathbb Z^2)` onto `\ell^2(\Lambda_m)`, `\Lambda_m=([-m,1+m]\times[-m,m])\cap\mathbb Z^2` | as `qa-rectangle`; `P` reserved |
| `C_m` | `\Gamma^{\circ}_m` | unflagged principal Choi block `(I\otimes P_{\Lambda_m})\Gamma_s(I\otimes P_{\Lambda_m})`, trace `1-q_m` | `\mathsf C_m` is the set of averaged marginals in `qa`, `C_d` is reserved; `\Gamma_{s,m}` stays the flagged state of `qa` |
| `K_m` (unflagged rectangle), `K` (plane) | `\mathscr S^{\circ}_m`, `\mathscr S` | common kernel of the two antisymmetric bond projections on `\mathsf R\mathsf B`, `\mathsf R\mathsf B'`, with `\mathsf B=\ell^2(\Lambda_m)` (no flag) resp. `\ell^2(\mathbb Z^2)` | `\mathscr S_m` (with flag) and `\mathscr S` are the `qa` symbols; the circle marks the unflagged space |
| `K_{m,\rm flag}` (section C) | `\mathscr S_m` | the same kernel with the flag (receiver `\mathsf B_m`) | as `qa-rectangle` |
| `\mathcal C`, `\mathcal C_{\rm tp}` | `\mathscr F`, `\mathscr F_{\rm tp}` | free-reference face of plane two-extendible states supported in `\mathscr W`; its subset with reference marginal `I/2` | `\mathcal C` is the Choi operator of `d-structure` |
| `D=\operatorname{Tr}_{\mathsf B}\gamma-I/2` (A) | `\Xi` | reference error of `\gamma` | `D` is the dimension `2^k` in E and the Hermitian test in `qa` |
| `D_m` (dual variable, B) | `\mathsf D_m` | positive dual variable | the report's `D_0` of G is `\mathcal D_0` |
| `D_0` (G) | `\mathcal D_0` | exact Schur cost on the kept block | as `qa-criterion`, remark *Reading* |
| `w_m` | `\mathsf w_m` | defect `1-2q_m-b_m` | `w` is the exterior-response bound `w=4h\mathsf n_\partial B_\partial` of `qa-rectangle` and of E |
| `\mathsf F_x`, `\mathsf F_y` | `\mathsf{Fl}_x`, `\mathsf{Fl}_y` | receiver reflections `(x,y)\mapsto(1-x,y)`, `(x,y)\mapsto(x,-y)` | `F` is reserved |
| `H_x`, `H_y` | `\mathsf{Rf}_x`, `\mathsf{Rf}_y` | triple-space reflection unitaries | `H` is reserved (Hamiltonian) |
| `\mathsf Z`, `\mathsf Z_S` | `\mathsf{Ck}`, `\mathsf{Ck}_S` | checkerboard sign `(-1)^{x+y}` and its restriction to `S` | `\mathcal Z_m` is the compression of `qa`, `Z` the block sum below |
| `Z` (sum of four positive blocks) | `Z` | as the report | kept |
| `E=\mathsf B_{\rm kept}\ominus C`, `C=\ell^2(S)` (B.5) | `\mathscr X_m`, `\ell^2(S)` | exterior part of the kept receiver; the core is written `\ell^2(S)` | `E` is reserved; `C` clashes with `\Gamma^\circ_m`; `\mathscr X` is the exterior space of `qa` |
| `\mathsf d_{\nu\eta}` | `\mathsf d_{\nu\eta}` | block dimensions (referee's `d_{\nu\eta}`) | kept; `d` is reserved but only as a bare letter |
| `R_m(x)` | `\mathfrak R_m(x)` | tail `\sum_{n>m}x^n/n!` | `R` is reserved (`R=d-1`) |
| `d_{\rm pair}` | `\mathsf d_{\rm pr}` | `\tfrac12\sum_x(u_x-u_x')^2` | `d` is reserved |
| `u_x,u'_x` | `u_x,u'_x` | dwell fractions | kept |
| `b_\partial` (E) | `\mathsf n_\partial=6` | number of collar sites of the two-site core in its collar | as `qa-rectangle`; `b_*` is reserved |
| `V_\partial` (E) | `\mathsf V_\partial` | collar floor | as `qa-rectangle` |
| `f_D` | `\mathsf f_D` | entropy modulus `\mathsf f_D(b)=2b\log D+(1+b)\log(1+b)-b\log b` | `f_d` is reserved; `\mathsf f_n` of `j-definitions` |
| `g` (E.3: `\|a\|^2\|b\|^2-\lvert\langle a,b\rangle\rvert^2`) | `\mathsf g` | Gram deficit of a pair | `g_s`, `g_0` keep the report's meaning (dephasing coherence; gap bound) |
| `A_\alpha`, `A_C`, `A_{\rm ext}`, `A_E` | `\mathscr A_\alpha`, `\mathscr A_C`, `\mathscr A_{\rm ext}`, `\mathscr A_{\rm ext}` | Hilbert--Schmidt (resp. Gram) maps `e_i\otimes\lvert x\rangle\mapsto f_{xi}` | `A` is the adjacency; the report's `A_E` (referee) and `A_{\rm ext}` (report) are the same map |
| `\mathfrak e_\alpha`, `\mathfrak e_\beta` | same | complementary states of the full-field dilation | as `qa-rare` |
| `T` in `Ty=P_{K_0}(\phi\otimes y)` (referee D.1) | not used | the report's step uses the symmetrisation | `T` is the window |
| `\kappa`, `\lambda`, `a`, `b`, `c` (local uses) | same | local scalars of A.1, G.2, E.3, F.3 | kept; reserved only as `\kappa(\tau)`, `\lambda(\tau)` with argument, `a=hs` is the `qc-row` letter |
| `\mathcal I_h(s_0)`, `\mathfrak d_h(s)`, `\mathfrak d_{h,m}(s)` | same | exponentially weighted integral; plane distance; flagged distance | kept (the report writes `\mathfrak d(s)`, `\mathfrak d_m(s)`; the referee adds the subscript `h`) |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| A (summary item 1) | qm-tangent | (none) |
| B display (1), (2), (3), (4), (5) | qm-blocks | (1), (2), (3), (4), (5) |
| C display (6), (7), (8), (9) | qm-distance | (1), (2), (3), (4) ((8), the definition of `B_{\rm entry}`, is the unnumbered display after (3), which states the total error `2\mathfrak R(2+\mathfrak R)+(4n^2+4n)B_{\rm entry}`; the node's (3) is that total) |
| D (summary item 4) | qm-early | (1), (2) (the Bell bound and the final inequality; the report has none numbered) |
| E display (12), (13), (14) | qm-impurity | (1), (3), (4) ((2) is the plateau case of (13), written as a separate display in the node) |
| F display (15) | qm-ranges | (1) |
| G display (17) | qm-vacuum | (1) |
| sections 5 and 6, referee `Checks, novelty and disposition` | qm-open | (none) |

The report's displays (10), (11), (16) do not occur.
