# BRIEF 41: strips of width two and more: the lower bound for the crossing time

Read `COMMON4.md` first. Report: `theory/large_t/REPORT41.md`; scratch: `theory/large_t/scratch41/`.

## State (nodes `q-*`, `tp-*`, `ch-*`, `cr-*`; reports 21, 27, 33, 34 and their referee reports, REVIEW_T4)
On an open strip of width W ≥ 2 at fixed disorder: the plateau rate exists and equals the strip's Abel rate
(`q-rate`); log(JT_f(d)) = O(√(d log d)) (`q-crossing`); the matching lower bound is open. `tp-criteria`: the
lower bound log(JT_f(d)) ≥ H_− follows from an energy-cell estimate (3) or from an Abel-excess estimate (5),
neither proved, and a full profile from (4). `tp-abel`: the two-port formula for the Abel density,
π w_z c_z²/√(c_z² + η²). `tp-shear`, `tp-bridge`, `tp-energy`, `tp-current`, `tp-ladder` (a pointwise comparison
of currents fails), `q-ladder` (the full-product claim fails at width two), `tp-open` (eight items).
On the chain (W = 1) everything is proved (`ch-crossing`, `ch-profile`), by a comparison of the real product
with its absorptive counterpart through four interval continuants (`ch-shear`).

## Target
At W = 2 first, then every fixed W: prove log(JT_f(d)) ≥ c_{W,h,f} √d for d ≥ d_0, with explicit constants,
that is, that the plateau is NOT reached at times e^{o(√d)}. Then remove the logarithm in the upper bound.

Lines to consider:
1. **A direct lower bound that does not go through the profile.** The fraction of the plateau reached in the
   window T is the weight of the eigenfunction pairs (or of the single eigenfunctions, for the plateau itself)
   whose relevant small gap or small tunnelling amplitude is ≥ 1/T. A lower bound on the time needs only an
   UPPER bound on the part of the plateau carried by "fast" configurations: those in which the launch site and
   the landing region are connected by amplitudes ≥ e^{−ε√d}. On the chain this is the statement that the
   log-amplitude profile along the path, a random walk bridge of d steps conditioned on the plateau event, has
   range ≥ c√d with high conditional probability. On the strip the same should hold for the top Lyapunov
   direction; `tp-shear` has the quotient path. What is missing (`tp-open` II) is the upper bound on the real
   product on the part contributing to the positive-width density. Try: a submultiplicative norm bound in
   place of the continuant comparison (an upper bound needs only norms of products of the column matrices, and
   large deviations for the norm of a product of i.i.d. matrices in the group are available with explicit
   constants from the spectral gap of the tilted transfer operator that `q-rate` already uses).
2. **The energy-cell estimate (3) or the Abel excess (5) of `tp-criteria`.** The author's odds were 65% for (5)
   and the proposal was to find a gain in the averaged numerator of (3) of `tp-abel`. Do it.
3. **Width two by hand.** At W = 2 the column matrices are 4×4 symplectic; the passive plane is
   two-dimensional. Is there an exact reduction at W = 2 (a symmetric/antisymmetric splitting fails because the
   potentials on the two rows are independent: say what replaces it) that makes the comparison of `ch-shear`
   go through with 4×4 minors (exterior square) in place of scalars?

## Rules specific to this brief
- Fixed width and fixed disorder. Constants may depend on W in any explicit way; say how (this dependence is
  what stands between the strips and the lattice, `jc-criterion` (d), `sr-width`).
- Width-one or two-by-two systems are checks only; evidence at W = 2 comes from long strips.
