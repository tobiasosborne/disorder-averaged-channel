# qc-conditioned

## Verdict

Summary table (line 8), item 2: "CORRECT AFTER REPAIR". Audit and repair: lines 54-67 (steps ⟨1⟩4-⟨1⟩6). Accepted statement 3 (line 175): the normalised success channels on a bond have I_c(I/2) ≥ y_* (row) and ≥ y_16 (upper half-plane), success effects below 1/2, and the erasure completions are antidegradable.

Second report (REVIEW26b, `theory/large_t/REVIEW26b.md`): piece 1 (finite Kraus rank, steps <1>4 and <2>2 under <1>5): CORRECT as written (section 1); piece 2 (monotonicity of the row bounds, step <2>3 under <1>1): CORRECT as written (section 2); standard facts used here (broadcast equivalence, dilation transfer, Pauli twirl): CORRECT (sections 4(a), 4(c)). No repair; no text changes.

## Repairs

Repair (lines 56-64, step ⟨1⟩5): the report's last claim about the erasure completion is replaced. The erasure completion is antidegradable by the explicit broadcast extension X ↦ E(X)⊗F_b + F_b⊗E(X) + Tr[(I-2E*(I))X] F_b⊗F_b (needs 2E*(I) ≤ I), so Q = P_priv = 0 for the completion only. There is no strict comparison of the completion with Q(N_s). The node carries this wording.

None required in REVIEW26b. The remarks of the node that marked the Kraus-rank justification as the transcriber's now say that it was refereed in REVIEW26b section 1; a remark Second report was added.

## Gaps

- The sign of unassisted Q of the original channel stays open; the statements are about auxiliary channels.
- Non-antidegradability is stated only for the row channel; for the half-plane the referee gives only positive I_c (line 65).
- Accepted statement 3 (line 175): "These conclusions concern the auxiliary channels"; the node carries this sentence (statement, first paragraph, and remark Scope).
- The referee's accepted statement 3 does not list non-antidegradability; part (c) of the node (row channel only) is the referee's step ⟨1⟩4 (line 54, last sentences).
- Closed by REVIEW26b: the finite Kraus rank justification (section 1) and the monotonicity of the row bounds beyond the first row (section 2). Remaining: the other gaps above are unchanged.

## Checked

- Reflection and checkerboard symmetry of the scalar success effect; erasure broadcast marginals (by exact algebra, lines 162-166).

## Scope of this record

REVIEW26 read the source report, not the node file. REVIEW26b (supplemental) read the node file and the pieces named above. No text of the node file was changed after REVIEW26b.
