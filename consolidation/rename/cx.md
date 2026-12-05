# Rename table for prefix cx (REPORT37, referee REVIEW37)

All nodes of this prefix concern the Gaussian nearest-neighbour chain on the integers (the full line), not the square lattice
(`cx-bridge` concerns i.i.d. Gaussian increments and no lattice). `\widetilde H=\operatorname{diag}(v)-hA`, `h=J/\sigma>0` fixed,
energies and widths in `\sigma`-units, times in physical units (`S=\sigma T`, `JT=hS`). The conventions of `rename/ch.md`, `rename/cf.md`
and `rename/cr.md` are kept for every object they name (`\mathsf b`, `\mathsf b_\sharp`, `\mathsf B`, `\mathsf D`, `\mu_E`, `\mathfrak m`,
`\mathcal S_E`, `\mathcal Q_E`, `\Upsilon_E`, `\mathfrak Z_E`, `\mathfrak t`, `\varkappa`, `\mathcal C_{\rm s}`, `\mathsf u`, `\mathsf k_E`,
`\mathfrak G_{\rm r}`, `\operatorname{rg}_m`, `\mathbb H`, `\mathcal L`, `L_d`, `\mathfrak d_\ast`, `R_{\rm c}`, `\mathfrak p_E`,
`\mathrm n_w`, `\operatorname{Voigt}`, `\mathfrak B_z,\mathfrak B_0`, `\mathcal O_m`). The report's section 2 table (local symbols) is decided
below. Letters not listed are the report's and local to the node that uses them; each node says so where a letter has more than one
meaning in the report.

