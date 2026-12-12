# Rename table for prefix mf (REPORT57 sections 1 to 4, referee REVIEW57)

The nodes `mf-symmetry`, `mf-launch`, `mf-estimates`, `mf-confinement`, `mf-convergence`, `mf-windows` concern
`H_phi=-JA_phi+sigma diag(v)` on the plane or on an induced patch (the Landau gauge of the dictionary section "The lattice in a
magnetic field"), `v_x` independent standard Gaussians, `h=J/sigma`. Units: `mf-symmetry`, `mf-launch`: physical units;
`mf-estimates`, `mf-convergence`: `sigma`-units; `mf-confinement`: both (the time of `P_R(t)` is physical); `mf-windows`: both
(the bounds of `f-cut` are physical, those of `p-window` and `p-rate` are in `sigma`-units). The statements are those of REVIEW57
section 7, A1 to A6 (the final wording), with the repairs R2 (`mf-launch`) and R4 (`mf-convergence`) of its section 4. `mf-estimates`
and `mf-convergence` are stated for arbitrary unit link phases (reading, see the remark *Reading* of `mf-estimates`); in them the
letter `A_phi` stands for the hopping with such phases (the letters `A`, `H` stay reserved for the lattice without field).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\lambda` in `\sum_\lambda P_\lambda` (atoms; the referee's A1, A3 wording) | `E` in `\sum_E\Sp_{\{E\}}` | eigenvalue (atom) of the operator | the dictionary writes the atomic projection `\Sp_{\{E\}}`; `\lambda(\tau)` is reserved and `\lambda=\sigma/J` belongs to `me`, `mt` |
| `P_\lambda(x,o)` | `\langle x\vert\Sp_{\{E\}}o\rangle` | matrix element of the atomic projection | same |
| `\Psi(\mathcal P_o)=\mathbb E\sum_\lambda P_\lambda\mathcal P_oP_\lambda` | `\Psi(\mathcal P_o)=\E\sum_E\Sp_{\{E\}}\mathcal P_o\Sp_{\{E\}}` | plateau of `B(t)=\Phi_t(\mathcal P_o)` in the sense of the atomic formula | same; the node defines it by this formula only (remark *Reading* of `mf-symmetry`) |
| `\xi_x=a+h^2\lvert k\rvert^2/u` (section 3, step 1) | `\varpi_x` | real shifted pivot of the two-site Schur complement | `\xi` is reserved (pivot variable of the dictionary) |
| `\xi_i` in "a diagonal denominator `(v_i-\xi_i)^{-1}`" (section 2A, step 3) | `\varpi_i` | pivot of a peeled resolvent | same |
| `H=2-\min(2,\max(1,2a_*))` (section 3, step 2) | `\mathfrak H` | deficit of the sum of the two multipliers | `H` is the Hamiltonian |
| `e=g/\lvert g\rvert` (section 2B) | `\mathsf e` | phase of the coupling from `o` to `x` | `e` would be read as Euler's number (`\ee`) in the same displays |
| `P(t,z)=\prod_{j\ne l}(z-E_j(t)+E_l(t))` and the generic complex polynomial `P` of the lemma `\E\lvert P\rvert^{-1/2}\le20^m\lvert c\rvert^{-1/2}` (section 4A) | `\mathcal Y(t,z)`, `\mathcal Y` | polynomials of the proof | `P` is the reserved escape `P_R` |
| `S` (the enlarged rectangle, `m=\lvert S\rvert`, section 4A step 3) | `S` | enlarged rectangle | kept, local to `mf-convergence`; in `mf-symmetry` `S` is the sign matrix `\diag((-1)^{x_1+x_2})` (report's letter, local to that node); in `mf-confinement` the sum over finite sets of `s-remainder` is written over `S'\subseteq B_L` because `S` (4 3^{51}/(1-\nu)) is the walk sum of `h-spatial`; in `mf-estimates` `S` is a finite site set as in `s-series` |
| `S_*=4\cdot3^{54}/(1-\nu)` (section 3) | `S_*` | walk-sum constant of the 12/13 row | kept (star subscript) |
| `\alpha_*=c_sh^sL_h` (section 3) | `\alpha_*` | edge weight of the 12/13 row | kept as in `h-criterion`; the dictionary's `\alpha=\phi/2\pi` carries no star; the letter clash is noted here |
| `\Lambda` (the constant `.333664` etc.) vs `\Lambda` (the finite rectangle) | `\Lambda` for both, never in one node | in `mf-confinement` `\Lambda` is the certified constant; in `mf-convergence`, `mf-symmetry` it is the finite rectangle or patch (the report does not name the box) | the report uses `\Lambda` only for the constant; the box is the transcriber's name (reading) |
| `\mathcal J_0` (section 1B) | `\mathcal J_0` | Bessel function of order zero | kept; `J` is the reserved hopping |
| `\vartheta_1`, `\vartheta_2` | `\vartheta_1`, `\vartheta_2` | remainders of the launch current (repair R2) | the referee's names (statement A2); the report has none |
| `a=Jt` (section 1B) | `a` | dimensionless hopping time | local to `mf-launch`; in `mf-convergence`, `mf-windows` `a` is a launch site and in `mf-confinement` `a,b` are real shifts; the link phases `a_{ji}` are the dictionary's. Local in each node |
| `b=10^{12}` (section 4A step 2) | `b` in the proof of `mf-convergence`; `n^{-10^{12}}` in the statement | exponent of `\epsilon=n^{-b}` | local; not the mark `b_j=u_j(x)\overline{u_j(o)}` of `mf-estimates` |
| `b_i` (coupling columns), `b_j` (marks), `b` (real shift in section 3) | `b_i`, `b_j`, `b` | as in the report | local to the node that uses them |
| `D=N(N-1)` (degree, section 4A step 4), `D` (a set of sites, `f-cut`), `D_h`, `D_0` | as in the report | | local; `d` (not `D`) is reserved |
| `W=\min(1284,\text{transverse size})` (section 4A) | `W` | number of rows of the witness rectangle | local to `mf-convergence`; `W_S(\mathcal O)` of `s-series` is another object, `W_m` is the constant of `p-window` |
| `K` (cutoff, sections 2A, 4B) and `K=ha_{xj}+b_x^*Cb_j` (effective link, section 3 step 1) | `K` | cutoff, resp. effective link | local; the dictionary's `K_\phi=H_\phi/J` is used only in `me`, `mt` |
| `N` (number of sites) and `N_u` (norm of `u=(1,w)`) | `N`, `N_u` | | local; `N_u^2` is the `n^2` of `s-remainder` (c) |
| `\Omega(z)` (section 3, step 1) vs `\Omega_U(x)` (`s-series`) | `\Omega(z)`, `\Omega_U(x)` | scalar function, resp. site-set weight | local to `mf-confinement`, resp. `mf-estimates`; never in one node |
| `\Pi` in "`\operatorname{Pois}`", `\mathfrak d`, `\mathfrak p`, `\mathfrak D`, `e_b`, `f`, `g` (the lower bound function of step 3), `\Xi`, `W`, `U=.11`, `m=1/(1-s)` | as in the report | local objects of the certificate | local to `mf-confinement`; `g` here is not the gap `g` of `mf-convergence`, `U` is not `U_h` |
| `g` (coupling from `o`, section 2B) and `g=E'-E` (gap, section 4A) | `g` in both | different nodes | `mf-estimates` (k): coupling; `mf-convergence`, `mf-windows`: gap |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| REPORT57 sections 1 (conventions), 1A (statement, steps 1 and 2) | mf-symmetry | statement (a) to (d); steps 1 to 6 of the proof |
| REPORT57 section 1B statement | mf-launch | (1) |
| REPORT57 section 1B step 1 | mf-launch | step 1 of the proof |
| REPORT57 section 1B step 2, display `(Jh/\sqrt\pi)\int\dots` | mf-launch | (2), steps 2.1 to 2.5 |
| REPORT57 section 2A (statement and steps 1, 2, 3) | mf-estimates | (a) to (j) of the statement, (1) to (5); steps 1 to 3 of the proof |
| REPORT57 section 2B display (2.1) | mf-estimates | (6) |
| REPORT57 section 2B, the first-mark estimate | mf-estimates | (7) |
| REPORT57 section 2B step 1 | mf-estimates | step 4 of the proof |
| REPORT57 section 2B step 2 | not in a node of this prefix (it is the transfer of `s-distance` (a), (c) to (f), listed by REVIEW57 section 8 as a draft transfer) | `mc-transfers` |
| REPORT57 section 3A statement | mf-confinement | (1), (2) |
| REPORT57 section 3 display (3.1) | mf-confinement | (2) |
| REPORT57 section 3 steps 1 to 3 | mf-confinement | steps 1 to 3 of the proof |
| REPORT57 section 3 step 4 (table, sub-steps 1 to 3) | mf-confinement | step 4 of the proof, the table |
| REPORT57 section 3 steps 5 and 6, rows 11.135 and 11.110 | mf-confinement | steps 5, 6; (5) of the statement |
| REPORT57 section 3, remark *Obstruction* | mf-confinement | remark *Obstruction* |
| REPORT57 section 4A statement, bound of (b) | mf-convergence | (2), with (1) |
| REPORT57 section 4A display (4.1) | mf-convergence | (3) |
| REPORT57 section 4A steps 1 to 6 | mf-convergence | steps 1 to 6 of the proof |
| REPORT57 section 4B statement and steps 1 to 3 | mf-windows | (1) to (7); steps 1 to 3 of the proof |
| REPORT57 section 10 step 1 (reproduction) | mf-confinement | provenance and remark *Check* |
