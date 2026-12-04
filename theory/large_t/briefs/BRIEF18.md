# BRIEF 18: interacting particles. What the strong-disorder laws become

Read `COMMON3.md` first. Report: `theory/large_t/REPORT18.md`; scratch: `theory/large_t/scratch18/`.

## Why
The plateau law and the log-time law of the record (`s-coefficient`, `l-axial`, `l-volume`, `l-two`, `c-log`)
are one-particle statements. Logarithmic-in-time growth is the signature of many-body localised dynamics in the
physics literature, where it is not a theorem. The draft `x-ic-xxz` holds first formulas for a disordered XXZ
chain. This brief asks what can be PROVED when particles interact, starting from the smallest genuinely
interacting settings, in infinite volume or uniformly in the volume.

## Settings, in order
1. Two particles on ℤ (then ℤ²) with an on-site or nearest-neighbour interaction U, Gaussian site disorder:
   equivalently the two-magnon sector of the disordered XXZ chain. N-particle fractional-moment theory exists
   (Aizenman–Warzel 2009; Chulaevsky–Suhov): use it as an `input` with the level of reading stated.
2. Fixed number N of particles.
3. Positive density (the disordered XXZ chain itself), where no localisation proof with our level of
   explicitness is available: here state exactly what a leading-order statement can be (for instance a law for
   a window T ≤ h^{-τ}/J at fixed τ, via Lieb–Robinson and finite-order resonance counting, uniform in the
   length of the chain), and prove it if it is true.

## Targets
A. The plateau law for two interacting particles at strong disorder: the leading asymptotics as h → 0 of the
   averaged probability that the pair's configuration has moved by a given amount at infinite time (window
   average), with the constant; how U enters (the resonance condition involves v_x + v_y + U·1[adjacent]).
B. The time law: the piecewise-polynomial law in τ = log(JT)/ℓ for two particles; is there a new time scale
   from pair resonances (correlated hops, order h² matrix elements with denominators shifted by U)?
C. For the chain at positive density: a proved statement about the disorder-averaged Heisenberg evolution of a
   local observable (imbalance, a local magnetisation, an out-of-time-order or commutator norm) in a window of
   time that grows as h → 0, uniform in the volume. The honest version, however modest, with every constant.
   Say exactly where a proof at all times would need a many-body localisation theorem.
D. The channel on a subsystem: for the spin chain, the disorder-averaged reduced dynamics of one site or one
   bond at strong disorder to leading order in h (dephasing plus resonant-pair corrections), as a channel, with
   an error bound in diamond norm for times in a stated window.

Two- and three-SITE systems only as labelled checks. A two-PARTICLE system on an infinite lattice is not a
tiny system.