The two meanings of `q` and of `B` that the report keeps apart are kept apart. `q(z)=\Im z/(1+|z|^2)` is a height coordinate and occurs only
in `cx-tilt`; `q=\sqrt{\mathsf b_\sharp}` is the lead parameter of `ch-leads` and occurs only in `cx-endpoint`. The two never occur in one
node. The box radius `B=d^2` occurs only in `cx-ordinary`; `\mathsf B` (the constant of `v-bridge`) occurs there only in the quotation of
the constants of the pool and in `cx-onset`. The dictionary does not reserve `q` or `B`, so neither is renamed.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\pi_E` (stationary angular probability) | `\mathfrak p_E` | angular factor of `\Upsilon_E` | `\pi` is the number; as `cr` |
| `K_E(t)`, `\mathcal S_E(t)`, tilt `t` | `K_E(\vartheta)`, `\mathcal S_E(\vartheta)`, `\vartheta` | twist of `K_E`, `\mathcal S_E` by `e^{\vartheta\mathsf u}`, `\mathsf u=\log\mathsf L` | `t` is time; as `cr` (tilt `\vartheta`) |
| `\lambda_E(t)` | `\lambda_E(\vartheta)` | isolated eigenvalue of `\mathcal S_E(\vartheta)` near 1 (the stochastic eigenvalue) | `\lambda(\tau)` is reserved with its argument `\tau`; the subscript `E` and the argument `\vartheta` mark a different object, as in `cr-abel` step `\langle2\rangle4` |
| `\mathcal B_t` (the singular kernel `|\sin(\phi-\theta)|^{t-1}`), `B_0` (its finite part) | `\mathcal Y_\vartheta`, `\mathcal Y_0` | `\mathcal Y_\vartheta f(\theta)=\int|\sin(\phi-\theta)|^{\vartheta-1}f(\phi)\,\mathrm d\phi`; `\mathcal Y_0g=2(\log2)g+I_g` is the constant term, not the value at `\vartheta=0` | `\mathcal B=\mathcal N\mathcal I\mathcal N` is the operator of `u-transfer` (used in `cx-onset`); `t` is time |
| `C=\mathcal C_{\rm s}` (section 3.1 part 1) | `\mathcal C_{\rm s}` | projective coordinate swap | `C_d` is reserved; the letter `C` is used for constants |
| `C` of the lead estimate (section 3.1 part 5), `C'=10+2C/(1-q^{1/64})` | `C_{\rm ld}`, `10+2C_{\rm ld}/(1-q^{1/64})` | `C_{\rm ld}=100(1+h+\upsilon_h+q^{-1}h^{1/2}\sqrt{\mathfrak L\mathfrak L_{\rm c}})` | `C` is the swap in part 1 and a Lipschitz constant in part 2 |
| `C` of the vertical Lipschitz bound (section 3.1 part 2) | `C_{\rm v}` | `|g-g_{\rm vert}|\le C_{\rm v}|r|`, `C_{\rm v}\le100\mathfrak G_{\rm r}(1+h+\mu^{-1})^2(1+D_2)` | as above |
| `G=\mathfrak G_{\rm r}` | `\mathfrak G_{\rm r}` | | as `ch`; `G` is the resolvent |
| `B_{N,E}(r,Z)` (expected lead test) | `\mathsf G_{N,E}(r,Z)` | | `\mathsf B` is the constant of `v-bridge`, `\mathfrak B_z` the shear multiplier |
| `Z_N(E)=\exp(-E\sum v_j-NE^2/2)` (likelihood) | `\mathsf Z_N(E)` | | `\mathfrak Z_E` is the stationary normaliser, `Z_h=K_0(h^2)` the soft step width |
| `r_h`, `r_0` (disk radii) | `\mathsf r_h`, `\mathsf r_0` | `\mathsf r_h=\min(1/2,\sqrt{|\log q|}/8)`, `\mathsf r_0=\min(\mathsf r_h/2,R_{\rm c}/4,\mathbb H^{-12}/4)` | `r=-\log\mathsf b` is the rate of `u-rate`, `r` a slope argument and a number of steps elsewhere |
| `e_\theta` | `e_\theta` | unit vector of angle `\theta` | kept; its parametrisation is not fixed by the report (see the Reading of `cx-tilt`) |
| `V` (`=2+(d+1)/h`, section 3.2) | `\mathsf V_d` | bound on the off-diagonal shear entry | `V,V_1` are constants of `ch-crossing` (used in `cx-onset`) |
| `H=(2+nV)e^{2{\rm rg}_m}[(n+1)/h+d^{20}]` (section 3.2); referee `H_1` | `\mathfrak E` | bound on the segment errors | `H` is the Hamiltonian |
| `J_\ast=1000(1+h+h^{-1})^4d^{62}e^{2{\rm rg}_m}` | `\mathsf J_\ast` | bound on the deleted resolvent | `J` is the hopping |
| `H_n=\log(2S)-300\log(n+2)` (section 3.2) | `\mathcal H_n` | cut depth | `H`; as `\mathcal H_\pm` of `cr` |
| `H_n^\pm=(X_\eta\pm300\log(n+2))/2` (section 3.1 part 8) | `\mathcal H_n^\pm` | band thresholds | as above |
| `U_n(t)`, `V_n(t)` (finite spectral amplitude and its complementary part) | `\mathcal U_n(t)`, `\mathcal W_n(t)` | `\mathcal U_n(t)=\sum_ju_j(0)u_j(n)e^{-i\sigma E_jt}`, `\mathcal W_n` the sum over the non-retained marks | `U_d`, `V_d` are reserved; `V` is a constant of `ch-crossing` |
| `R^B_{\rm win}`, `R^B_{\rm ord}`, `R^B_{\rm A}` | `\mathcal D^B_{\rm win}`, `\mathcal D^B_{\rm ord}`, `\mathcal D^B_{\rm A}` | `\mathbb E\sum_{n\ge d}{\rm avg}_{\rm win}|\mathcal W_n|^2` | `R=d-1` is reserved |
| `Q^B_{\rm win}` | `Q^B_{\rm win}` | finite arrival average for either clock | kept (`Q_d` is reserved only for the half-plane population) |
| `P_0,P_B,S_B` | `P_0,P_B,S_B` | full-line plateau, boxed plateau, squared-mark mass of the selected boxed levels | kept; `P` is also the upper end of `[p,P]` and `P_R` the escape, the subscripts mark the difference |
| `B=d^2`, `N=2B+1` (section 3.2) | `B`, `N` | box radius and number of box sites | kept; local to `cx-ordinary` (`\mathsf B` is the constant of `v-bridge`, `N_{\rm ld}` the lead length) |
| `C_d^{\rm stat}(z)` | `\mathfrak C^{\rm stat}_d(z)` | full-line squared-mark cumulative function | `C_d` is reserved |
| `\mathcal I_d(\xi)` | `\mathcal I_d(\xi)` | signed band integral (7a) | kept (`\mathcal I` is an operator in `u-transfer`, `v-bridge`; the subscript `d` and the argument mark the difference) |
| `V(a,\gamma)` (Voigt density of `v-marks` (3)) | `\operatorname{Voigt}(a,\gamma)` | `(\operatorname{Pois}_\gamma*\rho)(a)` | as `cf`; `V` is a constant |
| `\mathbb H_\sharp`, `D_\ast(h,p,P)` | `\mathbb H_\sharp`, `D_\ast` | pool with the six revised values; sufficient distance (14) | kept; `\mathsf D` is a different letter |
| `H_0=(-y-\mathsf k_E-W)_+`, `H_{\rm lin}`, `D_0=\mathcal Q_EH_0-H_0` (section 3.3 step 1) | `\mathfrak F^W_E`, `\mathfrak l^W_E`, `\mathfrak e^W_E` | shifted clipping, affine function `-y-\mathsf k_E(\theta)-W`, defect | `H` is the Hamiltonian; as `\mathfrak F_0`, `\mathfrak e_1` of `ch-local` |
| `W=\widehat{\mathsf W}_{\rm c}`, `C_p'=\widehat C_p` (section 3.3 step 1) | `W`, `\widehat C_p` | local abbreviation `W`; `\widehat C_p` as in `ch-local` | `W_m` is the weight, with its subscript |
| `\tau=(\alpha c_\varphi)^2/128` (section 3.3 step 4) | `\varepsilon_\varphi` | frequency cut of the Plancherel step | `\tau` is reserved |
| `\varepsilon=L_d^{-1/2}` (section 3.2) | `\varepsilon` | | kept; local to `cx-ordinary`; `\epsilon(z)` in `cx-tilt` is a different object of a different node |
| `u_j(i)` (eigenfunction of a box level) | `u_j(i)` | | kept, local to `cx-ordinary`; `u` is also the width multiplier and `\mathsf u` the displacement |
| `D_h`, `C'_h`, `r` (of `u-rate`) | `D_h`, `C'_h`, `r=-\log\mathsf b` | as in `u-transfer`, `u-rate` | kept |
| `A_\ast=\log_{10}(a_\ast^{-1})`, `A=\log_{10}(a_\ast^{-1})` (referee) | `A_\ast` | | kept; `A` is the adjacency matrix |
| `\varphi`, `\psi`, `\alpha`, `X`, `Y`, `m_\ast`, `c_\varphi` (section 3.3 step 4) | same | top eigenfunction of `\mathcal B`, test function, `\alpha=h/(2\mathsf K)`, the factors `X=\mathcal I\mathcal R_0\mathcal N`, `Y=\mathcal N` | kept; local to `cx-onset` |
| `A_d(\xi)`, `c_h` | same | `A_d(\xi)=Q^{\rm A}_d((h/2)e^{-\xi s_h\sqrt d})/Q_d(\infty)`; the conjectured shift coefficient | kept (as `cf-shift`) |
| `\delta_\pm(E)`, `I_g`, `Y=\frac12\log q(z)`, `\theta(z)`, `\epsilon(z)` | same | local to `cx-tilt` | kept |
| `L_\eta`, `X_\eta=\log(1/\eta)` | `X_\eta` | | kept; local to `cx-band` |
| `b`, `F_{\rm shift}`, inverse shift | `b`, `F_{\rm shift}` | physical log-time shift; `F(\xi+b/(s_h\sqrt d))` | kept; local to `cx-fits` |
| `n,m` | `n,m` | landing and number of interior angular steps, `m=n-1` | kept as in the report's table |
| `K_E(t),\mathcal S_E(t)` with `\mathsf u=\log\mathsf L` | see `\vartheta` above | | |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 3.1 statement, (1), (2), (3); parts 1 to 4; REVIEW37 first-correction steps 1 to 4 | cx-tilt | (1), (2), (3); steps `\langle1\rangle1` to `\langle1\rangle4` |
| section 3.1 parts 5, 6 (analytic leads; static effects and landing sums); REVIEW37 steps 5, 6 | cx-endpoint | (1) the constants `r_h`, `C`; (2) the bound `C'`; (3) `r_0` (REVIEW37); (4) the frozen static mass; steps `\langle1\rangle1` to `\langle1\rangle3` |
| section 3.1 parts 7, 8, (7), (7a), (7b); REVIEW37 steps 7, 8 | cx-band | (7) = (1), (7a) = (2), (7b) = (3); steps `\langle1\rangle1`, `\langle1\rangle2` |
| section 3.2, (8) to (12); REVIEW37 "Ordinary windows" steps 1 to 4 and Prior record | cx-ordinary | (8) = (1); the gap bound = (2); the density (unnumbered in the report) = (3); (9) = (4); (10) = (5); (11) = (6); (12) = (7); steps `\langle1\rangle1` to `\langle1\rangle4` |
| section 3.3, (13), (14), (15), (16); REVIEW37 "Revised onset" steps 1 to 4 | cx-onset | (13) = (1); (14) = (2); (16) = (3); (15) = (4); the slack inequality `100\mathbb H^{1000}\le\mathcal L^{1/100}` = (5); steps `\langle1\rangle1` to `\langle1\rangle4` |
| section 4 (17) and its proof; REVIEW37 "Gaussian check", first paragraph | cx-bridge | (17) = (1); steps `\langle1\rangle1` to `\langle1\rangle5` |
| summary item 3, section 6 items 1, 2 (the proposed lower harmonic solution and the matching formula for `c_h`) | cx-shift | conjecture (1); remark on the author's reasoning |
| section 4 table, inverse shifts, upper intercepts; summary item 6; REVIEW37 rerun paragraph | cx-fits | parts (a) to (e), the table in (b) |
| sections 5 and 6; summary item 3 | cx-open | statement (a) to (e) |
