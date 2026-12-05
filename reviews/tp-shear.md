# tp-shear

## Verdict

REVIEW33 verdict table (line 9), item 3, "Free shear": **CORRECT**. Scope: "Real tilted quotient path law, uniformly in the stated band, length and starting flag." Detailed verification: section (c) (lines 89-97), steps 5.1 to 5.3. Accepted statement 4 (line 257).

## Repairs

- None required. The referee makes explicit: the transvection fixes the passive plane and marked line (line 91); the right-coordinate derivative and its row/column norms (line 91); that the report defines B_{s,2} using the inputs of (6) (with the second norm power, as in the report) and that, in the referee's words, "In q-rate, B_s uses the first norm power and a maximum with one" (line 93); the use of unimodularity and of the factor 2^{b_g} (line 95); that the bound holds with L = 1/eta "as a cap on the *real* quotient matrix" (line 97).

## Gaps

- The positive-width results use the complex plane (tp-abel); the conditional implications of tp-criteria do not require the cap on complex-width samples (line 97). Controlling the actual positive-width mass by this real event is open.
- The comparison between real and absorptive quantities that ch-shear uses on the chain is not supplied (line 222; tp-open).

## Checked

REVIEW33 section (h) (lines 238-250): the referee reran the author's command `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py` from the project root and it passed on the 2x5 and 3x4 patches at h = 2/5, E = -4/9, eta = 2/7 with opposite corner ports (bond currents, full and Schur inverses, imaginary Gram identity, pole-free ratio (16)); the referee added and ran `theory/large_t/review33_scratch/check_abel.py` on a 2x3 open ladder at h = 2/3, E = 1/3, eta = 2/5 (exact arithmetic; location, width, scalar prefactor and the full two-potential density equal to the Cauchy-Poisson product) and a symbolic 2x2 check. The referee's words: "These checks are finite identities and do not test an asymptotic assertion." They do not make the node `checked`.
For this node: the right-coordinate derivative 21/5 and the balanced-coordinate derivative 21 for stretches 1/3, 1/5, 7 (finite identity; line 244).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item T2** (section "T2. Height caps in the real shear"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of `tp-shear`.
- Checked by the referee: the referee checked the block selection (start i = min(l_*, m - k_s)), the bound of each endpoint of the block by Sigma_sharp - H + k_s log V_sharp, and the arithmetic Sigma_m - Sigma_i - Sigma_j >= 2H - (3 Sigma_sharp + 2 k_s log V_sharp); the union is over m - k_s + 1 <= m blocks. `theory/large_t/reviewT4_scratch/check_t4.py` (cap arithmetic).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
