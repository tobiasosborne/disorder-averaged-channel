# Campaign 5: transcriptions not yet audited

Written by the owner model on 2026-12-12, when work was stopped at the owner's instruction.

The 58 node files of the prefixes `oc`, `el` (REPORT56), `mf`, `mp`, `md`, `mc` (REPORT57) and `me`, `mk`,
`mt`, `mw` (REPORT58) were transcribed by ten Sonnet agents under `consolidation/NODE_BRIEF5.md`. Each
compiles (`nodes/test.sh <p>`), `tools/dag.py check` passes and the paper builds. **No second agent has
compared any of them with its source** (`consolidation/AUDIT_BRIEF.md` was not run), so the sentence of
`CLAUDE.md` "each transcription was compared with its source by a second Sonnet agent" does not yet hold for
these prefixes. Until `consolidation/audit/<p>.md` exists for a prefix, the authority for its statements is
the referee's list (REVIEW56 section 4, REVIEW57 section 7, REVIEW58 section 6), not the node file.

What the audit has to look at first, from the writers' final messages:

- **Lines supplied by the transcriber inside accepted nodes** (marked in `Reading` remarks): `mk-clean`
  step 2 (the congruence deduced from the frame construction), `mk-small` (c), `mk-test` (the concluding
  line and an arithmetic step), `mk-escape` step 6, `mk-third` (the certificate rows written out; the
  reading of "requires a ≤ 2"), `mf-symmetry` step ⟨1⟩2 (a gloss), `mc-third` (equivalence (a) by tail
  summation), `mc-modes` (four readings), `mw-weight` (the added hypothesis λ ≤ λ_g(2)), `el-theorem`,
  `el-test`, `el-field` (one reading each). Rule 11 of `CLAUDE.md` applies: none may strengthen a
  statement; steps that are not in the refereed text need a referee's word (as in REVIEW_T3 to T6).
- **`mp-axial`** (accepted, REVIEW57 A8): its proof cites in words steps of REPORT57 5B (⟨1⟩1, ⟨1⟩2) and
  5D (⟨1⟩4, ⟨1⟩5). Sections 5B to 5D are recorded as `draft` (`md-law`) because the referee did not verify
  5C ⟨1⟩4, ⟨1⟩5; the referee says he checked the 5D steps used here and does not itemise the 5B steps. The
  node has no `\nref` to a draft node, so the closure does not show this.
- **`mp-hopping`** cites the count of 5E ⟨1⟩6 in words; the referee marks that count as correct.
- **Dependencies beyond the referee's "Nodes used" / "Uses" lines** (the proofs cite them): `mf-estimates`
  on `mf-launch`; `mf-convergence` on `cu-gap`, `cu-pointwise`; `mk-marker` on `me-gap`, `me-certificate`;
  `mk-clean` on `me-spectral`; `mk-third` on `me-spectral`, `mk-test`; `mt-times` on `mk-escape`;
  `mw-obstruction`, `mw-weight` on `mk-escape`; `mw-drift` on `mt-gaplaw`, `mt-times`; `mc-chiral` on
  `mc-channel`; `mc-third` on `mf-symmetry`; `el-theorem` on `el-central`, `oc-planar`, `oc-screening`
  (REVIEW56 Statement 1 says "dictionary only").
- **Departures from the briefs.** `oc` and `el` keep the display numbers of REPORT56 instead of renumbering
  per node. The "additional check" of REPORT56 section 11 (shell bound, pure point spectrum) is part (c) of
  `el-theorem`, not of `el-window` as the row of NODEMAP says, to avoid a cycle. `mc-open` records REPORT57
  section 11 as the author's estimate although the referee says none of it should be recorded.
- **Differences between report and referee kept in remarks:** `mw-obstruction` (96 against the referee's
  80), `mw-short` (3 against 2.91), `mt-gaplaw` (referee remark 1 on 32m³ not applied).
- **`el-field`** (`draft`) is the finding of the referee of REPORT56 (REVIEW56b, Gemini 4 Neon); no other
  model has read it.
- **Dictionary.** Asked for by the writers and not yet added: the plateau map Ψ, the witness set of
  `mf-convergence`, μ_xy and Π(Q) of the `el` nodes, R_0(C,w) of `mk-test`; Δ is used in `mp`, `md` for
  "value at φ minus value at zero" and declared local there.
- **Bibliography.** Only `avila2009` was added. The references named in remarks (Bellissard–van
  Elst–Schulz-Baldes; Aizenman–Graf; Germinet–Klein–Schenker; Germinet–Klein–Mandy; Avron–Seiler–Simon;
  Thouless et al.; Dana–Avron–Zak; Monaco–Panati–Pisante–Teufel; Lu–Stubbs; Becker–Yang; Becker–Han;
  Elgart–Graf–Schenker; Barez) are attributions by the reports and referees, several from memory; none was
  checked by a literature search.

Not started: the transcription of REPORT59 (refereed, `REVIEW59.md`: one statement false and replaced, 25
statements may be accepted); a referee for REPORT60 (unrefereed); ledger rows for the new division beyond
the one in `paper/ledger/corrections.md`; a remark in `f-target` that `el-window` proves its target (1).
