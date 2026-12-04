# x-pl-planb

## Verdict

Not refereed. Register rows PL-2, PL-3, PL-5, PL-6 (REGISTER section 6a); source `theory/plans/PLAN_B_astra.md` (D4, D7, D10, D6), `theory/plans/scratch_A/d4_check.py`. Grades: PL-2 is D with N (six small systems at sigma = 2.0, 2.309 agreeing within 1.2 standard errors, per-sample standard deviation lower by 2.4 to 5.3 times); PL-3, PL-5, PL-6 are D. The register states: "Nothing in this register has been re-derived or re-computed independently yet".

## Repairs

None. There is no referee report, so no repair was required or applied.

## Gaps

- No referee; every derivation is a plan sketch.
- PL-2: the checks are on small systems (dimer, trimer, five-site chain, 5 x 5 square); the first three are formula checks only; the passage eta -> 0 has no rate; the plan does not restate the definition of the regulated quantity in the paragraph that gives (3).
- PL-6 gives neither uniform constants nor total-variation convergence of the off-atom measures as the volume grows.

## Checked

- By-hand check by the node writer (not the register): the norm of Gamma (sqrt 2 J for a square of radius R >= 1, 2J for R = 0) from the star structure of the boundary adjacency, and the slope bound from Cauchy-Schwarz.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
