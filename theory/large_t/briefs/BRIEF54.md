# BRIEF 54: the averaged channel in Fourier space, II: the density transfer function F(q,t), its plateau, and the local quantities it integrates to

Read `COMMON4.md` first, then `nodes/k-moment.tex`, `nodes/fc-budget.tex`, `nodes/ft-certificate.tex`,
`nodes/ft-enclosure.tex`, `nodes/fc-curve.tex`, `nodes/fc-tags.tex` and `nodes/z-finite-time.tex` (the
finite-time certificates at the benchmark and what they actually enclose), `nodes/p-pointwise.tex`,
`nodes/cu-pointwise.tex`, `nodes/p-rate.tex`, `nodes/d-hopping.tex`, `nodes/d-plateau.tex`,
`nodes/f-expansion.tex`, and `REPORT51.md` with `REVIEW51.md` (the exact sampler at positive clock rate, the
per-field enclosures, the plateau obstruction) and `REPORT52.md` (the fast sweep; unrefereed: prove what you
use or mark it). A literature note may appear as `theory/large_t/LIT_fourier.md` while you work: read it when it
does; cite only what you have read. A companion report (BRIEF53, another author) treats the block
decomposition of the channel over the momentum transfer, the multiplier E e^{−itH} and the momentum kernel; do
not duplicate it. Report: `theory/large_t/REPORT54.md`; scratch: `theory/large_t/scratch54/`. Resources: up to 4
cores at `nice -n 10`, under 4 GB of memory (check `free -g`).

## From the project's owner (verbatim)
"ok... Let us zoom out a little. I want to retain our focus on the averaged channel. This is operationally the
correct object. This is why I am so focussed on having the averaging done in advance. Now the escape
probability is a great challenging goal, but I am willing to focus on other operationally meaningful quantities
if we have greater leverage. A group of natural such quantities is in fourier space: what do we know about the
action of the averaged channel on fourier modes?"

## The owner model's sketch (NOT in the record; check it, do not trust it)
(D1) **The transfer function.** The classical part of the channel (populations in, populations out) is
     convolution with p_t, so a density wave e^{iq·x} is an eigenvector and its contrast is multiplied by
     F(q,t) = Σ_x e^{−iq·x} p_t(x), real and invariant under the symmetries of the square. F is the
     characteristic function of the displacement; at q = (π,π) it is the sublattice imbalance; the escape
     probability from B_R is another linear functional of the same p_t.
(D2) **Small q.** 0 ≤ 1 − F(q,t) ≤ ½|q|² Σ_x x_1² p_t(x) (the cross term vanishes by reflection), and the second
     moment is at most 2J²t² (`k-moment`), at the benchmark at most f_216((Jt)²) (`fc-budget`), for all t.
(D3) **Escape and Fourier modes bound each other.** With A_R(t) the escape probability from B_R:
     1 − F(q,t) ≤ 2A_R(t) + ½ max_{x∈B_R}(q·x)², and in the other direction a bound of A_R by an average of
     1 − F over |q| ≲ 1/R (the classical tail inequality for characteristic functions, on the lattice).
(D4) **The plateau.** p_t(x) → Π_xo at each site for all J, σ (`p-pointwise`, `cu-pointwise`). Hence
     F(q,t) → F_∞(q) = Σ_x e^{−iq·x} Π_xo for every q if and only if Σ_x Π_xo = 1 (tightness), which by Lévy's
     continuity theorem is continuity at q = 0 of the limit; a diffusing particle would give limit 0 for
     every q ≠ 0. So "the persistent contrast of an imprinted density wave" is a sharp, operational
     form of the localisation question, one wavevector at a time.
(D5) **Local quantities.** ∫ F(q,t) dq/(2π)² = p_t(o) and ∫ |F(q,t)|² dq/(2π)² = Σ_x p_t(x)² (the collision
     probability of the averaged distribution); more generally ∫ w(q) F = Σ_x ŵ(x) p_t(x) is local in x when ŵ
     has finite support. Partial sums of Σ p² over a ball are rigorous lower bounds. A single F(q) to accuracy
     ε needs the tail of p_t below ε, so pointwise in q there is no gain over the escape curve at long times;
     the gain, if any, is in the integrated quantities and in one-sided bounds.
