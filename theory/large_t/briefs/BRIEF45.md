# BRIEF 45: stationary phase for the averaged pair path integral at intermediate disorder

Read `COMMON4.md` first. Report: `theory/large_t/REPORT45.md`; scratch: `theory/large_t/scratch45/`.

## The question (from the project's owner)
After the Gaussian average the channel is a sum over pairs of walks (forward γ, backward γ') with weight
(iJ)^n (−iJ)^{n'} exp(−(σ²/2) Σ_x (τ_x(γ) − τ_x(γ'))²), τ_x the dwell times. Regard this as a new path integral.
Can one do stationary phase on it: find the "classical" configuration and add the fluctuations? In
particular at the benchmark σ/J = 2.309, where the record has no sampling-free computation.

## What the record already has (read these; they are stationary-phase results under other names)
- Large σt at fixed Jt: `e-saddle` (the exact shifted saddle of the bridge field for one pair of histories),
  `e-cone` (the pair term is a Gaussian integral over a cone; non-analytic powers of σt), `f-expansion`
  (p_t(x) = ε^d 𝒜_d + ε^{d+1} ℬ_d + …, ε = 1/(σt)), `f-obstructions`, `s-cone`, `e-obstructions`. The stationary
  set is not an isolated trajectory: it is the set of pairs with equal dwell-time profiles, a manifold with
  boundary and corners (dwell times are ≥ 0).
- Large ℓ = log(σ/J): the plateau coefficient C_d h^d ℓ^{d−1} (`s-coefficient`), the logarithmic time law
  (`l-*`), the bridge-range law (`w-*`, `m-joint`). Read as stationary phase: the classical configuration is a
  shortest lattice path of d hops; the fluctuations are which sites along it are resonant.
- The standard collective-field saddle (effective medium; diffusion; ladder and crossed corrections) was
  tested in the first-phase benchmark (`bench/methods/`, `bench/METHODS_TABLE.md`, `NORTH_STAR.md`): at the
  benchmark it gives 0.53 where sampling gives 0.13 at Jt = 64 (uniform disorder of the same variance).
- Elementary: pairs with the same site sequence and no revisit give a classical walk with rate √π J²/σ per
  bond (check this). Revisits loosen the constraint (only the TOTAL dwell time per site is tied), which is
  the memory.

## Targets
1. **The action and its stationary points, in general.** Write the pair path integral with its action in the
   variables in which stationary phase is cleanest (dwell-time densities n_x, n'_x and conjugate fields; or the
   boson/Grassmann fields with |φ_x|² the local time, `in-bhk`). Derive the stationarity equations at a fixed
   complex energy pair (z, z') and in time. Classify the solutions: the uniform (effective-medium) one; the
   equal-profile manifold; NON-UNIFORM localised solutions (instantons: a self-consistent localised dwell
   profile). State which parameter is large for each, and prove the leading order with an error bound where
   one of them is (σt, ℓ, R/ξ, 1/η).
2. **The localised saddle at intermediate disorder.** At σ/J = 2.309: does a localised stationary profile
   exist; what is it (solve the equations numerically on a 2D patch; this is a deterministic computation of a
   stationary point, labelled floating point); what does the Gaussian fluctuation integral around it give for
   the Abel-averaged escape A_10(η), η/J ∈ {1, 0.1, 0.01}, against the sampled values (compute those by
   direct diagonalisation, labelled sampled)? Is the fluctuation operator positive, or are there zero or
   soft modes (count them; they are the symmetry of the problem), and how must they be integrated exactly
   (collective coordinates)? If the one-loop answer is far off, say by how much and which modes are responsible.
3. **What is the expansion parameter at fixed disorder?** Identify it honestly (hop rate over dephasing rate
   √π h²? the inverse participation of the saddle? 1/(number of sites in the localisation volume)?) and say
   whether a second order is computable.
4. **The saddle as a frame.** Even if the fluctuation expansion is not accurate, the stationary profile gives
   a reference: displacing each site's Gaussian ancilla by its stationary dwell (a displaced or squeezed
   Hermite frame, `ADDENDUM43_44.md` (c)) leaves only the fluctuations to be represented by a tensor network
   (`BRIEF43.md`). Say exactly how the frame is defined and by how much it reduces the local dimension
   (estimate; labelled).
5. **Rare-event regimes where stationary phase should be exact to leading order**: large R/ξ at fixed
   disorder (the spatial rate as the action of an optimal crossing configuration: compare with the
   Abel rate of `a-abel-rate`, its variational formula, and with the chain); long times at fixed R (the
   approach to the plateau from rare near-degeneracies: compare `p-gap-measure`, `p-rate`). State and prove
   what you can.

## Rules specific to this brief
- Stationary phase with complex, oscillating weights and non-compact variables: say on which contour, and
  prove convergence where you claim an identity. A formal expansion is labelled formal.
- Do not present the effective-medium saddle as new, and do not retry it without saying what is different.
