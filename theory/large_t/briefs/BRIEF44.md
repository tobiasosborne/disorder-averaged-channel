# BRIEF 44 (numerical, discovery): how large is the bond at σ/J = 2.309?

Read `COMMON4.md` first. Report: `theory/large_t/EXP3.md`; scratch: `theory/large_t/exp3/`.
You may use up to 4 cores and 8 GB. Everything here is sampled or floating point: it is evidence for choosing
a method, never a result about the model, and every number is labelled as such.

## The question
`BRIEF43.md` (read it) proposes to compute the averaged escape probability by contracting a two-dimensional
tensor network. Whether that is feasible depends on one quantity: how entangled, across a cut of the lattice,
is the function v ↦ G(x, 0; z; v) (z = E + iη), or v ↦ ⟨x|e^{−itH_v}|0⟩, in L²(Gaussian measure)? If the Schmidt
spectrum across a cut of length W decays fast and its entropy grows only linearly in W with a small slope, a
tensor network of modest bond dimension represents the dilated state. Measure it.

## What to measure (Gaussian disorder, σ/J = 2.309 unless stated; also σ/J = 6 and 12 for contrast)
1. **Schmidt spectrum across a straight cut.** Patch [−L, L]², cut between columns c and c+1. For x on the
   right and 0 on the left, G(x,0;z;v) = a_R(z;v_R)^T [1 − J² g_L(z;v_L) g_R(z;v_R)]^{-1} J b_L(z;v_L) with g_L, g_R the
   boundary Green matrices of the two halves and b_L, a_R boundary vectors (derive and check this formula
   against a direct inverse). Draw n_L left fields and n_R right fields (n up to several thousand), compute
   the boundary data of each once, and form the n_L × n_R matrix M_ij = G(x,0;z; v_L^i, v_R^j) by a W × W solve
   per pair. The singular values of M/√(n_L n_R) estimate the Schmidt coefficients of the kernel in L²(μ_L) ⊗ L²(μ_R)
   (Nyström); check stability under doubling n. Report: the spectrum, the entropy S, the number of terms
   needed for a 2-norm error 10^{-2} and 10^{-3}, as functions of the cut length W = 2L+1 (L from 4 to as large
   as is stable, at least 20), of η/J ∈ {1, 0.3, 0.1, 0.03, 0.01}, of E, of the position of x, and for the vector
   of all x outside B_10 at once (the object that the escape needs: the Schmidt spectrum of the map
   v_L ⊗ v_R ↦ (G(x,0))_{x∉B}).
2. **The same in time**, for ⟨x|e^{−itH_v}|0⟩ at Jt ∈ {4, 8, 16, 32, 64} (direct propagation on the patch for each
   pair is expensive: use the factorisation in energy, or a smaller n; say what you did).
3. **Is the entropy an area law, and is it local along the cut?** S against W at fixed everything else
   (slope in bits per site of cut). Mutual information between two halves of the cut, or the Schmidt
   spectrum for a cut in an L-shape, to see whether the correlations along the cut are short-ranged (this is
   what a matrix-product boundary state needs). Does S saturate as the half-planes are made deeper?
4. **Site variable.** How many levels does a site need? The dependence of G on one v_y at distance r from the
   launch site: effective polynomial degree or number of quadrature nodes for error 10^{-3}, against r and η.
5. **Verdict as an estimate**: the bond dimension D per lattice bond and the boundary bond dimension χ that a
   contraction at σ/J = 2.309, R = 10 would need at each η, with the spread; and whether a first actual
   contraction (your choice of scheme) on a patch reproduces the sampled Abel average A_10(η) from direct
   diagonalisation to two digits. If you get that far, do it: a deterministic number that agrees with sampling
   is the proof of concept.

## Rules specific to this brief
- Two-dimensional patches only; one-dimensional or 3 × 3 systems only as checks of code.
- Save scripts, seeds and raw outputs; give command lines; state the sampling error of each estimate.
