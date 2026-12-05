# Audit of prefix q (REPORT21, REVIEW21): open strips of width W

Method: each statement, display and proof step of the ten nodes was compared with REPORT21 and REVIEW21 through `consolidation/rename/q.md`; the digits of the constants of `q-crossing` and `q-gap` were compared one by one; the review records were compared with REVIEW21 (line numbers checked against the file); every `\nref` was checked against the cited node's own text and against the head. Dependency lists were compared by script (head against the `\nref` of statement and proof, remarks excluded).

## The eight points of the brief

1. **No uniformity in W.** None is stated or suggested where the report and the referee give none. Width-independent: the elementary floor (every h), the constants (3) of `q-confinement` at h <= 20/237, the bracket of `q-lattice` (2). Everything else carries its W-dependence in a Scope remark. One wording suggested a fixed-W qualification not in the report (`q-lattice` (c), "at fixed W"); removed.
2. **q-reduction.** States the implication only; (1) = (43) is displayed as a hypothesis and said to be unproved. No node uses its conclusion: `q-gap` and `q-crossing` cite it in remarks (the example, the pointer to the open question); `q-open` lists it.
3. **Literature.** Every use is `\nref{in-strip}` and matches its statements (a) to (e). Two proofs pointed at `q-stationary` step 1.2 or 1.4 for the hypotheses (A) to (C) and the pure point spectrum; now they cite `in-strip` and REVIEW21.
4. **The two deviations from NODEMAP.** (29) to (31) are proved in `q-rate` (c); the two-port identities (18) to (20) are proved in `q-rate` and restated in `q-ladder` (d). No statement changed by the moves; REVIEW21 accepted statement 3 lists "compact-band smoothing/tilting constants in (29)-(31)" under the `q-rate` item, and accepted statement 7 says the identities "also hold as scoped above". The review records say so.
5. **The repair.** Continuity, algebraic simplicity and uniqueness of the peripheral eigenvalue of lambda(E) (REVIEW21 lines 84 to 87) and the order of limits in (39) (lines 7, 137) are transcribed as written and marked as the referee's in `q-rate` (statement (b), (d), step 1.7, remarks Repair and Scope).
6. **Readings.** q-gap "range" (max minus min of the left quotient log stretch) and "exceptions" (smaller than any inverse power; shown for both tails), q-lattice lattice case of (5), (6), and the lattice results applied to the strip as an induced graph (`q-confinement`, `q-abel`) are all marked as readings. None strengthens a statement. One gloss was attributed to the wrong author (see `q-confinement`).
7. **Constants.** Compared digit by digit in `q-crossing` and `q-gap` (32768/128 = 256; 34 H_+, 32 H_+; 2^16 pi (1+H)^2/(a_0 v_nu), 2^18 pi/(a_0 v_nu), 1/1000, 1/24, 19/10, sqrt2 h): identical. The constants of `q-confinement` (0.646253374376..., 0.999886167850399..., .999887, 17^4 < e^16, 8^4 at y = 7) are identical to the referee's.
8. **Dependencies.** Heads and dag rows agree. In the bodies, nine `\nref` were not in the head or pointed to a node that is not a dependency (listed per node); all changed to `\texttt` or to the true source. One head entry is not used by the body (see Unresolved 1). No refereed node depends on an unrefereed one (all dependencies are accepted, checked, or the input `in-strip`).

## q-abel: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (d), steps 1.1 to 2.4 | REPORT21 section 3; REVIEW21 30 to 36 | identical (2a_eta <= r <= 2 log k_0, concavity, finite-slab comparison (3)) | none | faithful |
| Reading remark (a-slab, a-width applied on the strip as an induced graph) | REVIEW21 36 | consistent | none | faithful |
| step 2.4, sentence on the lower bound h^4 p b_1^2/(4W) | REPORT21 section 3 | the sentence is ambiguous (reads as if the bound were not multiplied by E||H_R||_F^2); it is copied as printed | C | left (Unresolved 4) |

## q-stationary: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c), "although Q decays exponentially (\nref{q-confinement})" | head | q-confinement is not in the head and depends on q-stationary in turn | C | corrected (\texttt) |
| statement (b), d >= 2 | REPORT21 section 4 | the restriction d >= 2 is the report's; it weakens, not strengthens | none | left |
| statement (a) to (c), steps 1.1 to 1.6 | REPORT21 section 4; REVIEW21 38 to 42 | identical (norm one, traces -2cos(l pi/(W+1)), C_0 = 4/sin(pi/(W+1))) | none | faithful |

