# Rename table for prefix m (REPORT13, referee REVIEW13)

REPORT13 works in `sigma`-units (energies divided by `\sigma`, the operator is `\widetilde H=\operatorname{diag}(v)-hA`),
with physical time `T` (REPORT13 section 2: "I retain physical `T`, energies in units of `\sigma`"); each node says so in its
`\units`. The launch site `o` is written `0` as index in the formulas of the bare path (as in prefix `b`); each node says
that index `0` denotes the site `o`. REPORT13 section 2 lists its local notation in a table (`L`, `C`, `Z`, `p(y)`, `z(y)`,
`s_i`, `v`, `W`, `D`, `I`, `H_d`); each line is decided below. Other letters local to one node (`a`, `b`, `c`, `e`, `j`,
`k`, `m`, `n`, `r`, `s`, `u`, `x`, `y`, `\varepsilon`, `\eta`, `\alpha`, `\theta`, `\mu`, `\nu`, `\pi_i`, `A_1`, `K`, `N`,
`X`, `Y`) keep the report's meaning inside the node, which defines them in its statement.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `L=\log\ell`, `C=10^{300}`, `L\ge10^{10}` | `L`, `C`, kept | logarithm of `\ell`; common error constant; onset | the report says "Patch radius is written out"; the radius `L` of `b-criteria` (b) and `b-soft` does not occur in the nodes of prefix `m` (the patch radius is written `100(d+1)`); each node that uses `L=\log\ell` says so in its notation sentence (audit of campaign 3, `consolidation/audit/m.md`) |
| `Z=K_0(h^2)` | `Z` (`=Z_h`) | soft step width | dictionary name `Z_h`; the subscript is dropped inside a node of prefix `m` after saying `Z=Z_h` |
| `p(y)=\ee^{-z(y)}/Z` | `\psi(y)=\ee^{-\varphi(y)}/Z` | the soft step density | `p_t` is the population; `\psi_h(y)` is the name of the same density in `g-path` (b) |
| `p_m` | `\psi^{*m}` | `m`-fold convolution of `\psi` | same |
| `z(y)=h^2\cosh(2y)` | `\varphi(y)=h^2\cosh(2y)` | the soft exponent | `z` and `z_T` are scaled log times, `F(z)` |
| `z_T=\log(JT)` | `z_T` | log time | kept |
| `s_i=\sum_{j\le i}y_j` | `\varsigma_i` | bare log-amplitudes (partial sums) | `S_i` is the dictionary's height and `s` is `s_{\rm path}`; follows prefix `b` (`\varsigma_i`) |
| `v=s_d` (endpoint displacement) | `\upsilon=\varsigma_d` | endpoint displacement | `v` is the disorder (`v_x`) |
| `W=\ee^v/\sum_{i=0}^d\ee^{2s_i}`, `W_i` | `\mathcal W`, `\mathcal W_i` | bare absolute endpoint product, and its value after rotation to start at `i` | `W` is the width of the uniform law in `bench/`; prefix `b` writes `\mathcal W` for the same weight |
| `a=\ee^{2v}` (section 3 step 2) | `\mathsf a=\ee^{2\upsilon}` | ratio of the two terminal weights | `a` is used in other nodes of the prefix for other quantities |
| `P_i=\sum_{j<i}\pi_j` | `\Lambda_i` | partial sum of the cut weights | `P` is the escape letter |
| `t` in "`[P_i,P_i+\pi_i]`", "`1+(a-1)t`" (step 2) | `\vartheta` | integration variable on `[0,1]` | `t` is time |
| `g(v)=v/\sinh v` | `\mathsf g(\upsilon)=\upsilon/\sinh\upsilon` | integrable envelope of the cut weights | `g` is the endpoint coupling |
| `P` (projection subtracting the mean, section 3 step 3) | `\mathcal P_0` | orthogonal projection of `\R^{d+1}` onto the vectors of mean zero | `P` is the escape letter and `\Sp` the spectral projection |
| `t=20(1-\alpha)/Z` (singleton mass, step 4) | `\beta_1=20(1-\alpha)/Z` | mass of a singleton defect relative to `Z` | `t` is time |
| `q=110L/Z` (block factor, step 4) | `\beta_2=110L/Z` | log measure of a defect run of length `j` relative to `Z^j` is at most `\beta_2^j` | `q` is the dictionary's `q=S_n` |
| `b` in "`b=hq=b_A+b_0`" (step 4) and `b=10^4L` (section 4 step 2) | `\mathbf b=hq=\mathbf b_A+\mathbf b_0` for the vector; `b=10^4L` for the tolerance | vector of scaled bare potentials; tolerance | `b` is the mark of a level; the vector is bold, the tolerance is the report's `b` |
| `q_i=(w_i-E)/h` ("`|hq_i|\le2K`") | `q_i` | scaled bare potentials of `b-soft` | kept (subscripted; as in prefix `b`) |
| `W_*`, `\eta_*` etc. of section 7 | `\omega_*`, `\eta_*` | `\omega_*=p_*\ell` | `W` clash; follows prefix `b` (`\omega=p\ell`) |
| `a=\ee^{-\sqrt\ell}` (section 7) | `\alpha_0=\ee^{-\sqrt\ell}` | detuning threshold | follows prefix `a` (`\alpha_0`); `a` is used for `1/(8\ell)` in section 6 |
| `t_*=\eta_*+16h^2/a` (section 7) | `\zeta_*=\eta_*+16h^2/\alpha_0` | bound on the Schur shift | `t` is time; follows prefix `b` (`\zeta_\ast`) |
| `l_*=100(d+R_*+1)`, `l`, `N_l`, `K_l` (section 7) | `\varkappa_*`, `\varkappa`, `N_\varkappa`, `K_\varkappa` | patch radii and their derived sizes | `l_x` is a residence time and `\ell` is reserved; `\varkappa` is the radius letter of prefix `b` |
| `R_*=\lceil100p_*\rceil` | `R_*` | strip half-width | kept (subscripted; as `R_0` in prefix `a`) |
| `S=\sigma T` (section 7, (7a)) | `\mathsf S=\sigma T` | dimensionless time | `S_i` is the dictionary's height |
| `H_d` | `\mathsf H_d` | distribution function of twice the range of the heights `\varsigma_0,\dots,\varsigma_d` under the reweighted soft law | `H` is the Hamiltonian |
| `H_*=\min(u,(u+1)/2)` (section 7) | `\vartheta_*=\min(u,(u+1)/2)` | right end of the interval of `t-kernel` | `H` is the Hamiltonian |
| `G(z)` (limiting fraction, section 7 step 4) | `\Omega(z)` | limit of the normalised Abel populations | `G` is the resolvent |
| `R_i(z)` (column resolvent, section 7 step 3) | `\mathcal R_i(z)` | resolvent of the columns `i,i+1,\dots` compressed to column `i` | `R` is the square radius |
| `P=` total patch plateau (section 5 step 6) | `\Pi_{\rm patch}` | total plateau of the patch | `P` is the escape letter; the plateau is `\Pi` |
| `e_i` (row-by-row congruence errors, section 5 step 3) | `\delta_i` | surviving error coefficient at row `i`, in units `h^{\abs{i-j}}` | `e_j` is the defect of a marked level (`b-criteria`) |
| `A`, `B` (section 5 step 6, REVIEW13 repair) | `A_0=2\cdot10^{210}L^{34}/\ell`, `B_0=\sqrt{4(d+1)10^{220}/(\ell L^{10})}+\sqrt{10N\ell^{-100}}` | the two coefficients of the inequality for `X` | `A` is the adjacency matrix; names are those of the referee's repair |
| `B_0=\sqrt{N\beta_0}` (section 6 step 5, short window) | `B_\flat=\sqrt{N\beta_0}` | same role on the short window | clash with `B_0` above inside one section |
| `x=h^2` (section 6 step 5) | `\zeta=h^2` | argument of the Bessel functions | `x` is a landing; `g-path` writes `\zeta=h^2` |
| `b\le\ell` (section 4 step 1, expected number of vertices near the maximum) | `b'` | allowance in `m-geometry` (a) | `b=10^4L` is the tolerance of section 4 step 2 |
| `r` in "`r=\ell\sqrt d\,m^{-1/4}`" (section 6 sub-step 2.2) and `r=\ell-\log(4M\ell)+\dots` (referee, section 7 step 1) | `r` | scale | kept |
| `x=(\log\ell)^{1/1000}`, `u=x/1000` (section 7) | `x`, `u`, kept | fixed-disorder parameters | in `m-fixed` only; `x` there is not a site and `u` is not a time |
| `\tau'=\log(h/\eta')/\ell` (section 7 step 2) | `\tau'` | Abel width parameter | kept: it is the `t`-convention of `\tau` (width `\eta=h\ee^{-\tau\ell}`, see the dictionary) |
| `JT_d=d\ee^{u\ell}` | kept | the time of `m-fixed` | the report writes it so |
| `\Pr` | `\Prob` | probability | macro |
| `\mathbb E` | `\E` | expectation | macro |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| section 2, display (1) | `m-joint` | (1) |
| section 2, display (2) | `m-joint` | (2) |
| section 2, display (3) | `m-joint` (statement, part (h)) and `m-soft` | (3) in `m-joint`; (2) in `m-soft` part (c) |
| section 3, steps 1 to 6 (no display) | `m-soft` | steps `\langle1\rangle1` to `\langle1\rangle6`; the bounds of step 2 are `m-soft` (1); the mass bound of step 5 is `m-soft` (3) |
| section 4, display (4) | `m-geometry` | (1) |
| section 4, display (5) | `m-geometry` | (2) |
| section 5, display of `c_E` (step 1) | `m-marks` | (1) |
| section 5, display of `\E|w_i|^s` (step 1) | `m-marks` | (2) |
| section 5, display of `e_{i+1}` (step 3) | `m-marks` | (3) |
| section 2, display (1) as used in section 5 (plateau error) | `m-marks` | (4) |
| section 5, display (6) (step 5) | `m-marks` | (5) |
| section 5, display of the mean defect (step 6, REVIEW13 repair) | `m-marks` | (6) |
| section 5, display of the inequality for `X` (step 6) | `m-marks`, statement (f) | inline, no number |
| section 6 step 5, display of `\abs{s^2_{\rm path}/(4\ell^2)-1/3}` | `m-criteria` | (1) |
| section 6 step 5, display of `\E_\nu e_j` on the short window (REVIEW13 section 3) | `m-criteria` | (2) |
| section 7, display of `D_-` | `m-fixed` | (1) |
| section 7, display (7) | `m-fixed` | (2) |
| section 7, display (7a) | `m-fixed` | (3) |
| section 7 step 3, display `R_i=(V_i-z-h^2R_{i+1})^{-1}` | `m-width` | (1) |
| section 7 step 3, display (8) | `m-width` | (2) |
| section 8, table | `m-numerics` | table |
| sections 9 and 10 | `m-open` | remark `Not refereed.` |
