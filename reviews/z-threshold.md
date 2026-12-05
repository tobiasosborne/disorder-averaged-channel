# z-threshold

## Verdict

Verdict table row 1 (REVIEW14 line 7): "1. Sufficient confinement threshold | CORRECT | The half-line $w\ge11.249903$, the stated rate and prefactor, and almost-sure pure point spectrum." Section 1 (lines 13 to 27) paragraphs "3.1--3.3", "3.4--3.5", "3.6", the integration paragraph and "3.7 and the suffix count". Accepted statement 1 (line 160): "For $w\ge11.249903$, all integers $R\ge0$, and $d=R+1$ ... Then $\nu<.999999945852$ and $\sup_t P_R(t)\le[4M\Gamma C(4h+1)+4]\nu^{d/2}$. The Hamiltonian is almost surely pure point. The decimal threshold is a sufficient upward-rounded disorder threshold for this fixed certificate. Earlier nodes `h-criterion`, `h-certificate`, `s-threshold`, `s-rate`, `h-spatial` and `s-series` supply the cited estimates and methods."

## Repairs

None required (the verdict is CORRECT). The node follows the final wording of line 160.

## Gaps

Line 25: "The preceding grid point $w=11.249902$ fails this contraction test for the fixed constants" is a statement about the certificate, not a necessity result. Line 27: the common weaker rate $2.7074\cdot10^{-8}$ and prefactor $2.9\cdot10^{34}$ are remarks of the referee, not in the list of accepted statements (the node keeps them in a remark). Line 154: the failed exploratory pivot test at 11.235 "was not rerun, since it is absent from the certificate commands and gives no proof of a necessary threshold"; it appears in the node only in a remark. The node file uses $S$ for the report's $C$ (rename table).

## Checked

Line 131: `pivot14.py`, "Fresh loss bounds, preliminary contraction and all 8,241 accepted rectangles match." Line 132: `threshold14.py`, "Reproduced from saved inputs and again from the fresh walk and pivot outputs. Both give $w=11.249903$ and contraction upper $.999999945852$." Line 21: required loss .666432781 against verified loss .666432851, preliminary contraction below .999994969. Line 152: MPFR independently encloses the Gamma values (256-bit directed checks). Interval arithmetic with directed rounding and exact integers; no sampling. What the reproduction covers: the referee reran the report's own `pivot14.py` and `threshold14.py` (fresh outputs, also threshold14.py on the fresh walk and pivot outputs) and checked the Gamma-function enclosures independently in 256-bit MPFR; the 8,241-rectangle loss comparison was not recomputed by a second program. The status was first recorded as `checked` on the strength of the rerun and the MPFR enclosure; the owner lowered it to `accepted` on 2026-12-05 because the loss comparison was not recomputed by a second program (`consolidation/STATUS_CHANGES.md`). Fresh times 431.46 s (pivot) (line 150).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
