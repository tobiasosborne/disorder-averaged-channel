# sr-pointwise

## Verdict

REVIEW28 summary table (line 15), item 7: "**CORRECT**. The implication to the squared-mark rate and to its infimum formula holds. The uniform pointwise inequality remains open." Detailed verification: section 3, paragraph "§5 ⟨1⟩7 and exact missing pointwise hypothesis" (lines 117-122). Accepted statement 7 (REVIEW28 section 7, line 230): "At each fixed l >= 10^7, suppose one finite C(h) >= 0 and one integer n_*(h) give q^infty_{bn}(E) >= e^{-C sqrt n} q^infty_n(E)^b for all integers n >= n_*, b = 2,3, E in I. Then r(E) = lim_n -n^{-1} log q^infty_n(E) exists in the extended sense on I and r_- = r_+ = inf_{E in I} r(E). Use items 1 and 2, including continuity and pointwise nesting on the lattice. Record the implication only. Uniform pointwise joining and the unconditional energy-resolved rate remain open."

## Repairs

None required. The referee states the exact hypothesis (line 117-121): one C and one n_* uniform in E, on the lattice density; pointwise transfer from finite squares by a relative-error argument would need extra information where the densities are small (line 122).

## Gaps

- The pointwise inequality is open; it is a stronger demand than the integrated one, particularly near the ends of I (line 124). The unconditional energy-resolved rate remains open.

## Checked

- The dichotomy at fixed E (positive seed implies positivity at all lengths by doubling and monotonicity; no seed gives rate +infinity), the sequence proof with L_n(E) = -log q^infty_n(E) and D = C, the bound r(E) <= L_k(E)/k + 2C/sqrt(k) (line 122).
- Integration over I gives the lattice form of (8) and hence the common rate r; r <= r(E) from (7b); a maximiser E_k of q^infty_k on I has value at least Q_k/16 and gives inf_I r(E) <= -k^{-1} log(Q_k/16) + 2C/sqrt(k); equality with the infimum without attainment (line 122).
- Closed-form arithmetic only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
