# Audit of prefix `b` (REPORT10 / REVIEW10)

Source lines are those of `theory/large_t/REPORT10.md` (cat -n numbering, the one the referee uses); "REVIEW10 line n" likewise. All eleven nodes, eleven review records and the dagrows were read against the report and REVIEW10. `nodes/test.sh b` prints COMPILED (31 pages), no missing characters, no overfull box (the one "undefined" hit is a font-shape warning).

Settled questions of the writer (answers):
1. Range of K in `b-inputs`: REPORT10 does not state it. It is K>4h in REPORT2 section 3.6 (REPORT2 line 85) and REVIEW7 line 71 ("each K>4h"), also in `s-remainder` (f), (g). The node's `(for K>4h)` is kept; the Scope remark now cites REPORT2 3.6 and REVIEW7 line 71.
2. "Maximal weighted susceptibility in a smaller graph" (REPORT10 line 57): no displayed definition anywhere (REVIEW10 line 49 only says "the uniform susceptibility bound C_h'"). The node's Scope remark claimed a definition "read from 2.7" which is the writer's inference; replaced by a statement that the report gives none and the phrase is used undefined.
3. Candidate law in `b-soft` (c): not displayed in REPORT10 (REPORT9 does not display it either). The base 4Mhl(1+c_0/l+o(1/l)) is the referee's wording (REVIEW10 line 107); the factor A(h)d^-2 is that of REPORT10 section 7.1 (line 204). The statement now says so inside part (c) and the Scope remark attributes it.
4. Limit variable in Z(Lambda-Z)->pi^2/8: h down to 0. REPORT7 line 86 states lambda_max(T)=K_0(x)+(pi^2/8+o(1))/K_0(x) as x=h^2 down to 0; REVIEW7 line 55. Node correct, unchanged.
5. Mixed units of 7.4: the phase is sigma*T*(E_k-E_j) with E in sigma-units and T physical time, and sigma*T*|E_k-E_j| = JT e^{-Y} for Y=log(h/|E_k-E_j|), h=J/sigma. This is internally consistent; node transcribes it as written. Unchanged.
6. L=ceil(100(d+1+H s sqrt d/l)): constant 100 and H>0 fixed are as in REPORT10 line 223; REVIEW10 line 125 repeats it and checks .245 L l - H a_d >= 24.5(d+1)l + 23.5 H a_d. The report states no relation between H (node: c_*) and the crossing level f; the node's Scope remark says so. Unchanged.
7. "For the same h as in (1)" (line 151): ambiguous (it precedes "along every sequence h down to 0"; the one-page text, line 11, has no such qualifier). The node reads it as the range of `b-bracket`; this is now flagged as the transcriber's reading in the Scope remark. Listed under Unresolved.
8. Window of the candidate law: "a window containing every d->infinity up to l^c, c>1" (line 191); matches the node. Unchanged.

## b-bracket: faithful (one dependency correction)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a), display (1) | 3-7 | Compared character by character: `-log b - 20 log l/(m+2) <= r_- <= r_+ <= -log b + 10/p^2`, p=l^{1/8}, m=floor p, h<=exp(-exp(10000)), b=4Mhl. Identical. | - | none |
| statement (b) | 8-9 + REVIEW10 139 | Identical in content; the explicit bases e^{-theta}=b l^{20/(m+2)} and b e^{-10/p^2} are derived from (1), not stated in the report. | C | left, derived, consistent |
| statement (c), display (2) | REVIEW10 135-139 | The referee's repair `lim_{h->0}[r_pm(h)-(l-log l)]=-log(4M)` is present, with the repair remark. | - | none |
| head, dagrows | - | `b-inputs` was listed as dependency but is cited neither in the statement nor in the proof. | C | corrected (head and dagrows row) |

## b-inputs: faithful (record strengthened, dependencies repaired)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (c) and display (1) | 22, 24, 26-31 | All constants (c_s^{k+1}h^{sk}, c_s<=1+2M/(1-s), 2exp[-(K-4h)^2/2], 4e^{-(K-4h)^2/2}+2KC_h h^{1/4}sqrt(2D_L(8L+4)c_{1/2}X), C_h=3M+2h||rho'||, X, D_L, c_{1/2}<2) identical. "for K>4h" is REPORT2's range (item 1 above). | - | none |
| head | - | `s-remainder, s-rate, in-fm, in-averaging` were not cited in statement or proof (only in remarks). | C | corrected: cited in proof steps 1, 2, 4 |
| remark "Not refereed" | - | Said only "accepted in the earlier referee reports". Now names them: REVIEW2 line 11 (table row section 3 steps 1-7, (4)-(6)), REVIEW2 lines 78-91, REVIEW7 lines 23 and 25 (and 71). | B | corrected; `reviews/b-inputs.md` updated likewise |
| step 3 of proof | 49 (REVIEW10) | The inequality |w_y|^2/(1+||w||^2)<=min(1,|w_y|^2)<=|w_y|^s is the referee's detail, correctly cited as REVIEW10 line 49. | - | none |

