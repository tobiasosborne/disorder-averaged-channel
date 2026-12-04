# Renaming table for prefix `l` (REPORT5)

## Symbols

Symbols of REPORT5 not listed here are kept as written (`a=JT`, `h`, `\ell`, `\tau`, `d`, `n=d-1`, `k_d`, `C_d`, `y_i`, `u_i`, `p_i`, `g`, `W=(w_o,w_x)`, `r`, `m=r+1/r`, `z(r)`, `E_n` (Euler number), `K(b)`, `L(a)`, `I(\alpha)`, `\xi`, `s`, `\beta_j`, `m_j`, `b`, `p`, `D_0`, `E_0`, ...). Letters used with two meanings inside the report are kept when each meaning is local to one node.

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `S=\sigma T` (time in sigma-units) | `\Sigma=\sigma T=a/h` | dimensionless time in sigma-units | `S_i` are the dictionary's heights; bare `T` stays the window |
| `\rho` (slope parameter, `t_d/d\to1/\rho`, `\alpha=1/\rho`) | `\theta` | slope parameter, `\tau_d/d\to1/\theta` | `\rho` is the Gaussian density |
| `M(r)` | `\Mend(r)` | endpoint matrix | dictionary name |
| `M` (large constant, sections 3.2, 3.4 to 3.5, `O_M`, `u\le M`) | `\Lambda` | a large fixed constant | `M=1/\sqrt{2\pi}` is reserved |
| `V_d(t)`, `C_d(t)` with `t` the cut | `V_d(\tau)`, `C_d(\tau)` (cut parameter named `\tau`) | cut excursion volume and coefficient | dictionary name `V_d(\tau)`; bare `t` is time |
| `t_d` (cut sequence of section 4) | `\tau_d` | cut sequence, `\tau_d/d\to1/\theta` or `\tau_d/\sqrt d\to\xi` | `t_d` would read as a pivot exponent |
| `t` in the spline formulas (6), (7), the table, knot statements | `\tau` | real cut parameter | same |
| `G=(H^{(o,x)}-E)^{-1}` | `G^{(o,x)}=G^{(\{o,x\})}(E)=(\widetilde H^{(o,x)}-E)^{-1}` | cavity resolvent at the marked energy, sigma-units | dictionary: `G` is the full resolvent, `G^{(S)}` the cavity resolvent |
| `H` (Hamiltonian in sigma-units, in `H^{(o,x)}`) | `\widetilde H` | scaled Hamiltonian | dictionary |
| `F`, `F_{ik}` (forward substitution matrix) | `\Xi`, `\Xi_{ik}` | forward-substitution coefficients | `F` is the bridge-range law |
| `H(a)` (distance-two coefficient (8)) | `\Psi(a)` | `\lim_{h\to0}p_T(2,0)/h^2` | `H` is the Hamiltonian |
| `H=\max Z_i-\min Z_i` | `\Omega` | range of the partial sums | same |
| `Q` (largest adjacent sum, section 4) | `Y_\ast` | largest adjacent sum of the excursion | `Q_d` is the half-plane population |
| `Q=4/(.96\,12^{3/4})`, `Q=4/(.96\,7.2^{3/4})` | `\omega` | contraction constant | same |
| `f_d(0)`, `f_{\lfloor d/2\rfloor}` (density of a sum of uniforms) | `f^{\mathrm{step}}_d(0)`, `f^{\mathrm{step}}_{\lfloor d/2\rfloor}` | density of a sum of independent uniforms on `[-1,1]` | `f_d` is the plateau fraction |
| `J_0` | `\mathcal J_0` | Bessel function of order zero | `J` is the hopping |
| `A` in `a\le h^{-A}` | `\varphi` in `a\le h^{-\varphi}` | polynomial exponent | `A` is the adjacency matrix |
| `A y\le b(t)` (constraint matrix) | `\mathcal R y\le b(\tau)` | rows of the height polytope | same |
| `r` in `C_d^{(r)}`, `r!` (derivative order in (7)) | `m` | order of the derivative | `r` is the endpoint ratio |
| `B\subset\{0,\dots,n\}\setminus\{k\}` in (7) | `\Theta` | index subset | `B_{ki}` is a dictionary quantity |
| `b=y_2` in the `d=4` computation | `\beta` | the middle height | `b(\tau)` is the right-hand side of the rows |
| `U_d(a)` (bound (12)) | `\Upsilon_d(a)` | pathwise bound on the escape | `U_d` is the strong-disorder plateau |
| `b_d=(d!/2)^{1/d}` | `\varpi_d` | scale of the bound (12) | `b_j` are marks, `b_\ast` the base |
| `v_k(T)` (norm of restricted wave) | `\nu_k` | norm of the wave in the half-space `x_1\ge k` | `v_x` is the disorder |
| `\Pi_o` | `\Pi_{oo}` | return plateau | dictionary name |
| `P_-=\mathbf 1_{(-\infty,0)}(H)` | `\Sp_0` | Fermi projection at energy 0 | dictionary name |
| integer `l` (box `B_l`, `(2l+1)^2`, `l=900`) | `L` (box `B_L`, `(2L+1)^2`, `L=900`) | radius of the retained square | `l_x` are residence times |
| `a_s=h^s2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi` | `\varepsilon_s` | one-step weight of the walk sum | `a=JT` |
| `B=\min(a,1/h)` (section 3.5, 3.6) | `\Gamma_h=\min(a,1/h)` | `\min(a,1/h)` | avoids `B` (bad weight, `B_{ki}`, `B_R`) |
| `m` in "m successive spectral cuts" (section 5.4) | `k` | number of spectral cuts | `m` is the band mass in the same node |
| `\Pr` | `\Prob` | probability | macro |
| `\mathbb E` | `\E` | expectation | macro |
| `p_T`, `\bar p_T` (population at the landing, time `T`) | `p_T(x)`, `\pbar_T(x)` | averaged population at `x` (instantaneous, ordinary average) | dictionary `p_t(x)`, `\pbar_T(x)`; the report's `T` in `p_T` is the observation time |

