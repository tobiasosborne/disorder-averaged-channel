# ts-abel

## Verdict

REVIEW41 verdict table (line 8), summary item 2, "Both early hypotheses of tp-criteria": **CORRECT**: "The true Abel and cell fractions themselves tend to zero uniformly over the two stated width ranges. Their normalisation is the physical boxed plateau." Row 4 (line 10) for the block estimate used: CORRECT AFTER REPAIR (repair in ts-gap). Detailed verification: proof audit "⟨1⟩4. Physical Abel average in the box, §3.4" (lines 57-73) and "⟨1⟩5. The two hypotheses and the first crossing, §3.5" (lines 75-84, the part before "The stronger lower crossing follows directly as follows"); accepted statement 2 (lines 180-194).

## Repairs

- None required. The referee makes explicit: the verification of identity (10) as in q-reduction step <1>1 (line 59); that the tail group is bounded by N sqrt(U_tail P_box) by Cauchy-Schwarz and that the floor hypotheses and d - 1 >= k_s suffice also for the off-band calculation of tp-energy (c) (line 59); the cancellation and the positive angular pullback of the clipped product, "Neither integration assigns an independent copy of the potentials to the positive-height factor" (line 61); the undivided estimate (R1) (lines 63-73); that Ex_d <= D_d(2H_-) because the subtracted frozen average is nonnegative (line 77); the integration by parts for (12) against the nonincreasing l, and the tail 4N/(pi w S_max) (lines 79-84); that the positive current may be defined as zero at exceptional levels (line 84).

## Gaps

- Stated at fixed W >= 2 and h; the referee's closing remark (lines 162): "They give no quantified growing-width or disorder-uniform asymptotic."
- The limit D_d(2H_-) -> 0 is stated along integers satisfying the size tests (S); that (S) holds at all d >= d_0 is the referee's audit of the onset (14), recorded in ts-crossing, not here (line 103).
- At H = c sqrt(d) the bounded number of contractions gives only a constant gain against the polynomial floor loss (lines 162): not a gap of this node but what is open (ts-open).

## Checked

Referee (lines 145-154): `review41_scratch/check_review41.py` compares an exact rational complex Liouville solve on a width-two rectangle with the marked-energy spectral row sum (identity (10)), checks the angular Jacobian, the cell kernel, the tilted Gaussian coefficient and the cut constants. Author: `check41.py` (see ts-transmission). Identity and constant checks on finite systems; they do not make the node `checked`.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- TS2 (step ⟨1⟩11, the use of `q-gap` (b)): CORRECT. No change.