Parts covered by no earlier referee report in the form stated: see Unresolved (a).

## b-upper: faithful (three notation/dependency corrections)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a), display (1) | 39-41 | `E|G_xu(E)|^s <= l^6 b^m`, delta=l^-2, s=1-delta, C=4l^2, c_s<=C, h^s=h e^{1/l}: identical. | - | none |
| statement (b), display (2) | 51-55 | Identical after renaming (v->u', t->w'); `E|G_vw|^s<=2C`. | - | none |
| statement (c), display (3) | 57-62 | `[8(m+2)+4]^2 2C h^{2s} l^6 b^m e^{theta(m+2)} <= l^15 b^{m+2} e^{theta(m+2)} <= l^-5`, theta=-log b-20 log l/(m+2): identical. | - | none |
| proof, steps 1-5 (line 43-49) | 43-49 | Every estimate (2^{N/2}e^{-l^2/16}, (4/l)(8h/l)^m, 2MNa, e_0=2h^2(8/a)^{m+3}, 40(l+1), |log D_i|<=2m h^{3/2}, 20(m+1)(l+1)h^{3/2}, g=2De^{delta D}, 16, 1/delta, g/(2l)<=exp(5 log l/l)) identical. The pointer "steps <2>2 and <2>3" in step <2>4 is the node's. | C | left |
| statement (c), end; proof last line | 62 | Pointers `\nref{b-bracket} (1)` in statement and proof made the dependency circular and were not in the head. | C | corrected (moved to the Scope remark) |
| proof step <1>5 qed | 45 | `\nref{w-congruence}` cited in proof but not in head. | C | corrected (moved to the Scope remark) |
| remark Scope, "weighted susceptibility" | 57 | Defined by the writer "read from 2.7"; the report has no definition (item 2). | C | corrected |

## b-shell: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a)-(c), displays (1), (2) | 66-84 | a=e^{-sqrt l}, W=pl, R=ceil(100p), eta=e^{-10W}, L=100(d+R+1), (1-2Ma)^{4Rd+8R^2+4R}, ||B_j||<=2h, |zeta|<=t=eta+16h^2/a, (1+t/a)^{-2}: identical. D and epsilon of line 69 are not used here and not introduced. | - | none |
| proof step 1.3 qed | 78 | The sum eta+4h^2*4/a is the referee's (REVIEW10 line 55), the report only asserts the bound. | C | left |
| cross-reference REPORT9 6.2 (`w-brackets`) | 84 | The rename table of `w` has no entry for REPORT9 6.2. | C | left, see Unresolved (b) |

## b-walk: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a)-(f), displays (1)-(4) | 88-131 | All constants identical (32h^2/a, (4h/a)^k, 2eta, 3e^{-4 sqrt l}, h^d(1-eps)^d, [M exp(-5e^{-8 sqrt l})]^n, 4MhD, g=32 eta e^{4W}/h, pi sqrt g). | - | none |
| display (5), (6) of node | 103-105, 119-121 | Row/column sums and (6): identical; the report's misprint `qquad` is noted. | - | none |
| proof | 88-133 | No omitted passage. Node step <2>2 (qed of (c)) states "cofactor = det of submatrix times h^d", implicit in the report. | C | left |
| status | - | `checked` equals NODEMAP; the check is identity-level (6x3 and 7x5), stated so. | - | none |

## b-lower: faithful (one dependency correction)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a)-(b), display (1) | 137-145 | Product of factors, `>= b e^{-10/p^2}`: identical. | - | none |
| statement (c) | 145 | Contained `\nref{b-bracket} (1)` (circular, not in head). | C | corrected (moved to the Scope remark) |
| proof step 1.4 | 141-143 | Collection of powers per unit d is the writer's gloss of lines 137-143; the individual factors are the report's. | C | left |

## b-soft: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (c) | 191-195, REVIEW10 107 | Candidate law `A(h)d^-2[4Mhl(1+c_0/l+o(1/l))]^d` presented as if the report's; it is the referee's base (REVIEW10 107) with the factor of REPORT10 7.1. | B | corrected: attributed in the statement and Scope remark |
| statement (a), (b), displays (1), (2), (3) and proof (4)-(6) | 151-195 | (8), (10), (11), (9), (167), cofactor sum with 10^4 h^{5/4}: identical. | - | none |
| statement, "Let h lie in the range of `b-bracket`" | 151 | Reading of "For the same h as in (1)"; the cross-reference to `b-bracket` in the statement is replaced by the explicit range. | C | corrected; Unresolved (c) |
| proof citations | 191, 195 | `REPORT7 (1) (g-joint)` rewritten as `\nref{g-joint} (1)`. | C | corrected |
| head | - | The proof cites `b-walk` steps <1>4, <1>6 (report: "as in section 4.4, 4.6") but `b-walk` was not in head. | C | corrected (head, dagrows) |
| repair | REVIEW10 139 | Present (full Z, |Y|<=9l/8-log512). | - | none |

