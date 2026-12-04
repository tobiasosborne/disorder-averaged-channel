# Audit of prefix f (REPORT3, REVIEW3)

Source: `theory/large_t/REPORT3.md`, `theory/large_t/REVIEW3.md`. Nodes: `nodes/f-*.tex` (10), `reviews/f-*.md`, `consolidation/dagrows/f.md`.
After the corrections `nodes/test.sh f` prints COMPILED (45 pages), no missing characters, no overfull box wider than 5 pt.

Result in one line: no severity-A error found. Every formula, constant, inequality direction and range of every statement
agrees with the report up to the renamings of `rename/f.md`. The corrections are: unmarked transcriber definitions (`b`, `d_\pm`),
one wrong literature attribution, one omitted sentence, swapped step titles, dependency lists that did not match the `\nref`
citations of statements and proofs, and display numbers in the dagrows.

## Settlement of the points flagged by the writer

| # | point | verdict |
|---|---|---|
| 1 | `f-measure`: `b = \sigma^2t^2` | The report never defines `b` in section 2. The identification is consistent with section 8 (interaction coefficient `b/2` after rescaling by `\sqrt t`, and `a=(J/\sigma)\sqrt b`) and with the Gaussian of (2) at `s=s'=1`, `k=0`. The node remark now says in so many words that it is supplied by the transcriber. The same identification also occurs in `f-expansion` (f), `f-superfield` (b) and `f-obstructions` Part I; a remark marking it as the transcriber's was missing there and was added to each (in `f-expansion` it is also supported by the factor `(\sigma t)^2` of REPORT2 (16)). The statements are unchanged. |
| 2 | `f-stationary`: common-angle average of `P(\eta)` without the exponential | The report writes only `\sum_m P_m\sum_{\partial n=-m}\prod_e J_{n_e}(k_e)` and quotes `e^{ik\sin v}=\sum_nJ_n(k)e^{inv}`. The node statement copies the report. The reading "average of `P(\eta)e^{it\Phi}`" is the only one under which the formula holds (checked: `\partial n=-m` is the vertex condition of `\prod_e e^{in_e\Delta_e\eta}e^{im\cdot\eta}`). Remark (iv) now says it is the transcriber's reading. |
| 3 | `f-expansion`: shell index and bound | `w_j=1+j/8`, `j=0,1,2,\dots`, is confirmed by REPORT2 section 6.5, display (16) (sum over `j\ge0`, `v_j=1+j/8`), and by the arithmetic: with `L_j\le2w_j`, `w_j^2\ge w_j`, shell `j` contributes at most `e^{-\varkappa w_j}` and `\sum_{j\ge0}e^{-\varkappa(1+j/8)}=e^{-\varkappa}/(1-e^{-\varkappa/8})`. The bound is the report's. Recorded in the remark Scope and in `reviews/f-expansion.md`. |
| 4 | `f-obstructions`: `d_\pm` in `H_F(d)` | Not defined in the report. The referee's text (REVIEW3 line 61) gives `d=r-r'`, `y=\min(r,r')`; `d_\pm=(\pm d)_+` is the reading. It agrees with the stated jump `H_F'(0+)-H_F'(0-)=-F(0,0)` (checked: the jump is `\int dF(y,y)/dy`). The statement defines `\varpi_\pm` but no remark said so; a remark (Supplied by the transcriber) was added. |
| 5 | STZ pinned density and the weights | The report writes `\sqrt{\tau(e^z)}` with `\tau` the spanning-tree sum of its section 5, which carries `J` per edge. The node had `\treepoly(e^z)` (no `J`) against the rename table; changed to `\treepoly_J(e^z)`, remark rewritten (only proportionality is claimed, so the factor `J^{(N-1)/2}` is immaterial). |
| 6 | measure `d\mu` of the Gaussian integration by parts | Report: "with `d\mu` the unmarked integrand in (19)". Statement (f) of `f-superfield` and proof step `\langle1\rangle8` copy it. The report says no more (whether the time deltas and the interaction factor are part of `\mu` is not stated). Remark Scope of `f-superfield` now quotes the phrase and says that nothing more is claimed. Left, see Unresolved. |
| 7 | `f-intensity` (a): `\prod_{\mu\ne0}\mu(K_s)=\treepoly_J(u)/\prod_il_i` | Report (section 7.1): `\prod_{\lambda\ne0}\lambda(K_s)=\tau(u)/\prod_il_i` with `\tau` signed (no absolute value), zero simple, by summing principal cofactors. The node has the signed `\treepoly_J`, no modulus, same hypothesis. Consistent (`\diag(u)K_s\diag(u)=\mathcal L`, `\sum_il_i=1`). |

Referee outcomes, one by one: `f-stationary` has the corrected last sentence of 4.2 in statement (b), step `\langle1\rangle2` and the remarks Repair and Withdrawn, and the weakened inverse construction of 4.3 in statement (c), step `\langle1\rangle3` and the remark Repair: applied. `f-gap`: Riemann--Lebesgue credited with `o(1/T)` only, power `T^{-1-\beta_N}` credited to the quantitative argument, in statement, step `\langle1\rangle2` and remark Repair: applied. `f-obstructions`: the general nonexistence claim is absent from the statement, only the qualified "by that scaling" version is there; remark Withdrawn quotes the referee: applied. `f-target`: status `open`, (1) stated as a target, only the conditional implication proved: applied. `f-superfield`: "same level" read in the a.s. simple setting, in (g), step `\langle1\rangle9` and remark Repair: applied. `f-cut` (e): conditional on the regime of `s-cesaro` and on `\sigma/J\ge17.40`: applied.

## f-measure: corrected

| location | source | what differed | sev | action |
|---|---|---|---|---|
| remark Scope, sentence on `b` | REPORT3 section 2 item 1 (no definition), section 8 item 1 (`b/2`), section 8 hard constraint item 3 (`a=(J/\sigma)\sqrt b`) | the sentence "defines `b` nowhere in one place" did not say that the identification is the transcriber's | C | corrected |

All other items agree: (1), the Laplace/Gaussian identities, (2) word expansion, slices, tilt, face densities, (3) torus form, (4) two-copy population, (5) smooth sphere form, proof steps `\langle1\rangle1`--`\langle1\rangle7`, the four-cycle table (all twelve numbers), the remark on convention. Review record: lines 21, 22 and 97--103 of REVIEW3 quoted correctly. No repair. Dependencies `in-bhk, dictionary` match the citations.

## f-expansion: corrected

| location | source | what differed | sev | action |
|---|---|---|---|---|
| remark Scope, last sentence | REPORT3 section 3 item 6; REPORT2 (16) | the range of `j` was only "the reading used here"; the symbol `b` in (f) was not marked as supplied | C | corrected (remark extended) |
| `reviews/f-expansion.md`, Checked | REVIEW3 line 113 | garbled text ("=\sqrt{s(1-s)}$, with the majorant /r(s)$") | C | corrected |
| `reviews/f-expansion.md`, Gaps | same | j-range and `b` | C | corrected |

Agree: (5), (6), (7), `\Gamma_k=(2\pi)^{r/2}/\sqrt k`, (8), (3) with `L(a)`, (9) `(\sqrt{2\pi}\epsilon)^j\sum_n(1+n)^j(8|a|)^n/n!`, (10) `e^{-\varkappa}/(1-e^{-\varkappa/8})`, `\varkappa=2b/N-16a`, `L_j=2w_j-3/4`, `e^{8L_ja}`, `e^{-2bw_j^2/N}`, "no signed cancellation". Item 5 of section 3 is kept in the remark Scope (the report states it as a failure of fixed-`a` truncation along the ray; not a statement). Dependencies `f-measure, e-cone, e-count, s-cone` match (e-cone: REPORT section 2; e-count: REPORT section 3; s-cone: REPORT2 6.5 display (16), by `rename/s.md`).

## f-stationary: corrected (remark only)

| location | source | what differed | sev | action |
|---|---|---|---|---|
| remark Scope (iv) | REPORT3 lines 190--199 | "the exponentials of (4) are those integrated in `\eta`" was an assertion of the transcriber stated as fact | C | corrected (marked as the transcriber's reading) |

Agree: (1) (the node adds "`z\ne0`", which is only the domain of the right side; the report refers to continuity at `z=0` via the referee), (2), items (b)--(h), (3) `(2\pi/t)^{c_*/2}e^{2iJ\mu t+i\pi\,\mathrm{sgn}/4}\int\chi\varrho\,u_xu_ow_xw_o/\sqrt{|\det g''_\perp|}\,dS`, (4), (5), (6) with `\Gamma_k\epsilon^r e^{it\varphi}e^{-|g|^2/(2\sigma^2)}\{\dots\}`. Referee repairs applied (see above). Review record: lines 24--28, 113--117 correct; line numbers of the two repairs (115) correct. Item 7 of section 4 is in the remark Scope. Dependencies `f-measure, f-density, e-gap`: f-measure (3) in step `\langle2\rangle1` of `\langle1\rangle8`, f-density (1) in `\langle1\rangle5` and statement (e), e-gap in step `\langle2\rangle3` of `\langle1\rangle4` (see Unresolved).

## f-density: faithful

(1) character by character with the report's (12) (`\tau\to\treepoly_J`, `h_i\to\omega_i`). Steps `\langle1\rangle1`--`\langle1\rangle3` match items 1--3 of section 5. Dependency `s-series` (REPORT2 sections 1--2) matches. Review record correct (table line 18, lines 81--83).

## f-gap: corrected

| location | source | what differed | sev | action |
|---|---|---|---|---|
| `\nodehead`, fourth argument | no `\nref{f-density}` occurs in statement or proof | dependency list had `f-density` | C | corrected (removed) and in dagrows |
| statement (c), last sentence | REVIEW3 line 93 | "obtained from the quantitative argument of (c)" is circular (it stands inside (c)) | C | corrected ("proof step `\langle1\rangle3`") |

Agree: (1) with `\gamma=1/[2(N+1)]`, flat integral `\pi^2\sqrt{(pq-v^2)/(pq+u^2)}\le\pi^2\min(1,\sqrt{pq}/|W_{12}|)`, `m=N-2`, numerator degree `m-\mathfrak d+1`, `4N\eta^\gamma`, `c_J\eta^{m\gamma}`, `C(1+\Theta)^m`, `\eta^{1-2\gamma}`, `\eta^{1-(m+2)\gamma}`, (2), `D_*=2N(N-1)^2`, `\beta_N=\gamma/[8D_*(2+\gamma)]`, (3) both lines, the exponent `4(N-1)`, `\delta^{-4}`, `\delta=t^{-1/8}`. Referee repair applied. The N-check of section 6 is in the remark Check, flagged as identity check, not sampled. Review record correct (lines 85--95, 93).

## f-intensity: corrected

| location | source | what differed | sev | action |
|---|---|---|---|---|
| proof step `\langle1\rangle3`, qedstep | REPORT3 section 7 item 3, sentence after (16) | omitted: "Formula (16) gives the energy distribution of square-summable responses from which to sample a normalized intensity" | B | corrected (restored) |
| `reviews/f-intensity.md`, Gaps, third bullet | REVIEW3 line 125; REPORT3 item 4 | "Literature used without being read by the report (Simon, Simon--Wolff)": neither the report nor the referee names Simon or Simon--Wolff | C | corrected |

Agree: (1) with `K_s`, (2) `\Pi^\infty`, `\mathcal G`, (3) boxed, `T_L=(L+1)/(8eJ)`, (4), error `2^{-L}/(1-1/(2e))`, steps. Dependencies `f-density, s-remainder, in-rage, in-averaging` match the citations (s-remainder: REPORT2 section 3; see Unresolved for the mapping). `e-gap` is not used here.

## f-superfield: corrected

| location | source | what differed | sev | action |
|---|---|---|---|---|
| statement (g), last sentence | REPORT3 "An actual fermionic cancellation" item 1 | "are those of f-gap, not new" replaced the report's "are consequences with no walk counting ... The Grassmann representation identifies and preserves this exclusion" | C (statement said otherwise than the report) | corrected (report's wording, with `f-gap` displays) |
| statement (b), `b=\sigma^2t^2` | REPORT3 section 8 item 1 (no definition) | transcriber's identification not marked | C | corrected (pointer to remark Scope, remark extended) |
| remark Scope | REPORT3 item 5 | `\mu` of the integration by parts: phrase of the report not recorded | C | corrected |
| proof step `\langle1\rangle7`, head | report says "by one-site spectral averaging" | input node `in-averaging` exists and `f-cut` cites it for the same phrase; not cited here | C | corrected (`\nref{in-averaging}` added in step and head, and in dagrows) |

Agree: (1), site-resolved delta, (2) with `-(\sigma^2/2)\sum(\varsigma^+-\varsigma^-)^2`, symmetry statements `U(1,1|2)`, `U(1|1)_\pm`, `O(2,2)`, `Sp(4,\mathbb C)`, `OSp(2|2)`, Ward operator `Q`, mass identity, the `\pi\|\rho_\sigma\|_\infty` bound, MSD `4J^2t^2-(2/3)J^2\sigma^2t^4+O(t^6)`, continuity equation, (3) squared minor. Repair "same level" applied. Review record correct (lines 8--10, 16, 53--57, 77). Not-refereed matter inside the statement: none found (symmetry statements are at lines 57 of REVIEW3).

## f-obstructions: corrected

| location | source | what differed | sev | action |
|---|---|---|---|---|
| remark Scope | REPORT3 item 5 | "a recent preprint (Fresta) claims all-coupling exponential decay": the report does not name it, and Fresta (arXiv 2004.00145) is cited in item 4 of "An actual fermionic cancellation", for energy-domain bounds on single Green functions; `LIT_susy.md` identifies the preprint with a different author | C (wrong attribution) | corrected ("not named in the report") |
| `reviews/f-obstructions.md`, Gaps | REVIEW3 line 75 | Fresta listed among the references of item 5 | C | corrected |
| statement (e) | REPORT3 item 2 | "indefinite (or negative semidefinite for the top level)" for the report's "indefinite or negative semidefinite for higher/top levels"; "positive inverse-column representation fails" lost "of all rays as above" | C | corrected |
| statement (f), pinned density | REPORT3 item 3; rename table | `\treepoly` instead of `\treepoly_J` | C | corrected |
| statement (b), `\varpi_\pm`; Part I `b=\sigma^2t^2` | REPORT3 item 4 (`d_\pm`, `b` undefined) | transcriber's definitions not marked | C | corrected (new remark) |
| `\nodehead` | `\nref{f-measure}` occurs in proof step `\langle1\rangle4` | missing from the dependency list | C | corrected, and in dagrows |

Agree: (20) `\sqrt{b/2\pi}\,e^{-b(\varpi+n)^2/2}=e^{n\partial_\varpi}[\delta+\delta''/(2b)+O(b^{-2})]`, the cone-tip expansion, `B_F`, corrections `\sqrt{\pi/(2b)}`, `b^{-1}`, `O(b^{-3/2})`, example, (21), curvature `32J^2/\sigma^2+80/3-10899256588/207122781`, `-22034019179215868/1104271171568661` (about `-19.95345`), `18+14`, periodic Hessian, signed face test `-a^2l_o+O(a^4)`. The general nonexistence claim is not in the statement. Review record lines 11--15, 59--63, 67--75 correct. The recomputation of the three-term sum at `J=1`, `\sigma=2.309` (about `6.0021+26.6667-52.6221`) agrees with the stated total to the displayed digits (read, not run).

## f-cut: corrected

| location | source | what differed | sev | action |
|---|---|---|---|---|
| proof step titles `\langle1\rangle4`, `\langle1\rangle5` | REPORT3 (24)--(26), benchmark display | titles said "benchmark bound (4)" and "bound (3)": the benchmark display is (3) and the fixed-patch bound (4) | C | corrected |
| `\nodehead` | no `\nref{f-superfield}` in statement or proof | dependency list had `f-superfield` | C | corrected (removed) and in dagrows |

Agree: (24) `n_D^{3/2}`, (25) `m^{3/4}`, benchmark display with `441^{3/4}/(\sqrt{2\pi}\sigma T)`, `16.6271/(JT)`, `0.01624`, `0.00812`, (26) `(N-1)m^{3/4}/(\sqrt{2\pi}\sigma T)`, (e) with `T'=\sigma T`, `L=C_h\log(2+T')`, `N=(2L+1)^2`, `(1+\log T')^2/T'`, `(1+\log T')^{7/2}/T'`, former exponent `13/2` (matches `s-cesaro`, REPORT2 (15)). Part (e) is conditional on the truncation of `s-cesaro` and `\sigma/J\ge17.40` (`s-threshold`), as the referee says. The referee's constant `16.627045108...` (line 47) is in the node. Review record correct (lines 3--7, 37--49).

## f-target: corrected (dependency list only)

| location | source | what differed | sev | action |
|---|---|---|---|---|
| `\nodehead` | `\nref{f-superfield}`, `\nref{f-cut}` occur only in remarks | listed as dependencies | C | corrected (removed) and in dagrows |

Statement (1) agrees with (23) character by character (`0<|E_i-E_j|\le\delta`, `C_B(\delta/J)^\alpha`, `0<\delta<J`, `0<\alpha<1`). The target is presented as open and not as a result; only the implication (total mass at most `|B|`, dyadic summation, conditional interchange) is proved, as in REVIEW3 line 77. Odds recorded as the author's subjective estimates in a remark, outside the statement. Review record correct.

## dagrows

| row | what differed | sev | action |
|---|---|---|---|
| f-stationary | display numbers (10), (11) were the report's | C | corrected to node numbers (1), (2) |
| f-gap | `f-density` in dependencies | C | removed |
| f-intensity | (15), (16), (17) in the statement column | C | corrected to (2), (3), (4); source column keeps the report numbers |
| f-superfield | (18), (19), (22); `in-averaging` missing | C | corrected to (1), (2), (3); `in-averaging` added |
| f-obstructions | (20), (21); `f-measure` missing | C | corrected to (1), (2); `f-measure` added |
| f-cut | `f-superfield` in dependencies | C | removed |
| f-target | (23) in the statement; wrong dependency list | C | corrected to (1); `f-density, f-intensity, dictionary` |

## Unresolved

1. **Dependency on the `draft` node `e-gap`.** Two accepted nodes cite `e-gap` inside a proof.
   (a) `f-gap`, proof step `\langle1\rangle2`: "The same argument with `q_{ij}` gives the ordinary ensemble limit `p_t\to\Pi`, as in `\nref{e-gap}`" (REPORT section 7, item 1). It supports the clause "`p_t(x)\to\Pi_{xo}` (ensemble limit)" of statement (b). The step repeats the argument (coarea, Riemann--Lebesgue with the bounded weight `q_{ij}`), and the referee confirms the ordinary ensemble convergence by this argument (REVIEW3 line 93); the first bound of (3) also gives `p_t\to\Pi`. So the accepted statement does not rest on `e-gap`, but the citation is a dependency by the rule of `\nref`. Left.
   (b) `f-stationary`, proof step `\langle2\rangle3` (of `\langle1\rangle4`): the parenthesis "the prior gap and signature derivation is in `\nref{e-gap}`" (REPORT section 7), attached to the sentence "For the identical simple branch the reduced phase is clean, its stationary manifold has dimension `N-1`, and its transverse signature is balanced by interchange of the copies" (statement (d), last sentence). The referee treats this sentence on its own (REVIEW3 line 117: "On the identical simple branch the critical manifold has the stated dimension, with phase reversal under branch exchange balancing its transverse signature"). Left.
   The owner may prefer to drop `e-gap` from both heads and keep it in a remark; that changes the DAG, not the mathematics.
2. **`d\mu` in `f-superfield` (f).** The report says only "the unmarked integrand in (19)". Whether `\mu` contains the interaction factor and the time deltas is not stated. Transcribed as is.
3. **Mapping REPORT2 section 3 to `s-remainder`** (used in `f-intensity` statement (c) and step `\langle1\rangle2`): the cited content is the real-energy conditional integration (REPORT2 eq. (4), root integrand) and "a sufficient fractional-moment regime"; both are in `s-spatial-remainder` per `inventory/s.md` (steps 1--7, eq. (4)). Consistent; no display number is cited, so no `(k)` form was applicable. Not an error, listed because the writer flagged it.
4. **Mapping REPORT2 sections 1--2 to `s-series`** (used in `f-density` step `\langle1\rangle1` (parallel derivation, section 1) and `\langle1\rangle3` (log-coordinate version and check, section 2), and `f-obstructions` step `\langle1\rangle7` (refereed Gaussian density, section 2)): consistent with `inventory/s.md` (`s-plateau-identity` is section 1, `s-graph-integral-formula` section 2, both merged into `s-series`). No display number cited.
5. **Other mappings checked:** REPORT section 2 (cone polynomials) to `e-cone`; REPORT section 3 (shell proof) to `e-count`; REPORT2 6.5 display (16) to `s-cone`; REPORT2 section 6 (cofactor-to-Euler-trails, integration by parts) to `s-cofactor`; REPORT2 6.1--3 and display (15) to `s-cesaro`; 17.40 to `s-threshold`. No cross-citation by display number occurs in the f nodes, so the form `\nref{<id>} (k)` was never required.
6. **Status.** No status was changed. `f-gap`, `f-stationary` are `accepted` while citing the `draft` node `e-gap` in proofs (item 1); the owner may want to read that against the status rule.

## Counts

Displays and displayed formulas compared (numbered displays of the report with their node counterparts, plus the unnumbered ones of the rename table, the heat-kernel/cone-tip formulas, the flat integral, the polynomial `\Xi`, the four-cycle table and the curvature expression): about 46 (f-measure 5, f-expansion 7, f-stationary 6, f-density 1, f-gap 5, f-intensity 6, f-superfield 4, f-obstructions 6, f-cut 5, f-target 1).

Corrections: severity A: 0. Severity B: 1 (the omitted sentence after (16) in `f-intensity`). Severity C: 21 (f-measure 1; f-expansion 3; f-stationary 1; f-gap 2; f-intensity 1; f-superfield 4; f-obstructions 6; f-cut 2; f-target 1; the dagrows rows listed under dagrows are counted with the nodes whose dependency lists or numbers they repeat and are not counted again; the dependency lists of f-gap, f-cut, f-target, f-obstructions, f-superfield are 5 of the 21).