## q-confinement: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.1 (2,2), "(A), (B), (C) verified in q-stationary step 1.2" | REVIEW21 19 | q-stationary is not a dependency; the referee verified (A) to (C) | C | corrected (referee, in-strip) |
| step 1.7 (2,2), "q-stationary step 1.4 via in-strip (d)" | REVIEW21 | same | C | corrected (in-strip (d)) |
| step 1.9, `\nref{a-width}` twice | head | attribution only (the comparison is extended, not used) | C | corrected (\texttt) |
| step 1.5 and Scope, `\nref{q-lattice}` | head | q-lattice depends on q-confinement | C | corrected (\texttt) |
| Reading (i), "monotone in the induced subgraph" | REVIEW21 50, 52, 56 | the mechanism is the transcriber's gloss and was presented as the referee's | C | corrected (said so) |
| constants (1) to (4), (5) to (15) | REPORT21 sections 5, 6; REVIEW21 48 to 58 | identical | none | faithful |

## q-lattice: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| provenance, "summary item 6" | summary | item 5 | C | corrected |
| statement, "h-spatial (c) through q-confinement (c)" | head | h-spatial is not in the head | C | corrected (\texttt, as in q-confinement (c)) |
| statement (c) last sentence, "at fixed W" | REPORT21 section 7 | the report says only that the error need not tend to zero in W at fixed h | C | corrected (deleted) |
| a-width in the head | | not cited in statement, proof or remarks | C | left (Unresolved 2) |
| (16), (17), thresholds 1616 sqrt v e^{-v} etc. | REPORT21 section 7 | identical | none | faithful |

## q-ladder: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| (d), step 1.3 (twice), Scope: `\nref{q-stationary}` (4 places) | head | not a dependency | C | corrected (\texttt) |
| (a) to (c), constants [(3+sqrt5)/2]^n, 2 epsilon^2/(sqrt(h^2+epsilon^2)+h), 3/8, 3/4 | REPORT21 section 8; REVIEW21 44 | identical | none | faithful |

## q-rate: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.5 (2,2), "hypotheses verified in q-stationary step 1.2" | REVIEW21 19 | q-stationary is not a dependency | C | corrected (referee, in-strip, \texttt) |
| step 1.7, Repair remark: "no change to (5) or its constants" | REVIEW21 84 ("(21)") | (21) is display (4) here | C | corrected (two places) |
| step 1.9 sub-step, "(REVIEW21: each of the two discarded seam costs is bounded as printed.)" | REVIEW21 | no such sentence | C | corrected (deleted) |
| repair of continuity and simplicity; order of limits | REVIEW21 84 to 87, 137 | transcribed as written, marked as the referee's | none | faithful |
| moved displays (29) to (31), now in part (c) | REPORT21 section 10 | statement unchanged | none | faithful |

## q-crossing: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.1, "q-rate step 1.13 (the Markov law of step 3.1 there)" | q-rate | the Markov law is in step 1.12 (2,2), sub-step 3.1 | C | corrected |
| step 1.5, "step 3.1 of 1.12" | q-rate | the finiteness of (6) is step 3.1 of step 2.1 of step 1.12 | C | corrected |
| statement (d), "relative-error bound (6) of step 1.8" | step 1.8 | the relative-error bound is (9) | C | corrected |
| step 1.9, "q-rate (5), (7), (8), (9)-(11) here" | | there is no (9) to (11) here; the displays used are q-rate (5) to (8), (6) to (9) and (1) of this node | C | corrected |
| Reading, (6), (7) write Lambda^{n-1} | REPORT21 (32), (33) write lambda^{n-1} | at the marking energy lambda(E) <= Lambda, so weaker; not said | C | corrected (said, item iv*) |
| intermediate (27), exponent 5/6 and floor (28) | REPORT21 section 10; REVIEW21 113 | not stated (Reading (v)); omission, no effect on any statement | B | left (Unresolved 3) |
| constants 32768/128, 34 H_+, 16, 4, 33, 1/2 | REPORT21; REVIEW21 123 | identical | none | faithful |

