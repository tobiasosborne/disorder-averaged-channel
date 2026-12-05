# BRIEF 35: the spatial rate on the square lattice: the equal-length joining estimate

Read `COMMON3.md` first. Report: `theory/large_t/REPORT35.md`; scratch: `theory/large_t/scratch35/`.

## State (refereed: REVIEW22, REVIEW28; nodes `r-*`, `sr-*`, `y-*`, `a-*`; audit `consolidation/audit/sr.md`)
The existence of the spatial rate lim −d^{−1} log Q_d(∞) on ℤ² at a fixed disorder is the oldest open problem of
the project. What is proved:
- `r-enclosure`: for ℓ ≥ 1024, r_−, r_+, r^A_0 lie in one interval of width < 20492 log ℓ/ℓ.
- `sr-criterion`: for ℓ ≥ 10^7 the rate exists if the integrated equal-length joining estimate holds:
  ∫_I q_{bn}(E) dE ≥ e^{−C√n} ∫_I q_n(E)^b dE, b = 2, 3, n ≥ n_*, I = [−2, 2] (display (1) of the node, (8) of
  REPORT28), q_n the squared-mark energy density of the Gaussian square of radius n² with escape at n.
  The energy window and the collision of energies cost only e^{O(log n)} (`sr-window`).
- `sr-bond`: across ONE retained bond the fixed-energy density of the joined graph is at least
  (2h/5)e^{−17h²/8} times the product of the detached densities, measured from the bond endpoints.
- `sr-resampling`: across a full cut, a lower bound by an average over ONE environment of
  |g| e^{−17g²/8} ρ(ϖ_1)ρ(ϖ_2) |p_a|² ‖1_S z‖²/(‖p‖² + ‖z‖²), with g the effective coupling of two ports; it does
  not factorise.
- `sr-coupling`, `r-seam`, `y-isolation`, `a-obstruction`, `r-joining`: no bound uniform in the sample; a seam can
  lower the joined plateau by a factor exponentially small in the width on an event of positive probability;
  a joining cost o(i+j) does not force a rate.
- `sr-quarter`: the worst finite-graph quarter moment has a rate γ(E), and r_− ≥ min_I γ.
- On strips of fixed width the rate exists (`q-rate`) by a transfer operator; on the lattice the Schur complement
  of the exterior is not a nearest-neighbour object (`u-obstruction`, `q-ladder`).
The author of REPORT28 put 60% on (8) and named the next calculation (REPORT28 section 10 item 1): the right
side of `sr-resampling` (1) under weighting by the two distant endpoint intensities; a lower estimate over a
RANGE of transverse ports, used after maximising over the port; "only the two size ratios and a square-root log
cost are required".

## Target
Prove the integrated equal-length joining estimate (8) at fixed ℓ ≥ 10^7 (any explicit larger threshold is
acceptable), or a version of it that still implies the existence of the rate through the proof of
`sr-criterion` (read that proof: what it really needs is a lower bound for the plateau across 2n and 3n by
products of the plateau across n, with a loss e^{−o(n)} that is summable along the two incommensurable
doublings/triplings; any loss e^{−C n^{θ}}, θ < 1, with explicit C should do; check and say).

Suggested lines (use any; say which fail and why):
1. **Averaging over the port.** The plateau across n is carried by marks whose weight on the cut column is spread
   over many rows. Instead of one port pair (u_1, u_2), sum the resampling bound over all ports of the cut, or
   choose the port where the left mark's intensity is largest: a pigeonhole over the ≤ 2n²+1 rows of the cut
   costs only a polynomial factor. The difficulty is that the coupling g and the right-hand factor at THAT port
   depend on the same environment. Quantify the dependence: the left factor |p_a|²/‖p‖² is a function of the left
   environment and of the port potential shifts; the right factor of the right environment; g of both, but
   through the two Schur shifts only. Can one condition on the left and right environments and integrate the few
   potentials next to the cut (a column or two of fresh Gaussians) so as to bound from below the probability that
   |g| ≥ n^{−C} while the two intensities change by at most a polynomial factor? `sr-coupling` shows |g| can
   vanish at points; what is needed is anti-concentration of g under the fresh column, e.g. via a polynomial
   (Remez / Carbery–Wright) inequality, since g is a rational function of bounded degree in the fresh potentials.
2. **A column of fresh potentials as the joining layer.** Join the two squares through an extra column whose
   potentials are integrated explicitly (as the single bond was in `sr-bond`): the joined graph is then a square
   of width 2n+1 with the same law, and the lower bound is an explicit Gaussian integral of a ratio of quadratic
   forms in the column variables. Compute it in the largest generality you can (one row first, then k rows).
3. **Energy-resolved first, then integrate.** `sr-pointwise` asks for a pointwise-in-energy joining; (8) needs
   it only after integration over I, and the densities q_n are averaged before being multiplied: the
   Cauchy–Schwarz and Hölder losses of going between the two forms are polynomial by `sr-window` (b = 2, 3 draws
   share a bin). Use this freedom: it is enough to join at a positive fraction of the energies weighted by q_n².
4. **Through the strips.** `sr-width` reduces the lattice rate to a convergence uniform in the width (16); on a
   strip of width W the joining is exact at the level of the transfer operator (`q-rate`), with constants that
   depend on W. Is there a version of the strip argument in which the width grows like n^{2} (the box of radius
   n² has that width) and the W-dependence of the constants is e^{o(n)}? Say what the W-dependence of each
   constant of `q-rate` actually is (polynomial, exponential, tower).
5. If (8) resists: prove the strongest joining statement you can (for instance with loss e^{−C n^{θ}} for an
   explicit θ < 1 on a subsequence, or the rate along a sparse sequence of distances, or the existence of the
   rate for the quarter-moment-weighted or Abel-averaged plateau at a width shrinking with d slower than the
   present e^{−10ℓ^{3/2}}), and state exactly what it implies for r_− and r_+ (a narrower enclosure than
   20492 log ℓ/ℓ at fixed ℓ is a result).

## Rules specific to this brief
- The statement is at FIXED disorder. A joint limit h → 0 with d growing is not what is asked.
- Counterexamples on small systems refute mechanisms, not the estimate; label them as that (rule 5).
- Do not assume (J) of `r-joining`, the pointwise bound of `sr-pointwise`, or (16) of `sr-width`: they are open.
- If the estimate is false, or true only with a loss e^{−cn}, that is a major result: prove it.
