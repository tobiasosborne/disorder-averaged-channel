# qc-row

## Verdict

REVIEW26 summary table (line 7), item 1: "CORRECT". Detailed audit: lines 23-42 (steps ⟨1⟩1-⟨1⟩5). Accepted statement 1 (line 173): the projected blocks obey (1)-(3); the normalised block lies in [(1-k_L)/(1+k_L),1]; relative deficit at most 2C_row/L for L≥max(1,a²) and L>C_row.

Second report (REVIEW26b, `theory/large_t/REVIEW26b.md`): section 5, "Other elaborations checked": the intermediate estimates of step <1>7 (e^x-1 <= (e-1)x <= 2x on [0,1], beta_L <= 2a^2/L, u_L, v_L <= 1/L) CORRECT as written. No repair; no text changes.

## Repairs

None required. Part (b) of the node (the column mean and rms bounds m_L, e_L) is an intermediate estimate of step ⟨1⟩4 (lines 31-35), stated separately because qc-vacuum and qc-reduction use it.

None required in REVIEW26b. A remark Second report was added to the node.

## Gaps

- The uniform interpretation (C_row) requires bounded a, s, l_0 and L≥max(1,a²), L>C_row; no claim is made outside this range.
- The estimate gives saturation of the row population bound and the coherence block; it is not by itself a statement about capacity.

## Checked

- REVIEW26 lines 162-169: the author's `scratch26/check.py` passed, and the referee independently ran `review26_scratch/check_exact.py` (exact and rational checks).
- Beta moments by rational integration; vertical branching counts (lines 27, 162-166).

## Scope of this record

REVIEW26 read the source report, not the node file. REVIEW26b (supplemental) read the node file and the piece named above. No text of the node file was changed after REVIEW26b.
