# BRIEF 42: confinement below σ/J = 11.25: a block criterion

Read `COMMON4.md` first. Report: `theory/large_t/REPORT42.md`; scratch: `theory/large_t/scratch42/`.
You may use up to 5 cores and 10 GB.

## State (nodes `z-*`, `h-*`, `k-*`, `c-*`, `s-*`; REPORT14, REVIEW14 and the reports named in the provenance lines of the `h-` and `k-` nodes; scripts in
## `theory/large_t/scratch14/`, `review14_scratch/`)
Uniform-in-time confinement sup_t P_R(t) ≤ 𝒰 ν^{d/2} is certified for σ/J ≥ 11.249903 (`z-threshold`) by a
criterion with one scalar weight per edge, a signed pivot and a sum over self-avoiding walks; the certificate
is exact arithmetic. `z-obstruction`: this criterion, with a constant edge weight, cannot hold together with a
convergent self-avoiding-walk sum at σ/J = 2.309, 4, 6, 8, 10, 10.1, whatever weight is chosen; the scope
remark says a joint-pivot or block test could evade it. At the benchmark σ/J = 2.309 the plateau is only known
to lie in [7.376·10^{−13}, 0.99989] (`z-table`). `z-open` (O4): whether confinement can be certified below
11.249903 is open. The first-phase benchmark found that the classical finite-volume fractional-moment criterion
is far from applicable at σ/J = 2.309 (`NORTH_STAR.md`, `bench/methods/M23_fv_localisation`).

## Target
A confinement certificate at a disorder below 11.249903, as low as a block method goes, with the same kind of
conclusion as `z-threshold` (explicit 𝒰, ν < 1, exact or interval arithmetic), and a proved account of how
the reachable threshold depends on the block size and of what it costs.

Lines to consider:
1. **Blocks instead of edges.** Replace the single-edge step by a step across a block (a k × k square or a
   strip segment): the depleted resolvent identity across the boundary of a block gives
   E|G(x, y)|^s ≤ Σ_{u ∈ ∂block} b_k(x, u) E|G(u', y)|^s after decoupling the potentials at the boundary, with
   b_k an expectation of a fractional moment of a FINITE-volume Green function. For Gaussian disorder and small
   k these expectations are integrals over k² variables: which of them can be enclosed rigorously (k = 1 is the
   present criterion; k = 2 means 4 variables: cubature with interval arithmetic and an explicit modulus of
   continuity away from the poles, the poles handled by the exact one- and two-variable fractional-moment
   integrals)? State the criterion Σ_u b_k < 1 (or its walk-sum form with the right connective constant for
   block walks) as a theorem with the decoupling constants explicit, then evaluate.
2. **Two pivots.** `k-two-pivot` proposes a two-pivot tail inequality; the obstruction of `z-obstruction` is
   for one pivot and a constant weight. Does a two-pivot or state-dependent weight evade it at 10.1? Find the
   best threshold it gives.
3. **Energy-dependent weights.** The certificate is uniform in energy. At strong disorder most of the
   spectral weight of δ_0 sits at |E| ≲ σ where the density of the potential is largest and the criterion is
   worst, while the tails are easy. An energy-resolved criterion with an explicit integration over E (the
   eigenfunction correlator is an integral over energy of fractional-moment bounds) may lower the threshold.
4. **The limit of the method.** A lower bound for any criterion of the block type at block size k (as
   `z-obstruction` is for k = 1), so that the record says how far this family can go, and an estimate
   (labelled as an estimate) of the block size that the benchmark σ/J = 2.309 would need.

## Rules specific to this brief
- A threshold is certified only by exact or interval arithmetic with the script and its output saved.
- The conclusion must be about the infinite lattice and all times, as in `z-threshold`; say exactly which
  observable (escape from the square, with which constants).
