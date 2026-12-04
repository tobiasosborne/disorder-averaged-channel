# Brief for transcription auditors (pass 3)

A research report was transcribed into node files by another agent. You check the transcription
against the source, line by line, and correct transcription errors. You do not judge the mathematics of
the report and you do not improve it. You have not seen the writer's reasoning and you should not trust
the node files: the source report and its referee report are the authority.

ROOT = `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Use absolute paths.

The failure this audit exists to catch: a node file that states something the report does not state, or
states it with a different constant, exponent, sign, inequality direction, hypothesis or range.

## Read

1. `ROOT/consolidation/NODE_BRIEF.md` (the rules the writer worked under), `ROOT/dictionary-body.tex`,
   `ROOT/nodes/macros.tex`, `ROOT/consolidation/NODEMAP.md`.
2. `ROOT/consolidation/rename/<p>.md`: the writer's table of renamed symbols and renumbered displays.
3. The source report and its referee report in `ROOT/theory/large_t/`, in full.
4. Every `ROOT/nodes/<p>-*.tex` and `ROOT/reviews/<p>-*.md`.

## Check, for every node

1. **Statement against source.** Each formula, constant, threshold, exponent, sign, inequality
   direction, hypothesis, quantifier and parameter range in the statement is in the report (or in the
   referee's repaired version), identical up to the renamings of the table. Compare character by
   character; recompute nothing.
2. **Proof against source.** Each step corresponds to a passage of the report; each formula in it is
   identical to the report's up to renaming. List any passage of the report's proof that the node
   omits, and any step of the node that the report does not have.
3. **Referee.** Every repair the referee required is applied in the statement and proof, and recorded
   in a remark. Everything the referee judged wrong is absent from the statement. Nothing that the
   referee did not review sits inside the statement of a node whose status is `accepted` or `checked`
   (it must be in a `Not refereed.` remark). The review record `reviews/<id>.md` quotes the referee
   correctly, with the right section and line numbers.
4. **Status and scope.** The status in `\nodehead` equals the status in NODEMAP. Sampled numbers are
   called sampled. Two-site and three-site computations are called checks of formulas.
5. **Notation.** No reserved symbol of the dictionary is used with another meaning. A symbol is used
   with one meaning throughout the node. Every local symbol is defined before use.
6. **Dependencies.** The fourth argument of `\nodehead` lists exactly the nodes cited by `\nref` inside
   the `statement` and `proof` environments (citations that occur only in remarks are not
   dependencies; the word `dictionary` may appear). Every `\nref{...}` names an id in NODEMAP. The row of
   the node in `ROOT/consolidation/dagrows/<p>.md` has the same dependency list and a one-line statement
   that agrees with the node.
7. **Cross-references to other reports.** Where the node cites a display or section of another report in
   the form "REPORT2 (10)", look up `ROOT/consolidation/rename/<q>.md` for that report (prefixes: e =
   REPORT, s = REPORT2, f = REPORT3, h = REPORT4, l = REPORT5, c = REPORT6, g = REPORT7, k = REPORT8,
   w = REPORT9, b = REPORT10, t = REPORT11) and, if its display table gives the node and number, write the
   citation as `\nref{<id>} (k)`. If the table does not give it, leave the citation and list it.

## Correct

- Where the node differs from the source by a transcription error (a wrong constant, a dropped
  hypothesis, a formula miscopied, a missing repair, a wrong line reference, a wrong dependency list),
  correct the node file, the review file or the dagrows row directly from the source. Do not rephrase
  what is already faithful.
- Where the node omits a passage of the report's proof, restore it from the report.
- Where you cannot tell whether the node or your reading is right, change nothing and list the case.
- After your corrections run `ROOT/nodes/test.sh <p>` until it prints `COMPILED` with no missing
  characters and no overfull box wider than 5 pt.
- Touch only `nodes/<p>-*.tex`, `reviews/<p>-*.md`, `consolidation/dagrows/<p>.md`,
  `consolidation/rename/<p>.md` and your audit file.

## Write `ROOT/consolidation/audit/<p>.md`

For each node: the verdict `faithful` or `corrected` or `open questions`; then a table
`location in node | source (report line) | what differed | severity | action`, with severity
A (changes the mathematics), B (omission), C (notation, reference or wording), and action
`corrected` or `left, see below`. End the file with a section "Unresolved" listing every case you left,
and a section "Counts" with the number of displays compared and of corrections by severity.

## Final message

The counts, the severity-A corrections in one line each, and the unresolved cases.
