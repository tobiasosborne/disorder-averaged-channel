# Audit of prefix w (REPORT9, REVIEW9)

Method: every node read against `theory/large_t/REPORT9.md` and `REVIEW9.md`; every display, constant, range and hypothesis compared; dependency lists recomputed mechanically from the `statement` and `proof` environments; `nodes/test.sh w` run (COMPILED, 28 pages, no overfull box, no missing character; the single "undefined" count is a font-shape warning, not a reference).

## The six passages flagged by the writer

1. `f_d(T)`: the report never defines it (page one uses it only in "f_d(T) -> F(sqrt3 xi/2)" and speaks of "the time fraction"). The node takes `\bar Q_d(T)/Q_d(\infty)`; this agrees with dictionary ("Plateau fraction") and with report page one/(11) ("The time fraction divides by the actual plateau"). Settled, faithful; recorded in the Scope remark of `w-window` and in `reviews/w-window.md` Gaps.
2. Section 6.2 "2d+4 sites" versus "d+1 sites per row": the report reads "the two rows immediately above and below the segment and its two end neighbours ... a total of 2d+4 sites (only the d+1 sites directly above or below are needed in each row)". Two rows of d+1 sites plus two axial neighbours is 2d+4; the two statements agree, REVIEW9 line 88 says "2(d+1) sites ... and its two external axial neighbours". The node (`w-brackets` step 2) copies both phrases. Faithful.
3. Section 4.5: the report's `R=I-uu^t-P` is renamed `Y` (R reserved). The report itself has no "sum over k in R"; that phrase is the referee's (REVIEW9 line 57, "sum_{k in R}|b_k| <= 16e^{-2 sqrt l}"). The node writes "sum over the eigenvectors in the range of Y"; this is the faithful reading, since the report says "total absolute endpoint products on R are bounded by the product of those two norms" and 4e^{-sqrt l}*4e^{-sqrt l}=16e^{-2 sqrt l}. Faithful; no change.
4. Section 7.1: report reads "keep |E|<=16 ... physical cube |v_i|<=64, using K=64 as the common bound for energies and potentials in the elimination". Node `w-correction` step 1 identical. Later uses (|w_i|<=32 on the image, |w_i|<=24 restricted, 20(d+1)65h^{4/3}<=h, [256*40*65]^d) all agree with the report. Faithful.
5. Section 7.5: report states the L^1 error "at most 8/l"; REVIEW9 line 80 gives the unnormalised discrepancy 1/2+2log4 and normalised (1/2+2log4)/l < 8/l. Node keeps 8/l in the proof and records the referee's sharper form in the "The referee:" clause. Both are present and consistent (1/2+2 log 4 = 3.27 < 8). Faithful.
6. Section 6.5: "A_h(eta) >= (1-2M sqrt t)/(1+sqrt t)^2 by cutting at |g|=sqrt t", with t=eta+4h^2/eta (renamed `\varsigma`). Node `w-brackets` has exactly this, with the referee's "complement has probability at most 2M sqrt t". Faithful.

Also checked as asked: `w-gluing` keeps the gluing estimate (report (10)) as an unproved hypothesis: statement part (a) "Suppose there is C(h)<infinity with (1)", sentence "The estimate (1) itself is not proved; only the implication is", scope remark, proof header "uses (1) as hypothesis", review verdict "Unproved" for the estimate. `w-window` states report display (1) exactly: left side |Q_d(inf)/U_d - 1| + |Q_d(T)/U_d - V_d(tau)/V_d(inf)| <= l^{-1/20} (with the bar renaming), window 0<h<=h_*=exp[-exp(10000)], 2<=d<=l^{1/1000}, 0<=tau=log(JT)/l<=d, U_d and k_d as on page one. Faithful.

## Node verdicts

### w-window: corrected (head dependencies, one cross-reference)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` 4th argument | n/a (rule 6) | `g-window` listed but never cited in statement or proof | B | corrected (removed); dagrows row updated |
| proof step 7 | REPORT9 5.2 "coefficient from REPORT2 (14)" | cited as "REPORT2 (14)" | C | corrected to `\nref{s-coefficient} (2)` |
All displays (1), (2), steps 1 to 7 compared with page one, 1.1, 5.1, 5.2 and REVIEW9 lines 59 to 65: faithful. The report's remark "These constants include the missing endpoint logarithm and the integration over the common energy" is not carried over (wording only; the bulk-factor sentence of 5.2 is carried). Left, C.

### w-volume: corrected (head dependency)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` | rule 6 | listed `g-path`, but the node cites `g-window` and not `g-path` | B | corrected (g-path replaced by g-window); dagrows updated |
| proof step 1 | REPORT9 1.2 "REPORT2 (13)--(14)" | report-number citation | C | corrected to `\nref{s-coefficient} (1)--(2)` |
Statement (1), (2), k_d, U_d lower bound compared: faithful.

### w-congruence: corrected (head dependency, cross-references)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` | rule 6 | `w-volume` cited in statement (b) and steps but not listed | B | corrected; dagrows updated |
| proof steps 1, 2, 2.1 | REPORT9 1.4, 1.5 "REPORT2 (5)--(7)", "(6) there", "(7) there", "(10)--(11)", "majorants of REPORT2 (10)" | report-number citations | C | corrected to `\nref{s-remainder} (5)--(6)`, `\nref{s-rate} (1)`, `\nref{s-distance} (1)--(2)`, `\nref{s-distance} (1)` |
Displays (1) to (6), e_0, the envelope, 20(d+1)(K+1)h^{3/2}, 4d^2h^{3/2}, h^{1/3}, referee repairs compared: faithful. Step 2.5 and the check remark present.

