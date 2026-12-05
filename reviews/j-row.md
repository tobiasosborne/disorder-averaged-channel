# j-row

## Verdict

REVIEW23 summary table (line 10), item 4: "CORRECT. The finite-box antidegradability time (C6) and the all-strength non-EB witness (C7) on the plane." Detailed verification: §3 "A distant output row witnesses entanglement on the plane" ⟨1⟩1-2 (lines 99-101) and ⟨1⟩3 (line 103). Accepted statement 4, second part (line 144): "On Z² with J,σ>0 and |S|>1, the instantaneous and ordinary-window channels preserve entanglement of an input-reference state at every finite time, witnessed by the positive-probability row projection and ideal-state overlap in (C7) and its step 3. Their quantum-capacity sign and finite-time antidegradability at large finite times on the plane are open. ... The row argument uses the ordered hopping expansion of d-hopping step 1."

## Repairs

None required. The referee's count of ordered direction strings, (D+2m+k)!2^k/[(D+m)!m!k!] (line 99), and the beta integral 2/[(2L+2)(2L+3)] (line 103) are used in steps ⟨2⟩1 and ⟨2⟩3 of the proof.

## Gaps

- The witness is local and probabilistic (conditioned on the row projection); the referee confirms that an entangled conditional output alone supplies no unassisted rate (line 103, erasure example) and that "The report correctly leaves finite-time quantum capacity and antidegradability on the plane open."
- The sufficient L is explicit but not optimised.
- The expansion of d-hopping step 1 is used without its disorder average (the paths and phases are bounded in modulus).

## Checked

- REVIEW23 §6 (line 125-126): the interleaving counts of (C7) against an independent square-lattice walk recursion for all lengths through nine; the repeated-site simplex moments, the path-count majorant and the tilted window second moment, in rational arithmetic.
- By hand: the second moment sum_y m_y(m_y+1)/[(D+k+1)(D+k+2)] ≤ (k+2)/(D+k+2) and the beta integral (lines 101, 103).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
