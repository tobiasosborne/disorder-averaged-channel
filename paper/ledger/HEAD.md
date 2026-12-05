# Ledger for the prose of the paper and of the summary

One row for every assertion in the prose of `paper/paper.tex` (with `open.tex`, `sources.tex`,
`audit-note.tex`, `related.tex`), in four changed passages of `dictionary-body.tex`, and in
`summary/summary.tex`. The results themselves are the files `nodes/<id>.tex`; they are covered by
their referee reports and transcription audits (`reviews/`, `consolidation/audit/`), not by this ledger.

**How it was made.** On 4 December 2026, after the owner model had corrected the prose following the
comparison in `consolidation/claims/{A,B,C}.md`, five Sonnet agents read the corrected prose against the
node files under `consolidation/LEDGER_BRIEF.md` and wrote the parts `paper/ledger/{A,B,C,C1,D}.md`.
Part C1 is a second, stricter pass over the division "How the results fit together", which replaces the
corresponding sections of part C. The owner then corrected every sentence that a part reported as not
supported, and some that it reported as supported with a reservation. `tools/ledger.py` assembles this
file from the parts, which are unchanged, and from `paper/ledger/corrections.md`.

**How to read a row.** `where` locates the sentence; `support` names the node and passage; `place` says
whether the passage is in the statement, the proof or a remark; `status` is the status of the supporting
node in `dag.md` (`refereed` = accepted, `refereed, recomputed` = checked, `draft`, `conjecture`, `open`,
`sampled` = numerics, `literature` = input), or `project record` for a fact about the project, or
`owner's reading` for a deduction that no node states in that form. `verdict` is the agent's.

**Corrected sentences.** A row whose verdict is not `supported` quotes the sentence as the agent read
it. The row directly below it, marked `↳ now`, gives the sentence as it stands in the built PDF, with
the owner's statement of its support. Those present sentences were written by the owner and have not
been read by an agent. The same holds for a `↳ now` row below a row with verdict `supported`: the owner
tightened the sentence after a remark in the note.

**What this ledger does not certify.** The agents compared the prose with
the node files; the node files are audited transcriptions of the source reports, and the referee read
the source reports. A `supported` row therefore says that the prose agrees with the node, and the
node's status says how far the mathematics was checked.

**The third campaign.** On 5 December 2026 the prose written since the first edition was read in the same
way by five further Sonnet agents, which wrote the parts `E` to `I`: the second set of headline statements
(`paper/results3.tex`, parts E and F), the sentences of `paper/paper.tex` added or changed since the first
edition (part G), those of `open.tex`, `sources.tex`, `audit-note.tex` and `related.tex` (part H), and the
summary as it stands (part I). Parts A to D are the reading of the first edition and are kept unchanged. Where
a sentence of the first edition was changed in the third campaign, its row in parts A to D describes the old
sentence and the row in parts G to I the present one; part I supersedes part D for the summary. As before, the
owner corrected what the new parts reported as not supported, and those corrections are in
`paper/ledger/corrections.md`.


**The fourth campaign.** On 5 December 2026 the prose of the fourth campaign was read in the same way by three
further Sonnet agents, which wrote the parts `J`, `K` and `L`: the section "The fourth campaign"
(`paper/campaign4.tex`, parts J, K and the first piece of L), and in part L the paragraph of `paper/paper.tex`
on the third and fourth campaigns, the items added to `open.tex`, the sentences and rows added to
`sources.tex`, the last paragraph of `audit-note.tex`, and the block R17 to R23 of the summary with the
sentences of the summary that carry counts. The agent of part L reports that for the summary block it checked
the headline numbers and ranges and, for several items, only matched the claim to the statement of the node
without rechecking constants; and that many of its rows cite a node without a line number. The owner corrected
what the three parts reported as not supported (29 sentences); those corrections are in
`paper/ledger/corrections.md`. Sentences of the summary changed on 5 December outside the block R17 to R23
other than the count sentences were not read again.
