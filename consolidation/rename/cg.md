# Rename table for prefix cg (REPORT50, referee REVIEW50)

REPORT50 is "Collective Gaussian modes of the dilated lattice walk" (author gpt-6.2-sol); REVIEW50 is by gpt-6.2-astra, one round.
All nodes concern `H=-JA+\sigma\operatorname{diag}(v)` with `v_x` independent standard Gaussians, in **physical units** (`J,\sigma>0`,
`t` a time, `\sigma t` dimensionless); `cg-numerics` uses `J=1`, `\sigma=2.309` (floating point) and `Jt` for times.
Inner products are linear in the second slot (REPORT50 section 2). The nodes follow the referee's letters (`G_s`, `B_s`, `\delta_o`
for the launch vector, written `e_o` by the referee) wherever the referee writes a Record; where the report and the referee differ in a
letter, the referee's is used. Letters not listed are the source's and local to the node that uses them. The mean dwell `\mu_x`, the
dwell operators `K_x`, and the Gram matrix `G` keep their letters (`sp-frame` (b) already uses `\mu_x`, `K_x`); `\mu` is local (it is not
the leading eigenvalue of the chain nodes). `\Lambda` is a patch (local; not the `\Lambda(\vartheta)` of the dictionary). `n_x=\lvert x\rangle\langle x\rvert`
(particle projector, as in `sp-frame`) has a site as subscript; `n_k` (occupation eigenvalue) has a mode index; the nodes use `x,y` for sites and `j,k` for modes.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `\mathsf G_s,\mathsf B_s,\mathsf G=\mathsf G_\mu` (report); `G_s,B_s,G` (referee) | `G_s,B_s,G` | normal (dwell Gram) and anomalous matrices | the referee's plain letters; in `cg-moving` `B` is not used for anything else (see next rows) |
| `e_o` (referee) | `\delta_o` | launch vector | `sp-frame` writes `\delta_o` |
| `k_x(v)=\langle\delta_o,K_x\delta_o\rangle` | `\mathsf k_x(v)` | sample scalar dwell | `k_d` is reserved (`k` with a site subscript is a different object); sans-serif distinguishes it from the mode index `k` |
| `\mathsf N_k` | `\mathsf N_k` | number operator of mode `k` | `N` is the number of sites |
| `\ell=N-m` (discarded-coordinate count) | `\nu=N-m` | number of discarded modes | `\ell` is reserved |
| `d_k,d_j` (optimal-frame annihilators) | `\mathsf d_k,\mathsf d_j` | annihilators of the optimally squeezed eigenmodes | `d` is reserved (as in `fm`: `\mathsf d_B`) |
| `b_i` (discarded annihilators of a competing frame) | `\mathsf f_i` | discarded annihilators | `\mathsf b` is reserved (the base) |
| `U,V` (Bogoliubov coefficients), `U_{\rm disc}` | `\alpha,\beta`, `\alpha_{\rm disc}` | complex `\nu\times N` coefficients of `\mathsf f_i=\sum_j(\alpha_{ij}\mathsf d_j+\beta_{ij}\mathsf d_j^\dagger)+\zeta_i` | `U_s` is the propagator, `V_d` is reserved |
| `\beta` (displacement of a competing frame) | `\zeta` | constant part of `\mathsf f_i` | `\beta` now carries the coefficient |
| `P` (projection onto the row space of `U`), `P_{\rm disc}`, `P_{\ker U_{\rm disc}}` | `\mathsf Q`, `\mathsf Q_{\rm disc}`, `\mathsf Q_{\ker}` | orthogonal projections | `P_R`, `\Sp` are reserved |
| `P_E` (spectral projections, finite patch and plane) | `\Sp_{\{E\}}` | spectral projection of the sample Hamiltonian at the energy `E` (degeneracies included) | the dictionary's `\Sp` |
| `\mathcal W(t)`, `W` (report/referee) for the Gaussian frame unitary | `\mathcal W(t)` | frame unitary | `W=e^{\pm ax_i}` is the weight of `cg-volume` (the report's own `W`) |
| `B=B(t)` (frame matrix), `K=\dot BB^{-1}` | `\Omega=\Omega(t)`, `\Theta=\dot\Omega\Omega^{-1}` | real invertible matrix of the frame; its logarithmic derivative | `B` is the anomalous matrix; `K_x` is the dwell operator |
| `D(c)`, `L_B` | `\mathcal D(c)`, `\mathsf L_\Omega` | phase displacement and dilation operators | `D` is the graph diameter (next rows); `\mathcal L_r` is the envelope of `cg-volume` |
| `D_\Lambda=\max_x\operatorname{dist}_\Lambda(o,x)` | `\mathsf D_\Lambda` | largest graph distance from the launch | `d` is reserved; `D(c)` is a displacement |
| `b_\Lambda=\tfrac12 38^{-D_\Lambda}` (`b` in the referee) | `\varpi=\tfrac12 38^{-\mathsf D_\Lambda}` | launch overlap bound | `b` is the resolvent height in the `fm`, `tn`, `sp` nodes; the task asks that it not be read so here |
| `\gamma_\Lambda=p_\Lambda b_\Lambda^2/(16N)` (`\gamma`) | `\gamma_\Lambda` | constant of the obstruction | kept; local (the letter carries other meanings in other prefixes) |
| `\eta_k` (eigenvalues of the limiting normalised Gram), `\eta>0` (threshold of the plane reduction) | `\theta_k`, `\theta>0` | limiting eigenvalues; threshold | `\eta` is the Abel width of the dictionary (`Q^{\mathrm A}_d(\eta)`) |
| `k` (pinned site) | `x_\ast` | the site where the pinning event is imposed | `k` indexes modes |
| `f` (unit real vector, `f\perp\mathbf 1`) | `f` | direction | kept |
| `R_f=\max f-\min f` | `\varrho_f` | range of `f` | `R` is reserved |
| `F_f` (diagonal operator of `f` shifted by midrange), `F` in `F\mapsto\sum_EP_EFP_E` | `\Xi_f`; `\mathsf Z` | diagonal operator; a generic Hilbert-Schmidt operator | `F` is reserved |
| `T_f=t^{-1}\int_0^tU_s^*F_fU_s\,\mathrm ds`, `a_f` | `\mathsf X_f`, `\alpha_f` | time average of `\Xi_f`; its expectation at `\delta_o` | `T_f` is reserved (crossing time); `a` is the weight parameter of `cg-volume` |
| `A_x=\sum_EP_En_xP_E` (referee, Record E.4) | `\overline n_x` | energy-diagonal part of `n_x` | `A` is the adjacency matrix, which the same node uses (audit pass) |
| `A_i,B_i` (referee, section H.1/H.4: normalised traces on the 25- and 33-squares) | `\mathsf y_i,\mathsf y_i'` | paired observations in `cg-numerics` | `A` is the adjacency matrix and `B` the number of batches in the same node (audit pass); the `n\times n` of the square side is not written, since `n` is the number of fields |
| `L_r(t,a)=2\sqrt2Je^{-ar}(e^{c_at}-1)/c_a` (`L` in the referee) | `\mathcal L_r(t,a)` | error envelope of the square-to-plane estimate | `L` is the total-degree cutoff of `cg-optimum`; `\mathsf L_\Omega` is the dilation |
| `D'(t)`, `D'_r(t)` (derivative arrays) | `\mathsf Y(t)`, `\mathsf Y_r(t)` | Hilbert-Schmidt arrays with columns `\partial_{v_x}\Psi/(\sigma t)` | `D` clash with the diameter |
| `Z=(\partial_{v_y}\Psi/\sigma)_y` | `Z` | unnormalised derivative array | kept (so `\mathsf Z` above is a different object in `cg-obstruction` only) |
| `d_c,d_r` (affected entries per column / row) | `\mathsf e_{\rm c},\mathsf e_{\rm r}` | counts | `d` is reserved |
| `p_\ast(u)`, `p` (trial) | `\mathsf p` | continuous piecewise polynomial trial | as `\mathsf p` in `ft-certificate`; `p` is the momentum in `cg-moving` |
| `\mathcal A=-iH`, `\mathcal R=\mathcal Ap_\ast-p_\ast'` | `\mathcal A`, `\mathcal R` | generator and residual | calligraphic: `A` is the adjacency, `R` reserved |
| `u=Ov` (rotated coordinates), derivative variable `u` in the residual inequality | `u=Ov`; time variable `t_1` | rotated field coordinates; end time of the residual inequality | the report uses `u` for both |
| `r`, `s` (quarter-turn and axis reflection of `D_4`) | `\mathsf r`, `\mathsf s` | operators on `\mathbf R^\Lambda` | sans-serif: `r` is a radius, `s` a displacement |
| `\ell^\infty` shells, `S|x\rangle=(-1)^{x_1+x_2}|x\rangle` | kept | parity operator `S` | kept |
| `V_{xa}` (orthogonal eigenvector matrix of the sample Hamiltonian) | `\mathsf O_{xa}` | eigenvectors, energies `E_a` | `V_d` reserved; `O` of `cg-rotation` is a rotation and is not used in `cg-numerics` |
| `d_a=V_{oa}` | `\mathsf d_a` | overlap of `\delta_o` with eigenvector `a` | `d` reserved; local to `cg-numerics` |
| `b` (score cutoff of the geometric model), `w_k` | `\mathfrak s`, `w_k` | integer score cutoff; integer weights | `\mathsf b` is reserved; `b` is the height elsewhere |
| `L` (list size, moment rule) | `L` | total-degree cutoff | kept |
| `\varepsilon` (target squared loss) | `\varepsilon` | target | kept |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| REPORT50 (1) of section 3.1; REVIEW50 Record A (two displays) | cg-gram | (1) |
| REPORT50 section 3.2, summary item 2; REVIEW50 Record B | cg-optimum | (1) the covariance blocks, (2) the occupation, (3) the lower bound of step 2 |
| REPORT50 section 3.3, display of the rotated Hamiltonian; REVIEW50 Record C | cg-rotation | (1) the rotated Hamiltonian, (2) the residual inequality |
| REPORT50 (2) of section 3.4; REVIEW50 Record D (two displays) | cg-moving | (1) the generator |
| REPORT50 (3) of section 3.5 and the display of `p_\Lambda,\gamma_\Lambda`; REVIEW50 Record E | cg-obstruction | (1) the constants, (2) the Gram bound, (3) the occupation bound |
| REPORT50 section 3.6 (two displays); REVIEW50 Record F | cg-volume | (1) the two differences |
| REPORT50 sections 4.1 to 4.3, 5.1, 5.2 (tables); REVIEW50 sections H and I | cg-numerics | tables and one display (1) (the array `W_{ax}`) |
| REPORT50 sections 6, 7; REVIEW50 section I step 6, section J | cg-open | none |