### w-upper: corrected (cross-reference only)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1 | REPORT9 3.1 "REPORT7 (4)" | report-number citation | C | corrected to `\nref{g-path} (1)` |
Displays (1), (2), (3), constants 3K/h, 16d(2D_0)^{d-2}, (D_0+2b)^n, 100d^{5/2}, l+18 log l, (1+l^{-1/2}), (1+2l^{-1/2}) compared: faithful.

### w-retained: corrected (head dependencies, cross-references)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` | rule 6 | `g-marked`, `g-companion` listed but not cited in statement or proof | B | corrected (removed); dagrows updated |
| steps 2, 3, 5 | REPORT9 4.2 to 4.4 "REPORT2 (10)", "REPORT5 (4)" | report-number citations | C | corrected to `\nref{s-distance} (1)`, `\nref{l-axial} (5)` |
Statement (a) to (f), displays (1) to (4), constants 12(d+1)^{7/2}, 10/l, 4l^{-2}, 1/4 l^{-1/6}, 4h^{1/2}, 8h^{1/2}, 2e^{-sqrt l}, 4e^{-sqrt l}, 1/(3l), e^{l delta}/2, 6(l+1)e^{-l delta}, e^{-l^{1/3}} compared: faithful. `R` correctly renamed `Y`, `P` to `\Sp_\Delta`.

### w-crossing: corrected (head dependency)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` | rule 6 | `w-volume` listed but not cited | B | corrected (removed); dagrows updated |
Display (1) and the four proof steps match REPORT9 5.3 and REVIEW9 line 65: faithful.

### w-correction: corrected (head dependencies, cross-references)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` | rule 6 | `g-joint`, `s-remainder`, `in-averaging` listed; cited only in the remark or not at all | B | corrected (removed); dagrows updated |
| remark Scope | REPORT9 7.6 "REPORT7 (1)" (two occurrences) | report-number citation | C | corrected to `\nref{g-joint} (1)` (remark only, not a dependency) |
Displays (11), (12), (3) to (6), Z_h expansion, 2e^{-32(d+1)}, 8/l, 32/l, 16, .999, 8*2^{-d}/(d-1), 128h^{1/4}(8/16)^k, h^{4/3}, 8h^{3/4}, 0.000495 compared: faithful. The report's phrase "two omitted tails" and the "square" claim: node states the square as liminf P_{d-1}(inf)/(4U_d) with the dictionary's P_R, d=R+1: consistent with dictionary.

### w-brackets: corrected (cross-references)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| steps 1, 6 | REPORT9 6.1, 6.6 "REPORT2 (7)", "REPORT2 (6)" (twice), "REPORT2 (15)" | report-number citations | C | corrected to `\nref{s-rate} (1)`, `\nref{s-remainder} (6)`, `\nref{s-cesaro} (1)` |
Displays (2) (report) to (9) compared (bases, 6hl, 2eM, M, 10^{-5}, 1/20, .09, .30, .35, 100l, 50(l/2-log 6), log(6e5), log(2e)): faithful. Renamings `\mathsf b`, `\beta'`, `c'`, `\ii`, `\varsigma` justified.

### w-gluing: corrected (head dependency)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` | rule 6 | statement (b)(i) cites `w-window` but head lacks it | B | corrected; dagrows updated |
Hypothesis (10) kept unproved; constants 3C(h), 5C(h)sqrt(2km), 1/17.40, 1/11.85, d(d+1) compared: faithful. Part (b) is labelled limitations (not theorems).

### w-conjectures: corrected (head dependencies)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` | rule 6 | statement cites `w-window`, `w-brackets`; head listed `w-gluing`, `w-retained` (remark only) and omitted `w-window` | B | corrected to `w-window, w-brackets`; dagrows updated |
Odds 65% and 40%, ranges e^{-6} and h_* compared: faithful, and called subjective.

## Status check
`\nodehead` status equals NODEMAP for all ten nodes (w-congruence checked, w-conjectures conjecture, the other eight accepted). Nothing unrefereed sits in an accepted statement. Sampled numbers: none in this report; the 5x3 and 7x3 exact checks are called checks of identities on small patches.

## Unresolved
- Cross-references to "REPORT7 §2.2", "REPORT7 §3.8", "REPORT5 §1, §§2,4", "REPORT2 §4.1, §5.1.7, §6" are sections, not displays; the rename tables do not number them, left as written with the node in parentheses.
- `w-gluing` (b)(ii) writes "(5)--(9) of w-brackets" for the report's "(7)--(9)"; node displays (7), (8) of w-brackets are unnumbered in the report, so the range is a superset. Left.
- The report's page-one phrase about constants including the endpoint logarithm and common-energy integration is not copied into `w-window` (wording, C). Left.

## Counts
- Displays and formulas compared: about 75 (report displays (1) to (12) plus about 60 unnumbered displays, constants and ranges).
- Corrections: severity A: 0; severity B: 8 (dependency lists of w-window, w-volume, w-congruence, w-retained, w-crossing, w-correction, w-gluing, w-conjectures, with the same changes in `dagrows/w.md`); severity C: 17 (report-number citations changed to `\nref{id} (k)`).
