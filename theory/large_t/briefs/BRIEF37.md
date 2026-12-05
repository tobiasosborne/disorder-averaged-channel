# BRIEF 37: the chain at fixed disorder: the first correction and a power rate for ordinary windows

Read `COMMON4.md` first. Report: `theory/large_t/REPORT37.md`; scratch: `theory/large_t/scratch37/`.

## State (nodes `ch-*`, `cr-*`, `cf-*`, `v-*`, `u-*`; reports 16, 20, 27, 32, 34 and their referee reports)
On the chain ℤ at every fixed h > 0 the plateau has a rate, the time law is the range law of a Brownian bridge
with scale s_h = 2√v_h (`ch-crossing`, `ch-profile`), and a rate of convergence is proved beyond an onset
d_1 ≈ ℍ^{10^{12}} (`cr-abel`: (d−1)^{−1/20000} for the plateau and the Abel-averaged profile; `cr-ordinary`:
100 N^{−1/4}, N ≍ log d, for ordinary windows). Computed Abel fractions (floating point, no certificate,
`cf-profile`) at σ/J = 2.309: at the ordinates where the limits are 0.022 and 0.5 they are 0.29 and 0.79 at
d = 48, 0.15 and 0.71 at d = 192, 0.065 and 0.615 at d = 1000. `cf-shift` conjectures that the first correction
is a constant shift of the argument; `cf-band`, `cf-leads`, `cf-boundary` are the proved pieces; `cr-open`
lists what is open; `cr-conditional` proves a power rate for ordinary windows under a hypothesis (O).

## Targets (in this order)
1. **The first correction.** Prove (or refute) that at fixed h the Abel fraction satisfies
   A_d(ξ) = F(ξ + c_h/√d) + o(d^{−1/2}) (or whatever the right form is: a constant shift of log time is a shift
   of order 1/√d in ξ) with an explicit c_h, uniformly on compact ξ-intervals, F the bridge-range law. The
   author of REPORT34 says the free local theorem must be sharpened through the first boundary correction, with
   control of the signed complex-width transition at a depth within order one of the maximum. Do that
   calculation: (i) the Edgeworth correction of the range of the tilted random walk bridge (the lattice walk has
   a third cumulant and a boundary layer: the range of a walk with step law of variance v_h differs from the
   Brownian range by a constant, known for the maximum as the Spitzer/Chernoff–Siegmund constant; find the
   corresponding constant for the bridge range), (ii) the correction from the leads and the first landing
   (`cf-leads`, `cf-boundary`), (iii) the correction from the width threshold (the transition in
   η e^{2 rg} is a smooth function, not a step: its shape gives a convolution in ξ of width 1/√d). Put the
   three together and compare, as a check and labelled as floating point, with the computed fractions of
   `cf-profile` at d = 48, 192, 1000 (scripts in `scratch32/`): the shift fitted there is the target of the
   formula. A proof of the form of the correction with a non-explicit o(d^{−1/2}) is acceptable; a proof with
   an explicit error and an onset that can be evaluated is the real prize.
2. **A power rate for ordinary windows.** Prove hypothesis (O) of `cr-conditional`, or another route to
   |profile − F| ≤ C d^{−β} for ordinary (not Abel) windows.
3. **An onset of practical size.** Where does ℍ^{10^{12}} come from (which step of `cr-abel`), and what would
   the onset be if each constant were tracked instead of bounded crudely? State the answer as a theorem with
   the improved onset, if you can prove one; at the benchmark σ/J = 2.309 evaluate it.

## Rules specific to this brief
- The chain is an infinite system and is in scope; finite chains are only checks.
- Every computed number is labelled (exact / interval / floating point without certificate).
