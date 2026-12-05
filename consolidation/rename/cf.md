# Rename table for prefix cf (REPORT32, referee REVIEW32)

All nodes of this prefix concern the Gaussian nearest-neighbour chain on the integers, not the square lattice. Energies and
widths are in `\sigma`-units; `h=J/\sigma>0` is fixed. The report's section 2 table says: `\xi` is the fixed-disorder argument
`\log(JT)/(s_h\sqrt d)` as in REPORT27 (the dictionary's `\xi=\log(JT)/(\ell\sqrt d)` is the strong-disorder one; the nodes
`ch-profile`, `ch-crossing` already use the first meaning); the report writes `\lambda_E,\beta` for the dictionary's `\mu_E,\mathsf b`;
`D_m`, `I_m` are `\operatorname{rg}_m`, `\mathcal O_m` of `ch-shear`; `x,y` are Riccati coordinates, local to `cf-boundary`; `L_\eta=\log(1/\eta)`
and `L=\log(h/\eta)`; `r` is a log absolute slope (local to `cf-profile`); `g_{\mathbb R}`, `\omega` are the slope-space eigenfunction and
the numerical weight. The width multiplier is `u=1` throughout the numerics. The conventions of `consolidation/rename/ch.md` are
kept for every object of the chain.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\lambda_E`, `\lambda_0`, `\lambda_E^m` | `\mu_E`, `\mu_0`, `\mu_E^m` | spectral radius of the angular transfer `K_E` | as `ch`; `\lambda(\tau)` is reserved |
| `\beta=\lambda_0` (chain base) | `\mathsf b` | chain base `2Mh\Lambda(0)=\mu_0` | as `ch`, `u`, `v`; in `cf-profile` the grid base is `\mathsf b_{\rm grid}` |
| `\beta_{\rm grid}` | `\mathsf b_{\rm grid}` | Perron root of the bulk matrix of a mesh | as above |
| `D_m` | `\operatorname{rg}_m` | angular log-stretch range over `m=n-1` steps | as `ch` |
| `I_m(X)` | `\mathcal O_m(X)` | open angular integral | as `ch-shear`, `v-bridge`; the report's text defines it with the undoing factor `g_E(\theta_0)/g_E(\theta_m)`, which is the form of `ch-shear` (2) |
| `G_r`, `G` (of `ch-local`) | `\mathfrak G_{\mathrm r}` | ratio constant of `ch-local` | as `ch` |
| `\gamma` (of REPORT27 §4, in `A_+`) | `\gamma_\flat` | geometric rate | as `ch`; `\gamma` is Euler's constant |
| `K` (energy cutoff of REPORT27 §§3, 4, 7) | `\mathsf K` | `\mathsf K\ge1` | as `ch` |
| `D` of `v-bridge` (1) | `\mathsf D` | constant in `\mathcal O_m(\mathrm{all})\le\mathsf Dm^{-3/2}` | as `ch` |
| `H_-`, `H_+` | `\mathcal H_-`, `\mathcal H_+` | thresholds of (1) | `H` is the Hamiltonian; as `\mathcal H` of `v-marks` and `ch-shear` |
| `u_h` | `\upsilon_h` | bound on `\E\beta_\bullet^{1/4}` of a lead | as `ch-leads` |
| `L_{\rm fm}`, `L_c` | `\mathfrak L`, `\mathfrak L_{\mathrm c}` | constants of `ch-leads` (3) | as `ch-leads`; `L=\log(h/\eta)` of this prefix is kept as `L` |
| `\mathcal C_{\rm col}=h^{1/2}\sqrt{L_{\rm fm}L_c}` | `\mathcal C_{\rm col}=h^{1/2}\sqrt{\mathfrak L\mathfrak L_{\mathrm c}}` | constant of `ch-leads` (d) | the referee writes `C`; `C` is used for other constants |
| `w=h^2\lVert G\delta\rVert^2` (lead norm squared, section 3.2) | `\beta_\bullet(z)` | squared norm of the column of one lead, `\beta_\bullet(E)` at zero width | `w` is the Riccati variable of `v-riccati` (kept as `w` in `cf-boundary`); `\beta_\bullet` as `ch-leads` |
| `w_l` (Riccati lead variable, section 3.3) | `\beta_l` | squared norm of the left exterior column | as `ch` (rename table, `w_l,w_r`) |
| `A_-`, `A_+` | `A_-`, `A_+` | explicit constants of (1) | kept |
| `p` (probability of a bad lead pair, REVIEW32 item 1) | `p` | local to `cf-band` | kept |
| `K_{\mathbb R}`, `K_+` | `K_{\mathbb R}`, `K_+` | slope kernel (7) and its upper-half-plane extension (8) | kept; `K_E` is the angular operator, `K_+` is new and local to `cf-boundary` |
| `\mathcal P g_{\mathbb R}` | `\mathcal P g_{\mathbb R}` | the function (9) | kept (`\mathcal P` is local; the spectral projections are `\Sp`) |
| `K` (tail cutoff in the energy integral, section 3.3 step 1) | `E_{\mathrm c}` | energy cutoff splitting the root spectral measure | `\mathsf K` is the energy band of `ch` |
| `\nu` | `\nu` | law of `(a,w)` of the right half-line at `z` | as `v-riccati` |
| `m_z` | `m_z` | boundary diagonal resolvent of the right half-line at `z` | `m` of `v-riccati`, with the argument written because `m=n-1` is also used in this prefix |
| `\operatorname{Voigt}(\mu,\gamma)` | `\operatorname{Voigt}(\mu,\gamma)=(\operatorname{Pois}_\gamma*\rho)(\mu)` | Gaussian of unit standard deviation convolved with a Cauchy law of half-width `\gamma` | as `\operatorname{Pois}` of `v-riccati`; `\gamma` is local here |
| `T_\eta(x,y)` | `\mathsf T_\eta(x,y)` | terminal (6) | `T` is time; as `\mathsf T_z` of `v-riccati` |
| `T_\alpha z` | `\mathsf M_\alpha z=(\alpha-z)^{-1}` | Möbius map | `T` is time; `\Mend` is the endpoint matrix |
| `A(\alpha)` | `\mathsf A(\alpha)` | real transfer matrix of `ch-local` | as `ch` |
| `\mathcal A^{\rm model}_d(\xi)` | `\mathcal A^{\mathrm{model}}_d(\xi)` | the model of (11) | kept |
| `b_h`, `\delta_h` | `b_h`, `\delta_h` | constant shift and effective interval-length correction | kept, local to `cf-shift` |
| `s_h,v_h,\kappa_h` | same | as `ch` | kept |
| `E_{\max}`, `\widehat\kappa_h`, `\Delta r`, `\Delta y`, `R`, `r`, `\omega`, `q(x)` | same | numerical parameters of `cf-profile` (`R` is the slope-grid radius, not the escape radius; `r` is a log slope, not the rate of `u`; `\omega` is a numerical weight; `q(x)=(1+x^2)^{-1/2}`) | local to `cf-profile` and `cf-coefficient`; each says so |
| `N` (boundary-pairing length) | `N` | number of killed steps in the boundary pairing | local to `cf-coefficient` |
| `u=(t^2-\gamma^2)/(t^2+\gamma^2)` (step `\langle1\rangle1` of the Voigt estimate, section 4) | `\varsigma` | rational function of `t`, `\gamma` with values in `[-1,1]` | `u` is the width multiplier in the same node (audit) |
| `\mathfrak c_h` | `\mathfrak c_h` | plateau constant of the dictionary and `ch-plateau` | kept |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (1), (2) of section 3.1, steps `\langle1\rangle1`-`\langle1\rangle4`; REVIEW32 item 1 | cf-band | (1), (2); steps `\langle1\rangle1`-`\langle1\rangle4` |
| (4) of section 3.2, steps `\langle1\rangle1`-`\langle1\rangle2`; REVIEW32 item 2 | cf-leads | (1) |
| (5), (6), (7), (8), (9), (10) of section 3.3, steps `\langle1\rangle1`-`\langle1\rangle4`; REVIEW32 item 3 | cf-boundary | (1), (2), (3), (4), (5), (6) |
| (11) and step `\langle1\rangle5` of section 3.3; REVIEW32 item 3 step `\langle1\rangle5` | cf-shift | (1) |
| section 4 (propagation, grids, tables, fits), REVIEW32 item 4 | cf-profile | tables 1 to 7 (as numbered in the node) |
| section 4 (plateau normalization, boundary pairings), REVIEW32 item 5 | cf-coefficient | tables 1 to 3 (as numbered in the node) |
| section 5 (what failed), section 6 (what to do next) | cf-profile, cf-shift | remarks |
