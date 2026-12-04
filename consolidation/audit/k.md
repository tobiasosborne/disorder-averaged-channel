# Audit of prefix k (REPORT8, REVIEW8)

Source: `theory/large_t/REPORT8.md`, `REVIEW8.md`. Nodes: `nodes/k-*.tex` (11), `reviews/k-*.md`, `consolidation/dagrows/k.md`, `consolidation/rename/k.md`. After the corrections `nodes/test.sh k` prints COMPILED (40 pages), no overfull box above 5 pt, no missing character. (`tools/dag.py` is not executable for this account; `check` and `emit` were not run. The owner should run them: the dependency lists of k-cut, k-corner, k-moment, k-plateau, k-sumrules and k-weak-tail changed.)

## The six points the writer flagged

1. **k-cut, lattice form of X_T.** The report gives the cross term only through the eigenbasis formula (REPORT8 line 88: "the cross term is 2 sum u_i(o)u_j(o)D_ij sin(Tg)/(Tg)") and says (line 95) "The spectral-theorem proof works directly on the lattice." The integral form (2/T) int Re<psi_-, D psi_+> dt is in neither report nor referee. It is correct on a finite patch (int_0^T cos(tg) dt = sin(Tg)/g), but it was in the statement as the definition. Corrected: the statement now defines X_T by the report's eigenbasis formula and says that on the lattice it is given by the spectral theorem; the integral form, psi_+- and the splitting of the Cesaro population are in a new remark `Lattice form (the transcriber's, not the report's)`. Steps 1.4 and 2.3 no longer cite psi_+-. `reviews/k-cut.md` records it.
2. **k-cut, `Check.` remark.** The remark reports what the file contains; the table was compared with the file, entry by entry (below); it calls the numbers sampled, and draws no conclusion. One sentence of the remark was wrong and is corrected: it said the difference of the last two columns is "larger than the E cross column"; at JT = 16 the two agree to the printed precision (-2.1e-3 against -2.097e-3). It now says "from JT = 64 on, larger in modulus than the E cross column (at JT = 16 the two agree to the printed precision) and, for JT >= 256, larger than bound (1)". The sentence "the two columns are therefore not used as a test of (b)" is the transcriber's decision, not a conclusion about (b); left.

   Lines of `theory/large_t/owner_check8/cut_check.out` (header: `open 41x41, sigma=2.309, samples=24`):
   ```
   JT=   16  E|cross|=2.097e-03(1.4e-03)  E cross=-2.097e-03  bound(2)=3.525e-02  escape=0.0117  2*lower=0.0138
   JT=   64  E|cross|=1.008e-03(8.0e-04)  E cross=-1.000e-03  bound(2)=1.068e-02  escape=0.0934  2*lower=0.0954
   JT=  256  E|cross|=1.564e-04(1.1e-04)  E cross=+9.929e-05  bound(2)=3.139e-03  escape=0.2123  2*lower=0.2028
   JT= 1024  E|cross|=3.097e-05(2.2e-05)  E cross=+2.023e-05  bound(2)=9.016e-04  escape=0.2725  2*lower=0.2606
   JT= 2048  E|cross|=1.263e-05(5.9e-06)  E cross=+7.666e-06  bound(2)=4.800e-04  escape=0.2853  2*lower=0.2738
   ```
   ("bound(2)" in the file is the report's (2), the node's (1).) The nodes' table copies all five rows correctly. The differences escape - 2*lower are -0.0021, -0.0020, +0.0095, +0.0119, +0.0115; the node's list is right. What the columns are, from `cut_check.py` (not from the report): `escape` = the whole Cesaro population of the exterior projection D (sum over all level pairs of u_i(o)u_j(o)D_ij sinc), sampled mean; `2*lower` = twice the sum over pairs with both levels below 0 only; `E cross` = 2 x the sum over pairs (lower, upper). So per sample escape = lower + upper + cross, and escape - 2*lower = (upper - lower) + cross. The report's claim (b) is that E[upper] = E[lower] by reflection, so the difference should equal E cross up to sampling noise in (upper - lower); it does at JT = 16 and not elsewhere. The file prints no error bar for these two columns. Listed under Unresolved.
