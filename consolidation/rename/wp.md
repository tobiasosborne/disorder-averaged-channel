# Rename table for prefix wp (REPORT55, referee REVIEW55)

All nodes of this prefix concern `H=H_0+\sigma\operatorname{diag}(v)`, `H_0=-JA`, `v_x` independent standard Gaussians,
`J,\sigma>0`, in **physical units** (energies and times as in `H`), except where a node says otherwise (`wp-certificate` and `wp-far`
state `J`-units or the ratio `\sigma/J=2309/1000`). A launch `\psi` is a deterministic unit vector of `\ell^2(\mathbb Z^2)`. `U_t=e^{-itH}`.
The inner product `\langle\cdot,\cdot\rangle` is conjugate-linear in the first argument. REPORT55 section 2 lists its own clashes
(`w, a, b, g, \kappa, \zeta, M, h`); each is decided below. Letters not listed are the report's and local to the node that uses them.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `w` (packet width in sites) | `\mathfrak w` | width of the discrete Gaussian packet `\psi_{\mathfrak w,k_0}`; `Z_{\mathfrak w}(u)` | in the `ft` and `fc` nodes `w=\sigma/J`; `wp-certificate` and `wp-far` use no packet width |
| `\psi_{w,k_0}`, `Z_w(u)`, `c_j` | `\psi_{\mathfrak w,k_0}`, `Z_{\mathfrak w}(u)`, `c_j` | packet, periodised Gaussian sum, overlap of a shift by `j` | follows `w`; `\psi` alone stays the generic launch |
| `\xi_v=\sum_xp_xv_x` | `\theta_v` | the field part of the mean energy, `m_v=m_0+\sigma\theta_v` | `\xi` is reserved (pivot variable) |
| `V_v=\operatorname{diag}(v)` | `\operatorname{diag}(v)` written out | multiplication by the field | `V_d` is reserved (excursion volume) |
| `\bar\mu_\psi` (disorder average of the spectral law) | `\mu_\psi=\E\mu_{v,\psi}` | averaged spectral law of `\psi` | a bar marks a window average in the dictionary |
| `V_0` | `V_0` | `\lVert(H_0-m_0)\psi\rVert^2`, the clean variance of the launch | kept (the task fixes it); subscript `0` is a local label and not the excursion volume `V_d`; **listed as a reserved-letter clash in the final message** |
| `P_e`, `P_{\{E\}}` | `\Sp_{\{e\}}` | eigenprojection | `P` is the escape probability; `\Sp` is the dictionary's spectral projection |
| `P_I` | `\Sp_I` | spectral projection of `H` on a Borel set `I` | same |
| `g` (spectral gap `E'-E`) | `g` | gap variable in `wp-plateau` | kept; not reserved. In `wp-continuum` the report's `g` (white-noise covariance strength) is renamed |
| `g` (white-noise covariance strength, section 3.5) | `g_{\mathrm c}` | covariance `g_{\mathrm c}\delta^{(2)}` of the continuum noise | clash with the gap variable of `wp-plateau` |
| `\mathcal K_t(x;a,b)` | `\mathcal K_t(x;a,b)` | two-launch density kernel | kept, local to `wp-plateau`; in `wp-continuum` the scaled operator is written `\mathsf K_{\mathfrak w}` |
| density of the absolutely continuous part of the gap measure of a landing (`\psi_{xo}` of `p-pointwise`) | `\vartheta_{x\psi}` | density of `\mathcal D_{x\psi}` off zero | `\psi` is the launch here |
| `A_{\psi,f}(E,b)` | `\mathcal L_{\psi,f}(E,b)` | Lorentzian signal density `(b/\pi)\operatorname{Tr}(D_f\mathcal E_{E,b}(\lvert\psi\rangle\langle\psi\rvert))` | `A` is the adjacency |
| `K` (`G=iI/(2b)+K/(2b)`) | `\mathsf K` | contraction `2bG-\mathrm iI`, `\lVert\mathsf K\rVert\le1` | `K` is a cutoff in the neighbouring nodes; sans-serif as in `cp-source` |
| `d`, `r` (interior and exterior residuals of the fixed-energy test) | `\mathsf r_{\mathrm i}`, `\mathsf r_{\mathrm e}` | `\mathsf r_{\mathrm i}=\psi-(H_L-E-\mathrm ib)u_L`, `\mathsf r_{\mathrm e}` on the first omitted layer | `d` is reserved (`d=R+1`); `r` is used for a radius in `wp-energy` |
| `[l_f,u_f]`, `[l_c,u_c]` | `[\alpha_f^-,\alpha_f^+]`, `[\alpha_{1-f}^-,\alpha_{1-f}^+]` | norm-triangle bounds for `f` and for `1-f` | `u_L` is the proposal vector; `l`, `u` clash with it |
| `\mathcal E_{E,b}`, `G(E+ib)`, `u_L`, `H_L`, `c_f`, `e_L` | same | the operation, the physical resolvent, the proposal, the patch Hamiltonian, the centre norm, the error radius | kept (local) |
| `\kappa` (hopping of an isolated pair) | `\varkappa` | complex hopping of the two-state Hamiltonian, modulus `\lvert\varkappa\rvert` | `\kappa` is reserved as `\kappa(\tau)`; `\varkappa` is the local symbol of other nodes |
| `\omega`, `\delta`, `D_{+-}`, `c_\pm`, `\eta_\pm` | same | gap half-width `\omega=\sqrt{\delta^2+\lvert\varkappa\rvert^2}`, detuning, energy-basis matrix element, launch components, eigenvector errors | kept (local to `wp-detector`) |
| `L_f` | `\operatorname{Lip}_1(f)` (macro `\Lip`) written `L_f` in the proof | `\sup_{\lvert x-y\rvert_1=1}\lvert f(x)-f(y)\rvert` | the report's `L_f`; `L` is a radius elsewhere |
| `a`, `b` (sites in sections 3.2, 3.3) | `a`, `b` | sites | kept in `wp-plateau`, `wp-detector`; in `wp-selector` `b>0` is the resolvent height and the sites are written `x,y` |
| `a` (lattice spacing, section 3.5) | `a` | lattice spacing | kept, local to `wp-continuum` (no sites there) |
| `W=aw` (physical width) | `W=a\mathfrak w` | physical width of the packet | follows `w` |
| `\Gamma=(\sigma/J)w` | `\Gamma=(\sigma/J)\mathfrak w` | scaled disorder strength | `\Gamma` is a coupling block in the `cp` nodes; local here |
| `\tau=Jt/w^2` | `\vartheta=Jt/\mathfrak w^2` | scaled time | `\tau` is reserved |
| `K_w=(w^2/J)(H+4J)` | `\mathsf K_{\mathfrak w}` | scaled operator (9) | follows `w`; sans-serif |
| `B=4I-A`, `b_w=\lVert B\psi_{w,0}\rVert` | `\mathsf B=4I-A`, `\beta_{\mathfrak w}=\lVert\mathsf B\psi_{\mathfrak w,0}\rVert` | clean kinetic operator and its norm on the rest packet | `B_R` is the square, `b_*` is the base |
| `u=\Gamma/w`, `Y=(H+4J)/J` | `u=\Gamma/\mathfrak w`, `Y=(H+4J)/J` | scaled strength and operator | kept (local) |
| `\bar\mu` (averaged spectral law of `Y` on the rest packet) | `\mu_{\mathfrak w}` | the averaged spectral law of `Y` on `\psi_{\mathfrak w,0}` | bar |
| `D_{\rm kin}`, `J=D_{\rm kin}/a^2`, `\sigma=\sqrt g/a` | `D_{\rm kin}`, `\sigma=\sqrt{g_{\mathrm c}}/a` | physical scaling | follows `g_{\mathrm c}` |
| `d` (integer distance threshold in (12)) | `\mathsf d` | `\lvert y-x\rvert_1\ge\mathsf d` | `d=R+1` is reserved |
| `d` (threshold of the sector `\{\lvert Y\rvert\ge d\}` in (10)) | `\mathsf d` | `\mu_{\mathfrak w}\{\lvert Y\rvert\ge\mathsf d\}` in `wp-continuum` (c) | `d=R+1` is reserved |
| `w_y(E)=J\sum_{x'\sim x}G^{(x)}_{yx'}(E)` | `\mathsf w_y(E)` | deleted-root response | `w` is `\sigma/J` in the `ft` nodes |
| `\zeta` (complex pole in the decoupling step) | `\zeta` | local | kept |
| `s_0=3/4`, `E_0=16J`, `q_0=49/50`, `C_\sigma`, `q(E)` | same | local constants of `wp-far` | kept |
| `S_{\psi,f}(t)=\E\langle U_t\psi,D_fU_t\psi\rangle` | `S_{\psi,f}(t)` | averaged payoff | kept |
| `\Pi^{(L)}_{\psi,f}`, `T^{\rm grid}_{.01}` | same | open-square diagonal ensemble at side `L`; last-exit time on the grid | kept, local to `wp-numerics` |
| `\mathcal R_x`, `\mathcal R_\psi` | `\mathcal R_x`, `\mathcal R_\psi` | pushforwards of `\E[\mu_x\otimes\mu_x]`, `\E[\mu_{v,\psi}\otimes\mu_{v,\psi}]` under `(E,E')\mapsto E'-E`, in physical energies | as in `p-gap-measure` (there in `\sigma`-units) |
| `W,W'` (two-site weights) | `W,W'` | `W=m_j(a)m_k(b)`, `W'=m_j(b)m_k(a)` | kept (local) |
| `\Pi_r` (multiplier at radius `r`, wp-plateau) | `\Theta_r` | the reserved `\Pi` is the occupation matrix; the multiplier of the report is renamed | audit correction |
| `\Pi=\mathbf 1_{\{|H|\ge E_0\}}` (wp-far) | `\mathsf Y` | far-energy spectral projection; `\Pi` is reserved | audit correction |
| `h` (column coupling, wp-far) | `\mathfrak h` | `h` is reserved (dictionary) | audit correction |
| `B_\beta`, `B_{\beta+\mathsf d-1}` (wp-far) | as in the dictionary | centred squares in the sup norm, as in the report; the node had read them as `\ell^1` balls | audit correction |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| REPORT55 3.1 statement, display (1) | wp-energy | (1) |
| REPORT55 3.1 display (2) | wp-energy | (2) |
| REPORT55 3.1 display (3) | wp-energy | (3) |
| REPORT55 3.2 display (4) | wp-plateau | (1) |
| REPORT55 3.2 steps 1 to 3 and 7 | wp-plateau | steps 1 to 7 of the proof |
| REPORT55 3.2 steps 4 to 6 | wp-certificate | steps 1 to 6 of the proof |
| REPORT55 3.2 display (5) | wp-certificate | (1) |
| REPORT55 3.3 display (6) | wp-detector | (1) |
| REPORT55 3.4 display (7) | wp-selector | (1) |
| REPORT55 3.4 display (8) | wp-selector | (2) |
| REPORT55 3.4 steps 3 and 4 | wp-queries | steps 1 to 5 of the proof |
| REPORT55 3.5 display (9) | wp-continuum | (1) |
| REPORT55 3.5 display (10) | wp-continuum | (2) |
| REPORT55 3.6 display (11) | wp-far | (1) |
| REPORT55 3.6 display (12) | wp-far | (2) |
| REPORT55 sections 4.1 to 4.6, 7 | wp-numerics | tables of the node |
| REPORT55 sections 5, 6 and 8 | wp-open | parts of the node |
