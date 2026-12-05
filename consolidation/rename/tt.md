# Rename table for prefix tt (REPORT48, referee REVIEW48)

All nodes concern the Gaussian dilated wave of the particle on the square lattice, `H = -JA + \sigma diag(v)`, in `J`-units (`z = J|t|`, `w = \sigma/J`, as in the `fc` nodes). `z`, `w`, `L`, `r` and the report's `b_{i,j}`, `a_{i,j}`, `c_i`, `\delta_i`, `\theta`, `G`, `G_0`, `\Theta` are kept. Squares `B_L` are in the maximum norm (dictionary); diamonds `\Lambda_r` are the `\ell^1` balls (local to the nodes). The generator is written in the report's product gauge (`D`, `G = D^*[-i(wV-A)]D`, defined in `tt-certificate`).

## Symbols

| report symbol | node symbol | node | meaning | why |
|---|---|---|---|---|
| `Q` (escape projection) | `\mathcal Q` | `tt-certificate` | projection onto particle positions outside `B_R` | `Q_d`, `Q^A_d` are reserved |
| `\Pi_1` | `\Xi_1` | `tt-certificate`, `tt-numerics` | projection onto exactly one occupied site | `\Pi` is reserved (plateau kernel) |
| `p_i(\theta)`, `p` (stored polynomial and state) | `\mathsf p_i(\theta)`, `\mathsf p` | `tt-certificate`, `tt-numerics` | stored piecewise polynomial | `p_t` is reserved; as in `ft-certificate` |
| `E` (state error) | `\mathfrak E` | `tt-certificate` | state error | `E` is the expectation `\E` and an energy elsewhere; `tt-ranks` writes `E` for the numerical value `9/4096` (local) |
| `V` | `\mathsf V` | all | multiplication by the site variable at the head | `V_d` is reserved; as in `ft-certificate` |
| `d_{i,j}` | `\mathsf d_{i,j}` | `tt-certificate` | outside defect of a coefficient | `d` is reserved |
| `d_x`, `d_{\max}` | `\mathsf D_x`, `\mathsf D_{\max}` | `tt-certificate`, `tt-numerics` | number of Hermite levels at `x`, largest one | `d` is reserved |
| `d_p` | `\mathsf d_{\mathrm p}` | `tt-certificate` | physical dimension | `d` is reserved |
| `d` (degree threshold in section 3.4) | `\mathsf d` | `tt-ranks` | total oscillator degree threshold (331, 532, 937) | `d = R+1` is reserved |
| `h_{i,j}` (referee's full defect) | `h_{i,j}` | `tt-certificate` | full coefficient defect | `h = J/\sigma` is reserved; kept with two subscripts and defined in the statement (a reserved letter used for a local object; see "Reserved letters" below) |
| `F` (sum of omitted occupations) | `\mathsf O` | `tt-certificate` | `\sum_{x\ omitted} n_x` | `F` is reserved |
| `M` (MPO width), `M` (number of weights) | `\mathsf M` | `tt-certificate`, `tt-vacuum` | MPO width; number of small weights | `M` is reserved |
| `C` (coupling floor) | `\mathsf C` | `tt-certificate` | integer scale of the floor | `C_d` is reserved; as in `ft-certificate` |
| `w = p/q` rational | `w = \alpha/\beta` | `tt-certificate` | rational benchmark ratio | `p` is the stored polynomial; `q = \lVert\mathcal Q\mathsf p\rVert` |
| `A_r(z)` (referee) | `\mathsf A_r(z)` | `tt-diamond`, `tt-ranks` | squared-distance bound (1) | `A` is the adjacency |
| `B` (incidence map `S_r \to S_{r+1}`) | `\mathsf I_r` | `tt-diamond` | unsigned incidence | `B_R` is the square |
| `f_k(u)` (tail norms) | `f_k(u)`, `f_j(z)` | `tt-patch`, `tt-diamond`, `tt-ranks` | norm of the vector on the region beyond `k` (or on degrees `\ge j`) | `f_d` is reserved only with the dictionary's subscript `d`; kept as a local function |
| `\tau_k(X)` | `\mathfrak t_k(X)` | `tt-vacuum`, `tt-numerics` | norm of the Schmidt tail beyond `k` terms | `\tau` is reserved |
| `v_0`, `v_y` (referee) | `\mathsf u_0`, `\mathsf u_y` | `tt-vacuum` | empty exterior vacuum, one quantum at `y` | `v_x` is reserved |
| `\rho_{ext}` | `\varrho_{\mathrm{ext}}` | `tt-vacuum` | reduced state of the exterior | `\rho` is reserved |
| `H_2(a)`, `H(p)` (entropies) | `\mathsf H_2(a)`, `\mathsf H(p)` | `tt-vacuum` | binary and Shannon entropy | `H` is the Hamiltonian |
| `M` (entropy example) | `\mathsf M` | `tt-vacuum` | number of small weights | `M` is reserved |
| `D_4` | `D_4` | `tt-vacuum` | `4 + 4w` | local |
| `\beta_r(z)` | `\beta_r(z)` | `tt-diamond` | `\min(1, \mathsf A_r)` | kept |
| `\mathbf 1_{\{\cdot\}}` | `\one_{\{\cdot\}}` | all | indicator | macro |

## Reserved letters that could not be avoided

* `h_{i,j}` (two subscripts) in `tt-certificate`: the referee's letter for the full coefficient defect; defined in the statement; it is not `h = J/\sigma`.
* `T` is a horizon in `tt-patch`, `tt-diamond`, `tt-ranks` (as in the `ft` and `fc` nodes), not the window of the dictionary; each node says so in its units line.
* `R` is the detector radius of the dictionary (`B_R`), as in the dictionary; `L` is the radius of the open box.
* `a`, `c_i` in `tt-certificate` (`a_{i,j}`, `c_i`) and `a` in the entropy example of `tt-vacuum` are local.
* `E` in `tt-ranks` (`E = 9/4096`) is a local number, not the expectation.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3.1 statement and (1) | `tt-certificate` | statement (a), (b) with (1), (2) |
| section 3.1 steps 1 to 6 | `tt-certificate` | proof steps <1>1 to <1>6; remarks |
| section 3.2 (2) | `tt-patch` | (1) |
| section 3.2 steps 1 and 2 | `tt-patch` | proof steps <1>1, <1>2 |
| section 3.3 (3) | `tt-diamond` | (1) (with `\mathsf A_r`) |
| section 3.3 steps 1, 2 | `tt-diamond` | proof steps <1>2 to <1>5 |
| section 3.3 steps 3, 4, 5 | `tt-vacuum` | (1), (2), proof steps <1>1 to <1>8 |
| section 3.4 steps 1, 2 | `tt-ranks` | statement (a) to (c), (1) |
| section 3.4 step 3 | `tt-ranks` | remark "Per-round budgets" |
| section 4 (all) | `tt-numerics` | items 1 to 7 |
| sections 5, 6 and summary item 6 | `tt-open` | statement (a) to (f) |
