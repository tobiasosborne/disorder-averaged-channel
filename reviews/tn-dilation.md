# tn-dilation

## Verdict

Verdict table row 1 (REVIEW43 line 7): "1 | CORRECT | The local dilation and circuit converge, and $\log_2N$ bounds the particle–field entropy." Section 1 "Dilation and circuit, §2 steps 1–3" (lines 20 to 24): the diagonal is real multiplication on its maximal domain, the hopping a bounded self-adjoint perturbation of norm at most $4J$, fibre evolution commutes with every spectral projection of every coordinate; the circuit converges on each fibre by the bounded-matrix product formula; on the plane the Dyson terms agree through degree $L$ and the remaining terms are at most $(4Jt)^k/k!$ in norm; "This argument gives the explicit circuit." Accepted statement 1 (line 163): "No earlier node is needed for the proof."

## Repairs

None required (verdict "CORRECT").

## Gaps

The referee did not review the entropy bound beyond the dimension count of the particle register; the report itself says the bound concerns the particle register and that on the plane a finite effective support does not give an exact rank bound. The referee gives no separate rate for the plane circuit limit.

## Checked

Nothing was computed or rerun for this row. The proof was read analytically (lines 22 to 24).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN3 (step 3, the site average exp[-σ²(l_y−l'_y)²/2]): CORRECT; no change.
