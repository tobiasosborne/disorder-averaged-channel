# k-cut

## Verdict

REVIEW8 table: line 4 (row "One page and §4.1–2, size-independent window bound (2), identity (7), and benchmark tolerances"): "Correct as written" ("Real spectral calculus, a centered observation projection, and a one-site estimate give the claimed bound directly in infinite volume."); line 5 (row "§4.2, reducing mean escape to twice the lower band"): "Correct as written" ("Potential sign reversal and checkerboard conjugation exchange the bands at zero and preserve the site probabilities after time reversal."); line 6 (row "§4.3–5, Gaussian susceptibility bound (8)"): "Correct as written" ("The smoothed occupation is decreasing, and the shifted diagonal Poisson kernel retains its full flat integral."). Detailed review: REVIEW8 §3, lines 70 to 95.

## Repairs

None required. (The brief for this node asks for the owner's sampled check to be added to the Checks field; it is recorded in the node's remark `Check.` and is not part of the referee's record.)

## Gaps

Audit note: the integral form of the cross term on the lattice, X_T = (2/T) int_0^T Re <psi_-, D psi_+> dt, is the transcriber's reading (remark `Lattice form`); the report and the referee give the cross term only through the eigenbasis formula and say that the spectral-theorem proof works directly on the lattice. It was not part of the referee's record.


The referee notes (line 95) that a lattice chi_D, if desired, has to be interpreted via the positive joint measure of left and right spectral multiplication on the Hilbert–Schmidt vector D; no finite-rank restriction is needed in (2). Equation (8) applies to finite site-set projections or their complements (line 198). REPORT3 (24)–(25) are imported from REVIEW3 (line 82); REPORT3 eq. (26) is a different estimate and is not inherited. For nonzero cuts the reflection argument relates gamma to -gamma, and for arbitrary real projections it compares D with SDS (line 80).

## Checked

Lines 70 to 78: pairing of opposite bands, centering by I/2, bound W/(2s) by AM-GM and one-site averaging, identity (7), integration giving (2); the evaluations at JT = 1024 and 2048 are 0.0009016149993... and 0.0004800457679..., so both quoted upper decimals are safe. Line 80: reflection identity S H(V) S = -H(-V). Lines 82 to 95: C_441 = 4.961537585..., J W sqrt(m C_m) = 8.081901823..., so 8.082/(JT) is valid. All analytic closed forms; no patch diagonalization, no simulation (line 200). The owner's sampled check (41x41 patch, 24 samples) was not part of the referee's work.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
