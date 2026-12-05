# Audit of prefix j (REPORT23, REVIEW23)

Read in full: `CLAUDE.md`, `consolidation/AUDIT_BRIEF.md`, `NODE_BRIEF.md`, `NODE_BRIEF3.md`, `dictionary-body.tex` (reserved symbols), `theory/large_t/REPORT23.md` (297 lines), `REVIEW23.md` (154 lines), the ten node files `nodes/j-*.tex`, the ten review records `reviews/j-*.md`, `consolidation/rename/j.md`, `consolidation/dagrows/j.md`, the NODEMAP rows, the owner's `nodes/in-coding.tex` (not edited), and the step bodies of the earlier nodes that the proofs cite: `p-gap-measure` (statement, (1), (2), steps 4 and 6), `p-rate` (steps 1 to 3 and 5), `d-windows` (steps 3 and 4, display (2)), `h-certificate` ((4) and the last table row), `h-spatial` (c), `p-window` (1), `d-structure` (a) to (d), `d-plateau` ((1), (2), (a), (e)), `d-hopping` (step 1), `d-memory` (a), (d).

After the corrections `nodes/test.sh j` prints `COMPILED` (41 pages), no overfull box wider than 5 pt, no missing characters (the one "undefined" hit is the LuaLaTeX font-shape warning for `Commissioner-var`, not a command). A script comparing the `\nref` of the `statement` and `proof` environments with the head reports no difference for the ten files (before the audit: `j-definitions` cited `j-small` in a proof step, which is a cycle because `j-small` depends on `j-definitions`; `j-small` cited `j-zero` without listing it). `tools/dag.py assemble` wrote `dag.md` (255 rows); `tools/dag.py check` reports 34 errors, none on prefix `j` or on `in-coding` (see the end).

## j-definitions: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a) moduli `f_m`, `u_m`, `g`; `g(z)=(1+z)H(z/(1+z),1/(1+z))` | REPORT23 line 27; REVIEW23 lines 31 to 32 | identical (`g(z)=(1+z)H_2(z/(1+z))` re-expanded: equals `(1+z)log(1+z)-z log z`) | none | faithful |
| (a) "both are increasing in z" | REVIEW23 line 32 says only "the modulus `u_n` is increasing" | `f_m`, `g` increasing is the writer's (true: `g'(z)=log(1+1/z)>0`); not used except through `u_n` | C | left; named as the transcriber's in the remark Reading |
| (b) `I(R:B)=D(rho_RB||rho_R x rho_B)`, `H(R|B)=H(R)-I`, `I<=2H(R)`, Holevo bound `H(X)`, `I_c=-H(R|B)` | REVIEW23 line 18 | identical | none | faithful |
| (c) `Q`, `C`, `C_E`, `P_priv` definitions; `P_priv` only for finite receiver and complement | REVIEW23 line 20 | identical | none | faithful |
| (d) coding formulas, `0<=Q<=log n`, "maximum by continuity", "identical argument for a finite set of signals" | REVIEW23 line 25 | identical | none | faithful |
| (e) EB: `Q=0`, `C=chi*` | REVIEW23 line 27 | identical | none | faithful |
| (f) antidegradable, finite-dimensional receiver and complement, `I(R:B)+I(R:E)=2H(R)` | REVIEW23 line 27 | identical. Step 1.5 adds "the tensor power of an antidegradable channel being antidegradable" (the referee says only "on every tensor power") | C | left; elementary, now named as the transcriber's in the remark Reading |
| (g)(i) `f_m(z)` for conditional entropy, channels, ensembles at fixed label probabilities, isometries at operator-norm distance `z` | REVIEW23 lines 31, 24, 50 | identical; the half trace distance of two pure outputs is at most the vector distance (referee line 50, `min(1,16a^2)` for isometries at distance `16a^2`) | none | faithful |
| (g)(ii) `u_n(beta)`, `beta<=` isometry distance, `beta<=sqrt(diamond)`, any larger number may replace `beta` | REVIEW23 line 32 | identical | none | faithful |
| (h) concavity of `I(N,omega)` | REVIEW23 line 36 | identical | none | faithful |
| steps 1.2 to 1.8 | REVIEW23 lines 20 to 27, 29 to 36 | each sentence has its counterpart: `log K-f_K(sqrt e')`, `log K-H_2(e')-e' log K`, fresh copies of the shared state, ordering of truncations, `sup` over `d`, Shor after truncation | none | faithful |
| step 1.1 "For the finite model of the next node (`V_a` of `\nref{j-small}`)" | n/a | `\nref{j-small}` in a proof step, while `j-small` depends on `j-definitions`: a cycle, and a dependency not in the head | C | corrected: `\texttt{j-small}` in words |
| head `\nref{in-coding}`; steps 1.4, 1.6, 1.7 cite `in-coding` (d), (a), (b) | owner's addition | head, statement, proof and the dagrows row agree (exactly those three steps cite it; the row lists `in-coding` only). `in-coding` (a), (b), (c), (d) say what REVIEW23 lines 29 to 33 say (see Unresolved 1 to 3 for the small differences) | none | faithful |
| status, review record | NODEMAP accepted; REVIEW23 lines 8, 16 to 36 | `reviews/j-definitions.md` quotes lines 8, 18 to 19, 20 to 27, 29 to 34, 36 correctly | none | faithful |

