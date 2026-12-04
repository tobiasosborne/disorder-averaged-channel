# Renaming table for REPORT9 (prefix w)

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `Q_d(T)` | `\bar Q_d(T)` | ordinary-window average of the half-plane population | dictionary writes the bar |
| `M(r)` (section 4.4) | `\Mend(r)` | endpoint matrix | dictionary name |
| `R` (section 4.5, projection `R=I-uu^t-P`) | `Y` | projection onto the remaining part of the spectrum | `R` reserved (`R=d-1`) |
| `P` (section 4.5, spectral projection of `H-E` on the interval around `\Delta`) | `\Sp_\Delta` | spectral projection of `H-E` on `[\Delta-\abs\Delta/2,\Delta+\abs\Delta/2]` | `P` clashes with the escape probability `P_R`; dictionary uses `\Sp` |
| `b=8\log\ell` (section 3.3) | `\beta` | cutoff for the endpoint log-amplitude | `b` is a mark or a base |
| `b=\abs{r_{i+1}}` (section 3.2) | `c` | modulus of the next ratio | `b` is a mark or a base |
| `b_\pm(h)` | `b_\pm(h)` | rate bases (kept) | dictionary uses `b` only for marks and `\base` |
| `A` (endpoint weight `e^{s_d}/\sum e^{2s_i}`, section 3.1) | `\mathcal A` | endpoint weight | `A` reserved (adjacency) |
| `A_k` (section 7.4) | `\mathcal A_k` | rotated endpoint weight | same |
| `A_h(\eta)` | `\mathcal A_h(\eta)` | `\E g^2/(\abs g+\eta+4h^2/\eta)^2` | same |
| `q=(r_1,1/r_1+r_2,\dots,1/r_d)` and `q_i` (section 3.1, 3.2, 7.3) | `\hat q`, `\hat q_i` | vector of detunings `h^{-1}(w_i-E)` | `q=S_n` in the dictionary |
| `u=\exp(-\ell^{1/4})` (section 1.4) | `\upsilon` | off-segment exclusion width | `u_j` are eigenvectors in the dictionary and in the same node |
| `l_d=-\log Q_d(\infty)` (section 8.1) | `\Lambda_d` | negative log plateau | `l_x` is a residence time in the dictionary |
| `D=\ell+\log4` (section 7.3) | `\Lambda` | truncation of the log-amplitudes | `D` is the sea block in the same node |
| `Z_h=\int_{-D}^{D}e^{-h^2\cosh2y}dy` (section 7.3) | `Z_h^{\rm tr}` | truncated step width | dictionary `Z_h=K_0(h^2)` is the full-line integral |
| `t=\eta+4h^2/\eta` (section 6.5) | `\varsigma` | resolution parameter | `t` reserved (time) |
| `t` in `E_1(8)=\int_8^\infty e^{-t}dt/t` and in `t=h^2e^{2y}/2` | `x` | dummy variable | `t` reserved |
| `t` in `\varphi_h(t)` and `t=u/\sqrt d` (section 7.5) | `\zeta` (with `u` kept as scaled variable) | Fourier variable | `t` reserved |
| `i_{\rm im}` (section 6.4, typo) | `\ii` | `\sqrt{-1}` | typo in the report, the formula is `I_i=I_{i-1}-\ii(\eta/h)u_i^2z_i` |
| `,qquad` (display (4), and `E A,qquad` in section 7.3) | `\qquad` | spacing | typo in the report |
| `H_{50}` etc. | kept | harmonic number | |
| `\gamma` (Euler constant) | kept | | not reserved (the Fermi energy `\gamma` is not used in this report) |
| `V_d(t)` (page one) | `V_d(\tau)` | excursion volume | dictionary argument letter |
| `c` (numerator of the Schur update, section 6.2) | `c'` | numerator in `G_{0x}=G'_{0x}+c'/(v_j-\zeta)` | `c=1/2-1/\sqrt\ell` in the same node |
| `b` (column of couplings, REVIEW9 section 6) | `\mathsf b` | coupling column to the deleted site | `b` is a mark or a base |
| `\beta=c-\zeta\alpha` (REVIEW9 section 6) | `\beta'` | referee's numerator constant | `\beta=8\log\ell` above |
| `\bar q` (REVIEW9 section 3) | `\bar{\hat q}` | mean of the `\hat q_i` | follows `q` |
| `B` (mass of selected marks, section 1.1; bound `3K/h`, section 3.2; interval `[-B,B]`, section 7.5) | `B` | local, defined where used | not reserved; each node defines it |
| `D` (sea block; scaling `D_i'`; `D_0=\log(2B)`) | `D`, `D_i'`, `D_0` | local, defined where used | not reserved |
| `K`, `K^{(0)}`, `K_{ij}` | kept | cutoff and Schur matrix | not reserved, local |
| `L`, `L_E` | kept | patch radius and congruence | local |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| page one, `U_d`, `k_d` | `w-window` | statement, no number |
| (1) | `w-window` | (1) |
| page one, `f_d(T)\to F`, `Q_d(\infty)\sim` | `w-window` | (2) |
| section 1.1 | `w-window` | step 1 |
| section 5.1 | `w-window` | steps 5, 6 |
| section 5.2 | `w-window` | step 7 |
| section 1.2 | `w-volume` | (1) |
| section 1.3 | `w-volume` | (2) |
| section 1.4 | `w-congruence` | part (a), step 1 |
| section 1.5, (3) | `w-congruence` | (1) |
| section 1.5, bound `100^dN[\dots]` | `w-congruence` | (2) |
| (4) | `w-congruence` | (3) |
| (5) | `w-congruence` | (4) |
| section 2.1, `e_0` | `w-congruence` | (5) |
| section 2.2, correction at `a,b` | `w-congruence` | (6) |
| section 2.6 | `w-congruence` | Check remark |
| section 3.1, exact density | `w-upper` | (1) |
| section 3.2, pair bound | `w-upper` | (2) |
| section 3.4, error bound | `w-upper` | (3) |
| section 4.3, flat pivot density | `w-retained` | (1) |
| section 4.3, plateau error | `w-retained` | (2) |
| section 4.4, `\Delta` bounds | `w-retained` | (3) |
| section 4.5, residual | `w-retained` | (4) |
| section 5.3 | `w-crossing` | (1) |
| (11) | `w-correction` | (1) |
| (12) | `w-correction` | (2) |
| section 7.3, energy integral | `w-correction` | (3) |
| section 7.3, restricted plateau | `w-correction` | (4) |
| section 7.4 | `w-correction` | (5) |
| section 7.5 | `w-correction` | (6) |
| (2) | `w-brackets` | (1) |
| (6) | `w-brackets` | (2) |
| (9), definition of `b_-` | `w-brackets` | (3) |
| section 6.6 | `w-brackets` | (4) |
| (7) | `w-brackets` | (5) |
| (8) | `w-brackets` | (6) |
| section 6.4, recurrence | `w-brackets` | (7) |
| section 6.4, `G^{\rm path}` bound | `w-brackets` | (8) |
| (9) | `w-brackets` | (9) |
| (10) | `w-gluing` | (1) |
| section 8.2, 8.3 | `w-gluing` | part (b) |
| next theorem and odds, 1 and 2 | `w-conjectures` | none |
