# Audit of the node files with prefix `x` (eleven files; `x-bench` is not covered)

Sources compared: `theory/REGISTER.md` (sections 2 to 6a), the session manuscripts under
`sessions/2026-12-04_chat_session/raw/Anderson_Disorder_Session/` (`typeset/Anderson_Model_full.md` line by line,
`typeset/Interacting_Chain_full.md`, `channel/Anderson_Channel_2D_3D_full.md`, `chat/04_continuum.md`,
`time_observables/Anderson_Time_Domain.tex` and `strong.csv`), and the plans `theory/plans/PLAN_A_claude.md`,
`PLAN_B_astra.md`, `SYNTHESIS.md` and the check scripts named in the nodes. No node has a referee report; the
check of the brief about referee repairs becomes: the node says it is not refereed, carries the register grade, and
does not call a sketch, plan or numerical observation proved.

`nodes/test.sh x` prints COMPILED (75 pages), no overfull box over 5 pt, no missing character (the single "undefined" is a
font-shape warning).

## 1. Register grades per node, and whether the statement goes below a written derivation

Grades (register section 0): P proof in a manuscript, S chat sketch, D derivation sketched in a plan, N numerical
check, C computed number, A arithmetic re-done by the register's author, L literature.

| node | register rows and grades | anything below "written derivation" in the statement? | action |
|---|---|---|---|
| x-ch-series | CH-1, CH-3, CH-4, CH-5: P; CH-11: N | part (e) (N, one 4-site system) | part (e) was already headed "one small system" and the remark said it was no lattice evidence; now the part heading says so too |
| x-ch-dilation | CH-2, CH-8, CH-10: P, A | the closing sentences of (c) ("not a semigroup", "t = infinity value carried by ker L") are the register's comment in its "bearing" column, not the manuscript and not proved | corrected: now stated as the register's comment, not a result |
| x-ch-laplace | CH-7: P; CH-9: P | none. Gaussian only (the register's "any law in spirit" is not carried into the node; the node's remark says so) | none |
| x-ch-anylaw | CH-6: P | none (the manuscript's Theorem F is genuinely for any site law; the node says it concerns laws other than Gaussian) | none |
| x-am-strong | AM-1 to AM-12: all P | the Z^2 specialisations (register arithmetic, no grade) | (e)(ii) Z^2 sentence now says it is the register's specialisation; the remark with the arithmetic was already there |
| x-ic-xxz | IC-1 to IC-8: all P | the window statements beyond c log(1/h) are cited as statements (k), (l) of x-am-strong and "not proved in this node" (already there) | none for that; see section 4 for (g) |
| x-ct-continuum | CT-1: S (uses L); CT-2, CT-3, CT-4: S | all four parts are chat sketches; (4) and (5) are not derived in the chat at all | corrected: the setting says every part is grade S with no manuscript and nothing proved; each part heading carries "chat sketch, grade S"; "finish the proof of (2)" became "derivation of (2)" and the proof heading says it is the chat's own short paragraph |
| x-td-numerics | TD-1 to TD-5: C; TD-6: L | the node already says "no statement is proved" and no proof environment | none |
| x-pl-small | PL-1: D with N; PL-4: N | PL-1 is a dimer formula (D); PL-4 is sampled (N) | part headings now carry the grade; the lattice mean-loss expression of Plan A is now labelled as the dimer expression times the degree, a sketch (D), with the O(h^2 log) remainder the plan's expectation |
| x-pl-planb | PL-2: D with N; PL-3, PL-5, PL-6: D | all four parts are sketches | corrected: each part heading now says "a sketch in a plan, grade D" (the setting said so once, not in the part sentences) |
| x-pl-ko | PL-7: D+N; PL-8: N; PL-9: D+N with an uncomputed conjecture; PL-10: D; PL-11: D+N; PL-12: D+N; PL-13: D (from AM-1) with N for (iii), (iv) | everything is D or N; the PL-9 conjecture (logarithm in 2D at second order) is superseded by PL-11 | corrected: each part heading carries its grade; the conjecture sentence now says in the same sentence that it is superseded by (e) and not retained |

The writer's doubt about `x-pl-planb`, `x-pl-ko` (grade D) and `x-ct-continuum` (grade S) being `draft` is recorded
here; the statuses are not changed. All three now say in each part that they are sketches. `x-pl-small` is
`numerics`, but its part (a) is a D-graded dimer formula; the part says so.

## 2. x-am-strong (priority 1)

Verdict: **corrected** (one statement-range error, one added dependency remark, omissions listed, wording).

Method: every display of the node (statement parts (a) to (l), displays (1) to (18), and the proof steps) was compared
with `Anderson_Model_full.md` with the renamings of `consolidation/rename/x.md`. 22 displays and about 120 proof steps
were compared. Result for the displays asked about:

| display | node | manuscript | identical up to the renaming? |
|---|---|---|---|
| (1) walk formula | (a), (1) | Prop. 1, (1) | yes (exponent, prefactor, sign convention) |
| (2) bridge order bound | (b), (2) | (2) | yes |
| (3) first order | (b), (3) | (3) | yes; also the sign remark and the bound e^{2Jt} sigma^4 t^4/8 |
| (4) rank estimate B_{b,r}(a,h) | (c), (4) | (4) | yes: (sqrt(2 pi) b D h)^r e^{bDa}/sqrt(r+1) |
| (5) p_a, C_k | (d), (5) | (5) | yes |
| (6) excursion moments | (d), (6); flattening 4 deg x h^2/sqrt(pi) | (6) | yes |
| (7), (8) rare-event law | (e), (7), (8) | (7), (8) | yes; the chain value sqrt(pi) J/sigma, per neighbour sqrt(pi) J/(2 sigma) agree |
| (9) typical-sample law | (f), (9); tail 4 deg x/pi^{3/2} | (8a) | yes; hypotheses (a <= h^{-K}, a/h -> infinity) the same |
| (10) infinite-time average first | (g), (10) | (8b) | yes |
| (11), (12) minimal interval | (h) | (9), (10) | yes (c_r = gamma_r, Sigma_r, B_{2k,r+1}) |
| (13), (14) density of states | (i) | (11), (12) | yes (Q, C, g_1, the integral with (1-v), M = 4) |
| (15) form factor | (j) | (13) | yes |
| (16), (17) cutting | (k) | (P1), (P2) | yes |
| (18) dressing | (l) | (D1) | yes |
| the theorem and the corollary of (l) | (l) | dressing section | yes (2h/sqrt(pi) I_k, C_{k,v} h sqrt(h abar L_h), zeta h/sqrt(pi) int p_a^k) |

Parts (f), (g) and (l), which the writer said were transcribed without being understood: **each is identical to
the manuscript** in statement and proof (the quasimode recursion, the circle argument with the constants 4D h/gamma_*
and 64 D^2 h^2/gamma_*^2, the doublet analysis with the gap sqrt(z^2+4) and 4 p_+ p_- -> 4/(z^2+4), the tail
sandwich 4 deg x/pi^{3/2} to 4 deg x/(pi^{3/2} sqrt(1-delta')), and the whole dressing construction with 2/|delta_i|,
8/|delta_i|, the event G_Delta, Delta >= 1 + 4|v|, the bounds C h/Delta, C h^2 abar L_h, C h^2 Delta abar L_h and the choice
Delta = (h abar L_h)^{-1/2}). Only two letters differ from the manuscript: the absolute constant C of step 4.1 of (l) is
written G in the node, and the vector of potentials is written v in step 1.1 of (a) (see unresolved).

| location in node | source (manuscript line) | what differed | severity | action |
|---|---|---|---|---|
| (i) statement, "On Z^d-type graphs this identifies with the density-of-states measure" | line 285 ("On Z^d") | the identification was stated for a wider class than the manuscript's Z^d | A (range of a hypothesis) | corrected to "On Z^d" |
| (e)(ii), "on Z^2 (k = 1, deg x = 4) it is 2 sqrt(pi) J/sigma" | not in manuscript; register row AM-5 | register's specialisation presented without its source | C | corrected: marked as the register's specialisation of (8) |
| Setting: "uniform in the volume except for part (g)" | line 14 | part (j) is also a finite N-site statement | C | corrected |
| remarks (missing) | whole file | no remark stated the dependency of the infinite-volume step of (l) on IC-3 | B | added remark "Hidden dependency on the chain node" (section 4 below) |
| remark "Not transcribed" | lines 51, 78, 154, 180, 285, 323, 439, 557 | omitted passages not listed: the ring-lift argument of section 3; the remark that the factor e^{-b_0} alone gives no uniform control; "a = o(log(1/h)) allows (8)"; the sentence that the hypothesis of (f) includes every fixed non-zero time and fixed polynomial powers of sigma/J; the physical-density relation and the second-moment check of (i); the closing remark on cutoffs and frequency denominators; the physical-unit window of (k) | B | added to the list (items (iv) to (ix)); nothing needed in the statement |
| (k) step 1.5 / (l) step 1.5 | lines 282 ("a nearest-neighbour locality estimate"), 539 ("the factorial locality lemma") | the manuscript uses a locality estimate in both; the node cites IC-3 only in (l) | C | left, see unresolved |

Dependency list: `\nref{in-ko}` only, cited in the statement (a); no `\nref` in any proof; the only other `\nref` is in a remark
(allowed). `dagrows/x.md` agrees. The statement says it is not refereed in `\provenance` and in the Scope remark; all twelve
rows are grade P, no row is called a theorem beyond the manuscript's own heading "Theorem" in (l).

## 3. The other ten nodes

### x-ic-xxz: **corrected** (remarks only)
All displays (1) to (12) and the proofs of parts (a) to (h) compared with `Interacting_Chain_full.md`: identical up to
renaming (checked in particular (3): 2^k (2 k r sqrt(2 pi) h)^r e^{2 k r a}; (4): sum (4 beta_v a)^m/m!; the seven pair supports;
(9): 3 pi/16, 19 pi/128, pi/(4(4+v^2)), pi/(16(4+4 v^2)); (10): B(lambda); (11), (12)). Findings:

| location | source | what differed | severity | action |
|---|---|---|---|---|
| (g), hypothesis "Assume that the leading-order statement ... uniform for |v| in bounded sets, and (E Y)^2 = O(h^2)" | "Resolving an arbitrarily weak interaction" section | the manuscript has no explicit hypothesis; it says "(P2) applies with uniform constants on bounded sets of v" and "the squared mean is O(eps^2) in the stated time regime" in its proof | C (weakens the statement) | acceptable; added a remark stating that the hypothesis is the transcriber's rewriting and not the manuscript's wording |
| (h) step 1.2, "the deletion bound of part (l) of x-am-strong" | "The previous deletion bound" | the identification with the edge-deletion estimate of (l) is the transcriber's | C | in the same new remark. It is the estimate of the manuscript's preceding dressing section, so I accept it |
| (e), "finite real coefficients" | "finite computable real coefficients" | "computable" dropped (a weakening) | C | listed in "Not transcribed" |
| Not transcribed list | manuscript paragraph after (5); closing remark on "21 percent"; remark on cutoffs | not listed | B | added (items (vi) to (viii)) |

The dependency list `x-am-strong, in-ko, dictionary` agrees with the citations in statement and proof (x-am-strong in (g) and (h), in-ko in (b)).
The proof of the factorial locality lemma (c) uses neither `x-am-strong` nor any result of it (it uses only Duhamel and induction).

### x-ch-series: **faithful** (one wording and one dependency change)
Displays (1) to (6) and the proof compared with the manuscript sections 1, 2, 4, 5, 6 and the finite-system check: identical,
including the majorant (2 sigma^2 t^2)^n/n! (4 d |J| t)^m/m! and the check numbers 0.239611757594059, 0.239611757594058, 9.0e-15.
- dependency: `in-ko` was in the head and cited only in a remark. Removed from the head and the dagrow (brief item 6).
- part (e): heading now says "a check of signs and of the formulas, not evidence about the lattice" (the 4-site system).

### x-ch-dilation: **corrected**
(1) to (8) compared with Theorems 2, K, C: identical. One statement-content error: the closing sentence of (c) ("not a semigroup", "carried by ker L") is the register's remark, not the manuscript (severity A, content added to the statement); now attributed to the register and marked as not a proved statement.

### x-ch-laplace: **corrected** (dependency)
(1) to (7) compared with Theorems E and R: identical; Gaussian only. The statement cites `x-ch-dilation` (the diamond norm) but the head did not list it (severity C): head and dagrow corrected.

### x-ch-anylaw: **faithful**
(1), (2), the site factors, the Faddeeva expression and the proof compared with Theorem F: identical. The node is explicitly any-law (as the manuscript is).

### x-ct-continuum: **corrected** (grade labels, wording)
(1) to (5) compared with `chat/04_continuum.md`: identical. The constants of (5) were recomputed by hand for both dimensions
(2D: sigma^2 t/(4 kappa); 3D: sigma^2 sqrt(t)/(sqrt(2) pi^{3/2} kappa^{3/2})); they agree. See section 1 for the label changes ("finish the proof" to "derivation", grade S in each part).

### x-td-numerics: **faithful**
All numbers compared with `Anderson_Time_Domain.tex`, `strong.csv` and the register: the variance-ratio table (2878/5630, 169/231, 14.7/17.7, 5.7/5.7, 1.06/2.13, 0.23/0.39), cost-adjusted 49/56, 5.4e-12, 4.5e-7, 1.2e-10, 3.6e-8, 5e-16, 8192 samples, the three strong-side triples, F_O(z). No tiny-system numbers occur. All numbers are labelled as sampled or as refinement checks.

### x-pl-small: **corrected** (priority 2, see section 5)
### x-pl-planb: **corrected** (priority 2 and 3)
### x-pl-ko: **corrected** (priority 2 and 3)

## 4. Hidden dependency (priority 4)

The infinite-volume step of the proof of (l) (step 1.5, "the factorial locality lemma gives the infinite-volume statement")
uses IC-3, the lemma of part (c) of `x-ic-xxz`, while `x-ic-xxz` depends on `x-am-strong`. The node had the sentence "the factorial locality lemma of the chain (register row IC-3, whose proof does not use this node)" inside step 1.5 and no remark. **Added a remark** ("Hidden dependency on the chain node") stating: part of (l) uses a lemma held in `x-ic-xxz`; the node graph omits this dependency because the node cites it by register row; the proofs are not circular because the lemma's proof uses neither this node nor any result of it. I checked the last point in `x-ic-xxz` part (c): the proof uses Duhamel and induction only; no `\nref` occurs in it. The remark also says that the finite-volume estimates of (l) do not use the lemma, and that the manuscript's step 1.5 of (16) invokes an unnamed "nearest-neighbour locality estimate" which is presumably the same lemma but is not identified by the manuscript.

## 5. Tiny systems (priority 2)

Cases found and what was done:

| node | place | number or claim | action |
|---|---|---|---|
| x-pl-small | (a) | dimer formula (1) | already in a setting sentence "two-site system ... separate model"; part heading now says so |
| x-pl-small | (a) last sentences | lattice mean-loss expression of Plan A "4h[...]+O(h^2 log)" | now: dimer expression times the degree 4, a sketch (grade D), remainder is the plan's expectation |
| x-pl-small | scope remark | owner's withdrawal of tiny-system work | already present; kept. Added: `tail_check.py` (named for PL-1) also prints the PL-4 plateau excess on the same 9x9 box and 30,000 samples (I read the script); the node said no script could be located |
| x-pl-planb | (a) | "six small systems ... per-sample standard deviation lower by 2.4 to 5.3 times", dimer, trimer, five-site chain, 5x5 square | statement now says the check is of formulas and code, not lattice evidence; the head's checks field and the dagrow now say so; the scope remark already distinguished the 5x5 patch from the dimer, trimer and chain |
| x-pl-ko | setting | the sentence "for the parts about the square lattice the graph is Z^2 (a dimer, five-site chain, two-site system, or 13x13 torus ...)" called a dimer a square lattice graph | replaced: parts are for a general graph, (e) is Z^2; every dimer, five-site, two-site number is a check of a formula or of code; 13x13 torus and quadrature numbers are two-dimensional patch values labelled sampled or quadrature |
| x-pl-ko | (a) | dimer to 5 digits, five-site chain to 4 digits | labelled "checks of the formula (2) and of the code, not evidence about the lattice" |
| x-pl-ko | (b) | dimer: 10 terms at sigma^2 t^2 = 12; limiting series hovers at 0.5 against the plateau 0.250; "the limits t -> infinity and mu -> 1 do not commute" | **the register draws the non-commutation from the dimer.** Reworded: the numbers are "for the dimer only", and non-commutation is stated as "a statement about the series on the dimer, not shown here for the lattice" |
| x-pl-ko | (c) | dimer at t = 40, five-site chain at t = 300 | labelled |
| x-pl-ko | (f) | 3x3 torus identity 5e-15; 13x13 torus, 12 samples | 3x3 labelled a check of the identity and the code; 13x13 labelled sampled, a two-dimensional patch (it is a patch, not a tiny system) |
| x-pl-ko | (g) | two-site system, 40,000 samples; the register's inference "N of order b modes are needed" | labelled a check of the formulas and the code, not evidence about the lattice or about asymptotics |
| x-td-numerics | all | none (boxes of side 19 and 13) | none |
| x-ch-series | (e) | 4-site square | labelled |

No sentence now draws a conclusion about the lattice or about asymptotics from a dimer, trimer, chain or two-site number, except that the register's own inference in (b) (non-commutation) is reported as the register's and confined to the dimer.

## 6. Other points the writer flagged (priority 5)

- x-ic-xxz (h) "previous deletion bound" identified with the deletion estimate of x-am-strong (l): see above; accepted, remark added.
- x-ic-xxz (g): the hypothesis is the transcriber's; remark added (see table in section 3).
- x-pl-ko (g): `gamma` read as `sigma`: kept; remark added in the Scope remark that the reading is the transcriber's. It is supported by the numbers: b = sigma^2 t^2 = 12 at sigma = 2.309, t = 1.5 and 48 at t = 3, which are the values in the register row.
- x-pl-planb (a): `F_B` read as the Laplace transform of the retained probability: **this reading is correct**: `PLAN_B_astra.md` line 35 defines F_B(s) = int_0^infinity e^{-st} S_B(t) dt (the paragraph that gives (3) does not restate it). The statement used F_B undefined; now defined in the statement. The remark's phrase "does not restate" is accurate and kept. Also the statement dropped the plan's proviso that the eta -> 0 passage holds at energies where the cavity spectral integral is finite (elsewhere a separate estimate is a stated task): restored in the statement.
- PL-9 conjecture superseded by PL-11: see section 1.
- CH-9 "any law in spirit": x-ch-laplace is Gaussian only (statement, proof, scope remark).

## 7. Dependency check (item 6 of the brief)

| node | head before | statement and proof cite | change |
|---|---|---|---|
| x-ch-series | in-ko, dictionary | nothing (in-ko in a remark only) | in-ko removed |
| x-ch-laplace | x-ch-anylaw, x-ch-series, dictionary | x-ch-anylaw, x-ch-dilation, x-ch-series | x-ch-dilation added |
| x-pl-planb | x-ch-dilation, x-pl-small, dictionary | x-ch-dilation (x-pl-small in a remark only) | x-pl-small removed |
| x-pl-ko | in-ko, x-am-strong, dictionary | in-ko only | the register row says PL-13 is derived "from AM-1": a `\nref{x-am-strong}` was added in part (g), so the head is now exact |
| others | agree | | none |

The matching rows of `consolidation/dagrows/x.md` were changed. **`tools/dag.py check` now reports three errors that need an edit of `dag.md` (not a file I may touch):** x-ch-series (remove in-ko), x-ch-laplace (add x-ch-dilation), x-pl-planb (remove x-pl-small). The fourth error printed (n-exp1) is not from this prefix and was there before.

## Unresolved

1. x-am-strong (k) step 1.5: the manuscript invokes "a nearest-neighbour locality estimate" for the spin chain; I could not tell whether it is IC-3. Stated in the hidden-dependency remark; nothing else changed.
2. x-am-strong proofs use bare `v` for the vector of potential values in step 1.1 of (a) and `v'` for an offset in (c); the dictionary reserves `v_x` with a site index, and the node says elsewhere that bare `v` is the interaction. Not changed (it needs a rename decision).
3. x-am-strong (l) step 4.1 uses the letter `G` for an absolute constant (the manuscript writes `C`); `G` is the resolvent in the dictionary though not in its list of reserved symbols. Not changed.
4. x-am-strong (k)(ii) defines `Z_x = 2 n_x - 1`; the manuscript's appendix uses `Z_x` without defining it in Theorem P (it defines `Z = 2|o><o| - 1` for the particle). The definition is the transcriber's, consistent with the corollary.
5. x-am-strong (l): the sentence "the dressed projector has ||[H, Q_*]|| small off resonance" is the register's wording, not a manuscript statement (the manuscript proves (18)). Not changed.
6. The `reviews/x-*.md` files were not edited. `reviews/x-am-strong.md` and `reviews/x-ic-xxz.md` do not mention the new remarks; nothing in them is wrong.
7. `dag.md` must be updated (section 7).
8. Statuses unchanged. The writer's view that `draft` is generous for x-pl-planb, x-pl-ko (D) and x-ct-continuum (S) is not contradicted by anything I found: none of the three has a proof environment with more than the chat's paragraph (CT-1 only), and each now says in every part that it is a sketch.

## Counts

- Displays compared: about 105 (x-am-strong 22, x-ic-xxz 14, x-ch-series 7, x-ch-dilation 8, x-ch-laplace 7, x-ch-anylaw 3, x-ct-continuum 5, x-td-numerics 4, x-pl-* about 35 numerical or formula statements).
- Corrections by severity: A 2 (x-am-strong (i) range "Z^d-type" to "Z^d"; x-ch-dilation (c) register comment presented in the statement); B 4 (hidden-dependency remark, two "not transcribed" lists, omitted proviso of PL-2); C about 18 (grade labels, tiny-system wording, F_B definition, setting sentences, dependency heads and dagrows, attributions).
