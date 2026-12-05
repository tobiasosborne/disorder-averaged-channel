# cg-gram

## Verdict

CORRECT. REVIEW50 verdict table, row 1 (line 7): "Dwell moments and uniform coordinate | CORRECT | Equation (1), including the sign of the anomalous matrix. The raw-to-centered correction has rank one for sigma t>0 and vanishes at t=0." Section A (lines 14 to 31), Record A (line 16) and steps 1 to 4 (lines 24 to 31); the referee lists it among the statements "eligible as accepted" (section J, line 144: "the explicitly worded statements A, B including B.5, C, D, E including E.4 and the conditional E.5, and F with its radius-zero repair"). Earlier dependency named by the referee: sp-frame (b) (section A, Record A; section G, line 104).

## Repairs

None required. The referee's wording differs from the report in the plane statement (full phase shifts s in l^2; no normalised uniform oscillator on the plane) and in step 3 ("The two ordered triangles for the mixed derivative have total area t^2, also for a repeated derivative"); the node follows the referee's wording (cg-gram (c), step 3).

## Gaps

The identities are exact first and second moment algebra; they determine neither the number law of any mode nor the reduced state (section G, lines 104 to 111). On the plane the identities involving the vector of ones and the uniform oscillator are not made (Record A: "The plane has no normalized uniform oscillator").

## Checked

Section J (line 142): "The independent exact Taylor/Wick check on a plaquette verifies every raw normal/anomalous matrix entry through degree six, including off-diagonal signs. For example the degree-four launch row of the normal Gram at J=sigma=1 is (-5/6,1/12,1/12,0). This is a formula check only." Script review50_scratch/exact.py, output exact.log: "every coefficient of G is real and B=-G through order 6, all 16 entries". This is a check of the formulas on a four-site system and not of the plane. The author's finite-difference check on a random open 3x3 field (maximum Gram-entry defect 2.41e-10, mean-entry defect 1.23e-10; scratch50/checks.log) is floating point.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
