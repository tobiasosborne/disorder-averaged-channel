# qc-mixed

## Verdict

Summary table (line 12), item 6: "CORRECT". Audit: lines 135-160 (steps ⟨1⟩1-⟨1⟩4). Accepted statement 7 (line 179): for 0<h≤2^{-512}, s≥2, (14) bounds one-use I_c(N_s,ω) for ω ≥ (r/2)(E_ii+E_jj); for s ≥ s_mix, I_c ≤ -rh ℓ/8 < 0.

Second report (REVIEW26b, `theory/large_t/REVIEW26b.md`): section 4(a): the finite Kraus rank (at most nN) of the box receiver used in step <2>1 under <1>3 CORRECT; section 5, "Other elaborations checked": the reference-filter explanation of step <1>4 and the threshold arithmetic of steps <1>6, <1>7 CORRECT as written. No repair; no text changes.

## Repairs

None required.

None required in REVIEW26b. A remark Second report was added to the node.

## Gaps

- One-use and input-dependent: the threshold diverges as r→0, so nothing follows for regularised capacity or for sequences of more nearly pure inputs (line 160).
- No uniform time threshold over all inputs. The referee (line 179): "The proof supplies no conclusion about the sign of the late finite-time regularized quantum capacity"; the node carries this sentence in remark Scope.
- The sentence "over no larger family" of an earlier draft of the node was removed: the referee says only that the bound is uniform over states with a common lower bound on r and that the threshold diverges as the bound tends to zero (line 160).

## Checked

- Plateau model coherent information and the explicit constants z_*, s_mix (lines 137-157). REVIEW26 lines 162-169: the author's `scratch26/check.py` passed, and the referee independently ran `review26_scratch/check_exact.py` (exact and rational checks).

## Scope of this record

REVIEW26 read the source report, not the node file. REVIEW26b (supplemental) read the node file and the pieces named above. No text of the node file was changed after REVIEW26b.
