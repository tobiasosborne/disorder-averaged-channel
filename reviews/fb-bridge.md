# fb-bridge

## Verdict

REVIEW53 verdict row 8 (line 16), "CORRECT AFTER REPAIR": "State the compensation convention explicitly. The walk identity, entire pair series and error hold, with a direct proof below." Detail in "Item 8" (lines 162-175), steps ⟨1⟩1 to ⟨1⟩3; statement 7 (line 199).

## Repairs

The compensation convention is stated explicitly (the compensator -B(s-u) included exactly once; the Ito drift is zero at coupling -sigma t; the construction is defined by the scalar factors with the hopping between them), and the in-place proof replaces the report's use of the general ordered exponential of in-ko. The pair-interpolation remainder is the referee's form.

## Gaps

The node concerns the one-leg amplitude only; the two-leg interpolation and its limits belong to ko-inner, x-pl-ko and e-split (comparisons). The truncation bound is finite-time and gives no uniform-in-k decay.

## Checked

The referee proves the walk identity directly (Item 8, steps <1>1 to <1>3, lines 166 to 174): the variance 1 - sum L_x^2, the factor e^{-B sum L_x^2}, and the remainder e^{4z-B} sum_{j>D} B^j/j!. No computation is reported.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
