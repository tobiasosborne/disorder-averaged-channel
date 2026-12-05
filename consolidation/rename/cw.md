# Rename table for prefix cw (REPORT31, referee REVIEW31)

REPORT31 extends the ordinary-window theory (prefix `w`, `m`) from the square lattice to the hypercubic lattice `\mathbb Z^D`,
`D\ge3` fixed. It uses the dictionary, open boundary conditions, real eigenvectors and energies in `\sigma`-units, with physical
time `T` (REPORT31 section 2; `JT=h^{-\tau}`, `\sigma T=h^{-1-\tau}`). Every node of prefix `cw` says in its first sentence that it
concerns `\mathbb Z^D`, that `D` is the dimension, and that `b=2D` is the degree (the cube patch has `N=(80d+1)^D` sites). `b` with
no subscript is the degree; the marks are `b_j`, `b_k` with a label as subscript; the base of the strong-disorder plateau is
`\base`. REPORT31 section 2 has a table of local notation (`x`, `D_s, C, \mathcal L`, `J_d`, `\mathsf H_d`); each line is decided
below, together with the other letters of the report that clash with a reserved symbol or with another letter of the same node.
The reserved symbols `D` (not reserved, but the dimension here), `d`, `R`, `\ell`, `h`, `M`, `\rho`, `\tau`, `\xi`, `F`, `U_d`,
`V_d`, `k_d`, `C_d`, `B_d`, `Q_d`, `P_R` keep the dictionary meaning in every node of the prefix.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `x=\log\ell` | `L=\log\ell` | the logarithm of `\ell` | as in every node of prefix `m` (dictionary: "In the `m` nodes `L` stands for `\log\ell`, not for a radius"); each node of prefix `cw` says so in its statement. The patch radius `L_0=40d` of REPORT31 §4 step 6 is therefore written `m_0=40d` |
| `x\ge10^4(b+1)^2`, `x_*=10^{320}H_0^4` | `L\ge10^4(2D+1)^2`, `L_*=10^{320}H_0^4` | the onsets | `b+1=2D+1`; REVIEW31 §8 writes `10^4(2D+1)^2` |
| `D_s` (REPORT31 §2 table, §3, §5; `D` in `w-congruence` (c), `D_s` in REVIEW31b §4) | `\Omega` | sea block of `\widetilde H-E` (the sites of the patch off the axial segment); its inverse norm is bounded by `2/\mathsf u` (small window) or by `2h^{-1/4}` (proportional window, good sea (G1)); the sea is the patch minus the axial segment | `D` is the dimension and the dictionary's `\mathcal D_{xa}` is a gap measure; the sea block is not a dimension. "Good sea" and "chart" (as marks of the landing `de_1` with `\abs E\le H_0`, `\sum v_i^2\le H_0^2(d+1)` and a good sea) are the transcriber's names for conditions of REPORT31 §5 steps 3 and 4 (conditions (G1), (G2) of `cw-chart`) |
| `C` (segment-to-sea block) | `\mathsf C` | rectangular block, segment rows, sea columns | `C_d`, `C_d(\tau)` are reserved; the sans-serif letter is free |
| `\mathcal L` | `\mathcal L` | the total congruence | kept |
| `K^{(i)}`, `K_{ij}` (matrices of the elimination) | `\mathsf K^{(i)}`, `\mathsf K_{ij}` | successive segment matrices and their entries | the report writes `K=\ell^{.01}` for the energy and segment-field cutoff and also `K_{a,i+1}`; the cutoff keeps the plain `K`, the matrices are sans-serif |
| `K'=bh+\sqrt{2L_0\ell}` (REVIEW31b §6: `K'=bh+\sqrt{80d\ell}`) | `K_1=bh+\sqrt{2m_0\ell}` (`=bh+\sqrt{80d\ell}`) | cutoff of `cu-diamond` (e) at radius `m_0=40d` | the report's `K'` and the radius `L` of `cu-diamond` (e) (`L_0=40d` in REPORT31, `L=40d` in REVIEW31b §6) are written `K_1` and `m_0` in every place of the prefix, remarks included (`L` is `\log\ell` here); `cu-diamond`'s own `L`, `K'` appear only as "its radius" |
| `u=\exp(-\ell^{1/4})` | `\mathsf u=\exp(-\ell^{1/4})` | sea-detuning cutoff | `u_j` are eigenvectors; `\upsilon` is the endpoint sum of the `m` nodes |
| `A_b=2\ee b`, `A_s=(4b)^2` | `\mathcal A_b`, `\mathcal A_s` | path-count constants | `A` is the adjacency matrix. `A_0`, `A_1` of REPORT31 §7 keep their names as in `m-soft` and `m-marks` |
| `r_b=A_bh\ell` | `\omega_b=\mathcal A_bh\ell` | ratio of the path-count series | `r_\pm` are the rate envelopes and `r` is the endpoint ratio |
| `s_i` (link scalings of the elimination), `s_*=\lvert g_0(r+1/r)\rvert` | `\mathsf s_i`, `\mathfrak s_\ast` | the scalings and the endpoint singular value | `s=1-1/\ell` and `s=7/8` are exponents of fractional moments; `\varsigma_i` are the partial sums |
| `p=100(D+2)` | `\varpi=100(D+2)` | exponent of the nonchart loss | `p_t` is the population, `p=(\sqrt\pi/2)h` is in `d-plateau` |
| `t_*=h^d\ell^{d-1}` | `\Theta_d=h^d\ell^{d-1}` | the leading monomial | `t_i` is a pivot exponent (reserved); `\Theta_m=h^m\ell^{m-1}` is the name of `cu-fixed-distance` |
| `b_0=24\log x` | `\beta_1=24\log L` | cutoff on `\lvert\upsilon\rvert` in the small-product estimate | `b_0` would read as a mark |
| `\beta=8x` | `\beta=8L` | cutoff of the internal heights in `w-upper` | kept (local, cw-patch step 8) |
| `v` (endpoint sum `\varsigma_d` of §7) | `\upsilon` | the endpoint sum of the soft steps | as in `m-soft`; `v_x` is the potential |
| `X=\E S_b^2/\Pi` | `X` | normalised second moment of the absolute row sum | local to `cw-proportional` step 6 |
| `S_b=\sum_k\lvert b_k\rvert` | `\mathsf S_b` | absolute mark sum | `S` is the population |
| `S_B`, `S_{\rm all}`, `S_{\rm nc}`, `S_{\rm discarded}` | `\mathsf S_B`, `\mathsf S_{\rm all}`, `\mathsf S_{\rm nc}`, `\mathsf S_{\rm disc}` | absolute mark sums of label sets | same |
| `J_d`, `\mathsf H_d` | `J_d`, `\mathsf H_d` | the finite soft reference `(2MhZ)^dI/\sqrt{d+1}` (the product `DI` of `m-soft`, where `D` is a local factor and not the dimension) and the CDF of twice the range | kept; defined in the statements that use them |
| `Z=K_0(h^2)`, `\psi`, `I`, `\mathcal W`, `\varsigma_i` | same | scalar soft quantities of `m-soft` | kept |
| `H_0=100(b+1)` | `H_0=100(2D+1)` | energy and segment scale of the chart | local; `H` is the Hamiltonian elsewhere, `H_0` here is a number, said in the statement |
| `c(D)` | `c(D)` | the proportional constant `1/(1000H_0^2)` | kept |
| `\mathbf 1`, `\boldsymbol 1` | `\one` | indicator | macro |
| `\mathbb E`, `\mathbb P` | `\E`, `\Prob` | expectation, probability | macros |
| `\operatorname{sinc}` | `\sinc` | `\sin v/v` | macro |
| `\Pi_{\rm axial}` | `\Pi^{\mathsf B}_{de_1,o}` | plateau of the nearest axial site `de_1` in the cube patch `\mathsf B` | dictionary `\Pi_{xo}`; the superscript says patch |
| `S(\infty)`, `\bar S(T)` | `S(\infty)`, `\bar S(T)` | plateau and ordinary average of `S=Q_d` or `P_{d-1}` | dictionary `Q_d(\infty)`, `\bar Q_d(T)`, `P_R(\infty)`, `\bar P_R(T)` |
| `a` (`a=1` or `a=2D`) | `a` | number of nearest axial landings | kept, local to the node; `a_0,a_1` (endpoint amplitudes in cw-patch) are written `\alpha_0,\alpha_1` |
| `e_i`, `c_j`, `e_0` | `e_i`, `c_j`, `e_0` | weighted error coefficients and shear multipliers; `e_0` is also the coefficient of display (2) of `cw-patch` and the initial coefficient `h^{3/2}\mathcal A_s^d` of `cw-chart` step 5 | local to `cw-patch` (steps 3, 4) and `cw-chart` (step 5); one letter in each node (no sans-serif `e`) |
| `\mathsf M(r)` | `\Mend(r)` | endpoint matrix | dictionary macro |
| `H_{\rm path}(w)` | `H_{\mathrm{path}}(w)` | tridiagonal matrix on the segment | dictionary |
| `\mu_g`, `R_y`, `\eta_0` | `\mu_g`, `R_y`, `\eta_0` | chart mass on regular shapes, scalar range, error `10^{208}L^2/\ell` | local to `cw-proportional` |
| `\Delta` (signed companion gap) | `\Delta` | the signed gap of the companion | local to `cw-patch` step 11; the site pinching is not used in this prefix |
| `\Pi` in `\Pi/J_d` | `\Pi_{\rm ax}` | the full axial patch plateau of §7 | `\Pi` is reserved as the plateau kernel; the subscript says which |
| the cube `\{\lvert x\rvert_\infty\le40d\}` | `\mathsf B` (patch), `\Pi^{\mathsf B}_{xo}` | the launch-centred induced cube and the plateau of `x` in it | `B_{ki}` and `B_d` are reserved; the sans-serif letter is the patch |
| the retained set of marks | `\mathcal R` (complement `\mathcal R^{\rm c}`) | the explicit set of `cw-patch` step ⟨2⟩3 | local to `cw-patch` and `cw-window` |
| label set `B` of REPORT31 §6 | `\mathcal B` | a set of marks at one landing; `\mathsf S_{\mathcal B}`, `\mu(\mathcal B)`, rank `r_{\mathcal B}` | `B` is reserved (`B_d`) |
| ordinary row, integrated row | `\varrho_j`, `\Xi_{\mathcal R}(\tau)` | `\varrho_j=\sum_k(b_k/b_j)\sinc(\sigma T(E_k-E_j))`, `\Xi_{\mathcal R}=\E\sum_{j\in\mathcal R}b_j^2\varrho_j` | the report gives them no symbol |
| `\mathsf g(\upsilon)=\upsilon/\sinh\upsilon` | `\mathsf g` | the cyclic envelope of `m-soft` | kept from `m-soft` |
| `\varepsilon=x^{-32}` | `\varepsilon=L^{-32}` | small-product cutoff of `cw-proportional` step 5 | defined where used; `\varepsilon` is also a small positive number in `cw-window` step ⟨1⟩4 |
| `R_y` | `R_y` | the scalar height range of the log-walk, `cw-proportional` | `R` with `R=d-1` is reserved; the subscript `y` marks the scalar range, as in the report; a departure from the dictionary, said here |

