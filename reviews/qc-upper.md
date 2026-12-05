# qc-upper

## Verdict

Summary table (line 11), item 5: "CORRECT". Audit: lines 103-123 (steps ⟨1⟩1-⟨1⟩7). Accepted statement 6 (line 178): for 0<h≤1/11.85, max(Q,P_priv,Q_↔) ≤ log(1+n²d_s/2), with α=1/(4A_*+10), bounds O(b(s)^19 s^{-α}) for instants and O(b(s)^{11/2}/s) for windows.

Second report (REVIEW26b, `theory/large_t/REVIEW26b.md`): piece 4(a), 4(b): CORRECT as written for the dilations, the complementary output of a normal channel and the unitary extension after padding the shield (sections 4(a), 4(b)); piece 5: CORRECT AFTER REPAIR for the wording of step <1>1 (Choi terminology) and for the good-energy probability of step <1>6; CORRECT as written for the separability inference of step <1>2 (section 5). The statement stands unchanged.

## Repairs

None required. Step ⟨1⟩5 (line 117) uses the free spacing parameter of j-late checked in its proof, not the specialised rate; the node says so in step ⟨1⟩5 and in Reading (x).

Repairs of REVIEW26b, applied as written by an agent:
- Step <1>1: the sentence identifying the added map is replaced (nI_R (x) Z_+ is the Choi operator in the normalised convention of X -> n^2 Tr(X) Z_+; its trace and preparation weight are both n^2 Tr Z_+), section 5, "qc-upper, Choi terminology and the energy event".
- Step <1>6: the passage from the probability bound through the layer-cake estimate is replaced by the referee's text on the good-energy event A_en (same section). The node's sentence citing d-windows and j-late was kept in front of the replacement; the sample trace-norm argument and the assembly are retained. No dependency changes.

## Gaps

- The bounds are upper rates, not sharp; they improve REVIEW23 accepted statement 3 (line 168).
- j-late (a) displays υ=s^δ but its proof (steps ⟨1⟩2, ⟨1⟩3) allows a free υ≥υ_0; the referee used the proof (lines 117, 165).
- Literature: Uhlmann's characterisation of root fidelity on separable spaces (Hou-Qi) is cited as `in-assisted` (b); the privacy test of Wilde-Tomamichel-Berta is proved in node step ⟨2⟩3 (the referee: "does not use a channel entanglement measure from that paper", line 113); the second factorial moment of Combes-Germinet-Klein is rederived in the accepted nodes (line 121), not taken from the theorem.
- Closed by REVIEW26b: the unitary extension after padding the shield (step <2>2 of <1>3; proof in section 4(b), not in the node), the dilations and the complementary output (section 4(a)), the separability inference of step <1>2 (section 5). Remaining: the bounds are upper rates, not sharp; the other gaps above are unchanged.

## Checked

- Constants of (10)-(12) against the cited nodes (line 164); CP-order converse (lines 105-109). REVIEW26 lines 162-169: the author's `scratch26/check.py` passed, and the referee independently ran `review26_scratch/check_exact.py` (exact and rational checks).

## Scope of this record

REVIEW26 read the source report, not the node file. REVIEW26b (supplemental) read the node file and the pieces named above. The repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