3. **Distance d in k-plateau and k-fermi-element.** The report defines d = ||x-o||_inf (line 5) and builds the multiplier from "the d successive axial bond layers" and "the axial coordinate oriented from 0 to d" (lines 56, 58); it never says in words that for non-axial x the multiplier is a function of the coordinate in which x-o has modulus d. The referee supplies the justification: "one independent chain per transverse coordinate and only edges on the slab" (line 54), and the same line gives k < 2h/d "for each d >= 1". The statement's reading is consistent with both; it is now flagged in a remark `Reading of the distance (the transcriber's)` in `k-fermi-element`. k-plateau uses d only through k-fermi-element and the tail-band estimate "at axial distance at least d"; no change.
4. **k-sumrules step 9 (O4), second-derivative line.** The report (line 39) says: "Differentiate the sum of occupied eigenvalues twice ... internal pairs cancel, giving 2 sum |(v_j)_ik|^2/(E_k-E_i) = Tr(P[X_j,[H,X_j]])". The referee (line 118) says: "The second derivative of the occupied sum is zero. The surviving denominators ... are negative, which gives the displayed positive f-sum on the other side." The line "What remains is Tr(P H''(0)) - 2 sum ... = 0" is assembled from those two passages (I checked it by hand: sum_{i occ} [H''_ii + 2 sum_{k != i}|H'_ik|^2/(E_i-E_k)], internal pairs antisymmetric); it is not displayed in either. The step did not say so; corrected: it now says that the line is assembled by the transcriber from the report's words and the referee's remark.
5. **k-two-pivot.** The brief's premise does not match the report. In the report, "volume-uniform" occurs once, in the odds sentence (line 23: "about one in three for a volume-uniform strict gain"); the sentence of the proposal itself ("A targeted result would be a strict improvement over the independent weak-tail upper envelope on a set of logarithmic pivot heights of positive area") does not contain it. So the node was right not to have it in the conjecture. But the node's statement said "There is a two-successive-pivot tail inequality ... and gives a strict improvement", an existence assertion that the report does not make ("I would attempt ...", "A targeted result would be ..."). Corrected: the statement now quotes the report's two sentences verbatim, and keeps the odds sentence as it was (with "volume-uniform").
6. **k-entropy.** Status accepted. The statement's only external input is the finite-dimensional inequality ||[A, log B]||_1 <= Hb(p) for B positive definite (or log on the support), 0 <= A <= B, Tr A = p, which is what the referee re-derives (REVIEW8 lines 101 to 106) and checks sharp (108). The unproved scope row (line 20) is in the remark `Not refereed.`, with the right line numbers; the remark `Repair.` records the positive-definiteness repair. No statement in the node uses a Stottmeister or Hirche-Tomamichel statement beyond the finite-dimensional inequality. One residue: the referee's derivation is "from the finite-dimensional layer cake as quoted", and that layer cake is itself the supplied note's quotation of Cheng-Liu (REVIEW8 line 99: "The original theorem and its extensions were not independently checked"). The node says this in the `Not refereed.` remark ("the original theorems were not independently checked"). Fine.

## Referee repairs, one by one

| repair | where applied | verdict |
|---|---|---|
| Fermi-sea tail: expectation over Gaussian disorder at every positive strength | k-fermi-tail statement ("The expectation is over the Gaussian disorder, at the given strength sigma > 0") and remark `Repair.` | applied |
| explicit element bound for d >= 4, with 1/4 at every distance | k-fermi-element (c), (d) and statement of the 1/4 bound; remark `Repair.` | applied; (b) states kappa-hat < 2h/d for every d >= 1 as the referee says |
| ballistic constants: 1/3 only for Cesaro populations; 2J^2 t^2 per coordinate at individual times | k-moment (b), step 2.3, remark `Repair.` | applied; the "factor 1/3 cannot be carried over" sentence of REVIEW8 line 124 is in step 2.3 |
| entropy <= 2 log(3+2J|t|) + 2 sqrt2 with the positive-definiteness hypothesis | k-entropy external input, (d), steps 1.3/2.2, 1.6/2.3; remark `Repair.` | applied; coth(a/2) <= 1 + 2/a, a = (1+J|t|)^{-1} checked (3+2J|t|, 2 sqrt2) |
| weak-tail obstruction for the scalar product comparison only | k-weak-tail scope paragraph, remark `Repair.` | applied; "4M comparison is to the ordered axial or square-escape limit" is in (c) |

## Numbers checked digit by digit

* Cut-interference bound (w/2T)[2+log(T/w)], w = M/sigma: the statement (1) is `M/(2 sigma T) [2 + log(sigma T / M)]` for T >= M/sigma; the integral in step 1.3 gives W/2 + (W/2) log(T/W) + W/2 = (W/2)[2 + log(T/W)] (I redid the three pieces); at JT = 1024, J w = 0.398942/2.309 = 0.172776, value 8.4363e-5 x 10.6875 = 9.016e-4 (matches the file's 9.016e-04 and the referee's 0.0009016149993...); at 2048, 4.800e-4. "Below 0.000902" and "below 0.000481" hold. "Previously 0.01624" is as the report says (one page line 17).
* Benchmark (4): 0.01528 and 0.000203 are the upper roundings of the referee's 0.01527356836... and 0.000202874796... at (d, l) = (11, 4), (100, 33). Branch integrals 2, log(c/k), 1/2 (I redid them: 2Mk, Mk log(c/k), M L b0^2/(2c^2) = Mk/2): 5/2. Correct.
* (1): at u = 1.6, r = 11 I get 0.05921 (referee 0.05921620973...), below 0.060.
* O_h(1/d) plateau bound: (6) matches the report term by term (E k + 2(K-E) M Q0^d/(1-Q0) + 2 e^{-(K-4h)^2/2}); K = E + d; benchmark E = 4, Q0 = 0.854834, K = 12, d = 100: 0.03431245672... < 0.03432 (referee line 64). Q0 = 4/(.96 12^{3/4}) = 0.6462... as the referee says.
* (8): C_m = min{sqrt m, 1 + sqrt e log 2 + log sqrt(2m/pi)}; b/a = sqrt(2m/pi) checked; Gamma_441 = 4.961537585..., 8.081901823... as the referee.
* Retention: sqrt(0.490328) = 0.70023, sqrt(2 x 0.490328) = 0.99028, below 0.70024 and 0.99029.
* (12), coefficient (2M)^d d^{d-1}/(d-1)!, root 2Me = e sqrt(2/pi), ratio e/2 to 4M = sqrt(8/pi): checked.
* 60/19 and 19/60: 1/6 - 1/120 = 19/120, times 2 = 19/60; 4D_jT/sqrt3 by layer integration: checked.

## Per node

### k-fermi-tail: faithful
| location | source | what differed | severity | action |
|---|---|---|---|---|
| (statement, steps 1.1 to 1.8) | REPORT8 lines 5-10, 41-45; REVIEW8 32-48 | nothing; all constants, ranges, the benchmark and the referee's repair agree | | none |

### k-fermi-element: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| remark (new) | lines 5, 56, 58; REVIEW8 54 | the identification of the multiplier coordinate with the one attaining the sup-distance is the transcriber's reading, not stated in the report | C | corrected (labelled remark) |
| step 1.1 | REPORT6 (7a) | cited "the commutator identity of c-resolution" without display; rename table gives (7a) = c-resolution (3) | C | corrected |
| statement (a)-(d), steps 2.1-2.6 | lines 49-70, 84 | nothing else; (4), the three branches, c >= kappa-hat, d >= 4, 1/4, l = d/3 all agree | | none |

### k-plateau: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead, dagrows | cites in statement and proof | `c-plateau` listed as dependency but cited only in the `Scope` remark | C | corrected (removed from head and dagrow) |
| statement, proof | lines 72-82; REVIEW8 60-64 | nothing; (5) and (6), E = 5+12h, Q0, K >= E, benchmark all agree. The tail-band estimate is a hypothesis in (b) with its sources named | | none |

### k-cut: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, definition of X_T | lines 88, 95 | the lattice definition (integral of Re<psi_-, D psi_+>) was in the statement as the definition; the report has only the eigenbasis formula | C (the mathematics agrees on a patch) | corrected (statement = report's formula; integral form in remark `Lattice form`, labelled the transcriber's) |
| steps 1.4, 2.3 | lines 95, REVIEW8 80 | used psi_+- of the removed definition | C | corrected |
| remark `Scope` | one page line 17 | "several cuts cost at most the number of cuts times the bound" and "do not bound within-band dynamics" are not in the report or the referee (REVIEW8 line 82 mentions N-1 cuts only for REPORT3 (26)) | C | corrected (both deleted) |
| remark `Check` | cut_check.out | claimed the difference was "larger than the E cross column" for all windows; false at JT = 16 | C | corrected |
| nodehead, step 2.4 | brief item 6 | `in-averaging` was in the dependency list but never cited in the proof | C | corrected (cited at "one-site averaging") |
| step 1.6 | REPORT3 (24)-(26) | cited as "equations (24)--(25) of REPORT3" | C | corrected (now `\nref{f-cut} (1)`, `(2)`, `(4)` per rename/f.md; the original numbers kept in parentheses) |
| statement (2), "(T>0)" | line 103 | the report states (8) with no range of T; the node adds "T > 0". It follows from the proof (|sin| <= 1, no use of T >= W) | C | left, see below |
| provenance "§3 (lines 70 to 95)" | REVIEW8 | section heading is line 68 | C | left |
| statements (1), (2), steps 1.1-1.9, 2.1-2.5 | lines 88-116; REVIEW8 68-95 | nothing else; (7), min{1/2, W/(2s)}, Gamma_m, m eta_1^2/(2 sigma^2) = 1/2, all three integrals agree | | none |

### k-sumrules: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead | brief item 6 | `in-rage` listed but not cited in statement or proof | C | corrected (cited at the scalar Cesaro identity, step 1.6/2.3) |
| step 9 (2.2) | line 39; REVIEW8 118 | the second-derivative line is assembled (see point 4) and the step did not say so | C | corrected |
| statement (a)-(d), steps 1.1-1.9 | lines 29-39; REVIEW8 110-118 | nothing else; 16J^2, 4J^2, 8J^2, 8 inf_c, 2J^2 Lip^2, +J axial adjacency, the kernel in (3) all agree | | none |

### k-moment: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead, dagrows | cites | `k-sumrules`, `in-averaging` in head but never cited in statement/proof; `h-spatial` cited only in a remark | C | corrected (nrefs added; h-spatial removed from head and dagrow) |
| step 1.2 (2.2) | line 120 | omitted the report's sentence "This obtains the position observable associated to O1 with the oscillatory kernel retained exactly" | B | corrected (restored, citing k-sumrules) |
| step 1.7 (2.3) | REVIEW8 130 | the node writes Im L^{-1} = L^{-1} B L^{-*}; the referee writes L^{-*} B L^{-1}. Only the determinant is used; the node's order is the correct one (L^* - L = 2i B) | C | left |
| statement, (a)-(d), steps | lines 120-141 | nothing else; 4/3, J^2T^2/(3r^2), 2J^2t^2, 4D_jT/sqrt3, 19T^2/60 (so 60A/(19T)), pi^2, 18 pi^2 J^2 W^2 s^2 ceil(2K/s) agree | | none |

### k-entropy: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (d), step 2.4 (of 1.6) | line 172; REPORT4 (6); rename/h.md | the report's constants U_0, q, beta = -(1/2) log q were written as "of h-spatial" but h-spatial has mathcal U, nu, theta = -log nu (rename table h.md: U_0 -> mathcal U); rename/k.md said these letters were kept | C | corrected (statement and proof now use mathcal U, nu, theta/2 and say how they correspond; e^{beta} = e^{theta/2}; rename/k.md updated) |
| remark `Not refereed.` | REVIEW8 lines 101-108 | "(lines 108)" typo; the referee's density matrices rho, sigma_0 were written with varrho and sigma_0, clashing with the node's varrho_v and with sigma | C | corrected (varsigma_1, varsigma_0) |
| remark `Scope` | line 172 | "bounded entropy is proved only for sigma/J >= 11.85" | C | corrected ("proved here only") |
| statement (a)-(d), steps | lines 145-172; REVIEW8 138-152 | nothing else; (1), (10), the centers, the branch min{Hb/2, 2 sqrt(...)}, the global constant 2(sqrt(sigma^2+4J^2)+4J), exp(4eJ|t| - |x-o|_1), (11), 2 log(3+2J|t|) + 2 sqrt2 agree | | none |

### k-retention: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c) | lines 188-193 | "For every projection D of rank m that commutes with B(t)": the report says "any optimizing projection D commuting with B" (and the referee: "an optimizer commutes with B"). Widened hypothesis | A (hypothesis) | corrected ("any optimizing projection D (of (1) or of the positive-threshold hockey stick) commuting with B(t)") |
| rest | lines 174-201 | nothing; (1), Cesaro limit, sqrt m Lipschitz, 1/gamma rank, (3), 0.70024, 0.99029 agree | | none |

### k-weak-tail: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead, dagrows | cites | `h-certificate` listed but cited only in the `Scope` remark | C | corrected (removed) |
| statement, proof | lines 203-218; REVIEW8 164-168 | nothing; alpha = 2Mh, min{1, alpha/theta}, alpha^s/(1-s), s = 1 - 1/log(1/alpha), e alpha log(1/alpha), (12), (2M)^d d^{d-1}/(d-1)!, 2Me = e sqrt(2/pi), e/2 agree | | none |

### k-corner: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead, dagrows | cites | `k-cut` cited in step 2.1 (the occupation f_epsilon) but not in the dependency list | C | corrected |
| step 5 (2.1) | rename/k.md | used D_y for the site projection; the table renames D_x to Lambda_x (D is the observation projection mathcal D) | C | corrected |
| statement (a)-(c), steps | lines 222-243; REVIEW8 174-183 | nothing; signs, factor 2, sigma^{-1} for sigma^{-2}V, 1/(4 sigma^2), 2 M sqrt e kappa-hat/sigma, eta_* = pi M kappa/sqrt e agree | | none |

### k-two-pivot: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement | line 23 | stated "There is a two-successive-pivot tail inequality ... and gives a strict improvement": an existence assertion; the report writes "I would attempt ..." / "A targeted result would be ..." | A (changes what is asserted) | corrected (the report's two sentences quoted verbatim; odds sentence unchanged, with "volume-uniform" as in the report) |
| provenance | REVIEW8 170 | "(lines 170)" | C | corrected |

## Unresolved

1. **k-cut check table: escape - 2*lower.** In `cut_check.out` the columns `escape` (the sampled Cesaro mean of the exterior population) and `2*lower` (twice the lower-band part, per `cut_check.py`) differ by -0.0021, -0.0020, +0.0095, +0.0119, +0.0115 at JT = 16, 64, 256, 1024, 2048; the report's (b) says |escape - 2 lower| = |E cross| <= (the bound), and the file's bound is 3.5e-2, 1.1e-2, 3.1e-3, 9.0e-4, 4.8e-4. For JT >= 256 the difference exceeds the bound. The file's own `E cross` is 1e-4 or less there. By the code, escape - 2*lower = (upper - lower) + cross sample by sample, so the discrepancy is in (upper - lower), whose expectation is zero by the reflection of part (b) for the exact ensemble. The 41x41 patch is open, odd side, launched at the centre, cut at 0; the file prints no error bar for these two columns and was run with 24 samples. I cannot tell from the file whether this is sampling noise, a finite-patch effect (open boundary, patch size relative to the Cesaro window JT >= 256), or a fault of the check script. Nothing in the node draws a conclusion; the owner may want to rerun with more samples and a standard error for (upper - lower).
2. **k-cut (2), "(T>0)".** The report states (8) without a range of T; the node adds T > 0 (true by the proof). Not removed.
3. **k-moment step 7 (2.3).** `Im L^{-1} = L^{-1} B L^{-*}` against the referee's `L^{-*} B L^{-1}`; the determinant is the same.
4. **REPORT-to-REPORT citations left as they are.** k-plateau: "REPORT2 §7" (cavity estimate and disjoint-pole argument), "REPORT2 §3.6" through `s-remainder`; k-fermi-tail/element: REPORT6 (7)-(7a) now given as `c-resolution` (1), (3). Section-level citations ("REPORT2 §7", "REPORT4 §3") are not display citations; the rename tables of s and h give section-to-node maps only for some; left. k-weak-tail cites REPORT2 (13)-(14) through `s-coefficient` ((13) = (1) there; (14) is the formula for C_d inside it): consistent with rename/s.md.
5. **`tools/dag.py check` and `emit` not run** (permission denied for this account).
6. The `dagrows` row of k-cut still says in its Checks field "owner's sampled check ... supports (2) but does not prove it". The file shows the sampled E|cross| below the bound at all five windows; "supports" is as far as that goes. Left.

## Counts

Displays and formulas compared with the source (statement displays, labelled constants and benchmark values, and proof-step formulas): about 95 (fermi-tail 7, fermi-element 9, plateau 7, cut 15, sumrules 10, moment 13, entropy 13, retention 7, weak-tail 8, corner 10, two-pivot 0).

Corrections by severity: A 2 (k-retention statement (c) hypothesis; k-two-pivot existence assertion), B 1 (k-moment omitted sentence), C 18 (including the k-sumrules step-9 sentence) (dependency lists of k-cut, k-corner, k-moment, k-plateau, k-sumrules, k-weak-tail; k-cut definition/remark/check-sentence/citation; k-entropy symbols and typos; k-corner D_y; k-fermi-element citation and new remark; k-two-pivot line number; review record of k-cut; rename table of k).
