# Rename table for prefix sp (REPORT45, referee REVIEW45)

REPORT45 is "Stationary profiles of the Gaussian pair integral and an Abel escape bound". Its nodes concern the square lattice
and its open finite patches, with `H=H_0+\sigma\,\mathrm{diag}(v)`, `H_0=-JA`, in **physical units** (energies in units of `J` where
a node says "J-units"). Every node states its units.

Conventions fixed once for all nodes of this prefix (as in REVIEW45, first paragraph, and as in the nodes `tn-*`):

- `\eta` is the **physical Abel clock rate**: `A_R(\eta)=\eta\int_0^\infty e^{-\eta t}P_R(t)\,dt`; the resolvent height is `\gamma=\eta/2`;
  `d=R+1`. The dictionary's `\eta` (in `Q^{\rm A}_d(\eta)`) is a width in `\sigma`-units, with clock rate `2\sigma\eta`; the
  dictionary width that corresponds to the rate `\eta` is `y=\eta/(2\sigma)`. Every node that has `\eta` says so, and writes `y`
  for the dictionary width.
- A superscript `v` marks the value in one realization; `A_R^{(0)}` is the clean value (`\sigma=0`); `m=\operatorname{rank}\mathcal P`
  is the number of retained sites (`m=441` for `R=10` on the lattice).
- The benchmark ratio is exactly `\sigma/J=2309/1000`.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\eta` | `\eta` (kept) | physical Abel clock rate; `y=\eta/(2\sigma)` is the dictionary width | the dictionary uses `\eta` for the width in `\sigma`-units; each node states the convention |
| `A_R(\eta)`, `A^v_{d-1}(\eta)` | kept | Abel average of the escape probability `P_R` | the letter `A` without subscript is the adjacency matrix (reserved); the escape average always carries the subscript `R` or `d-1`, as in NODEMAP and `tn-endpoints`. **For the dictionary** |
| `F(w)=(b-A)w-w^3` | `\mathfrak F(w)` | the cubic map of `sp-cubic` | `F` is reserved (dictionary) |
| `S` (action, `S_\ast`) | `\mathbb S`, `\mathbb S_\ast` | the action of the marked superfield integral | `S` is also the site-sign matrix `\mathrm{diag}(\pm1)` of `f-stationary` (d), which the node keeps |
| second ray `v` in `p=\sqrt t\,u`, `q=\sqrt t\,v`; `v=Su`; `(H_0+V)v=e_jv` | `u'` | second unit ray of the matched pair | `v_x` is the disorder (reserved); `f-stationary` calls it `w`, which here is the cubic field |
| `M_{jk}=u_j(o)u_k(o)\sum_{x\notin B_{10}}u_j(x)u_k(x)` | `\mathcal M_{jk}` | sample matrix of `sp-numerics` | `M=1/\sqrt{2\pi}` is reserved |
| `P=\mathbf 1_B` (retention projection) and `\langle u_j,Pu_k\rangle` | `\mathcal P` | orthogonal projection onto the `m` retained sites | `P_R` (escape) is reserved; `\mathcal P` is also the projection of `a-slab` |
| `R_0`, `R`, `R_v` (resolvent on Hilbert-Schmidt matrices) | `\mathsf R_0`, `\mathsf R`, `\mathsf R_v` | `\mathsf R_0=(\eta+i[H_0,\cdot])^{-1}`, `\mathsf R=(\mathsf R_0^{-1}-B_v)^{-1}`, `\mathsf R_v=(\eta+i[H,\cdot])^{-1}` | `R=d-1` is reserved; the report's remainder `\mathcal R` is kept |
| `H` (Hölder constant in (15)) | `C_{\rm H}` | `\lvert\psi(g)-c\rvert\le C_{\rm H}\lvert g\rvert^{1/2}` | `H` is the Hamiltonian |
| `\kappa=2(\sigma t)^2/N-16Jt` (shell bound) | `\varkappa` | as `\varkappa=2b/N-16a` of `f-expansion` | `\kappa(\tau)` is reserved |
| `\xi_{\rm A}=1/r^{\rm A}` | `\zeta_{\rm A}=1/r^{\rm A}(h,y)` | inverse Abel rate | `\xi` is reserved (`\xi=\tau/\sqrt d`) |
| number operator `N` (`\mathbf 1_{N\ge D}\le N/D`) | `\mathsf N` | `\mathsf N=a_c^\dagger a_c` or its squeezed form | `N` is the number of sites of the patch |
| `Q=\mathbb E q_d(v)` | `Q^{\rm A}_d(y)` | annealed half-plane Abel mass at width `y=\eta/(2\sigma)` | `Q` without index is not a symbol of the dictionary; `Q^{\rm A}_d` is |
| `\psi(g)`, `\mathcal E_R` in physical gap units | `\psi`, `\mathcal E_R` (kept) | `\psi(g)=\sigma^{-1}\psi_{h,R}(g/\sigma)` with `\psi_{h,R}` of `p-moments` | the nodes `p-moments`, `p-gap-measure` use `\sigma`-units; the node says "physical units" |
| `\gamma` (resolvent height `\eta/2`; damping in `sp-cubic`) and `\gamma_y(E)` (attenuation, `a-abel-rate` (e)) | kept | two different objects, distinguished by the argument | `\gamma_y(E)` is the function of `a-abel-rate`; the node writes `\gamma_y(\cdot)` always with its argument |
| `\Phi_{\rm N}` (standard normal distribution function) | kept | with roman subscript | `\Phi` without subscript is the phase of `f-stationary` |
| `K_x(t)`, `\mu_x`, `s_x` (dwell operator, mean dwell, displacement) | kept | local to `sp-frame` | `\mu` is also the product Gaussian law in `sp-annealed`; each node defines its own |
| `D` (number of kept levels, `sp-frame`), `D_x` (density difference, `sp-stationary`), `D_{\rm slab}` | kept | local | different nodes; `D_{\rm slab}` is the joining constant `D` of `a-slab` |
| `\widetilde p,\widetilde q` (dual commuting vectors) | kept | independent dual vectors in the complexification | |
| Bessel function `J_j` | `\mathcal B_j` | Bessel function of the first kind in `sp-gaussian` | `J` is the hopping |
| `\rho_o` (initial state `\lvert o\rangle\langle o\rvert`) | `\varrho_o` | the launch density matrix in `sp-expansion`, `sp-frame` | `\rho` is reserved |
| `\rho` (radius of the contraction ball, `sp-cubic`) | `\varrho` | radius `10^{-6}` of the ball | `\rho` is reserved |
| `T(w)=w-L^{-1}F(w)` (frozen Newton map, REVIEW45 section 4 step 3) | `\mathfrak N(w)` | the frozen Newton map of `sp-cubic` | `T` is reserved (time, window) |
| `l,l'` | kept | dwell totals (dictionary) | not `\ell=\log(\sigma/J)` |

