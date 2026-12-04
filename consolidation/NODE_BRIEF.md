# Brief for node writers (pass 2)

You are consolidating one research report of a mathematical-physics project into the project's
permanent database of results. The project studies the disorder-averaged time evolution of a particle on
the square lattice with Gaussian disorder (see `dictionary-body.tex`). The reports were written by one AI
model and refereed by a different one. Your job is transcription and organisation, done exactly. You do
not do new mathematics.

ROOT = `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Use absolute paths.

The one failure that matters here is a confident, plausible, wrong statement in the database. A node
file that says less than the report is acceptable. A node file that says more, or says it differently
in a way that changes the mathematics, is not.

## Read first, in this order

1. `ROOT/dictionary-body.tex`: the project's notation and definitions. Reserved symbols are listed at its end.
2. `ROOT/nodes/macros.tex`: the only macros a node file may use.
3. `ROOT/consolidation/EXAMPLE-node.tex`: the shape of a node file.
4. `ROOT/consolidation/NODEMAP.md`: the final list of nodes. Your rows are those whose id starts with
   your prefix. The status column is fixed. The `from` column names the blocks of your inventory that
   each node merges.
5. Your inventory `ROOT/consolidation/inventory/<prefix>.md` (written in pass 1): it lists, for each
   block, the statement, the lines of the report, the referee's verdict and repairs, and the checks.
6. Your report and its referee report in `ROOT/theory/large_t/`, in full. They are the source of truth;
   the inventory is a guide to them.

## What to write

For your prefix `<p>`:

**(a) `ROOT/consolidation/rename/<p>.md`.** Write this before any node file. Two tables.
*Symbols*: every symbol of the report that you write differently in the node files, with the reason
(`report symbol | node symbol | meaning | why`). A report symbol must be changed when it denotes an
object that the dictionary names differently, or when its letter is a reserved symbol of the
dictionary used with another meaning. Otherwise keep the report's symbol. Choose a replacement once
and use it in all your nodes. *Displays*: `report display or section | node id | node display number`.

**(b) `ROOT/nodes/<id>.tex`** for each of your rows. Format:

```latex
\nodehead{<id>}{<title: at most ten words, no mathematics>}{<status from NODEMAP>}{<dependencies>}
\units{<$\sigma$-units | physical units | both, as stated>}
\provenance{<report, sections, display numbers>}{<referee report, section, verdict in its words>}{<checks>}
\begin{statement}
...
\end{statement}
\begin{proof}
\step{1}{1} Claim of the first step.
\pf Its justification.
\step{1}{2} ...
\step{2}{1} A sub-step of step 2.
\pf ...
\qedstep{2}
\pf How the sub-steps give step 2.
\qedstep{1}
\pf How the steps give the statement.
\end{proof}
\begin{remark}
...
\end{remark}
```

- *Dependencies* are a comma-separated list of `\nref{<id>}` for other nodes and the word
  `dictionary` if only the dictionary is used; write `none` if there are none. Use ids from NODEMAP
  only. When the report cites an earlier report (for example "REPORT2 (13)"), find the node that holds
  it by searching the other inventories `ROOT/consolidation/inventory/*.md` for that display or section
  and then mapping the inventory block to its node through the `from` column of NODEMAP. Literature
  with an input node (`in-...` rows of NODEMAP) is cited by `\nref{in-...}`; other literature is cited
  in words by author and year.
- *Statement.* Self-contained: every hypothesis, every quantifier, the range of every parameter, the
  units, and every constant with its value. A local symbol is defined in the statement. Where the
  inventory merges several blocks, the statement has lettered parts (a), (b), ...
- *Proof.* The report's proof, complete, in Lamport's structured form: each step is a claim followed by
  `\pf` and its justification; the report's numbered steps become the level-1 steps and their internal
  structure becomes level 2 or 3. Keep every estimate, every constant and every case. Do not compress
  several steps of the report into "a computation shows". Do not add steps the report does not have. If the
  report's argument at some point is only a sentence, your step is that sentence.
- *Numerical findings* (status `numerics`) have no proof environment. State what was computed, on what
  system, with how many samples, the numbers with their errors, and what the data do not show. Tables
  go in a `tabular` inside `center`.
- *Conjectures and open estimates* have no proof. State them exactly, say who conjectured them, and
  give any odds as "the author's subjective estimate".
- *Remarks* hold everything that is not part of the proved statement. Use a remark, headed by its first
  words, for each of the following when it applies:
  - `Repair.` A repair the referee required. The statement and proof must already contain the repaired
    version; the remark says what was changed and cites the referee report.
  - `Not refereed.` Parts of the report's claim that the referee did not review. They are kept out of
    the statement of an `accepted` node and recorded here.
  - `Withdrawn.` Anything the referee judged wrong, with the referee's reason.
  - `Scope.` What the statement does not cover (for example: a threshold, an iterated versus a joint
    limit, finite patch versus lattice).
  - `Check.` What a computation verified and what it did not (identities versus inequalities, sampled
    versus exact).

**(c) `ROOT/reviews/<id>.md`** for each of your rows. Sections: `# <id>`, `## Verdict` (the referee's
verdict in the referee's words, with the section and line numbers of the referee report),
`## Repairs` (each required repair and where the node file applies it), `## Gaps` (what the referee
left unproved or did not review), `## Checked` (what the referee recomputed or reran, with numbers),
`## Scope of this record` with exactly this sentence: "The referee read the source report, not the node
file; the node file is a transcription that has not been refereed separately." For an unrefereed
node the verdict is "not refereed".

**(d) `ROOT/consolidation/dagrows/<p>.md`.** One table row per node:
`| id | one-line statement | depends on | source | referee | checks |`. The one-line statement is plain
text with Unicode mathematics (no LaTeX), at most 60 words, and carries the constants and thresholds that
matter. `depends on` is a comma-separated list of node ids, the same as in the node head.

## Rules of faithfulness

1. Copy every formula from the report character by character, then apply only the renamings of your
   table. Reread each display against the report after you write it.
2. Use the referee report to correct: where the referee gives a repaired statement, a corrected
   constant, or marks something wrong, the node follows the referee and a remark records it.
3. Never change a status. If you think a status in NODEMAP is too high for what the referee wrote, keep
   it and say so in your final message.
4. If a passage of the report is unclear, ambiguous or seems wrong to you, transcribe it as it is and
   list it in your final message. Do not repair it yourself.
5. Small systems: where the report uses a two-site or three-site system, it is a check of a formula
   or of code, never evidence about the lattice; say so where it appears.
6. Numbers obtained by sampling are evidence, not results. Wherever one appears, the text says it is
   sampled.

## LaTeX rules

- Only the macros of `nodes/macros.tex` and plain `amsmath`, `amssymb`, `mathtools`. No `\newcommand`,
  `\def`, `\label`, `\ref`, `\cite`, `\section`, `\footnote`, `$$`, figures, or packages.
- Number the displays you refer to by hand with `\tag{1}`, `\tag{2}`, ... restarting in each node, and
  refer to them as (1), (2). Refer to a display of another node as "\nref{<id>} (3)".
- `\texttt{...}` is used only for node ids and file names.
- Write mathematics with LaTeX commands, not Unicode symbols. Accented text letters are written with
  LaTeX accents (`Ces\`aro`).
- The text block is 118 mm wide at 9.6 pt. Break long displays with `aligned`, `multline*` or `split`.
- Use the macros for the reserved objects: `\E`, `\Prob`, `\Sp` (spectral projections), `\treepoly`,
  `\tps`, `\Mend`, `\base` ($b_\ast=4Mh\ell$), `\sinc`, `\abs`, `\norm`.
- Compile: run `ROOT/nodes/test.sh <p>`. It builds all `nodes/<p>-*.tex` in the paper's class with
  LuaLaTeX and prints errors, missing characters and overfull boxes. Repeat until it prints `COMPILED`
  with no missing characters and no overfull box wider than 5 pt.
- Touch only your own files: `nodes/<p>-*.tex`, `reviews/<p>-*.md`, `consolidation/rename/<p>.md`,
  `consolidation/dagrows/<p>.md`. If you need a macro that does not exist, use `\operatorname{...}` or
  plain LaTeX and mention it in your final message.

## Final message

Report: the node files written with their line counts; the result of the compile test; every
passage you transcribed without understanding or think is wrong (rule 4); every status you think is too
high (rule 3); every dependency you could not map to a node id.
