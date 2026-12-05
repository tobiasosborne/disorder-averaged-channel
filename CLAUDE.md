# Disorder-averaged channel: how this project is run

The subject is the disorder-averaged time evolution Φ_t(ρ) = E[e^{-itH} ρ e^{itH}] of a particle on the
square lattice, H = −JA + σ diag(v), v independent standard Gaussians. The goal is in `NORTH_STAR.md`.

A confident, plausible, wrong claim is the only real failure. Everything below exists to prevent one.

## Where things are

| what | where |
|---|---|
| the goal | `NORTH_STAR.md` |
| notation and definitions, each stated once | `dictionary.tex` (body in `dictionary-body.tex`) |
| the graph of results: one row per result, with status | `dag.md` |
| one result, with its proof | `nodes/<id>.tex` |
| what the referee said about it | `reviews/<id>.md` |
| the canonical report | `paper/paper.pdf` (built by `paper/build.sh` from the node files, unchanged) |
| a short account for a reader new to the project | `summary/summary.pdf` |
| what the prose of the paper and of the summary asserts, and on what ground | `paper/LEDGER.md` (parts in `paper/ledger/`, assembled by `tools/ledger.py`) |
| the source reports and their referee reports (archive) | `theory/large_t/REPORT*.md`, `REVIEW*.md` |
| how each report's notation was translated | `consolidation/rename/<prefix>.md` |
| where each row of the old register went | `consolidation/CROSSWALK.md` |
| what each transcription audit found and corrected | `consolidation/audit/<prefix>.md` |
| the comparison of the paper's prose with the node files | `consolidation/claims/{A,B,C}.md` |
| which refereed results rest on unrefereed ones (generated) | `consolidation/CLOSURE.md` |
| every change of status after the first assignment, with its reason | `consolidation/STATUS_CHANGES.md` |
| first-phase benchmark and literature database | `bench/`, `litdb/` |

`theory/REGISTER.md` is the working register of the exploration phase. It is kept as history; `dag.md`
replaces it.

## Statuses

`accepted`: the proof in the source report was read by a referee model different from the author model
and judged correct, with every stated repair applied. `checked`: accepted, and an identity or a constant in
it was reproduced by exact or closed-form computation. `draft`: derived but not refereed, or refereed only
in part. `conjecture`, `open`: not proved. `numerics`: sampled evidence; never a proof and never a
certificate. `input`: from the literature.

Nothing is proved unless its row in `dag.md` says `accepted` or `checked`. A status is never raised without a referee report that says so; it is lowered at once when a
gap is found.

## Rules

1. **One meaning per symbol.** The reserved symbols at the end of the dictionary keep their meaning in
   every node. A new shared notion goes into the dictionary before a node uses it.
2. **One node, one file, one row.** After any change run `tools/dag.py check` (ids, dependencies, cycles,
   files, statuses) and `tools/dag.py emit` (order of nodes, route table and figures for the paper).
3. **Proofs are structured.** Statement, then numbered steps `⟨1⟩1, ⟨1⟩2, …`, each a claim followed by its
   justification, with sub-steps where the justification is long. Every constant is explicit.
4. **Results are analytic and effective.** A theorem's numbers come from closed forms. Sampling is used to
   discover and to test, and is labelled as sampled wherever it appears. A sampled certificate is not a result.
5. **No asymptotics from tiny systems.** Two-site and three-site systems appear only as labelled checks of
   a formula or of code. Evidence about the lattice comes from two-dimensional patches.
6. **Gaussian disorder only.**
7. **Refereeing.** Every new report is refereed by a model different from its author, at most two rounds.
   If a second round is needed and what remains is minor or can be fixed as the referee writes, the result
   is accepted with those repairs applied; there is no third round. A result with a gap that two rounds did
   not close is recorded with the gap (`draft`, `conjecture` or `open`), not sent round again.
   The referee reads the report; the node file is a transcription of the refereed report, and
   `reviews/<id>.md` says so. A change to the mathematics of a node file after transcription needs a
   new referee report.
8. **When a hoped-for structure fails, say what structure is there.** Obstructions are results and get
   nodes.
9. **The paper says only what the ledger supports.** Each claim in the paper's prose has a line in
   `paper/LEDGER.md` naming the nodes that support it and its status. A sentence changed after its row was
   written gets an entry in `paper/ledger/corrections.md`; the parts written by the agents are not edited.
10. **Dependencies are what the proof uses.** The dependency list of a node is the set of nodes cited by
    `\nref` inside its statement and proof. A citation that only compares or attributes goes in a remark.
    A refereed node must not depend on an unrefereed one: `tools/dag.py emit` writes the closure, and the
    paper prints "rests on unrefereed" in the margin of any node for which it is not empty.
11. **Readings are marked.** Where a source leaves a symbol or a range undefined and the node supplies
    one, a remark says that the reading is the transcriber's. It must not strengthen the statement.

## Who does what

Literature sweeps: Sonnet subagents. Calculations and referee reports: delegates on a different provider
(the reports here were written by `gpt-6.2-astra` and refereed by `gpt-6.2-sol`). Node files, review
records and the bibliography were transcribed from the reports by Sonnet agents under
`consolidation/NODE_BRIEF.md`. Each transcription was compared with its source by a second Sonnet
agent under `consolidation/AUDIT_BRIEF.md`, and the paper's prose with the node files by three more under
`consolidation/CLAIMS_BRIEF.md`. The ledger was written, after the owner's corrections, by five Sonnet agents
under `consolidation/LEDGER_BRIEF.md`. The owner model maintains the dictionary, `dag.md`, the paper and the summary.

## Building

    tools/dag.py check && tools/dag.py emit
    paper/build.sh           # LuaLaTeX; writes paper/paper.pdf
    nodes/test.sh <prefix>   # compile the node files of one prefix in the paper's class
    tools/ledger.py          # assemble paper/LEDGER.md from paper/ledger/
