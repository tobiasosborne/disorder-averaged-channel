# BRIEF 14: the benchmark point σ = 2.309 J and the confinement threshold

Read `COMMON3.md` first. Report: `theory/large_t/REPORT14.md`; scratch: `theory/large_t/scratch14/`.

## State of the record
North star (`NORTH_STAR.md`): the curve t ↦ P_10(t) at σ = 2.309 J within 0.01, with proof. Proved so far at
that point: plateau of P_10 in [1.10e−15, 0.99999750] (`h-floor`, `h-return-upper`), return plateau in
[7.27e−8, 0.490328] (`h-return-lower`, `h-return-upper`); sampled plateau 0.33 to 0.42. Confinement
sup_t P_R(t) ≤ 𝒰 ν^{d/2} is certified for σ/J ≥ 11.85 (`h-spatial`, `h-certificate`, exact arithmetic);
`h-obstruction`: that certificate with s = 6/7 cannot verify at σ/J = 8; `s-energy`, `h-bands`: energy-resolved
fractional-moment bounds outside |E| ≥ E_0 = 5 + 12h at every disorder; `k-plateau`, `k-cut`, `k-fermi-tail`,
`k-weak-tail`: bounds at every disorder; `k-two-pivot`: conjectured gain from two successive pivots.
Read REPORT4, REPORT8, REPORT2 (sec. on (17)) and their reviews.

## Targets
A. Lower the certified confinement threshold below σ/J = 11.85, as far as a proof with an exact-arithmetic or
   interval-arithmetic certificate will go. Ideas: optimise s and the depleted-resolvent geometry; larger
   finite-volume criteria (a computer-assisted finite-volume fractional-moment criterion on blocks L×L, with
   rigorous quadrature in the Gaussian variables); the two-pivot inequality; energy-dependent s; using the
   exact density of states bounds. State the certificate as a finite computation and run it.
B. Shrink the certified interval for the escape plateau and for the return plateau at σ = 2.309 J. Each of these
   is worth a report by itself: an upper bound for the escape plateau visibly below 1 (0.99, 0.9), a lower
   bound for the return plateau of order 10^{-2} rather than 10^{-7}, a lower bound for the escape plateau that
   is not astronomically small. Energy-resolved arguments: the band edge and tail region where localisation is
   certified carries a computable mass; variational (trial-operator) bounds as in `h-return-upper` with richer
   trial classes (the 355-term witness can be enlarged; say how the bound scales with the class).
C. A rigorous finite-time certificate: two-sided bounds on P_10(t) at σ = 2.309 J for t up to as large as a
   deterministic method gives (Lieb–Robinson truncation plus a rigorous quadrature or cumulant bound in the
   disorder). The first-phase benchmark (`bench/FRONTIER.md`) had deterministic intervals only to t = 4 for the
   uniform law.
If a target is out of reach, prove the obstruction for the method tried (as `h-obstruction` does) and give the
best number the method does certify, at σ/J = 2.309, 4, 6, 8, 10.

## Rules particular to this brief
Every number claimed as certified must come from exact rational or interval arithmetic with the script saved and
its run time stated; a floating-point evaluation is a "check", not a certificate. You may use up to 6 cores.