Kept although it clashes with a name elsewhere: `D` (denominator `D=1+r^2+\|w_o+rw_x\|^2` in l-axial; `D(v)` in l-volume; Brownian range `D` in l-sqrt; event `D_0` in l-alltime), `B` (bad diagonal weight in l-axial), `K` (constants, and `K(b)`), `p` (middle pivot in l-two, probability in l-alltime), `z` (`z(r)`; `z=\sqrt3\xi/2`) , `m` (in l-alltime the band mass). Each is local to one node.

## Displays

Node display numbers restart in each node. References to displays of REPORT2 and REPORT3 are written "REPORT2 (10)" together with the node that holds them, because the other node writers number their own displays.

| report display or section | node id | node display number |
|---|---|---|
| page one, (1) | l-axial | (1) |
| section 1.2, (2) | l-axial | (2) |
| section 1.3, (3) | l-axial | (3) |
| section 1.4, unnumbered display of the exponents | l-axial | (4) |
| section 1.5, (4) | l-axial | (5) |
| section 1, steps 1 to 6 | l-axial | steps 1 to 6 (step 6 has sub-steps 1 to 4) |
| section 2.2, (6) | l-volume | (1) (stated in the statement, part (c)) |
| section 2.4, (7) | l-volume | (2) |
| section 2.1, (5) | l-volume | (3) |
| page one table and section 2.5 tables | l-volume | the two tables in the statement, part (d) |
| section 2, steps 1 to 5 | l-volume | steps 1 to 5 |
| section 3.1, (8) | l-two | (1) |
| section 3, steps 1 to 6 | l-two | steps 1 to 6 (step 5 has sub-steps 1 to 4) |
| section 4.2, (9) | l-bridge | (1) |
| section 4.3, (10) | l-bridge | (2) |
| section 4, steps 1 to 3 | l-bridge | steps 1 to 3 |
| section 4.4, (11) | l-sqrt | (1) |
| section 4.5 | l-conjecture | statement and remark Scope |
| section 5.1, (12) | l-propagation | (1) |
| section 5.3, display for `b` | l-alltime | (1) |
| section 5, steps 2 to 4 | l-alltime | parts (a), (b), (c); proof steps 1 to 3 |
| section 6, paragraph "N (owner's check)" | l-numerics | statement |
