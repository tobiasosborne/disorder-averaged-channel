# BRIEF 13: the time law beyond the proved window, on the half-plane

Read `COMMON3.md` first. Report: `theory/large_t/REPORT13.md`; scratch: `theory/large_t/scratch13/`.

## State of the record
`w-window`, `w-crossing`, `g-joint` (accepted): for h ≤ exp(−e^10000) and 2 ≤ d ≤ ℓ^{1/1000} the half-plane
plateau and its window averages agree with explicit expressions up to ℓ^{-1/20} relative error; the fraction of
the plateau reached at log(JT) = ξ ℓ √d tends to F(√3 ξ/2), F the distribution function of the range of a
Brownian bridge. `w-correction` (accepted): the explicit plateau expression fails at d = ⌊ℓ/100⌋ by a factor
> 1.0004. `b-soft` (accepted): one-sided lower bound with the soft step, base 2Mh·K_0(h²), for d ≤ h^{-1/1000}.
`b-criteria` (accepted implications with unverified hypotheses): (a) plateau Q_d(∞) ~ B_d for d ≤ ℓ^{3/2};
(b) a coupling with the bridge range gives the time profile with scale 2ℓ/√3. `b-conjectures`, `g-open`,
`w-conjectures`: the author's conjectures. The sampled data at σ/J ≤ 6 (`n-*` nodes, EXP1.md) do not show the
bridge-range law. Read REPORT7, REPORT9, REPORT10 and their reviews.

## Targets, in order of value
A. Extend the two-sided law (plateau and time profile) from d ≤ ℓ^{1/1000} to a range d ≤ ℓ^{a} with a explicit and
   as large as you can prove; say what the correct plateau expression is once d is comparable to ℓ (the soft
   step; `w-correction` shows the naive one fails), and whether the time profile keeps the bridge-range shape
   and the scale ℓ√d there. Verify or refute the hypotheses of `b-criteria` (a), (b).
B. The regime d ≫ ℓ at fixed small h: what replaces the bridge range? Formulate the object exactly (a walk in
   log-resonance energy with a drift or a soft constraint? a tilted measure from the large-deviation event?),
   derive the scale of log T at which half of the plateau is reached (√d, d^{1/3}, d, something else), and prove
   as much as possible: an upper bound on the time scale, a lower bound, or the law itself under a named
   estimate. A proved one-sided statement at fixed h (for instance: at log(JT) ≤ c(h)√d the fraction reached
   is at most ε(c) uniformly in d) would be a result of the first rank.
C. A sharp account of why the sampled data at σ/J ≤ 6 look different: which term of the proof is not yet small
   there, with numbers.

## Not acceptable
Limits taken in an order other than the one stated; a "law at fixed disorder" proved only as h → 0 with d
growing slowly; a window in which the error term is not smaller than the main term.