## b-no-uniform: faithful (dependency correction)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement, display (1) | 199-204 | `1024/(243 sqrt 15)`, V_2=V_3=1, V_4=4/3, C_d: identical; steps 1.1-1.2 arithmetic is the referee's (REVIEW10 111-117). | - | none |
| head | - | `s-distance` listed but not cited in statement/proof (the report cites REPORT2 (13)-(14) = `s-coefficient`). | C | corrected (head, dagrows) |

## b-chain: faithful (no unresolved item)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement, display (1), `Z(Lambda-Z)->pi^2/8` (as h down to 0) | 206 | Identical. Covered by REVIEW7 (table row line 10; lines 53-57; K_0(lambda-K_0)->pi^2/8 at line 55); REPORT7 line 86. | - | none |
| s_path | 206 | `2 sqrt((log Lambda_h(t))''|_{t=0})`, Bessel order i-j+t/2: identical. Candidate scale only (REVIEW10 line 119). | - | none |
| remark "Not refereed" | - | Did not say which referee report covers the statement. | B | corrected (REVIEW7 lines 10, 53-57; REVIEW10 119); review file updated |

Every part of the statement is covered: the chain rate, the matrix, the limit and the tilted CLT by REVIEW7; the consequence log(Lambda/Z)=(pi^2/8+o(1))/Z^2 and the scope by REVIEW10 line 119.

## b-criteria: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a), display (1) | 208-215 | Identical (A(y)->W(y)). | - | none |
| (b), display (2); proof | 217-223 | The report: "Use the radius of section 6, or increase it to control the time range"; the node attached the enlarged radius to the hypothesis itself. Reworded to state both radii. L=ceil(100(d+1+H s sqrt d/l)) kept. | B | corrected |
| (c), display (3) | 225-230 | Identical; "h in the range of (1)" from lines 236 and 230. | - | none |
| head | - | `b-lower` cited in proof of (c) but missing. | C | corrected (head, dagrows) |
| proof 2.6 | 223 | `REPORT2 (7) (s-rate)` rewritten as `\nref{s-rate} (1) (REPORT2 (7))`. | C | corrected |

## b-conjectures: faithful (dependency correction)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (1)-(3), odds 65, 70, 45 | 234-238 | Identical; "d<=l^{3/2}", "2l/sqrt 3". | - | none |
| head | - | `b-criteria, b-soft, b-chain` only in the remark. | C | corrected (head, dagrows) |

## Unresolved

(a) `b-inputs`: the general-s bound `c_s<=1+2M/(1-s)` and the forms `X<=1+sum(8 sqrt h)^k`, `D_L<=sum_{k>=L}(8 sqrt h)^k`, `c_{1/2}<2` are in no earlier referee report verbatim (REVIEW7 line 25 has c_s only at s=1-1/l; REVIEW7 line 23 has D_L<=C(3c_{1/2})^L h^{L/2}). REVIEW10 uses (8 sqrt h)^{L/2} and 8 sqrt h<=h^{.49} (lines 79, 101). Left as stated in the report; recorded in the `Not refereed` remark and review file.
(b) `b-shell`, `b-lower`: REPORT9 section 6.2 / 6.3 are cited as `w-brackets` and the rename table of `w` does not list section 6.2; left.
(c) `b-soft`: "For the same h as in (1)" (line 151) is ambiguous; the node reads it as `0<h<=exp(-exp(10000))`. Harmless for the liminf along h down to 0, but it is the transcriber's reading.
(d) `b-upper`: "maximal weighted susceptibility in a smaller graph" has no definition in the report (item 2).
(e) `b-criteria`: the relation between the constant H (node `c_*`) and the level f is not in the report (item 6).

## Counts

Displays compared: 26 node displays (bracket 2, inputs 1, upper 3, shell 2, walk 6, lower 1, soft 6, no-uniform 1, chain 1, criteria 3) against report displays (1)-(14) and the unnumbered ones of sections 1.3, 2.4-2.6, 4, 6.4, 7.1-7.2.
Corrections: severity A 0; B 3 (b-inputs coverage remark, b-chain coverage remark, b-soft candidate-law attribution) plus 1 (b-criteria hypothesis radius) = 4; C 13 (dependency lists of b-bracket, b-inputs, b-upper, b-lower, b-soft, b-no-uniform, b-criteria, b-conjectures; circular `b-bracket` pointers in b-upper and b-lower; cross-reference format in b-soft and b-criteria; weighted-susceptibility remark; b-soft range wording).

## Owner's note, 2026-12-04 (after the audit of prefix m)

`b-criteria`: the sentence of the statement "The hypotheses (1), (2), (3) are not proved anywhere in the project;
they are open estimates" became false when `m-criteria` was accepted. It now reads "not proved in this node, nor
in the report it comes from", and a remark records what `m-criteria` verifies. No implication was changed.