(D6) **Abel averages are exactly samplable.** The sampler of REPORT51 gives exact landing sites on the
     infinite lattice at clock rate λ > 0, hence unbiased estimates of the Abel average of F(q,·) for all q at
     once, with no patch bias (sampled evidence, not a certificate); the per-field enclosures give certified
     statements about individual fields.

## Targets
1. **Theorems (explicit constants).** (D1) to (D5) with proofs and the sharp constants; in (D3) both
   directions on the lattice with B_R the ℓ¹ ball (R = 10 is the benchmark radius); in (D4) the exact
   statement, including what happens to F(q,t) when mass is lost (lim sup, lim inf, Cesàro and Abel versions).
2. **Certified F(q,t) at the benchmark σ/J = 2.309 at finite times.** Find out what the existing certificates
   (`ft-certificate`, `ft-enclosure`, `fc-curve`, `fc-tags`, `z-finite-time`) enclose besides the escape: do
   they give, or can their saved data be reused to give, enclosures of p_t(x) site by site, or of signed
   sums Σ_x c(x) p_t(x)? If so produce a certified table of F(q,t) for q on a grid (at least the axis
   q = (s,0), the diagonal q = (s,s), s ∈ {π/16, π/8, π/4, π/2, π}, and the imbalance q = (π,π)) for Jt up to
   4.700, with the widths; if not, say exactly what would have to be recomputed and at what cost, and do as
   much as the budget allows. Also p_t(o) and Σ_x p_t(x)² (certified lower bound, and upper bound if you can).
3. **All times.** What can be said for all t at the benchmark: the small-q bound from `fc-budget` made
   explicit (the region of (q,t) where it certifies 1 − F ≤ 0.01, 0.1); a certified POSITIVE lower bound on
   the return probability, the imbalance or the collision probability at all times, if one exists (a
   positive lower bound on a time average of p_t(o) at the benchmark would already be a certified statement
   of non-spreading: is there one in the record, e.g. through `in-wegner`-type or plateau lower bounds, and
   with what number?); upper bounds; what the plateau obstruction of REVIEW51 forbids here.
4. **Abel averages (sampled, labelled; and per-field enclosures).** With the sampler of REPORT51 (and the
   fast sweep of REPORT52 if it serves), at λ/J ∈ {1, 0.3, 0.1, 0.03}: the Abel-averaged F(q;λ) on the grid of
   target 2 with standard errors; the Abel-averaged return probability, imbalance and collision probability;
   and for a few fixed fields the per-field certified enclosures of the same quantities. Tabulate against
   the patch-truncated values to show what the infinite-volume sampler removes. Then the sampled shape of
   F(q;λ) as λ falls: is it consistent with a limit continuous at q = 0 (state this as evidence about the
   benchmark, not as a result).
5. **Strong disorder, as a check.** From `d-hopping`, `d-plateau` and `f-expansion`: F(q,t) to the order
   those nodes give, with their remainders; compare with the sampled values at a larger σ/J where the
   remainder is small.
6. **Verdict.** Which of these quantities has more leverage than the escape curve (a certified all-time
   statement within reach at the benchmark), which has the same difficulty, and what you would compute
   next; your odds.

## Rules specific to this brief
- Two-dimensional lattice; small systems only as labelled checks of formulas or code.
- Theorems with explicit constants; sampled or floating-point numbers labelled; a sampled number is never a
  certificate; a per-field enclosure is a statement about that field.
- The owner knows characteristic functions, structure factors, the imbalance experiments and the kinetic
  theory; do not explain or survey them.
- Say plainly where the sketch is wrong.
- Save scripts, seeds, raw outputs and command lines under the scratch directory; no file above 20 MB.
