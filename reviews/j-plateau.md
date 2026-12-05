# j-plateau

## Verdict

REVIEW23 summary table (line 11), item 5: "CORRECT. Both plateau capacity expansions, with the errors in (D2)-(D4) and the stated asymptotically attaining inputs." Detailed verification: §4 "D. Surviving plateau capacities" ⟨1⟩1 (line 107), ⟨1⟩2 (line 109), ⟨1⟩3 (line 111), ⟨1⟩4 (line 113), ⟨1⟩5 (line 115). Accepted statement 5 (lines 146-151): "On the plane and finite induced patches for 0<h≤2^{-64}, let p=√π h/2, m=2|E(S)|/n and k_y=|{i∈S:i~y}|. As h↓0 with S fixed, C = log n - pm(1-log p) - (p/n)Σ_{y∉S} k_y log k_y + o(h), C_E = C + pm log 2 + o(h). The uniform site ensemble and maximally mixed input achieve the respective rates up to additive o(h). The finite-h errors are (D2)-(D4), with the full diamond bound D(h) specified there. Earlier nodes used are d-structure (a), (b) and d-plateau, including its finite-patch bound and five pinchings."

## Repairs

None required for the statement. The referee's wording is followed where it differs from the report: the unassisted upper bound goes through finite truncations of the receiver, with Carathéodory's n²+1 signals, "No uniform bound on the entropy of an infinite-output state is used" (line 113); the repaired definitions of j-definitions apply (lines 18-27, 33).

## Gaps

- The expansion is through order h; "No exact uniform optimality at positive h is asserted for an irregular alphabet" (REPORT23 D ⟨1⟩5); optimality at order h² is a conjecture of the report (j-open, not refereed).
- If external sites are shared by different sources the term k_y log k_y can survive even without internal edges (line 115).
- D(h) = O(h^{5/4}(1+√ℓ)) with the constants of its display (line 115); D(h) ≤ h/100 holds only for h ≤ 2^{-512} (d-plateau).

## Checked

- REVIEW23 §6 (line 126): "Independent site and bond pinching Kraus lists gave the entropy and overlap coefficients on five square-patch codes." REPORT23 §3 checks (ranks of the incorrect-output blocks on an open 5×5 box in exact arithmetic).
- REPORT23 §4 item 2, the closed-form bond check on two adjacent sites.
- By hand: the Taylor remainder 8p²/(1-4p) per application (line 115), the tail ratio (83/81)^6 h^{1/8} < 1/2 (line 115).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
