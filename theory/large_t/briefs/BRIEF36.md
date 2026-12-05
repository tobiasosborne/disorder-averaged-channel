# BRIEF 36: the spatial rate on the square lattice: a joining estimate with sublinear loss

Read `COMMON4.md` first. Report: `theory/large_t/REPORT36.md`; scratch: `theory/large_t/scratch36/`.

## State (nodes `jc-*`, `sr-*`, `r-*`, `a-*`, `y-*`; reports 12, 19, 22, 28, 35 and their referee reports)
The existence of lim −n^{−1} log Q_n(∞) on ℤ² at a fixed disorder is still not proved. After REPORT35:
- `jc-enclosure`: for ℓ ≥ 10^7 the three rates lie in an interval of width < 232 log ℓ/ℓ.
- `jc-criterion`: the rate exists if ∫_I q_{bn} ≥ e^{−U(n)} ∫_I q_n^b for b = 2, 3, n ≥ n_*, with a loss U whose
  dyadic sum 𝒟(k) tends to zero (any U = C n^α, α < 1).
- `jc-window`: the loss that is PROVED is linear in n.
- `jc-coupling`: (a) a small-ball bound P(|g| ≤ θ) ≤ 100 θ^{1/16}-type for the effective coupling under the
  original law; (b) an entropy inequality that separates the change of law of three fresh sites from that of
  the exterior; (c) the sublinear loss follows from the two inequalities of its display (4): a lower bound for
  the marked mass Z, and 16 D_loc + 3 E_μ log(1+‖K‖) ≤ 𝖡 n^α. Both are open.
- `jc-rectangle`: a floor for the coupling conditional on the exterior, uniform over exteriors, is FALSE.
- `jc-column`: a formula for a shared column and an auxiliary chain.
- `jc-open`: what the author thought should be done next (test (4) first at b = 2).

## Target
Prove a joining estimate with loss e^{−C n^α}, α < 1, explicit C, at fixed ℓ ≥ 10^7 (a larger explicit
threshold is acceptable), in a form to which `jc-criterion` applies; or prove that it is false.

Lines to consider (use any; say which fail and why):
1. **The two inequalities (4) of `jc-coupling` at b = 2.** The tilted law μ weights the exterior by the distant
   marks. The conditional entropy D_loc is relative to three Gaussians only: bound it by the logarithm of a
   ratio of two expectations of the mark weight, with the three sites resampled; the mark weight is a ratio of
   quadratic forms in those three potentials (rank-three Schur update), so its logarithmic oscillation in them
   can be bounded by an explicit function of the local Schur matrix K. Is E_μ log(1+‖K‖) controlled by a
   Wegner-type bound that survives the tilt (the tilt is by a quantity that is itself bounded by resolvent
   entries)? What a priori bound on the density of the tilt, dμ/dP ≤ e^{Cn}, do the proved linear-loss
   statements give, and does Hölder with a high moment of log(1+‖K‖) under P then give n^α with α < 1?
   (A moment of order p of log(1+‖K‖) under P is finite with explicit constants; with dμ/dP ≤ e^{Cn} the
   entropy inequality gives E_μ log(1+‖K‖) ≤ (Cn + log E_P e^{λ log(1+‖K‖)})/λ: optimise λ; the tail of ‖K‖ is
   polynomial, so λ < the tail exponent and the bound stays linear. Find what replaces this.)
2. **Many ports, or many seams.** The linear loss comes from paying a constant per unit of n somewhere. Find
   where exactly (read the proof of `jc-window`). If it is from a union over seam rows or from a product of
   per-scale constants, try a multiscale version: join at scale n using the estimate at scale √n along the
   seam, and solve the recursion for U.
3. **A different quantity with the same rate.** The Abel rate exists at every width (`a-abel-rate`), and the
   plateau rate is enclosed by it. Is there a quantity X_n, supermultiplicative up to e^{−o(n)} BY CONSTRUCTION
   (for instance a supremum over boundary conditions on the seam, a free-boundary plateau, or a point-to-plane
   fractional moment E|G(0, x)|^s summed over the plane, which the decoupling inequalities of the
   fractional-moment method make sub- and supermultiplicative up to constants), whose rate provably equals
   r_− or r_+? `sr-quarter` has such a statement for the worst quarter moment (r_− ≥ min_I γ): is the reverse
   inequality r_+ ≤ (a rate of the same kind) available at strong disorder by the eigenfunction correlator
   bound Π ≤ C E|G|^s? If both hold with the same γ the rate exists.
4. If all fail: the strongest statement you can prove about where a sublinear loss cannot come from, with a
   two-dimensional example where the joined density is smaller than the product by e^{−cn} on an event that
   carries the plateau (not merely positive probability). That would be a proof that the estimate is false.

## Rules specific to this brief
- Fixed disorder; no joint limit. Do not assume any open estimate of `jc-open`, `sr-open`, `r-conjecture`.
- A narrower enclosure than 232 log ℓ/ℓ, or the same at a smaller threshold than ℓ ≥ 10^7, is a result.
