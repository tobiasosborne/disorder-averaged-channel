# ADDENDUM to BRIEF48 and BRIEF49 (2026-12-05): the radial network

## From the project's owner (verbatim)
"i dont like snakes, might work for a bit, but is wrong shape. The true 2d tensor network approach I could
imagine working: build a PEPS with bond dimension varying as a function of distance from the initial particle
location: we need larger bond dim near origin, product should work far outside the particle location.
Contraction scheme is radial (diamond) outward from initial particle location, so boundary MPO gets bigger and
bigger, but bond dim drops"

This is now the main scheme of both briefs. It takes precedence over the snake ordering of BRIEF48 and over the
row-by-row contraction of BRIEF49 wherever they conflict.

## The owner model's reading (NOT in the record; check it, do not trust it)
(R1) **Geometry.** Diamond shells S_r = {x : |x − o|_1 = r}, |S_r| = 4r for r ≥ 1. The square lattice is bipartite
     in |x − o|_1: every bond joins S_r to S_{r+1} and no bond lies inside a shell. So H is block tridiagonal in
     the shells, there are 8r + 4 bonds between S_r and S_{r+1}, and what has been contracted out to shell r
     meets the rest across a ring of 8r + 4 bonds. The shell-to-shell transfer is a ring-shaped matrix-product
     operator with no bonds along the ring coming from the Hamiltonian.
(R2) **The state.** The dilated state at a fixed time, Ψ_t ∈ ℓ²(Λ) ⊗ L²(μ^{⊗Λ}), as a network on the lattice with one
     tensor per site (physical index: occupied or empty, times the site's oscillator in a local basis that may
     depend on the site) and a bond dimension D(r) on the bonds between S_r and S_{r+1} that depends on r: large
     near the launch site, 1 beyond the reach of the particle, where the state is the product (empty, vacuum).
(R3) **The contraction.** P_R(t) = ⟨Ψ_t, (Q ⊗ 1)Ψ_t⟩ with Q a product of site projections: contract the double
     layer shell by shell outward from o. After the shells ≤ r the boundary is a vector on the ring of cut
     bonds (length 8r + 4, legs of dimension D(r)², its own bond dimension χ(r) along the ring). The length
     grows; D(r) falls; beyond the reach the remaining tensors are product and the contraction closes.
     "Bond dim drops" is read as both D(r) and χ(r): measure both.
(R4) **What the record already has for the outer profile.** At finite time the dependence of the state on the
     field of a site at distance j is at most σ min{t, J^j t^{j+1}/(j+1)!} in norm (REVIEW47 statement 2, with
     `ft-costs` (d)); sites far from the launch may be projected to their vacuum with an explicit loss
     (REVIEW46 statement 4); the oscillator occupation of a site is at most σ² μ_y (t − μ_y) with μ_y its mean
     dwell (REVIEW45, `nodes/sp-frame.tex` (b)), so the local dimension also falls with the distance. Unknown:
     the inner profile, D(r) and χ(r) near the launch site, and how they grow with t.
(R5) **A bound to prove.** The Schmidt decomposition of Ψ_t across the ring cut (shells ≤ r against shells > r):
     one term is (particle inside, exterior oscillators in their vacuum). Bound the total weight of all other
     terms by an explicit function of r and t (from the entrance bound), and say what, if anything, can be
     proved about how that weight is distributed over the 8r + 4 bonds (a bound per bond is what a
     distance-dependent D(r) needs).
(R6) **Building the state.** Time evolution by gates on the bonds between consecutive shells (the hopping acts
     on the occupation only; the coupling σ n_x q_x is on-site), truncating each radial bond to D(r). In the
     shells the system is a chain of super-sites of growing dimension, so the cut between S_r and S_{r+1} is
     also a cut of a one-dimensional chain: canonical forms and exact truncation errors are available for the
     radial cuts if a shell is treated as one super-site whose internal structure is a ring.
(R7) **The same in energy.** At a fixed complex energy the exterior of shell r enters only through its
     boundary Green matrix on S_{r+1} (4(r+1) × 4(r+1)), and the fresh shell is independent of it: a Markov
     chain in r for the law of the boundary matrix, by a radial Schur step. Inward from infinity this is the
     radial version of REVIEW46 statement 6.

## For the author of REPORT48 (time evolution)
- Replace the snake as the main ordering by the shell ordering (shell by shell outward, around each ring), and
  keep one snake run only as a comparison. If you have results on a snake already, keep them and label them.
- Report the Schmidt spectrum of Ψ_t across each ring cut r = 0, 1, 2, … as a function of Jt: the weight outside
  the leading term, and the number of terms at discarded weight 10^{-3}, 10^{-6}, 10^{-9}. This is the radial
  profile that the owner's scheme needs. Put the proved bound of (R5) next to the measured values.
- Say what D(r) profile (per radial bond, if you can resolve it; per ring cut otherwise) would be needed for an
  a posteriori error below 0.005 at Jt = 4.7, 6, 8.

## For the author of REPORT49 (the contraction)
- Target 1 becomes: implement the owner's radial scheme (R2), (R3), in the time domain at fixed times (or, if
  you can show that it is the better choice, the radial energy version (R7)), on the benchmark, launch site at
  the centre, and report the profiles D(r) and χ(r) needed for an error of 10^{-2} and of 10^{-3} in the escape
  against sampled diagonalisation on the same patch, as functions of the time, with the cost in the unit of
  the sampling it is compared with. A row-by-row contraction is no longer required; do it only as a
  comparison if it is cheap.
- Target 2 (the tree with an environment) stands, but after target 1.
- Prove (R1) and whatever of (R5) you use.
