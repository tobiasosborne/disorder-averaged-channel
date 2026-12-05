# qa-kernel

## Verdict

REVIEW29 summary table, item 7 (line 15): **CORRECT AFTER REPAIR** (``Exact kernel and pure inputs'', REPORT29 F.1–4, summary item 5): ``In F.2 add the two limiting scalar equations to isolate the path, including for the Choi amplitude. The corrected argument gives exactly the bond antisymmetric line and faithful receiver states for all pure finite-block inputs.'' Audit: REVIEW29 §6 (lines 176–205), F.1, F.2 repair, F.3, F.4, the finite-patch formulation, F.4 finite blocks. Accepted statement 6 (line 275).

## Repairs

One repair, required by the referee (REVIEW29 §6 ``F.2 repair'', lines 182–188): ``**Add** the limiting equations to get $A_P=0$ for every real path potential. The word ``subtraction'' in the Choi sentence of F.2 isolates the exterior instead. Addition is also the correct operation for a single receiver amplitude with any launch superposition. All bounds and subsequent steps stay the same.'' Applied in the node: `qa-kernel`, proof step $\langle1\rangle2$ (display (1)), and the remark `Repair.`

## Gaps

The referee's finite-patch formulation (lines 194–198) is part of the accepted statement 6; the sentence on the plane rectangle-plus-flag compression (line 198) is not in the accepted statement and is kept out of the node's statement. No uniform lower eigenvalue in the output space (line 205). No statement on which codewords have positive complementary mass (that is `qa-rare`).

## Checked

The referee re-derived F.1 (transpose identity $U^{\mathsf T}=U$ by complex conjugation), the interaction-picture integration by parts in F.2, the variation-of-constants estimates and the gamma-tail Markov bound of F.3 (with the term $1/8$ for replacing $f_0$ by one and the remainder $<1/16$, line 190), the induction of F.4 and the finite-block bound $\ge2^{-k}$ (line 200). No numerical computation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item Q4** (section "Q4. One propagator column and the two-branch coefficient"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee derived ||U^(n)(t;v)|| <= (4J)^n times the volume of the simplex = (4a)^n/n! for every deterministic field (4^n oriented sequences, each a partial translation of norm at most one), and the two-branch sum (8a)^k/k! over n+m = k; no factor two within a single column. `theory/large_t/reviewT4_scratch/check_t4.py` (item Q3/Q4: one- and two-branch count checks) was run.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
