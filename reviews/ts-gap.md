# ts-gap

## Verdict

REVIEW41 verdict table (line 10), summary item 4, "Jointly tested transfer and Abel rate gain": **CORRECT AFTER REPAIR**. "The rate proof below gives the ordinary-to-Abel cut calculation at the claimed constant." Detailed verification: proof audit "⟨1⟩6. Positive-height spatial rate, §3.6" (lines 110-124) including "Replacement for §3.6 step ⟨1⟩2"; accepted statement 4, second half (lines 214-219).

## Repairs

- The report's step 2 of §3.6 integrated the dynamic cut estimate of q-confinement (5) against the exponential time law directly. The referee: "The dynamic estimate in q-confinement (5) is an estimate on ordinary windows" and supplies the replacement (lines 114-119): the Fubini identity zeta int_0^infty e^{-zeta u} p(u) du = zeta^2 int_0^infty S e^{-zeta S} pbar(S) dS, the value zeta^2 int S^2 e^{-zeta S} dS = 2/zeta = 1/eta, hence the Abel difference at most (4h/eta) sqrt(U) e^{-beta d^2/2}, superexponential at fixed eta; with the existence of the full rate from q-abel (b) this gives (15) with its printed constant. Applied in ts-gap, proof steps <1>2 and <2>1, <2>2, and the Repair remark.
- The explicit small-eta bound (lines 119-123), with j_H <= B_nu H^2, is the referee's; applied in ts-gap, proof step <1>4 and display (2).
- The rate limit is taken at each fixed eta; the moving-height result of ts-abel uses the separate uniform finite-box estimate (R1) (line 124).

## Gaps

- Strictness r^A > r_W at every eta > 0 already follows from the accepted results (referee, lines 160); the new content is the explicit lower bound of order at least (1 + log^2(h/(2 eta)))^{-1} near zero.
- No uniformity in a moving eta; the limit is at each fixed eta.

## Checked

Referee (lines 145-154): the ordinary-to-Abel cut constant was checked in the referee's script (constant check). No sampled quantity. The check does not make the node `checked`.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
