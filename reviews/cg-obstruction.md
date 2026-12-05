# cg-obstruction

## Verdict

CORRECT. REVIEW50 verdict table, row 3 (line 9): "The pinning proof gives (3) with the stated constants on each fixed connected patch." Section E (lines 64 to 87), Record E (line 66) and steps 1 to 5 (lines 83 to 87), including E.4 (finite limit, line 86) and the conditional E.5 (line 87). Eligible as accepted (section J, line 144): "E supplies the obstruction with explicit nonuniform constants. E.5 supplies only the stated reduction." Direct inputs: A for the Gram bound and B for the Gaussian-tail conclusion (line 81).

## Repairs

None of the mathematics. The referee's limits are carried in the statement and the remark Scope: "The constants depend on the patch and the disorder ratio"; the occupation is that of "the exact state before projection"; "The result concerns a fixed finite volume followed by large time ... Large mean occupation is compatible with rare high excitations. A lower bound on squared projection loss, necessary basis size, or plane occupation does not follow" (step 3); E.5 "is a reduction. Neither a positive eta nor an effective onset for the benchmark plane is proved here" (step 5). In step 2 the referee selects the extreme site before drawing the pinning event and obtains the margin (45/98) b R > b R/4 (node: (45/98) varpi rho_f > varpi rho_f/4); the node follows this.

## Gaps

Positivity of a limiting finite block on the benchmark plane and an effective onset time: not proved (E.5). No rate of convergence to the limiting coefficient (E.4). No statement for disconnected patches (at J=0, G=0).

## Checked

Section J (line 142): "The pinning margin check uses exact rational arithmetic": the matrix-element factor 45/98 squared exceeds 1/16 (review50_scratch/exact.log, "matrix element factor 45/98 square exceeds 1/16"). This checks the arithmetic of step 2 only; the inequalities of steps 1 to 5 were verified by hand.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
