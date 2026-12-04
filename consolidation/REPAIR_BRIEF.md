# Brief for applying a referee's repairs to draft nodes (campaign 3)

You are transcribing, not doing mathematics. Read `CLAUDE.md`, then `consolidation/NODE_BRIEF.md` (the format
and rules of a node file; they bind you), then the referee report named in your task.

For each node `<id>` of your group the referee gives a verdict (ACCEPT, ACCEPT AFTER REPAIR, PARTIAL, REJECT) and
writes out repairs. Do this, node by node:

1. Read `nodes/<id>.tex`, its row in `consolidation/dagrows/<prefix>.md`, `reviews/<id>.md`, and the referee's
   section on the node.
2. Apply every repair the referee wrote out, exactly: corrected statements replace the old ones; supplied proof
   steps go into the proof as numbered steps in the node's format (`\step{level}{n}` ... `\pf` ...); removed
   claims are removed; qualifications are added where the referee put them. Use the referee's mathematics
   verbatim in the project's notation (`dictionary-body.tex`); do not strengthen, shorten or "improve" anything,
   and do not add mathematics of your own. Where the referee's repair is ambiguous or you cannot place it, do
   not guess: leave the node's text, and list the item under "Unresolved" in your report.
3. If the verdict is PARTIAL, split nothing: mark in a remark exactly which numbered parts the referee accepted
   and which not, in the referee's words.
4. Update `\provenance` to name the referee report (`theory/large_t/REVIEW_D<k>.md`) beside the original source.
   Do NOT change the status argument of `\nodehead` and do NOT change the status column of the dag row: the
   owner does that.
5. Rewrite `reviews/<id>.md` in the format of the existing records (sections Verdict, Repairs, Gaps, Checked,
   Scope of this record): the verdict with the place in the referee report, each repair and that it was applied
   (or not, and why), what the referee checked and recomputed, what remains a gap. Under Scope say: the referee
   read the node file and its source; the repairs were transcribed into the node file by an agent and the
   repaired node file has not been refereed again.
6. In `consolidation/dagrows/<prefix>.md` update, for the node's row, only: the one-line statement if the repair
   changed what is stated; the "depends on" cell if the repaired proof cites (by `\nref`) different nodes
   (dependencies are exactly the nodes cited by `\nref` in the statement and proof); the "referee" cell
   (e.g. "REVIEW_D3: accept after repair; repairs applied") and the "checks" cell if the referee added checks.
7. Run `nodes/test.sh <prefix>` and fix LaTeX errors you introduced. Run `tools/dag.py assemble` and
   `tools/dag.py check`; report their output. Do not run `paper/build.sh`. No git commands.

Your final message: per node, the verdict, the list of repairs applied (one line each, with the step numbers
they landed in), anything under "Unresolved", any change of dependencies, and the output of the two checks.
