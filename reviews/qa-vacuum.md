# qa-vacuum

## Verdict

REVIEW29 summary table, item 4 (line 12, ``B.1–5 and E.1–2''): **CORRECT**: ``The stated signed and row restrictions and the instantaneous vacuum estimate also hold.'' Audit: REVIEW29 §4, E.1–2 (lines 138–142). Accepted statement 9 (line 281).

## Repairs

None.

## Gaps

The window statement is a bound on a mass, not the instantaneous necessary test: ``The averaged Hermite mass estimate for a window does not give that instantaneous necessary test for the time-flagged dilation'' (REVIEW29 line 142). The estimates are absolute masses and do not bound an inverse tail Gram matrix (REPORT29 §3 E, opening; REVIEW29 §8 line 248).

## Checked

The referee re-derived the Hermite coefficients $\mathrm e^{-b_y^2/2}(-\mathrm ib_y)^l/\sqrt{l!}$, the Poisson law of the total degree, the Markov step $\mathbb P(X\le\lfloor s/16\rfloor)\le\mathrm e^{-s/5}$, the cost $\mathrm e^{4hs}$ with $4h\le1/60$, the tail $(4\mathrm eh)^n\le4^{-n}$ and the integral $54=\int9\mathrm e^{-u/6}\,\mathrm du$ (REVIEW29 lines 138–142). No numerical computation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item Q1** (section "Q1. The time flag of the ordinary window"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; the Reading remark of `qa-vacuum` now records that the referee read it (the time flag is the direct integral of the fixed-time isometries of `d-memory` (a); the reading supplies an explicit realisation and adds no bound; it does not assert that an arbitrary complementary channel obeys the formula).
- Checked by the referee: the referee gave the explicit isometry V_s psi (u,v) = exp(-i(u/sigma)H(v)) psi on F_s = L^2([0,s],du/s), checked that it is an isometry fibrewise, and integrated the mass bound (1 below u_0 = max(1,16k), 9 exp(-u/6) above) to min(1,(u_0+54)/s). No script is cited for this item.

**Item Q4** (section "Q4. One propagator column and the two-branch coefficient"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee derived ||U^(n)(t;v)|| <= (4J)^n times the volume of the simplex = (4a)^n/n! for every deterministic field (4^n oriented sequences, each a partial translation of norm at most one), and the two-branch sum (8a)^k/k! over n+m = k; no factor two within a single column. `theory/large_t/reviewT4_scratch/check_t4.py` (item Q3/Q4: one- and two-branch count checks) was run.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
