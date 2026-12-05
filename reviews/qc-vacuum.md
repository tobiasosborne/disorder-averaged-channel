# qc-vacuum

## Verdict

Summary table (line 9), item 3: "CORRECT AFTER REPAIR". Audit: lines 69-79 (steps ⟨1⟩1-⟨1⟩3). Accepted statement 4 (line 176): at an instant with J,σ>0, 0<|t|<∞ and 2 ≤ |S| < ∞ every antidegrading channel in the full field dilation sends |1⟩⟨1| outside the input sites and obeys the necessary inequality (7).

Second report (REVIEW26b, `theory/large_t/REVIEW26b.md`): piece 4(a): CORRECT for the dilation of the antidegrader (separable L^2 input) and the transfer from the minimal environment (section 4(a)); piece 5: CORRECT AFTER REPAIR for the first sentence of step <2>1 under step <1>2 (choice of coordinates, section 5). The statement stands unchanged.

## Repairs

Repair (summary table line 9, accepted statement 4; audit lines 71 and 79): the support conclusion and (7) need |S| ≥ 2 and positive hopping; the one-site assertion would be false. The node states |S| ≥ 2 and gives the one-site counterexample (|t|√(4J²+σ²) ≤ 1/4 gives ‖K|i⟩‖ ≥ 3/4 and escape probability ≤ 1/16).

Repair of REVIEW26b, applied as written by an agent: the first sentence of step <2>1 of step <1>2 (the claim that the axis exchange commutes with all the objects) is replaced by the relabelling statement of section 5, "qc-vacuum, choice of coordinates". The array estimates keep their constants. No dependency changes.

## Gaps

- The result is necessary only; it does not decide eventual antidegradability.
- Closed by REVIEW26b: the use of the normal Stinespring dilation of the antidegrader (section 4(a); proof there, not in the node). Remaining: the result is necessary only (above).

## Checked

- Slice constraint 𝒜_k f_{xi} = 𝒜_i f_{xk} from d-memory (a) restricted to the code (line 73); distant-row limits (line 75). REVIEW26 lines 162-169: the author's `scratch26/check.py` passed, and the referee independently ran `review26_scratch/check_exact.py` (exact and rational checks).

## Scope of this record

REVIEW26 read the source report, not the node file. REVIEW26b (supplemental) read the node file and the pieces named above. The repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
