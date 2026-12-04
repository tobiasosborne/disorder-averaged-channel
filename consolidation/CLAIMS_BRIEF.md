# Brief for claim checkers (pass 4)

The paper `ROOT/paper/paper.tex` has prose written by the owner model: a title page, an abstract, an
introduction, a Results division with seven headline statements, a division on how the results fit
together, short introductions to the divisions, and the files `paper/open.tex` and `paper/sources.tex`.
The owner wrote that prose partly from memory of the source reports. You check every assertion in your
part of it against the node files, which are the authority for this pass, and report what you find.
You do not edit the paper.

ROOT = `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Use absolute paths.

The failure this pass exists to catch: a sentence of the paper that states something no node states, or
states it with a different constant, exponent, sign, inequality direction, hypothesis, range or status;
and a `\nref{id}` beside a sentence that the node `id` does not support.

## Read

1. `ROOT/CLAUDE.md` (statuses and rules), `ROOT/dictionary-body.tex` (notation), `ROOT/dag.md` (one row
   per result, with status).
2. Your part of the paper, given in your task.
3. For every `\nref{id}` in your part: `ROOT/nodes/<id>.tex`, in full. For a number or formula with no
   `\nref` beside it, search `ROOT/nodes/` for it (grep the digits) and read the node that holds it.

## For every assertion

Split your part into atomic assertions: one fact, formula, number, threshold, range or attribution
each. A displayed formula with a hypothesis and an error term is several assertions (the formula, the
range, the error). For each one decide:

- `supported`: a node states exactly this (identical up to notation), and the node cited beside it is
  that node or one of them. Quote the node's words or formula and give `file:line`.
- `supported, other node`: stated in a node, but not in the node cited. Name the right node.
- `differs`: a node states something close but not this (a different constant, range, error exponent,
  quantifier, observable, inequality direction; a limit stated in the paper as a bound, or the reverse;
  a statement about the half-plane quantity quoted for the square or the reverse; a window average
  quoted for a fixed time or the reverse). Quote both and say exactly how they differ.
- `not found`: no node states it. Say where you searched.
- `overstated status`: the sentence presents as proved (or says "accepted", "refereed", "we prove",
  "is", "holds") something whose supporting node has status `draft`, `conjecture`, `open`, `numerics`
  or `input`, or lies in a `Not refereed.` remark, or in a `Scope.`, `Check.` or other remark of an
  accepted node and not in its statement. Sampled numbers presented without the word sampled count.

Be literal. Do not accept a sentence because it sounds like what the node means; if the paper says
`O(\ell^{-1/4})` and the node says `10/p^2` with `p=\ell^{1/8}`, that is `supported` (they are equal) and
you say why; if the paper says "for every $R\ge0$" and the node says "for $R\ge1$", that is `differs`.
Recompute simple arithmetic that links the two forms and show it. Statements of plain description
("this division proves…", "the third group computes…") are checked for whether the nodes named do
what is said.

Also record, for each assertion, the status of each supporting node (from `dag.md`), and whether the
supporting text is in the node's `statement` environment, its proof, or a remark.

## Write `ROOT/consolidation/claims/<part>.md`

A table with one row per assertion:

`# | where (file:line) | assertion (short quote) | cited nodes | verdict | supporting node, file:line, quote | status of support | how it differs / what to write instead`

Then a section "Must change" listing every row that is not `supported`, most serious first, each with
a proposed replacement sentence that the nodes do support (quote the node), and a section "Counts".

## Final message

The counts by verdict and the "Must change" list, one line per item.
