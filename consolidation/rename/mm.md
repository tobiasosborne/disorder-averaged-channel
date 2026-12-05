# Rename table for prefix mm (REPORT46, referee REVIEW46)

All nodes of this prefix concern the pair walk of the disorder-averaged channel on a connected finite graph or on `\Z^2`,
with `H=-JA+\sigma\operatorname{diag}(v)`, `v_x` independent standard Gaussians, `J,\sigma>0`, physical units unless a node says
otherwise (dimensionless windows `a_i=\sigma T_i` in `mm-spectrum`; `J=1` units in `mm-cutoffs`). `\Delta` is the degree bound
(`\Delta=4` on `\Z^2`); `e` is Euler's number in the form `\ee`, `e_p` is a basis vector. Letters not listed are the report's and
local to the node that uses them. The report's section 2 table is decided below: `d_{\rm f}` keeps its subscript form but with a
sans-serif letter because `d=R+1` is reserved; the clock rate `\eta` is physical (`b=\eta/2`), while the width called `\eta` in
`q-abel` is `b/\sigma`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `F_0(D)=e^{-\sigma^2\lVert D\rVert_2^2/2}` | `\mathfrak w(D)` | Gaussian factor of a dwell difference | `F` is reserved (the report's own symbol `F` is also a gap function, a Gram matrix, a test field) |
| `d_{\rm f}`, `d'_{\rm f}` | `\mathsf d_{\rm f}`, `\mathsf d'_{\rm f}` | future dwell difference | `d` is reserved (`d=R+1`); the report itself notes the clash |
| `d_m=\binom{m+n-1}{n}` | `\varpi_m` | number of monomials of degree `<m` in `n` variables | `d` is reserved |
| `s_k` (singular values) | `\varsigma_k` | singular values in decreasing order | `s` is the cut time in the same report |
| `F_R` (right test Gram matrix in (18)) | `\mathsf N_R` | `\mathsf N_R=\mathsf r_R G_R^*\mathcal O_RG_R\mathsf r_R^*` | `F` is reserved |
| `A_g(K)=(I-J^2g_LK)^{-1}` | `\mathsf W_g(K)` | Schur inverse of the matching cut | `A` is the adjacency matrix |
| `A_\gamma`, `A_\nu` (coefficients of the resolvent series, (22)) | `\mathsf B_\gamma`, `\mathsf B_\nu` | coefficient of `\zeta^\gamma` | `A` is the adjacency matrix |
| `Q_i` (site projections, (22)) | `\Theta_i` | projection onto the site of control `i` | `Q` is the half-plane population `Q_d` |
| `P_L`, `P_R^\partial` (boundary restrictions) | `\mathsf r_L`, `\mathsf r_R` | coordinate restrictions to the two boundary sets | `P` is reserved (`P_R`, `\Sp`); the report itself notes that `P_R^\partial` is a coordinate restriction |
| `H_0`, `H_{\rm core}`, `H_{\rm c}` (core Hamiltonian), `H_{\rm row}` | `\mathcal H_0`, `\mathcal H_{\rm c}`, `\mathcal H_{\rm row}` | known real symmetric core and row Hamiltonians | `H` is the Hamiltonian of the lattice |
| `K_0` (endpoints of the edges across `C_0`) | `\mathfrak K_0` | set of sites | `K` is the boundary resolvent and the energy cutoff of the same report |
| `K` (energy cutoff, section 6 step 7) | `\mathsf K_{\rm E}` | cutoff of the energy integral | `K` is the boundary resolvent |
| `A_R(\eta)` (Abel average of the escape) | `P^{\rm A}_R(\eta)` | `2\eta\int_0^\infty e^{-2\eta u}P_R(u/\sigma)\,du` in the node units; the report's `A_R(\eta)` | `A` is the adjacency; same pattern as `Q^{\rm A}_d` |
| `\rho(v)` (generic density in the tilt identity) | `\varphi(v)` | generic density | `\rho` is the Gaussian density of the dictionary |
| `\mathcal K_a` | `\mathcal K_a` | zero-sum window of dwell vectors | kept (calligraphic; `\mathsf K` is a cutoff elsewhere) |
| `\mathfrak C_N(m)` | `\mathfrak C_N(m)` | signed address count | kept |
| `\mathcal P_{0,x}` | `\mathcal P_{0,x}` | orthogonal projection onto constants in `v_x` | kept (calligraphic, not `\Sp`) |
| `\mathcal U_z`, `\mathcal O`, `\mathcal L`, `\mathcal J_\alpha` | same | as in the report | kept |
| `S_z`, `\nu_z`, `\alpha_z`, `c_\gamma`, `\gamma=12/13` (strong-disorder constants in (15)) | same | as in `z-threshold` (`S`, `\nu`, `\alpha`, `c`, `s`) | the report's own names; `\gamma` stands for the exponent `s` of `z-threshold`; `S_z` is not the self-energy `S` of `mm-spatial` (different node) |
| `\Lambda` (depth cutoff) | `\Lambda` | depth cutoff of `mm-forgetting` | kept; it is not the constant `\Lambda=.333664` of `z-threshold`, which does not appear |
| `\varepsilon`, `\epsilon`, `\theta` | same | small parameters | kept |
| `\mathsf M(B)` (marked measure (21)) | `\mathsf M(B)` | positive matrix-valued measure | kept; `\Mend` is not used |
| `e_p`, `e_i`, `e_o` | same | basis vectors | kept; Euler's number is `\ee` |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3 steps 1 to 3, (1), (2); step 5 (clock) | mm-register | (1), (2); parts (a) to (e); steps ⟨1⟩1 to ⟨1⟩6 |
| section 3 step 6; REVIEW46 section 1 step 4 (null relation) | mm-register | (3), (4); part (f); steps ⟨1⟩7, ⟨1⟩8; remark Scope |
| section 3 step 4, (3); step 5 (killing, terminal rate) | mm-update | (1); parts (a) to (e); steps ⟨1⟩1 to ⟨1⟩6 |
| section 4 steps 1, 2, (4), (5) | mm-spectrum | (1), (2); steps ⟨1⟩1 to ⟨1⟩4 |
| section 4 step 3 (prolate comparison) | mm-spectrum | remark Scope (prolate); no step |
| section 4 step 4, (6), (7), (7a), volume | mm-spectrum | (3), (4); steps ⟨1⟩5 to ⟨1⟩9 |
| section 4 step 5, (8) | mm-spectrum | (5); step ⟨1⟩10 |
| section 4 step 6, (9); REVIEW46 section 2 item 3 | mm-spectrum | (6), (7), table (g); steps ⟨1⟩11, ⟨1⟩12 |
| section 4 step 7, (10) | mm-reached | (1); steps ⟨1⟩1 to ⟨1⟩5 |
| section 4 step 8 (four bases) | mm-reached | parts (c) to (f), (2); steps ⟨1⟩6 to ⟨1⟩9 |
| section 8 check 4 | mm-reached | remarks Check and Numerics |
| section 5 step 1, (13) | mm-forgetting | (1); parts (a), (b); steps ⟨1⟩1, ⟨1⟩2 |
| section 5 step 2, (14), (15) | mm-forgetting | (2), (3); part (c); steps ⟨1⟩3 to ⟨1⟩7 |
| section 5 step 5, (17b) and the example | mm-forgetting | (4); parts (d), (e); steps ⟨1⟩8, ⟨1⟩9 |
| section 5 step 4, (17a) | mm-cutoffs | (1); steps ⟨1⟩1, ⟨1⟩2 |
| section 5 step 3, (16a), (16b) | mm-cutoffs | (3), (2); steps ⟨1⟩3, ⟨1⟩4 |
| section 7 step 3 and table; section 8 check 5; REVIEW46 section 6 step 2 | mm-cutoffs | part (d), table; steps ⟨1⟩5, ⟨1⟩6; remark Check |
| section 6 steps 1, 2, (18) | mm-spatial | (1); parts (a), (b)(i), (b)(ii); steps ⟨1⟩1 to ⟨1⟩3 |
| section 6 step 3, (19), (20) | mm-spatial | (2), (3); part (b)(iii); steps ⟨1⟩4, ⟨1⟩5 |
| section 6 step 4, (21) | mm-spatial | (4); part (c); steps ⟨1⟩6 to ⟨1⟩8 |
| section 6 step 5, (22) | mm-spatial | (5); part (d); steps ⟨1⟩9, ⟨1⟩10 |
| section 6 step 6, (23) | mm-spatial | (6); part (e); step ⟨1⟩11 |
| section 6 step 7, (24) | mm-spatial | (7); part (f); step ⟨1⟩12 |
| sections 9, 10; REVIEW46 section 1 step 4, verdict row 7 | mm-open | statement (a) to (e) |
