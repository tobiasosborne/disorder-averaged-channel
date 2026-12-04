# Brief for ledger writers (pass 5)

The paper `ROOT/paper/paper.tex` has prose written by the owner model. Three agents compared an earlier
version of that prose with the node files (`ROOT/consolidation/claims/A.md`, `B.md`, `C.md`); the owner
then corrected it. You write the ledger for your part of the **current** prose: one row for every factual
assertion, with the results that support it. Writing the row means checking the assertion again against
the node file, because the wording has changed since the earlier check. You do not edit the paper, the
summary, the dictionary or any node.

ROOT = `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Use absolute paths.

The failure this pass exists to catch: a sentence that states something no node states, or states it
with a different constant, exponent, sign, direction of an inequality, hypothesis, range, observable or
status; and a `\nref{id}` beside a sentence that the node `id` does not support.

## Read

1. `ROOT/CLAUDE.md` (statuses, rules), `ROOT/dictionary-body.tex` (notation), `ROOT/dag.md` (one row per
   result with its status).
2. Your part of the prose, given in your task, as it stands now.
3. The rows of the earlier check that concern your part (the file named in your task). Use them to find
   the supporting node quickly. Do not copy a verdict: open the node and read the passage.
4. For every `\nref{id}` in your part, `ROOT/nodes/<id>.tex` in full. For a number or formula with no
   `\nref` beside it, search `ROOT/nodes/` for it and read the node that holds it.

## One row per assertion

Split the prose into atomic assertions: one fact, formula, number, threshold, range or attribution each.
A displayed formula with a hypothesis and an error term is several rows. Statements about the project
itself (who wrote what, how many results, what a file contains) are rows too; check them against the
files (`dag.md`, `consolidation/`, `theory/large_t/`, `paper/build-info.tex`).

Columns:

`| where | assertion | support | place | status | verdict | note |`

- **where**: the section or headline, and enough of the sentence to find it (a short quote). No line
  numbers.
- **assertion**: the fact in a few words, with its numbers.
- **support**: node ids, each with `file:line` of the passage and a short quote of the node's words or
  formula. For a project fact, the file that shows it.
- **place**: `statement`, `proof` or `remark` (which remark: `Scope`, `Check`, `Not refereed`, …) of the
  node; `file` for a project fact; `bibliography` for a statement about the literature.
- **status**: for each supporting node its status in `dag.md`, written as `refereed` (accepted),
  `refereed, recomputed` (checked), `draft`, `conjecture`, `open`, `sampled` (numerics), `literature`
  (input; add the level at which the source was verified, from the node's provenance or the tag in
  `paper/references.tex`). For a project fact: `project record`. Where the sentence is a deduction that
  the owner made from nodes (arithmetic, a substitution, a paraphrase that joins two nodes) and no node
  states it in that form, write `owner's reading` and show the deduction in the note; recompute any
  arithmetic.
- **verdict**: `supported`; `supported, other node` (name it); `differs` (quote both, say exactly how);
  `not found`; `overstated status` (the sentence presents as proved something whose support is a draft,
  a conjecture, sampled data, an input, or a remark of an accepted node and not its statement; sampled
  numbers given without the word "sampled" count).
- **note**: empty when there is nothing to say.

Be literal. `O(\ell^{-1/4})` in the paper against `10/p^2` with `p=\ell^{1/8}` in the node is supported, and
you say why. "For every `R\ge0`" against "for `R\ge1`" differs. A limit quoted as a bound, a half-plane
quantity quoted for the square, a window average quoted for a fixed time, a lower bound quoted as an
upper bound: each differs.

## Write `ROOT/paper/ledger/<part>.md`

A heading for each section of your part in the order of the text, the table under it, then at the end
a section `## Not supported` that lists every row whose verdict is not `supported`, most serious first,
each with a replacement sentence that the nodes do support (quote the node), and a section `## Counts`
(rows by verdict, rows by status).

## Final message

The counts and the `Not supported` list, one line per item.
