# fb-beam

## Verdict

REVIEW53 verdict row 4 (line 12), "CORRECT": "The all-time integrated power-law envelope, uniform temporal mean-square bound, nondecaying instantaneous limsup bound, and stronger-disorder exponential bound hold with the stated constants"; verdict row 9 (line 17), "CORRECT AFTER REPAIR" for the integration model. Detail in "Section 5.1" (lines 91-108), the "Replacement for item 9" (line 187); statement 4 (first half).

## Repairs

Row 9: the effective all-time conclusion for aperture averages needs a specified integration model (a fixed probability density with effective L^1 approximations and a finite upper bound on its sup norm); the node states the reduction in that form and does not evaluate it. The report prints no horizon figure; the referee's horizon about 6.12e28 (6.30e28 for C = 1.164816) stands.

## Gaps

The reduction in part (e) is algorithmic, not evaluated. The constants eta = 5331481/144000000 and C <= 1.164816 < 1.17 are verified by rational Taylor bounds (check.py, per REPORT53 reproduction) and not rerun in this transcription. No statement about the supremum or about revivals.

## Checked

The referee re-evaluated the constants eta and C and the horizon arithmetic; the horizon figure is the referee's.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
