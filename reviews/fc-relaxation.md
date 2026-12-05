# fc-relaxation

## Verdict

REVIEW38 verdict row 5 (line 15), "**CORRECT**" ("Obstruction for untagged shell continuation"); line 22: "The verdicts for items 5 and 8 concern the report's refutations." Section 2 steps 1 and 2 (lines 64 to 72). Statement for the record 3 (line 211): "**Checked, obstruction for the specified relaxation.** With the exact starting clipped masses, nonnegative masses of unit sum, the absolute shell-current constraints and the 216-line clipped moment caps in section 2, admissible continuations reach a horizontal tail of at least 0.021185342 at six from stop 15/8 and at least 0.007272885 from stop 17/8. The latter forces a doubled coordinate ceiling of at least 0.014545770 for this method. The proof uses the shell comparison and prefix metrics of `ft-certificate`, the trial and old current costs checked in `ft-enclosure`, and the verified budget in entry 2." Line 72: "These floors bound from below the optimal ceiling in this constraint class. They leave Gaussian escape itself subject to the proven Gaussian enclosures. Additional signed current constraints, different moment information or occupation-tag constraints change the class."

## Repairs

None required. REVIEW38 line 66 supplies the explicit constraints (the clipped masses, the edge currents, the bound $|I_j|\le2c_j\sqrt{\rho_j\rho_{j+1}}$, the cell caps from the pointwise cap) that the node records as (R1) to (R4); this is part of the refereed source.

## Gaps

The referee's verdict concerns the report's refutation of the sufficiency of this relaxation; it is not a statement about the Gaussian escape (line 72). The availability tests at $15/8$ (the reverse-triangle comparisons using the prefix metrics of `ft-enclosure`, line 68) are the author's (`obstruction.py`, replayed); the referee's independent script reads their output. The continuity and measurability of the comparison trajectories were read.

## Checked

Line 72: "Degree 62 of the exponential series gives the last component with absolute remainder bounded by $(2r)^{63}/63!$, since $\|K\|\le2$, the propagator is orthogonal, and the starting norm is at most one. Replayed `obstruction.py` and independently evaluated the series by iterating the terminal covector and evaluating the rational polynomial by Horner's rule. The first construction gives one-coordinate floor 0.012700835 and the stronger gives 0.021185342 at model time 6 for stop 15/8. The stronger construction after reversal gives 0.007272885 for stop 17/8, hence 0.014545770 after doubling the relaxed coordinate upper bound." The independent script `independent_relaxations.py` (output `independent-relaxations.out`) prints "tail floor 2 33/8 12700835", "tail floor 0 33/8 21185342", "tail floor 0 29/8 7272885", "minimum slope 267121255827/500000000000". Line 68: the moving mass $19437/500000$ and the least slope $a_{\min}=267121255827/500000000000$ with $4m\le a_{\min}$ and $16mM(0)\le(2(15/8)a_{\min})^2$. Line 153: the scalar replay passed "obstruction tests". Not recomputed independently: the availability tests (see Gaps).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
