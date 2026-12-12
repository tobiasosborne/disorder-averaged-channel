# Rename table for prefix el (REPORT56 sections 8 to 13 and summary item 4; REVIEW56, REVIEW56b)

All nodes of this prefix concern `H=-JA+\sigma\operatorname{diag}(v)`, `v_x` independent standard Gaussians, on `\mathbb Z^2` or its
finite boxes, with `w=\sigma/J` and the range `2\le w\le 3` of the report (`w=2309/1000` in el-test and el-conjecture). Letters not listed are the
report's and local to the node that uses them. The oc nodes (sections 1 to 7) are cited by id; their display numbers are quoted as the
report's (for example "(8) of oc-tiles") because the numbering of those nodes is in `rename/oc.md`, which the el writer did not read.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `A_*` | `\mathsf A_*` | prefactor `10^{10}r_*^{1/4}` of Theorem 17 | `A` is the adjacency matrix |
| `C_0` | `\mathsf C_0` | the constant `10^6`, strength `\lambda=\mathsf C_0/r` of the artificial ports | `C` is a cell or set in the dictionary |
| `R_{y|x}` | `\mathsf R_{y|x}` | ratio of Green function entries in Lemma 15 | `R` is reserved |
| `Q` (observation projection, REVIEW56 Statement 2) | `\mathsf Q` | `1_B` or `1-1_B`, `B` the set of observed sites | `Q_d` is reserved (half-plane population) |
| `R` (subrectangle in Corollary 19) | `\Lambda` | subrectangle of the finite-box test | `R` is reserved |
| `F_test` | `\mathsf F_{\rm test}` | the finite statement of Corollary 19 | sans-serif as in the source, to set it apart from reserved `F` |
| `\kappa` (a number `k_*\log2/\log A_*`) | `\kappa` | the rate of Theorem 17 | here a number, not the function `\kappa(\tau)` of the dictionary; the node says so |
| `\lambda` (strength of the artificial ports) | `\lambda` | `\mathsf C_0/r` | not the function `\lambda(\tau)`; the report leaves it undefined in Lemma 14 step 1 and the node reads it from section 8 (remark Reading in el-central) |
| `k_*=1/(32r_*)` | `k_*` | decay rate before the `\log2` reduction | local |
| `M_0`, `D_*` | `M_0`, `D_*` | constants of oc-screening and oc-planar | kept as in the report; `M` is reserved, so `M_0` is read only as the oc constant (flag for the owner) |
| `Q(j)` | `Q(j)` | an integer length in Lemma 16 and the recursion | not `Q_d`; the node says so |
| `m` | `m` | stage index in el-rectangle, el-central, el-test; number of observation sites in el-window | as in the report |
| `a_d`, `b(s)`, `W_m`, `D_{\rm win}`, `D_{\rm gap}`, `U`, `V'`, `D''` | same | local constants and quantities | local to the node |
| `\mu_{xy}` | `\mu_{xy}` | the complex spectral measure of `\langle x|\,\cdot\,|y\rangle` for `H`; its total variation `\|\mu_{xy}\|_{TV}` | the report does not define it; supplied from BRIEF56 (dictionary has `\omega_{xy}`); remark Reading |
| `\Pi(Q)` | `\Pi(\mathsf Q)` | the plateau for an observation projection | extends `\Pi_{x_0}` of the dictionary |
| `\phi` (flux) | `\phi` | flux per plaquette in el-field | as the dictionary's magnetic section (`A_\phi`, `H_\phi`) |

## Displays

| report display or place | node | node display |
|---|---|---|
| (25), Lemma 12 | el-rectangle | (1) |
| (27), Lemma 13 | el-rectangle | (2) |
| (26), intermediate | el-rectangle | (3) |
| (28), Lemma 14 | el-central | (1) |
| (29), Lemma 15 | el-central | (2) |
| (30) | el-central | (3) |
| (31) | el-central | (4) |
| (32), Lemma 16 | el-theorem | (1) |
| (33), Theorem 17 | el-theorem | (2) |
| (34), Corollary 18 | el-window | (1) |
| (35), Corollary 18 | el-window | (2) |
| section 11 "Additional check" (shell bound, pure point spectrum) | el-theorem | part (c), step 6 |
| REVIEW56b section 4, identity for the energy change and Haar mean | el-field | (1), (2) |