## j-zero: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a): `q`, window `q=sqrt(pi) erf(s)/(2s)`, `L_n(q)`, `(Q,P_priv,C,C_E)`, degradable, `n=1` zero | REPORT23 line 7, 41 to 47; REVIEW23 line 134 | identical | none | faithful |
| (c) remainder `(2/(3n))[(n-1)^3+n-1]q^3` for `(n-1)q<=1/2`; equivalents `(n-1)e^{-2b}/2`, `(n-1)pi/(8s^2)` | line 47; REVIEW23 lines 44, 134 | recomputed (point 4): `L_n(q)=n^{-1}[(1+x)log(1+x)+(n-1)(1-q)log(1-q)]`, `x=(n-1)q`; linear terms cancel; quadratic `n^{-1}[(n-1)^2q^2/2+(n-1)q^2/2]=(n-1)q^2/2`; third derivative `-1/(1+x)^2`, magnitude at most 4 for `|x|<=1/2`; remainder `4|x|^3/6` per term gives `(2/(3n))[(n-1)^3+(n-1)]q^3`; window: `q~sqrt(pi)/(2s)`, `q^2/2*(n-1)=(n-1)pi/(8s^2)` | none | faithful |
| steps 1.1 to 1.4 | lines 41 to 47; REVIEW23 lines 42, 44 | all passages present; the node's "(field, and the time flag for the window)" for the environment of the window is the writer's gloss | C | left |
| dependencies, status, row | head `j-definitions`; NODEMAP accepted | agree | none | faithful |

## j-small: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2) `V_0`, `V_1`, `W` renamed `V_a` | lines 56, 60; REVIEW23 line 48 | identical. The explicit `V(a)psi(v)=exp[i a A - i s diag(v)]psi` is the writer's rendering (point 3): `e^{-itH}` with `H=-JA+sigma diag(v)` is `exp[i J t A - i sigma t diag(v)]`, so the first-order term is `+i a int_0^1 e^{-i s(1-z)v_j} e^{-i s z v_i} dz`, i.e. `+i w_ij`, as the referee states ("`+i` for the convention"); `c=int_0^1 e^{-bz^2}dz` since `Var(v_i-v_j)=2`. The common dilation of `d-memory` (a) is `U(t)(psi tensor Omega)`, i.e. the same isometry | none | faithful |
| bounds `8a^2` (Taylor `16a^2/2`), `||V_1||<=4`, polar `sqrt(1+16a^2)-1<=8a^2`, `16a^2`, dimensions `5n`, `n+4n`, Gram entries over two unit intervals | lines 58 to 62; REVIEW23 line 48 | identical | none | faithful |
| (3), (4): `z=min(1,16a^2)`, `D_S`, `d_B`, `d_RB`, `Z'`, `I_c'`, `chi'`, vanishing at `I/n` and the site ensemble | lines 64 to 73; REVIEW23 line 50 | identical | none | faithful |
| (b) last sentence before "Both vanish": "The same derivatives hold for the true quantities (their difference from the model is `o(|a|)` by (3))" | not in REPORT23 nor REVIEW23 (referee: "the signed first variations are (B4)" of the model quantities) | a claim added inside the statement of an accepted node; it follows from (3) but no referee states it | B | corrected: removed from the statement, kept in the remark Reading as the transcriber's consequence |
| (c) `T_0`, `T_1`, `T_0^*T_1=0`, `K_1=8/q`, `T_a`, derivative on a bond, `i c (P_j-P_i)`, `D_0'N_0+D_0N_0'=(N^c)'_0` | lines 75 to 83; REVIEW23 lines 52 to 57 | identical | none | faithful |
| remainders (point 3): `32a^2` each (`||V'||<=4`, `||V''||<=16`, `2.16+2.4^2=64`, half), `3K_1^2a^2` (`K_1^2a^2` plus `(1+sqrt2)K_1^2a^2/2`), `||N_a-N_0||<=8|a|`, `||D_0'||<=2K_1`, cross term `(2K_1)|a|(8|a|)`; total `64+16K_1+3K_1^2` | line 85; REVIEW23 line 57 | identical; recomputed: with `K_1=8/q` and `q<=1`, `64+128/q+192/q^2<=384/q^2<=1000/q^2=1000e^{2b}`; range `|a|K_1<=1` is `|a|<=q/8` | none | faithful |
| (d) / (B5), `z_1=min(1,4|a|)`, `u_n(4|a|)`, two-site substitution; window `4JT/sqrt3` (rms of `4az` over `z in [0,1]`), `min(1,2JT)` (mean of `4az`, half of `8az`) | lines 87 to 93; REVIEW23 line 59 | identical; recomputed `int_0^1(4az)^2dz=16a^2/3` and the mean `2a` | none | faithful |
| (e) / (B6), `m_1=5n+1`, `z_2=min(1,(64+1000/q^2)a^2/2)`, `J_V`, `|a|<=q/8`, grid `zeta/(4n)`, `sqrt2 zeta/8` | lines 96 to 103; REVIEW23 lines 61 | identical; the error `(64+1000/q^2)a^2` is `32+32+1000/q^2` as the referee says | none | faithful |
| head: dependencies | head `j-definitions, d-hopping, d-memory` | the statement and step 1.4 cite `j-zero` (`L_n(q)`, the zero-hopping value) | C | corrected: `j-zero` added to the head and to the dagrows row |
| remark Reading: SSWR convention | REVIEW23 line 34 | the node never said that "approximate degradability in an actual complement" uses the full diamond norm of the defect (the convention of Sutter, Scholz, Winter and Renner, Definition 3.1) and `in-coding` (f) names `j-small` as a user | C | corrected: sentence added to the remark Reading, with `\nref{in-coding}~(f)` (a remark, so not a dependency) |
| review record, row | lines 8, 48, 50, 52 to 57, 59 to 61, 136 to 140, 126 | quoted correctly; dagrows row agrees | none | faithful |

