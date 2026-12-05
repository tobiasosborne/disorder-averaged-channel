# j-definitions

## Verdict

REVIEW23 summary table (line 8), item 2: "CORRECT AFTER REPAIR. The perturbation formulas and all constants in (B1)-(B6) hold. The capacity definitions and truncation argument below specify the entropy convention for infinite output and the finite-output coding theorems to which the proof reduces." The repair is §1 "Capacity definitions, literature and repair for item 2" (lines 16-36), steps ⟨1⟩1 (lines 18-19: entropies on the separable output via relative entropy), ⟨1⟩2 (lines 20-27: operational formulas reduced to finite-dimensional coding by output truncation; EB and antidegradable consequences) and ⟨1⟩3 (lines 29-34: continuity and source audit); line 36: "The above definitions and reductions specify the capacity convention throughout the accepted results." This node holds that repair.

## Repairs

- The repair itself is the content of this node: (b) is ⟨1⟩1; (c), (d), (e), (f) are ⟨1⟩2 (steps ⟨1⟩2 to ⟨1⟩5 of the proof); (g) is ⟨1⟩3 (steps ⟨1⟩6, ⟨1⟩7); (h) is the "For completeness" paragraph (line 36, step ⟨1⟩8).
- REPORT23 §2 cites coding formulas for an infinite output and Shirokov's Proposition 5 under his footnote 5 assumption; the node does not use them as such: it uses their finite-dimensional instances and the truncation of step ⟨1⟩2 (REVIEW23 line 32: "Step 2 supplies a finite-dimensional reduction independently of that assumption").
- The final wording of the statements follows the referee, not the report's §2.

## Gaps

- The literature statements are cited as far as the referee inspected them (lines 29, 31-34): Winter Lemma 2; Shirokov Proposition 5 with (34) and (4); Shirokov's later text (73)-(76); Winter-Yang (5)-(7) and Lemmas 2-3; Shor Theorem 2; Myhr-Lütkenhaus Lemma 5; Sutter-Scholz-Winter-Renner §3 (Definition 3.1, Theorem 3.4). The node does not claim that any of their proofs was verified beyond what the referee states.
- The Winter-Yang private formula (7) and the private coding theorem are used only for a finite receiver and environment (line 33: "The proof never needs a private coding theorem for an infinite environment").
- Myhr-Lütkenhaus and Sutter et al. are used in other nodes (j-box, j-small), not here.
- For antidegradable channels the referee notes that the entropies are finite dimensional only "in the applications ... to the finite box" (line 27); the node states (f) for finite-dimensional receiver and complement.

## Checked

- No computation. The referee inspected the statements and the relevant proof passages in the linked full texts (line 29) and re-derived the reduction (lines 20-27): the truncation maps F_d (called Z_d in the node), the entanglement-fidelity argument with the bound log K - f_K(sqrt e'), the classical-block argument with log K - H_2(e') - e' log K, the commutation of the suprema, the EB case via Shor and the antidegradable case via I(R:B)+I(R:E)=2H(R).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
