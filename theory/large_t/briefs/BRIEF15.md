# BRIEF 15: pointwise in time; the approach to the plateau

Read `COMMON3.md` first. Report: `theory/large_t/REPORT15.md`; scratch: `theory/large_t/scratch15/`.

## State of the record
All time laws of the record are for window averages over [0,T] (or Abel averages). `f-target` (open): a
volume-uniform small-gap pair estimate, which would give the rate (JT)^{-α} for the window average at
σ = 2.309 J. `t-next` (b): conjecture that the instantaneous population has the same rate correction as the
window average. `l-two`, `l-axial`, `l-volume`, `c-log` (accepted): window-averaged laws at fixed d as h → 0,
e.g. at distance two the window-averaged escape is asymptotic to (4/√3) h² log min{JT, 1/h}.
`k-cut` (accepted): interference bound (w/2T)[2 + log(T/w)]. Read REPORT3, REPORT5, REPORT6, REPORT8, REPORT11.

## Targets
A. Convergence without averaging. Prove that P_R(t) (or Q_d(t), or the return probability) converges as t → ∞,
   on the infinite lattice, in the largest range of disorder you can (strong disorder with explicit threshold
   first), with an explicit bound on |P_R(t) − P_R(∞)|. The mechanism to make rigorous: the averaged pair
   measure of energy differences has no singular part away from zero because the Gaussian law is smooth
   (integrate by parts in a suitable direction of the potential; Gaussian Malliavin calculus; a Wegner–Minami
   type regularity for differences). Say what regularity is really true: is the pair-difference measure
   absolutely continuous with a density of what size near zero?
B. The pointwise law at fixed d as h → 0: does P_{d−1}(t) itself (no window) follow the law of `l-axial`,
   `l-two` at t = h^{-τ}/J, with what error? Prove it or exhibit the oscillating term that prevents it.
C. Rate of approach at strong disorder: an explicit function ε(t) → 0 with |P̄_R(T) − P_R(∞)| ≤ ε(T) uniformly in
   the volume, for h below an explicit threshold: this is `f-target` in the regime where localisation is
   certified. Then say what is missing at σ = 2.309 J.
D. If true, the sharp asymptotics of the approach: the record's laws suggest relaxation in powers of 1/log T
   over a long range and something else beyond; find the actual late-time law at fixed h and d (the latest
   times, JT ≫ h^{-d}), with its constant.
