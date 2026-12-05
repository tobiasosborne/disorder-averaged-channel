# qc-distillable

## Verdict

Summary table (line 8), item 2: "CORRECT AFTER REPAIR" (the repair concerns the erasure claim, see qc-conditioned). Audit: lines 44-53 (steps ⟨1⟩1-⟨1⟩3). Accepted statement 2 (line 174): with L=⌈65536(1+a²+s²+l_0+2a)⌉ the normalised filtered block has ⟨w,ω^{T_R}w⟩ ≤ -15/32, the Choi state is distillable, and Q_↔ ≥ 𝗉_*(1-e_L)² y_*.

Second report (REVIEW26b, `theory/large_t/REVIEW26b.md`): piece 3: step <1>3 and step <1>7 CORRECT as written (section 3); pieces 4(c), 4(d): the bilateral Pauli twirl and the success-weighted two-way hashing rate CORRECT as written (sections 4(c), 4(d)); step <1>4 elaboration CORRECT as written (section 5). No repair; no text changes.

## Repairs

None for this node. The item 2 repair (lines 56-63, step ⟨1⟩5) concerns the erasure completion and is applied in qc-conditioned. The referee restricts the conclusion of this node to the two-way-assisted capacity Q_↔; no statement about unassisted Q follows (line 174 and the repair, lines 56-64). The node's Repair remark records only that the report's capacity-cost sentence is not part of the record; the referee's remark at line 50 that the proof uses no general NPT-distillability inference, reduction criterion or rank assumption is a remark about the proof, not a repair. The hashing yield of BDSW §3.2.3 is cited as `in-assisted` (a).

None required in REVIEW26b. A remark Second report was added to the node.

## Gaps

- Unassisted Q of the original channel is not addressed by this node.
- The finite-dimensional distillation source is read by the referee in BDSW only as stated at lines 50-52; `in-assisted` (a) is an input, not verified by the owner.
- Closed by REVIEW26b: the algebra of step <1>3, the monotonicity route of step <1>7, the Pauli twirl and the two-way rate (the standard facts, proofs in REVIEW26b sections 4(c), 4(d)). Remaining: in-assisted (a) is an input, not verified by the owner (above).

## Checked

- Partial-transpose identity and Bell-diagonal entropy monotonicity for 1-f ≤ 1/32 (lines 48-52); REVIEW26 lines 162-169: the author's `scratch26/check.py` passed, and the referee independently ran `review26_scratch/check_exact.py` (exact and rational checks).

## Scope of this record

REVIEW26 read the source report, not the node file. REVIEW26b (supplemental) read the node file and the pieces named above. No text of the node file was changed after REVIEW26b.
