# Rename table for prefix j (REPORT23, referee REVIEW23)

REPORT23 works with a finite site alphabet `S` (input), `n=|S|`, and the receiver is the whole ambient lattice or
open box. Rates are in nats per independent use with a fresh field (and a fresh uniform time for an ordinary window).
Times: `s=\sigma\lvert t\rvert` (or `\sigma T`), `a=J\lvert t\rvert` (or `JT`), `b=s^2`, `q=\ee^{-b}` (or the window
mean); these are the report's local names (REPORT23 section 2, table), they are kept and each node defines them.
`h=J/\sigma`, `p=(\sqrt\pi/2)h`, `\Delta`, `\id`, `\mathcal P_i`, `E_{ij}` are as in the d nodes. The report's table
of departures names `H,\rho,A,d,R` of the dictionary as keeping their meaning and `R` (reference system) as a
local departure; each is decided below. Every node says in a `Reading.` remark which of the replacements below it uses.

## Symbols

| report symbol | node symbol | meaning | why |
|---|---|---|---|
| `H_{\rm vN}`, `H_{\rm cl}`, `H(A\mid B)` (referee) | `H_{\mathrm{vN}}`, `H_{\mathrm{cl}}`, `H_{\mathrm{vN}}(\mathsf R\mid\mathsf B)` | von Neumann entropy, Shannon entropy, conditional entropy | `H` is the Hamiltonian; the report keeps the subscripted forms; the referee's bare `H(R\mid B)` is written with the subscript |
| `R` (purifying reference system), `B` (receiver), `E` (environment), `X` (classical label) in information formulas | `\mathsf R`, `\mathsf B`, `\mathsf E`, `\mathsf X` | systems | `R` is the radius (`R=d-1`), `E_{ij}` is a matrix unit and `\E` the expectation, `B_N,B_*` are constants; the report itself calls the use of `R` a local departure |
| `N` (a channel) | `\mathcal N` | channel from the code to the output | `N` is the number of sites of a box in the same report (section C) |
| `N` (box dimension) | `N` | number of sites of a box | kept |
| `\omega` (density matrix) | `\omega` | state on the code space | kept (report section 2); in `p-gap-measure` `\omega_{xa}` is a spectral measure, a node-local use which is not cited here |
| `g(z)=(1+z)\log(1+z)-z\log z` | `\mathsf g(z)` | entropy function | `g` is the gap `e_k-e_j` in section C |
| `f_k(z)=2z\log k+g(z)` | `\mathsf f_k(z)` | modulus of continuity of the conditional entropy (Winter) | `f_d` is reserved |
| `u_k(z)=2z\log(2k)+2g(z)` | `\mathsf u_k(z)` | modulus of continuity of the quantum capacity (Shirokov) | `u_j(x)` is an eigenvector in section C and in `p-gap-measure` |
| `L_n(q)` | `\mathscr L_n(q)` | relative entropy to uniform of the vector `(1+(n-1)q,1-q,\dots,1-q)/n` | `L` is a radius in section C and `L_a` the edge map of the d nodes |
| `P_{\rm priv}` | `P_{\mathrm{priv}}` | private rate | kept (the subscript is a word) |
| `Q`, `C`, `C_E` (capacities) | `Q`, `C`, `C_E` | quantum, classical, entanglement-assisted capacity | kept; `Q_d`, `C_d` are reserved only with the subscript `d` |
| `C_s`, `C_\infty` (Choi matrices, section C) | `\mathcal C_s`, `\mathcal C_\infty` | unnormalised Choi matrices of the instantaneous channel at disorder time `s` and of the plateau | capacity `C`; `\mathcal C` is the Choi operator of `d-structure` |
| `C_\ast=2^{60}(1+h^2)` | `C_\ast` | constant of `p-gap-measure` (1) | kept (as in `p-gap-measure`) |
| `v=s^\delta`, `v_0=\max(4,4h,1/h)` | `\upsilon=s^\delta`, `\upsilon_0` | scalar threshold | `v_x` is the field; the report and the referee say the components `v_i` are the field and `v` the threshold; the field values `v_i^\ast` of section C keep `v` |
| `\delta=1/[16(100\cdot32^7+10)]`, `\eta=\delta/2` | `\delta`, `\eta` | exponents | kept; `\delta` is not a distance here; `\eta` is not a width here |
| `\nu=2.693851\,a_h`, `\theta=-\log\nu`, `a_h`, `c_0`, `U_h` | same | constants of `p-window` (1) | kept; `p-window` (1) writes `c` and `s_0=6/7` where the report writes `c_0` and the exponent `6/7` (the value of `c_0` is the same) |
| `m_0`, `m_1=5n+1` (numbers of labels or of dimensions, section B) | `\mathsf m_0`, `\mathsf m_1` | dimension counts | `m` is the mean degree of the report's section D and the marks `m_j(r)` of section C |
| `m=2\lvert E(S)\rvert/n` (section D, summary 5) | `\bar k` | mean degree of the sites of `S` inside `S` | to keep `m` for the marks `m_j(r)=u_j(r)^2`; the formulas are the report's with `m` replaced by `\bar k` |
| `m_i=k_i` (degree of `i` inside `S`) | `k_i` | degree inside `S` | the report writes `m_i=k_i`; `k_y=\lvert\{i\in S:i\sim y\}\rvert` is kept for every site `y` |
| `m_y` (multiplicity of a site among dwell intervals, C7) | `\iota_y` | multiplicity | see above |
| `p_y` (summed dwell fraction) in the report, `r_y` in the referee | `\mathsf r_y` | summed dwell fraction at the site `y` | `p` is `\sqrt\pi h/2` |
| `p_i`, `r_j` (ensemble probabilities, section A, B, referee section 1) | `\varsigma_j` | probability of the label `j` in an ensemble | `p` is the plateau weight, `r` the prior of section D |
| `d_i` (ambient degree of `i`, section D) | `\deg_i` | number of neighbours of `i` in the ambient graph | `d` is the distance, reserved |
| `b_\ast=h/(16N^2)` (gap, section C) | `\Upsilon_N` | spectral gap of the scaled Hamiltonian at the grid field | `\base=b_\ast` is reserved |
| `b_i`, `b`, `b'` (section D) | `\varphi_i`, `\varphi`, `\varphi'` | `D_{\mathrm{KL}}(W_{\cdot i}\Vert Wu)`, `\max_i\lvert\varphi_i-\log n\rvert`, `\max_i\lvert\varphi_i+pk_i\log2-\log n\rvert` | `b=\sigma^2t^2` is the report's disorder time; the report calls `b,b'` local constants of section D |
| `W` (polar isometry (B2)) | `\mathcal V_a` | `(V_0+aV_1)(I+a^2V_1^\ast V_1)^{-1/2}` | `W` is the stochastic matrix of section D and `W_a` the window map of `d-hopping`; `V_0`, `V_1`, `V(a)` keep the report's letters (the reserved `V_d` has the subscript `d`) |
| `W_{yi}` (stochastic matrix of (D1)) | `W_{yi}` | `(1-\deg_ip)\one_{y=i}+p\one_{y\sim i}` | kept |
| `T_0`, `T_1`, `T_a` (degrading isometry) | `\mathsf T_0`, `\mathsf T_1`, `\mathsf T_a` | the degrading isometry and its derivative | `T` is the window |
| `T_\ast` (partial trace map, box) | `\mathsf T_\ast` | partial trace `\mathrm{Herm}(\mathcal K_3)\to\mathrm{Herm}(\mathcal K_2)` | `T` is the window |
| `\mathcal H=\mathbb C^N`, `V_j=\mathrm{Sym}^j\mathcal H` | `\mathcal K=\mathbb C^N`, `\mathcal K_j=\mathrm{Sym}^j\mathcal K` | the box space and its symmetric powers | `H`, `V_d` |
| `\mathcal F` (grid set `\{x/\lVert x\rVert_2:x\in\{1,2,3,4\}^N\}`) | `\mathcal Y` | grid vectors | `F` is reserved |
| `F_i=\partial_ig/\mathcal G^2` (section C step 3) | `\Xi_i` | the vector field integrated along | `F` is reserved |
| `F_d` (truncation to the first `d` output dimensions, referee section 1) | `\mathcal Z_d` | truncation map | `F`, `d` |
| `F_j` (simulated environmental marginal, section B step 5) | `\mathsf F_j` | marginal of the simulated environment | `F` is reserved |
| `B` (decision effect, section E) | `\Theta` | effect `0\le\Theta\le I` | `B_N`, `B_\ast` |
| `B`, `D` (a state and its diagonal in (D3)) | `\Gamma`, `\Gamma_{\mathrm{dg}}` | a state and its diagonal part | `B` is the receiver, `D(h)` the remainder |
| `D_\infty=\lVert i-j\rVert_\infty` (section E) | `\lVert i-j\rVert_\infty` | sup-norm distance | `D(h)` is the remainder; `D_1,D_2` of section C are kept in `j-row` (distances to the target row) |
| `\mathcal G=\lVert\nabla(e_k-e_j)\rVert_2`, `g_{\min}`, `g=e_k-e_j` | same | gradient norm, minimal gap, gap | kept |
| `k(v)=(hv^{-A_\ast}/(4v+8h))^2` | `k(\upsilon)` | `p-gap-measure` (1) with `n` replaced by `\upsilon` | `v` renamed as above |
| `b` (mesh of the window layer cake, section C step 3) | `\mathsf b` | mesh spacing, `\mathsf b\le1` | `b=\sigma^2t^2` is the disorder time in the other nodes (not used in `j-late`) |
| `q_{jk}=u_j(x)u_j(i)u_k(y)u_k(l)` (marks, section C) | `q_{jk}` | four-factor mark of the ordered pair of levels | kept; local to `j-late`, not the `q=\ee^{-b}` of `j-zero` and `j-small` |
| `K_1=8/q`, `K_s=4h+\sqrt{6\log(2s)}`, `K_\ast=4h+\sqrt{8\ell}` | same | constants | kept (`K_\ast` is as in `d-four-site`) |
| `A_\ast=100\cdot32^7`, `M`, `\ell`, `\Pi`, `P_R` | same | `p-gap-measure`, dictionary | kept; `P_R(\infty)` is the plateau escape `\sum_{\lvert y\rvert_\infty>R}\Pi_{yo}` |
| `\mu=(\gamma^2/4)[\ldots]^N`, `\gamma`, `r=\min(1,b_\ast\gamma/32)`, `c_N` (section C, box) | `\mu`, `\gamma`, `r`, `c_N` | box constants | kept; `\mu=2.693851` of `p-window` is not used in this node |
| `s,a,b`, `q`, `T` | same | times | kept (report section 2); `T` for windows |
| `z` (time fraction, argument of the moduli, mixing variable) | `z` | local | kept; each node says which |
| `D_{\rm KL}` | `D_{\mathrm{KL}}` | relative entropy, classical and quantum | kept |
| `I(R:B)`, `I(X:B)`, `I_c`, `\chi`, `\chi^\ast` | `I(\mathsf R:\mathsf B)`, `I(\mathsf X:\mathsf B)`, `I_c`, `\chi`, `\chi^\ast` | mutual information, coherent information, Holevo quantity, one-shot maximal Holevo quantity | kept with the sans-serif systems |
| `I(r)` (section D) | `I(r)` | `H_{\mathrm{cl}}(Wr)-\sum_ir_iH_{\mathrm{cl}}(W_{\cdot i})` | kept; a function of the prior `r`, not a mutual information of systems |

## Displays

| report display or section | node id | node display number |
|---|---|---|
| REPORT23 section 2, REVIEW23 section 1 (repair) | `j-definitions` | statement parts (a) to (h), no numbered display |
| section 3 A | `j-zero` | none |
| (B1) | `j-small` | (1) |
| (B2) | `j-small` | (2) |
| (B3) | `j-small` | (3) |
| (B4) | `j-small` | (4) |
| (B5) | `j-small` | (5) |
| (B6) | `j-small` | (6) |
| (C1) | `j-late` | (1) |
| (C2) | `j-late` | (2) |
| (C3) | `j-late` | (3) for `G_N` and (4) for `b_S` |
| (C4) | `j-late` | statement part (b), the displayed bound (unnumbered) |
| (C5) | `j-box` | (1) |
| (C6) | `j-box` | (2) |
| (C7) | `j-row` | (1) |
| (D1) | `j-plateau` | (1) |
| (D2) | `j-plateau` | (2) |
| (D3) | `j-plateau` | (4) |
| (D4) | `j-plateau` | (3) |
| (E1) | `j-discrimination` | (1) |
| (E2) | `j-discrimination` | (2) |
| section 5 (what failed) | `j-scope` | none |
| section 5 last item, section 6 | `j-open` | none |