## j-late: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| constants `c_0`, `a_h`, `nu`, `theta`, `U_h` | lines 107; `p-window` (1), `h-certificate` (4) | identical in value to `p-window` (1) (`c=2^{-s_0/2}Gamma((1-s_0)/2)/sqrt(pi)` at `s_0=6/7` is `2^{-3/7}Gamma(1/14)/sqrt(pi)`; `U_h=4M(c h^{s_0}/a_h)S_h(4h+1)+4`, `S_h=4.3^{51}/(1-nu)` gives `16M(c_0h^{6/7}/a_h)3^{51}(4h+1)/(1-nu)+4`; `a_h` is `alpha(h)` of `h-certificate` (4) with `Lambda=.5464`, `r=11.85h`, range `0<h<=1/11.85`) | none | faithful |
| preamble "`s_0=6/7`" | not in REPORT23 | a stray symbol (never used; `s` is the time) | C | corrected: replaced by a note that `p-window` writes `c` and `s_0` |
| (1) `eps`, (2) `Y_N`, (3) `G_N`, (4) `b_S`, `K_s`, `v_0`, `A_*`, `C_*`, `delta` | lines 107 to 125 | identical symbol by symbol (`v` renamed `upsilon`) | none | faithful |
| (b) / (C4) `Q<=min{log n, u_n(b_S)+2f_N(min(1,n^2N^2Z/2))}`, `Y_N=2` for `upsilon<upsilon_0`, `log n` for `s<2`; `L`, `N` | lines 126 to 133 | identical | none | faithful |
| (c) rates `O(s^{-delta/2})`, `O((1+log 2s)^{11}/s)` | line 148; REVIEW23 line 81, 142 | identical | none | faithful |
| (d) exclusions; reading of "inverse-logarithmic equivalent" (point 2) | line 133; REVIEW23 line 81 | the writer reads it as `Q ~ kappa/(log s)^beta`, `kappa,beta>0`, and "no positive floor" as `liminf Q>0` excluded. This is the referee's sentence ("every fixed inverse power of `log s` decays slower than either bound. The conclusions therefore exclude a positive late-time floor ... and a nonzero inverse-logarithmic equivalent"); the bound is `O(s^{-delta/2})`, so neither can hold. The reading does not strengthen the statement. The report's "of order `h^2`" is not used | none | faithful |
| (e) plateau EB and `Q=0` | line 136; REVIEW23 line 67 | present; the finite-box EB is cited to `d-structure` (a), (b), which is stated for the lattice (Unresolved 4) | C | left, see below |
| (a), split of the finite-box bound (point 2) | REVIEW23 lines 69 ("applies for every `h>0`"), 73 ("including all `h>0` when used in (C5)"), 75 ("The finite spectral estimate alone holds for arbitrary `h>0`"), 95 ("any `h>0`") | the split is supported: the referee proves (C2) for a finite open box at every `h>0` and (C3) for the window with the same remark; the statement says only what (C2), (C3) say, with `s>=2` for the window, and `Y_N=2` below the threshold. It is not in the referee's list of accepted statements as a separate item; it is the finite-box content of accepted statements 3 and 4 | C | left; the remark Scope now says where each clause comes from and that the grouping is the transcriber's |
| steps 1.2 to 1.3, constants `32M^2(K_s+2)N^2/upsilon`, `(C_*+2)/upsilon`, `2N^2 eps`, `1000N^4 upsilon/(s eps^2)` (point 2) | lines 138 to 144; REVIEW23 lines 69 to 75; `p-rate` steps 1 to 3; `p-gap-measure` (a), step 4 | checked line by line: (i) interlacing, `E N_I(N_I-1)<=M^2N^2|I|^2`, at most `K_s v+3` intervals of length `4/v` on mesh `2/v`: `16M^2N^2(K_s+3/v)/v<=32M^2(K_s+2)N^2/v` for `v>=4`; (ii) completeness costs and the ratio difference `2 eps[vN+(vN)^2]<=k(v)/2`; (iii) AM-GM with `|q_jk|<=(1/4)[m_j(x)^2+...]` and "at most `m(r)` return product plus `2 eps`": summing over `N^2` pairs gives `(C_*+2)/v+2N^2 eps`; (iv) derivative bounds: `(4+8 sqrt N)v/eps^2` (field) plus `2v/eps+4v sqrt N/eps^2` (cutoffs) plus `4v/eps` (mark) plus `1/eps` (Gaussian) is at most `(10.25+12 sqrt N)v/eps^2<=(11+12 sqrt N)v/eps^2` for `eps<=1`, `v>=4`; times `N^3` terms: `23 N^{3.5}...<=1000 N^4`. All as in `p-rate` step 3, whose bound `(11+12 sqrt N)n/eps^2` it reproduces | none | faithful |
| earlier nodes (point 1) | `p-gap-measure` (a): any finite open box, any `h>0`, `n>=max(4,4h,1/h)`, event (2) with `|e_j-e_k|>=1/n`, mass `<=C_*/n` under the ordered-pair weight, `k(n)=(h z_7/(4n+8h))^2`, `z_7=n^{-A_*}`; step 4 "a fixed-exterior energy set costs at most M times its length in the single-mark integral". `p-rate` steps 1 to 3 are patch arguments (`N'<=N` the actual cardinality) whose only uses of `h` are through `p-gap-measure` (a) and `n>=max(4,4h,1/h)`; the hypothesis `h<=1/11.85` of the `p-rate` statement enters in step 4. `d-windows` steps 3 and 4: `G_N(x)` entrywise, with `K_x=4h+sqrt(6 log x)`; `j-late` uses `log(2s)`, which only enlarges. `h-certificate` last row: `mu alpha(h_0)<=.999887`; `h-spatial` (c): `sup_t P_R(t)<=U e^{-theta d/2}` with `U=4M Gamma_h S(4h+1)+4`, on every finite patch, equal to `U_h` | the cited parts exist and say what the node uses, with the ranges needed | none | faithful |
| step 2.3 "(the two-neighbourhood event, ...)" | `p-gap-measure` (a): `D_a={|i-a|_1<=2}` | the descriptor "two-neighbourhood event" is the writer's | C | left |
| step 2.4, 3.1, 3.3, 4.1 to 4.4, 5 | lines 142 to 148; REVIEW23 lines 71 to 81 | identical in every constant; `eps^{-2}<=64 6^4 h^{-4}N^4 v^{4A_*+8}` recomputed from `4v+8h<=6v`; `(4A_*+9)delta<1/4` recomputed; `9.5` from `N^4 (K_s+1)(1+log s)`: `8+0.5+1`; `(2j/(e delta))^j` is the maximum of `(log s)^j s^{-delta/2}` | none | faithful |
| head and row | `j-definitions, h-certificate, h-spatial, p-window, p-gap-measure, p-rate, d-windows, d-structure` | all cited in statement or proof; row agrees | none | faithful |