## q-gap: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| provenance, "summary item 5" | summary | item 3 | C | corrected |
| statement, "0 < a_0 <= 1" | REPORT21 section 13; REVIEW21 | a_0 <= 1 is not stated; the source gives a_0 = c_min l_nu / R_s with a_0 > 0 | C | corrected ("a_0 > 0") |
| head lists q-confinement | proof | not cited in statement or proof | C | left (Unresolved 1) |
| (42), (44), 2^16, 2^18, 1/1000, 19/10, sqrt2 h | REPORT21 section 13; REVIEW21 141 to 157 | identical digit by digit | none | faithful |
| "range", "exceptions" | step 1.3, 2.2 | readings, flagged | none | faithful |

## q-reduction: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| end of the statement, `\nref{q-open}` | head | q-open depends on q-reduction: a cycle | C | corrected (\texttt) |
| step 1.3, intermediate epsilon_eta with a factor 1/2 | REVIEW21 159 (sqrt2 h e^{-19H/10}/eta) | the transcriber's derivation was stronger than the printed bound by a factor 2 | C | corrected (printed bound used, the factor dropped) |
| statement: implication only, (1) a hypothesis; (b) the 4 x 4 example, limit -1/4 | REVIEW21 159, 190 | identical | none | faithful |

## q-open: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| items (1) to (4); odds 60%, 35%, 50%, 25% | REPORT21 sections 15, 16; REVIEW21 161, 190 | identical; the odds are the author's, labelled subjective | none | faithful |

## Reviews, rename table, dagrows

| file | what differed | severity | action |
|---|---|---|---|
| `reviews/q-*.md` | line numbers (7 to 13, 19, 22, 36, 44, 84 to 87, 137, 159, 161, 165, 169, 173 to 190) agree with REVIEW21; verdicts, repairs and scope sentences agree | none | faithful |
| `consolidation/rename/q.md` | the report's local tangent t (section 8 step 1) written theta' in q-rate had no row | C | corrected (row added) |
| `consolidation/dagrows/q.md` | statements and dependencies agree with the heads | none | faithful |

## Unresolved

1. `q-gap`: the head lists `q-confinement` but statement and proof do not cite it. It is arguably transitive (through the `q-crossing` floor). Not edited, because dag.md is the owner's and the head would then disagree with it. The owner decides whether to drop it from the head, the row and dag.md.
2. `q-lattice`: the head lists `a-width`, but the node text never cites it (the strong-disorder bracket (17) is inherited from `a-bracket`, whose own proof uses it). Not edited; the owner decides whether the head entry stays.
3. `q-crossing`: the report's intermediate bound (27) (exponent 5/6, floor (28)) is not stated; REVIEW21 verifies it. A deliberate omission; recorded in Reading (v).
4. `q-abel` step 2.4: the sentence on the lower bound h^4 p b_1^2/(4W) is ambiguous in the report and copied as printed.
5. `q-lattice` (5), (6) in the lattice case: `q-confinement` states them for the strip only; the node uses the lattice case as the report's reading (REVIEW21 accepts "use (12) twice"). Marked as a reading in `q-lattice`; the owner may want a node statement.
6. `q-reduction`: "retained marks" are not enumerated by the report at (43); the node takes the upper-gap marks at H = d^alpha as REVIEW21 says. Marked as a reading.
7. The strip results rest on `in-strip` (Macera and Sodin, Goldsheid read at the level of their statements by the referee); neither original was consulted.

## Counts

Displays and formulas compared: about 190 (statements: 10 nodes; proof steps and remarks: about 110).

Corrections by severity: A 0. B 0 corrected, 1 left (`q-crossing` (27)). C 23 corrected (`q-stationary` 1; `q-confinement` 5; `q-lattice` 3; `q-ladder` 1; `q-rate` 3; `q-crossing` 5; `q-gap` 2; `q-reduction` 2; `rename/q.md` 1; some in more than one place) and 3 left (Unresolved 1, 2, 4); one further wording item (a_0 <= 1) is included above.

## Command output

    nodes/test.sh q
    COMPILED: paper/build-test/test-q.pdf (66 pages)
    --- undefined references/commands:
    1                     (font-shape warning only: Commissioner-var)
    --- overfull hboxes wider than 5pt:
    --- missing characters:

    tools/dag.py check
    (q lines: none)
