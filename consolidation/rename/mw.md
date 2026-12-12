# Rename table for prefix mw (REPORT58 sections 9 to 12, referee REVIEW58)

Nodes of this prefix: `mw-obstruction` (A16, 9A), `mw-weight` (A17, 10A), `mw-short` (A18, 10B), `mw-drift` (A19, 12A), `mw-wall` (12B, draft),
`mw-packet` (conjecture of section 12), `mw-open` (section 11 and the open rows). Units are those of the report: `K=H_\phi/J=-A_\phi+\lambda V`,
`\lambda=\sigma/J` (allowed without argument in `mw` by the dictionary), `u=Jt`, `G=(K-z)^{-1}`, `M=(2\pi)^{-1/2}`, `s=2/3`; the index `\phi` on `K` and `A` is
dropped after the first statement of the node where it says so. REPORT58 section 1 keeps the dictionary's `\mathcal T` for the trace per site, `\mathsf P_I`,
`\omega_{xy}`, `\mu_y`, `D_R(I)`, `\mathfrak c`, so no rename is needed for them.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `P_j(k_1,k_2)` (rank-one band projection of the Bloch fibre) and `P_j` (band projection on the plane), `mw-obstruction` | `\mathsf B_j(k_1,k_2)`, `\mathsf B_j` | band projections of the clean operator | `P_R` is the escape (reserved) and the report says "$P_R$ is always escape" |
| `v` (step of the centred second difference), `mw-obstruction` step 2 | `\varsigma` | step in `(0,1]` averaged over `[0,2/N]` | `v_x` is the Gaussian variable of the model |
| `q'` (vector normalised in step 2 of 9A) | `q'` | kept, local to `mw-obstruction` | in `mw-short` `q'=(\lambda/\Delta)^2` is a number; the two nodes do not share it |
| `V_2'`, `v_2` (clean ballistic test), `mw-short` | `\mathsf N_2`, `\nu_2` | `6\sin(3k_2)(3K_{\rm f}^2-6)^{-1}` and `\mathcal T(\mathsf N_2^2)` | `V_d` is the excursion volume (reserved, a subscript `2` would read as `d=2`); `v_2` clashes with the potential `v_x` |
| `U_0=\mathrm e^{-iuK_0}` | `\mathsf U_0` | clean unitary, `mw-short` | `U_d` is reserved; `U_a` is the magnetic translation of the dictionary |
| `\Delta=(3-\sqrt3)/2` | `\Delta` | half-width of the clean gap at flux `1/3` (3A) | kept; `\Delta` is a pinching in the `cu` nodes and not reserved; local to `mw-weight`, `mw-short` and said so in their statements |
| `B`, `B_{\rm loc}`, `w`, `w'=w_{\rm loc}`, `\epsilon`, `\delta`, `b`, `p_b`, `p_{\rm u}`, `C_{\rm loc}`, `C_{\rm tail}`, `I_{\rm loc}`, `I_{\rm win}` | same | constants of the gap estimate and of 10A | kept; local to `mw-weight`; `\epsilon` is that of the row of `me-certificate` |
| `\mathcal L_W`, `\mathcal E_W`, `R_0(C,w)` | same | quantities of 5A used in `mw-obstruction` | kept; defined in `mk-test` |
| `Z` (set `\{0,\pi\}^2`, `mw-obstruction`; envelope `Z(x,y)`, `mw-wall`) | `Z` | two different local objects | kept, each local to its node |
| `\Phi` of the preprint (the function `(x_1+ix_2)/\lvert x_1+ix_2\rvert`), `\mathsf P_E`, `B_1(J)` (REVIEW58 section 2, `mw-wall` remark) | `\Theta`, `\mathsf P_E`, `\mathcal B_1(\mathsf J)` | the preprint's objects | `\Phi_t` is the channel, `J` is the hopping, `\mathsf P` the spectral projection |
| `\Phi_t^{\rm wall}`, `X`, `\psi`, `s'` (section 12) | same | averaged channel of the half-plane, multiplication by the first coordinate, packet, direction | kept; `X`, `s'`, `\psi` local to `mw-drift`, `mw-packet` |
| `K_{\rm f}`, `K_{\rm wall}` | same | Bloch fibre of `K_0`; restriction of `K` to the half-plane | kept (local) |
| `m'`, `r`, `C'`, `c'`, `p'`, `\nu'`, `\mathcal B` (11B) | same | exceptional intervals, their half-length, constants of the hypothetical correlator bound, total length of the window | kept; local to `mw-open`; `r` is not the rate envelope `r_\pm` |
| `L'`, `d_{\rm c}`, `D_u`, `W`, `W'`, `W''`, `S'` (10B) | same | local objects of the transfer step | kept; `L'` is a mass, `d_{\rm c}` the defect `1-\mathcal T(\mathsf P_{\rm pp})`, not `d=R+1` |
| `R_*`, `R_{\rm u}`, `R_0` | same | onset radii | kept; `R` is the dictionary's reserved radius, `R_*` etc. are onsets |
| `\lambda_g(\delta)` | same | `.9\delta/\sqrt{2\log(10000/\delta^{4/3})}` of `me-gap` | kept |
| `\lambda` without argument | `\lambda` | `\sigma/J` | allowed in `mw` (dictionary, "K_\phi, \lambda, u"); not the function `\lambda(\tau)` |

Reserved letters used by the report for a local object (listed for the dictionary): `d` appears only in the report's remark `d=R+1` and is not used in the nodes of this prefix; `C` (constants), `B` and `T` are not reserved.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 9A, determinant modulus (unnumbered) | mw-obstruction | (2); the plateau-tail bounds of the statement (1) |
| section 9A, steps 1 to 4 | mw-obstruction | steps `<1>1` to `<1>4`; step 3 has sub-steps `<2>1` to `<2>3` |
| (10.1) | mw-weight | (2) |
| (10.2) | mw-weight | (3) |
| (10.3) | mw-weight | (4) |
| (6.4) (windows, used in section 10) | mw-weight | (1) |
| section 10A steps 1 to 3 and the paragraph on escaping mass | mw-weight | steps `<1>1` to `<1>3` and `<1>4` (the last not in the statement) |
| (10.4) | mw-short | (1) |
| (10.5) | mw-short | (2) |
| the bound with `\sqrt{v_2}` (unnumbered) | mw-short | (3) |
| section 12A, step 1 | mw-drift | steps `<1>1` to `<1>4` (the division is the transcriber's); the mean displacement is (1) |
| section 12B, steps 1 to 4 | mw-wall | steps `<1>1` to `<1>4` |
| section 12, "Rung 3 target, CONJECTURE", the display | mw-packet | (1) |
| section 11B, the conditional tail bound (unnumbered) | mw-open | remark "Conditional reduction of 11B", unnumbered |
| section 11A, 11C | mw-open | remarks "Checks and reproduction", "Opinion, not recorded" |
