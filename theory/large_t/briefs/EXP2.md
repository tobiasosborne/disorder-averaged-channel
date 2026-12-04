# EXP2: sampled experiment on the time scale at fixed disorder (discovery aid, not a result)

Project root: `/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457`. Read `CLAUDE.md`,
then `theory/large_t/EXP1.md` (the first experiment: its design, its code under `theory/large_t/exp1/`, what it
found), the nodes `n-*`, `g-joint`, `w-window`, `g-open`, `b-conjectures` in `nodes/`, and
`theory/large_t/briefs/COMMON3.md` for the conventions.

## Question
At FIXED disorder σ/J, as the distance d grows, on which scale s(d) of log(JT) does the window-averaged
half-plane (or square) escape probability reach a fixed fraction of its plateau: s(d) ∝ √d (the bridge-range
law proved for h ≤ exp(−e^10000), d ≤ ℓ^{1/1000}), ∝ d^{1/3}, ∝ d, or something else? And does the profile
f ↦ log(JT_f)/s(d) converge to a d-independent shape, and is that shape F^{-1}(f)·2/√3 (F the distribution
function of the range of a Brownian bridge)?

## Design requirements
- Gaussian disorder, H = −J A + σ diag(v), two-dimensional patches only (L×L or strips wide enough that the
  result does not depend on the width: show that), particle started at a site, escape beyond distance d
  (half-plane Q_d and square P_{d−1}). Disorders σ/J ∈ {2.309, 4, 6, 12, 24} at least; distances as large as the
  signal allows (the plateau decays like e^{−r d}: use importance of the estimator, e.g. exact diagonalisation
  per sample with the full infinite-time and finite-window formulas, so that small probabilities are computed
  as sums of exact terms and not counted as rare events; think about variance: the plateau is carried by rare
  resonant samples, so plain sampling fails at large d and strong disorder. Design an estimator that works:
  conditioning on, or importance-sampling of, resonant configurations along the geodesic, with exact
  reweighting; validate it against plain sampling where both work).
- Window averages for T on a logarithmic grid from J T = 1 to the largest time resolved by the level spacing,
  exactly from the eigen-decomposition: \bar P(T) = Σ_{i,j} sinc-type kernel((E_i − E_j) T) × weights.
- For each (σ, d): the plateau, the times T_f for f = 0.1, 0.25, 0.5, 0.75, 0.9 with bootstrap intervals; then fits
  of log(JT_f) against d: the three candidate exponents with a model comparison that states its own
  uncertainty; the collapse of the profile.
- Finite-size and finite-time controls stated per data point. Everything labelled as SAMPLED.
- Compute budget: up to 8 cores and 16 GB for up to about three hours of wall time; `nice -n 10`. Save raw
  arrays under `theory/large_t/exp2/raw/` (they are git-ignored if `.npz` or `.bin`), code under
  `theory/large_t/exp2/`, a resumable driver, and write `theory/large_t/EXP2.md`.

## Report
`theory/large_t/EXP2.md`: design, estimator and its validation, tables, figures (PNG, under
`theory/large_t/exp2/fig/`), what the data say about the exponent and the shape at each disorder, what they
cannot say, and the sharpest falsifiable statement the data support. No statement of the report is a theorem.
Do not edit any other file of the record. Final message: a ten-line abstract with the headline table.