Other letters local to one node (`E`, `g`, `g_0`, `j`, `k`, `m`, `n`, `N`, `q`, `r`, `t_i`, `S_i`, `B_{ki}` (pivot coordinates of the
dictionary), `\delta`, `\varepsilon`, `\eta`, `\theta`, `\phi`, `\theta` (as the endpoint direction `(1,r)/\sqrt{1+r^2}`), `z`, `W`,
`G`, `P`, `Y`, `y_i`, `z_T`, `a'`, `b'`) keep the report's meaning inside the node that defines them in its statement or proof. In
`cw-patch` the letter `P` in the proof of step 12 is an orthogonal projection (not the escape `P_R`); `\Pi_{xo}` is written with the
superscript `\mathsf B` when it is the plateau of a patch.

## Displays

| report display or section | node id | node display number |
|---|---|---|
| §3 statement, steps ⟨1⟩1 to ⟨1⟩7, displays (3), (4) | `cw-patch` | (1) is REPORT31 (3), (2) is REPORT31 (4); steps ⟨1⟩1 to ⟨1⟩7 are REPORT31 §3 steps ⟨1⟩1 to ⟨1⟩7; part (c) is the §3 statement |
| §4 steps ⟨1⟩1 to ⟨1⟩5 and ⟨2⟩1 | `cw-patch` | steps ⟨1⟩8 to ⟨1⟩12 (⟨1⟩12 has sub-steps ⟨2⟩1 to ⟨2⟩3; ⟨2⟩3 is the report's ⟨2⟩1); summary item 1 is parts (a), (b) |
| §4 steps ⟨1⟩6 to ⟨1⟩8, summary item 2, display (1) | `cw-window` | steps ⟨1⟩1 (report step 6), ⟨1⟩2 (step 7, sub-steps ⟨2⟩1–⟨2⟩5), ⟨1⟩3 and ⟨1⟩4 (the report's step 8 split in two); (1) is REPORT31 (1) |
| §8, REVIEW31 §8 statement 4 | `cw-window` | remark *Fixed-distance layer* (no node) |
| §5 statement, steps ⟨1⟩1 to ⟨1⟩6, display (5) | `cw-chart` | steps ⟨1⟩1 to ⟨1⟩6 are REPORT31 §5 steps 1 to 6; (1) is REPORT31 (5) |
| §6 statement, steps ⟨1⟩1, ⟨1⟩2 | `cw-chart` | steps ⟨1⟩7, ⟨1⟩8; statement part (c) |
| §7 steps ⟨1⟩1 to ⟨1⟩8, displays (2), (6), summary item 3 | `cw-proportional` | steps ⟨1⟩1 to ⟨1⟩8 are REPORT31 §7 steps 1 to 8; (1) is REPORT31 (2); (2) is REPORT31 (6); step ⟨1⟩5 is REVIEW31b §2 steps ⟨1⟩1–⟨1⟩5 (sub-steps ⟨2⟩1–⟨2⟩5) |
| §10, §11, REVIEW31 §1 last sentence, §8 "Novelty and boundaries" | `cw-open` | none numbered |

REVIEW31b (second referee) changes: step ⟨1⟩5 of `cw-proportional` (run-local domination), the qualification of `cw-chart` (a), the unit-detuning qualification of the coefficient 2(D−1) in `cw-patch`, and the time range and ranges of the planar inputs in `cw-window` and `cw-proportional`.