Letters not listed are the report's and local to the node that uses them.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (1), section 3 A | `sp-escape` | (1) |
| (2), section 3 B step 1 | `sp-words` | (1) |
| (3), section 3 B step 3 | `sp-words` | (2) |
| section 3 B step 4 (one hop) | `sp-words` | part (d), untagged |
| (4), section 3 C step 1 (action) | `sp-stationary` | (1) |
| (5), section 3 C step 2 (body equations) | `sp-stationary` | body equations of the proof (step 2, 1), untagged |
| radial derivative of `\Re S` along common scaling, section 3 C step 2 (unnumbered in the report) | `sp-stationary` | (2) |
| (6), section 3 C step 5 (matched equations) | `sp-stationary` | (3) |
| (7), section 3 D step 1 | `sp-cubic` | (1) |
| (8), section 3 D step 3 | `sp-cubic` | (2) |
| (9), section 3 D step 5 | `sp-rare` | (1) |
| (10), section 3 E | `sp-expansion` | (1) |
| (11), section 3 F step 2 | `sp-frame` | (1) |
| (12), section 3 F step 3 | `sp-frame` | (2) |
| section 3 G, comparison of annealed masses | `sp-annealed` | (1) |
| (13), section 3 G step 1 | `sp-annealed` | (2) |
| (14), section 3 G step 2 | `sp-annealed` | (3) |
| section 3 G, Lorentzian representation | `sp-gap` | (1) |
| (15), section 3 G step 3 | `sp-gap` | (2) |
| section 4.1 (clean value, clean escape, enclosures) | `sp-gaussian` | (1), (2) |
| section 4.2 (profile table) | `sp-cubic` | remark `Check` |
| section 4.3 (escape and gap-bin tables) | `sp-numerics` | tables 1, 2 |
| section 4.4 (frame tables) | `sp-numerics` | tables 3, 4 |
| section 4.5 (bond formula) | `sp-expansion` | remark `Check` |
| sections 5 and 6 | `sp-open` | (a) to (f) |

Summary items of REPORT45: 1 `sp-escape`; 2 `sp-words`; 3 `sp-stationary`; 4 `sp-cubic`; 5 `sp-gaussian` (proved part) and
`sp-numerics` (sampled part); 6 `sp-expansion`; 7 `sp-frame` (identities) and `sp-numerics` (sampled part); 8 `sp-rare`;
9 `sp-annealed`; 10 `sp-gap`. The NODEMAP rows agree with these numbers.