## j-box: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| `Y`, `gamma^2`, `Upsilon_N=h/(16N^2)`, `r`, `mu`, `T_*`, `c_N`, `delta`, `eta`, `B_N` (1), threshold (2) | lines 152 to 181; REVIEW23 line 144 | identical (point 5): `B_N=2v_0+2N+32M^2(4h+2+sqrt(12/delta))N^2+C_*+3+64000.6^4h^{-4}N^8`; threshold `[N^2B_N/((1-eta)mu c_N)]^{1/eta}` | none | faithful |
| the term-by-term derivation of (1) in step 2.1 (the writer's "elementary inequalities", point 5) | line 177: "`sqrt(6 log 2s)<=sqrt(12/delta)s^{delta/2}`, `2N^2 eps<=1/v`, step C.5" | recomputed: `2N(2s)^{-3}<=2N s^{-eta}`; `(K_s+2)/v<=(4h+2+sqrt(12/delta))s^{-delta/2}` for `s>=1` (since `log(2s)<=(2/delta)s^delta`); `(C_*+2)/v+2N^2eps<=(C_*+3)s^{-eta}`; integration-by-parts term `64000.6^4h^{-4}N^8 s^{-3/4}<=...s^{-eta}`; below the threshold `2<=2v_0 s^{-eta}` because `s^{eta}<v_0^{1/2}<=v_0`. Each reproduces its term of (1); the node names them the transcriber's in the remark Reading (v) | none | faithful |
| window entry bound `B_N s^{-eta}/(1-eta)`, `N^2` times largest entry, "every subcode", `N=1` | line 177; REVIEW23 line 95 | identical | none | faithful |
| steps 1.1 to 1.4: `X_infty`, grid, gap `h/(16N^2)`, `r/(b_*-r)`, `3 sqrt2 gamma/31<gamma/2`, probability of the cube, `c_N`, adjoint, right inverse `1/c_N`, broadcast extension, minimal Stinespring | lines 154 to 170; REVIEW23 lines 85 to 93 | identical; recomputed the gap `h/(16N^2)` from `f_i f_j>=1/(16N)` and the weighted variance bound, and `r/(b_*-r)<=gamma/31` | none | faithful |
| Myhr and L\"utkenhaus Lemma 5 cited in words only, while `in-coding` (e) is the input node for it and lists `j-box` as a user | NODE_BRIEF: literature with an input node is cited by `\nref` | missing dependency | C | corrected: `\nref{in-coding}~(e)` in step 1.4; `in-coding` added to the head and to the dagrows row |
| citation of `j-late`, not of `p-gap-measure`/`p-rate` (point 2) | REVIEW23 line 144 | the routing through `j-late` (a) is the transcriber's and is stated in the review record | none | faithful |
| status, scope, review record | REVIEW23 lines 10, 85 to 95, 144, 126 | agree | none | faithful |

## j-row: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) `E_L=e^{2a}[a^2e^{a^2}+s sqrt(2a+2)]/sqrt(L+1)` | line 190; REVIEW23 line 101 | identical. Recomputed: dropping `m>=1` costs `e^{2a}[exp(a^2/(D+1))-1]<=e^{2a}a^2e^{a^2}/(D+1)<=e^{2a}a^2e^{a^2}/sqrt(L+1)`; phases `s e^{2a} sqrt((2a+2)/(D+1))` | none | faithful |
| path count `(D+2m+k)!2^k/[(D+m)!m!k!]`, bound `[a^2/(D+1)]^m/m! (2a)^k/k!`, simplex moment `<=(k+2)/(D+k+2)` | lines 195 to 199; REVIEW23 lines 99 to 101 | identical; recomputed `Sum_y iota_y(iota_y+1)<=(k+2)(D+k+1)` | none | faithful |
| (b) `e_L`, `L=ceil(400[1+...+l_0+2a]^2)`, `e_L<=1/10`, overlap `>=1-2e_L>1/2`, separable states `<=1/2` | lines 202 to 208; REVIEW23 line 103 | identical; recomputed `e_L<=1/20+1/800` | none | faithful |
| reading of the row (point 6) | line 188: "a row `L>=1` vertical steps above the higher launch, at distances `D_1,D_2` with minimum `L` and maximum `L+l_0`" | the writer's reading `l_0=|y_1-y_2|` is the only one consistent with "minimum `L` and maximum `L+l_0`" and is recorded in the remark Reading | none | faithful |
| witness "at every finite time for `J,sigma>0` and `|S|>1`" | REVIEW23 line 144 | the node says "`S` containing two distinct sites"; for larger `S` the restriction of an EB channel to the two-site subcode is EB, so the conclusion is inherited | none | faithful |
| dependency `d-hopping` step 1 | `d-hopping` step 1.1 "Dyson expansion around the diagonal group" | exists; the series and the phase moduli are what the node uses | none | faithful |

## j-plateau: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) `W`, `I(r)`, `varphi_i`; (2) both lines with `varphi`, `varphi'`, `16p^2/(1-4p)`, `4p^2/(1-4p)`, `f_{n^2+1}(z)`, `z=min(1,D(h)/2)`; (3) = (D4), (4) = (D3) | lines 213 to 231, 237, 253; REVIEW23 lines 107 to 115 | identical (point 7); `D(h)` identical to `d-plateau` (1) (`beta_*=10^8(1+K_*)h^{5/4}+4B_*h^4`); `bar k=m` | none | faithful |
| model `Psi_0=Delta+p Sum_e([X_e,X_e]-[Z_e,Z_e])` | "the five-pinch plateau approximant of REPORT17 4.9" | equals `(1-8p)Delta+2p Sum_j B_j` (`d-plateau` (e)): the writer's identification | C | corrected: `\nref{d-plateau}~(e)` added in step 2.1 |
| statement, ratios in `varphi_i` | line 245 | the formula `log n+Sum_y W_yi log(ratio_y/n)` used `ratio_y` undefined | C | corrected: `ratio_y=W_{yi}/(Wu)_y` defined |
| steps 1.1 to 1.5 | lines 234 to 255; REVIEW23 lines 107 to 115 | recomputed: Holevo quantity `=` dephased `-c(omega_av)+Sum varsigma_j c(omega_j)`; rank-one loss; Pinsker maximisation `varphi^2/(2(1-8p)^2)`; posterior contributions, `alpha_y`, Taylor remainder `(x-1)^2/[2(1-4p)]<=8p^2/(1-4p)` twice; tail ratio `(83/81)^6 h^{1/8}<1/2`. The chain `I(r)+(rank-one loss)<=I_{Psi_0}(r)<=I(r)+p log2 Sum k_i r_i+4p^2/(1-4p)` is the writer's arrangement of the report's sentences (marked in Reading) and is correct (`I_{Psi_0}=I(r)+loss+c_1`) | none | faithful |
| `h<=2^{-64}`, plane and induced patches, `C_E` attained by `I/n`, no internal edge | lines 11 to 16, 255 | identical | none | faithful |
| row, head | `j-definitions, d-structure, d-plateau` | agree | none | faithful |

## j-discrimination: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) Helstrom `1/2-||Omega_i-Omega_j||_1/4`; `|p_err-(1/2)Sum min(W_yi,W_yj)|<=D(h)/2`, `0<h<=2^{-64}` | lines 261 to 264; REVIEW23 line 121 | identical; `2D(h)/4=D(h)/2` | none | faithful |
| (2) `(1/2)Pi_ij<=p_err<=p_pos`, `p_err<=P_R(infty)` if `||i-j||_inf>2R`; `R=floor((||i-j||_inf-1)/2)` (so `2R<=||i-j||_inf-1`); `min(1/2,U_h e^{-theta(R+1)/2})`; `0<=p_pos-p_err<=D(h)`; positivity | lines 267 to 274; REVIEW23 lines 119, 153 | identical; `U_h` equals the `U` of `h-spatial` (c) with `d=R+1`. Hypothesis "trace-preserving atomic outputs" stated; positivity for a connected graph, `J>0`, a.s. pure point | none | faithful |
| (c) coefficients `1`, `1/2`, `1`, `0`; `4p` escape; patch rule (point 7) | line 276; REVIEW23 lines 121, 153 | recomputed: bond `min(1-d_ip,p)+min(p,1-d_jp)=2p`; axial distance two one common neighbour `p`; diagonal two common neighbours `2p`; halves `p`, `p/2`, `p`. Patch: "half the number of ambient common neighbours" as the referee | none | faithful |
| dependencies | `d-structure, d-plateau, h-spatial, h-certificate` | all cited in statement or proof | none | faithful |

## j-scope: faithful (one reading left in the statement)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) return and zero capacity at zero hopping | REPORT23 line 288; REVIEW23 lines 42, 44, 67 | the plateau at `J=0` is `Delta` (`q->0`), EB, so `Q=0` by `j-definitions` (e): a consequence of cited nodes. No separate referee sentence; supported through accepted statements 1 and 3 | none | faithful |
| (a) finite box and plane | REVIEW23 lines 81, 95 | confirmed (`j-box`, `j-late` (b), (d)); "of order `h^2`" not used (said in Scope) | none | faithful |
| (b) no terminal zero interval; dephasing family; `j-row`; "the proof gives no radius uniform in the box size" | REVIEW23 lines 95, 103 | confirmed. "(it uses a lower bound on a symmetric space in a fixed finite volume)" is line 95 | none | faithful |
| (b) `||Phi^{J=0}-Delta||_diamond=q||id-Delta||_diamond<=2q` (point 8) | not a sentence of the report | verified: `Phi^{J=0}=Delta+q(id-Delta)` (diagonal fixed, off-diagonals times `q`, `j-zero` step 1.1) and `||id-Delta||_diamond<=||id||+||Delta||=2`; also for the window with its `q`. Kept in the statement; it is already named the transcriber's in the remark Reading | none | left, see Unresolved 6 |
| (c) fixed `b` | REVIEW23 lines 48, 57; REPORT23 line 290 | confirmed (the factor `q^{-2}`, the range `|a|<=e^{-b}/8`) | none | faithful |
| (d) no capacity without trace preservation | REVIEW23 line 67 | confirmed | none | faithful |
| (e) erasure channel | REVIEW23 line 103 | confirmed (broadcast construction `r<=1/2`). Step 1.5 states the standard identification of the complement (erasure with probability `r`); correct | C | left |
| REPORT23 section 5 passages the referee does not confirm (truncation controls of `x-ch-series`, `x-ch-dilation`; "eventual EB on a finite box" unresolved) | REVIEW23 line 127 ("background"), no comment | kept out of the statement, in the remark Not refereed and in `j-open` | none | faithful |

## j-open: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (U1), (U2) confirmed open | REVIEW23 lines 81, 103, 121, 144 | quoted correctly | none | faithful |
| (U3) | REPORT23 line 290 | the report's own item, labelled "referee did not comment" | none | faithful |
| Conjecture 1 (45%), Conjecture 2 (70%), labelled "author's subjective estimate, not refereed" | REPORT23 lines 294 to 295 | identical text; no proof environment; status open | none | faithful |

## Decisions on the ten points

1. Earlier-node bodies: all opened and checked (list at the top). `p-gap-measure` (a) holds for every finite open box and every `h>0` with `n>=max(4,4h,1/h)` and has the exact `k(n)`; its step 4 has the one-site averaging at cost `M|I|`. `p-rate` steps 1 to 3 are the patch arguments (spacing count with `N'<=N`, low-gradient, integration by parts) and use `h` only through `p-gap-measure` (a) and `n>=max(4,4h,1/h)`; "finite-volume" means any finite open patch, with `h<=1/11.85` entering only in step 4. `d-windows` steps 3 and 4 give `G_N(x)` for any `h` at the stated `K_x`. `h-certificate` (4) and its last row give `a_h`, `nu<=.999887`, `Lambda=.5464`; `h-spatial` (c) gives `U e^{-theta d/2}` on the lattice and on every patch; `p-window` (1) gives `c`, `a_h`, `nu`, `theta`, `S_h`, `U_h`. All as the nodes use them.
2. `j-late`: the split into a part (a) is supported by REVIEW23 lines 69, 73, 75, 95 (finite spectral estimate for every `h>0`); (a) asserts nothing beyond (C2), (C3) as the referee derived them. "No positive floor or nonzero inverse-logarithmic equivalent" and the reading `Q~kappa/(log s)^beta` are the referee's conclusion and do not strengthen it. The constants `(11+12 sqrt N)v/eps^2` and `1000N^4 v/eps^2` checked line by line (table above): corrected only the stray `s_0`.
3. `j-small`: (B1) to (B6) and all constants verified (table above). The sign `+i` and the formula for `V(a)` are right. One claim added in (b) was removed from the statement.
4. `j-zero`: all closed forms, the remainder constant, the window value and the equivalents recomputed; no correction.
5. `j-box`: (C5), (C6), the unnormalised Choi convention (trace `N`), `eta=delta/2` and "every subcode" agree with the report and the referee; the elementary inequalities reproducing the terms of (C5) were recomputed and are correct (marked the transcriber's in Reading (v)). `in-coding` (e) citation added.
6. `j-row`: (C7), the witness and the reading of the row verified; no correction.
7. `j-plateau`, `j-discrimination`: `p`, `bar k`, `k_y`, the expansions, (D1) to (D4), the range `0<h<=2^{-64}`, `D(h)`, the Helstrom formula, the bounds, the hypothesis of trace-preserving atomic outputs, and the coefficients `1, 1/2, 1, 0` verified; two small clarifications in `j-plateau`.
8. `j-scope`: each part (a) to (e) matched to a quoted referee passage; the `2q` bound verified and left, named the transcriber's.
9. `j-open`: status open, no proof environment, subjective odds labelled.
10. Renamed symbols: substituted back and compared display by display. No reserved symbol carries a new meaning except where the node says so (`d_B`, `d_RB` with subscripts in `j-small`; `k_y` with a site subscript against the reserved `k_d`; `A_x` defined in `j-row`; `U` in `j-box` is the sample propagator, against the reserved `U_d`, and is defined there). The rename table had three errors, now corrected: (C4) is statement part (b) of `j-late` (display (4) of the node is `b_S`, report (C3)); (D3) and (D4) were swapped; the statement of `j-definitions` has parts (a) to (h). Two rows added (`\mathsf b` mesh, `q_{jk}` marks) and a note on `c` of `p-window`.

## Unresolved

1. `in-coding` (b) says that Bures distance is at most the square root of the diamond distance, but omits the other bound that the report attributes to Shirokov (the Bures distance is at most the norm difference of common-environment Stinespring isometries); `j-definitions` (g)(ii) and step 1.7 state it (it is elementary from the definition of the Bures distance by dilations). `in-coding` not edited.
2. `in-coding` (a) states Winter's Lemma 2 for a conditioning system without saying whether it is finite dimensional; the extension to a separable conditioner is the referee's (REVIEW23 line 31, `j-definitions` step 1.6), not literature. Same for (b) and footnote 5. Not edited.
3. `in-coding` (c) does not contain the Winter and Yang statements for degradable channels (Lemmas 2 and 3) that REPORT23 line 31 lists; `j-zero` does not need them because it proves additivity by degrading (steps 2.1 to 2.3) and uses only the finite-dimensional coding theorems. Its provenance says titles and journal data were not verified.
4. `d-structure` states its structure results (a) to (d) for the lattice; `j-late` (e) and `j-box` step 1.1 use the finite-box plateau (the sum over the levels of a finite box) and cite it to `d-structure` (a), (b), as REPORT23 line 136 and REVIEW23 line 67 do. The finite-box statement is the referee's ("EB channel on a finite patch"); the node follows the sources.
5. `j-late` step 2.3 describes the event of `p-gap-measure` (a) as "the two-neighbourhood event" (`D_a` is the `l^1` ball of radius 2): the descriptor is the writer's.
6. `j-scope` (b): `||Phi^{J=0}_t-Delta||_diamond<=2q` is the transcriber's verified one-line consequence, left in the statement of an accepted node with its marking in Reading; the owner may prefer to move it to a remark.
7. `j-scope` (e) step 1.5 and `j-zero` step 1.1 add small standard facts (the complement of an erasure channel; the time flag in the environment of a window) that the sources do not write out; correct, left.

## Counts

Displays and parts compared: about 60 (the 22 displays (B1) to (E2) with their rename entries, the parts (a) to (h) of `j-definitions`, the parts of the other statements, the constants of (B5), (B6), (C1) to (C7), (D2) to (D4), and the passages of the ten earlier-node citations).

Corrections: severity A: 0. Severity B: 1 (`j-small`: a claim about the true derivatives removed from the statement). Severity C: 13 (`j-definitions`: cycle through `\nref{j-small}`, Reading additions; `j-small`: head `j-zero`, SSWR convention, dagrows row; `j-late`: stray `s_0`, Scope clause on (a); `j-box`: `in-coding` citation, head, dagrows row; `j-plateau`: `d-plateau` (e), `ratio_y`; `rename/j.md`: display numbers of (C4), (D3), (D4), the range (a) to (h), added rows).

## Output of the commands

`nodes/test.sh j`: `COMPILED: paper/build-test/test-j.pdf (41 pages)`; overfull boxes wider than 5 pt: none; missing characters: none; one "undefined" line, the `Commissioner-var` bold font-shape warning.

`tools/dag.py assemble`: `dag.md written: 255 rows`, with `no dagrow for:` the rows of prefixes `z` (z-walk to z-open) and `q`, `qc` (not mine).

`tools/dag.py check`: 34 errors, `255 nodes: 200 accepted, 9 checked, 1 draft, 14 conjecture, 6 open, 11 numerics, 14 input`. None on `j-*` or `in-coding`. The errors are `nodes/<id>.tex missing` for the rows of prefixes `q` and `qc` (q-rate, q-crossing, q-gap, q-reduction, q-open, qc-row, qc-distillable, qc-conditioned, qc-vacuum, qc-reduction, qc-upper, qc-mixed, qc-open and others) and `dependencies differ` for the rows of prefix `z` (z-walk, z-threshold, z-obstruction, z-floor, z-retention, z-return-upper, z-table: the node file cites nodes that the dag row does not list); also `note f-target: open but has a proof environment`. Reported, not fixed.
