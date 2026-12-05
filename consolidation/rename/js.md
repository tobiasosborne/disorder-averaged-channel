# Rename table for prefix js (REPORT36, referee REVIEW36)

REPORT36 works in `sigma`-units (`\widetilde H=\operatorname{diag}(v)-hA`; its section 2 says so) with the notation of `r`, `sr` and
`jc` (rename tables `r.md`, `sr.md`, `jc.md`), which is kept for every shared symbol. REPORT36's own table of departures (its
section 2) is decided below. Letters that are not reserved and are not listed keep the report's meaning inside each node; each node
defines them in its statement. The report numbers its summary items 1 to 8 (NODEMAP cites items 3 to 8 as 4 to 8 and 10 for some rows; the
node `provenance` lines use the numbers of the report's own summary).

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `L=\log\ell` (sections 3, 4; REVIEW36 sections 1, 2, 9) | `\varsigma=\log\ell` | logarithm of `\ell` | `L` is a radius, a side or the log-moment `L_n=-\log Q_n` elsewhere; as `jc`, `r`, `sr` (`\varsigma`) |
| `H_*=(4.8/\delta)(2m+3)^2e^{\theta(m+1)}` (3.4), REVIEW36 section 9 item 1 | `\Upsilon_\ast` | bound of the weighted susceptibility | `H` is the Hamiltonian; as `jc-enclosure`, `r-upper` (`\Upsilon_\ast`). The number differs from that of `jc-enclosure` (`4.8/\delta` here) |
| `H(y_m)=\int_{|w|\le\ell}\rho(w)|w-E-h/r_m|^{-s}\,dw` (section 3 step 2) | `\mathcal J(y_m)` | terminal scalar integral | `H` is the Hamiltonian. Local to `js-enclosure` |
| `s_0=1-\ell^{-2}`, `\delta=12\ell^{-3/2}`, `s=1-\delta` | `s_0`, `\delta`, `s` | old block exponent, deficit, new exponent | kept. `s` here is `1-\delta`, not the `s=1-\ell^{-2}` of `jc-enclosure` and `sr-window`; that number is `s_0`. `\delta` is not the `\delta=8\varsigma/\ell` of `sr-window`. Each node defines them in its statement |
| `\theta=-\log b_*-41L/[40(m+2)]`, `\theta_+=-\log b_*+9L/\ell`, `m=\lfloor\ell/40\rfloor`, `b_*` | `\theta`, `\theta_+`, `m`, `\base` | the enclosure | kept (`b_*` is `\base`). `\theta_+` is not the `\theta_0` of `jc-enclosure` (`12\varsigma/\ell`); the letter is kept as in the report and the referee |
| `C`, `B`, `\vartheta` (section 2) | `C`, `B`, `\vartheta` | finite-distance constant; exterior-energy prefactor and exponent of `sr-window` (a) | kept; `C` is the constant of (1) of `js-enclosure` (it is not `C_\ast` of `jc-enclosure`) |
| `j=\lfloor\ell/(100L)\rfloor` (3.5 and `sr-window`) | `j=\lfloor\ell/(100\varsigma)\rfloor` | radius of the exterior-energy block | as `sr-window`; not the `j` of `jc-enclosure` (`j_1`) |
| `D=\log(4\ell/h)`, `g_f` (section 3 steps 2, 3) | `D`, `g_{\rm f}` | image cutoff of the terminal log; free coordinate bound | kept; `D` is `\ell+\varsigma+\log4` (REVIEW36 section 1 step 3). `D` is a deleted graph in `jc-coupling`; the two nodes do not meet in a proof. As `jc-window` |
| `T_j` (section 3 step 1) | `T_j` | clipped diamond-square | kept (`T` with a subscript is not the window) |
| `G`, `G^{\rm in}`, `G^\Omega`, `G^{\rm out}` | same | resolvents of the inner, ambient and outer blocks | kept; `u,u',w,w'` are sites |
| `\epsilon` (REVIEW36 section 9 item 3) and `t` (report (5.1), section 5 step 4) | `\epsilon` | threshold of the two tails | `t` without subscript is reserved (time); the referee writes `\epsilon`. The report's `t` is `\epsilon` in the node |
| `A_{\rm rat}` | `\mathsf A_{\rm rat}` | ratio of maximal monomial coefficients | `A` is the adjacency matrix (reserved); as `jc` (`\mathsf A`) |
| `c(P)`, `c(D_p)` | `\mathsf c(\mathcal P)`, `\mathsf c(\mathfrak d_0)` | largest absolute monomial coefficient | `c_-` is a constant of `r-floor`; the sans-serif letter marks the functional |
| `P=\det(X+\beta_0\mathbf 1^T)`, `D_p=\det X` | `\mathcal P`, `\mathfrak d_0` | numerator and denominator of `g/h` | as `jc` (`P` is the escape probability, `D` a deleted graph) |
| `\beta_0` (section 5) | `\beta_0` | reduced second-port source | kept (as `jc`) |
| `W`, `m_e`, `H_e` (5.3) | `W_{\rm mark}`, `m_e`, `\mathsf H_e` | capped mark, its conditional mean and conditional essential supremum | `W` is the width in the strip nodes (`jc-criterion`); `W_{\rm mark}` as `jc-coupling`. `H` is the Hamiltonian, so `\mathsf H_e`. `m_e` is kept (the integer `m` of `js-enclosure` does not meet it) |
| `\mathbb P_e,\mathbb E_e,{\rm ess\,sup}_e` | `\Prob_e`, `\E_e`, `\operatorname{ess\,sup}_e` | conditional law, expectation, essential supremum over the fresh potentials | macros |
| `d\lambda` (5.5) | `\dd\lambda` | joint measure of energy, seam row and exterior Gaussians | kept; the measure is described in the statement of `js-criterion` |
| `c,d'` (vectors of hopping entries, section 6 step 1) | `\mathbf c_i`, `\mathbf c_x` | hopping entries from `i` and from `x` into `R` | `c` is a coefficient norm (`\mathsf c`), `d` is the distance (reserved), `d'` is also a scalar of section 7.1 |
| `k_0`, `\xi_x`, `\beta`, `K_{ii}` (section 6 step 1) | `k_0`, `\omega_x`, `\beta`, `K_{ii}` | the Schur complement at `x` | `\xi` is reserved (`\xi=\tau/\sqrt d`); `\omega_x` is a free letter. `\beta` is local to `js-cap` |
| `R=\mathsf F_0\setminus\{x\}` (section 6) | `R=\mathsf F_0\setminus\{x\}` | the rest of the exterior | `R` is reserved only with `R=d-1`; the node says so |
| `F_n`, `\gamma` (section 2, section 7) | `F_n`, `\gamma` | worst quarter moment and its rate | kept as `sr-quarter` (`F` is reserved; the dictionary lists the departure) |
| `y,\ t',\ z'` (sites, section 7.1) | `y`, `\hat y`, `z'` | the three exterior sites `(1,1),(2,1),(2,0)` | `t'` would be a time; `\hat y` is a free letter |
| `u` (section 7.1) | `u` | the large parameter of the exterior | kept; local to `js-entropy` (the ports are `u_1,u_2`) |
| `b'`, `s'` (section 7.1) | `\mathsf b`, `\mathsf s` | `h^2[(G_0)_{yy}+(G_0)_{yz'}]` and `h^2(e_y+e_{z'})^TG_0(e_y+e_{z'})` | `b` is the multiplicity and `\base` the base; `s` is the fractional exponent; the primes of the report are replaced by sans-serif letters. (`s'=1/4` of `sr-quarter` is a different object and does not meet it) |
| `d'=b'(s'+b'l_0)` (section 7.1 step 2), `d'_0`, `d''_0` | `\Lambda`, `\Lambda_0(a)`, `\Lambda_0(a'_h)` | concentration parameter and its threshold | the referee's letters (REVIEW36 section 6 step 3); `d'` is also the vector of section 6, `d` the distance. The report's `d'_0` is `\Lambda_0(a_h)` and `d''_0` is `\Lambda_0(a'_h)` |
| `a_h`, `a'_h` | `a_h`, `a'_h` | lower-mean constants of the centre and of the open set | kept; local |
| `l=b'/(v-h^2)` and `l=\mathsf b/(v-K)` | `l` | the Schur variable of the fresh site | kept; Latin `l`, not `\ell` (as `jc-column`); `l_0=-1-1/h` |
| `K`, `\|K\|` in section 7.1 | `K=h^2(G_0)_{yy}` | the `1\times1` Schur matrix of the fresh site | as `jc-coupling` (`K` is the Schur matrix); not the isolation scale of `jc-enclosure` |
| `\mathbb E,\mathbf 1,\mathbb P` | `\E`, `\one`, `\Prob` | | macros |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| (3.5) | `js-enclosure` | (1) |
| section 4 enclosure (items 1, summary), section 4 step 1 | `js-enclosure` | (2) [`\theta\le r_-\le\cdots\le\theta_+`], (3) [Abel floor `c_-e^{-\theta_+d}`] |
| (3.1) | `js-enclosure` | (4) |
| (3.2) | `js-enclosure` | (5) |
| (3.3) | `js-enclosure` | (6) |
| (3.4) | `js-enclosure` | (7) |
| (4.1), section 4 step 2 | `js-window` | (1) |
| (5.1) | `js-scale` | (1) |
| (5.2) | `js-scale` | (2) |
| (5.3) | `js-scale` | (3) |
| (5.4) | `js-scale` | (4) |
| (5.5) and the conclusion after it | `js-criterion` | (1) [hypothesis, NOT PROVED], (2) [conclusion] |
| (6.1) | `js-cap` | (1) |
| section 7 statement, step 1 floor | `js-quarter` | (2), (1) |
| section 7.1 statement, referee section 6 | `js-entropy` | (1) [`h^2/2<\|K\|<2h^2`], (2) [entropy lower bound] |
| summary item 8, sections 9, 10 | `js-open` | items (1) to (3) |
