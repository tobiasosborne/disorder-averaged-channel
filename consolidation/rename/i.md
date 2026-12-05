# Rename table for prefix i (REPORT18, referee REVIEW18)

REPORT18 treats several interacting particles on a lattice (the model is fixed in `i-multiplet`), not the one-particle
model of the dictionary. Its notation table (section 2) says that `J, sigma, h, ell, tau` are unchanged. The letters
below are used in the node files with the meanings given in the first table; every letter not listed keeps the report's
meaning and is defined in the statement of the node that uses it (for example `a`, `b`, `c`, `g`, `j`, `k`, `m`, `n`,
`q`, `s`, `w`, `z`, `D`, `K`, `L`, `N`, `W`, `\Delta`, `\Gamma`, `\delta`, `\epsilon`, `\eta_c`, `\omega_i`, `\nu`, `E_p`, `E_o`,
`B_0`, `K_b`, `C_b`, `D_b`, `c_\ast`, `G_\ast`, `d_\ast`, `A_\ast`, `\mu_\ast`, `h_\ast`).
The H of these nodes is the many-particle Hamiltonian of `i-multiplet`, not `H=-JA+\sigma\,\mathrm{diag}(v)` of the
dictionary; `\kappa=U/J` (without argument) is a coupling, as the dictionary already records for `x-pl-planb` and `x-pl-ko`
(the reserved `\kappa(\tau)` has an argument); `f(c)=e^{-c^2/4}/(2\sqrt\pi)` is the `N(0,2)` density (the dictionary's
`f_d` has a subscript and is not used here). `p_t`, `\bar p_T`, `\Pi` are extended to `p_T(Y|X)`, `\Pi_{YX}` between
configurations (`i-multiplet`).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `P` (projection onto the specified configurations), `Q=1-P` | `\mathcal P`, `\mathcal Q` | span of the `m` configuration vectors and its complement | `P_R` is the escape probability and `\Sp` the spectral projection |
| `R` (diagonal inverse in (6)) | `\mathcal R` | diagonal matrix with entries `(E_C-E_X)^{-1}` | `R=d-1` is reserved; the report itself notes it as a temporary departure |
| `p_i` (differences of two configuration energies; also `p_i=\pm h^s` in the charts) | `\zeta_i` | the denominators of the first-hop list; chart variable | `p_i` is the pivot of the dictionary (and `p_t` the population) |
| `V` (set of configurations in the box) | `\mathcal C_L` | configurations wholly inside the box `\mathcal B_L` | `V_d` is the excursion volume |
| `V=QBQ` (operator in (6)); `V=-\sum_{k\in\mathcal B}T_k` (section 9) | `\mathcal V` | the operator `\mathcal Q B\mathcal Q`; the deleted hopping | same letter as the set; `V_d` reserved |
| `S` (set of occupied sites in the lemma) | `\mathcal S` | sites occupied in at least one of the `m` vectors | `S(a)` is the damping strength in section 9; one meaning per symbol |
| `e` (quasimode distance, `\|z_i-w_i\|\le e`) | `\varepsilon` | quasimode error | `e` is Euler's number (`\ee`) in several nodes; section 8 has `\epsilon>0` (kept) |
| rank `r` of a family of rows (section 4 step 2) | `\mathsf r` | rank | `r` is the quasimode residual in (6), (7) |
| `T_j=\Gamma_j+\Gamma_j^\ast` (bond hopping) | `\Xi_j` | hermitian hopping on bond `j` | `T` is the window; REPORT18 writes `T_j` |
| `\mathcal B` (bonds meeting the active bond), `F`, `V` of section 9 | `\mathfrak B`, `\mathcal F`, `\mathcal V` | set of bonds; the dressing operator; the deleted hopping | `B` is the hopping part, `F` and `V_d` are reserved |
| `n` (number of sites within `L_c` of `i`) | `n_c` | number of chain sites within `L_c` of the site | `n` is the chain length in the statement |
| `\sigma_i^\pm` (spin ladder operators) | `\mathsf s_i^\pm` | `n_i=\mathsf s_i^+\mathsf s_i^-` | `\sigma` is the disorder strength |
| `M_c=\{0,2\}` | `C_{\mathrm c}` | the common neighbour of `X` and `Y` | `M` is reserved (`M=1/\sqrt{2\pi}`) |
| `\Phi` (standard normal cdf, in the review's check of the literature moment) | `\Phi_{\mathrm N}` | normal distribution function | `\Phi_t` is the channel |
| `\lambda` (disorder strength of Aizenman-Warzel, `=1/h`) | `\lambda_{\mathrm{AW}}` | their coupling constant | `\lambda(\tau)` is reserved; the recurrence constants `a,A,p,\nu` of REVIEW18 section 1 are written `a_{\mathrm{AW}},A_{\mathrm{AW}},p_{\mathrm{AW}},\nu_{\mathrm{AW}}` as the review does (`A_{\mathrm{AW}}` etc.) |
| `R_u` (bound on `|U|/\sigma`, REVIEW18 section 1) | `u_{\max}` | bound on `|u|` | `R` reserved |
| `\mathrm{sup}`-correlator `A_\ast e^{-\mu_\ast d_{\mathrm H}}` | same | Input (L) | `A` is the adjacency; subscripted star kept |
| marks of the block in the one-sided bound (section 11 step 1, "squared block mark") | `\theta_j=\langle Y,w_j\rangle\langle w_j,X\rangle` | mark of `X,Y` in the eigenvector `w_j` of `K` | the dictionary's `b_j` is the mark in the one-particle problem; plain `b` here is `b=2DNh` (kept, as the report) |
| `v` (a unit vector of the span of the configurations, section 11 step 1) | `\varphi`, `\widehat\varphi` | unit vector of `\mathcal P` and its replacement | `v` is the disorder; `\xi` (first transcription) is reserved |
| integer rows of the Gaussian field (section 4 step 2, unnamed) | `\beta_j` | the rows `\beta_1,\dots,\beta_{\mathsf r}` | `a` is the window `a=JT` in the same node |
| `K` in `(1.6)` of Aizenman-Warzel (`E_0=1`, `K=e^{1/2}`) | `K_{\mathrm{AW}}` | their constant | `K` is the matrix of the comparison lemma |
| `\alpha_t(\cdot)` (Heisenberg evolution) | `\alpha_t(A)=e^{itH}Ae^{-itH}` | automorphism | kept; `\alpha` is also the exponent of `u=\gamma h^\alpha`, in other nodes only |
| `X,Y,C` (occupation vectors), `I(C)`, `E_C`, `D_v`, `B`, `b=2DNh`, `W=e^{-itH}`, `u=U/\sigma`, `a=JT` or `a=J|t|` | same | as in `i-multiplet` | kept |
| `\mathcal D` (physical diagonal divided by `J`), `\Gamma_j=\sigma_l^+\sigma_r^-` and `\Omega_j` | `\mathcal D`, `\Gamma_j=\mathsf s_l^+\mathsf s_r^-`, `\Omega_j` | commutator calculus of `i-memory`, `i-channel` | kept (apart from `\sigma`) |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 2 (notation, models, statistics), section 3 Input (L) | `i-multiplet` | setting, part (a) (no number) |
| section 3 comparison lemma, (1), (2), (3) | `i-multiplet` | (1), (2), (3) |
| section 4, (4), (5), (6), (7) | `i-multiplet` | (4), (5), (6), (7) |
| section 11, one-sided plateau bound, step 1 | `i-multiplet` | (8) |
| section 5, (8), steps 1-7 | `i-pair` | (1) [=(8)] |
| section 6 (hard-core case), (9), steps 1-3 | `i-hop` | (1) [=(9)] |
| section 11, one-sided steps 1-2, the displayed return-loss bound | `i-hop` | (2) |
| section 6 (bosons), (10), (11), steps 1-4, spectator extension | `i-boson` | (1) [=(10)], (2) [=(11)] |
| section 7, (12), steps 1-2 | `i-resonance` | (1) [=(12)] |
| section 8, (13), steps 1-2 | `i-memory` | (1) [=(13)] |
| section 9, (14), (15), (16) | `i-channel` | (1) [=(14)], (2) [=(15)], (3) [=(16)] |
| section 9, (17), (18), (19) | `i-channel` | (4) [=(17)], (5) [=(18)], (6) [=(19)] |
| section 9 corollary, (19a) | `i-channel` | (7) [=(19a)] |
| section 10, (20), steps 1-3 | `i-disjoint` | (1) [=(20)] |
| section 11, (21), steps 1-2 of the first statement | `i-disjoint` | (2) [=(21)] |
| sections 12, 13, 14 (checks, what failed, what to do next) | remarks of `i-pair`, `i-boson`, `i-memory`, `i-channel`, `i-disjoint` | none numbered |

The numbered steps of REPORT18 keep their numbers inside the nodes that hold them, except in `i-multiplet`,
`i-channel` and `i-disjoint` where the node steps are numbered consecutively (the proof of `i-multiplet` has nine
steps, collecting sections 3 and 4 and the first step of section 11; `i-channel` has an added first step for the
range of `S`). The autocorrelation corollary of section 9 is in `i-channel`, not in `i-memory` (see the Reading remark
of `i-memory`).
