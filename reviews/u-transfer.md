# u-transfer

## Verdict

REVIEW16 summary table (line 9), item 1, "Fixed-h spatial rate, expansion and Lyapunov separation": **CORRECT AFTER REPAIR**. "The rate and printed constants survive. The proof below supplies the rank-one and Gaussian inputs at arbitrary h, identifies the full-line eigenfunction correlator, and specifies the sense of positivity of Γ." Detailed verification: §1, paragraphs "§3, steps 1–2. Marked formula and transfer" (lines 20–31, steps ⟨1⟩1–⟨1⟩2), "§3, steps 3–5. The operators and the all-energy envelope" (lines 33–46, steps ⟨1⟩3–⟨1⟩6). The node is the part of accepted statement 1 (REVIEW16 §6, line 210) that concerns (1), (3) and the earlier proof inputs g-path (b), (d) and g-marked.

## Repairs

- Rank-one and Gaussian inputs at arbitrary h (line 27: "In particular it does not require the small-h volume estimate of `b-inputs`"; line 46: the Gaussian spectral-tail subestimate of `s-remainder` (f) "is used outside that node's general localization regime. Its proof here is independent of the localization hypothesis"). Applied: steps ⟨1⟩1 and ⟨2⟩1–⟨2⟩3 of step ⟨1⟩7 of the node derive them in the chain setting; `b-inputs`, `s-remainder` are not cited.
- Sense of positivity of Γ (line 42): entrywise positive, quadratic form indefinite, principal 0,1 determinant x²(K_0(x)²−K_1(x)²)/2 < 0. Applied: statement (b) and step ⟨1⟩4, ⟨2⟩3.
- Identification of the full-line eigenfunction correlator (summary row, line 9): done in `u-rate` (step ⟨2⟩4 of step ⟨1⟩3), recorded in the `Repair.` remark. The referee's remark that the row identity of g-marked (a) is valid with these states and that its two-endpoint formula has a different chart (line 29) is a comparison, recorded in the `Scope.` remark; the node does not use it.

## Gaps

- The report cites g-marked and b-inputs (b) for the averaging; the referee replaces these by the direct argument; the node follows the referee.
- The identification b = ‖B‖ rests on g-path (b), (d) (accepted); the referee records it as "exactly the unweighted partition function in g-path (b) and (d), before the endpoint factor is restored" (line 44).
- Nothing unrefereed in this node.

## Checked

- The referee's independent script `referee_exact.py` constructs a signed-ratio marked state with nonempty left and right leads and independently checks the Jacobian and the last-site cancellation from the characteristic determinant (REVIEW16 §5, line 194); identities only, on deterministic matrices.
- The Bessel principal determinant, the Hilbert–Schmidt constants and the log expansion were checked analytically (line 194).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
