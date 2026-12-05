# tp-ladder

## Verdict

REVIEW33 verdict table (line 8), item 2: **CORRECT** ("a ladder obstruction to a pointwise comparison"). Detailed verification: section (b) paragraph "S4 <1>3" (lines 76-80). Accepted statement 3 (line 256): "The exact Schur calculation and continuity suffice, with no earlier estimate."

## Repairs

- None required. The referee adds the exact values at z = i eta, g = 2 i h^2 eta/(1+eta^2) and det N = 1 + 4h^2/(1+eta^2) (line 80), and states the refuted statement precisely: a configuration-independent pointwise comparison, "even with C allowed to depend on h, eta for this geometry and energy". The node's statement contains them.

## Gaps

- The referee's own words on what is undecided (line 80): "This example leaves comparisons after disorder or energy averaging, comparisons under physical squared-mark normalization, and large-distance/time estimates undecided." The node quotes them in its statement.
- The report's sentence "At W = 1 the unique-path numerator cannot have this cancellation" is not commented on by the referee; the node keeps it out of the statement (remark "Not refereed").

## Checked

REVIEW33 section (h) (lines 238-250): the referee reran the author's command `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py` from the project root and it passed on the 2x5 and 3x4 patches at h = 2/5, E = -4/9, eta = 2/7 with opposite corner ports (bond currents, full and Schur inverses, imaginary Gram identity, pole-free ratio (16)); the referee added and ran `theory/large_t/review33_scratch/check_abel.py` on a 2x3 open ladder at h = 2/3, E = 1/3, eta = 2/5 (exact arithmetic; location, width, scalar prefactor and the full two-potential density equal to the Cauchy-Poisson product) and a symbolic 2x2 check. The referee's words: "These checks are finite identities and do not test an asymptotic assertion." They do not make the node `checked`.
For this node: the symbolic 2x2 check verifies "the cancellation g_0 = 0, the positive-width numerator and the Gram determinant in (b) for symbolic positive h, eta" (line 250). This is a check of a formula on a four-site system, not evidence about the lattice.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
