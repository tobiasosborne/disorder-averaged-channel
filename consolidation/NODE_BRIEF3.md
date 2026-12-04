# Brief for node writers, campaign 3 (reports 12 to 19)

Read `consolidation/NODE_BRIEF.md` in full first: its rules of format, of faithfulness and of LaTeX bind you
unchanged. This file says only what is different for a report of campaign 3.

1. There is no pass-1 inventory. Your rows are those of `consolidation/NODEMAP.md` whose id starts with your
   prefix; the `from` column names the sections and displays of the report that each node holds. The status
   column is fixed by the owner.
2. Sources of truth: the report `theory/large_t/REPORT<n>.md` and its referee report
   `theory/large_t/REVIEW<n>.md`, both read in full. Where the referee repaired a statement or a step, the
   node follows the referee, and a `Repair.` remark records it. The final wording of each accepted statement
   is the one in the referee's list "Statements that may enter the record as accepted" where it differs from
   the report's summary. Anything the referee did not accept is kept out of the statement of an `accepted`
   node.
3. Dependencies: when the report cites an earlier result by node id (for example `t-rate`, `b-bracket`), that
   id is the dependency; check that the id exists in `dag.md`, and cite by `\nref{<id>}`. When it cites an
   earlier report by display, find the node through `consolidation/rename/<prefix>.md` (table Displays) of
   that report. A node of status `accepted` may depend only on nodes whose status in `dag.md` is `accepted`,
   `checked` or `input`: if the report's proof uses anything else, do not hide it: keep the citation, and
   list it in your final message.
4. Notation: `dictionary-body.tex` first. The report has a table of departures from the dictionary; decide
   each one in `consolidation/rename/<p>.md` as NODE_BRIEF (a) says. A new shared notion that later reports
   will need (not a local symbol) is listed in your final message under "for the dictionary"; do not edit the
   dictionary.
5. Review records `reviews/<id>.md`: the scope sentence is the one of NODE_BRIEF (c).
6. After `nodes/test.sh <p>` compiles, run `tools/dag.py assemble` and `tools/dag.py check` and report the
   output. Other agents may be working on other prefixes at the same time; errors on rows that are not
   yours are to be reported, not fixed. Do not run `paper/build.sh`. No git commands.
7. Touch only: `nodes/<p>-*.tex`, `reviews/<p>-*.md`, `consolidation/rename/<p>.md`,
   `consolidation/dagrows/<p>.md`.
