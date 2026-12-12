# Brief for node writers, campaign 5 (reports 56, 57, 58)

Read `consolidation/NODE_BRIEF.md` and then `consolidation/NODE_BRIEF3.md` in full first: their rules of
format, of faithfulness and of LaTeX bind you unchanged. This file says only what is different.

ROOT = `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Use absolute paths.

1. **Several prefixes share one report.** Your rows are those of `consolidation/NODEMAP.md` whose id starts
   with your prefix; the `from` column names the sections of the report that each node holds, and the header
   of NODEMAP ("Campaign 5") says which sections belong to which prefix. Other agents are writing the other
   prefixes of the same report at the same time. Cite their nodes by id with `\nref{<id>}` (the ids of NODEMAP
   are fixed and will exist); do not write, read or wait for their files. Read the whole report and the
   whole referee report all the same: your sections use notation and constants fixed elsewhere in it.

2. **Which earlier statement is which node.**
   REPORT56: Lemmas 1, 2 and the averaging convention `oc-ports`; Lemma 3 `oc-interface`; Lemma 4 `oc-cells`;
   Lemma 5 `oc-tiles`; Lemmas 6, 7 `oc-screening`; Lemma 8, Corollary 9 `oc-jumps`; Proposition 10,
   Corollary 11 `oc-planar`; Lemmas 12, 13 `el-rectangle`; Lemmas 14, 15 `el-central`; Lemma 16, Theorem 17
   `el-theorem`; Corollary 18 `el-window`; Corollary 19 `el-test`; O1, O2 `el-obstructions`.
   REPORT57 (the numbering A1 to A14 of REVIEW57 section 7): A1 `mf-symmetry`, A2 `mf-launch`, A3
   `mf-estimates`, A4 `mf-confinement`, A5 `mf-convergence`, A6 `mf-windows`, A7 `mp-hopping`, A8 `mp-axial`,
   A9 `mc-channel`, A10 `mc-diamond`, A11 `mc-chiral`, A12 `mc-third`, A13 `mc-times`, A14 `mc-modes`.
   REPORT58 (the numbering A1 to A19 of REVIEW58 section 6): A1 `me-spectral`, A2 `me-gap`, A3 `me-moments`,
   A4 `me-certificate`, A5 `mk-marker`, A6 `mk-clean`, A7 `mk-small`, A8 `mk-test`, A9 `mk-escape`, A10
   `mk-third`, A11 `mt-moment`, A12 `mt-windows`, A13 `mt-gaplaw`, A14 `mt-times`, A15 `mt-channel`, A16
   `mw-obstruction`, A17 `mw-weight`, A18 `mw-short`, A19 `mw-drift`. The Ten Martini theorem is the input
   `in-tenmartini` (already written).

3. **Final wording.** For an `accepted` or `checked` node the statement is the referee's: REVIEW56 section 4
   (Statements 1 to 4) for REPORT56, REVIEW57 section 7 (A1 to A14) with the repairs R1 to R4 of its section
   4, REVIEW58 section 6 (A1 to A19). Where the referee's wording refers to a display, a constant or a
   definition of the report ("with the constants of 5A item 4", "(7.1)", "as in the report"), write that
   display, constant or definition out in the statement from the report: the statement of a node is
   self-contained. Nothing may be added to it that the referee's wording and the report passages it names do
   not contain. For REPORT56 the lemma nodes (which REVIEW56 section 4 does not word) take the statement of
   the lemma from the report, with the verdict of the component table of REVIEW56 section 1. The proof is
   the report's proof of those sections, in numbered steps, with every repair of the referee applied and
   recorded in a `Repair.` remark.

4. **Dependencies.** The referee's lines "Nodes used:" (REVIEW57) and "Uses:" (REVIEW58) and the
   "Dependencies" lines of REVIEW56 section 4 say what each accepted statement rests on; map them with item
   2. They must agree with the `\nref` citations inside your statement and proof: if the report's proof of
   your section uses a result that the referee's line does not list, cite it and say so in your final
   message. A node of status `accepted` or `checked` may depend only on nodes whose status in NODEMAP is
   `accepted`, `checked` or `input`. It must not cite a `draft` node inside its statement or proof: a
   definition that the report places in a section that is recorded as `draft` (for example the constants of
   REPORT57 5A item 4, used by 5H) is restated in the accepted node, with a remark saying where the report
   has it.

5. **Draft nodes** (`md-*`, `mc-transfers`, `mc-fibres`, `mw-wall`, `el-field`). Transcribe the statement
   and the proof steps as the source has them; the status is `draft`. The first remark is `Not refereed.`
   and says exactly what the referee did not verify, quoting the row of the referee's table of drafts
   (REVIEW57 section 8, REVIEW58 section 7) and, for REPORT57, what its section 9 says a second round would
   have to supply. No second round was commissioned (owner's decision of 2026-12-12). For `mw-wall` the
   statement is conditional and the condition is the first sentence of the statement. For `el-field` the
   source is the referee report REVIEW56b itself: say in the provenance that it is the referee's own
   finding and that no other model has read it. Where a draft claims that an earlier node "transfers", name
   the node by `\nref` and state what is claimed for it, in the report's words; do not restate the earlier
   node's theorem with phases as if it were proved.

6. **Notation.** `dictionary-body.tex` has a new section, "The lattice in a magnetic field", written for
   these reports: read it. The letters $A$ and $H$ stay reserved for the lattice without field; write
   $A_\phi$, $H_\phi$, $\widetilde H_\phi$, $K_\phi$ for the objects with field (a node may drop the index on
   $K$ after saying so in its statement). $\lambda=\sigma/J$ without argument is allowed in `me`, `mk`,
   `mt`, `mw` as the dictionary says. Decide every other symbol of the report in
   `consolidation/rename/<p>.md` as NODE_BRIEF (a) says; keep the report's letter wherever it does not clash
   with a reserved symbol, so that the prefixes of one report agree with each other. A reserved letter used
   by the report for a local object ($M$, $R$, $d$, $F$, $\tau$, $\xi$, $T$, $\kappa$ and so on) is renamed
   or declared local in the statement; list each such case in your rename file.

7. **Computer-assisted statements.** Name the program and the command that reruns it, say in a `Check.`
   remark what the referee recomputed independently and what rests on the author's programs (in the
   referee's words), and never call a floating-point or sampled number a certificate. Two-site and
   three-site computations are checks of formulas and are called that.

8. **Literature.** Cite in words by author and year, in remarks, with the level at which the report or the
   referee says it was read; an attribution that the referee makes from memory is recorded as the
   referee's recollection. Put every such reference in your final message under "for the bibliography".

9. **What you run.** `nodes/test.sh <p>` until it prints `COMPILED` with no undefined command, no missing
   character and no overfull box wider than 5 pt. Do **not** run `tools/dag.py assemble`, `tools/dag.py
   check`, `tools/dag.py emit` or `paper/build.sh`: the owner runs them when all prefixes are written. No
   git commands.

10. **What you touch.** Only `nodes/<p>-*.tex`, `reviews/<p>-*.md`, `consolidation/rename/<p>.md`,
    `consolidation/dagrows/<p>.md`.

11. **Final message.** The nodes written with their statuses; the output of `nodes/test.sh <p>`; every
    reading you supplied (rule 11 of `CLAUDE.md`: marked in a remark, never strengthening); every dependency
    on a node that is not `accepted`, `checked` or `input`; every place where the referee's wording and the
    report differ and which you followed; "for the dictionary"; "for the bibliography"; anything unresolved.
